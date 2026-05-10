import pandas as pd
import streamlit as st


_HIDDEN_COLS = {"listing_id", "latitude", "longitude", "source"}

_COLUMN_ORDER = [
    "image_url",
    "address",
    "city",
    "state",
    "zip_code",
    "price",
    "price_per_sqft",
    "beds",
    "baths",
    "sqft",
    "year_built",
    "days_on_market",
    "property_type",
    "down_payment",
    "monthly_mortgage",
    "listing_url",
]

_COLUMN_CONFIG = {
    "image_url": st.column_config.ImageColumn("Photo", width="small"),
    "address": st.column_config.TextColumn("Address"),
    "city": st.column_config.TextColumn("City"),
    "state": st.column_config.TextColumn("State", width="small"),
    "zip_code": st.column_config.TextColumn("ZIP", width="small"),
    "price": st.column_config.NumberColumn("Price", format="$%d"),
    "price_per_sqft": st.column_config.NumberColumn("$/Sqft", format="$%.0f"),
    "beds": st.column_config.NumberColumn("Beds", width="small"),
    "baths": st.column_config.NumberColumn("Baths", width="small"),
    "sqft": st.column_config.NumberColumn("Sqft", format="%d"),
    "year_built": st.column_config.NumberColumn("Year Built", format="%d"),
    "days_on_market": st.column_config.NumberColumn("DOM", width="small"),
    "property_type": st.column_config.TextColumn("Type"),
    "down_payment": st.column_config.NumberColumn("Down Pmt", format="$%d"),
    "monthly_mortgage": st.column_config.NumberColumn("Mo. Mortgage", format="$%.0f"),
    "listing_url": st.column_config.LinkColumn("Listing", display_text="View"),
}


def render_listings(df: pd.DataFrame) -> None:
    if df.empty:
        st.warning("No listings found. Try adjusting your filters.")
        return

    st.caption(f"{len(df)} listings found")

    # Only keep columns that exist in this df, in the preferred order
    available = [c for c in _COLUMN_ORDER if c in df.columns]
    display_df = df[available]

    st.dataframe(
        display_df,
        column_config=_COLUMN_CONFIG,
        use_container_width=True,
        hide_index=True,
    )

    csv = df.drop(columns=[c for c in _HIDDEN_COLS if c in df.columns]).to_csv(index=False)
    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="listings.csv",
        mime="text/csv",
    )
