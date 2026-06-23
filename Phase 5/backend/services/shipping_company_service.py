from database import get_connection


# -----------------------------
# GET ALL SHIPPING COMPANIES
# -----------------------------
def get_all_shipping_companies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            shipping_company_id,
            shipping_company_name,
            contact_phone,
            email,
            vehicle_type,
            status,
            contract_number
        FROM shipping_company
        ORDER BY shipping_company_id ASC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    companies = []

    for row in rows:
        companies.append({
            "shipping_company_id": row[0],
            "shipping_company_name": row[1],
            "contact_phone": row[2],
            "email": row[3],
            "vehicle_type": row[4],
            "status": row[5],
            "contract_number": row[6]
        })

    cur.close()
    conn.close()

    return companies


# -----------------------------
# TOTAL SHIPPING COMPANIES
# -----------------------------
def get_total_shipping_companies():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM shipping_company
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET SHIPPING COMPANY BY ID
# -----------------------------
def get_shipping_company_by_id(
    shipping_company_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            shipping_company_id,
            shipping_company_name,
            contact_phone,
            email,
            service_regions,
            contract_number,
            vehicle_type,
            status
        FROM shipping_company
        WHERE shipping_company_id = %s
    """, (shipping_company_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "shipping_company_id": row[0],
        "shipping_company_name": row[1],
        "contact_phone": row[2],
        "email": row[3],
        "service_regions": row[4],
        "contract_number": row[5],
        "vehicle_type": row[6],
        "status": row[7]
    }

# -----------------------------
# CREATE SHIPPING COMPANY
# -----------------------------
def create_shipping_company(
    shipping_company_name=None,
    contact_phone=None,
    email=None,
    service_regions=None,
    contract_number=None,
    vehicle_type=None,
    status=None
):

    if status and status not in (
        "active",
        "inactive"
    ):
        raise Exception("Invalid status")

    if vehicle_type and vehicle_type not in (
        "car",
        "truck",
        "motorcycle",
        "van"
    ):
        raise Exception("Invalid vehicle type")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM shipping_company
    """)

    shipping_company_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO shipping_company
        (
            shipping_company_id,
            shipping_company_name,
            contact_phone,
            email,
            service_regions,
            contract_number,
            vehicle_type,
            status
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        shipping_company_id,
        shipping_company_name,
        contact_phone,
        email,
        service_regions,
        contract_number,
        vehicle_type,
        status
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE SHIPPING COMPANY
# -----------------------------
def update_shipping_company(
    shipping_company_id,
    shipping_company_name=None,
    contact_phone=None,
    email=None,
    service_regions=None,
    contract_number=None,
    vehicle_type=None,
    status=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM shipping_company
        WHERE shipping_company_id = %s
    """, (shipping_company_id,))

    if not cur.fetchone():
        raise Exception(
            "Shipping company not found"
        )

    if status and status not in (
        "active",
        "inactive"
    ):
        raise Exception("Invalid status")

    if vehicle_type and vehicle_type not in (
        "car",
        "truck",
        "motorcycle",
        "van"
    ):
        raise Exception("Invalid vehicle type")

    cur.execute("""
        UPDATE shipping_company
        SET
            shipping_company_name =
                COALESCE(%s, shipping_company_name),

            contact_phone =
                COALESCE(%s, contact_phone),

            email =
                COALESCE(%s, email),

            service_regions =
                COALESCE(%s, service_regions),

            contract_number =
                COALESCE(%s, contract_number),

            vehicle_type =
                COALESCE(%s, vehicle_type),

            status =
                COALESCE(%s, status)

        WHERE shipping_company_id = %s
    """,
    (
        shipping_company_name,
        contact_phone,
        email,
        service_regions,
        contract_number,
        vehicle_type,
        status,
        shipping_company_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE SHIPPING COMPANY
# -----------------------------
def delete_shipping_company(
    shipping_company_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        DELETE FROM shipping_company
        WHERE shipping_company_id = %s
    """, (shipping_company_id,))

    conn.commit()

    cur.close()
    conn.close()