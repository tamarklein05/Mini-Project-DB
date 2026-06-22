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
        ORDER BY city_id DESC;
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