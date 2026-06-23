from database import get_connection


# -----------------------------
# GET ALL WORKS
# -----------------------------
def get_all_works():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            w.work_id,
            w.work_phone,
            w.work_status,
            w.work_email,
            c.city_name

        FROM work_at w

        LEFT JOIN city c
            ON w.city_id = c.city_id

        ORDER BY w.work_id ASC;
    """)

    rows = cur.fetchall()

    works = []

    for row in rows:
        works.append({
            "work_id": row[0],
            "work_phone": row[1],
            "work_status": row[2],
            "work_email": row[3],
            "city_name": row[4]
        })

    cur.close()
    conn.close()

    return works


# -----------------------------
# TOTAL WORKS
# -----------------------------
def get_total_works():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM work_at
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total