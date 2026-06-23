from database import get_connection


# -----------------------------
# GET ALL WAREHOUSES (ENRICHED)
# -----------------------------
def get_all_warehouses():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            w.warehouse_id,
            w.warehouse_name,
            w.capacity,
            e.first_name,
            e.last_name,
            c.city_name,
            w.work_id,
            w.city_id
        FROM warehouse w
        LEFT JOIN employee e
            ON w.employee_id = e.employee_id
        LEFT JOIN city c
            ON w.city_id = c.city_id
        ORDER BY w.warehouse_id DESC;
    """)

    rows = cur.fetchall()

    warehouses = []

    for row in rows:
        warehouses.append({
            "warehouse_id": row[0],
            "warehouse_name": row[1],
            "capacity": row[2],
            "employee_name": f"{row[3]} {row[4]}" if row[3] else None,
            "city_name": row[5],
            "work_id": row[6],
            "city_id": row[7]
        })

    cur.close()
    conn.close()

    return warehouses


# -----------------------------
# TOTAL WAREHOUSES
# -----------------------------
def get_total_warehouses():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM warehouse
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET WAREHOUSE BY ID
# -----------------------------
def get_warehouse_by_id(
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            warehouse_id,
            warehouse_name,
            capacity,
            employee_id,
            city_id,
            work_id
        FROM warehouse
        WHERE warehouse_id = %s
    """, (warehouse_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "warehouse_id": row[0],
        "warehouse_name": row[1],
        "capacity": row[2],
        "employee_id": row[3],
        "city_id": row[4],
        "work_id": row[5]
    }

# -----------------------------
# CREATE WAREHOUSE
# -----------------------------
def create_warehouse(
    warehouse_name=None,
    capacity=None,
    employee_id=None,
    city_id=None,
    work_id=None
):

    conn = get_connection()
    cur = conn.cursor()

    if employee_id:

        cur.execute("""
            SELECT 1
            FROM employee
            WHERE employee_id = %s
        """, (employee_id,))

        if not cur.fetchone():
            raise Exception(
                "Employee ID does not exist"
            )

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception(
                "City ID does not exist"
            )

    if work_id:

        cur.execute("""
            SELECT 1
            FROM work_at
            WHERE work_id = %s
        """, (work_id,))

        if not cur.fetchone():
            raise Exception(
                "Work ID does not exist"
            )

    cur.execute("""
        SELECT COUNT(*)
        FROM warehouse
    """)

    warehouse_id = (
        cur.fetchone()[0] + 1
    )

    cur.execute("""
        INSERT INTO warehouse
        (
            warehouse_id,
            warehouse_name,
            capacity,
            employee_id,
            city_id,
            work_id
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s
        )
    """,
    (
        warehouse_id,
        warehouse_name,
        capacity,
        employee_id,
        city_id,
        work_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE WAREHOUSE
# -----------------------------
def update_warehouse(
    warehouse_id,
    warehouse_name=None,
    capacity=None,
    employee_id=None,
    city_id=None,
    work_id=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM warehouse
        WHERE warehouse_id = %s
    """, (warehouse_id,))

    if not cur.fetchone():
        raise Exception(
            "Warehouse not found"
        )

    if employee_id:

        cur.execute("""
            SELECT 1
            FROM employee
            WHERE employee_id = %s
        """, (employee_id,))

        if not cur.fetchone():
            raise Exception(
                "Employee ID does not exist"
            )

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception(
                "City ID does not exist"
            )

    if work_id:

        cur.execute("""
            SELECT 1
            FROM work_at
            WHERE work_id = %s
        """, (work_id,))

        if not cur.fetchone():
            raise Exception(
                "Work ID does not exist"
            )

    cur.execute("""
        UPDATE warehouse
        SET
            warehouse_name =
                COALESCE(%s, warehouse_name),

            capacity =
                COALESCE(%s, capacity),

            employee_id =
                COALESCE(%s, employee_id),

            city_id =
                COALESCE(%s, city_id),

            work_id =
                COALESCE(%s, work_id)

        WHERE warehouse_id = %s
    """,
    (
        warehouse_name,
        capacity,
        employee_id,
        city_id,
        work_id,
        warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE WAREHOUSE
# -----------------------------
def delete_warehouse(
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    dependencies = [
        "inventory",
        "branch_warehouse",
        "transportsfrom",
        "shipment"
    ]

    for table in dependencies:

        cur.execute(
            f"""
            SELECT 1
            FROM {table}
            WHERE warehouse_id = %s
            LIMIT 1
            """,
            (warehouse_id,)
        )

        if cur.fetchone():

            raise Exception(
                f"Cannot delete warehouse because related records exist in {table}"
            )

    cur.execute("""
        DELETE FROM warehouse
        WHERE warehouse_id = %s
    """, (warehouse_id,))

    conn.commit()

    cur.close()
    conn.close()