from dataclasses import dataclass

import streamlit as st

from src.models.filters import SearchFilters

_PROPERTY_TYPES = [
    "single_family",
    "condos",
    "townhomes",
    "multi_family",
    "duplex_triplex",
    "mobile",
    "farm",
    "land",
]


@dataclass
class MortgageParams:
    down_pct: float
    interest_rate: float
    loan_term_years: int


def render_filters() -> tuple[SearchFilters | None, MortgageParams]:
    st.sidebar.header("Search Filters")

    location = st.sidebar.text_input(
        "Location",
        placeholder="City, State or ZIP (e.g. Austin, TX)",
    )

    property_types = st.sidebar.multiselect(
        "Property Type",
        options=_PROPERTY_TYPES,
        default=["single_family"],
    )

    price_range = st.sidebar.slider(
        "Price Range ($)",
        min_value=0,
        max_value=3_000_000,
        value=(100_000, 800_000),
        step=10_000,
        format="$%d",
    )

    min_beds = st.sidebar.selectbox(
        "Min Bedrooms",
        options=[None, 1, 2, 3, 4, 5],
        format_func=lambda x: "Any" if x is None else str(x),
    )

    min_baths = st.sidebar.selectbox(
        "Min Bathrooms",
        options=[None, 1.0, 1.5, 2.0, 2.5, 3.0],
        format_func=lambda x: "Any" if x is None else str(x),
    )

    st.sidebar.divider()
    st.sidebar.header("Mortgage Calculator")

    down_pct = st.sidebar.number_input(
        "Down Payment (%)",
        min_value=0.0,
        max_value=100.0,
        value=20.0,
        step=1.0,
    )

    interest_rate = st.sidebar.number_input(
        "Interest Rate (%)",
        min_value=0.0,
        max_value=20.0,
        value=6.5,
        step=0.125,
        format="%.3f",
    )

    loan_term = st.sidebar.selectbox(
        "Loan Term (years)",
        options=[15, 20, 30],
        index=2,
    )

    mortgage = MortgageParams(
        down_pct=down_pct,
        interest_rate=interest_rate,
        loan_term_years=loan_term,
    )

    search_clicked = st.sidebar.button("Search", type="primary", use_container_width=True)

    if not search_clicked:
        return None, mortgage

    if not location.strip():
        st.sidebar.error("Please enter a location.")
        return None, mortgage

    return SearchFilters(
        location=location.strip(),
        property_type=property_types if property_types else _PROPERTY_TYPES,
        min_price=price_range[0] if price_range[0] > 0 else None,
        max_price=price_range[1] if price_range[1] < 3_000_000 else None,
        min_beds=min_beds,
        min_baths=min_baths,
    ), mortgage
