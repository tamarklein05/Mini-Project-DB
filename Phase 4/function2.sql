-- ============================================================
-- Function: get_shipments_by_company
-- Returns a ref cursor of all shipments for a given shipping
-- company, including status and tracking details.
-- Demonstrates: parameter, ref cursor, SELECT INTO branching,
--               CASE expression, exception.
-- ============================================================
 
CREATE OR REPLACE FUNCTION get_shipments_by_company(p_company_id INT)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    ref           REFCURSOR := 'shipments_by_company_cursor';
    v_count       INT;
    v_company_nm  VARCHAR;
BEGIN
    -- Check company exists
    SELECT shipping_company_name INTO v_company_nm
    FROM shipping_company
    WHERE shipping_company_id = p_company_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Shipping company with id % does not exist.', p_company_id;
    END IF;
 
    -- Count shipments for this company
    SELECT COUNT(*) INTO v_count
    FROM shipment
    WHERE shipping_company_id = p_company_id;
 
    IF v_count = 0 THEN
        RAISE EXCEPTION 'No shipments found for company "%".', v_company_nm;
    END IF;
 
    RAISE NOTICE 'Found % shipment(s) for company "%".', v_count, v_company_nm;
 
    -- Open the ref cursor
    OPEN ref FOR
        SELECT  s.shipment_id,
                s.status,
                s.tracking_number,
                s.expected_arrival_date,
                s.actual_arrival_date,
                sc.shipping_company_name,
                CASE
                    WHEN s.status = 'delivered'  THEN 'completed'
                    WHEN s.status = 'in_transit' THEN 'on the way'
                    WHEN s.status = 'pending'    THEN 'waiting'
                    ELSE                              'cancelled'
                END AS status_label
        FROM    shipment s
        JOIN    shipping_company sc ON sc.shipping_company_id = s.shipping_company_id
        WHERE   s.shipping_company_id = p_company_id
        ORDER BY s.expected_arrival_date;
 
    RETURN ref;
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'get_shipments_by_company failed: %', SQLERRM;
END;
$$;