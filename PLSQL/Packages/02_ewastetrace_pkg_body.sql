-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

CREATE OR REPLACE PACKAGE BODY ewastetrace_pkg AS
    PROCEDURE pv_validate_collection_status(p_status IN VARCHAR2) IS
    BEGIN
        IF p_status NOT IN (c_status_pending, c_status_collected, c_status_cancelled) THEN
            RAISE e_invalid_status;
        END IF;
    END pv_validate_collection_status;

    PROCEDURE pr_register_collection(
        p_customer_id IN customers.customer_id%TYPE,
        p_recorded_by IN users.user_id%TYPE,
        p_location IN collections.location%TYPE,
        p_collection_date IN collections.collection_date%TYPE DEFAULT SYSDATE,
        o_collection_id OUT collections.collection_id%TYPE) IS
    BEGIN
        IF p_location IS NULL OR LENGTH(TRIM(p_location)) = 0 THEN
            RAISE e_invalid_foreign_key;
        END IF;
        INSERT INTO collections(customer_id, recorded_by, collection_date, location, status)
        VALUES (p_customer_id, p_recorded_by, NVL(p_collection_date, SYSDATE), TRIM(p_location), c_status_pending)
        RETURNING collection_id INTO o_collection_id;
    EXCEPTION
        WHEN e_invalid_foreign_key THEN
            RAISE_APPLICATION_ERROR(-20004, 'Collection location is required.');
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20010, 'Customer or recording user was not found.');
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(-20011, 'A duplicate collection key was found.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20013, 'A collection value has an invalid type or size.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not register the collection: ' || SQLERRM);
    END pr_register_collection;

    PROCEDURE pr_add_item(
        p_collection_id IN e_waste_items.collection_id%TYPE,
        p_category_id IN e_waste_items.category_id%TYPE,
        p_item_name IN e_waste_items.item_name%TYPE,
        p_serial_number IN e_waste_items.serial_number%TYPE,
        p_quantity IN e_waste_items.quantity%TYPE,
        p_weight IN e_waste_items.weight%TYPE,
        o_item_id OUT e_waste_items.item_id%TYPE) IS
    BEGIN
        IF p_quantity IS NULL OR p_quantity <= 0 THEN
            RAISE e_invalid_quantity;
        END IF;
        IF p_weight IS NULL OR p_weight <= 0 OR p_weight > c_max_item_weight THEN
            RAISE e_invalid_weight;
        END IF;
        IF p_item_name IS NULL OR LENGTH(TRIM(p_item_name)) = 0 THEN
            RAISE_APPLICATION_ERROR(-20014, 'Item name is required.');
        END IF;
        INSERT INTO e_waste_items(collection_id, category_id, item_name, serial_number, quantity, weight)
        VALUES (p_collection_id, p_category_id, TRIM(p_item_name), p_serial_number,
                p_quantity, p_weight)
        RETURNING item_id INTO o_item_id;
    EXCEPTION
        WHEN e_invalid_quantity THEN
            RAISE_APPLICATION_ERROR(-20001, 'Item quantity must be greater than zero.');
        WHEN e_invalid_weight THEN
            RAISE_APPLICATION_ERROR(-20003, 'Item weight must be greater than zero and at most 100000.');
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20015, 'Collection or category was not found.');
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(-20016, 'The item serial number already exists.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20018, 'Item value has an invalid type or size.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not add the e-waste item: ' || SQLERRM);
    END pr_add_item;

    PROCEDURE pr_update_collection_status(
        io_collection_id IN OUT collections.collection_id%TYPE,
        p_status IN collections.status%TYPE) IS
        l_count NUMBER;
    BEGIN
        pv_validate_collection_status(p_status);
        SELECT COUNT(*) INTO l_count FROM collections WHERE collection_id = io_collection_id;
        IF l_count = 0 THEN
            RAISE NO_DATA_FOUND;
        END IF;
        UPDATE collections
           SET status = p_status
         WHERE collection_id = io_collection_id;
    EXCEPTION
        WHEN e_invalid_status THEN
            RAISE_APPLICATION_ERROR(-20002, 'Status must be PENDING, COLLECTED or CANCELLED.');
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20019, 'Collection was not found.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not update the collection status: ' || SQLERRM);
    END pr_update_collection_status;

    PROCEDURE pr_schedule_transport(
        p_collection_id IN transport_records.collection_id%TYPE,
        p_transporter_id IN transport_records.transporter_id%TYPE,
        p_facility_id IN transport_records.facility_id%TYPE,
        p_recorded_by IN transport_records.recorded_by%TYPE,
        p_transport_date IN transport_records.transport_date%TYPE DEFAULT SYSDATE,
        o_transport_id OUT transport_records.transport_id%TYPE) IS
    BEGIN
        INSERT INTO transport_records(collection_id, transporter_id, facility_id,
                                      recorded_by, transport_date, status)
        VALUES (p_collection_id, p_transporter_id, p_facility_id,
                p_recorded_by, NVL(p_transport_date, SYSDATE), 'SCHEDULED')
        RETURNING transport_id INTO o_transport_id;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20020, 'One of the transport references was not found.');
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(-20021, 'A duplicate transport key was found.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20023, 'Transport value has an invalid type or size.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not schedule transport: ' || SQLERRM);
    END pr_schedule_transport;

    PROCEDURE pr_record_recycling(
        p_item_id IN recycling_records.item_id%TYPE,
        p_facility_id IN recycling_records.facility_id%TYPE,
        p_processed_by IN recycling_records.processed_by%TYPE,
        p_method IN recycling_records.recycling_method%TYPE,
        p_recovered_weight IN recycling_records.recovered_weight%TYPE,
        o_recycling_id OUT recycling_records.recycling_id%TYPE) IS
    BEGIN
        IF p_method IS NULL OR LENGTH(TRIM(p_method)) = 0 THEN
            RAISE_APPLICATION_ERROR(-20024, 'Recycling method is required.');
        END IF;
        IF p_recovered_weight IS NULL OR p_recovered_weight < 0 THEN
            RAISE e_invalid_weight;
        END IF;
        INSERT INTO recycling_records(item_id, facility_id, processed_by,
                                      recycling_method, processed_date, recovered_weight)
        VALUES (p_item_id, p_facility_id, p_processed_by, TRIM(p_method),
                SYSDATE, p_recovered_weight)
        RETURNING recycling_id INTO o_recycling_id;
    EXCEPTION
        WHEN e_invalid_weight THEN
            RAISE_APPLICATION_ERROR(-20003, 'Recovered weight cannot be negative.');
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20025, 'Item, facility or recycler was not found.');
        WHEN DUP_VAL_ON_INDEX THEN
            RAISE_APPLICATION_ERROR(-20026, 'A duplicate recycling record was found.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20028, 'Recycling value has an invalid type or size.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not record recycling: ' || SQLERRM);
    END pr_record_recycling;

    PROCEDURE pr_bulk_cancel_old_pending(
        p_days_threshold IN NUMBER,
        o_processed_count OUT NUMBER) IS
        CURSOR cur_old_pending IS
            SELECT collection_id
              FROM collections
             WHERE status = c_status_pending
               AND collection_date < SYSDATE - p_days_threshold;
        TYPE t_collection_ids IS TABLE OF collections.collection_id%TYPE;
        l_collection_ids t_collection_ids;
    BEGIN
        IF p_days_threshold IS NULL OR p_days_threshold < 0 THEN
            RAISE_APPLICATION_ERROR(-20029, 'Day threshold must be zero or greater.');
        END IF;
        OPEN cur_old_pending;
        FETCH cur_old_pending BULK COLLECT INTO l_collection_ids;
        CLOSE cur_old_pending;
        o_processed_count := l_collection_ids.COUNT;
        IF l_collection_ids.COUNT > 0 THEN
            FORALL i IN 1 .. l_collection_ids.COUNT
                UPDATE collections
                   SET status = c_status_cancelled
                 WHERE collection_id = l_collection_ids(i)
                   AND status = c_status_pending;
        END IF;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20030, 'No old pending collections were found.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20031, 'The day threshold is invalid.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not process pending collections: ' || SQLERRM);
    END pr_bulk_cancel_old_pending;

    FUNCTION fn_item_weight(p_item_id IN e_waste_items.item_id%TYPE)
        RETURN NUMBER IS
        l_weight e_waste_items.weight%TYPE;
    BEGIN
        SELECT weight INTO l_weight FROM e_waste_items WHERE item_id = p_item_id;
        RETURN l_weight;
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20040, 'Item was not found.');
        WHEN TOO_MANY_ROWS THEN
            RAISE_APPLICATION_ERROR(-20041, 'Item lookup returned multiple records.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20042, 'Item identifier is invalid.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not calculate item weight: ' || SQLERRM);
    END fn_item_weight;

    FUNCTION fn_collection_count(p_customer_id IN customers.customer_id%TYPE)
        RETURN NUMBER IS
        l_count NUMBER;
    BEGIN
        SELECT COUNT(*) INTO l_count
          FROM collections
         WHERE customer_id = p_customer_id;
        RETURN l_count;
    EXCEPTION
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20043, 'Customer identifier is invalid.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not count customer collections: ' || SQLERRM);
    END fn_collection_count;

    FUNCTION fn_collection_pending_days(p_collection_id IN collections.collection_id%TYPE)
        RETURN NUMBER IS
        l_status collections.status%TYPE;
        l_date collections.collection_date%TYPE;
    BEGIN
        SELECT status, collection_date
          INTO l_status, l_date
          FROM collections
         WHERE collection_id = p_collection_id;
        IF l_status != c_status_pending THEN
            RETURN 0;
        END IF;
        RETURN GREATEST(TRUNC(SYSDATE) - TRUNC(l_date), 0);
    EXCEPTION
        WHEN NO_DATA_FOUND THEN
            RAISE_APPLICATION_ERROR(-20044, 'Collection was not found.');
        WHEN TOO_MANY_ROWS THEN
            RAISE_APPLICATION_ERROR(-20045, 'Collection lookup returned multiple records.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20046, 'Collection identifier is invalid.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not calculate pending days: ' || SQLERRM);
    END fn_collection_pending_days;

    FUNCTION fn_item_status(p_item_id IN e_waste_items.item_id%TYPE)
        RETURN VARCHAR2 IS
        l_recycled NUMBER;
        l_disposed NUMBER;
    BEGIN
        SELECT COUNT(*) INTO l_recycled FROM recycling_records WHERE item_id = p_item_id;
        SELECT COUNT(*) INTO l_disposed FROM disposal_records WHERE item_id = p_item_id;
        IF l_recycled + l_disposed = 0 THEN
            RETURN 'AWAITING_PROCESSING';
        ELSIF l_recycled > 0 THEN
            RETURN 'RECYCLED';
        ELSE
            RETURN 'DISPOSED';
        END IF;
    EXCEPTION
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20047, 'Item identifier is invalid.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not determine item status: ' || SQLERRM);
    END fn_item_status;

    FUNCTION fn_validate_quantity(p_quantity IN e_waste_items.quantity%TYPE)
        RETURN VARCHAR2 IS
    BEGIN
        IF p_quantity IS NULL OR p_quantity <= 0 THEN
            RAISE e_invalid_quantity;
        END IF;
        RETURN 'VALID';
    EXCEPTION
        WHEN e_invalid_quantity THEN
            RAISE_APPLICATION_ERROR(-20001, 'Item quantity must be greater than zero.');
        WHEN VALUE_ERROR THEN
            RAISE_APPLICATION_ERROR(-20048, 'Quantity must be numeric.');
        WHEN OTHERS THEN
            RAISE_APPLICATION_ERROR(-20099, 'Could not validate quantity: ' || SQLERRM);
    END fn_validate_quantity;
END ewastetrace_pkg;
/
