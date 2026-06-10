-- ============================================================
-- Function: get_products_by_category
-- Returns a ref cursor of all products in a given category,
-- joined with their inventory quantity and stock status.
-- Demonstrates: parameter, ref cursor, SELECT INTO branching,
--               LEFT JOIN, CASE expression, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION get_products_by_category(p_category VARCHAR)
RETURNS REFCURSOR
LANGUAGE plpgsql
AS $$
DECLARE
    ref       REFCURSOR := 'products_by_category_cursor';
    v_count   INT;
BEGIN
    -- Check that at least one product exists in this category
    SELECT COUNT(*) INTO v_count
    FROM product
    WHERE LOWER(category) = LOWER(p_category);

    IF v_count = 0 THEN
        RAISE EXCEPTION 'No products found in category "%".', p_category;
    END IF;

    RAISE NOTICE 'Found % product(s) in category "%".', v_count, p_category;

    -- Open the ref cursor
    OPEN ref FOR
        SELECT  p.product_id,
                p.product_name,
                p.category,
                p.price,
                p.sku,
                p.status,
                i.quantity,
                i.min_quantity,
                i.shelf_location,
                CASE
                    WHEN i.quantity IS NULL     THEN 'not in inventory'
                    WHEN i.quantity = 0         THEN 'out of stock'
                    WHEN i.quantity < i.min_quantity THEN 'low stock'
                    ELSE                             'in stock'
                END AS stock_status
        FROM    product p
        LEFT JOIN inventory i ON i.product_id = p.product_id
        WHERE   LOWER(p.category) = LOWER(p_category)
        ORDER BY p.product_name;

    RETURN ref;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'get_products_by_category failed: %', SQLERRM;
END;
$$;