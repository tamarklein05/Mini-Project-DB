from database import get_connection


def get_all_branch_warehouse():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            b.branch_name,
            w.warehouse_name,
            bw.delivery_days,
            bw.is_primary
        FROM branch_warehouse bw
        JOIN branch b
            ON bw.branch_id = b.branch_id
        JOIN warehouse w
            ON bw.warehouse_id = w.warehouse_id
        ORDER BY bw.branch_id ASC;
    """)

    rows = cur.fetchall()

    relations = []

    for row in rows:
        relations.append({
            "branch_name": row[0],
            "warehouse_name": row[1],
            "delivery_days": row[2],
            "is_primary": row[3]
        })

    cur.close()
    conn.close()

    return relations


def get_total_branch_warehouse():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM branch_warehouse
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total