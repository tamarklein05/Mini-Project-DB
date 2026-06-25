-- ============================================================
-- Trigger function: prevent_salary_raise
-- Fires BEFORE UPDATE OF salary on employee.
-- Prevents salary raises of more than 50% in a single update.
-- If the new salary exceeds the old salary by more than 50%,
-- an exception is raised and the update is blocked.
-- Demonstrates: BEFORE UPDATE trigger, branching, exception.
-- ============================================================

CREATE OR REPLACE FUNCTION prevent_salary_raise()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_raise_pct NUMERIC;  -- stores the calculated raise percentage
BEGIN
    -- Only check when the new salary is higher than the old salary
    IF NEW.salary > OLD.salary THEN

        -- Calculate the percentage increase
        v_raise_pct := ((NEW.salary - OLD.salary) / OLD.salary) * 100;

        -- Block the update if the raise exceeds 50%
        IF v_raise_pct > 50 THEN
            RAISE EXCEPTION 
                'Cannot raise salary of "% %" by more than 50 percent — attempted raise: % percent (% -> %)',
                OLD.first_name, OLD.last_name, 
                ROUND(v_raise_pct, 2),
                OLD.salary, NEW.salary;
        END IF;

    END IF;

    -- Allow the update to proceed
    RETURN NEW;
END;
$$;

-- FUNCTION: public.prevent_salary_raise()

-- DROP FUNCTION IF EXISTS public.prevent_salary_raise();

CREATE OR REPLACE FUNCTION public.prevent_salary_raise()
    RETURNS trigger
    LANGUAGE 'plpgsql'
    COST 100
    VOLATILE NOT LEAKPROOF
AS $BODY$
DECLARE
    v_raise_pct NUMERIC;  -- stores the calculated raise percentage
BEGIN
    -- Only check when the new salary is higher than the old salary
    IF NEW.salary > OLD.salary THEN

        -- Calculate the percentage increase
        v_raise_pct := ((NEW.salary - OLD.salary) / OLD.salary) * 100;

        -- Block the update if the raise exceeds 50%
        IF v_raise_pct > 50 THEN
            RAISE EXCEPTION 
                'Cannot raise salary of "% %" by more than 50 percent — attempted raise: % percent (% -> %)',
                OLD.first_name, OLD.last_name, 
                ROUND(v_raise_pct, 2),
                OLD.salary, NEW.salary;
        END IF;

    END IF;

    -- Allow the update to proceed
    RETURN NEW;
END;
$BODY$;

ALTER FUNCTION public.prevent_salary_raise()
    OWNER TO chaya;
