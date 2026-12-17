-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PROCEDURE pr_schedule_transport(
    p_collection_id IN transport_records.collection_id%TYPE,
    p_transporter_id IN transport_records.transporter_id%TYPE,
    p_facility_id IN transport_records.facility_id%TYPE,
    p_recorded_by IN transport_records.recorded_by%TYPE,
    p_transport_date IN transport_records.transport_date%TYPE DEFAULT SYSDATE,
    o_transport_id OUT transport_records.transport_id%TYPE) IS
BEGIN
    ewastetrace_pkg.pr_schedule_transport(
        p_collection_id, p_transporter_id, p_facility_id,
        p_recorded_by, p_transport_date, o_transport_id);
EXCEPTION
    WHEN OTHERS THEN
        RAISE;
END pr_schedule_transport;
/
