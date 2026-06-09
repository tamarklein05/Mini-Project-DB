-- ============================================================
-- פונקציה 1: חישוב ממוצע זמן אספקה לכל ספק
-- מקבלת supplier_id ומחזירה ממוצע ימי האספקה בפועל
-- ============================================================
 
CREATE OR REPLACE FUNCTION get_avg_supply_days(p_supplier_id INT)
RETURNS NUMERIC AS $$
DECLARE
    v_avg_days      NUMERIC;
    v_supplier_name VARCHAR;
    v_shipment      RECORD;
    v_total_days    INT := 0;
    v_count         INT := 0;
    v_days          INT;
BEGIN
    -- בדיקה שהספק קיים
    SELECT company_name INTO v_supplier_name
    FROM supplier
    WHERE supplier_id = p_supplier_id;
 
    IF NOT FOUND THEN
        RAISE EXCEPTION 'ספק עם ID % לא נמצא במערכת', p_supplier_id;
    END IF;
 
    -- לולאה על כל משלוחי הספק שהגיעו בפועל (explicit cursor)
    FOR v_shipment IN
        SELECT s.shipment_id,
               s.expected_arrival_date,
               s.actual_arrival_date
        FROM shipment s
        JOIN branch b ON s.branch_id = b.branch_id
        JOIN product_supplier ps ON ps.supplier_id = p_supplier_id
        WHERE s.actual_arrival_date IS NOT NULL
          AND s.shipment_status = 'delivered'
          AND s.supplier_id = p_supplier_id
    LOOP
        -- חישוב הפרש ימים בין תאריך הגעה בפועל לצפוי
        v_days := (v_shipment.actual_arrival_date - v_shipment.expected_arrival_date);
        v_total_days := v_total_days + v_days;
        v_count := v_count + 1;
    END LOOP;
 
    -- טיפול במקרה שאין משלוחים
    IF v_count = 0 THEN
        RAISE NOTICE 'לספק % (%) אין משלוחים שהושלמו עדיין', v_supplier_name, p_supplier_id;
        RETURN NULL;
    END IF;
 
    v_avg_days := ROUND(v_total_days::NUMERIC / v_count, 2);
 
    -- הסתעפות לפי ביצועי הספק
    IF v_avg_days < 0 THEN
        RAISE NOTICE 'ספק % מגיע מוקדם בממוצע % ימים - ביצועים מעולים!', v_supplier_name, ABS(v_avg_days);
    ELSIF v_avg_days = 0 THEN
        RAISE NOTICE 'ספק % מגיע בדיוק בזמן - ביצועים טובים!', v_supplier_name;
    ELSIF v_avg_days <= 3 THEN
        RAISE NOTICE 'ספק % מאחר בממוצע % ימים - סביר', v_supplier_name, v_avg_days;
    ELSE
        RAISE NOTICE 'ספק % מאחר בממוצע % ימים - יש לשקול ספק חלופי!', v_supplier_name, v_avg_days;
    END IF;
 
    RETURN v_avg_days;
 
EXCEPTION
    WHEN OTHERS THEN
        RAISE EXCEPTION 'שגיאה בחישוב ממוצע אספקה לספק %: %', p_supplier_id, SQLERRM;
END;
$$ LANGUAGE plpgsql;