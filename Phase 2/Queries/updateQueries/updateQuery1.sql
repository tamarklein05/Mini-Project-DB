UPDATE PRODUCT
SET price = price * 0.90
WHERE category IN ('casual', 'slippers')
AND price > (SELECT AVG(price) FROM PRODUCT);