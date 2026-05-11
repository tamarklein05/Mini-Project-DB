UPDATE PRODUCT
SET size_range = size_range || '[50]'::jsonb
WHERE category = 'sports'
AND NOT (size_range @> '[50]'::jsonb);