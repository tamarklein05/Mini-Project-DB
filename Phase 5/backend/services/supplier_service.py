from database import get_connection


def get_all_suppliers():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT
            s.company_name,
            s.contact_person,
            s.phone,
            s.email,
            s.status,
            c.city_name
        FROM supplier s
        LEFT JOIN city c
            ON s.city_id = c.city_id
        ORDER BY s.company_name
        LIMIT 500;
    """)

    rows = cur.fetchall()

    suppliers = []

    for row in rows:

        suppliers.append({
            "company_name": row[0],
            "contact_person": row[1],
            "phone": row[2],
            "email": row[3],
            "status": row[4],
            "city_name": row[5]
        })

    cur.close()
    conn.close()

    return suppliers


def get_total_suppliers():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM supplier
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET SUPPLIER BY ID
# -----------------------------
def get_supplier_by_id(
    supplier_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            supplier_id,
            company_name,
            contact_person,
            phone,
            email,
            supplier_address,
            tax_id,
            payment_terms,
            website,
            status,
            city_id
        FROM supplier
        WHERE supplier_id = %s
    """, (supplier_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "supplier_id": row[0],
        "company_name": row[1],
        "contact_person": row[2],
        "phone": row[3],
        "email": row[4],
        "supplier_address": row[5],
        "tax_id": row[6],
        "payment_terms": row[7],
        "website": row[8],
        "status": row[9],
        "city_id": row[10]
    }

# -----------------------------
# CREATE SUPPLIER
# -----------------------------
def create_supplier(
    company_name=None,
    contact_person=None,
    phone=None,
    email=None,
    supplier_address=None,
    tax_id=None,
    payment_terms=None,
    website=None,
    status=None,
    city_id=None
):

    if status and status not in (
        "active",
        "inactive",
        "on_leave"
    ):
        raise Exception("Invalid status")

    if payment_terms and payment_terms not in (
        "cash",
        "credit_card",
        "bank_transfer",
        "check"
    ):
        raise Exception("Invalid payment term")

    conn = get_connection()
    cur = conn.cursor()

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception(
                "City ID does not exist"
            )

    cur.execute("""
        SELECT COUNT(*)
        FROM supplier
    """)

    supplier_id = (
        cur.fetchone()[0] + 1
    )

    cur.execute("""
        INSERT INTO supplier
        (
            supplier_id,
            company_name,
            contact_person,
            phone,
            email,
            supplier_address,
            tax_id,
            payment_terms,
            website,
            status,
            city_id
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        supplier_id,
        company_name,
        contact_person,
        phone,
        email,
        supplier_address,
        tax_id,
        payment_terms,
        website,
        status,
        city_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE SUPPLIER
# -----------------------------
def update_supplier(
    supplier_id,
    company_name=None,
    contact_person=None,
    phone=None,
    email=None,
    supplier_address=None,
    tax_id=None,
    payment_terms=None,
    website=None,
    status=None,
    city_id=None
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
            "Supplier not found"
        )

    if status and status not in (
        "active",
        "inactive",
        "on_leave"
    ):
        raise Exception("Invalid status")

    if payment_terms and payment_terms not in (
        "cash",
        "credit_card",
        "bank_transfer",
        "check"
    ):
        raise Exception("Invalid payment term")

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception(
                "City ID does not exist"
            )

    cur.execute("""
        UPDATE supplier
        SET
            company_name =
                COALESCE(%s, company_name),

            contact_person =
                COALESCE(%s, contact_person),

            phone =
                COALESCE(%s, phone),

            email =
                COALESCE(%s, email),

            supplier_address =
                COALESCE(%s, supplier_address),

            tax_id =
                COALESCE(%s, tax_id),

            payment_terms =
                COALESCE(%s, payment_terms),

            website =
                COALESCE(%s, website),

            status =
                COALESCE(%s, status),

            city_id =
                COALESCE(%s, city_id)

        WHERE supplier_id = %s
    """,
    (
        company_name,
        contact_person,
        phone,
        email,
        supplier_address,
        tax_id,
        payment_terms,
        website,
        status,
        city_id,
        supplier_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE SUPPLIER
# -----------------------------
def delete_supplier(
    supplier_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM supplies
        WHERE supplier_id = %s
        LIMIT 1
    """, (supplier_id,))

    if cur.fetchone():

        raise Exception(
            "Cannot delete supplier because supplies records exist"
        )

    cur.execute("""
        SELECT 1
        FROM product_suppliers
        WHERE supplier_id = %s
        LIMIT 1
    """, (supplier_id,))

    if cur.fetchone():

        raise Exception(
            "Cannot delete supplier because product-supplier relations exist"
        )

    cur.execute("""
        DELETE FROM supplier
        WHERE supplier_id = %s
    """, (supplier_id,))

    conn.commit()

    cur.close()
    conn.close()