-- Find products that have not been supplied in the last year.
SELECT 
    p.product_name,
    p.category,
    MAX(s.delivery_time) AS last_delivery_date
FROM PRODUCT p
JOIN INVENTORY i ON p.product_id = i.product_id
JOIN SUPPLIES s ON i.inventory_id = s.inventory_id
GROUP BY p.product_id, p.product_name, p.category
HAVING MAX(s.delivery_time) < CURRENT_DATE - INTERVAL '1 year'
ORDER BY last_delivery_date ASC;


SELECT 
    product_name,
    category,
    last_delivery_date
FROM (
    SELECT 
        p.product_id,
        p.product_name,
        p.category,
        MAX(s.delivery_time) AS last_delivery_date
    FROM PRODUCT p
    JOIN INVENTORY i ON p.product_id = i.product_id
    JOIN SUPPLIES s ON i.inventory_id = s.inventory_id
    GROUP BY p.product_id, p.product_name, p.category
) all_products
WHERE last_delivery_date < CURRENT_DATE - INTERVAL '1 year'
ORDER BY last_delivery_date ASC;