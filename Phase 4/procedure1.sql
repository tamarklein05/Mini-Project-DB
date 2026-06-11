-- ============================================================
-- PROCEDURE 1: update_shipment_status
-- Validates and performs shipment status transitions using
-- shipment_status_transitions table as workflow rules.
-- Ensures only allowed transitions are executed.
-- Updates actual_arrival_date when status becomes delivered.
-- Appends a timestamped audit note to shipment.notes column.
-- Demonstrates: DML (UPDATE), workflow validation, branching,
-- exception handling, record usage, and audit logging.
-- ============================================================

CREATE OR REPLACE PROCEDURE update_shipment_status(
    p_shipment_id   INT,
    p_new_status    VARCHAR(50),
    p_operator_note VARCHAR(255) DEFAULT NULL
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_shipment   RECORD;
    v_allowed    INT;
    v_note_text  TEXT;
BEGIN
    -- Fetch and lock the shipment row
    SELECT shipment_id, status, notes, expected_arrival_date
    INTO v_shipment
    FROM shipment
    WHERE shipment_id = p_shipment_id
    FOR UPDATE;

    -- Validate that shipment exists
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Shipment % not found', p_shipment_id;
    END IF;

    -- Check if the status transition is allowed by workflow rules
    SELECT COUNT(*)
    INTO v_allowed
    FROM shipment_status_transitions
    WHERE from_status = v_shipment.status
      AND to_status   = p_new_status;

    -- Reject invalid status transitions
    IF v_allowed = 0 THEN
        RAISE EXCEPTION
            'Invalid status transition: % → %',
            v_shipment.status,
            p_new_status;
    END IF;

    -- Build audit log entry
    v_note_text := format(
        '[%s] Status changed: %s → %s.',
        NOW()::TEXT,
        v_shipment.status,
        p_new_status
    );

    -- Append optional operator note
    IF p_operator_note IS NOT NULL THEN
        v_note_text := v_note_text || ' Note: ' || p_operator_note;
    END IF;

    -- Apply update to shipment
    UPDATE shipment
    SET status = p_new_status,
        actual_arrival_date = CASE
            WHEN p_new_status = 'delivered'
            THEN CURRENT_DATE
            ELSE actual_arrival_date
        END,
        notes = COALESCE(notes || E'\n', '') || v_note_text
    WHERE shipment_id = p_shipment_id;

    -- Success message
    RAISE NOTICE 'Shipment % updated: % → %',
        p_shipment_id,
        v_shipment.status,
        p_new_status;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'update_shipment_status failed: %', SQLERRM;
END;
$$;