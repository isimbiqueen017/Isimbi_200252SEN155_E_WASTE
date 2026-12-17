-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_register_collection(
    p_customer_id IN customers.customer_id%TYPE,
    p_recorded_by IN users.user_id%TYPE,
    p_location IN collections.location%TYPE,
    p_collection_date IN collections.collection_date%TYPE DEFAULT SYSDATE,
    o_collection_id OUT collections.collection_id%TYPE) IS
BEGIN
    ewastetrace_pkg.pr_register_collection(
        p_customer_id, p_recorded_by, p_location, p_collection_date, o_collection_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_register_collection;
/
