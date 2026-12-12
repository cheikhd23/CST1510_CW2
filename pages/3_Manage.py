from contextlib import closing

import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_columns, update_record
from app_model.session import require_login


st.set_page_config(page_title="BENEATH | Manage", layout="wide")
require_login()

st.title("Manage earthquake records")

with closing(connect_database()) as conn:
    columns = get_columns(conn)

number_columns = {"mag", "depth_km", "significance", "tsunami"}


def record_input(column, key):
    """Show the appropriate input for this earthquake field."""
    if column == "tsunami":
        return st.selectbox("Tsunami flag", [0, 1], key=key)
    if column == "significance":
        return st.number_input("Significance", min_value=0, step=1, key=key)
    if column in number_columns:
        return st.number_input(column, value=0.0, key=key)
    return st.text_input(column, key=key).strip()


add_tab, edit_tab, delete_tab = st.tabs(
    ["Add a record", "Edit a value", "Delete a record"]
)

with add_tab:
    with st.form("add_record"):
        values = {}
        for column in columns:
            values[column] = record_input(column, f"add_{column}")
        submitted = st.form_submit_button("Add record")

    if submitted:
        if not values["place"] or not values["time"]:
            st.warning("Enter a place and a time.")
        else:
            with closing(connect_database()) as conn:
                add_record(conn, values)
            st.success("Record added. Open Data to find its row ID.")

with edit_tab:
    edit_id = st.number_input("Row ID", min_value=1, step=1, key="edit_id")
    edit_column = st.selectbox("Column to change", columns)
    new_value = record_input(edit_column, f"edit_{edit_column}")

    if st.button("Save change"):
        with closing(connect_database()) as conn:
            updated = update_record(conn, edit_id, edit_column, new_value)

        if updated:
            st.success("Record updated.")
        else:
            st.error("No record has that row ID.")

with delete_tab:
    delete_id = st.number_input("Row ID", min_value=1, step=1, key="delete_id")
    confirmed = st.checkbox("Confirm deletion")

    if st.button("Delete record", disabled=not confirmed):
        with closing(connect_database()) as conn:
            deleted = delete_record(conn, delete_id)

        if deleted:
            st.success("Record deleted.")
        else:
            st.error("No record has that row ID.")
