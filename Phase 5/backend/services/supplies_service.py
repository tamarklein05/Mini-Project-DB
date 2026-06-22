from database import get_connection


# -----------------------------
# GET ALL SUPPLIES (ENRICHED)
# -----------------------------
def get_all_supplies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            sp.delivery_time,
            s.contact_person,
            p.product_name,
            sp.inventory_id
        FROM supplies sp
        JOIN supplier s
            ON sp.supplier_id = s.supplier_id
        JOIN inventory i
            ON sp.inventory_id = i.inventory_id
        JOIN product p
            ON i.product_id = p.product_id
        ORDER BY sp.inventory_id DESC;
    """)

    rows = cur.fetchall()

    supplies = []

    for row in rows:
        supplies.append({
            "delivery_time": row[0],
            "contact_person": row[1],
            "product_name": row[2],
            "inventory_id": row[3]
        })

    cur.close()
    conn.close()

    return supplies


# -----------------------------
# TOTAL SUPPLIES
# -----------------------------
def get_total_supplies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM supplies
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total