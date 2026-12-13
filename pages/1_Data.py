import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records
)
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")

require_login()

st.title("Earthquake Data")

conn = connect_database()

df = get_all_records(conn)

# Search
left, right = st.columns([1, 2])

search_column = left.selectbox(
    "Search in column",
    get_columns(conn)
)

search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)

# Magnitude filter
if "mag" in df.columns and not df["mag"].dropna().empty:
    low = float(df["mag"].min())
    high = float(df["mag"].max())

    if low < high:
        chosen = st.slider(
            "Earthquake magnitude range",
            low,
            high,
            (low, high)
        )

        df = df[df["mag"].between(*chosen)]

# Sorting
sort_column = st.selectbox("Sort by", df.columns)

largest_first = st.checkbox("Largest first", value=True)

df = df.sort_values(
    sort_column,
    ascending=not largest_first
)

# Display records
st.caption(
    f"Showing {len(df)} of {count_records(conn)} rows"
)

st.dataframe(df, hide_index=True)

conn.close()