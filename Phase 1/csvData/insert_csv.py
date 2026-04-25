import csv
import os

import psycopg2
from psycopg2.extras import execute_batch

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "csvData")
CLEAR_BEFORE_INSERT = os.getenv("CLEAR_BEFORE_INSERT", "0") == "1"
TABLE_ORDER = [
    "CITY",
    "SUPPLIER",
    "PRODUCT",
    "SHIPPINGCOMPANY",
    "BRANCH",
    "EMPLOYEE",
    "WAREHOUSE",
    "INVENTORY",
    "SUPPLIESBRANCH",
    "TRANSPORTSFROM",
    "SUPPLIES",
]


def n(value):
    if value is None:
        return None
    v = value.strip()
    return None if not v or v.upper() == "NULL" else v


def fetch_set(cur, query):
    cur.execute(query)
    values = set()
    for (value,) in cur.fetchall():
        if value is None:
            continue
        values.add(str(value).strip())
    return values


def fetch_max_id(cur, table, col):
    cur.execute(f"SELECT COALESCE(MAX({col}), 0) FROM {table}")
    return int(cur.fetchone()[0])


def build_sequential_id_map(rows, id_index, current_max):
    """Map source IDs to sequential IDs starting after current_max"""
    source_ids = sorted({int(row[id_index]) for row in rows})
    # Start from current_max + 1 and assign sequentially
    return {source_id: current_max + i for i, source_id in enumerate(source_ids, start=1)}


def unique_with_suffix(value, used_set):
    candidate = value
    i = 2
    while candidate in used_set:
        candidate = f"{value} #{i}"
        i += 1
    used_set.add(candidate)
    return candidate


def next_phone(start_value, used_set):
    nvalue = int(start_value)
    if nvalue < 500000000:
        nvalue = 500000000
    while True:
        candidate = f"{nvalue:010d}"
        if candidate.startswith("05") and candidate not in used_set:
            used_set.add(candidate)
            return candidate
        nvalue += 1


def next_email(email, used_set):
    local, domain = email.split("@", 1)
    candidate = email
    i = 2
    while candidate in used_set:
        trimmed = local[: max(1, 12 - len(str(i)))]
        candidate = f"{trimmed}{i}@{domain}"
        i += 1
    used_set.add(candidate)
    return candidate


def next_zip(zip_code, used_set):
    parts = (zip_code or "").split("-")
    try:
        left = int(parts[0]) if len(parts) > 0 and parts[0].isdigit() else 1000
        right = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 1000
    except ValueError:
        left, right = 1000, 1000

    while True:
        candidate = f"{left:04d}-{right:04d}"
        if candidate not in used_set:
            used_set.add(candidate)
            return candidate
        right += 1
        if right > 9999:
            right = 1000
            left += 1
        if left > 9999:
            left = 1000


