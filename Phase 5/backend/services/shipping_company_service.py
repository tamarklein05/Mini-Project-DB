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
        ORDER BY shipping_company_id ASC;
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