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
        ORDER BY employee_id ASC;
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