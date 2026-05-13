-- Find all products that have never been stocked in any inventory and delete them from the database.
DELETE FROM PRODUCT p
WHERE NOT EXISTS (
    SELECT 1
    FROM INVENTORY i
    WHERE i.product_id = p.product_id
);