-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE FUNCTION fn_validate_quantity(p_quantity IN e_waste_items.quantity%TYPE)
    RETURN VARCHAR2 IS
BEGIN
    RETURN ewastetrace_pkg.fn_validate_quantity(p_quantity);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END fn_validate_quantity;
/
