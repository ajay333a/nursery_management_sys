import streamlit as st

st.set_page_config(
    page_title="Nursery DBMS",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Welcome to the Nursery DBMS")

st.markdown(
    """
    This application is a simple Database Management System designed to help manage nursery operations efficiently. 
    You can track inventory, register buyers, and allot seedlings for distribution or planting purposes.
    """
)

st.header("Getting Started")
st.markdown(
    """
    Navigate to the different sections of the application using the sidebar on the left.
    
    ### Available Pages:
    - **📝 Registration:** Add new buyers to the database.
    - **🌳 Allot Seedlings:** Manage the sale and distribution of seedlings.
    - **📊 Analytics:** Visualize data on sales, planting, and current inventory.
    
    Select a page from the sidebar to begin.
    """
)

st.sidebar.success("Select a page above to get started.")