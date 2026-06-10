-- ============================================================
-- PROCEDURE 1: update_shipment_status
-- Advances a shipment's status through a simple lifecycle:
--   pending → in_transit → delivered
-- Updates actual_arrival_date when delivered.
-- Appends a timestamped note to the shipment.notes column.
-- Demonstrates: DML (UPDATE), branching, exception, records.
-- ============================================================
CREATE OR REPLACE PROCEDURE update_shipment_status(
    p_shipment_id   INT,
    p_new_status    VARCHAR(50),
    p_operator_note VARCHAR(255) DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_shipment  RECORD;
    v_note_text TEXT;
BEGIN
    -- Fetch the shipment
    SELECT shipment_id, status, notes, expected_arrival_date
    INTO   v_shipment
    FROM   shipment
    WHERE  shipment_id = p_shipment_id
    FOR UPDATE;          -- lock the row
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Shipment % not found.', p_shipment_id;
    END IF;
 
    -- Validate the transition
    IF v_shipment.status = 'delivered' THEN
        RAISE EXCEPTION 'Shipment % is already delivered and cannot be updated.',
                        p_shipment_id;
    END IF;
 
    IF p_new_status NOT IN ('pending', 'in_transit', 'delivered', 'cancelled') THEN
        RAISE EXCEPTION 'Invalid status value: %.', p_new_status;
    END IF;
 
    -- Build a note string
    v_note_text := format('[%s] Status changed: %s → %s.',
                          NOW()::TEXT,
                          v_shipment.status,
                          p_new_status);
    IF p_operator_note IS NOT NULL THEN
        v_note_text := v_note_text || ' Note: ' || p_operator_note;
    END IF;
 
    -- Apply the update
    UPDATE shipment
    SET    status               = p_new_status,
           actual_arrival_date  = CASE
                                      WHEN p_new_status = 'delivered'
                                      THEN CURRENT_DATE
                                      ELSE actual_arrival_date
                                  END,
           notes                = COALESCE(notes || E'\n', '') || v_note_text
    WHERE  shipment_id = p_shipment_id;
 
    RAISE NOTICE 'Shipment % updated to status "%".', p_shipment_id, p_new_status;
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'update_shipment_status failed: %', SQLERRM;
END;
$$;