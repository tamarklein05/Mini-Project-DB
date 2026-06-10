-- ============================================================
-- Main Program 2
-- Calls: get_products_by_category()      (function)
--        discount_category_products()    (procedure)
--
-- Workflow:
--   1. Fetch and print all products in a category.
--   2. Apply a discount to all active products in that same category.
-- ============================================================

DO $$
DECLARE
    v_category   VARCHAR := 'sports';  -- change to any category in your data
    v_discount   NUMERIC := 10;        -- 10% discount

    ref          REFCURSOR;
    v_rec        RECORD;
    v_count      INT := 0;
BEGIN
    -- =========================================================
    -- Part 1: List products using function
    -- =========================================================
    RAISE NOTICE '=== Step 1: Products in category "%" ===', v_category;

    ref := get_products_by_category(v_category);

    LOOP
        FETCH ref INTO v_rec;
        EXIT WHEN NOT FOUND;

        v_count := v_count + 1;
        RAISE NOTICE '  % | price: % | stock: %',
            v_rec.product_name,
            v_rec.price,
            v_rec.stock_status;
    END LOOP;

    CLOSE ref;

    RAISE NOTICE 'Total products found: %', v_count;

    -- =========================================================
    -- Part 2: Apply discount using procedure
    -- =========================================================
    RAISE NOTICE '=== Step 2: Applying % percent discount to category "%" ===',
        v_discount, v_category;

    CALL discount_category_products(v_category, v_discount);

    RAISE NOTICE '=== Done ===';

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'main_program2 failed: %', SQLERRM;
END;
$$;