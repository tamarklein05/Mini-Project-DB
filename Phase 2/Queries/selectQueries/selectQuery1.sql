-- Calculate unique products supplied and total deliveries recorded for each supplier.
SELECT 
    s.supplier_name,
    s.contact_person,
    COUNT(DISTINCT i.product_id) AS unique_products_supplied,
    COUNT(sup.delivery_time) AS total_deliveries_recorded
FROM SUPPLIER s
JOIN SUPPLIES sup ON s.supplier_id = sup.supplier_id
JOIN INVENTORY i ON sup.inventory_id = i.inventory_id
GROUP BY s.supplier_id, s.supplier_name, s.contact_person
ORDER BY unique_products_supplied DESC, s.supplier_id ASC;


SELECT 
    supplier_name,
    contact_person,
    (SELECT COUNT(DISTINCT i.product_id)
     FROM SUPPLIES sup
     JOIN INVENTORY i ON sup.inventory_id = i.inventory_id
     WHERE sup.supplier_id = s.supplier_id) AS unique_products_supplied,
    (SELECT COUNT(delivery_time)
     FROM SUPPLIES sup
     WHERE sup.supplier_id = s.supplier_id) AS total_deliveries_recorded
FROM SUPPLIER s
WHERE s.supplier_id IN (SELECT supplier_id FROM SUPPLIES)
ORDER BY unique_products_supplied DESC, s.supplier_id ASC;