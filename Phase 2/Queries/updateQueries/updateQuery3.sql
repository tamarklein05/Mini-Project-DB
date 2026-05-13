-- Add size 50 to the size_range of all products in the 'sports' category that do not already include it.
UPDATE PRODUCT
SET size_range = size_range || '[50]'::jsonb
WHERE category = 'sports'
AND NOT (size_range @> '[50]'::jsonb);