def remap_for_append(rows, cur):
    city_names_used = fetch_set(cur, "SELECT city_name FROM city")
    zip_used = fetch_set(cur, "SELECT zipcode FROM city")

    supplier_phone_used = fetch_set(cur, "SELECT phone FROM supplier")
    supplier_email_used = fetch_set(cur, "SELECT email FROM supplier")

    product_name_used = fetch_set(cur, "SELECT product_name FROM product")

    company_name_used = fetch_set(cur, "SELECT company_name FROM shippingcompany")
    company_phone_used = fetch_set(cur, "SELECT company_phone FROM shippingcompany")
    company_email_used = fetch_set(cur, "SELECT company_email FROM shippingcompany")

    branch_phone_used = fetch_set(cur, "SELECT phone FROM branch")

    employee_phone_used = fetch_set(cur, "SELECT employee_phone FROM employee")
    employee_email_used = fetch_set(cur, "SELECT employee_email FROM employee")

    warehouse_name_used = fetch_set(cur, "SELECT warehouse_name FROM warehouse")

    supplier_id_map = build_sequential_id_map(
        rows["SUPPLIER"],
        0,
        fetch_max_id(cur, "supplier", "supplier_id"),
    )
    product_id_map = build_sequential_id_map(
        rows["PRODUCT"],
        0,
        fetch_max_id(cur, "product", "product_id"),
    )
    company_id_map = build_sequential_id_map(
        rows["SHIPPINGCOMPANY"],
        0,
        fetch_max_id(cur, "shippingcompany", "company_id"),
    )
    branch_id_map = build_sequential_id_map(
        rows["BRANCH"],
        0,
        fetch_max_id(cur, "branch", "branch_id"),
    )
    employee_id_map = build_sequential_id_map(
        rows["EMPLOYEE"],
        0,
        fetch_max_id(cur, "employee", "employee_id"),
    )
    warehouse_id_map = build_sequential_id_map(
        rows["WAREHOUSE"],
        0,
        fetch_max_id(cur, "warehouse", "warehouse_id"),
    )
    inventory_id_map = build_sequential_id_map(
        rows["INVENTORY"],
        0,
        fetch_max_id(cur, "inventory", "inventory_id"),
    )
    existing_supplier_ids = {int(v) for v in fetch_set(cur, "SELECT supplier_id FROM supplier")}
    existing_inventory_ids = {int(v) for v in fetch_set(cur, "SELECT inventory_id FROM inventory")}
    city_name_map = {}

    available_supplier_targets = sorted(set(supplier_id_map.values()) | existing_supplier_ids)
    available_inventory_targets = sorted(set(inventory_id_map.values()) | existing_inventory_ids)

    def map_supplier_reference(source_supplier_id):
        source_id = int(source_supplier_id)
        if source_id in supplier_id_map:
            return supplier_id_map[source_id]
        if source_id in existing_supplier_ids:
            return source_id
        if not available_supplier_targets:
            raise ValueError("No supplier IDs available to map SUPPLIES rows")
        return available_supplier_targets[(source_id - 1) % len(available_supplier_targets)]

    def map_inventory_reference(source_inventory_id):
        source_id = int(source_inventory_id)
        if source_id in inventory_id_map:
            return inventory_id_map[source_id]
        if source_id in existing_inventory_ids:
            return source_id
        if not available_inventory_targets:
            raise ValueError("No inventory IDs available to map SUPPLIES rows")
        return available_inventory_targets[(source_id - 1) % len(available_inventory_targets)]

    new_city = []
    for city_name, zipcode, region in rows["CITY"]:
        mapped_name = unique_with_suffix(city_name, city_names_used)
        mapped_zip = next_zip(zipcode, zip_used)
        city_name_map[city_name] = mapped_name
        new_city.append((mapped_name, mapped_zip, region))
    rows["CITY"] = new_city

    new_supplier = []
    for supplier_id, supplier_name, contact_person, phone, email, supplier_address in rows["SUPPLIER"]:
        mapped_id = supplier_id_map[int(supplier_id)]
        mapped_phone = next_phone(phone, supplier_phone_used)
        mapped_email = next_email(email, supplier_email_used)
        new_supplier.append((mapped_id, supplier_name, contact_person, mapped_phone, mapped_email, supplier_address))
    rows["SUPPLIER"] = new_supplier

    new_product = []
    for product_id, product_name, category, size_range, price in rows["PRODUCT"]:
        mapped_id = product_id_map[int(product_id)]
        mapped_name = unique_with_suffix(product_name, product_name_used)
        new_product.append((mapped_id, mapped_name, category, size_range, price))
    rows["PRODUCT"] = new_product

    new_company = []
    for company_id, company_name, company_phone, company_email, service_regions in rows["SHIPPINGCOMPANY"]:
        mapped_id = company_id_map[int(company_id)]
        mapped_name = unique_with_suffix(company_name, company_name_used)
        mapped_phone = next_phone(company_phone, company_phone_used)
        mapped_email = next_email(company_email, company_email_used)
        new_company.append((mapped_id, mapped_name, mapped_phone, mapped_email, service_regions))
    rows["SHIPPINGCOMPANY"] = new_company

    new_branch = []
    for branch_id, branch_address, phone, opening_date, city_name in rows["BRANCH"]:
        mapped_id = branch_id_map[int(branch_id)]
        mapped_phone = next_phone(phone, branch_phone_used)
        mapped_city = city_name_map[city_name]
        new_branch.append((mapped_id, branch_address, mapped_phone, opening_date, mapped_city))
    rows["BRANCH"] = new_branch

    new_employee = []
    for (
        employee_id,
        first_name,
        last_name,
        employee_phone,
        employee_email,
        hire_date,
        branch_id,
        city_name,
    ) in rows["EMPLOYEE"]:
        mapped_id = employee_id_map[int(employee_id)]
        mapped_phone = next_phone(employee_phone, employee_phone_used)
        mapped_email = next_email(employee_email, employee_email_used)
        mapped_branch = branch_id_map[int(branch_id)]
        mapped_city = city_name_map[city_name]
        new_employee.append(
            (
                mapped_id,
                first_name,
                last_name,
                mapped_phone,
                mapped_email,
                hire_date,
                mapped_branch,
                mapped_city,
            )
        )
    rows["EMPLOYEE"] = new_employee

    new_warehouse = []
    for warehouse_id, warehouse_name, capacity, employee_id, city_name in rows["WAREHOUSE"]:
        mapped_id = warehouse_id_map[int(warehouse_id)]
        mapped_name = unique_with_suffix(warehouse_name, warehouse_name_used)
        mapped_employee = employee_id_map[int(employee_id)]
        mapped_city = city_name_map[city_name]
        new_warehouse.append((mapped_id, mapped_name, capacity, mapped_employee, mapped_city))
    rows["WAREHOUSE"] = new_warehouse

    new_inventory = []
    for inventory_id, quantity, shelf_location, status, min_quantity, warehouse_id, product_id in rows["INVENTORY"]:
        mapped_id = inventory_id_map[int(inventory_id)]
        mapped_warehouse = warehouse_id_map[int(warehouse_id)]
        mapped_product = product_id_map[int(product_id)]
        new_inventory.append((mapped_id, quantity, shelf_location, status, min_quantity, mapped_warehouse, mapped_product))
    rows["INVENTORY"] = new_inventory

    rows["SUPPLIESBRANCH"] = [
        (branch_id_map[int(branch_id)], warehouse_id_map[int(warehouse_id)])
        for branch_id, warehouse_id in rows["SUPPLIESBRANCH"]
    ]

    rows["TRANSPORTSFROM"] = [
        (warehouse_id_map[int(warehouse_id)], company_id_map[int(company_id)])
        for warehouse_id, company_id in rows["TRANSPORTSFROM"]
    ]

    rows["SUPPLIES"] = [
        (delivery_time, map_supplier_reference(supplier_id), map_inventory_reference(inventory_id))
        for delivery_time, supplier_id, inventory_id in rows["SUPPLIES"]
    ]


