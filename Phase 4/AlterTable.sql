-- ============================================================
-- AlterTable.sql
-- Changes made to support Step 4 programs
-- ============================================================

-- Required by: update_shipment_status (procedure)
--              get_shipments_by_status (function)
ALTER TABLE shipment
    ADD COLUMN IF NOT EXISTS notes TEXT;