-- Find all products that have been delivered at least once in the current year and their total units in stock.
SELECT 
    p.product_name,
    p.category,
    inventory_stock.total_units_in_stock,
    delivery_stats.delivery_count
FROM PRODUCT p
JOIN (
    SELECT product_id, SUM(quantity) AS total_units_in_stock
    FROM INVENTORY
    GROUP BY product_id
) inventory_stock ON p.product_id = inventory_stock.product_id
JOIN (
    SELECT i.product_id, COUNT(*) AS delivery_count
    FROM SUPPLIES s
    JOIN INVENTORY i ON s.inventory_id = i.inventory_id
    WHERE s.delivery_time >= DATE_TRUNC('year', CURRENT_DATE)
    GROUP BY i.product_id
    HAVING COUNT(*) >= 1
) delivery_stats ON p.product_id = delivery_stats.product_id
ORDER BY delivery_stats.delivery_count DESC;