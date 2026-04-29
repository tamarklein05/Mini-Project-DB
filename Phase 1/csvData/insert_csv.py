import csv
import os

import psycopg2
from psycopg2.extras import execute_batch

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "csvData")
CLEAR_BEFORE_INSERT = False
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


def fetch_rows(cur, query):
    cur.execute(query)
    return {
        tuple(None if value is None else str(value).strip() for value in row)
        for row in cur.fetchall()
    }


def make_reference_mapper(primary_map, existing_ids, fallback_targets, empty_message):
    source_keys = sorted(primary_map)

    def mapper(source_value):
        source_id = int(source_value)
        if source_id in primary_map:
            return primary_map[source_id]
        if not source_keys:
            raise ValueError(empty_message)
        return primary_map[source_keys[(source_id - 1) % len(source_keys)]]

    return mapper


def reserve_unique_pair(first_value, second_value, used_pairs, first_pool, second_pool, error_message):
    candidate_first = [first_value] + [value for value in first_pool if value != first_value]
    candidate_second = [second_value] + [value for value in second_pool if value != second_value]
    for first_candidate in candidate_first:
        for second_candidate in candidate_second:
            pair = (str(first_candidate), str(second_candidate))
            if pair not in used_pairs:
                used_pairs.add(pair)
                return first_candidate, second_candidate
    raise ValueError(error_message)


