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

        ORDER BY w.work_id ASC
        LIMIT 500;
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

# -----------------------------
# GET WORK BY ID
# -----------------------------
def get_work_by_id(work_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            work_id,
            work_phone,
            work_status,
            work_email,
            city_id
        FROM work_at
        WHERE work_id = %s
    """, (work_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "work_id": row[0],
        "work_phone": row[1],
        "work_status": row[2],
        "work_email": row[3],
        "city_id": row[4]
    }

# -----------------------------
# CREATE WORK
# -----------------------------
def create_work(
    work_phone=None,
    work_status=None,
    work_email=None,
    city_id=None
):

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
        FROM work_at
    """)

    work_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO work_at
        (
            work_id,
            work_phone,
            work_status,
            work_email,
            city_id
        )
        VALUES
        (
            %s,%s,%s,%s,%s
        )
    """,
    (
        work_id,
        work_phone,
        work_status,
        work_email,
        city_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# UPDATE WORK
# -----------------------------
def update_work(
    work_id,
    work_phone=None,
    work_status=None,
    work_email=None,
    city_id=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM work_at
        WHERE work_id = %s
    """, (work_id,))

    if not cur.fetchone():

        raise Exception(
            "Work record not found"
        )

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
        UPDATE work_at
        SET
            work_phone =
                COALESCE(%s, work_phone),

            work_status =
                COALESCE(%s, work_status),

            work_email =
                COALESCE(%s, work_email),

            city_id =
                COALESCE(%s, city_id)

        WHERE work_id = %s
    """,
    (
        work_phone,
        work_status,
        work_email,
        city_id,
        work_id
    ))

    conn.commit()

    cur.close()
    conn.close()

# -----------------------------
# DELETE WORK
# -----------------------------
def delete_work(work_id):

    conn = get_connection()
    cur = conn.cursor()

    dependencies = [
        "branch",
        "employee",
        "warehouse"
    ]

    for table in dependencies:

        cur.execute(
            f"""
            SELECT 1
            FROM {table}
            WHERE work_id = %s
            LIMIT 1
            """,
            (work_id,)
        )

        if cur.fetchone():

            raise Exception(
                f"Cannot delete work record because related records exist in {table}"
            )

    cur.execute("""
        DELETE FROM work_at
        WHERE work_id = %s
    """, (work_id,))

    conn.commit()

    cur.close()
    conn.close()