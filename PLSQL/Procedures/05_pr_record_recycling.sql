-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_record_recycling(
    p_item_id IN recycling_records.item_id%TYPE,
    p_facility_id IN recycling_records.facility_id%TYPE,
    p_processed_by IN recycling_records.processed_by%TYPE,
    p_method IN recycling_records.recycling_method%TYPE,
    p_recovered_weight IN recycling_records.recovered_weight%TYPE,
    o_recycling_id OUT recycling_records.recycling_id%TYPE) IS
BEGIN
    ewastetrace_pkg.pr_record_recycling(
        p_item_id, p_facility_id, p_processed_by,
        p_method, p_recovered_weight, o_recycling_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_record_recycling;
/
