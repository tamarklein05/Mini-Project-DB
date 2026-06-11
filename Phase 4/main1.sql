-- ============================================================
-- Main Program 1
-- Tests:
--   1. get_shipments_by_status() function
--   2. update_shipment_status() procedure
--   3. Verifies actual DB updates
--
-- Workflow:
--   1. Fetch all 'pending' shipments using function.
--   2. Print results.
--   3. Update each to 'in_transit' using procedure.
--   4. Verify updates were applied.
-- ============================================================

BEGIN;

DO $$
DECLARE
    ref            REFCURSOR;
    v_rec          RECORD;
    v_count_before INT := 0;
    v_count_after  INT := 0;
BEGIN
    RAISE NOTICE '=== STEP 1: FETCH PENDING SHIPMENTS (FUNCTION TEST) ===';

    -- Call function
    ref := get_shipments_by_status('pending');

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count_before := v_count_before + 1;

        RAISE NOTICE 
            'Pending Shipment -> ID: %, Tracking: %, Company: %, Expected: %',
            v_rec.shipment_id,
            v_rec.tracking_number,
            v_rec.shipping_company_name,
            v_rec.expected_arrival_date;
    END LOOP;

    CLOSE ref;

    RAISE NOTICE 'Total pending shipments found: %', v_count_before;

    -- If nothing to process, stop test
    IF v_count_before = 0 THEN
        RAISE NOTICE 'No pending shipments. Test finished.';
        RETURN;
    END IF;

    RAISE NOTICE '=== STEP 2: UPDATING SHIPMENTS (PROCEDURE TEST) ===';

    -- Call procedure for each pending shipment
    FOR v_rec IN
        SELECT shipment_id FROM shipment WHERE status = 'pending'
    LOOP
        CALL update_shipment_status(
            v_rec.shipment_id,
            'in_transit',
            'Main test program execution'
        );
    END LOOP;

    RAISE NOTICE '=== STEP 3: VERIFY UPDATES ===';

    -- Verify: count remaining pending (should be 0)
    SELECT COUNT(*)
    INTO v_count_after
    FROM shipment
    WHERE status = 'pending';

    RAISE NOTICE 'Pending shipments after update: %', v_count_after;

    IF v_count_after = 0 THEN
        RAISE NOTICE 'SUCCESS: All pending shipments were updated.';
    ELSE
        RAISE NOTICE 'WARNING: Some shipments were not updated.';
    END IF;
END;
$$;

ROLLBACK;