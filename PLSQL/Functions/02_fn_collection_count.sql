-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE FUNCTION fn_collection_count(p_customer_id IN customers.customer_id%TYPE)
    RETURN NUMBER IS
BEGIN
    RETURN ewastetrace_pkg.fn_collection_count(p_customer_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END fn_collection_count;
/
