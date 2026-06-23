from database import get_connection


def get_all_employees():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            first_name,
            last_name,
            phone,
            email,
            hire_date,
            status,
            salary
        FROM employee
        ORDER BY employee_id ASC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    employees = []

    for row in rows:
        employees.append({
            "first_name": row[0],
            "last_name": row[1],
            "phone": row[2],
            "email": row[3],
            "hire_date": row[4],
            "status": row[5],
            "salary": row[6]
        })

    cur.close()
    conn.close()

    return employees


def get_total_employees():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM employee
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET EMPLOYEE BY ID
# -----------------------------
def get_employee_by_id(employee_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            employee_id,
            first_name,
            last_name,
            phone,
            email,
            hire_date,
            branch_id,
            city_name,
            status,
            salary,
            hours_work,
            city_id,
            work_id
        FROM employee
        WHERE employee_id = %s
    """, (employee_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "employee_id": row[0],
        "first_name": row[1],
        "last_name": row[2],
        "phone": row[3],
        "email": row[4],
        "hire_date": str(row[5]) if row[5] else None,
        "branch_id": row[6],
        "city_name": row[7],
        "status": row[8],
        "salary": row[9],
        "hours_work": row[10],
        "city_id": row[11],
        "work_id": row[12]
    }


# -----------------------------
# CREATE EMPLOYEE
# -----------------------------
def create_employee(
    first_name=None,
    last_name=None,
    phone=None,
    email=None,
    hire_date=None,
    branch_id=None,
    city_name=None,
    status=None,
    salary=None,
    hours_work=None,
    city_id=None,
    work_id=None
):

    if not phone:
        raise Exception("Phone is required")

    if status and status not in (
        "Active",
        "Inactive",
        "On Leave"
    ):
        raise Exception("Invalid status")

    conn = get_connection()
    cur = conn.cursor()

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception("City ID does not exist")

    if work_id:

        cur.execute("""
            SELECT 1
            FROM work_at
            WHERE work_id = %s
        """, (work_id,))

        if not cur.fetchone():
            raise Exception("Work ID does not exist")

    cur.execute("""
        SELECT COUNT(*)
        FROM employee
    """)

    employee_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO employee
        (
            employee_id,
            first_name,
            last_name,
            phone,
            email,
            hire_date,
            branch_id,
            city_name,
            status,
            salary,
            hours_work,
            city_id,
            work_id
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s,%s
        )
    """,
    (
        employee_id,
        first_name,
        last_name,
        phone,
        email,
        hire_date,
        branch_id,
        city_name,
        status,
        salary,
        hours_work,
        city_id,
        work_id
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# UPDATE EMPLOYEE
# -----------------------------
def update_employee(
    employee_id,
    first_name=None,
    last_name=None,
    phone=None,
    email=None,
    hire_date=None,
    branch_id=None,
    city_name=None,
    status=None,
    salary=None,
    hours_work=None,
    city_id=None,
    work_id=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM employee
        WHERE employee_id = %s
    """, (employee_id,))

    if not cur.fetchone():
        raise Exception("Employee not found")

    if status and status not in (
        "Active",
        "Inactive",
        "On Leave"
    ):
        raise Exception("Invalid status")

    if city_id:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_id = %s
        """, (city_id,))

        if not cur.fetchone():
            raise Exception("City ID does not exist")

    if work_id:

        cur.execute("""
            SELECT 1
            FROM work_at
            WHERE work_id = %s
        """, (work_id,))

        if not cur.fetchone():
            raise Exception("Work ID does not exist")

    cur.execute("""
        UPDATE employee
        SET
            first_name = COALESCE(%s, first_name),
            last_name = COALESCE(%s, last_name),
            phone = COALESCE(%s, phone),
            email = COALESCE(%s, email),
            hire_date = COALESCE(%s, hire_date),
            branch_id = COALESCE(%s, branch_id),
            city_name = COALESCE(%s, city_name),
            status = COALESCE(%s, status),
            salary = COALESCE(%s, salary),
            hours_work = COALESCE(%s, hours_work),
            city_id = COALESCE(%s, city_id),
            work_id = COALESCE(%s, work_id)
        WHERE employee_id = %s
    """,
    (
        first_name,
        last_name,
        phone,
        email,
        hire_date,
        branch_id,
        city_name,
        status,
        salary,
        hours_work,
        city_id,
        work_id,
        employee_id
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# DELETE EMPLOYEE
# -----------------------------
def delete_employee(employee_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM employee
        WHERE employee_id = %s
    """, (employee_id,))

    if not cur.fetchone():
        raise Exception("Employee not found")

    cur.execute("""
        SELECT 1
        FROM warehouse
        WHERE employee_id = %s
        LIMIT 1
    """, (employee_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete employee because it is used by Warehouse"
        )

    cur.execute("""
        DELETE FROM employee
        WHERE employee_id = %s
    """, (employee_id,))

    conn.commit()

    cur.close()
    conn.close()