-- ============================================================
-- Procedure: reassign_shipments
-- Moves all pending shipments from one shipping company to
-- another. Validates both companies exist and target is active.
-- Demonstrates: implicit cursor loop, DML (UPDATE), branching,
--               records, exception.
-- ============================================================
 
CREATE OR REPLACE PROCEDURE reassign_shipments(
    p_from_company_id  INT,
    p_to_company_id    INT
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_rec          RECORD;
    v_from_name    VARCHAR;
    v_to_name      VARCHAR;
    v_to_status    VARCHAR;
    v_updated      INT := 0;
BEGIN
    -- Check source company exists
    SELECT shipping_company_name INTO v_from_name
    FROM shipping_company
    WHERE shipping_company_id = p_from_company_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Source company with id % does not exist.', p_from_company_id;
    END IF;
 
    -- Check target company exists and is active
    SELECT shipping_company_name, status
    INTO   v_to_name, v_to_status
    FROM   shipping_company
    WHERE  shipping_company_id = p_to_company_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Target company with id % does not exist.', p_to_company_id;
    END IF;
 
    IF v_to_status <> 'active' THEN
        RAISE EXCEPTION 'Target company "%" is not active.', v_to_name;
    END IF;
 
    IF p_from_company_id = p_to_company_id THEN
        RAISE EXCEPTION 'Source and target company cannot be the same.';
    END IF;
 
    RAISE NOTICE 'Reassigning pending shipments from "%" to "%".',
        v_from_name, v_to_name;
 
    -- Loop over all pending shipments from the source company
    FOR v_rec IN
        SELECT shipment_id, tracking_number
        FROM   shipment
        WHERE  shipping_company_id = p_from_company_id
          AND  status              = 'pending'
        ORDER BY shipment_id
    LOOP
        UPDATE shipment
        SET    shipping_company_id = p_to_company_id,
               status              = 'in_transit'
        WHERE  shipment_id = v_rec.shipment_id;
 
        v_updated := v_updated + 1;
 
        RAISE NOTICE '  Shipment #% (tracking: %) reassigned.',
            v_rec.shipment_id, v_rec.tracking_number;
    END LOOP;
 
    IF v_updated = 0 THEN
        RAISE NOTICE 'No pending shipments found for company "%".', v_from_name;
    ELSE
        RAISE NOTICE '% shipment(s) reassigned from "%" to "%".',
            v_updated, v_from_name, v_to_name;
    END IF;
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'reassign_shipments failed: %', SQLERRM;
END;
$$;