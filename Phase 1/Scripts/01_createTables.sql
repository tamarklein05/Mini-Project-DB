CREATE TYPE category_type AS ENUM ('formal','casual','slippers','sports');
CREATE TYPE status_type AS ENUM ('in_stock', 'low', 'out_of_stock');

CREATE TABLE PRODUCT
(
  product_id INTEGER PRIMARY KEY,
  product_name VARCHAR(100) NOT NULL,
  category category_type NOT NULL,
  size_range JSONB NOT NULL,
  price NUMERIC(10,2) NOT NULL,

  UNIQUE (product_name),
  CHECK (price > 0),
  CHECK (jsonb_array_length(size_range) > 0)
);

CREATE TABLE SUPPLIER
(
  supplier_id INTEGER PRIMARY KEY,
  supplier_name VARCHAR(100) NOT NULL,
  contact_person VARCHAR(100) NOT NULL,
  phone VARCHAR(25) NOT NULL,
  email VARCHAR(100) NOT NULL,
  supplier_address VARCHAR(255) NOT NULL,

  UNIQUE (phone),
  UNIQUE (email),
  CHECK (email LIKE '%@%.%')
);

CREATE TABLE CITY
(
  city_name VARCHAR(100) PRIMARY KEY,
  zipCode VARCHAR(10) NOT NULL,
  region VARCHAR(100) NOT NULL,

  UNIQUE (zipCode)
);

CREATE TABLE BRANCH
(
  branch_id INTEGER PRIMARY KEY,
  branch_address VARCHAR(255) NOT NULL,
  phone VARCHAR(25) NOT NULL,
  opening_date DATE NOT NULL,
  city_name VARCHAR(100) NOT NULL,

  FOREIGN KEY (city_name) REFERENCES CITY(city_name),

  UNIQUE (phone),
  CHECK (opening_date <= CURRENT_DATE)
);

CREATE TABLE EMPLOYEE
(
  employee_id INTEGER PRIMARY KEY,
  first_name VARCHAR(100) NOT NULL,
  last_name VARCHAR(100) NOT NULL,
  employee_phone VARCHAR(25) NOT NULL,
  employee_email VARCHAR(100) NOT NULL,
  hire_date DATE NOT NULL,
  branch_id INTEGER NOT NULL,
  city_name VARCHAR(100) NOT NULL,

  FOREIGN KEY (branch_id) REFERENCES BRANCH(branch_id),
  FOREIGN KEY (city_name) REFERENCES CITY(city_name),

  UNIQUE (employee_phone),
  UNIQUE (employee_email),
  CHECK (hire_date <= CURRENT_DATE)
);

CREATE TABLE WAREHOUSE
(
  warehouse_id INTEGER PRIMARY KEY,
  warehouse_name VARCHAR(100) NOT NULL,
  capacity INTEGER NOT NULL,
  employee_id INTEGER NOT NULL,
  city_name VARCHAR(100) NOT NULL,

  FOREIGN KEY (employee_id) REFERENCES EMPLOYEE(employee_id),
  FOREIGN KEY (city_name) REFERENCES CITY(city_name),

  UNIQUE (warehouse_name),
  CHECK (capacity > 0)
);

CREATE TABLE INVENTORY
(
  inventory_id INTEGER PRIMARY KEY,
  quantity INTEGER NOT NULL,
  shelf_location VARCHAR(50) NOT NULL,
  status status_type NOT NULL,
  min_quantity INTEGER NOT NULL,
  warehouse_id INTEGER NOT NULL,
  product_id INTEGER NOT NULL,

  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id),
  FOREIGN KEY (product_id) REFERENCES PRODUCT(product_id),

  CHECK (quantity >= 0),
  CHECK (min_quantity >= 0),
  CHECK (min_quantity <= quantity),

  UNIQUE (warehouse_id, product_id)
);

CREATE TABLE SHIPPINGCOMPANY
(
  company_id INTEGER PRIMARY KEY,
  company_name VARCHAR(100) NOT NULL,
  company_phone VARCHAR(25) NOT NULL,
  company_email VARCHAR(100) NOT NULL,
  service_regions JSONB NOT NULL,

  UNIQUE (company_name),
  UNIQUE(company_phone),
  UNIQUE(company_email),

  CHECK (jsonb_array_length(service_regions) > 0)
);

CREATE TABLE SUPPLIESBRANCH
(
  branch_id INTEGER NOT NULL,
  warehouse_id INTEGER NOT NULL,
  PRIMARY KEY (branch_id, warehouse_id),
  FOREIGN KEY (branch_id) REFERENCES BRANCH(branch_id),
  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id)
);

CREATE TABLE TRANSPORTSFROM
(
  warehouse_id INTEGER NOT NULL,
  company_id INTEGER NOT NULL,
  PRIMARY KEY (warehouse_id, company_id),
  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id),
  FOREIGN KEY (company_id) REFERENCES SHIPPINGCOMPANY(company_id)
);

CREATE TABLE SUPPLIES
(
  delivery_time DATE NOT NULL,
  supplier_id INTEGER NOT NULL,
  inventory_id INTEGER NOT NULL,

  PRIMARY KEY (supplier_id, inventory_id, delivery_time),

  FOREIGN KEY (supplier_id) REFERENCES SUPPLIER(supplier_id),
  FOREIGN KEY (inventory_id) REFERENCES INVENTORY(inventory_id),

  CHECK (delivery_time <= CURRENT_DATE)
);