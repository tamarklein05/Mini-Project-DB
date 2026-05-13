-- Identify the category with the highest total quantity of products supplied in each region.
SELECT DISTINCT ON (c.region)
    c.region,
    p.category,
    SUM(i.quantity) AS total_quantity_in_region
FROM CITY c 
JOIN WAREHOUSE w ON c.city_name = w.city_name
JOIN INVENTORY i ON w.warehouse_id = i.warehouse_id
JOIN PRODUCT p ON i.product_id = p.product_id
GROUP BY c.region, p.category
ORDER BY c.region, total_quantity_in_region DESC, p.category ASC;


SELECT 
    region,
    category,
    total_quantity_in_region
FROM (
    SELECT 
        c.region,
        p.category,
        SUM(i.quantity) AS total_quantity_in_region,
        ROW_NUMBER() OVER (
            PARTITION BY c.region
            ORDER BY SUM(i.quantity) DESC, p.category ASC
        ) AS rn
    FROM CITY c
    JOIN WAREHOUSE w ON c.city_name = w.city_name
    JOIN INVENTORY i ON w.warehouse_id = i.warehouse_id
    JOIN PRODUCT p ON i.product_id = p.product_id
    GROUP BY c.region, p.category
) ranked_regions
WHERE rn = 1
ORDER BY region ASC, total_quantity_in_region DESC, category ASC;