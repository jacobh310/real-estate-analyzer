from pydantic import BaseModel


class Listing(BaseModel):
    listing_id: str
    address: str
    city: str
    state: str
    zip_code: str
    price: float | None = None
    beds: float | None = None
    baths: float | None = None
    sqft: float | None = None
    year_built: int | None = None
    property_type: str | None = None
    days_on_market: int | None = None
    listing_url: str | None = None
    image_url: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    source: str = "realtor"
