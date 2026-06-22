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