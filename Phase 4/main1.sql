-- ============================================================
-- Main Program 1
-- Calls: get_shipments_by_status()   (function)
--        update_shipment_status()    (procedure)
--
-- Workflow:
--   1. Fetch all 'pending' shipments using the function.
--   2. Print each one.
--   3. Advance each to 'in_transit' using the procedure.
-- ============================================================

BEGIN;

DO $$
DECLARE
    ref          REFCURSOR;
    v_rec        RECORD;
    v_count      INT := 0;
BEGIN
    RAISE NOTICE '=== Step 1: Fetch all pending shipments ===';

    -- Call the function to get a ref cursor of pending shipments
    ref := get_shipments_by_status('pending');

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count := v_count + 1;
        RAISE NOTICE '  Shipment #% | tracking: % | company: % | expected: %',
            v_rec.shipment_id,
            v_rec.tracking_number,
            v_rec.shipping_company_name,
            v_rec.expected_arrival_date;
    END LOOP;

    CLOSE ref;

    IF v_count = 0 THEN
        RAISE NOTICE 'No pending shipments found. Nothing to advance.';
    ELSE
        RAISE NOTICE '=== Step 2: Advancing % shipment(s) to in_transit ===', v_count;

        FOR v_rec IN
            SELECT shipment_id FROM shipment WHERE status = 'pending'
        LOOP
            CALL update_shipment_status(
                v_rec.shipment_id,
                'in_transit',
                'Batch advance by main_program1'
            );
        END LOOP;

        RAISE NOTICE '=== Done ===';
    END IF;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'main_program1 failed: %', SQLERRM;
END;
$$;

ROLLBACK;