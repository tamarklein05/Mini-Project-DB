-- ============================================================
-- Function 1: get_shipments_by_status
-- Returns a ref cursor of shipments filtered by status,
-- joined with shipping company details.
-- Demonstrates: parameter, ref cursor, explicit cursor for
--               validation, branching, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION get_shipments_by_status(p_status VARCHAR)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    ref         REFCURSOR := 'shipments_by_status_cursor';
    v_count     INT;
BEGIN
    -- Check that at least one shipment exists with this status
    SELECT COUNT(*) INTO v_count
    FROM shipment
    WHERE status = p_status;

    IF v_count = 0 THEN
        RAISE NOTICE 'No shipments found with status "%".', p_status;
    ELSE
        RAISE NOTICE 'Found % shipment(s) with status "%".', v_count, p_status;
    END IF;

    -- Open the ref cursor with the result set
    OPEN ref FOR
        SELECT
            s.shipment_id,
            s.status,
            s.tracking_number,
            s.expected_arrival_date,
            s.actual_arrival_date,
            s.notes,
            sc.shipping_company_name,
            sc.contact_phone,
            sc.vehicle_type
        FROM shipment s
        LEFT JOIN shipping_company sc ON sc.shipping_company_id = s.shipping_company_id
        WHERE s.status = p_status
        ORDER BY s.expected_arrival_date;

    RETURN ref;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'get_shipments_by_status failed: %', SQLERRM;
END;
$$;