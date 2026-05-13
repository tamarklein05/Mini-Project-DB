-- Return for each branch the most recently hired employee, and the number of days since they were hired.
SELECT b.branch_id, b.branch_address,
       e.first_name || ' ' || e.last_name AS employee_name,
       e.hire_date,
       CURRENT_DATE - e.hire_date AS days_since_hire
FROM EMPLOYEE e
JOIN BRANCH b USING (branch_id)
WHERE e.hire_date = (
    SELECT MAX(e2.hire_date)
    FROM EMPLOYEE e2
    WHERE e2.branch_id = e.branch_id
)
ORDER BY e.hire_date DESC;