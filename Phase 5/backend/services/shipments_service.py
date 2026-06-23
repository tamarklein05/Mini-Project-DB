from database import get_connection


# -----------------------------
# GET ALL SHIPMENTS
# -----------------------------
def get_all_shipments():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT *
    FROM shipment
    """)

    rows = cur.fetchall()

    print("DEBUG ROWS:", rows)  # 🔥 חשוב לבדיקה

    shipments = []

    for row in rows:
        shipments.append({
            "expected_arrival_date": row[0],
            "actual_arrival_date": row[1],
            "status": row[2],
            "tracking_number": row[3],
            "shipping_company_name": row[4],
            "product_name": row[5],
            "warehouse_name": row[6],
            "branch_name": row[7],
        })

    cur.close()
    conn.close()

    return shipments


# -----------------------------
# TOTAL SHIPMENTS
# -----------------------------
def get_total_shipments():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM shipment
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total