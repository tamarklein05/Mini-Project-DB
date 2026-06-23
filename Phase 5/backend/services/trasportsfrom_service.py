from database import get_connection


# -----------------------------
# GET ALL TRANSPORT RELATIONS
# -----------------------------
def get_all_transports():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            w.warehouse_name,
            sc.shipping_company_name

        FROM transportsfrom tf

        LEFT JOIN warehouse w
            ON tf.warehouse_id = w.warehouse_id

        LEFT JOIN shipping_company sc
            ON tf.company_id = sc.shipping_company_id

        ORDER BY w.warehouse_name ASC;
    """)

    rows = cur.fetchall()

    transports = []

    for row in rows:
        transports.append({
            "warehouse_name": row[0],
            "company_name": row[1]
        })

    cur.close()
    conn.close()

    return transports


# -----------------------------
# TOTAL TRANSPORT RELATIONS
# -----------------------------
def get_total_transports():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM transportsfrom
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total