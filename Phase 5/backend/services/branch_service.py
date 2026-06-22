from database import get_connection


# -----------------------------
# GET ALL BRANCHES
# -----------------------------
def get_all_branches():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT
        b.branch_name,
        b.branch_address,
        b.phone,
        c.city_name,
        b.opening_date
    FROM branch b
    LEFT JOIN city c ON b.city_id = c.city_id
    ORDER BY b.branch_id DESC;
   """)

    rows = cur.fetchall()

    print("ROWS:", rows)  # 🔥 בדיקה

    branches = []

    for row in rows:
        branches.append({
            "branch_name": row[0],
            "branch_address": row[1],
            "phone": row[2],
            "city_name": row[3],
            "opening_date": row[4]
        })

    cur.close()
    conn.close()

    return branches

# -----------------------------
# GET TOTAL BRANCHES
# -----------------------------
def get_total_branches():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM branch
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total


