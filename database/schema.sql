
-- Nursey Management System
PRAGMA foreign_keys = ON;


--Inventory of species available in the nursery
CREATE TABLE inventory (
    inventory_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sps_id INTEGER NOT NULL,
    line_num INTEGER NOT NULL,
    sps_quantity INTEGER NOT NULL,
    sps_quantity_available INTEGER NOT NULL,
    sps_size VARCHAR(10) NOT NULL CHECK(sps_size IN ('6x9', '8x12', '10x16', '14x20')),
    purpose VARCHAR(25) NOT NULL CHECK(purpose IN ('distribution', 'planting')),
    stocked_by VARCHAR(100) NOT NULL,
    stocked_at CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY(stocked_by) REFERENCES employees(emp_id),
    FOREIGN KEY(sps_id) REFERENCES species(sps_id)
);


-- Species catalogue
CREATE TABLE species (
    sps_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    sps_name VARCHAR(50) NOT NULL,
    sps_sci_name VARCHAR(200) NOT NULL
);


-- Records of plants sold to buyers
CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sps_id INTEGER NOT NULL,
    sps_size VARCHAR(10) NOT NULL CHECK(sps_size IN ('6x9', '8x12', '10x16', '14x20')),
    line_num INTEGER NOT NULL,
    sps_quantity INTEGER NOT NULL,
    sale_price INTEGER NOT NULL CHECK(sale_price IN (3, 6)),
    buyer_id INTERGER NOT NULL,
    sold_by VARCHAR(100) NOT NULL,
    sold_at CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY(sps_id) REFERENCES inventory(sps_id),
    FOREIGN KEY(buyer_id) REFERENCES buyers(buyer_id)
);


-- Disposed plants for plnatation purpose
CREATE TABLE planted (
    disp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    sps_id INTEGER NOT NULL,
    sps_size VARCHAR(10) NOT NULL CHECK(sps_size IN ('6x9', '8x12', '10x16', '14x20')),
    line_num INTEGER NOT NULL,
    sps_quantity INTEGER NOT NULL,
    planted_for VARCHAR(100) NOT NULL CHECK(planted_for IN ('plantation', 'roadside', 'institutional')),
    scheme VARCHAR(100) NOT NULL,
    disposed_by VARCHAR(100) NOT NULL,
    disposed_at DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(sps_id) REFERENCES inventory(sps_id)
);


-- Employees working in the nursery
CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_name VARCHAR(100) NOT NULL,
    emp_rank VARCHAR(50) NOT NULL CHECK(emp_rank IN ('RFO', 'DyRFO', 'Nursery Watcher', 'TA'))
);

CREATE TABLE buyers (
    buyer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    buyer_name VARCHAR(100) NOT nULL,
    buyer_address VARCHAR(250) NOT NULL,
    buyer_contact VARCHAR(15) NOT NULL,
    created_at CURRENT_TIMESTAMP NOT NULL
);



-- creating trigger to update sps_quantity_available in inventory table after every insert in sales table
CREATE TRIGGER after_sale_insert
AFTER INSERT ON sales
BEGIN
    UPDATE inventory
    SET sps_quantity_available = sps_quantity_available - NEW.sps_quantity
    WHERE sps_id = NEW.sps_id AND sps_size = NEW.sps_size AND line_num = NEW.line_num AND purpose = 'distribution';
END;

-- createing trigger to update sps_quantity_available in inventory table after every insert in planted table
CREATE TRIGGER after_plantation_insert
AFTER INSERT ON planted
BEGIN
    UPDATE inventory
    SET sps_quantity_available = sps_quantity_available - NEW.sps_quantity
    WHERE sps_id = NEW.sps_id AND sps_size = NEW.sps_size AND line_num = NEW.line_num AND purpose = 'plantating';
END;


CREATE VIEW top_selling_sps AS
    SELECT
        sp.sps_name AS 'Species Name', s.sps_size AS 'Bag Size', SUM(s.sps_quantity) AS 'Number of Seedlings Sold'
    FROM
        species sp
    JOIN
        sales s ON s.sps_id = sp.sps_id
    GROUP BY
        sp.sps_id, sp.sps_name, s.sps_size
    ORDER BY
        SUM(s.sps_quantity) DESC
    LIMIT 10
/* top_selling_sps("Species Name","Bag Size","Number of Seedlings Sold") */;


CREATE VIEW available_sps AS
    SELECT
        sp.sps_name AS 'Species Name', i.sps_size AS 'Bag Size', SUM(i.sps_quantity_available) AS 'Available Seedlings'
    FROM
        species sp
    JOIN
        inventory i ON i.sps_id = sp.sps_id
    GROUP BY
        sp.sps_id, sp.sps_name, i.sps_size
    ORDER BY
        'Species Name', 'Bag Size', 'Available Seedlings' DESC
/* available_sps("Species Name","Bag Size","Available Seedlings") */;


CREATE VIEW planted_sps AS
    SELECT
        sp.sps_name AS 'Species Name', p.scheme AS 'Scheme', SUM(p.sps_quantity) AS 'Planted Seedlings'
    FROM
        species sp
    JOIN
        planted p ON p.sps_id = sp.sps_id
    GROUP BY
        sp.sps_id, sp.sps_name, p.scheme
    ORDER BY
        SUM(p.sps_quantity) DESC, sp.sps_name, p.scheme
/* planted_sps("Species Name",Scheme,"Planted Seedlings") */;