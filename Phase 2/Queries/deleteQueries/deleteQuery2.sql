-- Delete all cities that do not have any branches, employees, or warehouses associated with them.
DELETE FROM CITY
WHERE city_name NOT IN (SELECT city_name FROM BRANCH)
  AND city_name NOT IN (SELECT city_name FROM EMPLOYEE)
  AND city_name NOT IN (SELECT city_name FROM WAREHOUSE);