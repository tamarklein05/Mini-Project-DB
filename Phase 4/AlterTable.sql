-- ============================================================
-- AlterTable.sql
-- Changes made to support Step 4 programs
-- ============================================================

-- Required by: update_shipment_status (procedure)
--              get_shipments_by_status (function)
ALTER TABLE shipment
    ADD COLUMN IF NOT EXISTS notes TEXT;


CREATE TABLE shipment_status_transitions (
    from_status VARCHAR(50),
    to_status   VARCHAR(50),
    PRIMARY KEY (from_status, to_status)
);

INSERT INTO shipment_status_transitions VALUES
('pending',    'shipped'),

('shipped',    'in_transit'),
('shipped',    'delayed'),

('in_transit', 'delivered'),
('in_transit', 'delayed'),

('delayed',    'in_transit');