-- ============================================================
-- Procedure: discount_category_products
-- Loops over all active products in a given category and
-- reduces their price by a given percentage.
-- Demonstrates: implicit cursor loop, DML (UPDATE), branching,
--               records, exception.
-- ============================================================

CREATE OR REPLACE PROCEDURE discount_category_products(
    p_category  VARCHAR,
    p_percent   NUMERIC   -- e.g. 10 means 10% discount
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_rec         RECORD;
    v_new_price   NUMERIC(10,2);
    v_updated     INT := 0;
    v_count       INT;
BEGIN
    -- Validate percent
    IF p_percent <= 0 OR p_percent >= 100 THEN
        RAISE EXCEPTION 'Discount percentage must be between 0 and 100. Got: %', p_percent;
    END IF;

    -- Check category exists
    SELECT COUNT(*) INTO v_count
    FROM product
    WHERE LOWER(category) = LOWER(p_category);

    IF v_count = 0 THEN
        RAISE EXCEPTION 'No products found in category "%".', p_category;
    END IF;

    RAISE NOTICE 'Applying a % percent discount to all active products in category "%".',
        p_percent, p_category;

    -- Implicit cursor: loop over active products in this category
    FOR v_rec IN
        SELECT product_id, product_name, price
        FROM   product
        WHERE  LOWER(category) = LOWER(p_category)
          AND  status          = 'active'
        ORDER BY product_id
    LOOP
        v_new_price := ROUND(v_rec.price * (1 - p_percent / 100.0), 2);

        UPDATE product
        SET    price = v_new_price
        WHERE  product_id = v_rec.product_id;

        v_updated := v_updated + 1;

        RAISE NOTICE '  % : % -> %',
            v_rec.product_name,
            v_rec.price,
            v_new_price;
    END LOOP;

    IF v_updated = 0 THEN
        RAISE NOTICE 'No active products found in category "%".', p_category;
    ELSE
        RAISE NOTICE '% product(s) discounted.', v_updated;
    END IF;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'discount_category_products failed: %', SQLERRM;
END;
$$;