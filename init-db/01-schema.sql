CREATE TABLE PRODUCT
(
  product_id NUMERIC(5) NOT NULL,
  product_name VARCHAR(20) NOT NULL,
  category VARCHAR(20) NOT NULL,
  size_range JSONB NOT NULL,
  price NUMERIC(5) NOT NULL,
  PRIMARY KEY (product_id)
);

CREATE TABLE SUPPLIER
(
  supplier_id NUMERIC(5) NOT NULL,
  supplier_name VARCHAR(20) NOT NULL,
  contact_person VARCHAR(20) NOT NULL,
  phone VARCHAR(20) NOT NULL,
  email VARCHAR(20) NOT NULL,
  address VARCHAR(20) NOT NULL,
  PRIMARY KEY (supplier_id)
);

CREATE TABLE BRANCH
(
  branch_id NUMERIC(5) NOT NULL,
  address VARCHAR(20) NOT NULL,
  phone VARCHAR(20) NOT NULL,
  opening_date DATE NOT NULL,
  PRIMARY KEY (branch_id)
);

CREATE TABLE CITY
(
  city_name VARCHAR(20) NOT NULL,
  zipCode VARCHAR(20) NOT NULL,
  region VARCHAR(20) NOT NULL,
  branch_id NUMERIC(5) NOT NULL,
  PRIMARY KEY (city_name),
  FOREIGN KEY (branch_id) REFERENCES BRANCH(branch_id)
);

CREATE TABLE EMPLOYEE
(
  employee_id NUMERIC(5) NOT NULL,
  first_name VARCHAR(20) NOT NULL,
  last_name VARCHAR(20) NOT NULL,
  employee_phone VARCHAR(20) NOT NULL,
  employee_email VARCHAR(20) NOT NULL,
  hire_date DATE NOT NULL,
  branch_id NUMERIC(5) NOT NULL,
  city_name VARCHAR(20) NOT NULL,
  PRIMARY KEY (employee_id),
  FOREIGN KEY (branch_id) REFERENCES BRANCH(branch_id),
  FOREIGN KEY (city_name) REFERENCES CITY(city_name)
);

CREATE TABLE WAREHOUSE
(
  warehouse_id NUMERIC(5) NOT NULL,
  warehouse_name VARCHAR(20) NOT NULL,
  capacity INT NOT NULL,
  employee_id NUMERIC(5) NOT NULL,
  city_name VARCHAR(20) NOT NULL,
  PRIMARY KEY (warehouse_id),
  FOREIGN KEY (employee_id) REFERENCES EMPLOYEE(employee_id),
  FOREIGN KEY (city_name) REFERENCES CITY(city_name)
);

CREATE TABLE INVENTORY
(
  inventory_id NUMERIC(5) NOT NULL,
  quantity INT NOT NULL,
  shelf_location VARCHAR(20) NOT NULL,
  status VARCHAR(20) NOT NULL,
  min_quantity INT NOT NULL,
  warehouse_id NUMERIC(5) NOT NULL,
  product_id NUMERIC(5) NOT NULL,
  PRIMARY KEY (inventory_id),
  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id),
  FOREIGN KEY (product_id) REFERENCES PRODUCT(product_id)
);

CREATE TABLE SHIPPINGCOMPANY
(
  company_id NUMERIC(5) NOT NULL,
  company_name VARCHAR(20) NOT NULL,
  company_phone VARCHAR(20) NOT NULL,
  company_email VARCHAR(20) NOT NULL,
  service_regions JSONB NOT NULL,
  PRIMARY KEY (company_id)
);

CREATE TABLE SUPPLIESBRANCH
(
  branch_id NUMERIC(5) NOT NULL,
  warehouse_id NUMERIC(5) NOT NULL,
  PRIMARY KEY (branch_id, warehouse_id),
  FOREIGN KEY (branch_id) REFERENCES BRANCH(branch_id),
  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id)
);

CREATE TABLE TRANSPORTSFROM
(
  warehouse_id NUMERIC(5) NOT NULL,
  company_id NUMERIC(5) NOT NULL,
  PRIMARY KEY (warehouse_id, company_id),
  FOREIGN KEY (warehouse_id) REFERENCES WAREHOUSE(warehouse_id),
  FOREIGN KEY (company_id) REFERENCES SHIPPINGCOMPANY(company_id)
);

CREATE TABLE SUPPLIES
(
  delivery_time DATE NOT NULL,
  supplier_id NUMERIC(5) NOT NULL,
  inventory_id NUMERIC(5) NOT NULL,
  PRIMARY KEY (supplier_id, inventory_id),
  FOREIGN KEY (supplier_id) REFERENCES SUPPLIER(supplier_id),
  FOREIGN KEY (inventory_id) REFERENCES INVENTORY(inventory_id)
);