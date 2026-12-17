-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PACKAGE ewastetrace_pkg AS
    c_status_pending CONSTANT VARCHAR2(30) := 'PENDING';
    c_status_collected CONSTANT VARCHAR2(30) := 'COLLECTED';
    c_status_cancelled CONSTANT VARCHAR2(30) := 'CANCELLED';
    c_max_item_weight CONSTANT NUMBER := 100000;

    e_invalid_quantity EXCEPTION;
    PRAGMA EXCEPTION_INIT(e_invalid_quantity, -20001);
    e_invalid_status EXCEPTION;
    PRAGMA EXCEPTION_INIT(e_invalid_status, -20002);
    e_invalid_weight EXCEPTION;
    PRAGMA EXCEPTION_INIT(e_invalid_weight, -20003);
    e_invalid_foreign_key EXCEPTION;
    PRAGMA EXCEPTION_INIT(e_invalid_foreign_key, -20004);

    PROCEDURE pr_register_collection(
        p_customer_id    IN  customers.customer_id%TYPE,
        p_recorded_by    IN  users.user_id%TYPE,
        p_location       IN  collections.location%TYPE,
        p_collection_date IN collections.collection_date%TYPE DEFAULT SYSDATE,
        o_collection_id  OUT collections.collection_id%TYPE);

    PROCEDURE pr_add_item(
        p_collection_id IN e_waste_items.collection_id%TYPE,
        p_category_id   IN e_waste_items.category_id%TYPE,
        p_item_name     IN e_waste_items.item_name%TYPE,
        p_serial_number IN e_waste_items.serial_number%TYPE,
        p_quantity      IN e_waste_items.quantity%TYPE,
        p_weight        IN e_waste_items.weight%TYPE,
        o_item_id       OUT e_waste_items.item_id%TYPE);

    PROCEDURE pr_update_collection_status(
        io_collection_id IN OUT collections.collection_id%TYPE,
        p_status         IN     collections.status%TYPE);

    PROCEDURE pr_schedule_transport(
        p_collection_id  IN  transport_records.collection_id%TYPE,
        p_transporter_id IN  transport_records.transporter_id%TYPE,
        p_facility_id    IN  transport_records.facility_id%TYPE,
        p_recorded_by    IN  transport_records.recorded_by%TYPE,
        p_transport_date IN  transport_records.transport_date%TYPE DEFAULT SYSDATE,
        o_transport_id   OUT transport_records.transport_id%TYPE);

    PROCEDURE pr_record_recycling(
        p_item_id         IN recycling_records.item_id%TYPE,
        p_facility_id     IN recycling_records.facility_id%TYPE,
        p_processed_by    IN recycling_records.processed_by%TYPE,
        p_method          IN recycling_records.recycling_method%TYPE,
        p_recovered_weight IN recycling_records.recovered_weight%TYPE,
        o_recycling_id    OUT recycling_records.recycling_id%TYPE);

    PROCEDURE pr_bulk_cancel_old_pending(
        p_days_threshold IN NUMBER,
        o_processed_count OUT NUMBER);

    FUNCTION fn_item_weight(p_item_id IN e_waste_items.item_id%TYPE)
        RETURN NUMBER;

    FUNCTION fn_collection_count(p_customer_id IN customers.customer_id%TYPE)
        RETURN NUMBER;

    FUNCTION fn_collection_pending_days(p_collection_id IN collections.collection_id%TYPE)
        RETURN NUMBER;

    FUNCTION fn_item_status(p_item_id IN e_waste_items.item_id%TYPE)
        RETURN VARCHAR2;

    FUNCTION fn_validate_quantity(p_quantity IN e_waste_items.quantity%TYPE)
        RETURN VARCHAR2;
END ewastetrace_pkg;
/
