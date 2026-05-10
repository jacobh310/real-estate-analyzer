import pandas as pd

from src.api.realtor import RealtorClient
from src.models.filters import SearchFilters


class PropertyService:
    def __init__(self) -> None:
        self._client = RealtorClient()

    def search(self, filters: SearchFilters) -> pd.DataFrame:
        listings = self._client.search(filters)

        if not listings:
            return pd.DataFrame()

        df = pd.DataFrame([l.model_dump() for l in listings])

        # Computed column
        if "price" in df.columns and "sqft" in df.columns:
            df["price_per_sqft"] = (df["price"] / df["sqft"]).where(
                df["sqft"].notna() & (df["sqft"] > 0)
            )

        return df
