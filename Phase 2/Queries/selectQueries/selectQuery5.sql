-- Find all shipping companies that cover at least 2 regions.
SELECT 
    company_name,
    company_phone,
    company_email,
    jsonb_array_length(service_regions) AS total_regions_covered,
    service_regions AS regions_list
FROM SHIPPINGCOMPANY
WHERE jsonb_array_length(service_regions) >= 2
ORDER BY total_regions_covered DESC, company_name ASC;