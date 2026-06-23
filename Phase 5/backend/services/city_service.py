from database import get_connection


def get_all_cities():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            city_name,
            zipcode,
            region,
            country
        FROM city
        ORDER BY city_id DESC
        LIMIT 500;
    """)

    rows = cur.fetchall()

    cities = []

    for row in rows:
        cities.append({
            "city_name": row[0],
            "zipcode": row[1],
            "region": row[2],
            "country": row[3]
        })

    cur.close()
    conn.close()

    return cities


def get_total_cities():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COUNT(*)
        FROM city
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return total

# -----------------------------
# GET CITY BY ID
# -----------------------------
def get_city_by_id(city_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            city_id,
            city_name,
            zipcode,
            region,
            country
        FROM city
        WHERE city_id = %s
    """, (city_id,))

    row = cur.fetchone()

    cur.close()
    conn.close()

    if not row:
        return None

    return {
        "city_id": row[0],
        "city_name": row[1],
        "zipcode": row[2],
        "region": row[3],
        "country": row[4]
    }


# -----------------------------
# CREATE CITY
# -----------------------------
def create_city(
    city_name,
    zipcode=None,
    region=None,
    country=None
):

    conn = get_connection()
    cur = conn.cursor()

    # city name unique
    cur.execute("""
        SELECT 1
        FROM city
        WHERE city_name = %s
    """, (city_name,))

    if cur.fetchone():
        raise Exception("City name already exists")

    # zipcode unique
    if zipcode:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE zipcode = %s
        """, (zipcode,))

        if cur.fetchone():
            raise Exception("Zipcode already exists")

    # next id
    cur.execute("""
        SELECT COUNT(*)
        FROM city
    """)

    city_id = cur.fetchone()[0] + 1

    cur.execute("""
        INSERT INTO city
        (
            city_id,
            city_name,
            zipcode,
            region,
            country
        )
        VALUES (%s,%s,%s,%s,%s)
    """,
    (
        city_id,
        city_name,
        zipcode,
        region,
        country
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# UPDATE CITY
# -----------------------------
def update_city(
    city_id,
    city_name=None,
    zipcode=None,
    region=None,
    country=None
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM city
        WHERE city_id = %s
    """, (city_id,))

    if not cur.fetchone():
        raise Exception("City not found")

    # unique city name
    if city_name:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE city_name = %s
              AND city_id <> %s
        """, (city_name, city_id))

        if cur.fetchone():
            raise Exception("City name already exists")

    # unique zipcode
    if zipcode:

        cur.execute("""
            SELECT 1
            FROM city
            WHERE zipcode = %s
              AND city_id <> %s
        """, (zipcode, city_id))

        if cur.fetchone():
            raise Exception("Zipcode already exists")

    cur.execute("""
        UPDATE city
        SET
            city_name = COALESCE(%s, city_name),
            zipcode = COALESCE(%s, zipcode),
            region = COALESCE(%s, region),
            country = COALESCE(%s, country)
        WHERE city_id = %s
    """,
    (
        city_name,
        zipcode,
        region,
        country,
        city_id
    ))

    conn.commit()

    cur.close()
    conn.close()


# -----------------------------
# DELETE CITY
# -----------------------------
def delete_city(city_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM city
        WHERE city_id = %s
    """, (city_id,))

    if not cur.fetchone():
        raise Exception("City not found")

    # branch
    cur.execute("""
        SELECT 1
        FROM branch
        WHERE city_id = %s
        LIMIT 1
    """, (city_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete city because it is used by Branch"
        )

    # warehouse
    cur.execute("""
        SELECT 1
        FROM warehouse
        WHERE city_id = %s
        LIMIT 1
    """, (city_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete city because it is used by Warehouse"
        )

    # employee
    cur.execute("""
        SELECT 1
        FROM employee
        WHERE city_id = %s
        LIMIT 1
    """, (city_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete city because it is used by Employee"
        )

    # supplier
    cur.execute("""
        SELECT 1
        FROM supplier
        WHERE city_id = %s
        LIMIT 1
    """, (city_id,))

    if cur.fetchone():
        raise Exception(
            "Cannot delete city because it is used by Supplier"
        )

    cur.execute("""
        DELETE FROM city
        WHERE city_id = %s
    """, (city_id,))

    conn.commit()

    cur.close()
    conn.close()