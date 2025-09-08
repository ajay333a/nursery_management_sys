import streamlit as st
from database import get_species, get_inventory, add_sale, add_planted, get_buyers, get_employees


st.set_page_config(
    page_title="Allot Seedlings",
    page_icon="🌳",
    layout="wide"
)


st.write("# Allot Seedlings 🌳")

# --- Callbacks to reset selections ---
def on_purpose_change():
    """When purpose changes, clear staged allotments and reset all selectors."""
    st.session_state.staged_allotments = []
    for key in ['species_selector', 'size_selector', 'line_selector']:
        if key in st.session_state:
            del st.session_state[key]

def on_species_change():
    """When species changes, reset the size and line number selections."""
    for key in ['size_selector', 'line_selector']:
        if key in st.session_state:
            del st.session_state[key]

def on_size_change():
    """When size changes, reset the line number selection."""
    if 'line_selector' in st.session_state:
        del st.session_state['line_selector']
# --- End of Callbacks ---


# Define display options and map them to the database values
display_options = {"Distribution": "distribution", "Planting": "planting"}

# Create the selectbox with the display-friendly keys
selected_display_purpose = st.selectbox(
    "Purpose", 
    list(display_options.keys()),
    on_change=on_purpose_change
)

# Get the corresponding database value from the user's selection
purpose = display_options[selected_display_purpose]

# Initialize session state
if 'staged_allotments' not in st.session_state:
    st.session_state.staged_allotments = []
if 'allotment_success' not in st.session_state:
    st.session_state.allotment_success = False

employees = get_employees()
employee_options = {emp['emp_name']: emp['emp_id'] for emp in employees}

# Display success message if the flag is set from a previous run
if st.session_state.allotment_success:
    st.success("All staged seedlings have been successfully allotted.")
    st.session_state.allotment_success = False  # Reset the flag

# --- Main UI Logic ---
if purpose == "distribution":
    st.write("## Allot Seedlings for Distribution")
    
    buyers = get_buyers()
    if not buyers:
        st.warning("No buyers registered. Please register a buyer first.")
    else:
        col1, col2 = st.columns(2)
        effective_available_quantity = 0

        with col1:
            buyer_options = {buyer['buyer_name']: buyer['buyer_id'] for buyer in buyers}
            selected_buyer_name = st.selectbox("Select Buyer", list(buyer_options.keys()))
            selected_buyer_id = buyer_options[selected_buyer_name]
            
            species = get_species()
            species_options = {sps['sps_name']: sps['sps_id'] for sps in species}
            selected_species_name = st.selectbox(
                "Select Species", list(species_options.keys()), key='species_selector', on_change=on_species_change
            )
            selected_sps_id = species_options[selected_species_name]
        
        inventory = get_inventory()
        filtered_inventory = [
            inv for inv in inventory 
            if inv['sps_id'] == selected_sps_id and inv['purpose'] == 'distribution' and inv['sps_quantity_available'] > 0
        ]
        
        with col2:
            if filtered_inventory:
                available_sizes = sorted(list(set(inv['sps_size'] for inv in filtered_inventory)))
                selected_size = st.selectbox("Select Size", available_sizes, key='size_selector', on_change=on_size_change)
                
                if selected_size:
                    line_numbers = sorted(list(set(inv['line_num'] for inv in filtered_inventory if inv['sps_size'] == selected_size)))
                    selected_line_num = st.selectbox("Select Line Number", line_numbers, key='line_selector')

                    if selected_line_num:
                        db_quantity = [inv['sps_quantity_available'] for inv in filtered_inventory if inv['sps_size'] == selected_size and inv['line_num'] == selected_line_num][0]
                        staged_quantity = sum(item['quantity'] for item in st.session_state.staged_allotments if item['sps_id'] == selected_sps_id and item['sps_size'] == selected_size and item['line_num'] == selected_line_num)
                        effective_available_quantity = db_quantity - staged_quantity
                        st.metric(label="Available Quantity", value=effective_available_quantity)

        if filtered_inventory and selected_size and selected_line_num and effective_available_quantity > 0:
            with st.form("distribution_form"):
                st.write("#### Enter Allotment Details")
                col1, col2, col3 = st.columns(3)
                with col1:
                    quantity = st.number_input("Quantity", min_value=10, max_value=effective_available_quantity, step=10)
                with col2:
                    sale_price = st.selectbox("Sale Price", [3, 6])
                with col3:
                    selected_employee_name = st.selectbox("Sold By (Employee Name)", list(employee_options.keys()))
                    sold_by_id = employee_options[selected_employee_name]
                
                if st.form_submit_button("Add for Allotment"):
                    st.session_state.staged_allotments.append({
                        "sps_id": selected_sps_id, "sps_name": selected_species_name, "sps_size": selected_size, 
                        "line_num": selected_line_num, "quantity": quantity, "sale_price": sale_price, 
                        "buyer_id": selected_buyer_id, "buyer_name": selected_buyer_name, "sold_by": sold_by_id
                    })
                    st.rerun()

