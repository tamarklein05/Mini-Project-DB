-- Find the number of employees hired each year for each branch.
SELECT 
    b.branch_id,
    b.city_name,
    EXTRACT(YEAR FROM e.hire_date) AS hire_year,
    COUNT(e.employee_id) AS employees_hired
FROM BRANCH b
JOIN EMPLOYEE e ON b.branch_id = e.branch_id
GROUP BY b.branch_id, b.city_name, hire_year
ORDER BY hire_year DESC, employees_hired DESC;