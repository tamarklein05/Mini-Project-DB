-- ============================================================
-- Trigger 2: trg_prevent_branch_delete
-- Fires BEFORE DELETE on branch.
-- Checks if any active employees are assigned to this branch
-- via work_at. Raises an exception if any are found.
-- Demonstrates: BEFORE DELETE trigger, implicit SELECT INTO,
--               branching, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION fn_prevent_branch_delete()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_active_count  INT;
    v_emp_names     TEXT;
BEGIN
    -- Count active employees assigned to this branch
    SELECT COUNT(*)
    INTO   v_active_count
    FROM   work_at w
    JOIN   employee e ON e.employee_id = w.employee_id
    WHERE  w.branch_id = OLD.branch_id
      AND  e.status    = 'active';

    IF v_active_count > 0 THEN
        -- Collect employee names for a helpful error message
        SELECT STRING_AGG(e.first_name || ' ' || e.last_name, ', ')
        INTO   v_emp_names
        FROM   work_at w
        JOIN   employee e ON e.employee_id = w.employee_id
        WHERE  w.branch_id = OLD.branch_id
          AND  e.status    = 'active';

        RAISE EXCEPTION
            'Cannot delete branch "%" (id: %) — still has % active employee(s) assigned: %',
            OLD.branch_name, OLD.branch_id, v_active_count, v_emp_names;
    END IF;

    RETURN OLD;

EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'fn_prevent_branch_delete failed: %', SQLERRM;
END;
$$;

DROP TRIGGER IF EXISTS trg_prevent_branch_delete ON branch;
CREATE TRIGGER trg_prevent_branch_delete
    BEFORE DELETE ON branch
    FOR EACH ROW
    EXECUTE FUNCTION fn_prevent_branch_delete();