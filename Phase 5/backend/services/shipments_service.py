from database import get_connection


# -----------------------------
# GET ALL SHIPMENTS
# -----------------------------
def get_all_shipments():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT
    s.expected_arrival_date,
    s.actual_arrival_date,
    s.status,
    s.tracking_number,
    sc.shipping_company_name,
    p.product_name,
    w.warehouse_name,
    b.branch_name
    FROM shipment s
    LEFT JOIN shipping_company sc
      ON s.shipping_company_id = sc.shipping_company_id
    LEFT JOIN product p
      ON s.product_id = p.product_id
    LEFT JOIN warehouse w
      ON s.warehouse_id = w.warehouse_id
    LEFT JOIN branch b
      ON s.branch_id = b.branch_id
    LIMIT 500;
    """)

    rows = cur.fetchall()

    print("DEBUG ROWS:", rows)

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

# -----------------------------
# GET SHIPMENT BY ID
# -----------------------------
def get_shipment_by_id(shipment_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            shipment_id,
            expected_arrival_date,
            actual_arrival_date,
            status,
            tracking_number,
            shipping_company_id,
            product_id,
            warehouse_id,
            branch_id,
            notes
        FROM shipment
        WHERE shipment_id = %s
    """, (shipment_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "shipment_id": row[0],
        "expected_arrival_date": str(row[1]) if row[1] else None,
        "actual_arrival_date": str(row[2]) if row[2] else None,
        "status": row[3],
        "tracking_number": row[4],
        "shipping_company_id": row[5],
        "product_id": row[6],
        "warehouse_id": row[7],
        "branch_id": row[8],
        "notes": row[9]
    }

# -----------------------------
# CREATE SHIPMENT
# -----------------------------
def create_shipment(
    expected_arrival_date=None,
    actual_arrival_date=None,
    status=None,
    tracking_number=None,
    shipping_company_id=None,
    product_id=None,
    warehouse_id=None,
    branch_id=None,
    notes=None
):

    conn = get_connection()
    cur = conn.cursor()

    if warehouse_id:

        cur.execute("""
            SELECT 1
            FROM warehouse
            WHERE warehouse_id = %s
        """, (warehouse_id,))

        if not cur.fetchone():
            raise Exception(
                "Warehouse ID does not exist"
            )

    if branch_id:

        cur.execute("""
            SELECT 1
            FROM branch
            WHERE branch_id = %s
        """, (branch_id,))

        if not cur.fetchone():
            raise Exception(
                "Branch ID does not exist"
            )

    if product_id:

        cur.execute("""
            SELECT 1
            FROM product
            WHERE product_id = %s
        """, (product_id,))

        if not cur.fetchone():
            raise Exception(
                "Product ID does not exist"
            )

    if shipping_company_id:

        cur.execute("""
            SELECT 1
            FROM shipping_company
            WHERE shipping_company_id = %s
        """, (shipping_company_id,))

        if not cur.fetchone():
            raise Exception(
                "Shipping Company ID does not exist"
            )

    cur.execute("""
        SELECT COUNT(*)
        FROM shipment
    """)

    shipment_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO shipment
        (
            shipment_id,
            expected_arrival_date,
            actual_arrival_date,
            status,
            tracking_number,
            shipping_company_id,
            product_id,
            warehouse_id,
            branch_id,
            notes
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        shipment_id,
        expected_arrival_date,
        actual_arrival_date,
        status,
        tracking_number,
        shipping_company_id,
        product_id,
        warehouse_id,
        branch_id,
        notes
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE SHIPMENT
# -----------------------------
# -----------------------------
# UPDATE SHIPMENT
# -----------------------------
def update_shipment(
    shipment_id,
    expected_arrival_date=None,
    actual_arrival_date=None,
    status=None,
    tracking_number=None,
    shipping_company_id=None,
    product_id=None,
    warehouse_id=None,
    branch_id=None,
    notes=None
):

    conn = get_connection()
    cur = conn.cursor()

    # Check shipment exists

    cur.execute("""
        SELECT 1
        FROM shipment
        WHERE shipment_id = %s
    """, (shipment_id,))

    if not cur.fetchone():

        raise Exception(
            "Shipment not found"
        )

    # Validate Warehouse

    if warehouse_id:

        cur.execute("""
            SELECT 1
            FROM warehouse
            WHERE warehouse_id = %s
        """, (warehouse_id,))

        if not cur.fetchone():

            raise Exception(
                "Warehouse ID does not exist"
            )

    # Validate Branch

    if branch_id:

        cur.execute("""
            SELECT 1
            FROM branch
            WHERE branch_id = %s
        """, (branch_id,))

        if not cur.fetchone():

            raise Exception(
                "Branch ID does not exist"
            )

    # Validate Product

    if product_id:

        cur.execute("""
            SELECT 1
            FROM product
            WHERE product_id = %s
        """, (product_id,))

        if not cur.fetchone():

            raise Exception(
                "Product ID does not exist"
            )

    # Validate Shipping Company

    if shipping_company_id:

        cur.execute("""
            SELECT 1
            FROM shipping_company
            WHERE shipping_company_id = %s
        """, (shipping_company_id,))

        if not cur.fetchone():

            raise Exception(
                "Shipping Company ID does not exist"
            )

    cur.execute("""
        UPDATE shipment
        SET
            expected_arrival_date =
                COALESCE(%s, expected_arrival_date),

            actual_arrival_date =
                COALESCE(%s, actual_arrival_date),

            status =
                COALESCE(%s, status),

            tracking_number =
                COALESCE(%s, tracking_number),

            shipping_company_id =
                COALESCE(%s, shipping_company_id),

            product_id =
                COALESCE(%s, product_id),

            warehouse_id =
                COALESCE(%s, warehouse_id),

            branch_id =
                COALESCE(%s, branch_id),

            notes =
                COALESCE(%s, notes)

        WHERE shipment_id = %s
    """,
    (
        expected_arrival_date,
        actual_arrival_date,
        status,
        tracking_number,
        shipping_company_id,
        product_id,
        warehouse_id,
        branch_id,
        notes,
        shipment_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE SHIPMENT
# -----------------------------
def delete_shipment(
    shipment_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM shipment
        WHERE shipment_id = %s
    """, (shipment_id,))

    conn.commit()

    cur.close()
    conn.close()