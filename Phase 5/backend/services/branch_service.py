import psycopg2

from database import get_connection


# -----------------------------
# GET ALL BRANCHES
# -----------------------------
def get_all_branches():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT
      b.branch_id,
      b.branch_name,
      b.branch_address,
      b.phone,
      c.city_name,
      b.opening_date
    FROM branch b
    LEFT JOIN city c ON b.city_id = c.city_id
    ORDER BY b.branch_id DESC
    LIMIT 500;
    """)

    rows = cur.fetchall()

    print("ROWS:", rows)

    branches = []

    for row in rows:
      branches.append({
        "branch_id": row[0],
        "branch_name": row[1],
        "branch_address": row[2],
        "phone": row[3],
        "city_name": row[4],
        "opening_date": row[5]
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

# -----------------------------
# GET NEXT BRANCH ID
# -----------------------------
def get_next_branch_id():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COALESCE(MAX(branch_id), 0) + 1
        FROM branch
    """)

    next_id = cur.fetchone()[0]

    cur.close()
    conn.close()

    return next_id


# -----------------------------
# CHECK CITY EXISTS
# -----------------------------
def city_exists(city_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM city
        WHERE city_id = %s
    """, (city_id,))

    exists = cur.fetchone() is not None

    cur.close()
    conn.close()

    return exists


# -----------------------------
# CHECK WORK EXISTS
# -----------------------------
def work_exists(work_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM work_at
        WHERE work_id = %s
    """, (work_id,))

    exists = cur.fetchone() is not None

    cur.close()
    conn.close()

    return exists

# -----------------------------
# GET BRANCH BY ID
# -----------------------------
def get_branch_by_id(branch_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            branch_id,
            branch_name,
            branch_address,
            phone,
            opening_date,
            city_id,
            work_id
        FROM branch
        WHERE branch_id = %s
    """, (branch_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "branch_id": row[0],
        "branch_name": row[1],
        "branch_address": row[2],
        "phone": row[3],
        "opening_date": str(row[4]) if row[4] else "",
        "city_id": row[5],
        "work_id": row[6]
    }

# -----------------------------
# CREATE BRANCH
# -----------------------------
def create_branch(
    branch_name,
    branch_address=None,
    phone=None,
    city_id=None,
    work_id=None,
    opening_date=None
):

    if not branch_name or not branch_name.strip():
        raise ValueError("Branch name is required")

    if city_id:
        if not city_exists(city_id):
            raise ValueError("City does not exist")

    if work_id:
        if not work_exists(work_id):
            raise ValueError("Work ID does not exist")

    branch_id = get_next_branch_id()

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO branch
        (
            branch_id,
            branch_name,
            branch_address,
            phone,
            opening_date,
            city_id,
            work_id
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s)
    """,
    (
        branch_id,
        branch_name,
        branch_address or None,
        phone or None,
        opening_date or None,
        city_id or None,
        work_id or None
    ))

    conn.commit()

    cur.close()
    conn.close()

    return True


# -----------------------------
# UPDATE BRANCH
# -----------------------------
def update_branch(
    branch_id,
    branch_name=None,
    branch_address=None,
    phone=None,
    city_id=None,
    work_id=None,
    opening_date=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM branch
        WHERE branch_id = %s
    """, (branch_id,))

    if cur.fetchone() is None:
        cur.close()
        conn.close()
        raise ValueError("Branch not found")

    if city_id:
        if not city_exists(city_id):
            cur.close()
            conn.close()
            raise ValueError("City does not exist")

    if work_id:
        if not work_exists(work_id):
            cur.close()
            conn.close()
            raise ValueError("Work ID does not exist")

    cur.execute("""
        UPDATE branch
        SET
            branch_name = COALESCE(%s, branch_name),
            branch_address = COALESCE(%s, branch_address),
            phone = COALESCE(%s, phone),
            opening_date = COALESCE(%s, opening_date),
            city_id = COALESCE(%s, city_id),
            work_id = COALESCE(%s, work_id)
        WHERE branch_id = %s
    """,
    (
        branch_name,
        branch_address,
        phone,
        opening_date,
        city_id,
        work_id,
        branch_id
    ))

    conn.commit()

    cur.close()
    conn.close()

    return True


# -----------------------------
# DELETE BRANCH
# -----------------------------
def delete_branch(branch_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM branch
        WHERE branch_id = %s
    """, (branch_id,))

    if cur.fetchone() is None:
        cur.close()
        conn.close()
        raise ValueError("Branch not found")

    try:

        cur.execute("""
            DELETE FROM branch
            WHERE branch_id = %s
        """, (branch_id,))

        conn.commit()

    except psycopg2.Error:

        conn.rollback()

        cur.close()
        conn.close()

        raise ValueError(
            "Cannot delete branch because related records exist"
        )

    cur.close()
    conn.close()

    return True
