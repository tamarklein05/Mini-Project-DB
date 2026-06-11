/* =========================================================
   VIEW: Inventory_Management
   Combines product, inventory, and warehouse information
   into a single view for inventory monitoring and analysis.
========================================================= */
CREATE VIEW Inventory_Management AS
SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.price,
    i.inventory_id,
    i.quantity,
    i.min_quantity,
    i.status,
    i.shelf_location,
    w.warehouse_id,
    w.warehouse_name,
    w.capacity
FROM Product p
JOIN Inventory i
    ON p.product_id = i.product_id
JOIN Warehouse w
    ON i.warehouse_id = w.warehouse_id;


/* Products with the lowest stock margin */
SELECT
    product_name,
    quantity,
    min_quantity,
    warehouse_name,
    (quantity - min_quantity) AS stock_margin
FROM Inventory_Management
ORDER BY stock_margin ASC
LIMIT 10;

/* Total inventory quantity per warehouse */
SELECT
    warehouse_name,
    SUM(quantity) AS total_items
FROM Inventory_Management
GROUP BY warehouse_name
ORDER BY total_items DESC;

/* =========================================================
   VIEW: Shipment_Tracking
   Combines shipment, branch, warehouse, and shipping
   company information for shipment tracking and reporting.
========================================================= */
CREATE VIEW Shipment_Tracking AS
SELECT
    s.shipment_id,
    s.tracking_number,
    s.status,
    s.expected_arrival_date,
    s.actual_arrival_date,
    b.branch_name,
    w.warehouse_name,
    sc.shipping_company_name,
    sc.vehicle_type
FROM Shipment s
JOIN Branch b
    ON s.branch_id = b.branch_id
JOIN Warehouse w
    ON s.warehouse_id = w.warehouse_id
JOIN Shipping_Company sc
    ON s.shipping_company_id = sc.shipping_company_id;

/* Delayed shipments */
SELECT
    shipment_id,
    tracking_number,
    branch_name,
    warehouse_name,
    shipping_company_name,
    expected_arrival_date,
    actual_arrival_date
FROM Shipment_Tracking
WHERE actual_arrival_date > expected_arrival_date;

/* Number of shipments handled by each shipping company */
SELECT
    shipping_company_name,
    COUNT(*) AS shipments_count
FROM Shipment_Tracking
GROUP BY shipping_company_name
ORDER BY shipments_count DESC;