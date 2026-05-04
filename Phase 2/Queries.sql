SELECT 
    w.warehouse_name,
    c.city_name,
    c.region,
    e.first_name || ' ' || e.last_name AS manager_name,
    w.capacity AS max_capacity,
    SUM(i.quantity) AS current_stock_level,
    ROUND((SUM(i.quantity)::numeric / w.capacity) * 100, 2) AS occupancy_percentage
FROM WAREHOUSE w
JOIN CITY c ON w.city_name = c.city_name
JOIN EMPLOYEE e ON w.employee_id = e.employee_id
LEFT JOIN INVENTORY i ON w.warehouse_id = i.warehouse_id
GROUP BY w.warehouse_id, w.warehouse_name, c.city_name, c.region, e.first_name, e.last_name, w.capacity
HAVING SUM(i.quantity) > w.capacity * 0.8  -- Filters only warehouses at over 80% capacity
ORDER BY occupancy_percentage DESC;


SELECT 
    p.product_name,
    p.category,
    w.warehouse_name,
    i.quantity AS current_stock,
    i.min_quantity AS safety_stock_level,
    (i.min_quantity - i.quantity) AS units_to_order,
    sc.company_name AS shipping_partner,
    sc.company_phone AS contact_number
FROM INVENTORY i
JOIN PRODUCT p ON i.product_id = p.product_id
JOIN WAREHOUSE w ON i.warehouse_id = w.warehouse_id
JOIN TRANSPORTSFROM tf ON w.warehouse_id = tf.warehouse_id
JOIN SHIPPINGCOMPANY sc ON tf.company_id = sc.company_id
WHERE i.quantity < i.min_quantity 
  AND p.category = 'sports'
  -- Checks if the warehouse city exists within the shipping company's service_regions JSON array
  AND sc.service_regions @> jsonb_build_array(w.city_name) 
ORDER BY units_to_order DESC;

SELECT 
    s.supplier_name,
    s.contact_person,
    COUNT(DISTINCT i.product_id) AS unique_products_supplied,
    COUNT(sup.delivery_time) AS total_deliveries_recorded
FROM SUPPLIER s
JOIN SUPPLIES sup ON s.supplier_id = sup.supplier_id
JOIN INVENTORY i ON sup.inventory_id = i.inventory_id
GROUP BY s.supplier_id, s.supplier_name, s.contact_person
ORDER BY unique_products_supplied DESC;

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
    company_name,
    company_phone,
    company_email,
    jsonb_array_length(service_regions) AS total_regions_covered,
    service_regions AS regions_list
FROM SHIPPINGCOMPANY
WHERE jsonb_array_length(service_regions) >= 2
ORDER BY total_regions_covered DESC, company_name ASC;

SELECT 
    p.product_name,
    p.category,
    i.quantity AS current_stock,
    w.warehouse_name,
    e.first_name || ' ' || e.last_name AS manager_name
FROM PRODUCT p
JOIN INVENTORY i ON p.product_id = p.product_id
JOIN WAREHOUSE w ON i.warehouse_id = w.warehouse_id
JOIN EMPLOYEE e ON w.employee_id = e.employee_id
WHERE NOT EXISTS (
    SELECT 1 
    FROM SUPPLIES s 
    WHERE s.inventory_id = i.inventory_id
)
ORDER BY i.quantity DESC;

SELECT DISTINCT ON (c.region)
    c.region,
    p.category,
    SUM(i.quantity) AS total_quantity_in_region
FROM CITY c
JOIN WAREHOUSE w ON c.city_name = w.city_name
JOIN INVENTORY i ON w.warehouse_id = i.warehouse_id
JOIN PRODUCT p ON i.product_id = p.product_id
GROUP BY c.region, p.category
ORDER BY c.region, total_quantity_in_region DESC;

SELECT 
    p.product_name,
    p.category,
    COUNT(s.delivery_time) AS delivery_count,
    SUM(i.quantity) AS total_units_in_stock
FROM PRODUCT p
JOIN INVENTORY i ON p.product_id = p.product_id
JOIN SUPPLIES s ON i.inventory_id = s.inventory_id
WHERE s.delivery_time >= DATE_TRUNC('quarter', CURRENT_DATE - INTERVAL '3 months')
GROUP BY p.product_id, p.product_name, p.category
HAVING COUNT(s.delivery_time) > 2
ORDER BY delivery_count DESC;

SELECT 
    b.branch_id,
    b.city_name,
    EXTRACT(YEAR FROM e.hire_date) AS hire_year,
    COUNT(e.employee_id) AS employees_hired
FROM BRANCH b
JOIN EMPLOYEE e ON b.branch_id = e.branch_id
GROUP BY b.branch_id, b.city_name, hire_year
ORDER BY hire_year DESC, employees_hired DESC;

