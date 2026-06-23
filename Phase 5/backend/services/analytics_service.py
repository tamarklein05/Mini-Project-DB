from database import get_connection


def get_shipments_by_status(status):

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("BEGIN")

        cur.execute(
            "SELECT get_shipments_by_status(%s::varchar)",
            (status,)
        )

        cursor_name = cur.fetchone()[0]

        cur.execute(f'FETCH ALL FROM "{cursor_name}"')
        rows = cur.fetchall()

        conn.commit()

        return [
            {
                "shipment_id": row[0],
                "status": row[1],
                "tracking_number": row[2],
                "expected_arrival_date": row[3],
                "actual_arrival_date": row[4],
                "notes": row[5],
                "shipping_company_name": row[6],
                "contact_phone": row[7],
                "vehicle_type": row[8]
            }
            for row in rows
        ]

    finally:
        cur.close()
        conn.close()


def get_shipments_by_company(company_id):

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("BEGIN")

        cur.execute(
            "SELECT get_shipments_by_company(%s::int)",
            (company_id,)
        )

        cursor_name = cur.fetchone()[0]

        cur.execute(f'FETCH ALL FROM "{cursor_name}"')
        rows = cur.fetchall()

        conn.commit()

        return [
            {
                "shipment_id": row[0],
                "status": row[1],
                "tracking_number": row[2],
                "expected_arrival_date": row[3],
                "actual_arrival_date": row[4],
                "shipping_company_name": row[5],
                "status_label": row[6]
            }
            for row in rows
        ]

    finally:
        cur.close()
        conn.close()