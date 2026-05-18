-- Find categories with an average price above the overall average price.
SELECT category,
       COUNT(*)              AS product_count,
       ROUND(AVG(price), 2)  AS avg_price,
       MIN(price)            AS min_price,
       MAX(price)            AS max_price
FROM PRODUCT
GROUP BY category
HAVING AVG(price) > (SELECT AVG(price) FROM PRODUCT)
ORDER BY avg_price DESC;


SELECT DISTINCT
    p1.category,
    
    (SELECT COUNT(*)
     FROM PRODUCT p2
     WHERE p2.category = p1.category) AS product_count,

    (SELECT ROUND(AVG(price), 2)
     FROM PRODUCT p3
     WHERE p3.category = p1.category) AS avg_price,

    (SELECT MIN(price)
     FROM PRODUCT p4
     WHERE p4.category = p1.category) AS min_price,

    (SELECT MAX(price)
     FROM PRODUCT p5
     WHERE p5.category = p1.category) AS max_price
FROM PRODUCT p1
WHERE (
    SELECT AVG(price)
    FROM PRODUCT p6
    WHERE p6.category = p1.category) > (SELECT AVG(price) FROM PRODUCT)
ORDER BY avg_price DESC;