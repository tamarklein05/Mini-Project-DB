from database import get_connection


# -----------------------------
# GET ALL SUPPLIES (ENRICHED)
# -----------------------------
def get_all_supplies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            sp.delivery_time,
            s.contact_person,
            p.product_name,
            sp.inventory_id
        FROM supplies sp
        JOIN supplier s
            ON sp.supplier_id = s.supplier_id
        JOIN inventory i
            ON sp.inventory_id = i.inventory_id
        JOIN product p
            ON i.product_id = p.product_id
        ORDER BY sp.inventory_id DESC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    supplies = []

    for row in rows:
        supplies.append({
            "delivery_time": row[0],
            "contact_person": row[1],
            "product_name": row[2],
            "inventory_id": row[3]
        })

    cur.close()
    conn.close()

    return supplies


# -----------------------------
# TOTAL SUPPLIES
# -----------------------------
def get_total_supplies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM supplies
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET SUPPLY
# -----------------------------
def get_supply(
    supplier_id,
    inventory_id,
    delivery_time
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            supplier_id,
            inventory_id,
            delivery_time
        FROM supplies
        WHERE supplier_id = %s
        AND inventory_id = %s
        AND delivery_time = %s
    """,
    (
        supplier_id,
        inventory_id,
        delivery_time
    ))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "supplier_id": row[0],
        "inventory_id": row[1],
        "delivery_time": str(row[2])
    }

# -----------------------------
# CREATE SUPPLY
# -----------------------------
def create_supply(
    supplier_id,
    inventory_id,
    delivery_time
):

    conn = get_connection()
    cur = conn.cursor()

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
        SELECT 1
        FROM inventory
        WHERE inventory_id = %s
    """, (inventory_id,))

    if not cur.fetchone():
        raise Exception(
            "Inventory ID does not exist"
        )

    cur.execute("""
        INSERT INTO supplies
        (
            supplier_id,
            inventory_id,
            delivery_time
        )
        VALUES
        (
            %s,%s,%s
        )
    """,
    (
        supplier_id,
        inventory_id,
        delivery_time
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE SUPPLY
# -----------------------------
def update_supply(
    supplier_id,
    inventory_id,
    old_delivery_time,
    new_delivery_time
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM supplies
        WHERE supplier_id = %s
        AND inventory_id = %s
        AND delivery_time = %s
    """,
    (
        supplier_id,
        inventory_id,
        old_delivery_time
    ))

    if not cur.fetchone():
        raise Exception(
            "Supply record not found"
        )

    cur.execute("""
        UPDATE supplies
        SET delivery_time = %s
        WHERE supplier_id = %s
        AND inventory_id = %s
        AND delivery_time = %s
    """,
    (
        new_delivery_time,
        supplier_id,
        inventory_id,
        old_delivery_time
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE SUPPLY
# -----------------------------
def delete_supply(
    supplier_id,
    inventory_id,
    delivery_time
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM supplies
        WHERE supplier_id = %s
        AND inventory_id = %s
        AND delivery_time = %s
    """,
    (
        supplier_id,
        inventory_id,
        delivery_time
    ))

    conn.commit()

    cur.close()
    conn.close()