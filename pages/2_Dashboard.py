import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")

require_login()

st.title("Earthquake Dashboard")

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty.")
    st.stop()

# Select columns
text_columns = list(
    df.select_dtypes(exclude="number").columns
)

number_columns = [
    c for c in df.select_dtypes("number").columns
    if c != "row_id"
]

if not text_columns or not number_columns:
    st.warning("Text and number columns are required.")
    st.stop()

category = st.sidebar.selectbox(
    "Group by (text column)",
    text_columns
)

value = st.sidebar.selectbox(
    "Measure (number column)",
    number_columns
)

# Filter data
choices = sorted(df[category].dropna().unique())

chosen = st.sidebar.multiselect(
    f"Show these {category} values",
    choices,
    default=choices
)

df = df[df[category].isin(chosen)]
df = df.dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# Metrics
c1, c2, c3 = st.columns(3)

c1.metric("Rows", len(df))

c2.metric(
    f"Average {value}",
    round(df[value].mean(), 2)
)

c3.metric(
    f"Highest {value}",
    df[value].max()
)

# Bar charts
left, right = st.columns(2)

left.subheader(f"Rows per {category}")

left.bar_chart(
    df[category].value_counts()
)

right.subheader(f"Average {value} per {category}")

right.bar_chart(
    df.groupby(category)[value].mean()
)

# Line chart
st.subheader(f"Every row: {value}")

st.line_chart(
    df[value].reset_index(drop=True)
)

# Additional lab exercise
st.subheader("Highest average by category")

averages = df.groupby(category)[value].mean()

st.metric(
    f"Highest average {value}",
    round(averages.max(), 2)
)

st.write(
    f"Category with highest average: {averages.idxmax()}"
)