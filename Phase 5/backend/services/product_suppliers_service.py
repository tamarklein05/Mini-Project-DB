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
        ORDER BY ps.product_id DESC
        LIMIT 500;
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

# -----------------------------
# GET RELATION
# -----------------------------
def get_product_supplier(
    product_id,
    supplier_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            supplier_price,
            lead_time,
            minimum_order_qty,
            supplier_id,
            product_id
        FROM product_suppliers
        WHERE product_id = %s
        AND supplier_id = %s
    """, (
        product_id,
        supplier_id
    ))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "supplier_price": row[0],
        "lead_time": row[1],
        "minimum_order_qty": row[2],
        "supplier_id": row[3],
        "product_id": row[4]
    }

# -----------------------------
# CREATE
# -----------------------------
def create_product_supplier(
    product_id,
    supplier_id,
    supplier_price=None,
    lead_time=None,
    minimum_order_qty=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM product
        WHERE product_id = %s
    """, (product_id,))

    if not cur.fetchone():
        raise Exception(
            "Product ID does not exist"
        )

    cur.execute("""
        SELECT 1
        FROM supplier
        WHERE supplier_id = %s
    """, (supplier_id,))

    if not cur.fetchone():
        raise Exception(
            "Supplier ID does not exist"
        )

    cur.execute("""
        INSERT INTO product_suppliers
        (
            product_id,
            supplier_id,
            supplier_price,
            lead_time,
            minimum_order_qty
        )
        VALUES
        (
            %s,%s,%s,%s,%s
        )
    """,
    (
        product_id,
        supplier_id,
        supplier_price,
        lead_time,
        minimum_order_qty
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE
# -----------------------------
def update_product_supplier(
    product_id,
    supplier_id,
    supplier_price=None,
    lead_time=None,
    minimum_order_qty=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM product_suppliers
        WHERE product_id = %s
        AND supplier_id = %s
    """, (
        product_id,
        supplier_id
    ))

    if not cur.fetchone():
        raise Exception(
            "Relation not found"
        )

    cur.execute("""
        UPDATE product_suppliers
        SET
            supplier_price =
                COALESCE(%s,supplier_price),

            lead_time =
                COALESCE(%s,lead_time),

            minimum_order_qty =
                COALESCE(%s,minimum_order_qty)

        WHERE product_id = %s
        AND supplier_id = %s
    """,
    (
        supplier_price,
        lead_time,
        minimum_order_qty,
        product_id,
        supplier_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE
# -----------------------------
def delete_product_supplier(
    product_id,
    supplier_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM product_suppliers
        WHERE product_id = %s
        AND supplier_id = %s
    """,
    (
        product_id,
        supplier_id
    ))

    conn.commit()

    cur.close()
    conn.close()