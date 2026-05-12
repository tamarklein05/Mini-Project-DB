 -- Used to show rollback
UPDATE PRODUCT
SET price = price * 0.90
WHERE category IN ('casual', 'slippers')
AND price > (SELECT AVG(price) FROM PRODUCT);

-- Used to show commit
UPDATE PRODUCT
SET size_range = size_range || '[50]'::jsonb
WHERE category = 'sports'
AND NOT (size_range @> '[50]'::jsonb);