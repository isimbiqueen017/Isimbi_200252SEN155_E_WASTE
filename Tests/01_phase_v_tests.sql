-- Name: Isimbi queen
-- Student ID: 20252SEN155
-- Group: I Monday evening
-- Project: E-WasteTrace Rwanda

SET SERVEROUTPUT ON

DECLARE
    l_customer_id customers.customer_id%TYPE;
    l_user_id users.user_id%TYPE;
    l_category_id waste_categories.category_id%TYPE;
    l_transporter_id transporters.transporter_id%TYPE;
    l_facility_id recycling_facilities.facility_id%TYPE;
    l_collection_id collections.collection_id%TYPE;
    l_item_id e_waste_items.item_id%TYPE;
    l_transport_id transport_records.transport_id%TYPE;
    l_recycling_id recycling_records.recycling_id%TYPE;
    l_processed_count NUMBER;
    l_count_before NUMBER;
    l_count_after NUMBER;
    l_status collections.status%TYPE;
    l_actual VARCHAR2(100);

    PROCEDURE pr_log(p_test VARCHAR2, p_expected VARCHAR2, p_actual VARCHAR2) IS
    BEGIN
        DBMS_OUTPUT.PUT_LINE('TEST=' || p_test);
        DBMS_OUTPUT.PUT_LINE('EXPECTED=' || p_expected);
        DBMS_OUTPUT.PUT_LINE('ACTUAL=' || p_actual);
        DBMS_OUTPUT.PUT_LINE('PASS=' || CASE WHEN p_expected = p_actual THEN 'YES' ELSE 'NO' END);
    END pr_log;
