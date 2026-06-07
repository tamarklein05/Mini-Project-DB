/* =========================================================
   TABLE RENAMES
   These renames ensure restore inserts data into the
   existing tables instead of creating new ones.
========================================================= */

-- Match other team's table name
ALTER TABLE shippingcompany
RENAME TO shipping_company;

-- Match other team's junction table name
ALTER TABLE suppliesbranch
RENAME TO branch_warehouse;

/* =========================================================
   CITY
========================================================= */

-- Add compatibility column used by other team's schema
ALTER TABLE city
ADD COLUMN city_id INTEGER;

-- Populate city_id for existing rows
UPDATE city
SET city_id = sub.rn
FROM (
    SELECT city_name,
           ROW_NUMBER() OVER (ORDER BY city_name) AS rn
    FROM city
) sub
WHERE city.city_name = sub.city_name;

-- Drop FKs that depend on city_pkey first
ALTER TABLE branch DROP CONSTRAINT branch_city_name_fkey;
ALTER TABLE employee DROP CONSTRAINT employee_city_name_fkey;
ALTER TABLE warehouse DROP CONSTRAINT warehouse_city_name_fkey;

-- Drop existing single-column PK on city_name
ALTER TABLE city
DROP CONSTRAINT city_pkey;

-- Add composite PK (city_name, city_id)
ALTER TABLE city
ADD PRIMARY KEY (city_name, city_id);

-- Keep city_id uniquely referenceable for all FK references
ALTER TABLE city
ADD CONSTRAINT city_city_id_unique UNIQUE (city_id);

-- Add missing column from other schema
ALTER TABLE city
ADD COLUMN country VARCHAR(15);

-- Relax constraints for compatibility with incoming data
ALTER TABLE city
ALTER COLUMN zipcode DROP NOT NULL;

ALTER TABLE city
ALTER COLUMN region DROP NOT NULL;


/* =========================================================
   PRODUCT
========================================================= */

ALTER TABLE product
ADD COLUMN sku NUMERIC(10,0);

ALTER TABLE product
ADD COLUMN barcode NUMERIC(10,0);

ALTER TABLE product
ADD COLUMN description VARCHAR(255);

ALTER TABLE product
ADD COLUMN weight NUMERIC(10,0);

ALTER TABLE product
ADD COLUMN status VARCHAR(20);

ALTER TABLE product
ADD COLUMN category_id INTEGER;

-- Convert enum category to VARCHAR for compatibility
ALTER TABLE product
ALTER COLUMN category TYPE VARCHAR(50)
USING category::text;

-- Relax constraints to avoid restore conflicts
ALTER TABLE product
ALTER COLUMN product_name DROP NOT NULL;

ALTER TABLE product
ALTER COLUMN category DROP NOT NULL;

ALTER TABLE product
ALTER COLUMN size_range DROP NOT NULL;

-- Remove constraints that conflict with external dataset
ALTER TABLE product DROP CONSTRAINT product_product_name_key;
ALTER TABLE product DROP CONSTRAINT product_price_check;
ALTER TABLE product DROP CONSTRAINT product_size_range_check;

ALTER TABLE product
ADD CONSTRAINT product_category_id_fkey
FOREIGN KEY (category_id) REFERENCES category(category_id);


/* =========================================================
   BRANCH
========================================================= */

ALTER TABLE branch
ADD COLUMN branch_name VARCHAR(15);

ALTER TABLE branch
ADD COLUMN work_id INTEGER;

-- Add city_id for FK to city
ALTER TABLE branch
ADD COLUMN city_id INTEGER;

-- Relax NOT NULL constraints for restore compatibility
ALTER TABLE branch
ALTER COLUMN branch_address DROP NOT NULL;

ALTER TABLE branch
ALTER COLUMN phone DROP NOT NULL;

ALTER TABLE branch
ALTER COLUMN opening_date DROP NOT NULL;

ALTER TABLE branch
ALTER COLUMN city_name DROP NOT NULL;

-- Remove constraints conflicting with external schema
ALTER TABLE branch DROP CONSTRAINT branch_phone_key;
ALTER TABLE branch DROP CONSTRAINT branch_opening_date_check;

-- Add FK to work_at
ALTER TABLE branch
ADD FOREIGN KEY (work_id)
REFERENCES work_at(work_id);

-- Add FK to city
ALTER TABLE branch
ADD CONSTRAINT branch_city_id_fkey FOREIGN KEY (city_id) REFERENCES city(city_id);


/* =========================================================
   EMPLOYEE
========================================================= */

ALTER TABLE employee
ADD COLUMN status VARCHAR(15);

ALTER TABLE employee
ADD COLUMN salary NUMERIC(10,0);

ALTER TABLE employee
ADD COLUMN hours_work NUMERIC(5,0);

ALTER TABLE employee
ADD COLUMN city_id INTEGER;

ALTER TABLE employee
ADD COLUMN work_id INTEGER;

-- Rename columns to match external schema
ALTER TABLE employee
RENAME COLUMN employee_phone TO phone;

ALTER TABLE employee
RENAME COLUMN employee_email TO email;

