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