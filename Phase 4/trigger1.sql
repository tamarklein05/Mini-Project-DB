-- ============================================================
-- Trigger function: fn_check_inventory_quantity
-- Fires BEFORE INSERT on inventory.
-- Prevents adding an inventory record with a quantity of 0 or less.
-- Fetches the product name for a helpful error message.
-- Demonstrates: BEFORE INSERT trigger, implicit SELECT INTO,
--               branching, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION fn_check_inventory_quantity()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_product_name VARCHAR;  -- stores the product name for the error message
BEGIN
    -- Check if the quantity is 0 or negative
    IF NEW.quantity <= 0 THEN

        -- Fetch the product name using the product_id from the new record
        SELECT product_name INTO v_product_name
        FROM product
        WHERE product_id = NEW.product_id;

        -- Block the insert and return a descriptive error message
        RAISE EXCEPTION
            'Cannot add inventory for product "%" (id: %) — quantity must be greater than 0 (got: %)',
            v_product_name, NEW.product_id, NEW.quantity;

    END IF;

    -- Allow the insert to proceed
    RETURN NEW;
END;
$$;