-- Relax constraints
ALTER TABLE employee
ALTER COLUMN first_name DROP NOT NULL;

ALTER TABLE employee
ALTER COLUMN last_name DROP NOT NULL;

ALTER TABLE employee
ALTER COLUMN hire_date DROP NOT NULL;

ALTER TABLE employee
ALTER COLUMN branch_id DROP NOT NULL;

ALTER TABLE employee
ALTER COLUMN city_name DROP NOT NULL;

ALTER TABLE employee
ALTER COLUMN email DROP NOT NULL;

-- Drop conflicting constraints
ALTER TABLE employee DROP CONSTRAINT employee_branch_id_fkey;
ALTER TABLE employee DROP CONSTRAINT employee_employee_phone_key;
ALTER TABLE employee DROP CONSTRAINT employee_employee_email_key;
ALTER TABLE employee DROP CONSTRAINT employee_hire_date_check;

-- Add new foreign keys (compatibility layer)
ALTER TABLE employee
ADD CONSTRAINT employee_city_id_fkey FOREIGN KEY (city_id) REFERENCES city(city_id);

ALTER TABLE employee
ADD FOREIGN KEY (work_id)
REFERENCES work_at(work_id);


/* =========================================================
   WAREHOUSE
========================================================= */

ALTER TABLE warehouse
ADD COLUMN work_id INTEGER;

-- Add city_id for FK to city
ALTER TABLE warehouse
ADD COLUMN city_id INTEGER;

-- Convert capacity type for compatibility
ALTER TABLE warehouse
ALTER COLUMN capacity TYPE NUMERIC(10,0)
USING capacity::NUMERIC;

-- Relax constraints
ALTER TABLE warehouse
ALTER COLUMN warehouse_name DROP NOT NULL;

ALTER TABLE warehouse
ALTER COLUMN employee_id DROP NOT NULL;

ALTER TABLE warehouse
ALTER COLUMN city_name DROP NOT NULL;

ALTER TABLE warehouse
ALTER COLUMN capacity DROP NOT NULL;

-- Remove conflicting constraints
ALTER TABLE warehouse DROP CONSTRAINT warehouse_warehouse_name_key;
ALTER TABLE warehouse DROP CONSTRAINT warehouse_capacity_check;

-- Add FK to work_at
ALTER TABLE warehouse
ADD FOREIGN KEY (work_id)
REFERENCES work_at(work_id);

-- Add FK to city
ALTER TABLE warehouse
ADD CONSTRAINT warehouse_city_id_fkey FOREIGN KEY (city_id) REFERENCES city(city_id);


/* =========================================================
   INVENTORY
========================================================= */

-- Remove FK dependency before PK changes
ALTER TABLE supplies
DROP CONSTRAINT supplies_inventory_id_fkey;

ALTER TABLE inventory
ADD COLUMN last_update DATE;

-- Normalize datatype
ALTER TABLE inventory
ALTER COLUMN quantity TYPE NUMERIC(10,0)
USING quantity::NUMERIC;

-- Drop conflicting checks
ALTER TABLE inventory DROP CONSTRAINT inventory_quantity_check;
ALTER TABLE inventory DROP CONSTRAINT inventory_min_quantity_check;
ALTER TABLE inventory DROP CONSTRAINT inventory_check;

-- Relax constraints
ALTER TABLE inventory ALTER COLUMN shelf_location DROP NOT NULL;
ALTER TABLE inventory ALTER COLUMN status DROP NOT NULL;
ALTER TABLE inventory ALTER COLUMN min_quantity DROP NOT NULL;
ALTER TABLE inventory ALTER COLUMN warehouse_id DROP NOT NULL;
ALTER TABLE inventory ALTER COLUMN product_id DROP NOT NULL;

-- Replace primary key
ALTER TABLE inventory DROP CONSTRAINT inventory_pkey;

-- Generate surrogate keys
UPDATE inventory
SET inventory_id = sub.rn
FROM (
    SELECT ctid,
           ROW_NUMBER() OVER (ORDER BY ctid) AS rn
    FROM inventory
) sub
WHERE inventory.ctid = sub.ctid;

ALTER TABLE inventory ADD PRIMARY KEY (inventory_id);

-- Sequence for future inserts
CREATE SEQUENCE inventory_id_seq START 1;

ALTER TABLE inventory
ALTER COLUMN inventory_id SET DEFAULT nextval('inventory_id_seq');

SELECT setval('inventory_id_seq', (SELECT MAX(inventory_id) FROM inventory));

-- Drop conflicting constraint
ALTER TABLE inventory
DROP CONSTRAINT inventory_warehouse_id_product_id_key;

-- Restore FK
ALTER TABLE supplies
ADD CONSTRAINT supplies_inventory_id_fkey
FOREIGN KEY (inventory_id)
REFERENCES inventory(inventory_id);


/* =========================================================
   SHIPPING COMPANY
========================================================= */

ALTER TABLE shipping_company
RENAME COLUMN company_id TO shipping_company_id;

ALTER TABLE shipping_company
RENAME COLUMN company_name TO shipping_company_name;

ALTER TABLE shipping_company
RENAME COLUMN company_phone TO contact_phone;

