-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE FUNCTION fn_item_status(p_item_id IN e_waste_items.item_id%TYPE)
    RETURN VARCHAR2 IS
BEGIN
    RETURN ewastetrace_pkg.fn_item_status(p_item_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END fn_item_status;
/
