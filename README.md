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

##### Photo of the query:  
version 1: <img width="605" height="242" alt="select1_1" src="https://github.com/user-attachments/assets/f81b0183-b954-4aa1-bb39-3f82defab314" />

version 2: <img width="718" height="327" alt="select1_2" src="https://github.com/user-attachments/assets/f9ee3636-4b0c-48d8-95e9-fd8957556c6b" />

##### Photo of executing the query:  
version 1: <img width="893" height="755" alt="execselect1_1" src="https://github.com/user-attachments/assets/da1867d9-54f4-4507-9cb3-92101c2f3110" />

version 2: <img width="872" height="755" alt="execselect1_2" src="https://github.com/user-attachments/assets/84587473-bb78-4eac-ad24-8f679311518a" />

##### Photo of the results of the query: 
<img width="860" height="227" alt="resultselect1" src="https://github.com/user-attachments/assets/86c4d755-6d7f-4147-a39e-f9c63a3045ad" />


#### Select Query 2
This query finds products whose last recorded delivery was more than one year ago. Version 1 is more efficient because it computes the grouped result and filters it directly with `HAVING`, while version 2 wraps the same logic in a derived table.

##### Photo of the query:  
version 1: <img width="617" height="242" alt="select2_1" src="https://github.com/user-attachments/assets/9225c656-a8b6-42b8-b900-5841cb634421" />

version 2: <img width="582" height="412" alt="select2_2" src="https://github.com/user-attachments/assets/9df71980-4f74-4fea-8733-523f239a0d5e" />

##### Photo of executing the query:  
version 1: <img width="737" height="754" alt="execselect2_1" src="https://github.com/user-attachments/assets/a251ae17-1d01-45b5-a35b-f597345528af" />

version 2: <img width="725" height="751" alt="execselect2_2" src="https://github.com/user-attachments/assets/7fb6c515-3456-41fe-bbd8-917355af5e48" />

##### Photo of the results of the query: 
<img width="656" height="237" alt="resultselect2" src="https://github.com/user-attachments/assets/dad14872-cb8c-4bf3-b24f-11c94c347a80" />


#### Select Query 3
This query returns the top-selling category per region based on total inventory quantity. Version 1 is more efficient in PostgreSQL because `DISTINCT ON` can return the first row per region after sorting, while version 2 uses `ROW_NUMBER()` and does extra ranking work.

##### Photo of the query:  
version 1: <img width="665" height="240" alt="select3_1" src="https://github.com/user-attachments/assets/befcadc7-185b-4a80-8c5c-8d38eb1704f2" />

version 2: <img width="640" height="506" alt="select3_2" src="https://github.com/user-attachments/assets/bde9e709-f6c7-4fd9-b68d-27bbb2f1f564" />

##### Photo of executing the query:  
version 1: <img width="762" height="748" alt="execselect3_1" src="https://github.com/user-attachments/assets/56d2487a-0cfe-47c8-83a7-c94c5bd402e1" />

version 2: <img width="890" height="743" alt="execselect3_2" src="https://github.com/user-attachments/assets/d910eeaf-f522-4f3d-bb86-bcf809322adb" />

##### Photo of the results of the query: 
<img width="587" height="236" alt="resultselect3" src="https://github.com/user-attachments/assets/1b2db19a-af59-4058-a13f-46c514f71b30" />


#### Select Query 4
This query compares product categories by price and returns the categories whose average price is above the overall product average. Version 1 is more efficient because it uses a direct aggregate subquery, while version 2 is more verbose and performs extra aggregation steps to reach the same result.

##### Photo of the query:  
version 1: <img width="536" height="225" alt="select4_1" src="https://github.com/user-attachments/assets/b2f6972e-89b6-4781-980e-6e0b8ee4a2f9" />

version 2: <img width="472" height="350" alt="select4_2" src="https://github.com/user-attachments/assets/b3789f4f-19c3-487e-8950-957df4c7739e" />

##### Photo of executing the query:  
version 1: <img width="652" height="746" alt="execselect4_1" src="https://github.com/user-attachments/assets/4b567ab8-42a5-4af1-afa9-71cf6f5c4510" />

