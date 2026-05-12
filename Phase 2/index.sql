-- Index No. 1: create an index on the product_id column in the INVENTORY table
CREATE INDEX idx_inventory_product
ON INVENTORY(product_id);

-- Index No. 2: create an index on the company_id column in the TRANSPORTSFROM table
CREATE INDEX idx_transportsfrom_company
ON TRANSPORTSFROM(company_id);

-- Index No. 3: create an index on the warehouse_id column in the SUPPLIESBRANCH table
CREATE INDEX idx_suppliesbranch_warehouse
ON SUPPLIESBRANCH(warehouse_id);