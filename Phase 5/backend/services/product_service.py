from database import get_connection


def get_all_products():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT
            product_name,
            category,
            price,
            status,
            sku
        FROM product
        ORDER BY product_name
        LIMIT 500;
    """)

    rows = cur.fetchall()

    products = []

    for row in rows:

        products.append({
            "product_name": row[0],
            "category": row[1],
            "price": row[2],
            "status": row[3],
            "sku": row[4]
        })

    cur.close()
    conn.close()

    return products

def get_total_products():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM product
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET PRODUCT BY ID
# -----------------------------
def get_product_by_id(product_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            product_id,
            product_name,
            category,
            size_range,
            price,
            sku,
            barcode,
            description,
            weight,
            status,
            category_id
        FROM product
        WHERE product_id = %s
    """, (product_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "product_id": row[0],
        "product_name": row[1],
        "category": row[2],
        "size_range": row[3],
        "price": row[4],
        "sku": row[5],
        "barcode": row[6],
        "description": row[7],
        "weight": row[8],
        "status": row[9],
        "category_id": row[10]
    }

# -----------------------------
# CREATE PRODUCT
# -----------------------------
def create_product(
    product_name=None,
    category=None,
    size_range=None,
    price=None,
    sku=None,
    barcode=None,
    description=None,
    weight=None,
    status=None,
    category_id=None
):

    if price is None:
        raise Exception("Price is required")

    if category and category not in (
        "casual",
        "formal",
        "sports",
        "slippers"
    ):
        raise Exception("Invalid category")

    if status and status not in (
        "available",
        "out_of_stock",
        "discontinued"
    ):
        raise Exception("Invalid status")

    conn = get_connection()
    cur = conn.cursor()

    if category_id:

        cur.execute("""
            SELECT 1
            FROM category
            WHERE category_id = %s
        """, (category_id,))

        if not cur.fetchone():
            raise Exception("Category ID does not exist")

    cur.execute("""
        SELECT COUNT(*)
        FROM product
    """)

    product_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO product
        (
            product_id,
            product_name,
            category,
            size_range,
            price,
            sku,
            barcode,
            description,
            weight,
            status,
            category_id
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        product_id,
        product_name,
        category,
        size_range,
        price,
        sku,
        barcode,
        description,
        weight,
        status,
        category_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE PRODUCT
# -----------------------------
def update_product(
    product_id,
    product_name=None,
    category=None,
    size_range=None,
    price=None,
    sku=None,
    barcode=None,
    description=None,
    weight=None,
    status=None,
    category_id=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM product
        WHERE product_id = %s
    """, (product_id,))

    if not cur.fetchone():
        raise Exception("Product not found")

    if category and category not in (
        "casual",
        "formal",
        "sports",
        "slippers"
    ):
        raise Exception("Invalid category")

    if status and status not in (
        "available",
        "out_of_stock",
        "discontinued"
    ):
        raise Exception("Invalid status")

    if category_id:

        cur.execute("""
            SELECT 1
            FROM category
            WHERE category_id = %s
        """, (category_id,))

        if not cur.fetchone():
            raise Exception("Category ID does not exist")

    cur.execute("""
        UPDATE product
        SET
            product_name = COALESCE(%s, product_name),
            category = COALESCE(%s, category),
            size_range = COALESCE(%s, size_range),
            price = COALESCE(%s, price),
            sku = COALESCE(%s, sku),
            barcode = COALESCE(%s, barcode),
            description = COALESCE(%s, description),
            weight = COALESCE(%s, weight),
            status = COALESCE(%s, status),
            category_id = COALESCE(%s, category_id)
        WHERE product_id = %s
    """,
    (
        product_name,
        category,
        size_range,
        price,
        sku,
        barcode,
        description,
        weight,
        status,
        category_id,
        product_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE PRODUCT
# -----------------------------
def delete_product(product_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM inventory
        WHERE product_id = %s
        LIMIT 1
    """, (product_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete product because it is used by Inventory"
        )

    cur.execute("""
        SELECT 1
        FROM product_suppliers
        WHERE product_id = %s
        LIMIT 1
    """, (product_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete product because it is used by Product Suppliers"
        )

    cur.execute("""
        DELETE FROM product
        WHERE product_id = %s
    """, (product_id,))

    conn.commit()

    cur.close()
    conn.close()