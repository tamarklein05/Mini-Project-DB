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

        ORDER BY w.warehouse_name ASC
        LIMIT 500;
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

# -----------------------------
# GET TRANSPORT
# -----------------------------
def get_transport(
    company_id,
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            company_id,
            warehouse_id
        FROM transportsfrom
        WHERE company_id = %s
        AND warehouse_id = %s
    """,
    (
        company_id,
        warehouse_id
    ))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "company_id": row[0],
        "warehouse_id": row[1]
    }

# -----------------------------
# CREATE TRANSPORT
# -----------------------------
def create_transport(
    company_id,
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM shipping_company
        WHERE shipping_company_id = %s
    """, (company_id,))

    if not cur.fetchone():

        raise Exception(
            "Shipping company does not exist"
        )

    cur.execute("""
        SELECT 1
        FROM warehouse
        WHERE warehouse_id = %s
    """, (warehouse_id,))

    if not cur.fetchone():

        raise Exception(
            "Warehouse does not exist"
        )

    cur.execute("""
        INSERT INTO transportsfrom
        (
            company_id,
            warehouse_id
        )
        VALUES
        (
            %s,%s
        )
    """,
    (
        company_id,
        warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE TRANSPORT
# -----------------------------
def update_transport(
    old_company_id,
    old_warehouse_id,
    new_company_id,
    new_warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM transportsfrom
        WHERE company_id = %s
        AND warehouse_id = %s
    """,
    (
        old_company_id,
        old_warehouse_id
    ))

    if not cur.fetchone():

        raise Exception(
            "Transport relation not found"
        )

    cur.execute("""
        SELECT 1
        FROM shipping_company
        WHERE shipping_company_id = %s
    """, (new_company_id,))

    if not cur.fetchone():

        raise Exception(
            "Shipping company does not exist"
        )

    cur.execute("""
        SELECT 1
        FROM warehouse
        WHERE warehouse_id = %s
    """, (new_warehouse_id,))

    if not cur.fetchone():

        raise Exception(
            "Warehouse does not exist"
        )

    cur.execute("""
        UPDATE transportsfrom
        SET
            company_id = %s,
            warehouse_id = %s
        WHERE company_id = %s
        AND warehouse_id = %s
    """,
    (
        new_company_id,
        new_warehouse_id,
        old_company_id,
        old_warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE TRANSPORT
# -----------------------------
def delete_transport(
    company_id,
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM transportsfrom
        WHERE company_id = %s
        AND warehouse_id = %s
    """,
    (
        company_id,
        warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()