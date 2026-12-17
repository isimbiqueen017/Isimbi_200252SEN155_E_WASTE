-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_update_collection_status(
    io_collection_id IN OUT collections.collection_id%TYPE,
    p_status IN collections.status%TYPE) IS
BEGIN
    ewastetrace_pkg.pr_update_collection_status(io_collection_id, p_status);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_update_collection_status;
/
