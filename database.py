import sqlite3

def get_db_connection():
    """Create and return a database connection."""
    conn = sqlite3.connect('database/nursery.db')
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """Create the database tables if they don't exist."""
    conn = get_db_connection()
    with open('database/schema.sql') as f:
        conn.executescript(f.read())
    conn.close()

def check_buyer_exists(name, contact):
    """Check if a buyer with the same name or contact already exists."""
    conn = get_db_connection()
    # Case-insensitive check for name
    buyer = conn.execute('SELECT 1 FROM buyers WHERE lower(buyer_name) = ? OR buyer_contact = ?', 
                         (name.lower(), contact)).fetchone()
    conn.close()
    return buyer is not None

def register_buyer(name, address, contact):
    """Insert a new buyer into the buyers table."""
    conn = get_db_connection()
    conn.execute('INSERT INTO buyers (buyer_name, buyer_address, buyer_contact, created_at) VALUES (?, ?, ?, CURRENT_TIMESTAMP)',
                 (name, address, contact))
    conn.commit()
    conn.close()

def get_buyers():
    """Fetch all buyers from the buyers table."""
    conn = get_db_connection()
    buyers = conn.execute('SELECT * FROM buyers ORDER BY created_at DESC').fetchall()
    conn.close()
    return buyers

def search_buyers(query):
    """Search for buyers by name or address."""
    conn = get_db_connection()
    buyers = conn.execute("SELECT * FROM buyers WHERE buyer_name LIKE ? OR buyer_address LIKE ?", 
                          (f'%{query}%', f'%{query}%')).fetchall()
    conn.close()
    return buyers

def get_species():
    """Fetch all species from the species table."""
    conn = get_db_connection()
    species = conn.execute('SELECT * FROM species').fetchall()
    conn.close()
    return species

def get_inventory():
    """Fetch all inventory from the inventory table."""
    conn = get_db_connection()
    inventory = conn.execute('SELECT * FROM inventory').fetchall()
    conn.close()
    return inventory

def add_sale(sps_id, sps_size, line_num, sps_quantity, sale_price, buyer_id, sold_by):
    """Insert a new sale record, letting the trigger update inventory."""
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO sales (sps_id, sps_size, line_num, sps_quantity, sale_price, buyer_id, sold_by, sold_at) VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)',
        (sps_id, sps_size, line_num, sps_quantity, sale_price, buyer_id, sold_by)
    )
    conn.commit()
    conn.close()

def add_planted(sps_id, sps_size, line_num, sps_quantity, planted_for, scheme, disposed_by):
    """Insert a new planted record, letting the trigger update inventory."""
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO planted (sps_id, sps_size, line_num, sps_quantity, planted_for, scheme, disposed_by) VALUES (?, ?, ?, ?, ?, ?, ?)',
        (sps_id, sps_size, line_num, sps_quantity, planted_for, scheme, disposed_by)
    )
    conn.commit()
    conn.close()

def get_sales():
    """Fetch all sales from the sales table."""
    conn = get_db_connection()
    sales = conn.execute('SELECT * FROM sales').fetchall()
    conn.close()
    return sales

def get_planted():
    """Fetch all planted from the planted table."""
    conn = get_db_connection()
    planted = conn.execute('SELECT * FROM planted').fetchall()
    conn.close()
    return planted

def get_employees():
    """Fetch all employees from the employees table."""
    conn = get_db_connection()
    employees = conn.execute('SELECT * FROM employees').fetchall()
    conn.close()
    return employees

def get_top_selling_sps():
    """Fetch top selling species from the top_selling_sps view."""
    conn = get_db_connection()
    top_selling = conn.execute('SELECT * FROM top_selling_sps').fetchall()
    conn.close()
    return top_selling

def get_available_sps():
    """Fetch available species from the available_sps view."""
    conn = get_db_connection()
    available = conn.execute('SELECT * FROM available_sps').fetchall()
    conn.close()
    return available

def get_planted_sps():
    """Fetch planted species from the planted_sps view."""
    conn = get_db_connection()
    planted = conn.execute('SELECT * FROM planted_sps').fetchall()
    conn.close()
    return planted