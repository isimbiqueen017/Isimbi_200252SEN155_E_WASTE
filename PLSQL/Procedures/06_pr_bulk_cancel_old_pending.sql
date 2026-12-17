-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_bulk_cancel_old_pending(
    p_days_threshold IN NUMBER,
    o_processed_count OUT NUMBER) IS
BEGIN
    ewastetrace_pkg.pr_bulk_cancel_old_pending(p_days_threshold, o_processed_count);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_bulk_cancel_old_pending;
/
