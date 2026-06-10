-- ============================================================
-- Trigger 1: trg_prevent_supplier_deactivation
-- Fires BEFORE UPDATE OF status on supplier.
-- If someone tries to set status to 'inactive', checks whether
-- the supplier still has active products linked in supplier_product.
-- Raises an exception if any active products are found.
-- Demonstrates: BEFORE UPDATE trigger, implicit SELECT INTO,
--               branching, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION fn_prevent_supplier_deactivation()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_active_count  INT;
    v_product_names TEXT;
BEGIN
    -- Only care when status is being changed to 'inactive'
    IF NEW.status = 'inactive' AND OLD.status <> 'inactive' THEN

        -- Count active products linked to this supplier
        SELECT COUNT(*)
        INTO   v_active_count
        FROM   supplier_product sp
        JOIN   product p ON p.product_id = sp.product_id
        WHERE  sp.supplier_id = OLD.supplier_id
          AND  p.status = 'active';

        IF v_active_count > 0 THEN
            -- Collect product names for a helpful error message
            SELECT STRING_AGG(p.product_name, ', ')
            INTO   v_product_names
            FROM   supplier_product sp
            JOIN   product p ON p.product_id = sp.product_id
            WHERE  sp.supplier_id = OLD.supplier_id
              AND  p.status = 'active';

            RAISE EXCEPTION
                'Cannot deactivate supplier "%" (id: %) — still linked to % active product(s): %',
                OLD.company_name, OLD.supplier_id, v_active_count, v_product_names;
        END IF;

    END IF;

    RETURN NEW;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'fn_prevent_supplier_deactivation failed: %', SQLERRM;
END;
$$;

DROP TRIGGER IF EXISTS trg_prevent_supplier_deactivation ON supplier;
CREATE TRIGGER trg_prevent_supplier_deactivation
    BEFORE UPDATE OF status ON supplier
    FOR EACH ROW
    EXECUTE FUNCTION fn_prevent_supplier_deactivation();