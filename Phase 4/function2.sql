-- ============================================================
-- פונקציה 2: get_branch_performance_report
-- מחזירה Ref Cursor עם דוח ביצועים לכל הסניפים:
-- מספר עובדים, ממוצע שכר, שם מנהל, עלות שכר כוללת
-- כולל: Ref Cursor, cursor משתנה, לולאות, רשומות, חריגות
-- ============================================================
 
CREATE OR REPLACE FUNCTION get_branch_performance_report()
RETURNS refcursor
LANGUAGE plpgsql
AS $$
DECLARE
    v_ref_cursor   refcursor := 'branch_performance_cursor';
 
    -- cursor מפורש לעבור על סניפים
    v_branch_cursor CURSOR FOR
        SELECT branch_id, branch_name, city_name
        FROM branch
        ORDER BY branch_name;
 
    v_branch_rec    RECORD;
    v_manager_name  VARCHAR(100);
    v_emp_count     INT;
    v_avg_salary    NUMERIC;
    v_total_salary  NUMERIC;
    v_max_salary    NUMERIC;
    v_min_salary    NUMERIC;
 
    -- טבלה זמנית לאחסון תוצאות
    v_report_table  VARCHAR := 'temp_branch_report_' || pg_backend_pid();
BEGIN
    -- יצירת טבלה זמנית לאחסון תוצאות הדוח
    EXECUTE format('
        CREATE TEMP TABLE IF NOT EXISTS %I (
            branch_id       INT,
            branch_name     VARCHAR(100),
            city_name       VARCHAR(100),
            manager_name    VARCHAR(100),
            employee_count  INT,
            avg_salary      NUMERIC(10,2),
            min_salary      NUMERIC(10,2),
            max_salary      NUMERIC(10,2),
            total_salary    NUMERIC(10,2),
            performance_rank VARCHAR(20)
        ) ON COMMIT DROP
    ', v_report_table);
 
    -- מעבר על כל הסניפים
    OPEN v_branch_cursor;
    LOOP
        FETCH v_branch_cursor INTO v_branch_rec;
        EXIT WHEN NOT FOUND;
 
        -- מציאת שם המנהל (עובד שמנהל את הסניף)
        SELECT e.first_name || ' ' || e.last_name
        INTO v_manager_name
        FROM employee e
        WHERE e.employee_id = (
            SELECT w.employee_id
            FROM work_at w
            WHERE w.branch_id = v_branch_rec.branch_id
              AND w.is_primary = TRUE
            LIMIT 1
        );
 
        IF v_manager_name IS NULL THEN
            v_manager_name := 'לא הוקצה מנהל';
        END IF;
 
        -- חישוב נתוני שכר לסניף
        SELECT
            COUNT(e.employee_id),
            COALESCE(AVG(e.salary), 0),
            COALESCE(MIN(e.salary), 0),
            COALESCE(MAX(e.salary), 0),
            COALESCE(SUM(e.salary), 0)
        INTO v_emp_count, v_avg_salary, v_min_salary, v_max_salary, v_total_salary
        FROM employee e
        JOIN work_at w ON e.employee_id = w.employee_id
        WHERE w.branch_id = v_branch_rec.branch_id;
 
        -- הכנסת השורה לטבלה הזמנית
        EXECUTE format('
            INSERT INTO %I VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9,
                CASE
                    WHEN $5 >= 10 AND $6 >= 8000  THEN ''מצוין''
                    WHEN $5 >= 5  AND $6 >= 6000  THEN ''טוב''
                    WHEN $5 >= 2  AND $6 >= 4000  THEN ''בינוני''
                    ELSE                               ''נמוך''
                END
            )
        ', v_report_table)
        USING
            v_branch_rec.branch_id,
            v_branch_rec.branch_name,
            v_branch_rec.city_name,
            v_manager_name,
            v_emp_count,
            v_avg_salary,
            v_min_salary,
            v_max_salary,
            v_total_salary;
 
    END LOOP;
    CLOSE v_branch_cursor;
 
    -- פתיחת Ref Cursor על הטבלה הזמנית
    OPEN v_ref_cursor FOR
        EXECUTE format('
            SELECT * FROM %I ORDER BY total_salary DESC
        ', v_report_table);
 
    RETURN v_ref_cursor;
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'שגיאה ביצירת דוח ביצועי סניפים: %', SQLERRM;
END;
$$;