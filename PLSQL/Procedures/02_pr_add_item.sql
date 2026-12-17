-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_add_item(
    p_collection_id IN e_waste_items.collection_id%TYPE,
    p_category_id IN e_waste_items.category_id%TYPE,
    p_item_name IN e_waste_items.item_name%TYPE,
    p_serial_number IN e_waste_items.serial_number%TYPE,
    p_quantity IN e_waste_items.quantity%TYPE,
    p_weight IN e_waste_items.weight%TYPE,
    o_item_id OUT e_waste_items.item_id%TYPE) IS
BEGIN
    ewastetrace_pkg.pr_add_item(
        p_collection_id, p_category_id, p_item_name,
        p_serial_number, p_quantity, p_weight, o_item_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_add_item;
/