CSV_FILES = {t: os.path.join(DATA_DIR, f"{t}.csv") for t in TABLE_ORDER}


conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5432"),
    user=os.getenv("DB_USER_SECRET", "DBProject"),
    password=os.getenv("DB_PASSWORD_SECRET", "Tamark05"),
    dbname=os.getenv("DB_NAME_SECRET", "MiniProjectDB"),
)

rows = {t: [] for t in TABLE_ORDER}

for t in TABLE_ORDER:
    with open(CSV_FILES[t], newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames:
            reader.fieldnames = [name.lstrip("\ufeff").strip() if name else name for name in reader.fieldnames]
        for r in reader:
            if t == "CITY":
                rows[t].append((n(r["city_name"]), n(r["zipCode"]), n(r["region"])))
            elif t == "SUPPLIER":
                rows[t].append(
                    (
                        n(r["supplier_id"]),
                        n(r["supplier_name"]),
                        n(r["contact_person"]),
                        n(r["phone"]),
                        n(r["email"]),
                        n(r["supplier_address"]),
                    )
                )
            elif t == "PRODUCT":
                rows[t].append(
                    (
                        n(r["product_id"]),
                        n(r["product_name"]),
                        n(r["category"]),
                        n(r["size_range"]),
                        n(r["price"]),
                    )
                )
            elif t == "SHIPPINGCOMPANY":
                rows[t].append(
                    (
                        n(r["company_id"]),
                        n(r["company_name"]),
                        n(r["company_phone"]),
                        n(r["company_email"]),
                        n(r["service_regions"]),
                    )
                )
            elif t == "BRANCH":
                rows[t].append(
                    (
                        n(r["branch_id"]),
                        n(r["branch_address"]),
                        n(r["phone"]),
                        n(r["opening_date"]),
                        n(r["city_name"]),
                    )
                )
            elif t == "EMPLOYEE":
                rows[t].append(
                    (
                        n(r["employee_id"]),
                        n(r["first_name"]),
                        n(r["last_name"]),
                        n(r["employee_phone"]),
                        n(r["employee_email"]),
                        n(r["hire_date"]),
                        n(r["branch_id"]),
                        n(r["city_name"]),
                    )
                )
            elif t == "WAREHOUSE":
                rows[t].append(
                    (
                        n(r["warehouse_id"]),
                        n(r["warehouse_name"]),
                        n(r["capacity"]),
                        n(r["employee_id"]),
                        n(r["city_name"]),
                    )
                )
            elif t == "INVENTORY":
                rows[t].append(
                    (
                        n(r["inventory_id"]),
                        n(r["quantity"]),
                        n(r["shelf_location"]),
                        n(r["status"]),
                        n(r["min_quantity"]),
                        n(r["warehouse_id"]),
                        n(r["product_id"]),
                    )
                )
            elif t == "SUPPLIESBRANCH":
                rows[t].append((n(r["branch_id"]), n(r["warehouse_id"])))
            elif t == "TRANSPORTSFROM":
                rows[t].append((n(r["warehouse_id"]), n(r["company_id"])))
            elif t == "SUPPLIES":
                rows[t].append((n(r["delivery_time"]), n(r["supplier_id"]), n(r["inventory_id"])))

sql = {
    "CITY": "INSERT INTO CITY (city_name, zipCode, region) VALUES (%s, %s, %s)",
    "SUPPLIER": "INSERT INTO SUPPLIER (supplier_id, supplier_name, contact_person, phone, email, supplier_address) VALUES (%s, %s, %s, %s, %s, %s)",
    "PRODUCT": "INSERT INTO PRODUCT (product_id, product_name, category, size_range, price) VALUES (%s, %s, %s::category_type, %s::jsonb, %s)",
    "SHIPPINGCOMPANY": "INSERT INTO SHIPPINGCOMPANY (company_id, company_name, company_phone, company_email, service_regions) VALUES (%s, %s, %s, %s, %s::jsonb)",
    "BRANCH": "INSERT INTO BRANCH (branch_id, branch_address, phone, opening_date, city_name) VALUES (%s, %s, %s, %s, %s)",
    "EMPLOYEE": "INSERT INTO EMPLOYEE (employee_id, first_name, last_name, employee_phone, employee_email, hire_date, branch_id, city_name) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
    "WAREHOUSE": "INSERT INTO WAREHOUSE (warehouse_id, warehouse_name, capacity, employee_id, city_name) VALUES (%s, %s, %s, %s, %s)",
    "INVENTORY": "INSERT INTO INVENTORY (inventory_id, quantity, shelf_location, status, min_quantity, warehouse_id, product_id) VALUES (%s, %s, %s, %s::status_type, %s, %s, %s)",
    "SUPPLIESBRANCH": "INSERT INTO SUPPLIESBRANCH (branch_id, warehouse_id) VALUES (%s, %s)",
    "TRANSPORTSFROM": "INSERT INTO TRANSPORTSFROM (warehouse_id, company_id) VALUES (%s, %s)",
    "SUPPLIES": "INSERT INTO SUPPLIES (delivery_time, supplier_id, inventory_id) VALUES (%s, %s, %s)",
}

with conn:
    with conn.cursor() as cur:
        if CLEAR_BEFORE_INSERT:
            cur.execute(
                """
                TRUNCATE TABLE
                    SUPPLIES,
                    TRANSPORTSFROM,
                    SUPPLIESBRANCH,
                    INVENTORY,
                    WAREHOUSE,
                    EMPLOYEE,
                    BRANCH,
                    SHIPPINGCOMPANY,
                    PRODUCT,
                    SUPPLIER,
                    CITY
                RESTART IDENTITY CASCADE
                """
            )
        else:
            # Always remap when appending so reruns never collide with existing unique values.
            remap_for_append(rows, cur)
        for t in TABLE_ORDER:
            if rows[t]:
                execute_batch(cur, sql[t], rows[t], page_size=500)

conn.close()
print("Done")
