# Footwear Supply Chain Database  
*Tamar Klein 327720512*  
*Chaya Azmon 327704482*

---

## Table of Contents
- [Phase 1: Design and Build the Database](#phase-1-design-and-build-the-database)  
- [Project Structure](#project-structure)  
- [Introduction](#introduction)  
- [ERD (Entity-Relationship Diagram)](#erd-entity-relationship-diagram)  
- [DSD (Data Structure Diagram)](#dsd-data-structure-diagram)  
- [SQL Scripts](#sql-scripts)  
- [Data](#data)  
- [Backup](#backup)  
- [Phase 2: Queries](#phase-2-queries)  
- [Phase 3: Integration & Views](#phase-3-integration--views)
- [Phase 4: PL/pgSQL](#phase-4-plpgsql)
- [Phase 5: Application Development & User Interface](#phase-5-application-development--user-interface)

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
##### version 1:
<img width="605" height="242" alt="select1_1" src="https://github.com/user-attachments/assets/f81b0183-b954-4aa1-bb39-3f82defab314" />

##### version 2:
<img width="718" height="327" alt="select1_2" src="https://github.com/user-attachments/assets/f9ee3636-4b0c-48d8-95e9-fd8957556c6b" />

##### Photo of executing the query:  
##### version 1: 
<img width="893" height="755" alt="execselect1_1" src="https://github.com/user-attachments/assets/da1867d9-54f4-4507-9cb3-92101c2f3110" />

##### version 2:
<img width="872" height="755" alt="execselect1_2" src="https://github.com/user-attachments/assets/84587473-bb78-4eac-ad24-8f679311518a" />

##### Photo of the results of the query: 
<img width="860" height="227" alt="resultselect1" src="https://github.com/user-attachments/assets/86c4d755-6d7f-4147-a39e-f9c63a3045ad" />


#### Select Query 2
This query finds products whose last recorded delivery was more than one year ago. Version 1 is more efficient because it computes the grouped result and filters it directly with `HAVING`, while version 2 wraps the same logic in a derived table.

##### Photo of the query:  
##### version 1:
<img width="617" height="242" alt="select2_1" src="https://github.com/user-attachments/assets/9225c656-a8b6-42b8-b900-5841cb634421" />

##### version 2:
<img width="582" height="412" alt="select2_2" src="https://github.com/user-attachments/assets/9df71980-4f74-4fea-8733-523f239a0d5e" />

##### Photo of executing the query:  
##### version 1:
<img width="737" height="754" alt="execselect2_1" src="https://github.com/user-attachments/assets/a251ae17-1d01-45b5-a35b-f597345528af" />

##### version 2:
<img width="725" height="751" alt="execselect2_2" src="https://github.com/user-attachments/assets/7fb6c515-3456-41fe-bbd8-917355af5e48" />

##### Photo of the results of the query: 
<img width="656" height="237" alt="resultselect2" src="https://github.com/user-attachments/assets/dad14872-cb8c-4bf3-b24f-11c94c347a80" />


#### Select Query 3
This query returns the top-selling category per region based on total inventory quantity. Version 1 is more efficient in PostgreSQL because `DISTINCT ON` can return the first row per region after sorting, while version 2 uses `ROW_NUMBER()` and does extra ranking work.

##### Photo of the query:  
##### version 1:
<img width="665" height="240" alt="select3_1" src="https://github.com/user-attachments/assets/befcadc7-185b-4a80-8c5c-8d38eb1704f2" />

##### version 2:
<img width="640" height="506" alt="select3_2" src="https://github.com/user-attachments/assets/bde9e709-f6c7-4fd9-b68d-27bbb2f1f564" />

##### Photo of executing the query:  
##### version 1:
<img width="762" height="748" alt="execselect3_1" src="https://github.com/user-attachments/assets/56d2487a-0cfe-47c8-83a7-c94c5bd402e1" />

##### version 2:
<img width="890" height="743" alt="execselect3_2" src="https://github.com/user-attachments/assets/d910eeaf-f522-4f3d-bb86-bcf809322adb" />

##### Photo of the results of the query: 
<img width="587" height="236" alt="resultselect3" src="https://github.com/user-attachments/assets/1b2db19a-af59-4058-a13f-46c514f71b30" />


#### Select Query 4
This query compares product categories by price and returns categories whose average price is above the overall average. Version 1 is more efficient because it calculates all aggregates in a single GROUP BY operation, while the alternative version repeatedly scans the PRODUCT table using correlated subqueries for each category.

##### Photo of the query:  
##### version 1:
<img width="536" height="225" alt="select4_1" src="https://github.com/user-attachments/assets/b2f6972e-89b6-4781-980e-6e0b8ee4a2f9" />

##### version 2:
<img width="701" height="556" alt="select4_2" src="https://github.com/user-attachments/assets/eb6aae4e-fc13-4c9a-aeb8-da942bffff52" />

##### Photo of executing the query:  
##### version 1:
<img width="652" height="746" alt="execselect4_1" src="https://github.com/user-attachments/assets/4b567ab8-42a5-4af1-afa9-71cf6f5c4510" />

##### version 2:
<img width="746" height="707" alt="execselect4_2" src="https://github.com/user-attachments/assets/f2ab1358-b695-48c8-87c3-8ba99daf8b79" />

##### Photo of the results of the query: 
<img width="635" height="113" alt="resultselect4" src="https://github.com/user-attachments/assets/795dc77d-12e0-4486-8bc5-71aea756a538" />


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
<img width="713" height="743" alt="execdelete1" src="https://github.com/user-attachments/assets/8c8af810-fc15-4058-a3cc-10b68b794421" />

##### Photo of the database after the query:
<img width="1282" height="278" alt="afterdelete1" src="https://github.com/user-attachments/assets/c73c8954-211b-41d4-8654-47a5aff049aa" />


#### Delete Query 2
This query removes cities that are no longer referenced by branches, employees, or warehouses. It is a cleanup query for unused location data.

##### Photo of the database before the query:
<img width="675" height="263" alt="beforedelete2" src="https://github.com/user-attachments/assets/a32a10f5-0f18-48be-89fd-e4ac73b823ea" />

##### Photo of executing the query:
<img width="722" height="742" alt="execdelete2" src="https://github.com/user-attachments/assets/81b46464-3df9-4186-94e2-00aafaa857ee" />

##### Photo of the database after the query:
<img width="665" height="277" alt="afterdelete2" src="https://github.com/user-attachments/assets/18a224cd-8c44-4a28-9690-6833a88712d3" />


#### Delete Query 3
This query deletes products that do not appear in the inventory table. It removes product records that are not linked to any stock entries.

##### Photo of the database before the query:
<img width="917" height="277" alt="beforedelete3" src="https://github.com/user-attachments/assets/17a46378-e698-4839-88a8-f7d96b4cac9b" />

##### Photo of executing the query:
<img width="567" height="751" alt="execdelete3" src="https://github.com/user-attachments/assets/523eb837-6f74-4d16-808b-3cfad1af3675" />

##### Photo of the database after the query:
<img width="911" height="283" alt="afterdelete3" src="https://github.com/user-attachments/assets/5cebe436-d1d6-43cd-891e-5e28323cb910" />


### Update Queries

#### Update Query 1
This query applies a 10% discount to products in the casual and slippers categories when their price is above the overall average price. It is a price adjustment query for selected product groups.

##### Photo of the database before the query:
<img width="905" height="272" alt="beforeupdate1" src="https://github.com/user-attachments/assets/cf3a51c5-e0f8-4305-9d7b-a6d5012453d7" />

##### Photo of executing the query:
<img width="643" height="748" alt="execupdate1" src="https://github.com/user-attachments/assets/0517b01e-e668-4fdd-9a09-432f30bb8e36" />

##### Photo of the database after the query:
<img width="906" height="257" alt="afterupdate1" src="https://github.com/user-attachments/assets/c3df3a47-f063-4bcd-af2a-2ff42f69d6d4" />


#### Update Query 2
This query increases warehouse capacity by 20% for warehouses that are operating near full capacity. It is meant to simulate scaling up storage space in busy warehouses.

##### Photo of the database before the query:
<img width="445" height="267" alt="beforeupdate2" src="https://github.com/user-attachments/assets/afa06677-7aec-4591-9cec-40030124c560" />

##### Photo of executing the query:
<img width="892" height="751" alt="execupdate2" src="https://github.com/user-attachments/assets/414e673d-55e2-468b-a318-12a3b02147c7" />

##### Photo of the database after the query:
<img width="447" height="266" alt="afterupdate2" src="https://github.com/user-attachments/assets/a75e564d-e3cc-4629-aeb7-6419616f15fb" />


#### Update Query 3
This query adds size 50 to the size range of sports products when that size is not already available. It expands the available product sizes for the sports category.

##### Photo of the database before the query:
<img width="441" height="257" alt="beforeupdate3" src="https://github.com/user-attachments/assets/34b67f8f-5af9-4a78-aa37-01edf9ac8e7f" />

##### Photo of executing the query:
<img width="598" height="747" alt="execupdate3" src="https://github.com/user-attachments/assets/a8e77f0e-c6e8-43ef-b993-a370826eaa4a" />

##### Photo of the database after the query:
<img width="462" height="262" alt="afterupdate3" src="https://github.com/user-attachments/assets/ffcc5d11-4aca-43eb-9def-5118865f36c9" />


### Rollback/Commit

#### Update query with commit
##### Photo of the database after updating:
<img width="462" height="262" alt="afterupdate3" src="https://github.com/user-attachments/assets/381dd1c1-da1d-4150-991f-69766b34baff" />

##### Photo of the database after commiting the changes:
<img width="462" height="262" alt="afterupdate3" src="https://github.com/user-attachments/assets/6fb396d2-b2fe-40fb-bbb9-23501d82aa93" />


#### Update query with rollback
##### Photo of the database after updating:
  <img width="906" height="257" alt="afterupdate1" src="https://github.com/user-attachments/assets/daaaeaa3-f4fe-48ae-b297-72f9d9059043" />

##### Photo of the database after rolling back the changes:
<img width="905" height="272" alt="beforeupdate1" src="https://github.com/user-attachments/assets/0b805642-bf14-4402-af83-9146fcd43100" />


### Indexes

#### Index No. 1
Adding an index on product_id speeds up this query because it lets the database quickly locate matching rows without scanning the entire INVENTORY table, reducing the search from linear time to near-logarithmic time.

##### Before adding the index
<img width="935" height="748" alt="beforeindex1" src="https://github.com/user-attachments/assets/0f2790f6-26b1-4fdb-95b3-b7dad1da728e" />

##### After adding the index
<img width="935" height="748" alt="afterindex1" src="https://github.com/user-attachments/assets/ed66943c-9b2e-45d0-9285-f54c1ee2564b" />


#### Index No. 2
The index on company_id allows the database to avoid a full sequential scan of TRANSPORTSFROM and instead directly jump to the matching rows where company_id = 10, making the execution significantly faster

##### Before adding the index
<img width="516" height="750" alt="beforeindex2" src="https://github.com/user-attachments/assets/639b134d-6b19-4494-82a9-43d53497333a" />

##### After adding the index
<img width="490" height="746" alt="afterindex2" src="https://github.com/user-attachments/assets/7df05558-ba78-49fb-b2fe-fc1da771410b" />


#### Index No. 3
Adding an index on warehouse_id allows the database to efficiently locate only the rows in SUPPLIESBRANCH where warehouse_id = 20, instead of scanning the entire table, which significantly reduces query execution time.

##### Before adding the index
<img width="581" height="747" alt="beforeindex3" src="https://github.com/user-attachments/assets/e9a486a3-b625-4163-be22-301b9376e9d3" />

##### After adding the index
<img width="447" height="751" alt="afterindex3" src="https://github.com/user-attachments/assets/1153fa15-72ce-4402-ac86-993c61e050f6" />


## Phase 3: Integration & Views  

## ERD From Backup
<img width="4512" height="1797" alt="Phase3_ERD" src="https://github.com/user-attachments/assets/9c57449c-f5b5-43d3-96f4-648e08dd2409" />

## DSD From Backup
<img width="2425" height="1782" alt="Phase3_DSD" src="https://github.com/user-attachments/assets/843fb4a4-2cb1-495b-bbc7-6ed611b27b3e" />

## Combined ERD  
<img width="6048" height="2493" alt="CombinedERD" src="https://github.com/user-attachments/assets/9401e1e5-e9bc-4756-8ea9-7a8918952c9e" />

## Combined DSD  
<img width="3865" height="2203" alt="CombinedDSD" src="https://github.com/user-attachments/assets/dfb7f904-a346-4362-8ee8-423d685ba6fc" />

# Decision Log

## Overview

This section explains the design decisions made during the schema integration between our team's database and the external team's database. The goal was to merge both schemas into a single unified PostgreSQL database without losing existing data or breaking referential integrity.

---

## 1. Table Renames

Two tables were renamed to match the external team's naming conventions:

- `shippingcompany` → `shipping_company`
- `suppliesbranch` → `branch_warehouse`

The external team's restore scripts reference these exact names. Renaming our tables, rather than creating aliases or views, ensures that PostgreSQL restores their data into the existing tables and avoids creating duplicate structures.

---

## 2. Primary Key Strategy on `city`

The `city` table's primary key was changed from a single-column primary key on `city_name` to a composite primary key on:

```sql
(city_name, city_id)
```

Additionally, a separate unique constraint was added on:

```sql
city_id
```

### Rationale

The external schema identifies cities using an integer `city_id`, while our schema originally used `city_name` as a natural key.

To support both approaches:

1. A new `city_id` column was added.
2. Existing cities were assigned IDs using `ROW_NUMBER()` ordered by `city_name`.
3. Foreign keys from `branch`, `employee`, and `warehouse` were temporarily dropped.
4. The primary key was replaced.
5. New `city_id` foreign key columns were added to dependent tables.
6. A `UNIQUE(city_id)` constraint was added so other tables can reference `city_id` independently.

This approach preserves compatibility with both schemas.

---

## 3. Column Renames

Several columns were renamed to match the external team's schema so that their `INSERT` statements would work without modification.

| Table | Old Name | New Name |
|---------|---------|---------|
| employee | employee_phone | phone |
| employee | employee_email | email |
| shipping_company | company_id | shipping_company_id |
| shipping_company | company_name | shipping_company_name |
| shipping_company | company_phone | contact_phone |
| shipping_company | company_email | email |
| supplier | supplier_name | company_name |

---

## 4. Adding Columns from the External Schema

Rather than maintaining parallel table structures, the integrated schema incorporates columns from both teams.

All newly added columns were initially created as nullable to preserve existing data and avoid migration failures.

### Added Columns

#### city

- `country`

#### product

- `sku`
- `barcode`
- `description`
- `weight`
- `status`
- `category_id`

#### branch

- `branch_name`
- `work_id`
- `city_id`

#### employee

- `status`
- `salary`
- `hours_work`
- `city_id`
- `work_id`

#### warehouse

- `work_id`
- `city_id`

#### inventory

- `last_update`

#### shipping_company

- `contract_number`
- `vehicle_type`
- `status`

#### supplier

- `tax_id`
- `payment_terms`
- `website`
- `status`
- `city_id`

#### branch_warehouse

- `delivery_days`
- `is_primary`

---

## 5. Constraint Relaxation

Several `NOT NULL`, `UNIQUE`, and `CHECK` constraints were removed or relaxed across the schema.

### Rationale

The external team's data does not necessarily satisfy all constraints originally defined in our schema.

Potential conflicts include:

- Duplicate phone numbers
- Duplicate email addresses
- Missing values in previously mandatory columns
- Different business rules for numeric limits and dates

Examples of affected constraints include:

- `UNIQUE(phone)`
- `UNIQUE(email)`
- `CHECK(price > 0)`
- `CHECK(capacity > 0)`
- Date validation constraints

Relaxing these constraints ensured a successful restore of both datasets. Data quality rules can be reviewed and reintroduced after integration if desired.

---

## 6. Type Conversions

Several columns required datatype changes to maintain compatibility between schemas.

| Table | Column | Conversion |
|---------|---------|---------|
| product | category | ENUM → VARCHAR(50) |
| warehouse | capacity | INTEGER → NUMERIC(10,0) |
| shipping_company | contact_phone | VARCHAR → NUMERIC(10,0) |
| supplier | phone | VARCHAR → NUMERIC(10,0) |

### Rationale

- ENUM values are restrictive and may reject category values used by the external team.
- Numeric types were required where the external schema stored values as numbers rather than strings.

---

## 7. Inventory Primary Key Reset

The `inventory` table's primary key was dropped and regenerated.

### Process

1. Existing IDs were reassigned using:

```sql
ROW_NUMBER() OVER (ORDER BY ctid)
```

2. A new sequence was created:

```sql
inventory_id_seq
```

3. The foreign key from `supplies` to `inventory` was temporarily removed and later restored.

### Rationale

The external schema uses a surrogate-key approach that conflicted with the original implementation. Rebuilding the IDs produced a clean, contiguous key space while preserving all records.

---

## 8. ID Offset Strategy

To prevent primary key collisions during restoration, all existing IDs in our dataset were shifted upward.

### Offsets Applied

| Entity Type | Offset |
|------------|---------|
| Most tables | +500 |
| Product IDs | +20000 |

### Process

Foreign key enforcement was temporarily bypassed using:

```sql
SET session_replication_role = replica;
```

This allowed parent and child IDs to be updated without intermediate FK violations.

### Rationale

Both databases generated IDs beginning at 1. Without offsets, inserting the external team's data would result in duplicate key errors.

The offset strategy reserves:

- IDs `1–500` for the external team
- IDs `501+` for our data

and

- IDs `1–20000` for external products
- IDs `20001+` for our products

This guarantees collision-free restoration.

---

## 9. branch_warehouse Primary Key Fix

The junction table primary key was redefined as:

```sql
(warehouse_id, branch_id)
```

### Rationale

The previous primary key structure was incompatible with the external schema and did not properly model the many-to-many relationship.

Using a composite primary key:

- Prevents duplicate branch–warehouse relationships
- Aligns with standard junction-table design
- Matches the expectations of the external schema

---

# Views and Queries Documentation

---

# View 1: Inventory_Management

## View Description

The `Inventory_Management` view provides a consolidated overview of products, inventory levels, and warehouse information. It combines data from the `Product`, `Inventory`, and `Warehouse` tables, allowing inventory managers to monitor stock quantities, warehouse locations, storage capacity, and product details in a single view.

### Output

**Screenshot of execution:**

<img width="1495" height="707" alt="צילום מסך 2026-06-09 104006" src="https://github.com/user-attachments/assets/a6f8b52c-51a4-4316-9bde-3c58217cff55" />

---

## Query 1: Products with Low Stock Margin

### Description

This query shows the 10 products that are closest to their minimum stock level. This helps identify items that may soon require restocking.

### Query Code

```sql
SELECT
    product_name,
    quantity,
    min_quantity,
    warehouse_name,
    (quantity - min_quantity) AS stock_margin
FROM Inventory_Management
ORDER BY stock_margin ASC
LIMIT 10;
```

### Output

**Screenshot of execution:**

<img width="952" height="287" alt="image-2" src="https://github.com/user-attachments/assets/cb903501-1a1e-4519-b227-7bb774353c26" />

---

## Query 2: Total Inventory per Warehouse

### Description

This query calculates the total number of items stored in each warehouse by summing inventory quantities. The results are sorted from the warehouse with the highest inventory volume to the lowest.

### Query Code

```sql
SELECT
    warehouse_name,
    SUM(quantity) AS total_items
FROM Inventory_Management
GROUP BY warehouse_name
ORDER BY total_items DESC;
```

### Output

**Screenshot of execution:**

<img width="356" height="285" alt="image-1" src="https://github.com/user-attachments/assets/9f4ced22-d8fe-417f-b618-8bca11fb9f38" />

---

# View 2: Shipment_Tracking

## View Description

The `Shipment_Tracking` view provides a complete overview of shipment operations by combining shipment details with branch, warehouse, and shipping company information. It allows tracking of shipment status, expected and actual arrival dates, and transportation details.

### Output

**Screenshot of execution:**

<img width="1492" height="706" alt="צילום מסך 2026-06-09 104424" src="https://github.com/user-attachments/assets/243c7246-45e4-4f1a-83e1-6d007c38976c" />

---

## Query 1: Delayed Shipments

### Description

This query retrieves shipments whose actual arrival date is later than the expected arrival date. It helps identify delivery delays and monitor logistics performance.

### Query Code

```sql
SELECT
    shipment_id,
    tracking_number,
    branch_name,
    warehouse_name,
    shipping_company_name,
    expected_arrival_date,
    actual_arrival_date
FROM Shipment_Tracking
WHERE actual_arrival_date > expected_arrival_date;
```

### Output

**Screenshot of execution:**

<img width="1239" height="284" alt="image-4" src="https://github.com/user-attachments/assets/7653911d-696a-4ef0-9f1a-a6c8b45f93f2" />

---

## Query 2: Shipments per Shipping Company

### Description

This query counts the number of shipments handled by each shipping company. The results are ordered from the company handling the most shipments to the one handling the fewest.

### Query Code

```sql
SELECT
    shipping_company_name,
    COUNT(*) AS shipments_count
FROM Shipment_Tracking
GROUP BY shipping_company_name
ORDER BY shipments_count DESC;
```

### Output

**Screenshot of execution:**

<img width="404" height="283" alt="image-5" src="https://github.com/user-attachments/assets/71472d5e-8283-4e96-9541-18a1f39f512b" />

---
 
## Phase 4: PL/pgSQL

## Database Adjustments for Step 4

### Description

To support the PL/pgSQL programs developed in Step 4, several modifications were made to the database schema.

These changes were required to enable shipment status tracking, workflow validation, and audit logging within the implemented functions and procedures.

### Added `notes` Column to `shipment`

```sql
ALTER TABLE shipment
    ADD COLUMN IF NOT EXISTS notes TEXT;
```

The `notes` column was added to the `shipment` table to support audit logging.

The `update_shipment_status` procedure appends a timestamped log entry whenever a shipment status changes. This allows the system to keep a history of status updates and optional operator comments directly within the shipment record.

---

### Added `shipment_status_transitions` Table

```sql
CREATE TABLE shipment_status_transitions (
    from_status VARCHAR(50),
    to_status   VARCHAR(50),
    PRIMARY KEY (from_status, to_status)
);
```

This table defines the valid shipment status transitions that are allowed by the business workflow.

Instead of hard-coding status rules inside the procedure, the workflow rules are stored in a dedicated table. This makes the system more flexible and easier to maintain.

---

### Workflow Rules

```sql
INSERT INTO shipment_status_transitions VALUES
('pending',    'shipped'),

('shipped',    'in_transit'),
('shipped',    'delayed'),

('in_transit', 'delivered'),
('in_transit', 'delayed'),

('delayed',    'in_transit');
```

The inserted records define the allowed status transitions:

| Current Status | Allowed Next Status |
|---------------|---------------------|
| pending | shipped |
| shipped | in_transit |
| shipped | delayed |
| in_transit | delivered |
| in_transit | delayed |
| delayed | in_transit |

These workflow rules are used by the `update_shipment_status` procedure to validate every status change before updating a shipment.

If a requested transition does not appear in this table, the procedure raises an exception and prevents the update.

---

### Purpose

These schema modifications were introduced specifically to support:

- `get_shipments_by_status()` function
- `update_shipment_status()` procedure
- Main Program 1

The additions enable workflow validation, status transition control, and shipment audit logging while preserving data integrity.

## Functions

## Function 1: get_shipments_by_status

### Description

The `get_shipments_by_status` function retrieves all shipments that match a given shipment status and returns them through a reference cursor (`REFCURSOR`).

The function first checks whether shipments with the requested status exist in the database. It then displays an informative message indicating the number of matching shipments found. Finally, it opens a cursor containing the shipment details together with information about the associated shipping company.

This function demonstrates the use of:

- Input parameters
- REF CURSOR
- Conditional branching (`IF`)
- Data validation
- Exception handling
- Join operations between tables

---

### Code

```sql
CREATE OR REPLACE FUNCTION get_shipments_by_status(p_status VARCHAR)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    ref         REFCURSOR := 'shipments_by_status_cursor';
    v_count     INT;
BEGIN
    -- Check that at least one shipment exists with this status
    SELECT COUNT(*) INTO v_count
    FROM shipment
    WHERE status = p_status;

    IF v_count = 0 THEN
        RAISE NOTICE 'No shipments found with status "%".', p_status;
    ELSE
        RAISE NOTICE 'Found % shipment(s) with status "%".', v_count, p_status;
    END IF;

    -- Open the ref cursor with the result set
    OPEN ref FOR
        SELECT
            s.shipment_id,
            s.status,
            s.tracking_number,
            s.expected_arrival_date,
            s.actual_arrival_date,
            s.notes,
            sc.shipping_company_name,
            sc.contact_phone,
            sc.vehicle_type
        FROM shipment s
        LEFT JOIN shipping_company sc ON sc.shipping_company_id = s.shipping_company_id
        WHERE s.status = p_status
        ORDER BY s.expected_arrival_date;

    RETURN ref;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'get_shipments_by_status failed: %', SQLERRM;
END;
$$;
```

---

### Output  

**Screenshot of execution:** 

<img width="1076" height="670" alt="function1" src="https://github.com/user-attachments/assets/50c85b6a-2c90-4dfb-96ff-b4ee139fa86d" />

---

## Function 2: get_shipments_by_company

### Description

The `get_shipments_by_company` function retrieves all shipments associated with a specific shipping company and returns them through a reference cursor (`REFCURSOR`).

The function first verifies that the shipping company exists in the database. It then checks whether any shipments are associated with that company. If no company is found or if the company has no shipments, an exception is raised.

For each shipment, the function returns shipment details along with a user-friendly status label generated using a `CASE` expression.

This function demonstrates:

- Input parameters
- REF CURSOR
- `SELECT INTO`
- Conditional branching (`IF`)
- `CASE` expression
- Exception handling
- Join operations between tables

---

### Code

```sql
CREATE OR REPLACE FUNCTION get_shipments_by_company(p_company_id INT)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    ref           REFCURSOR := 'shipments_by_company_cursor';
    v_count       INT;
    v_company_nm  VARCHAR;
BEGIN
    -- Check company exists
    SELECT shipping_company_name INTO v_company_nm
    FROM shipping_company
    WHERE shipping_company_id = p_company_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Shipping company with id % does not exist.', p_company_id;
    END IF;

    -- Count shipments for this company
    SELECT COUNT(*) INTO v_count
    FROM shipment
    WHERE shipping_company_id = p_company_id;

    IF v_count = 0 THEN
        RAISE EXCEPTION 'No shipments found for company "%".', v_company_nm;
    END IF;

    RAISE NOTICE 'Found % shipment(s) for company "%".', v_count, v_company_nm;

    OPEN ref FOR
        SELECT  s.shipment_id,
                s.status,
                s.tracking_number,
                s.expected_arrival_date,
                s.actual_arrival_date,
                sc.shipping_company_name,
                CASE
                    WHEN s.status = 'delivered'  THEN 'completed'
                    WHEN s.status = 'in_transit' THEN 'on the way'
                    WHEN s.status = 'pending'    THEN 'waiting'
                    ELSE                              'cancelled'
                END AS status_label
        FROM shipment s
        JOIN shipping_company sc
             ON sc.shipping_company_id = s.shipping_company_id
        WHERE s.shipping_company_id = p_company_id
        ORDER BY s.expected_arrival_date;

    RETURN ref;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'get_shipments_by_company failed: %', SQLERRM;
END;
$$;
```

---

### Output  

**Screenshot of execution:** 

<img width="1082" height="675" alt="function2" src="https://github.com/user-attachments/assets/fd1d3f40-cd72-4eab-9b3a-6a5ac0906b60" />

---

## Procedures

## Procedure 1: update_shipment_status

### Description

The `update_shipment_status` procedure updates the status of a shipment while enforcing predefined workflow rules stored in the `shipment_status_transitions` table.

The procedure first verifies that the shipment exists and then checks whether the requested status transition is allowed. If the transition is valid, the shipment status is updated. When a shipment is marked as `delivered`, the procedure automatically sets the actual arrival date.

Additionally, an audit log entry containing the timestamp and status change information is appended to the shipment notes. An optional operator note can also be recorded.

This procedure demonstrates:

- Input parameters
- Record variables (`RECORD`)
- Conditional branching (`IF`)
- DML operations (`UPDATE`)
- Workflow validation
- Audit logging
- Exception handling

---

### Code

```sql
CREATE OR REPLACE PROCEDURE update_shipment_status(
    p_shipment_id   INT,
    p_new_status    VARCHAR(50),
    p_operator_note VARCHAR(255) DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_shipment   RECORD;
    v_allowed    INT;
    v_note_text  TEXT;
BEGIN
    -- Fetch and lock the shipment row
    SELECT shipment_id, status, notes, expected_arrival_date
    INTO v_shipment
    FROM shipment
    WHERE shipment_id = p_shipment_id
    FOR UPDATE;

    -- Validate that shipment exists
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Shipment % not found', p_shipment_id;
    END IF;

    -- Check if the status transition is allowed by workflow rules
    SELECT COUNT(*)
    INTO v_allowed
    FROM shipment_status_transitions
    WHERE from_status = v_shipment.status
      AND to_status   = p_new_status;

    -- Reject invalid status transitions
    IF v_allowed = 0 THEN
        RAISE EXCEPTION
            'Invalid status transition: % → %',
            v_shipment.status,
            p_new_status;
    END IF;

    -- Build audit log entry
    v_note_text := format(
        '[%s] Status changed: %s → %s.',
        NOW()::TEXT,
        v_shipment.status,
        p_new_status
    );

    -- Append optional operator note
    IF p_operator_note IS NOT NULL THEN
        v_note_text := v_note_text || ' Note: ' || p_operator_note;
    END IF;

    -- Apply update to shipment
    UPDATE shipment
    SET status = p_new_status,
        actual_arrival_date = CASE
            WHEN p_new_status = 'delivered'
            THEN CURRENT_DATE
            ELSE actual_arrival_date
        END,
        notes = COALESCE(notes || E'\n', '') || v_note_text
    WHERE shipment_id = p_shipment_id;

    -- Success message
    RAISE NOTICE 'Shipment % updated: % → %',
        p_shipment_id,
        v_shipment.status,
        p_new_status;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'update_shipment_status failed: %', SQLERRM;
END;
$$;
```

---

### Output

#### Before execution: 

Before executing the procedure, all displayed shipments were in the pending status.

<img width="1495" height="315" alt="beforeproc1" src="https://github.com/user-attachments/assets/2807b8c6-bae1-4424-b1d8-841dd83adb9a" />


#### After execution:

As shown in the screenshot, the shipment status successfully changed to in_transit after the procedure was executed.

<img width="1490" height="308" alt="afterproc1" src="https://github.com/user-attachments/assets/d7a38490-2c5b-4f6a-8491-2cf6e59d8d83" />

---

## Procedure 2: reassign_shipments

### Description

The `reassign_shipments` procedure transfers all pending shipments from one shipping company to another.

The procedure first validates that both shipping companies exist, verifies that the target company is active, and ensures that the source and target companies are different. It then iterates through all pending shipments assigned to the source company and reassigns them to the target company.

During the reassignment process, each shipment is automatically updated to the `in_transit` status. The procedure also reports the number of shipments that were reassigned.

This procedure demonstrates:

- Input parameters
- Record variables (`RECORD`)
- Implicit cursor loop (`FOR`)
- DML operations (`UPDATE`)
- Conditional branching (`IF`)
- Business rule validation
- Exception handling

---

### Code

```sql
CREATE OR REPLACE PROCEDURE reassign_shipments(
    p_from_company_id  INT,
    p_to_company_id    INT
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_rec          RECORD;
    v_from_name    VARCHAR;
    v_to_name      VARCHAR;
    v_to_status    VARCHAR;
    v_updated      INT := 0;
BEGIN
    -- Check source company exists
    SELECT shipping_company_name INTO v_from_name
    FROM shipping_company
    WHERE shipping_company_id = p_from_company_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Source company with id % does not exist.', p_from_company_id;
    END IF;

    -- Check target company exists and is active
    SELECT shipping_company_name, status
    INTO   v_to_name, v_to_status
    FROM   shipping_company
    WHERE  shipping_company_id = p_to_company_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Target company with id % does not exist.', p_to_company_id;
    END IF;

    IF v_to_status <> 'active' THEN
        RAISE EXCEPTION 'Target company "%" is not active.', v_to_name;
    END IF;

    IF p_from_company_id = p_to_company_id THEN
        RAISE EXCEPTION 'Source and target company cannot be the same.';
    END IF;

    RAISE NOTICE 'Reassigning pending shipments from "%" to "%".',
        v_from_name, v_to_name;

    -- Loop over all pending shipments from the source company
    FOR v_rec IN
        SELECT shipment_id, tracking_number
        FROM shipment
        WHERE shipping_company_id = p_from_company_id
          AND status = 'pending'
        ORDER BY shipment_id
    LOOP
        UPDATE shipment
        SET shipping_company_id = p_to_company_id,
            status = 'in_transit'
        WHERE shipment_id = v_rec.shipment_id;

        v_updated := v_updated + 1;

        RAISE NOTICE 'Shipment #% (tracking: %) reassigned.',
            v_rec.shipment_id, v_rec.tracking_number;
    END LOOP;

    IF v_updated = 0 THEN
        RAISE NOTICE 'No pending shipments found for company "%".', v_from_name;
    ELSE
        RAISE NOTICE '% shipment(s) reassigned from "%" to "%".',
            v_updated, v_from_name, v_to_name;
    END IF;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'reassign_shipments failed: %', SQLERRM;
END;
$$;
```

---

### Output

#### Before execution: 

Before executing the procedure, the shipments belonged to the source shipping company and were waiting to be processed, with a status of pending.

<img width="683" height="232" alt="beforeproc2" src="https://github.com/user-attachments/assets/d914903e-8863-4f20-8912-2d3d99847b4c" />


#### After execution:

After executing the procedure, the shipments were successfully transferred to the target shipping company and their status was updated from pending to in_transit.

<img width="687" height="230" alt="afterproc2" src="https://github.com/user-attachments/assets/93a42ca0-7a65-4ee0-b354-4fa4d4e4c76b" />

---

## Main Programs

## Main Program 1

### Description

This main program tests the functionality of both Function 1 (`get_shipments_by_status`) and Procedure 1 (`update_shipment_status`).

The program first retrieves all shipments with the status `pending` using the function `get_shipments_by_status`. It then updates each shipment to the status `in_transit` using the procedure `update_shipment_status`. Finally, it verifies that the updates were successfully applied.

---

### Code

```sql
BEGIN;

DO $$
DECLARE
    ref            REFCURSOR;
    v_rec          RECORD;
    v_count_before INT := 0;
    v_count_after  INT := 0;
BEGIN
    RAISE NOTICE '=== STEP 1: FETCH PENDING SHIPMENTS (FUNCTION TEST) ===';

    -- Call function
    ref := get_shipments_by_status('pending');

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count_before := v_count_before + 1;

        RAISE NOTICE
            'Pending Shipment -> ID: %, Tracking: %, Company: %, Expected: %',
            v_rec.shipment_id,
            v_rec.tracking_number,
            v_rec.shipping_company_name,
            v_rec.expected_arrival_date;
    END LOOP;

    CLOSE ref;

    RAISE NOTICE 'Total pending shipments found: %', v_count_before;

    -- If nothing to process, stop test
    IF v_count_before = 0 THEN
        RAISE NOTICE 'No pending shipments. Test finished.';
        RETURN;
    END IF;

    RAISE NOTICE '=== STEP 2: UPDATING SHIPMENTS (PROCEDURE TEST) ===';

    -- Call procedure for each pending shipment
    FOR v_rec IN
        SELECT shipment_id FROM shipment WHERE status = 'pending'
    LOOP
        CALL update_shipment_status(
            v_rec.shipment_id,
            'in_transit',
            'Main test program execution'
        );
    END LOOP;

    RAISE NOTICE '=== STEP 3: VERIFY UPDATES ===';

    -- Verify: count remaining pending (should be 0)
    SELECT COUNT(*)
    INTO v_count_after
    FROM shipment
    WHERE status = 'pending';

    RAISE NOTICE 'Pending shipments after update: %', v_count_after;

    IF v_count_after = 0 THEN
        RAISE NOTICE 'SUCCESS: All pending shipments were updated.';
    ELSE
        RAISE NOTICE 'WARNING: Some shipments were not updated.';
    END IF;
END;
$$;

ROLLBACK;
```

---

## Main Program 2

### Description

This main program tests the functionality of both Function 2 (`get_shipments_by_company`) and Procedure 2 (`reassign_shipments`).

The program first retrieves all shipments associated with a specific shipping company using the function `get_shipments_by_company`. It then displays the shipment details, including their tracking number, current status, and status label.

Next, the program executes the `reassign_shipments` procedure, which transfers all pending shipments from the source shipping company to a target shipping company and updates their status to `in_transit`.

---

### Code

```sql
DO $$
DECLARE
    v_from_company  INT := 1;
    v_to_company    INT := 10;

    ref             REFCURSOR;
    v_rec           RECORD;
    v_count         INT := 0;
BEGIN
    -- =========================================================
    -- Part 1: List shipments for company using function
    -- =========================================================
    RAISE NOTICE '=== Step 1: Shipments for company % ===', v_from_company;

    ref := get_shipments_by_company(v_from_company);

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count := v_count + 1;

        RAISE NOTICE 'Shipment #% | status: % | tracking: % | label: %',
            v_rec.shipment_id,
            v_rec.status,
            v_rec.tracking_number,
            v_rec.status_label;
    END LOOP;

    CLOSE ref;

    RAISE NOTICE 'Total shipments found: %', v_count;

    -- =========================================================
    -- Part 2: Reassign pending shipments using procedure
    -- =========================================================
    RAISE NOTICE
        '=== Step 2: Reassigning pending shipments from company % to company % ===',
        v_from_company,
        v_to_company;

    CALL reassign_shipments(v_from_company, v_to_company);

    RAISE NOTICE '=== Done ===';

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'main_program2 failed: %', SQLERRM;
END;
$$;
```

---

## Triggers

## Trigger 1: check_inventory_quantity

### Description

The `check_inventory_quantity` trigger function validates inventory records before they are inserted into the database.

The function checks whether the quantity of the new inventory record is greater than zero. If the quantity is zero or negative, the insert operation is blocked and a descriptive exception is raised. The exception includes the product name and product ID to help identify the problematic record.

---

### Code

```sql
CREATE OR REPLACE FUNCTION check_inventory_quantity()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_product_name VARCHAR;
BEGIN
    -- Check if the quantity is 0 or negative
    IF NEW.quantity <= 0 THEN

        -- Fetch the product name using the product_id from the new record
        SELECT product_name INTO v_product_name
        FROM product
        WHERE product_id = NEW.product_id;

        -- Block the insert and return a descriptive error message
        RAISE EXCEPTION
            'Cannot add inventory for product "%" (id: %) — quantity must be greater than 0 (got: %)',
            v_product_name, NEW.product_id, NEW.quantity;

    END IF;

    -- Allow the insert to proceed
    RETURN NEW;
END;
$$;
-- FUNCTION: public.check_inventory_quantity()

-- DROP FUNCTION IF EXISTS public.check_inventory_quantity();

CREATE OR REPLACE FUNCTION public.check_inventory_quantity()
    RETURNS trigger
    LANGUAGE 'plpgsql'
    COST 100
    VOLATILE NOT LEAKPROOF
AS $BODY$
DECLARE
    v_product_name VARCHAR;  -- stores the product name for the error message
BEGIN
    -- Check if the quantity is 0 or negative
    IF NEW.quantity <= 0 THEN

        -- Fetch the product name using the product_id from the new record
        SELECT product_name INTO v_product_name
        FROM product
        WHERE product_id = NEW.product_id;

        -- Block the insert and return a descriptive error message
        RAISE EXCEPTION
            'Cannot add inventory for product "%" (id: %) — quantity must be greater than 0 (got: %)',
            v_product_name, NEW.product_id, NEW.quantity;

    END IF;

    -- Allow the insert to proceed
    RETURN NEW;
END;
$BODY$;

ALTER FUNCTION public.check_inventory_quantity()
    OWNER TO chaya;
```
---


### Execution

To verify the trigger functionality, two different `INSERT` operations were executed.

#### Valid Insert

The following query inserts a new inventory record with a positive quantity value:

```sql
INSERT INTO inventory (quantity, shelf_location, status, min_quantity, warehouse_id, product_id, last_update)
VALUES (10, 'A-1-1', 'in_stock', 5, 501, 14, CURRENT_DATE);
```

Since the quantity is greater than zero, the trigger allows the insertion to proceed successfully.

<img width="620" height="171" alt="trigger1" src="https://github.com/user-attachments/assets/4a2de665-ab75-4f74-bdd0-5922462b5d3e" />

#### Invalid Insert

The following query attempts to insert an inventory record with a quantity value of `0`:

```sql
INSERT INTO inventory (quantity, shelf_location, status, min_quantity, warehouse_id, product_id, last_update)
VALUES (0, 'A-1-1', 'out_of_stock', 5, 501, 14, CURRENT_DATE);
```

Because the quantity is not greater than zero, the trigger blocks the operation and raises an exception.

<img width="599" height="331" alt="trigger1error" src="https://github.com/user-attachments/assets/c813edc0-9679-4b41-a92e-98d5c47abd2b" />

#### Result

The trigger successfully enforces the inventory validation rule by preventing the insertion of records with invalid quantity values while allowing valid records to be inserted into the database.

---

## Trigger 2: fn_prevent_salary_raise

### Description

The `prevent_salary_raise` trigger function validates salary updates before they are applied to employee records.

The function checks whether the new salary is higher than the current salary. If so, it calculates the percentage increase. When the increase exceeds 50%, the update operation is blocked and a descriptive exception is raised.

The exception includes the employee's name, the attempted raise percentage, and both the old and new salary values.

---

### Code

```sql
CREATE OR REPLACE FUNCTION prevent_salary_raise()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_raise_pct NUMERIC;
BEGIN
    -- Only check when the new salary is higher than the old salary
    IF NEW.salary > OLD.salary THEN

        -- Calculate the percentage increase
        v_raise_pct := ((NEW.salary - OLD.salary) / OLD.salary) * 100;

        -- Block the update if the raise exceeds 50%
        IF v_raise_pct > 50 THEN
            RAISE EXCEPTION 
                'Cannot raise salary of "% %" by more than 50 percent — attempted raise: % percent (% -> %)',
                OLD.first_name, OLD.last_name,
                ROUND(v_raise_pct, 2),
                OLD.salary, NEW.salary;
        END IF;

    END IF;

    -- Allow the update to proceed
    RETURN NEW;
END;
$$;
-- FUNCTION: public.prevent_salary_raise()

-- DROP FUNCTION IF EXISTS public.prevent_salary_raise();

CREATE OR REPLACE FUNCTION public.prevent_salary_raise()
    RETURNS trigger
    LANGUAGE 'plpgsql'
    COST 100
    VOLATILE NOT LEAKPROOF
AS $BODY$
DECLARE
    v_raise_pct NUMERIC;  -- stores the calculated raise percentage
BEGIN
    -- Only check when the new salary is higher than the old salary
    IF NEW.salary > OLD.salary THEN

        -- Calculate the percentage increase
        v_raise_pct := ((NEW.salary - OLD.salary) / OLD.salary) * 100;

        -- Block the update if the raise exceeds 50%
        IF v_raise_pct > 50 THEN
            RAISE EXCEPTION 
                'Cannot raise salary of "% %" by more than 50 percent — attempted raise: % percent (% -> %)',
                OLD.first_name, OLD.last_name, 
                ROUND(v_raise_pct, 2),
                OLD.salary, NEW.salary;
        END IF;

    END IF;

    -- Allow the update to proceed
    RETURN NEW;
END;
$BODY$;

ALTER FUNCTION public.prevent_salary_raise()
    OWNER TO chaya;
```
---

### Execution

To verify the trigger functionality, two different `UPDATE` operations were executed.

#### Valid Salary Update

The following query increases an employee's salary by less than 50%:

```sql
UPDATE employee
SET salary = 9000
WHERE employee_id = 1;
```

Since the salary increase is below the 50% limit, the trigger allows the update to proceed successfully.

#### Before

<img width="416" height="58" alt="trigger2before" src="https://github.com/user-attachments/assets/bdfa562c-bb05-4974-befa-9190ce94670b" />

#### After

<img width="413" height="52" alt="trigger2after" src="https://github.com/user-attachments/assets/d7a9ead6-c695-4024-ae83-8efe9c4a913f" />


#### Invalid Salary Update

The following query attempts to increase an employee's salary by more than 50%:

```sql
UPDATE employee
SET salary = 20000
WHERE employee_id = 1;
```

Because the salary increase exceeds the allowed limit, the trigger blocks the update and raises an exception.

<img width="589" height="302" alt="trigger2error" src="https://github.com/user-attachments/assets/09e7a84c-9ee8-4021-82c5-2259a6d37d05" />

#### Result

The trigger successfully enforces the salary increase policy by preventing excessive salary raises while allowing reasonable salary updates to be applied.

---

# Phase 5: Application Development & User Interface

## Overview

In Phase 5, the database system was extended into a complete web application for managing the Footwear Supply Chain system.

The application provides a user-friendly graphical interface that allows users to interact with the database without writing SQL queries. Through the web interface, users can manage suppliers, products, warehouses, branches, employees, inventory records, shipping companies, shipments, and all supporting entities.

The system integrates all database functionality developed in previous phases, including:

- CRUD operations (Create, Read, Update, Delete)
- Views
- PL/pgSQL Functions
- PL/pgSQL Procedures
- Business Logic Validation
- Trigger Enforcement
- Dashboard Analytics
- Real-Time Database Updates

The application serves as a complete logistics management platform for retail footwear supply chain operations.

---

## Technologies Used

### Backend

The backend was implemented using:

- Python
- FastAPI
- PostgreSQL
- psycopg2
- Uvicorn

Responsibilities:

- Database communication
- API endpoints
- Business logic execution
- Function and procedure invocation
- Data validation
- Error handling

---

### Frontend

The user interface was implemented using:

- HTML5
- CSS3
- JavaScript
- Tailwind CSS

Responsibilities:

- Responsive user interface
- Dynamic forms
- CRUD operations
- Dashboard presentation
- Analytics display
- Modal dialogs
- User notifications

---

## System Architecture

```text
Frontend (HTML + CSS + JavaScript)
                |
                v
        FastAPI Backend
                |
                v
          PostgreSQL
```

The frontend communicates with the FastAPI backend through REST API endpoints.

The backend performs database operations and returns JSON responses that are dynamically rendered in the user interface.

---

# Running the Application

## 1. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## 2. Install Requirements

```bash
pip install -r requirements.txt
```

---

## 3. Configure PostgreSQL Connection

Update the database connection details inside:

```text
backend/database.py
```

Example:

```python
DB_HOST = "localhost"
DB_NAME = "FootwearDB"
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_PORT = "5432"
```

---

## 4. Start PostgreSQL

Ensure PostgreSQL is running and the database has been restored from the latest backup.

---

## 5. Run the Backend

Navigate to the backend folder:

```bash
cd backend
```

Run:

```bash
uvicorn main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```
---

# Main Dashboard

The dashboard provides a high-level overview of the logistics system.

Displayed information includes:

- Total Products
- Total Suppliers
- Total Warehouses
- Total Employees
- Total Shipments
- Total Shipping Companies

In addition, shipment statistics are visualized through charts showing shipment distribution by status.

### Screenshot

<img width="1920" height="865" alt="dashboardscreen" src="https://github.com/user-attachments/assets/0e100a27-e5b6-4288-8c17-db3eaff31177" />

---

# Generic Entity Management Pages

Most entities in the system follow a common management pattern.

Each page provides:

- Table view of existing records
- Add new record
- Update existing record
- Delete existing record
- Success and error notifications

Examples:

- Branches
- Suppliers
- Warehouses
- Employees
- Products
- Inventory
- Shipping Companies
- Cities

### Screenshot

<img width="1913" height="871" alt="generaltable" src="https://github.com/user-attachments/assets/cd36311c-b48f-4098-bb18-0a269e022f3d" />

---

# Add Record Functionality

Users can create new records directly through modal forms.

When the user clicks the **Add** button:

1. A modal window opens.
2. The user enters the required information.
3. The data is validated.
4. The request is sent to FastAPI.
5. A new database record is created.
6. The table refreshes automatically.

### Example: Add Branch

The user enters:

- Branch Name
- Address
- Phone
- City
- Opening Date
- Work ID

After clicking **Save**, the new branch is inserted into the database and immediately appears in the table.

### Screenshot

<img width="1920" height="871" alt="addingbranch" src="https://github.com/user-attachments/assets/2ac50e48-ed44-410f-ac28-22d982cfdca8" />

---

# Successful Record Creation

After a successful insertion:

- A success notification is displayed.
- The total record count is updated.
- The new record becomes visible in the table.

This provides immediate feedback to the user that the operation was completed successfully.

### Screenshot

<img width="1920" height="861" alt="branchadded" src="https://github.com/user-attachments/assets/5b00b93c-42e1-435f-af15-dfd009ffc42f" />

---

# Update Record Functionality

Users can update existing records through dedicated update dialogs.

The update process:

1. Enter the record ID.
2. Existing data is loaded automatically.
3. Fields become editable.
4. Changes are submitted.
5. Database record is updated.
6. Updated information is reflected immediately.

### Example: Update Shipping Company

The update screen automatically retrieves all company details and allows editing fields such as:

- Company Name
- Phone
- Email
- Vehicle Type
- Status
- Contract Number

### Screenshot

<img width="1903" height="856" alt="updateshippingcompany" src="https://github.com/user-attachments/assets/1bcc7b92-6693-4d13-bc3b-496f6ab024d9" />

---

# Successful Record Update

After a successful update:

- A confirmation message is displayed.
- The table data is refreshed.
- Updated values are visible immediately.

### Screenshot

<img width="1910" height="860" alt="companyupdated" src="https://github.com/user-attachments/assets/f3531a71-a300-4761-8237-25bd9d3616a1" />

---

# Delete Record Functionality

Records can be removed from the system through delete dialogs.

The deletion process:

1. User enters the record ID.
2. Confirmation is requested.
3. Backend performs deletion.
4. Table refreshes automatically.

This functionality supports efficient data cleanup while maintaining database integrity.

### Example: Delete Shipment

### Screenshot

<img width="1883" height="856" alt="deletingshipment" src="https://github.com/user-attachments/assets/902fbd69-a017-406d-8a1f-29a5d93dcff3" />

---

# Successful Record Deletion

After deletion:

- A success notification appears.
- Record counters are updated.
- The deleted record no longer appears in the table.

### Screenshot

<img width="1910" height="855" alt="shipmentdeleted" src="https://github.com/user-attachments/assets/b360d796-0b1a-4501-8b6c-76678ceae3ec" />

---

# Analytics Dashboard

A dedicated analytics page was developed to expose database insights generated by SQL queries, functions, and procedures.

The page allows users to execute advanced business analytics directly from the UI.

Supported analytics include:

- Shipments By Status
- Shipments By Company
- Top Product Category Per Region
- Employees Hired Per Year

The results are displayed in dynamic tables for easy interpretation.

### Screenshot

<img width="1546" height="865" alt="analytics" src="https://github.com/user-attachments/assets/530302e5-22bb-4f6f-9e6d-4508c89e80c9" />

---

# Function 1 Integration - Shipments By Status

This feature integrates the PL/pgSQL function:

```sql
get_shipments_by_status()
```

Users select a shipment status from the interface.

The backend invokes the database function and displays:

- Shipment ID
- Status
- Tracking Number
- Shipping Company
- Vehicle Type

This demonstrates direct integration between the UI and database functions.

### Screenshot

<img width="1437" height="863" alt="function1usage" src="https://github.com/user-attachments/assets/f4bea188-b884-4db9-be04-0dec2da9c166" />

---

# Function 2 Integration - Shipments By Company

This feature integrates the PL/pgSQL function:

```sql
get_shipments_by_company()
```

Users enter a shipping company ID.

The backend executes the function and displays:

- Shipment ID
- Shipment Status
- Tracking Number
- Company Name
- Human-readable Status Label

### Screenshot

<img width="1437" height="866" alt="function2usage" src="https://github.com/user-attachments/assets/a55c9381-51a0-4049-a744-46804ebd1372" />

---

# Procedure Integration - Update Shipment Status

This feature integrates the PL/pgSQL procedure:

```sql
update_shipment_status()
```

Workflow:

1. User selects a shipment.
2. User chooses a new valid status.
3. Optional note is entered.
4. Backend calls the stored procedure.
5. Workflow rules are validated.
6. Shipment status is updated.

The procedure automatically:

- Enforces allowed status transitions
- Updates shipment status
- Updates arrival date when required
- Appends audit logs

### Screenshot

<img width="632" height="516" alt="procedureusage" src="https://github.com/user-attachments/assets/5feed6d7-2a3b-4e97-a371-5a0120e83df6" />

---

# Procedure Execution Result

After successful execution:

- Updated shipment information is displayed.
- New status becomes visible.
- Tracking information is shown.
- Confirmation message is presented.

### Screenshot

<img width="642" height="315" alt="procedureworked" src="https://github.com/user-attachments/assets/b7670fc7-e746-4d88-b40d-dcdb22ed5a6d" />

---

# Summary

Phase 5 transformed the database project into a fully operational logistics management application.

The completed system provides:

- Full CRUD support
- Real-time interaction with PostgreSQL
- Integration of database functions and procedures
- Analytics and reporting capabilities
- Responsive user interface
- Business workflow enforcement
- User-friendly data visualization

The result is a complete Footwear Supply Chain Management System that combines database engineering, backend development, and modern web application design into a single integrated solution.
