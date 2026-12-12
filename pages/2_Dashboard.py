# My dashboard question: How deep was the deepest earthquake
# in the current selection?

from contextlib import closing

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login


st.set_page_config(
    page_title="BENEATH | Dashboard",
    page_icon="🌍",
    layout="wide"
)
require_login()

st.title("Earthquake Dashboard")

with closing(connect_database()) as conn:
    df = get_all_records(conn)

if df.empty:
    st.info("No earthquake records are available.")
    st.stop()

# Choose how to group the earthquakes and what to measure.
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [
    column for column in df.select_dtypes("number").columns
    if column != "row_id"
]

with st.sidebar:
    st.subheader("Dashboard filters")
    category = st.selectbox(
        "Group by",
        text_columns,
        index=text_columns.index("mag_type")
    )
    measure = st.selectbox(
        "Measure",
        number_columns,
        index=number_columns.index("mag")
    )

    options = sorted(df[category].dropna().unique())
    selected = st.multiselect("Include groups", options, default=options)

filtered = df[df[category].isin(selected)].dropna(subset=[measure])

if filtered.empty:
    st.warning("No earthquakes match your filters.")
    st.stop()

# Calculate the summary from the same records used in the charts.
count_card, average_card, highest_card, depth_card = st.columns(4)
count_card.metric("Earthquakes", len(filtered))
average_card.metric(f"Average {measure}", f"{filtered[measure].mean():.2f}")
highest_card.metric(f"Highest {measure}", f"{filtered[measure].max():.2f}")
depth_card.metric("Deepest earthquake", f"{filtered['depth_km'].max():.1f} km")

left, right = st.columns(2)

with left:
    st.subheader(f"Earthquake count by {category}")
    st.bar_chart(filtered[category].value_counts())

with right:
    st.subheader(f"Average {measure} by {category}")
    st.bar_chart(filtered.groupby(category)[measure].mean())

st.subheader(f"{measure} by record order")
st.line_chart(filtered[measure].reset_index(drop=True))