elif purpose == "planting":
    st.write("## Allot Seedlings for Planting")
    col1, col2 = st.columns(2)
    effective_available_quantity = 0

    with col1:
        species = get_species()
        species_options = {sps['sps_name']: sps['sps_id'] for sps in species}
        selected_species_name = st.selectbox("Select Species", list(species_options.keys()), key='species_selector', on_change=on_species_change)
        selected_sps_id = species_options[selected_species_name]
    
    inventory = get_inventory()
    filtered_inventory = [inv for inv in inventory if inv['sps_id'] == selected_sps_id and inv['purpose'] == 'planting' and inv['sps_quantity_available'] > 0]
    
    with col2:
        if filtered_inventory:
            available_sizes = sorted(list(set(inv['sps_size'] for inv in filtered_inventory)))
            selected_size = st.selectbox("Select Size", available_sizes, key='size_selector', on_change=on_size_change)
            
            if selected_size:
                line_numbers = sorted(list(set(inv['line_num'] for inv in filtered_inventory if inv['sps_size'] == selected_size)))
                selected_line_num = st.selectbox("Select Line Number", line_numbers, key='line_selector')

                if selected_line_num:
                    db_quantity = [inv['sps_quantity_available'] for inv in filtered_inventory if inv['sps_size'] == selected_size and inv['line_num'] == selected_line_num][0]
                    staged_quantity = sum(item['quantity'] for item in st.session_state.staged_allotments if item['sps_id'] == selected_sps_id and item['sps_size'] == selected_size and item['line_num'] == selected_line_num)
                    effective_available_quantity = db_quantity - staged_quantity
                    st.metric(label="Available Quantity", value=effective_available_quantity)

    if filtered_inventory and selected_size and selected_line_num and effective_available_quantity > 0:
        with st.form("planting_form"):
            st.write("#### Enter Allotment Details")
            quantity = st.number_input("Quantity", min_value=10, max_value=effective_available_quantity, step=10)
            planted_for = st.selectbox("Planted For", ['plantation', 'roadside', 'institutional'])
            scheme = st.selectbox("Scheme", ['SFS', 'RSPD', 'MGNREGA', 'Other'])
            selected_employee_name = st.selectbox("Disposed By (Employee Name)", list(employee_options.keys()))
            disposed_by_id = employee_options[selected_employee_name]
            
            if st.form_submit_button("Add for Allotment"):
                st.session_state.staged_allotments.append({
                    "sps_id": selected_sps_id, "sps_name": selected_species_name, "sps_size": selected_size,
                    "line_num": selected_line_num, "quantity": quantity, "planted_for": planted_for,
                    "scheme": scheme, "disposed_by": disposed_by_id
                })
                st.rerun()

# --- Staged Allotments Display and Final Submission ---
if st.session_state.staged_allotments:
    with st.container(border=True):
        st.write("### Seedling Allotments")
        
        # Define headers and column widths based on the purpose
        if purpose == "distribution":
            headers = ["Species", "Size", "Line", "Qty", "Price", "Buyer", "Action"]
            col_widths = [3, 1, 1, 1, 1, 2, 1]
        else:  # planting
            headers = ["Species", "Size", "Line", "Qty", "Planted For", "Scheme", "Action"]
            col_widths = [3, 1, 1, 1, 2, 2, 1]

        # Display headers
        header_cols = st.columns(col_widths)
        for col, header in zip(header_cols, headers):
            col.write(f"**{header}**")

        # Display each staged allotment with a delete button
        for i, allotment in enumerate(st.session_state.staged_allotments[:]):
            cols = st.columns(col_widths)
            cols[0].write(allotment["sps_name"])
            cols[1].write(allotment["sps_size"])
            cols[2].write(str(allotment["line_num"]))
            cols[3].write(str(allotment["quantity"]))
            
            if purpose == "distribution":
                cols[4].write(str(allotment["sale_price"]))
                cols[5].write(allotment["buyer_name"])
            else:  # planting
                cols[4].write(allotment["planted_for"])
                cols[5].write(allotment["scheme"])

            if cols[6].button("🗑️ Delete", key=f"delete_{i}"):
                st.session_state.staged_allotments.pop(i)
                st.rerun()

        st.divider()

        # Final submission button
        if purpose == "distribution":
            if st.button("Allot All Seedlings", type="primary"):
                for allotment in st.session_state.staged_allotments:
                    add_sale(allotment["sps_id"], allotment["sps_size"], allotment["line_num"], allotment["quantity"], allotment["sale_price"], allotment["buyer_id"], allotment["sold_by"])
                st.session_state.staged_allotments = []
                st.session_state.allotment_success = True
                st.rerun()
        elif purpose == "planting":
            if st.button("Allot All Seedlings", type="primary"):
                for allotment in st.session_state.staged_allotments:
                    add_planted(allotment["sps_id"], allotment["sps_size"], allotment["line_num"], allotment["quantity"], allotment["planted_for"], allotment["scheme"], allotment["disposed_by"])
                st.session_state.staged_allotments = []
                st.session_state.allotment_success = True
                st.rerun()
