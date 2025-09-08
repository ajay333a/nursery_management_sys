# Nursery DBMS

A simple Database Management System for a plant nursery, built with Python and Streamlit. This application helps manage nursery operations, including inventory tracking, buyer registration, and the allotment of seedlings for distribution or planting.

## Purpose

The primary goal of this project is to provide a user-friendly interface for nursery staff to manage their daily operations efficiently. It replaces manual record-keeping with a streamlined digital solution, reducing errors and providing valuable insights through data analytics.

## Features

- **📝 Farmer Registration:** Add new buyers or farmers to the database and search for existing ones.
- **🌳 Allot Seedlings:** Manage the distribution (sales) and internal allotment (planting) of seedlings.
- **📊 Analytics Dashboard:** Visualize key metrics, including:
  - Total seedlings sold, planted, and currently available.
  - Top-selling species.
  - Seedlings planted under various schemes.
- **🗃️ SQLite Backend:** A lightweight and file-based database for easy setup and portability.

## Getting Started

Follow these instructions to set up and run the application on your local machine.

### Prerequisites

- Python 3.8 or higher
- A virtual environment tool (e.g., `venv`)

### Installation & Setup

1.  **Clone the repository (or download the source code):**
    ```bash
    git clone <repository-url>
    cd nursery_dbms
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv myenv
    myenv\Scripts\activate

    # For macOS/Linux
    python3 -m venv myenv
    source myenv/bin/activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Initialize the database:**
    The application includes a `database/schema.sql` file to set up the necessary tables and triggers. The first time you run the app, the database will be created automatically. You can also manually initialize it by running a simple Python script. Create a file named `init_db.py` with the following content and run it:

    ```python
    from database import create_tables
    
    if __name__ == "__main__":
        create_tables()
        print("Database tables created successfully.")
    ```
    Then run:
    ```bash
    python init_db.py
    ```

### Running the Application

Once the setup is complete, you can run the Streamlit application with the following command:

```bash
streamlit run Home.py
```

The application will open in your default web browser.

## How to Use the Application

1.  **Home Page:** The landing page provides a brief overview of the application.
2.  **Navigate using the Sidebar:** Use the sidebar on the left to switch between different pages.
3.  **Registration:**
    - Go to the **📝 Registration** page.
    - Fill in the form to add a new buyer/farmer.
    - Use the search bar to find existing buyers by name or address.
4.  **Allot Seedlings:**
    - Go to the **🌳 Allot Seedlings** page.
    - Select the purpose: **Distribution** (for sales) or **Planting** (for internal use).
    - **For Distribution:**
        - Select a buyer, species, size, and line number.
        - Enter the quantity, sale price, and the employee who sold it.
        - Click "Add for Allotment" to stage the transaction.
    - **For Planting:**
        - Select the species, size, and line number.
        - Enter the quantity and details about the planting scheme.
        - Click "Add for Allotment" to stage the transaction.
    - You can stage multiple allotments. Once ready, click the **"Allot All Seedlings"** button to commit all staged transactions to the database.
5.  **Analytics:**
    - Go to the **📊 Analytics** page.
    - View key metrics and interactive charts to understand sales trends, planting activities, and inventory status.
