# Footwear Supply Chain Database  
*Tamar Klein 327720512*
*Chaya Azmon 327704482*

---

## Table of Contents
- Phase 1: Design and Build the Database  
- Project Structure  
- Introduction  
- ERD (Entity-Relationship Diagram)  
- DSD (Data Structure Diagram)  
- SQL Scripts  
- Data  
- Backup   
- Phase 2: Queries  

---

## Phase 1: Design and Build the Database

### Project Structure

- `Phase 1/Scripts/` - SQL scripts (create, insert, drop, select-all)
- `Phase 1/generateData/` - Python scripts for generated data and CSV loading
- `Phase 1/csvData/` - CSV seed files per table
- `Phase 1/docker-compose.yml` - PostgreSQL + pgAdmin services
- `Phase 1/README.md` - Project documentation

### Introduction
The **Footwear Supply Chain Database** is designed to manage a retail system that includes products, suppliers, warehouses, branches, employees, and logistics.

The system provides a structured and efficient way to store, manage, and track operational data across the supply chain.
### Initial design of the application screens:  
[https://ai.studio/apps/5f0b293a-9d73-409e-aaea-005578f5ff93
](https://footwear-supply-chain-pro-146083065127.europe-west2.run.app)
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

<img width="1417" height="1011" alt="DSDforDB" src="https://github.com/user-attachments/assets/3ac3c552-3200-4c9e-9aea-5454a0bd598d" />

---

## SQL Scripts

The following SQL scripts are included in the project:

- **Create Tables Script**  
  `Scripts/createTables.sql`

- **Insert Data Script**  
  `Scripts/insertTables.sql`

- **Drop Tables Script**  
  `Scripts/dropTables.sql`

- **Select All Tables Script**  
 `Scripts/selectallTables.sql`

---

## Data

### Method 1: SQL Seed Data
- Data is inserted automatically during Docker initialization  
- Uses predefined SQL scripts  
- Ensures a consistent starting state  

---

### Method 2: Python Generated Data
- File: `generateData/generate_data.py`  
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
- CSV files: `csvData/*.csv`  
- Loader script: `csvData/insert_csv.py`  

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
Run from inside the `Phase 1` folder:

docker compose up -d

### Generate Random Data
python generateData/generate_data.py

### Insert CSV Data
python csvData/insert_csv.py

## Backup
Last backup was created on 28/04/26


## Phase 2: Queries

### Select Queries

#### Select Query 1
This query shows each supplier with the number of distinct products they supplied and the total number of deliveries recorded. Version 1 is more efficient because it performs the joins and aggregation in one pass, while version 2 uses correlated subqueries and repeats work for each supplier.

- Photo of the query:  
version 1:  
version 2:  
- Photo of executing the query:  
version 1:  
version 2:  
- Photo of the results of the query: [add image here]

#### Select Query 2
This query finds products whose last recorded delivery was more than one year ago. Version 1 is more efficient because it computes the grouped result and filters it directly with `HAVING`, while version 2 wraps the same logic in a derived table.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 3
This query returns the top-selling category per region based on total inventory quantity. Version 1 is more efficient in PostgreSQL because `DISTINCT ON` can return the first row per region after sorting, while version 2 uses `ROW_NUMBER()` and does extra ranking work.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 4
This query compares product categories by price and returns the categories whose average price is above the overall product average. Version 1 is more efficient because it uses a direct aggregate subquery, while version 2 is more verbose and performs extra aggregation steps to reach the same result.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 5
This query lists shipping companies that service at least two regions, along with the number of regions they cover. It helps identify the most geographically flexible transport partners in the system.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 6
This query shows products with their total stock and delivery count, but only for products that had at least one delivery in the current year. It is useful for identifying products that are actively being supplied and managed throughout the year.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 7
This query groups employees by branch and hire year to show hiring trends over time. It makes it easy to see which branches hired the most employees in each year.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

#### Select Query 8
This query returns the most recently hired employee for each branch, along with the number of days since they were hired. It is useful for quickly checking the latest staffing changes per branch.

- Photo of the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the results of the query: [add image here]

### Delete Queries

#### Delete Query 1
This query deletes suppliers that are not referenced in the supplies table, which helps remove unused supplier records and keep the database clean.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]

#### Delete Query 2
This query removes cities that are no longer referenced by branches, employees, or warehouses. It is a cleanup query for unused location data.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]

#### Delete Query 3
This query deletes shipping companies that are not effectively connected to the transport network through the warehouse-city relationship. It helps keep only relevant logistics partners in the database.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]

### Update Queries

#### Update Query 1
This query applies a 10% discount to products in the casual and slippers categories when their price is above the overall average price. It is a price adjustment query for selected product groups.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]

#### Update Query 2
This query increases warehouse capacity by 20% for warehouses that are operating near full capacity. It is meant to simulate scaling up storage space in busy warehouses.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]

#### Update Query 3
This query adds size 50 to the size range of sports products when that size is not already available. It expands the available product sizes for the sports category.

- Photo of the database before the query: [add image here]
- Photo of executing the query: [add image here]
- Photo of the database after the query: [add image here]


### Rollback/Commit

#### Update query with commit
- Photo of the database after updating:
- Photo of the database after commiting the changes: 

#### Update query with rollback
- Photo of the database after updating:
- Photo of the database after rolling back the changes:
