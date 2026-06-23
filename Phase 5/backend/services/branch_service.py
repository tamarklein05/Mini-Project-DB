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


# -----------------------------
# VALIDATION
# -----------------------------
def validate_branch(data, is_update=False):
    required_fields = [
        "branch_name",
        "branch_address",
        "phone",
        "city_id",
        "opening_date"
    ]

    # חובה רק בהוספה
    if not is_update:
        for field in required_fields:
            if field not in data or data[field] in [None, ""]:
                raise ValueError(f"Missing field: {field}")

    # branch_name
    if "branch_name" in data and not isinstance(data["branch_name"], str):
        raise ValueError("branch_name must be string")

    # phone
    if "phone" in data:
        if not isinstance(data["phone"], str):
            raise ValueError("phone must be string")
        if len(data["phone"]) < 7:
            raise ValueError("phone is too short")

    # city_id
    if "city_id" in data:
        try:
            data["city_id"] = int(data["city_id"])
        except:
            raise ValueError("city_id must be integer")

    return data


# -----------------------------
# ADD BRANCH
# -----------------------------
def add_branch(data):
    conn = get_connection()
    cur = conn.cursor()

    try:
        data = validate_branch(data)

        # בדיקה שהעיר קיימת
        cur.execute("""
            SELECT city_name
            FROM city
            WHERE city_id = %s
        """, (data["city_id"],))

        city = cur.fetchone()

        if not city:
            raise ValueError("City ID does not exist")

        cur.execute("""
            INSERT INTO branch (
                branch_name,
                branch_address,
                phone,
                city_id,
                opening_date
            )
            VALUES (%s, %s, %s, %s, %s)
        """, (
            data["branch_name"],
            data["branch_address"],
            data["phone"],
            data["city_id"],
            data["opening_date"]
        ))

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        cur.close()
        conn.close()

# -----------------------------
# GET BY ID
# -----------------------------
def get_branch_by_id(branch_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT branch_id, branch_name, branch_address, phone, city_id, opening_date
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
        "city_id": row[4],
        "opening_date": row[5]
    }


# -----------------------------
# UPDATE BRANCH
# -----------------------------
def update_branch(branch_id, data):
    conn = get_connection()
    cur = conn.cursor()

    try:
        existing = get_branch_by_id(branch_id)

        if not existing:
            raise ValueError("Branch not found")

        data = validate_branch(data, is_update=True)

        updated = {
            "branch_name": data.get("branch_name", existing["branch_name"]),
            "branch_address": data.get("branch_address", existing["branch_address"]),
            "phone": data.get("phone", existing["phone"]),
            "city_id": data.get("city_id", existing["city_id"]),
            "opening_date": data.get("opening_date", existing["opening_date"]),
        }

        cur.execute("""
            UPDATE branch
            SET branch_name = %s,
                branch_address = %s,
                phone = %s,
                city_id = %s,
                opening_date = %s
            WHERE branch_id = %s
        """, (
            updated["branch_name"],
            updated["branch_address"],
            updated["phone"],
            updated["city_id"],
            updated["opening_date"],
            branch_id
        ))

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        cur.close()
        conn.close()


# -----------------------------
# DELETE BRANCH
# -----------------------------
def delete_branch(branch_id):
    conn = get_connection()
    cur = conn.cursor()

    try:
        # בדיקת קיום
        if not get_branch_by_id(branch_id):
            raise ValueError("Branch not found")

        # ❌ חוסם אם יש עובדים
        cur.execute("""
            SELECT COUNT(*)
            FROM employee
            WHERE branch_id = %s
        """, (branch_id,))
        if cur.fetchone()[0] > 0:
            raise ValueError("Cannot delete branch: employees are assigned to this branch")

        # ❌ חוסם אם יש shipments
        cur.execute("""
            SELECT COUNT(*)
            FROM shipment
            WHERE branch_id = %s
        """, (branch_id,))
        if cur.fetchone()[0] > 0:
            raise ValueError("Cannot delete branch: shipments exist for this branch")

        # 🗑️ מוחק תלויים שמותר
        cur.execute("""
            DELETE FROM branch_warehouse
            WHERE branch_id = %s
        """, (branch_id,))

        cur.execute("""
            DELETE FROM work_at
            WHERE branch_id = %s
        """, (branch_id,))

        # 🗑️ מוחק את הסניף
        cur.execute("""
            DELETE FROM branch
            WHERE branch_id = %s
        """, (branch_id,))

        conn.commit()

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        cur.close()
        conn.close()