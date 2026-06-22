from database import get_connection


def get_all_inventories():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.product_name,
            w.warehouse_name,
            i.quantity,
            i.status,
            i.last_update
        FROM inventory i
        JOIN product p
            ON i.product_id = p.product_id
        JOIN warehouse w
            ON i.warehouse_id = w.warehouse_id
        ORDER BY i.inventory_id DESC;
    """)

    rows = cur.fetchall()

    inventories = []

    for row in rows:
        inventories.append({
            "product_name": row[0],
            "warehouse_name": row[1],
            "quantity": row[2],
            "status": row[3],
            "last_update": row[4]
        })

    cur.close()
    conn.close()

    return inventories


def get_total_inventories():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM inventory
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total