-- ============================================================
-- פרוצדורה 2: transfer_employee_branch
-- מבצעת העברת עובד מסניף לסניף אחר:
-- מעדכנת work_at, מתעדת היסטוריה, מטפלת בחריגות
-- כולל: DML (INSERT/UPDATE/DELETE), הסתעפויות, חריגות, cursors
-- ============================================================
 
-- טבלת היסטוריית העברות עובדים (אם לא קיימת)
CREATE TABLE IF NOT EXISTS employee_transfer_log (
    transfer_id      SERIAL PRIMARY KEY,
    employee_id      INT          NOT NULL,
    from_branch_id   INT,
    to_branch_id     INT          NOT NULL,
    transfer_date    DATE         NOT NULL DEFAULT CURRENT_DATE,
    reason           VARCHAR(300),
    approved_by      VARCHAR(100),
    salary_before    NUMERIC(10,2),
    salary_after     NUMERIC(10,2)
);
 
CREATE OR REPLACE PROCEDURE transfer_employee_branch(
    p_employee_id    INT,
    p_new_branch_id  INT,
    p_reason         VARCHAR DEFAULT 'העברה ארגונית',
    p_salary_change  NUMERIC DEFAULT 0,   -- שינוי בשכר (0 = ללא שינוי)
    p_approved_by    VARCHAR DEFAULT 'HR'
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_emp_rec        RECORD;
    v_old_branch_id  INT;
    v_old_branch_nm  VARCHAR(100);
    v_new_branch_nm  VARCHAR(100);
    v_new_salary     NUMERIC(10,2);
    v_work_count     INT;
 
    -- cursor לבדיקת עומס עובדים בסניף היעד
    v_branch_load_cursor CURSOR (p_bid INT) FOR
        SELECT COUNT(*) AS emp_count
        FROM work_at
        WHERE branch_id = p_bid;
 
    v_load_rec       RECORD;
    v_max_employees  INT := 50;  -- מגבלת עובדים לסניף
BEGIN
    -- שליפת פרטי העובד
    SELECT employee_id, first_name, last_name, salary, status
    INTO v_emp_rec
    FROM employee
    WHERE employee_id = p_employee_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'עובד עם מזהה % לא נמצא', p_employee_id;
    END IF;
 
    -- בדיקת סטטוס עובד
    IF v_emp_rec.status <> 'active' THEN
        RAISE EXCEPTION 'לא ניתן להעביר עובד % - סטטוס: %',
            p_employee_id, v_emp_rec.status;
    END IF;
 
    -- בדיקת קיום סניף היעד
    SELECT branch_name INTO v_new_branch_nm
    FROM branch WHERE branch_id = p_new_branch_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'סניף יעד % לא קיים', p_new_branch_id;
    END IF;
 
    -- מציאת הסניף הנוכחי של העובד
    SELECT w.branch_id, b.branch_name
    INTO v_old_branch_id, v_old_branch_nm
    FROM work_at w
    JOIN branch b ON w.branch_id = b.branch_id
    WHERE w.employee_id = p_employee_id
      AND w.is_primary = TRUE
    LIMIT 1;
 
    -- בדיקה שהעובד לא כבר בסניף היעד
    IF v_old_branch_id = p_new_branch_id THEN
        RAISE EXCEPTION 'העובד % כבר משויך לסניף %', p_employee_id, v_new_branch_nm;
    END IF;
 
    -- בדיקת עומס בסניף היעד
    OPEN v_branch_load_cursor(p_new_branch_id);
    FETCH v_branch_load_cursor INTO v_load_rec;
    CLOSE v_branch_load_cursor;
 
    IF v_load_rec.emp_count >= v_max_employees THEN
        RAISE EXCEPTION 'סניף % מלא! מספר עובדים מקסימלי: % (קיימים: %)',
            v_new_branch_nm, v_max_employees, v_load_rec.emp_count;
    END IF;
 
    -- חישוב השכר החדש
    v_new_salary := v_emp_rec.salary + p_salary_change;
    IF v_new_salary < 0 THEN
        RAISE EXCEPTION 'השכר החדש % שלילי - לא תקין', v_new_salary;
    END IF;
 
    RAISE NOTICE 'מבצע העברת עובד: % % (מזהה: %)',
        v_emp_rec.first_name, v_emp_rec.last_name, p_employee_id;
    RAISE NOTICE 'מסניף: % -> לסניף: %', v_old_branch_nm, v_new_branch_nm;
 
    -- עדכון רשומת work_at הראשית (DML - UPDATE)
    UPDATE work_at
    SET branch_id  = p_new_branch_id,
        hire_date  = CURRENT_DATE
    WHERE employee_id = p_employee_id
      AND is_primary = TRUE;
 
    GET DIAGNOSTICS v_work_count = ROW_COUNT;
 
    -- אם לא היתה רשומה ראשית – יצירת רשומה חדשה (DML - INSERT)
    IF v_work_count = 0 THEN
        INSERT INTO work_at (employee_id, branch_id, is_primary, hire_date)
        VALUES (p_employee_id, p_new_branch_id, TRUE, CURRENT_DATE);
        RAISE NOTICE 'נוצרה רשומת work_at חדשה לעובד';
    END IF;
 
    -- עדכון שכר אם יש שינוי (DML - UPDATE)
    IF p_salary_change <> 0 THEN
        UPDATE employee
        SET salary = v_new_salary
        WHERE employee_id = p_employee_id;
 
        RAISE NOTICE 'שכר עודכן: % -> %', v_emp_rec.salary, v_new_salary;
    END IF;
 
    -- תיעוד ההעברה בלוג (DML - INSERT)
    INSERT INTO employee_transfer_log
        (employee_id, from_branch_id, to_branch_id, transfer_date,
         reason, approved_by, salary_before, salary_after)
    VALUES
        (p_employee_id, v_old_branch_id, p_new_branch_id, CURRENT_DATE,
         p_reason, p_approved_by, v_emp_rec.salary, v_new_salary);
 
    RAISE NOTICE '========================================';
    RAISE NOTICE 'ההעברה הושלמה בהצלחה!';
    RAISE NOTICE 'עובד: % %', v_emp_rec.first_name, v_emp_rec.last_name;
    RAISE NOTICE 'מסניף: % -> %', v_old_branch_nm, v_new_branch_nm;
    IF p_salary_change <> 0 THEN
        RAISE NOTICE 'שינוי שכר: % -> %', v_emp_rec.salary, v_new_salary;
    END IF;
    RAISE NOTICE '========================================';
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'שגיאה בהעברת עובד: %', SQLERRM;
END;
$$;