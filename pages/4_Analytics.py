import streamlit as st
import pandas as pd
import altair as alt
from database import get_top_selling_sps, get_available_sps, get_planted_sps, get_sales, get_planted, get_inventory

st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.write("# Analytics Dashboard 📊")

# --- Fetch all data once ---
top_selling_data = get_top_selling_sps()
available_data = get_available_sps()
planted_data = get_planted_sps()
sales_raw = get_sales()
planted_raw = get_planted()
inventory_raw = get_inventory()

# --- Key Metrics ---
total_sold = sum(item['sps_quantity'] for item in sales_raw) if sales_raw else 0
total_planted = sum(item['sps_quantity'] for item in planted_raw) if planted_raw else 0
total_available = sum(item['sps_quantity_available'] for item in inventory_raw) if inventory_raw else 0

st.write("### Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Seedlings Sold", f"{total_sold:,}")
col2.metric("Total Seedlings Planted", f"{total_planted:,}")
col3.metric("Total Seedlings Available", f"{total_available:,}")

st.divider()

# --- Section 1: Top Selling Species ---
st.write("#### Top 10 Selling Species")
if top_selling_data:
    top_selling_df = pd.DataFrame(top_selling_data, columns=top_selling_data[0].keys())
    top_selling_df.index = top_selling_df.index + 1
    col1, col2 = st.columns([1, 2])
    with col1:
        st.dataframe(top_selling_df, use_container_width=True)
    with col2:
        chart = alt.Chart(top_selling_df).mark_bar().encode(
            x=alt.X('Number of Seedlings Sold:Q'),
            y=alt.Y('Species Name:N', sort='-x'),
            tooltip=['Species Name', 'Bag Size', 'Number of Seedlings Sold']
        ).interactive()
        st.altair_chart(chart, use_container_width=True)
else:
    st.info("No sales data available.")

st.divider()

# --- Section 2: Seedlings Planted by Scheme ---
st.write("#### Seedlings Planted by Scheme")
if planted_data:
    planted_df = pd.DataFrame(planted_data, columns=planted_data[0].keys())
    col1, col2 = st.columns([1, 2])
    with col1:
        st.dataframe(planted_df, use_container_width=True)
    with col2:
        chart = alt.Chart(planted_df).mark_bar().encode(
            x=alt.X('Scheme:N'),
            y=alt.Y('Planted Seedlings:Q'),
            color='Species Name:N',
            tooltip=['Scheme', 'Species Name', 'Planted Seedlings']
        ).interactive()
        st.altair_chart(chart, use_container_width=True)
else:
    st.info("No planted data available.")

st.divider()

# --- Section 3: Other Analytics ---
col1, col2 = st.columns(2)
with col1:
    st.write("#### Distribution vs. Planting")
    if total_sold > 0 or total_planted > 0:
        source = pd.DataFrame({
            "Category": ["Sold", "Planted"],
            "Value": [total_sold, total_planted]
        })
        chart = alt.Chart(source).mark_arc(innerRadius=50).encode(
            theta=alt.Theta(field="Value", type="quantitative"),
            color=alt.Color(field="Category", type="nominal"),
            tooltip=['Category', 'Value']
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("No data for distribution or planting.")

with col2:
    st.write("#### Available Species")
    if available_data:
        available_df = pd.DataFrame(available_data, columns=available_data[0].keys())
        st.dataframe(available_df, use_container_width=True)
    else:
        st.info("No inventory data available.")
