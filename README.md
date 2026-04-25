# Footwear Supply Chain Database  
*Tamar Klein 327720512*
*Chaya Azmon 327704482*

---

## Table of Contents
- Phase 1: Design and Build the Database  
- Introduction  
- ERD (Entity-Relationship Diagram)  
- DSD (Data Structure Diagram)  
- SQL Scripts  
- Data  
- Backup   

---

## Phase 1: Design and Build the Database

### Introduction
The **Footwear Supply Chain Database** is designed to manage a retail system that includes products, suppliers, warehouses, branches, employees, and logistics.

The system provides a structured and efficient way to store, manage, and track operational data across the supply chain.

---

### Purpose of the Database
This database serves as a reliable solution to:

- Manage product catalog and categories  
- Track suppliers and shipping companies  
- Handle warehouse inventory and stock levels  
- Manage branch operations and employees  
- Maintain logistics and supply relationships  

---

### Potential Use Cases
- **Store Managers** track inventory and product availability  
- **Warehouse Staff** manage stock and supply flow  
- **Logistics Teams** handle transportation and supplier relations  
- **Management** monitors operations and ensures data consistency  

---

## ERD (Entity-Relationship Diagram)
<img width="3570" height="1797" alt="erdplus" src="https://github.com/user-attachments/assets/96bf862b-fea4-4c31-ab2b-5997b32f9552" />
---

## DSD (Data Structure Diagram)
<img width="4512" height="1797" alt="erdplus (1)" src="https://github.com/user-attachments/assets/a71d2bd4-1f95-4a4d-82cd-40d8350464f7" />
---

## SQL Scripts

The following SQL scripts are included in the project:

- **Create Tables Script**  
  `init-db/createTables.sql`

- **Insert Data Script**  
  `init-db/insertTables.sql`

- **Drop Tables Script**  
  `init-db/dropTables.sql`

- **Select All Tables Script**  
 `init-db/selectallTables.sql`

---

## Data

### Method 1: SQL Seed Data
- Data is inserted automatically during Docker initialization  
- Uses predefined SQL scripts  
- Ensures a consistent starting state  

---

### Method 2: Python Generated Data
- File: `generate_data.py`  
- Generates realistic random data  
- Ensures:
  - Primary key uniqueness  
  - Foreign key validity  
  - No constraint violations  

- Inserts all data in a single transaction  
- Rolls back on failure  
- Safe to run multiple times  

---

### Method 3: CSV Data + Python Loader
- CSV files: `csv-data/*.csv`  
- Loader script: `insert_csv.py`  

Each CSV file corresponds to a table:
- CITY  
- SUPPLIER  
- PRODUCT  
- SHIPPINGCOMPANY  
- BRANCH  
- EMPLOYEE  
- WAREHOUSE  
- INVENTORY  
- SUPPLIESBRANCH  
- TRANSPORTSFROM  
- SUPPLIES  

Features:
- Supports **append mode** (no duplicate conflicts)  
- Automatically remaps:
  - Primary keys  
  - Foreign keys  
  - Unique fields (names, phones, emails, etc.)  

---

## Running the System

### Start Database (Docker)
docker compose up -d

### Generate Random Data
python generate_data.py

### Insert CSV Data
python insert_csv.py

