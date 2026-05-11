SELECT category,
       COUNT(*)              AS product_count,
       ROUND(AVG(price), 2)  AS avg_price,
       MIN(price)            AS min_price,
       MAX(price)            AS max_price
FROM PRODUCT
GROUP BY category
HAVING AVG(price) > (SELECT AVG(price) FROM PRODUCT)
ORDER BY avg_price DESC;


SELECT category,
       COUNT(*)              AS product_count,
       ROUND(AVG(price), 2)  AS avg_price,
       MIN(price)            AS min_price,
       MAX(price)            AS max_price
FROM PRODUCT p
GROUP BY category
HAVING AVG(price) > (
    SELECT AVG(price)
    FROM PRODUCT p2
    WHERE p2.price IS NOT NULL
      AND p2.product_id != -1
)
ORDER BY avg_price DESC;