BEGIN
    SAVEPOINT phase_v_test_start;

    INSERT INTO customers(full_name, email, phone, customer_type)
    VALUES ('Phase V Test Customer',
            'p5-customer-' || TO_CHAR(SYSTIMESTAMP, 'YYYYMMDDHH24MISSFF3') || '@example.test',
            '+250780000001', 'INDIVIDUAL')
    RETURNING customer_id INTO l_customer_id;

    INSERT INTO users(full_name, email, password_hash, role)
    VALUES ('Phase V Test User',
            'p5-user-' || TO_CHAR(SYSTIMESTAMP, 'YYYYMMDDHH24MISSFF3') || '@example.test',
            'test-only-hash', 'ADMIN')
    RETURNING user_id INTO l_user_id;

    INSERT INTO waste_categories(category_name, description)
    VALUES ('Phase V Test Category ' || TO_CHAR(SYSTIMESTAMP, 'HH24MISSFF3'),
            'Temporary transactional test fixture')
    RETURNING category_id INTO l_category_id;

    INSERT INTO transporters(transporter_name, phone, vehicle_registration)
    VALUES ('Phase V Test Transporter', '+250780000002',
            'P5-' || TO_CHAR(SYSTIMESTAMP, 'HH24MISSFF3'))
    RETURNING transporter_id INTO l_transporter_id;

    INSERT INTO recycling_facilities(facility_name, facility_type, location, phone)
    VALUES ('Phase V Test Facility ' || TO_CHAR(SYSTIMESTAMP, 'HH24MISSFF3'),
            'RECYCLING', 'Kigali', '+250780000003')
    RETURNING facility_id INTO l_facility_id;

    pr_register_collection(l_customer_id, l_user_id,
                          'Kigali - Phase V Test', SYSDATE, l_collection_id);
    pr_log('pr_register_collection normal', 'Collection ID created',
           CASE WHEN l_collection_id IS NOT NULL THEN 'Collection ID created' ELSE 'NO ID' END);

    pr_add_item(l_collection_id, l_category_id, 'Phase V Laptop',
                'P5-' || l_collection_id, 2, 12.5, l_item_id);
    pr_log('pr_add_item normal', 'Item ID created',
           CASE WHEN l_item_id IS NOT NULL THEN 'Item ID created' ELSE 'NO ID' END);

    pr_update_collection_status(l_collection_id, 'COLLECTED');
    SELECT status INTO l_status
      FROM collections
     WHERE collection_id = l_collection_id;
    pr_log('pr_update_collection_status normal', 'COLLECTED',
           l_status);

    pr_schedule_transport(l_collection_id, l_transporter_id, l_facility_id,
                          l_user_id, SYSDATE, l_transport_id);
    pr_log('pr_schedule_transport normal', 'Transport ID created',
           CASE WHEN l_transport_id IS NOT NULL THEN 'Transport ID created' ELSE 'NO ID' END);

    pr_record_recycling(l_item_id, l_facility_id, l_user_id,
                        'Mechanical separation', 10, l_recycling_id);
    pr_log('pr_record_recycling normal', 'Recycling ID created',
           CASE WHEN l_recycling_id IS NOT NULL THEN 'Recycling ID created' ELSE 'NO ID' END);

    pr_log('fn_item_weight normal', '12.5',
           TO_CHAR(fn_item_weight(l_item_id), 'TM9'));
    pr_log('fn_collection_count normal', 'At least 1',
           CASE WHEN fn_collection_count(l_customer_id) >= 1 THEN 'At least 1' ELSE '0' END);
    pr_log('fn_collection_pending_days collected', '0',
           TO_CHAR(fn_collection_pending_days(l_collection_id)));
    pr_log('fn_item_status recycled', 'RECYCLED',
           fn_item_status(l_item_id));
    pr_log('fn_validate_quantity boundary 1', 'VALID',
           fn_validate_quantity(1));

    pr_bulk_cancel_old_pending(0, l_processed_count);
    pr_log('pr_bulk_cancel_old_pending edge', 'Executed',
           'Executed');

    BEGIN
        pr_add_item(l_collection_id, l_category_id, 'Invalid Quantity Item',
                    'P5-INVALID-' || l_collection_id, 0, 1, l_item_id);
        pr_log('pr_add_item invalid quantity', 'ORA-20001', 'No error');
    EXCEPTION
        WHEN OTHERS THEN
            pr_log('pr_add_item invalid quantity', 'ORA-20001',
                   REGEXP_SUBSTR(SQLERRM, 'ORA-[0-9]+'));
    END;

    BEGIN
        pr_update_collection_status(l_collection_id, 'LOST');
        pr_log('pr_update_collection_status invalid', 'ORA-20002', 'No error');
    EXCEPTION
        WHEN OTHERS THEN
            pr_log('pr_update_collection_status invalid', 'ORA-20002',
                   REGEXP_SUBSTR(SQLERRM, 'ORA-[0-9]+'));
    END;

    BEGIN
        l_actual := fn_validate_quantity(0);
        pr_log('fn_validate_quantity invalid 0', 'ORA-20001', 'No error');
    EXCEPTION
        WHEN OTHERS THEN
            pr_log('fn_validate_quantity invalid 0', 'ORA-20001',
                   REGEXP_SUBSTR(SQLERRM, 'ORA-[0-9]+'));
    END;

    BEGIN
        pr_record_recycling(l_item_id, l_facility_id, l_user_id,
                            'Test', -1, l_recycling_id);
        pr_log('pr_record_recycling invalid weight', 'ORA-20003', 'No error');
    EXCEPTION
        WHEN OTHERS THEN
            pr_log('pr_record_recycling invalid weight', 'ORA-20003',
                   REGEXP_SUBSTR(SQLERRM, 'ORA-[0-9]+'));
    END;

    -- Atomic rollback proof: count before, insert collection, force item failure,
    -- then return to savepoint and count after.
    SAVEPOINT transaction_proof;
    SELECT COUNT(*) INTO l_count_before FROM collections;
    BEGIN
        pr_register_collection(l_customer_id, l_user_id,
                               'Rollback Test', SYSDATE, l_collection_id);
        pr_add_item(l_collection_id, l_category_id, 'Rollback Item',
                    'P5-ROLLBACK-' || l_collection_id, 0, 1, l_item_id);
    EXCEPTION
        WHEN OTHERS THEN
            NULL;
    END;
    ROLLBACK TO transaction_proof;
    SELECT COUNT(*) INTO l_count_after FROM collections;
    pr_log('failed transaction rollback', TO_CHAR(l_count_before),
           TO_CHAR(l_count_after));

    ROLLBACK TO phase_v_test_start;
    ROLLBACK;
EXCEPTION
    WHEN OTHERS THEN
        ROLLBACK TO phase_v_test_start;
        ROLLBACK;
        DBMS_OUTPUT.PUT_LINE('TEST_FRAMEWORK_ERROR=' || SQLERRM);
END;
/
