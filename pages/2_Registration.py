import streamlit as st
import pandas as pd
from database import register_buyer, check_buyer_exists, search_buyers

st.set_page_config(
    page_title="Farmer Registration",
    page_icon="📝",
)

st.title("📝 Farmer Registration")

st.header("Register New Buyer/Farmer")
with st.form("buyer_registration_form", clear_on_submit=True):
    name = st.text_input("Name")
    address = st.text_area("Address")
    contact = st.text_input("Contact Number")
    
    submitted = st.form_submit_button("Register")
    if submitted:
        if not (name and address and contact):
            st.error("Please fill in all the fields.")
        elif check_buyer_exists(name, contact):
            st.warning("A buyer with this name or contact number already exists.")
        else:
            register_buyer(name, address, contact)
            st.success("Buyer registered successfully!")

st.header("Search Buyers/Farmers")
search_query = st.text_input("Search by name or address")

if search_query:
    buyers = search_buyers(search_query)
    if buyers:
        # Convert list of Row objects to a DataFrame for better display
        buyers_df = pd.DataFrame(buyers, columns=buyers[0].keys())
        buyers_df.columns = buyers_df.columns.str.replace('_', ' ').str.title()
        buyers_df.index +=1
        st.dataframe(buyers_df)
    else:
        st.info("No buyers found matching your search.")