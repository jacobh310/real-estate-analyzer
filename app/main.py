import sys
from pathlib import Path

# Ensure src/ is importable when running from the project root
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st

from app.components.filters import MortgageParams, render_filters
from app.components.listings_table import render_listings
from src.models.filters import SearchFilters
from src.services.property_service import PropertyService


st.set_page_config(
    page_title="Rental Property Analyzer",
    page_icon="🏠",
    layout="wide",
)

st.title("Rental Property Analyzer")


@st.cache_data(ttl=300, show_spinner=False)
def _fetch(
    location: str,
    property_type: tuple[str, ...],
    min_price: int | None,
    max_price: int | None,
    min_beds: int | None,
    min_baths: float | None,
):
    filters = SearchFilters(
        location=location,
        property_type=list(property_type),
        min_price=min_price,
        max_price=max_price,
        min_beds=min_beds,
        min_baths=min_baths,
    )
    return PropertyService().search(filters)


def _add_mortgage_column(df, mortgage: MortgageParams):
    """Compute monthly mortgage payment for each listing price."""
    if df.empty or "price" not in df.columns:
        return df

    df["down_payment"] = (df["price"] * mortgage.down_pct / 100).where(df["price"].notna())
    loan_amount = df["price"] * (1 - mortgage.down_pct / 100)
    r = mortgage.interest_rate / 100 / 12  # monthly rate

    if r == 0:
        df["monthly_mortgage"] = loan_amount / (mortgage.loan_term_years * 12)
    else:
        n = mortgage.loan_term_years * 12
        df["monthly_mortgage"] = (
            loan_amount * (r * (1 + r) ** n) / ((1 + r) ** n - 1)
        )

    df["monthly_mortgage"] = df["monthly_mortgage"].where(df["price"].notna())
    return df


filters, mortgage = render_filters()

if filters is None:
    st.info("Enter a location and click **Search** to find listings.")
else:
    with st.spinner("Fetching listings..."):
        df = _fetch(
            location=filters.location,
            property_type=tuple(filters.property_type),
            min_price=filters.min_price,
            max_price=filters.max_price,
            min_beds=filters.min_beds,
            min_baths=filters.min_baths,
        )
    df = _add_mortgage_column(df, mortgage)
    render_listings(df)
