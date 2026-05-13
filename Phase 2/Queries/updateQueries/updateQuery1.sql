-- Apply a 10% discount to all products in the 'casual' and 'slippers' categories that are priced above the average price of all products.
UPDATE PRODUCT
SET price = price * 0.90
WHERE category IN ('casual', 'slippers')
AND price > (SELECT AVG(price) FROM PRODUCT);