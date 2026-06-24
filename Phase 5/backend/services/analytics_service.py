from database import get_connection


# =====================================================
# FUNCTION 1 - STATUS
# =====================================================

def get_shipments_by_status(status):

    conn = get_connection()

    try:
        with conn.cursor() as cur:

            cur.execute(
                "SELECT get_shipments_by_status(%s)",
                (status,)
            )

            cursor_name = cur.fetchone()[0]

            cur.execute(
                f'FETCH ALL FROM "{cursor_name}"'
            )

            rows = cur.fetchall()

            result = []

            for row in rows:
                result.append({
                    "shipment_id": row[0],
                    "status": row[1],
                    "tracking_number": row[2],
                    "expected_arrival_date": row[3],
                    "actual_arrival_date": row[4],
                    "notes": row[5],
                    "shipping_company_name": row[6],
                    "contact_phone": row[7],
                    "vehicle_type": row[8]
                })

            return result

    finally:
        conn.close()


# =====================================================
# FUNCTION 2 - COMPANY
# =====================================================

def get_shipments_by_company(company_id):

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "SELECT get_shipments_by_company(%s)",
            (company_id,)
        )

        cursor_name = cur.fetchone()[0]

        # במקום SELECT * FROM cursor
        cur.execute(
            f'FETCH ALL FROM "{cursor_name}"'
        )

        rows = cur.fetchall()

        result = []

        for row in rows:
            result.append({
                "shipment_id": row[0],
                "status": row[1],
                "tracking_number": row[2],
                "expected_arrival_date": row[3],
                "actual_arrival_date": row[4],
                "shipping_company_name": row[5],
                "status_label": row[6]
            })

        return result

    finally:
        cur.close()
        conn.close()


# =====================================================
# QUERY 1 - TOP CATEGORY PER REGION
# =====================================================

def get_top_category_per_region():

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT DISTINCT ON (c.region)
                c.region,
                p.category,
                SUM(i.quantity) AS total_quantity
            FROM city c
            JOIN warehouse w
                ON c.city_name = w.city_name
            JOIN inventory i
                ON w.warehouse_id = i.warehouse_id
            JOIN product p
                ON i.product_id = p.product_id
            GROUP BY c.region, p.category
            ORDER BY c.region,
                     total_quantity DESC,
                     p.category ASC
        """)

        rows = cur.fetchall()

        return [
            {
                "region": row[0],
                "category": row[1],
                "quantity": row[2]
            }
            for row in rows
        ]

    finally:
        cur.close()
        conn.close()


# =====================================================
# QUERY 2 - EMPLOYEE HIRING STATS
# =====================================================

def get_employee_hiring_stats():

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT
                b.branch_id,
                b.city_name,
                EXTRACT(YEAR FROM e.hire_date) AS hire_year,
                COUNT(e.employee_id) AS employees_hired
            FROM branch b
            JOIN employee e
                ON b.branch_id = e.branch_id
            GROUP BY
                b.branch_id,
                b.city_name,
                hire_year
            ORDER BY
                hire_year DESC,
                employees_hired DESC
        """)

        rows = cur.fetchall()

        return [
            {
                "branch_id": row[0],
                "city_name": row[1],
                "hire_year": row[2],
                "employees_hired": row[3]
            }
            for row in rows
        ]

    finally:
        cur.close()
        conn.close()

# =====================================================
# PROCEDURE - UPDATE SHIPMENT STATUS
# =====================================================

def update_shipment_status_procedure(
    shipment_id,
    new_status,
    operator_note=None
):

    conn = get_connection()
    cur = conn.cursor()

    try:

        cur.execute(
            """
            CALL update_shipment_status(%s,%s,%s)
            """,
            (
                shipment_id,
                new_status,
                operator_note
            )
        )

        conn.commit()

        cur.execute(
    """
    SELECT
        shipment_id,
        status,
        tracking_number
    FROM shipment
    WHERE shipment_id = %s
    """,
    (shipment_id,)
    ) 
        row = cur.fetchone()
        
        return {
    "success": True,
    "message": "Shipment updated successfully",
    "shipment": {
        "shipment_id": row[0],
        "status": row[1],
        "tracking_number": str(row[2])
        }
    }

    except Exception as e:

        conn.rollback()

        return {
            "success": False,
            "message": str(e)
        }

    finally:

        cur.close()
        conn.close()