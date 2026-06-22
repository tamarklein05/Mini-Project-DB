from database import get_connection


def get_all_product_suppliers():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            ps.supplier_price,
            ps.lead_time,
            ps.minimum_order_qty,
            s.contact_person,
            p.product_name
        FROM product_suppliers ps
        JOIN supplier s
            ON ps.supplier_id = s.supplier_id
        JOIN product p
            ON ps.product_id = p.product_id
        ORDER BY ps.product_id DESC;
    """)

    rows = cur.fetchall()

    relations = []

    for row in rows:
        relations.append({
            "supplier_price": row[0],
            "lead_time": row[1],
            "minimum_order_qty": row[2],
            "contact_person": row[3],
            "product_name": row[4]
        })

    cur.close()
    conn.close()

    return relations


def get_total_product_suppliers():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM product_suppliers
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total