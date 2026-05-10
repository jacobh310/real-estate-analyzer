import logging
import os
from datetime import datetime, timezone

import httpx
from dotenv import load_dotenv

from src.models.filters import SearchFilters
from src.models.listing import Listing

load_dotenv()

logger = logging.getLogger(__name__)

_REALTOR_HOST = "realtor16.p.rapidapi.com"
_BASE_URL = f"https://{_REALTOR_HOST}"


class RealtorClient:
    def __init__(self) -> None:
        api_key = os.getenv("RAPIDAPI_KEY")
        if not api_key:
            raise ValueError("RAPIDAPI_KEY is not set in environment variables")
        self._headers = {
            "x-rapidapi-host": _REALTOR_HOST,
            "x-rapidapi-key": api_key,
            "Content-Type": "application/json",
        }

    def search(self, filters: SearchFilters) -> list[Listing]:
        params: dict = {
            "location": filters.location,
            "limit": 50,
        }
        if filters.property_type:
            params["type"] = ",".join(filters.property_type)
        if filters.min_price is not None:
            params["list_price-min"] = filters.min_price
        if filters.max_price is not None:
            params["list_price-max"] = filters.max_price
        if filters.min_beds is not None:
            params["beds-min"] = filters.min_beds
        if filters.max_beds is not None:
            params["beds-max"] = filters.max_beds
        if filters.min_baths is not None:
            params["baths-min"] = filters.min_baths
        if filters.max_baths is not None:
            params["baths-max"] = filters.max_baths

        try:
            with httpx.Client(timeout=15) as client:
                response = client.get(
                    f"{_BASE_URL}/search/forsale",
                    headers=self._headers,
                    params=params,
                )
        except httpx.TimeoutException:
            logger.warning("Realtor API request timed out")
            return []
        except httpx.RequestError as e:
            logger.warning("Realtor API request error: %s", e)
            return []

        if response.status_code == 429:
            logger.warning("Realtor API rate limit hit (429)")
            return []
        if response.status_code == 403:
            logger.warning("Realtor API auth failed (403) — check RAPIDAPI_KEY")
            return []
        if response.status_code >= 500:
            logger.warning("Realtor API server error (%s)", response.status_code)
            return []
        if response.status_code != 200:
            logger.warning("Realtor API unexpected status %s: %s", response.status_code, response.text[:200])
            return []

        data = response.json()
        results = data.get("properties", [])

        if not isinstance(results, list):
            logger.warning("Unexpected Realtor response shape: %s", list(data.keys()))
            return []

        listings: list[Listing] = []
        for item in results:
            listing = self._parse(item)
            if listing:
                listings.append(listing)
        return listings

    def _parse(self, item: dict) -> Listing | None:
        try:
            property_id = str(item.get("property_id", item.get("listing_id", "")))
            if not property_id:
                return None

            # Address
            location = item.get("location", {})
            addr = location.get("address", {}) if isinstance(location, dict) else {}
            address = addr.get("line", "")
            city = addr.get("city", "")
            state = addr.get("state_code", "")
            zip_code = str(addr.get("postal_code", ""))

            # Description
            desc = item.get("description", {})
            if not isinstance(desc, dict):
                desc = {}
            beds = desc.get("beds")
            baths_raw = desc.get("baths_consolidated", desc.get("baths"))
            baths = float(baths_raw) if baths_raw is not None else None
            sqft = desc.get("sqft")
            year_built = desc.get("year_built")
            property_type = desc.get("type")

            # Price
            price = item.get("list_price")

            # Photos
            primary_photo = item.get("primary_photo", {})
            image_url = primary_photo.get("href") if isinstance(primary_photo, dict) else None

            # Listing URL
            permalink = item.get("permalink", "")
            listing_url = f"https://www.realtor.com/realestateandhomes-detail/{permalink}" if permalink else None

            # Days on market from list_date
            days_on_market = item.get("days_on_market")
            if days_on_market is None:
                list_date_str = item.get("list_date")
                if list_date_str:
                    try:
                        list_date = datetime.fromisoformat(list_date_str.replace("Z", "+00:00"))
                        days_on_market = (datetime.now(timezone.utc) - list_date).days
                    except (ValueError, TypeError):
                        pass

            # Coordinates
            coord = location.get("coordinate", {}) if isinstance(location, dict) else {}
            lat = coord.get("lat")
            lon = coord.get("lon")

            return Listing(
                listing_id=property_id,
                address=address,
                city=city,
                state=state,
                zip_code=zip_code,
                price=price,
                beds=beds,
                baths=baths,
                sqft=sqft,
                year_built=year_built,
                property_type=property_type,
                days_on_market=days_on_market,
                listing_url=listing_url,
                image_url=image_url,
                latitude=lat,
                longitude=lon,
                source="realtor",
            )
        except Exception as e:
            logger.warning("Failed to parse Realtor listing: %s", e)
            return None
