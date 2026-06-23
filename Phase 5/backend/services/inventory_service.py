from database import get_connection


def get_all_inventories():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.product_name,
            w.warehouse_name,
            i.quantity,
            i.status,
            i.last_update
        FROM inventory i
        JOIN product p
            ON i.product_id = p.product_id
        JOIN warehouse w
            ON i.warehouse_id = w.warehouse_id
        ORDER BY i.inventory_id DESC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    inventories = []

    for row in rows:
        inventories.append({
            "product_name": row[0],
            "warehouse_name": row[1],
            "quantity": row[2],
            "status": row[3],
            "last_update": row[4]
        })

    cur.close()
    conn.close()

    return inventories


def get_total_inventories():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM inventory
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET INVENTORY BY ID
# -----------------------------
def get_inventory_by_id(inventory_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            inventory_id,
            quantity,
            shelf_location,
            status,
            min_quantity,
            warehouse_id,
            product_id,
            last_update
        FROM inventory
        WHERE inventory_id = %s
    """, (inventory_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "inventory_id": row[0],
        "quantity": row[1],
        "shelf_location": row[2],
        "status": row[3],
        "min_quantity": row[4],
        "warehouse_id": row[5],
        "product_id": row[6],
        "last_update": str(row[7]) if row[7] else None
    }

# -----------------------------
# CREATE INVENTORY
# -----------------------------
def create_inventory(
    quantity,
    shelf_location=None,
    status=None,
    min_quantity=None,
    warehouse_id=None,
    product_id=None,
    last_update=None
):

    if quantity is None:
        raise Exception("Quantity is required")

    if status and status not in (
        "in_stock",
        "low",
        "out_of_stock"
    ):
        raise Exception("Invalid status")

    conn = get_connection()
    cur = conn.cursor()

    if warehouse_id:

        cur.execute("""
            SELECT 1
            FROM warehouse
            WHERE warehouse_id = %s
        """, (warehouse_id,))

        if not cur.fetchone():
            raise Exception("Warehouse ID does not exist")

    if product_id:

        cur.execute("""
            SELECT 1
            FROM product
            WHERE product_id = %s
        """, (product_id,))

        if not cur.fetchone():
            raise Exception("Product ID does not exist")

    cur.execute("""
        SELECT COUNT(*)
        FROM inventory
    """)

    inventory_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO inventory
        (
            inventory_id,
            quantity,
            shelf_location,
            status,
            min_quantity,
            warehouse_id,
            product_id,
            last_update
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        inventory_id,
        quantity,
        shelf_location,
        status,
        min_quantity,
        warehouse_id,
        product_id,
        last_update
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE INVENTORY
# -----------------------------
def update_inventory(
    inventory_id,
    quantity=None,
    shelf_location=None,
    status=None,
    min_quantity=None,
    warehouse_id=None,
    product_id=None,
    last_update=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM inventory
        WHERE inventory_id = %s
    """, (inventory_id,))

    if not cur.fetchone():
        raise Exception("Inventory record not found")

    if status and status not in (
        "in_stock",
        "low",
        "out_of_stock"
    ):
        raise Exception("Invalid status")

    if warehouse_id:

        cur.execute("""
            SELECT 1
            FROM warehouse
            WHERE warehouse_id = %s
        """, (warehouse_id,))

        if not cur.fetchone():
            raise Exception("Warehouse ID does not exist")

    if product_id:

        cur.execute("""
            SELECT 1
            FROM product
            WHERE product_id = %s
        """, (product_id,))

        if not cur.fetchone():
            raise Exception("Product ID does not exist")

    cur.execute("""
        UPDATE inventory
        SET
            quantity = COALESCE(%s, quantity),
            shelf_location = COALESCE(%s, shelf_location),
            status = COALESCE(%s, status),
            min_quantity = COALESCE(%s, min_quantity),
            warehouse_id = COALESCE(%s, warehouse_id),
            product_id = COALESCE(%s, product_id),
            last_update = COALESCE(%s, last_update)
        WHERE inventory_id = %s
    """,
    (
        quantity,
        shelf_location,
        status,
        min_quantity,
        warehouse_id,
        product_id,
        last_update,
        inventory_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE INVENTORY
# -----------------------------
def delete_inventory(inventory_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM inventory
        WHERE inventory_id = %s
    """, (inventory_id,))

    if not cur.fetchone():
        raise Exception("Inventory record not found")

    cur.execute("""
        SELECT 1
        FROM supplies
        WHERE inventory_id = %s
        LIMIT 1
    """, (inventory_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete inventory because it is used by Supplies"
        )

    cur.execute("""
        DELETE FROM inventory
        WHERE inventory_id = %s
    """, (inventory_id,))

    conn.commit()

    cur.close()
    conn.close()