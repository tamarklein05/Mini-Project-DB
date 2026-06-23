from database import get_connection


# =====================================================
# DASHBOARD STATS
# =====================================================

def get_dashboard_stats():

    conn = get_connection()
    cur = conn.cursor()

    try:

        # Products count
        cur.execute("SELECT COUNT(*) FROM product")
        products = cur.fetchone()[0]

        # Suppliers count
        cur.execute("SELECT COUNT(*) FROM supplier")
        suppliers = cur.fetchone()[0]

        # Warehouses count
        cur.execute("SELECT COUNT(*) FROM warehouse")
        warehouses = cur.fetchone()[0]

        # Shipments count
        cur.execute("SELECT COUNT(*) FROM shipment")
        shipments = cur.fetchone()[0]

        # Employees count
        cur.execute("SELECT COUNT(*) FROM employee")
        employees = cur.fetchone()[0]

        # Shipping companies count
        cur.execute("SELECT COUNT(*) FROM shipping_company")
        shipping_companies = cur.fetchone()[0]

        return {
            "products": products,
            "suppliers": suppliers,
            "warehouses": warehouses,
            "shipments": shipments,
            "employees": employees,
            "shipping_companies": shipping_companies
        }

    finally:
        cur.close()
        conn.close()

def get_shipment_status_distribution():

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT status, COUNT(*)
            FROM shipment
            GROUP BY status
        """)

        rows = cur.fetchall()

        return [
            {"status": r[0], "total": r[1]}
            for r in rows
        ]

    finally:
        cur.close()
        conn.close()