import streamlit as st
from contextlib import closing

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records
)
from app_model.session import require_login


# Configure my earthquake data page.
st.set_page_config(
    page_title="BENEATH | Data Explorer",
    page_icon="🌍",
    layout="wide"
)


# Make sure the user is logged in before accessing the data.
require_login()


# Display the page title and description.
st.title("Data Explorer")

st.caption(
    "Explore, search and filter earthquake records "
    "from the USGS earthquake database."
)


# Retrieve my earthquake records from the SQLite database.
with closing(connect_database()) as conn:

    df = get_all_records(conn)
    total_records = count_records(conn)
    columns = get_columns(conn)


# Check if the database contains any records.
if df.empty:
    st.info("No earthquake records are available.")
    st.stop()

# Use the full dataset to set the slider limits.
low = float(df["mag"].min())
high = float(df["mag"].max())


# Allow the user to search and filter earthquakes.
with st.container(border=True):

    left, right = st.columns([1, 2])

    column = left.selectbox(
        "Search in",
        columns,
        index=columns.index("place")
    )

    text = right.text_input(
        "Contains",
        placeholder="Try Alaska"
    ).strip()

    # Filter earthquakes by magnitude.
    if low < high:
        low, high = st.slider(
            "Magnitude range",
            low,
            high,
            (low, high),
            step=0.1
        )

    # Allow the user to choose the sorting order.
    sort_by = left.selectbox("Sort by", df.columns)

    descending = right.checkbox("Descending order")


# Search using my Week 10 function.
if text:
    with closing(connect_database()) as conn:
        df = search_records(conn, column, text)


# Apply the magnitude filter.
df = df[df["mag"].between(low, high)]


# Sort the filtered results.
df = df.sort_values(sort_by, ascending=not descending)


# Inform the user when no earthquakes match.
if df.empty:
    st.info("No matches. Try another search or widen the magnitude range.")
# Display the earthquake records.
st.caption(f"Showing {len(df)} of {total_records} earthquakes")

st.dataframe(
    df,
    hide_index=True,
    width="stretch"
)
