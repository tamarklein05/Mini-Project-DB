-- Find all suppliers that have not supplied any products and delete them from the database.
DELETE FROM SUPPLIER
WHERE supplier_id NOT IN (
    SELECT DISTINCT supplier_id FROM SUPPLIES
);