def load_csv_rows(file_path, table_name):
    table_loaders = {
        "CITY": lambda row: (n(row["city_name"]), n(row["zipCode"]), n(row["region"])),
        "SUPPLIER": lambda row: (
            n(row["supplier_id"]),
            n(row["supplier_name"]),
            n(row["contact_person"]),
            n(row["phone"]),
            n(row["email"]),
            n(row["supplier_address"]),
        ),
        "PRODUCT": lambda row: (n(row["product_id"]), n(row["product_name"]), n(row["category"]), n(row["size_range"]), n(row["price"])),
        "SHIPPINGCOMPANY": lambda row: (
            n(row["company_id"]),
            n(row["company_name"]),
            n(row["company_phone"]),
            n(row["company_email"]),
            n(row["service_regions"]),
        ),
        "BRANCH": lambda row: (n(row["branch_id"]), n(row["branch_address"]), n(row["phone"]), n(row["opening_date"]), n(row["city_name"])),
        "EMPLOYEE": lambda row: (
            n(row["employee_id"]),
            n(row["first_name"]),
            n(row["last_name"]),
            n(row["employee_phone"]),
            n(row["employee_email"]),
            n(row["hire_date"]),
            n(row["branch_id"]),
            n(row["city_name"]),
        ),
        "WAREHOUSE": lambda row: (n(row["warehouse_id"]), n(row["warehouse_name"]), n(row["capacity"]), n(row["employee_id"]), n(row["city_name"])),
        "INVENTORY": lambda row: (
            n(row["inventory_id"]),
            n(row["quantity"]),
            n(row["shelf_location"]),
            n(row["status"]),
            n(row["min_quantity"]),
            n(row["warehouse_id"]),
            n(row["product_id"]),
        ),
        "SUPPLIESBRANCH": lambda row: (n(row["branch_id"]), n(row["warehouse_id"])),
        "TRANSPORTSFROM": lambda row: (n(row["warehouse_id"]), n(row["company_id"])),
        "SUPPLIES": lambda row: (n(row["delivery_time"]), n(row["supplier_id"]), n(row["inventory_id"])),
    }

    rows = []
    with open(file_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames:
            reader.fieldnames = [name.lstrip("\ufeff").strip() if name else name for name in reader.fieldnames]
        parser = table_loaders[table_name]
        for row in reader:
            rows.append(parser(row))
    return rows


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
    existing_product_ids = {int(v) for v in fetch_set(cur, "SELECT product_id FROM product")}
    existing_inventory_ids = {int(v) for v in fetch_set(cur, "SELECT inventory_id FROM inventory")}
    existing_branch_ids = {int(v) for v in fetch_set(cur, "SELECT branch_id FROM branch")}
    existing_warehouse_ids = {int(v) for v in fetch_set(cur, "SELECT warehouse_id FROM warehouse")}
    existing_company_ids = {int(v) for v in fetch_set(cur, "SELECT company_id FROM shippingcompany")}
    existing_employee_ids = {int(v) for v in fetch_set(cur, "SELECT employee_id FROM employee")}
    existing_inventory_pairs = fetch_rows(cur, "SELECT warehouse_id, product_id FROM inventory")
    existing_suppliesbranch_pairs = fetch_rows(cur, "SELECT branch_id, warehouse_id FROM suppliesbranch")
    existing_transportsfrom_pairs = fetch_rows(cur, "SELECT warehouse_id, company_id FROM transportsfrom")
    existing_supplies_keys = fetch_rows(cur, "SELECT supplier_id, inventory_id, delivery_time FROM supplies")
    city_name_map = {}

    available_supplier_targets = sorted(set(supplier_id_map.values()) | existing_supplier_ids)
    available_product_targets = sorted(set(product_id_map.values()) | existing_product_ids)
    available_inventory_targets = sorted(set(inventory_id_map.values()) | existing_inventory_ids)
    available_branch_targets = sorted(set(branch_id_map.values()) | existing_branch_ids)
    available_warehouse_targets = sorted(set(warehouse_id_map.values()) | existing_warehouse_ids)
    available_company_targets = sorted(set(company_id_map.values()) | existing_company_ids)
    available_employee_targets = sorted(set(employee_id_map.values()) | existing_employee_ids)

    map_supplier_reference = make_reference_mapper(
        supplier_id_map,
        existing_supplier_ids,
        available_supplier_targets,
        "No supplier IDs available to map SUPPLIES rows",
    )
    map_inventory_reference = make_reference_mapper(
        inventory_id_map,
        existing_inventory_ids,
        available_inventory_targets,
        "No inventory IDs available to map SUPPLIES rows",
    )
    map_branch_reference = make_reference_mapper(
        branch_id_map,
        existing_branch_ids,
        available_branch_targets,
        "No branch IDs available to map reference rows",
    )
    map_warehouse_reference = make_reference_mapper(
        warehouse_id_map,
        existing_warehouse_ids,
        available_warehouse_targets,
        "No warehouse IDs available to map reference rows",
    )
    map_company_reference = make_reference_mapper(
        company_id_map,
        existing_company_ids,
        available_company_targets,
        "No company IDs available to map reference rows",
    )
    map_employee_reference = make_reference_mapper(
        employee_id_map,
        existing_employee_ids,
        available_employee_targets,
        "No employee IDs available to map reference rows",
    )
    map_product_reference = make_reference_mapper(
        product_id_map,
        existing_product_ids,
        available_product_targets,
        "No product IDs available to map reference rows",
    )

    def reserve_inventory_pair(mapped_warehouse_id, mapped_product_id):
        candidate_warehouses = [mapped_warehouse_id] + [value for value in available_warehouse_targets if value != mapped_warehouse_id]
        candidate_products = [mapped_product_id] + [value for value in available_product_targets if value != mapped_product_id]
        for warehouse_candidate in candidate_warehouses:
            for product_candidate in candidate_products:
                pair = (str(warehouse_candidate), str(product_candidate))
                if pair not in existing_inventory_pairs:
                    existing_inventory_pairs.add(pair)
                    return warehouse_candidate, product_candidate
        raise ValueError("No unique warehouse/product pair available for INVENTORY rows")

    def reserve_supply_key(mapped_supplier_id, mapped_inventory_id, delivery_time):
        candidate_suppliers = [mapped_supplier_id] + [value for value in available_supplier_targets if value != mapped_supplier_id]
        candidate_inventories = [mapped_inventory_id] + [value for value in available_inventory_targets if value != mapped_inventory_id]
        for supplier_candidate in candidate_suppliers:
            for inventory_candidate in candidate_inventories:
                key = (str(supplier_candidate), str(inventory_candidate), str(delivery_time))
                if key not in existing_supplies_keys:
                    existing_supplies_keys.add(key)
                    return supplier_candidate, inventory_candidate
        raise ValueError("No unique supplier/inventory/delivery_time combination available for SUPPLIES rows")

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
    branch_targets = sorted(branch_id_map.values()) or available_branch_targets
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
        mapped_branch = branch_targets[(int(branch_id) - 1) % len(branch_targets)]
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
        mapped_employee = map_employee_reference(employee_id)
        mapped_city = city_name_map[city_name]
        new_warehouse.append((mapped_id, mapped_name, capacity, mapped_employee, mapped_city))
    rows["WAREHOUSE"] = new_warehouse

    new_inventory = []
    for inventory_id, quantity, shelf_location, status, min_quantity, warehouse_id, product_id in rows["INVENTORY"]:
        mapped_id = inventory_id_map[int(inventory_id)]
        mapped_warehouse = map_warehouse_reference(warehouse_id)
        mapped_product = map_product_reference(product_id)
        mapped_warehouse, mapped_product = reserve_inventory_pair(mapped_warehouse, mapped_product)
        new_inventory.append((mapped_id, quantity, shelf_location, status, min_quantity, mapped_warehouse, mapped_product))
    rows["INVENTORY"] = new_inventory

    rows["SUPPLIESBRANCH"] = [
        reserve_unique_pair(
            map_branch_reference(branch_id),
            map_warehouse_reference(warehouse_id),
            existing_suppliesbranch_pairs,
            available_branch_targets,
            available_warehouse_targets,
            "No unique branch/warehouse pair available for SUPPLIESBRANCH rows",
        )
        for branch_id, warehouse_id in rows["SUPPLIESBRANCH"]
    ]

    rows["TRANSPORTSFROM"] = [
        reserve_unique_pair(
            map_warehouse_reference(warehouse_id),
            map_company_reference(company_id),
            existing_transportsfrom_pairs,
            available_warehouse_targets,
            available_company_targets,
            "No unique warehouse/company pair available for TRANSPORTSFROM rows",
        )
        for warehouse_id, company_id in rows["TRANSPORTSFROM"]
    ]

    rows["SUPPLIES"] = [
        (
            delivery_time,
            *reserve_supply_key(
                map_supplier_reference(supplier_id),
                map_inventory_reference(inventory_id),
                delivery_time,
            ),
        )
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
    rows[t] = load_csv_rows(CSV_FILES[t], t)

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
        # Always remap for consistent foreign keys and unique constraints
        remap_for_append(rows, cur)
        for t in TABLE_ORDER:
            if rows[t]:
                execute_batch(cur, sql[t], rows[t], page_size=500)

conn.close()
print("Done")