ALTER TABLE shipping_company
RENAME COLUMN company_email TO email;

ALTER TABLE shipping_company
ADD COLUMN contract_number NUMERIC(10,0);

ALTER TABLE shipping_company
ADD COLUMN vehicle_type VARCHAR(15);

ALTER TABLE shipping_company
ADD COLUMN status VARCHAR(15);

ALTER TABLE shipping_company
ALTER COLUMN contact_phone TYPE NUMERIC(10,0)
USING contact_phone::NUMERIC;

-- Relax constraints
ALTER TABLE shipping_company ALTER COLUMN shipping_company_name DROP NOT NULL;
ALTER TABLE shipping_company ALTER COLUMN contact_phone DROP NOT NULL;
ALTER TABLE shipping_company ALTER COLUMN email DROP NOT NULL;
ALTER TABLE shipping_company ALTER COLUMN service_regions DROP NOT NULL;

-- Remove conflicts
ALTER TABLE shipping_company DROP CONSTRAINT shippingcompany_company_name_key;
ALTER TABLE shipping_company DROP CONSTRAINT shippingcompany_company_phone_key;
ALTER TABLE shipping_company DROP CONSTRAINT shippingcompany_company_email_key;


/* =========================================================
   SUPPLIER
========================================================= */

ALTER TABLE supplier
RENAME COLUMN supplier_name TO company_name;

ALTER TABLE supplier
ADD COLUMN tax_id NUMERIC(9,0);

ALTER TABLE supplier
ADD COLUMN payment_terms VARCHAR(15);

ALTER TABLE supplier
ADD COLUMN website VARCHAR(15);

ALTER TABLE supplier
ADD COLUMN status VARCHAR(15);

ALTER TABLE supplier
ADD COLUMN city_id INTEGER;

ALTER TABLE supplier
ALTER COLUMN phone TYPE NUMERIC(10,0)
USING phone::NUMERIC;

-- Relax constraints
ALTER TABLE supplier ALTER COLUMN company_name DROP NOT NULL;
ALTER TABLE supplier ALTER COLUMN phone DROP NOT NULL;
ALTER TABLE supplier ALTER COLUMN email DROP NOT NULL;
ALTER TABLE supplier ALTER COLUMN supplier_address DROP NOT NULL;
ALTER TABLE supplier ALTER COLUMN contact_person DROP NOT NULL;

-- Remove conflicts
ALTER TABLE supplier DROP CONSTRAINT supplier_phone_key;
ALTER TABLE supplier DROP CONSTRAINT supplier_email_key;
ALTER TABLE supplier DROP CONSTRAINT supplier_email_check;

-- FK to city compatibility layer
ALTER TABLE supplier
ADD FOREIGN KEY (city_id)
REFERENCES city(city_id);


/* =========================================================
   BRANCH_WAREHOUSE
========================================================= */

ALTER TABLE branch_warehouse
ADD COLUMN delivery_days INTEGER;

ALTER TABLE branch_warehouse
ADD COLUMN is_primary BOOLEAN;

-- Fix primary key definition
ALTER TABLE branch_warehouse
DROP CONSTRAINT suppliesbranch_pkey;

ALTER TABLE branch_warehouse
ADD PRIMARY KEY (warehouse_id, branch_id);


/* =========================================================
   ID OFFSET (DATA INTEGRATION STRATEGY)
========================================================= */

SET session_replication_role = replica;

UPDATE category SET category_id = category_id + 500 WHERE category_id <= 500;
UPDATE work_at SET work_id = work_id + 500 WHERE work_id <= 500;

UPDATE city SET city_id = city_id + 500 WHERE city_id <= 500;

UPDATE supplier SET city_id = city_id + 500 WHERE city_id <= 500;
UPDATE supplier SET supplier_id = supplier_id + 500 WHERE supplier_id <= 500;

UPDATE product SET category_id = category_id + 500 WHERE category_id <= 500;
UPDATE product SET product_id = product_id + 20000 WHERE product_id <= 20000;

UPDATE shipping_company SET shipping_company_id = shipping_company_id + 500 WHERE shipping_company_id <= 500;

UPDATE branch SET branch_id = branch_id + 500 WHERE branch_id <= 500;

UPDATE warehouse SET warehouse_id = warehouse_id + 500 WHERE warehouse_id <= 500;

UPDATE employee SET branch_id = branch_id + 500 WHERE branch_id <= 500;
UPDATE employee SET city_id = city_id + 500 WHERE city_id <= 500;
UPDATE employee SET employee_id = employee_id + 500 WHERE employee_id <= 500;

UPDATE branch_warehouse SET warehouse_id = warehouse_id + 500 WHERE warehouse_id <= 500;
UPDATE branch_warehouse SET branch_id = branch_id + 500 WHERE branch_id <= 500;

UPDATE inventory SET product_id = product_id + 20000 WHERE product_id <= 20000;
UPDATE inventory SET warehouse_id = warehouse_id + 500 WHERE warehouse_id <= 500;

UPDATE transportsfrom SET warehouse_id = warehouse_id + 500 WHERE warehouse_id <= 500;

SET session_replication_role = DEFAULT;