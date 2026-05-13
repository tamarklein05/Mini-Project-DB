-- Apply a 20% increase to the capacity of all warehouses that are currently at least 90% full based on their inventory levels.
UPDATE WAREHOUSE w
SET capacity = FLOOR(w.capacity * 1.20)
WHERE w.warehouse_id IN (
    SELECT i.warehouse_id
    FROM INVENTORY i
    GROUP BY i.warehouse_id
    HAVING SUM(i.quantity) >= 0.9 * (
        SELECT capacity FROM WAREHOUSE WHERE warehouse_id = i.warehouse_id
    )
);