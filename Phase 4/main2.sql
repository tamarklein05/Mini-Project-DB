DO $$
DECLARE
    v_from_company  INT := 1;
    v_to_company    INT := 10;

    ref             REFCURSOR;
    v_rec           RECORD;
    v_count         INT := 0;
BEGIN
    -- =========================================================
    -- Part 1: List shipments for company using function
    -- =========================================================
    RAISE NOTICE '=== Step 1: Shipments for company % ===', v_from_company;

    ref := get_shipments_by_company(v_from_company);

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count := v_count + 1;
        RAISE NOTICE '  Shipment #% | status: % | tracking: % | label: %',
            v_rec.shipment_id,
            v_rec.status,
            v_rec.tracking_number,
            v_rec.status_label;
    END LOOP;

    CLOSE ref;

    RAISE NOTICE 'Total shipments found: %', v_count;

    -- =========================================================
    -- Part 2: Reassign pending shipments using procedure
    -- =========================================================
    RAISE NOTICE '=== Step 2: Reassigning pending shipments from company % to company % ===',
        v_from_company, v_to_company;

    CALL reassign_shipments(v_from_company, v_to_company);

    RAISE NOTICE '=== Done ===';

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'main_program1 failed: %', SQLERRM;
END;
$$;