version 2: <img width="656" height="750" alt="execselect4_2" src="https://github.com/user-attachments/assets/902f527c-7ed8-4648-89bc-5c9ea3c43140" />

##### Photo of the results of the query: 
<img width="641" height="113" alt="resultselect4" src="https://github.com/user-attachments/assets/7d16e27c-8738-48ca-8f87-d80dc1862477" />


#### Select Query 5
This query lists shipping companies that service at least two regions, along with the number of regions they cover. It helps identify the most geographically flexible transport partners in the system.

##### Photo of the query:  
<img width="672" height="220" alt="select5" src="https://github.com/user-attachments/assets/f862b5cd-501b-40a4-9509-3da0822529d2" />

##### Photo of executing the query:  
<img width="1373" height="743" alt="execselect5" src="https://github.com/user-attachments/assets/300c6b61-c82b-4b18-af0e-2c333403cc39" />

##### Photo of the results of the query: 
<img width="1362" height="262" alt="resultselect5" src="https://github.com/user-attachments/assets/a9ad1198-dec2-411b-9005-c1765cc90847" />


#### Select Query 6
This query shows products with their total stock and delivery count, but only for products that had at least one delivery in the current year. It is useful for identifying products that are actively being supplied and managed throughout the year.

##### Photo of the query:  
<img width="622" height="482" alt="select6" src="https://github.com/user-attachments/assets/61042e0a-4108-456b-ae9f-844cb8cad1fc" />

##### Photo of executing the query:  
<img width="845" height="747" alt="execselect6" src="https://github.com/user-attachments/assets/65ed258d-524d-41c0-9aa4-94fda30f5430" />

##### Photo of the results of the query: 
<img width="825" height="202" alt="resultselect6" src="https://github.com/user-attachments/assets/ee33475d-26ac-4e57-a5b2-a1d2956eb2cb" />


#### Select Query 7
This query groups employees by branch and hire year to show hiring trends over time. It makes it easy to see which branches hired the most employees in each year.

##### Photo of the query:  
<img width="485" height="221" alt="select7" src="https://github.com/user-attachments/assets/18cd93c8-176d-433e-b37c-b2ad5598fd0b" />

##### Photo of executing the query:  
<img width="668" height="745" alt="execselect7" src="https://github.com/user-attachments/assets/1aee228a-9346-443b-85ce-88bc67c4a012" />

##### Photo of the results of the query: 
<img width="653" height="206" alt="resultselect7" src="https://github.com/user-attachments/assets/76449e61-124c-4384-9ad9-1800e4dc8b08" />


#### Select Query 8
This query returns the most recently hired employee for each branch, along with the number of days since they were hired. It is useful for quickly checking the latest staffing changes per branch.

##### Photo of the query:  
<img width="601" height="290" alt="select8" src="https://github.com/user-attachments/assets/d0ee057e-d518-4b9e-a227-79d75f34ffdf" />

##### Photo of executing the query:  
<img width="910" height="745" alt="execselect8" src="https://github.com/user-attachments/assets/e67aa99f-f700-45e4-a191-02a185763647" />

##### Photo of the results of the query: 
<img width="907" height="211" alt="resultselect8" src="https://github.com/user-attachments/assets/54a7aa18-9597-455d-8fa9-97780e63b329" />


### Delete Queries

#### Delete Query 1
This query deletes suppliers that are not referenced in the supplies table, which helps remove unused supplier records and keep the database clean.

##### Photo of the database before the query:
<img width="1273" height="282" alt="beforedelete1" src="https://github.com/user-attachments/assets/a133d0a0-192b-40b8-aef3-f56fe88ef8bd" />

##### Photo of executing the query:
<img width="1276" height="706" alt="execdelete1" src="https://github.com/user-attachments/assets/2a1971db-22ff-4c57-aacf-c3c28533b7ca" />

##### Photo of the database after the query:
<img width="1282" height="278" alt="afterdelete1" src="https://github.com/user-attachments/assets/c73c8954-211b-41d4-8654-47a5aff049aa" />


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
