from database import get_connection


def get_all_branch_warehouse():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            b.branch_name,
            w.warehouse_name,
            bw.delivery_days,
            bw.is_primary
        FROM branch_warehouse bw
        JOIN branch b
            ON bw.branch_id = b.branch_id
        JOIN warehouse w
            ON bw.warehouse_id = w.warehouse_id
        ORDER BY bw.branch_id ASC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    relations = []

    for row in rows:
        relations.append({
            "branch_name": row[0],
            "warehouse_name": row[1],
            "delivery_days": row[2],
            "is_primary": row[3]
        })

    cur.close()
    conn.close()

    return relations


def get_total_branch_warehouse():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM branch_warehouse
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET RELATION BY IDS
# -----------------------------
def get_branch_warehouse_by_id(
    branch_id,
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            branch_id,
            warehouse_id,
            delivery_days,
            is_primary
        FROM branch_warehouse
        WHERE branch_id = %s
          AND warehouse_id = %s
    """, (branch_id, warehouse_id))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "branch_id": row[0],
        "warehouse_id": row[1],
        "delivery_days": row[2],
        "is_primary": row[3]
    }


# -----------------------------
# CREATE RELATION
# -----------------------------
def create_branch_warehouse(
    branch_id,
    warehouse_id,
    delivery_days=None,
    is_primary=None
):

    conn = get_connection()
    cur = conn.cursor()

    # Branch exists
    cur.execute(
        """
        SELECT 1
        FROM branch
        WHERE branch_id = %s
        """,
        (branch_id,)
    )

    if not cur.fetchone():
        raise Exception("Branch ID does not exist")

    # Warehouse exists
    cur.execute(
        """
        SELECT 1
        FROM warehouse
        WHERE warehouse_id = %s
        """,
        (warehouse_id,)
    )

    if not cur.fetchone():
        raise Exception("Warehouse ID does not exist")

    # Relation already exists
    cur.execute(
        """
        SELECT 1
        FROM branch_warehouse
        WHERE branch_id = %s
          AND warehouse_id = %s
        """,
        (branch_id, warehouse_id)
    )

    if cur.fetchone():
        raise Exception("Relation already exists")

    cur.execute("""
        INSERT INTO branch_warehouse
        (
            branch_id,
            warehouse_id,
            delivery_days,
            is_primary
        )
        VALUES (%s,%s,%s,%s)
    """,
    (
        branch_id,
        warehouse_id,
        delivery_days,
        is_primary
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# UPDATE RELATION
# -----------------------------
def update_branch_warehouse(
    branch_id,
    warehouse_id,
    delivery_days=None,
    is_primary=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM branch_warehouse
        WHERE branch_id = %s
          AND warehouse_id = %s
    """,
    (
        branch_id,
        warehouse_id
    ))

    if not cur.fetchone():
        raise Exception("Relation not found")

    cur.execute("""
        UPDATE branch_warehouse
        SET
            delivery_days =
                COALESCE(%s, delivery_days),

            is_primary =
                COALESCE(%s, is_primary)

        WHERE branch_id = %s
          AND warehouse_id = %s
    """,
    (
        delivery_days,
        is_primary,
        branch_id,
        warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# DELETE RELATION
# -----------------------------
def delete_branch_warehouse(
    branch_id,
    warehouse_id
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM branch_warehouse
        WHERE branch_id = %s
          AND warehouse_id = %s
    """,
    (
        branch_id,
        warehouse_id
    ))

    if not cur.fetchone():
        raise Exception("Relation not found")

    cur.execute("""
        DELETE FROM branch_warehouse
        WHERE branch_id = %s
          AND warehouse_id = %s
    """,
    (
        branch_id,
        warehouse_id
    ))

    conn.commit()

    cur.close()
    conn.close()