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