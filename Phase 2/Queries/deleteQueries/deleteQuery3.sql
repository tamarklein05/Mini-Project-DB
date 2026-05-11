DELETE FROM SHIPPINGCOMPANY
WHERE company_id NOT IN (
    SELECT DISTINCT tf.company_id
    FROM TRANSPORTSFROM tf
    JOIN WAREHOUSE w ON tf.warehouse_id = w.warehouse_id
    JOIN CITY c ON w.city_name = c.city_name
    JOIN SHIPPINGCOMPANY sc ON tf.company_id = sc.company_id
    WHERE sc.service_regions @> to_jsonb(c.region)
);