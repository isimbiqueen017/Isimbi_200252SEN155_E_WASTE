# Name: Isimbi queen
# Student ID: 20252SEN155
# Group: I Monday evening
# Project: E-WasteTrace Rwanda

import re
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any

import oracledb
import streamlit as st


SCHEMA_OWNER = "ISIMBI_ADMIN"
BUSINESS_TABLES = (
    "USERS",
    "CUSTOMERS",
    "WASTE_CATEGORIES",
    "RECYCLING_FACILITIES",
    "TRANSPORTERS",
    "COLLECTIONS",
    "E_WASTE_ITEMS",
    "TRANSPORT_RECORDS",
    "RECYCLING_RECORDS",
    "DISPOSAL_RECORDS",
)
DEFAULT_COLUMNS = {
    "USERS": {"STATUS"},
    "COLLECTIONS": {"COLLECTION_DATE", "STATUS"},
    "E_WASTE_ITEMS": {"QUANTITY"},
    "TRANSPORT_RECORDS": {"TRANSPORT_DATE", "STATUS"},
    "RECYCLING_RECORDS": {"PROCESSED_DATE", "RECOVERED_WEIGHT"},
    "DISPOSAL_RECORDS": {"DISPOSAL_DATE"},
}
ENUM_OPTIONS = {
    ("USERS", "ROLE"): ("ADMIN", "MANAGER", "COLLECTOR", "TRANSPORTER", "RECYCLER"),
    ("USERS", "STATUS"): ("ACTIVE", "INACTIVE"),
    ("CUSTOMERS", "CUSTOMER_TYPE"): ("INDIVIDUAL", "BUSINESS", "ORGANIZATION"),
    ("RECYCLING_FACILITIES", "FACILITY_TYPE"): (
        "RECYCLING",
        "STORAGE",
        "DISPOSAL",
        "PROCESSING",
    ),
    ("COLLECTIONS", "STATUS"): ("PENDING", "COLLECTED", "CANCELLED"),
    ("TRANSPORT_RECORDS", "STATUS"): (
        "SCHEDULED",
        "IN_TRANSIT",
        "DELIVERED",
        "CANCELLED",
    ),
}
IDENTIFIER_PATTERN = re.compile(r"^[A-Z][A-Z0-9_$#]*$")
OMIT_COLUMN = object()


def quote_identifier(identifier: str) -> str:
    if not IDENTIFIER_PATTERN.fullmatch(identifier):
        raise ValueError(f"Unexpected database identifier: {identifier}")
    return f'"{identifier}"'


def validate_table_name(table_name: str) -> None:
    if table_name not in BUSINESS_TABLES:
        raise ValueError("Select a business table from the approved list.")


def query_records(
    sql: str, binds: dict[str, Any], credentials: dict[str, str]
) -> list[dict[str, Any]]:
    connection = oracledb.connect(**credentials)
    try:
        with connection.cursor() as cursor:
            cursor.execute(sql, binds)
            columns = [description[0] for description in cursor.description]
            return [dict(zip(columns, row)) for row in cursor.fetchall()]
    finally:
        connection.close()


def get_columns(table_name: str, credentials: dict[str, str]) -> list[dict[str, Any]]:
    validate_table_name(table_name)
    columns = query_records(
        """
        SELECT column_name, data_type, data_length, data_precision,
               data_scale, nullable, identity_column
          FROM all_tab_columns
         WHERE owner = :owner
           AND table_name = :table_name
         ORDER BY column_id
        """,
        {"owner": SCHEMA_OWNER, "table_name": table_name},
        credentials,
    )
    if not columns:
        raise RuntimeError(
            f"No visible columns found for {SCHEMA_OWNER}.{table_name}. "
            "Check the account's object grants."
        )
    return columns


def get_primary_key(table_name: str, credentials: dict[str, str]) -> list[str]:
    validate_table_name(table_name)
    records = query_records(
        """
        SELECT cons_cols.column_name
          FROM all_constraints cons
          JOIN all_cons_columns cons_cols
            ON cons_cols.owner = cons.owner
           AND cons_cols.constraint_name = cons.constraint_name
           AND cons_cols.table_name = cons.table_name
         WHERE cons.owner = :owner
           AND cons.table_name = :table_name
           AND cons.constraint_type = 'P'
         ORDER BY cons_cols.position
        """,
        {"owner": SCHEMA_OWNER, "table_name": table_name},
        credentials,
    )
    keys = [record["COLUMN_NAME"] for record in records]
    if not keys:
        raise RuntimeError(f"No primary key metadata found for {table_name}.")
    return keys


def fetch_table_rows(
    table_name: str,
    columns: list[dict[str, Any]],
    primary_keys: list[str],
    credentials: dict[str, str],
) -> list[dict[str, Any]]:
    validate_table_name(table_name)
    column_sql = ", ".join(quote_identifier(column["COLUMN_NAME"]) for column in columns)
    key_sql = ", ".join(quote_identifier(key) for key in primary_keys)
    table_sql = f"{quote_identifier(SCHEMA_OWNER)}.{quote_identifier(table_name)}"
    return query_records(
        f"""
        SELECT {column_sql}
          FROM {table_sql}
         ORDER BY {key_sql}
         FETCH FIRST 500 ROWS ONLY
        """,
        {},
        credentials,
    )


def fetch_row_by_key(
    table_name: str,
    columns: list[dict[str, Any]],
    primary_keys: list[str],
    key_values: tuple[Any, ...],
    credentials: dict[str, str],
) -> list[dict[str, Any]]:
    validate_table_name(table_name)
    column_sql = ", ".join(quote_identifier(column["COLUMN_NAME"]) for column in columns)
    key_predicates = [
        f"{quote_identifier(key)} = :key_{index}"
        for index, key in enumerate(primary_keys)
    ]
    binds = {
        f"key_{index}": value for index, value in enumerate(key_values)
    }
    table_sql = f"{quote_identifier(SCHEMA_OWNER)}.{quote_identifier(table_name)}"
    return query_records(
        f"""
        SELECT {column_sql}
          FROM {table_sql}
         WHERE {' AND '.join(key_predicates)}
         FETCH FIRST 2 ROWS ONLY
        """,
        binds,
        credentials,
    )


def display_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    visible_rows = []
    for row in rows:
        visible = dict(row)
        if "PASSWORD_HASH" in visible:
            visible["PASSWORD_HASH"] = "[REDACTED]"
        visible_rows.append(visible)
    return visible_rows


def render_column_input(
    table_name: str,
    column: dict[str, Any],
    initial_value: Any,
    key_prefix: str,
    is_create: bool,
) -> Any:
    column_name = column["COLUMN_NAME"]
    data_type = column["DATA_TYPE"].upper()
    nullable = column["NULLABLE"] == "Y"
    label = column_name + ("" if nullable else " *")
    widget_key = f"{key_prefix}_{column_name}"

    if is_create and column_name in DEFAULT_COLUMNS.get(table_name, set()):
        use_default = st.checkbox(
            f"Use Oracle default for {column_name}",
            value=True,
            key=f"{widget_key}_default",
        )
        if use_default:
            return OMIT_COLUMN

    if table_name == "USERS" and column_name == "PASSWORD_HASH":
        if not is_create:
            change_hash = st.checkbox(
                "Change password hash",
                value=False,
                key=f"{widget_key}_change",
            )
            if not change_hash:
                return OMIT_COLUMN
        return st.text_input(
            "PASSWORD_HASH *",
            type="password",
            key=widget_key,
            help="Enter a precomputed password hash, never a plaintext password.",
        )

    enum_values = ENUM_OPTIONS.get((table_name, column_name))
    if enum_values:
        options: list[Any] = list(enum_values)
        if nullable:
            options.insert(0, None)
        if initial_value is not None and initial_value not in options:
            options.insert(0, initial_value)
        selected_index = options.index(initial_value) if initial_value in options else 0
        return st.selectbox(
            label,
            options,
            index=selected_index,
            key=widget_key,
            format_func=lambda value: "(NULL)" if value is None else str(value),
        )

    if data_type == "DATE":
        if nullable and initial_value is None:
            set_null = st.checkbox(
                f"Set {column_name} to NULL",
                value=True,
                key=f"{widget_key}_null",
            )
            if set_null:
                return None
        if isinstance(initial_value, datetime):
            initial_value = initial_value.date()
        if not isinstance(initial_value, date):
            initial_value = date.today()
        return st.date_input(label, value=initial_value, key=widget_key)

    if data_type == "NUMBER":
        value = "" if initial_value is None else str(initial_value)
        return st.text_input(
            label,
            value=value,
            key=widget_key,
            help="Enter a numeric value.",
        )

    value = "" if initial_value is None else str(initial_value)
    max_length = column.get("DATA_LENGTH")
    input_kwargs = {"key": widget_key}
    if isinstance(max_length, int) and max_length > 0:
        input_kwargs["max_chars"] = max_length
    if data_type in ("CLOB", "NCLOB") or (isinstance(max_length, int) and max_length > 300):
        return st.text_area(label, value=value, **input_kwargs)
    return st.text_input(label, value=value, **input_kwargs)


def normalize_value(value: Any, column: dict[str, Any]) -> Any:
    if value is OMIT_COLUMN or value is None:
        return value
    data_type = column["DATA_TYPE"].upper()
    if data_type == "NUMBER":
        if not str(value).strip():
            return None
        try:
            number = Decimal(str(value).strip())
        except InvalidOperation as exc:
            raise ValueError(f"{column['COLUMN_NAME']} must be a valid number.") from exc
        if column.get("DATA_SCALE") == 0:
            if number != number.to_integral_value():
                raise ValueError(f"{column['COLUMN_NAME']} must be a whole number.")
            return int(number)
        return number
    if isinstance(value, str) and value == "":
        return None
    return value


def validate_values(
    values: dict[str, Any], columns_by_name: dict[str, dict[str, Any]]
) -> str | None:
    for name, value in values.items():
        if value is OMIT_COLUMN:
            continue
        if value is None and columns_by_name[name]["NULLABLE"] == "N":
            return f"{name} is required."
    return None


def execute_change(
    sql: str,
    binds: dict[str, Any],
    credentials: dict[str, str],
    require_one_row: bool = True,
) -> int:
    connection = oracledb.connect(**credentials)
    try:
        with connection.cursor() as cursor:
            cursor.execute(sql, binds)
            row_count = cursor.rowcount
        if require_one_row and row_count != 1:
            connection.rollback()
            raise RuntimeError(
                "The selected row was not changed. Refresh the table and try again."
            )
        connection.commit()
        return row_count
    except oracledb.Error:
        connection.rollback()
        raise
    finally:
        connection.close()


def report_change(sql: str, binds: dict[str, Any], credentials: dict[str, str]) -> None:
    try:
        execute_change(sql, binds, credentials)
    except oracledb.Error as exc:
        st.error(f"Oracle rejected the change; the transaction was rolled back. {exc}")
    except RuntimeError as exc:
        st.error(str(exc))
    else:
        st.session_state["crud_flash_message"] = "The change was committed."
        st.session_state["crud_form_revision"] = (
            st.session_state.get("crud_form_revision", 0) + 1
        )
        st.rerun()


def render_create_form(
    table_name: str,
    columns: list[dict[str, Any]],
    credentials: dict[str, str],
) -> None:
    revision = st.session_state.get("crud_form_revision", 0)
    form_key = f"crud_create_{table_name}_{revision}"
    columns_by_name = {column["COLUMN_NAME"]: column for column in columns}
    with st.form(form_key):
        values = {}
        for column in columns:
            if column["IDENTITY_COLUMN"] == "YES":
                continue
            name = column["COLUMN_NAME"]
            values[name] = render_column_input(
                table_name, column, None, form_key, is_create=True
            )
        submitted = st.form_submit_button("Create record", type="primary")

    if submitted:
        try:
            normalized = {
                name: normalize_value(value, columns_by_name[name])
                for name, value in values.items()
            }
        except ValueError as exc:
            st.error(str(exc))
            return
        error = validate_values(normalized, columns_by_name)
        if error:
            st.error(error)
            return
        insert_columns = [
            name for name, value in normalized.items() if value is not OMIT_COLUMN
        ]
        if not insert_columns:
            st.error("Enter at least one value to create a record.")
            return
        quoted_columns = ", ".join(quote_identifier(name) for name in insert_columns)
        bind_names = [f"value_{index}" for index in range(len(insert_columns))]
        bind_sql = ", ".join(f":{name}" for name in bind_names)
        binds = {
            bind_name: normalized[column_name]
            for bind_name, column_name in zip(bind_names, insert_columns)
        }
        sql = (
            f"INSERT INTO {quote_identifier(SCHEMA_OWNER)}."
            f"{quote_identifier(table_name)} ({quoted_columns}) VALUES ({bind_sql})"
        )
        report_change(sql, binds, credentials)


def render_existing_record_form(
    action: str,
    table_name: str,
    columns: list[dict[str, Any]],
    primary_keys: list[str],
    rows: list[dict[str, Any]],
    credentials: dict[str, str],
) -> None:
    if not rows:
        st.info("There are no records available for this action.")
        return
    st.caption("Choose from the first 500 rows, ordered by primary key.")
    selected_index = st.selectbox(
        "Select a record",
        options=range(len(rows)),
        format_func=lambda index: ", ".join(
            f"{key}={rows[index][key]}" for key in primary_keys
        ),
        key=f"crud_{action}_{table_name}_selected",
    )
    selected_row = rows[selected_index]
    revision = st.session_state.get("crud_form_revision", 0)
    form_key = f"crud_{action}_{table_name}_{revision}"

    if action == "Update":
        columns_by_name = {column["COLUMN_NAME"]: column for column in columns}
        with st.form(form_key):
            values = {}
            for column in columns:
                name = column["COLUMN_NAME"]
                if name in primary_keys:
                    st.text_input(
                        f"{name} (primary key)",
                        value=str(selected_row[name]),
                        disabled=True,
                        key=f"{form_key}_{name}_pk",
                    )
                    continue
                values[name] = render_column_input(
                    table_name,
                    column,
                    selected_row[name],
                    form_key,
                    is_create=False,
                )
            submitted = st.form_submit_button("Save changes", type="primary")

        if submitted:
            try:
                normalized = {
                    name: normalize_value(value, columns_by_name[name])
                    for name, value in values.items()
                }
            except ValueError as exc:
                st.error(str(exc))
                return
            error = validate_values(normalized, columns_by_name)
            if error:
                st.error(error)
                return
            updates = [
                name for name, value in normalized.items() if value is not OMIT_COLUMN
            ]
            if not updates:
                st.error("Make at least one change before saving.")
                return
            set_sql = ", ".join(
                f"{quote_identifier(name)} = :set_{index}"
                for index, name in enumerate(updates)
            )
            binds = {
                f"set_{index}": normalized[name]
                for index, name in enumerate(updates)
            }
            where_sql = []
            for index, name in enumerate(primary_keys):
                bind_name = f"key_{index}"
                where_sql.append(f"{quote_identifier(name)} = :{bind_name}")
                binds[bind_name] = selected_row[name]
            sql = (
                f"UPDATE {quote_identifier(SCHEMA_OWNER)}."
                f"{quote_identifier(table_name)} SET {set_sql} "
                f"WHERE {' AND '.join(where_sql)}"
            )
            report_change(sql, binds, credentials)
        return

    st.warning("Deleting a row is permanent if the Oracle transaction commits.")
    confirm_key = f"{form_key}_confirm"
    confirmed = st.checkbox(
        f"I confirm deletion of {', '.join(f'{key}={selected_row[key]}' for key in primary_keys)}",
        key=confirm_key,
    )
    if st.button("Delete selected record", type="primary", key=f"{form_key}_delete"):
        if not confirmed:
            st.error("Confirm the deletion checkbox before continuing.")
            return
        where_sql = []
        binds = {}
        for index, name in enumerate(primary_keys):
            bind_name = f"key_{index}"
            where_sql.append(f"{quote_identifier(name)} = :{bind_name}")
            binds[bind_name] = selected_row[name]
        sql = (
            f"DELETE FROM {quote_identifier(SCHEMA_OWNER)}."
            f"{quote_identifier(table_name)} "
            f"WHERE {' AND '.join(where_sql)}"
        )
        report_change(sql, binds, credentials)


def render_primary_key_lookup(
    table_name: str,
    columns: list[dict[str, Any]],
    primary_keys: list[str],
    credentials: dict[str, str],
) -> list[dict[str, Any]]:
    columns_by_name = {column["COLUMN_NAME"]: column for column in columns}
    form_key = f"crud_lookup_{table_name}"
    with st.form(form_key):
        raw_values = [
            st.text_input(
                f"{key} value",
                key=f"{form_key}_{key}",
                help="Enter the exact primary-key value.",
            )
            for key in primary_keys
        ]
        submitted = st.form_submit_button("Find record")

    saved_values_key = f"{form_key}_submitted_values"
    if submitted:
        if any(not value.strip() for value in raw_values):
            st.error("Enter a value for every primary-key column.")
            st.session_state.pop(saved_values_key, None)
            return []
        try:
            normalized_values = tuple(
                normalize_value(value, columns_by_name[key])
                for key, value in zip(primary_keys, raw_values)
            )
        except ValueError as exc:
            st.error(str(exc))
            st.session_state.pop(saved_values_key, None)
            return []
        st.session_state[saved_values_key] = tuple(raw_values)
    else:
        normalized_values = ()

    if st.session_state.get(saved_values_key) != tuple(raw_values):
        st.info("Enter the primary key and select Find record.")
        return []

    if not normalized_values:
        normalized_values = tuple(
            normalize_value(value, columns_by_name[key])
            for key, value in zip(primary_keys, raw_values)
        )
    if any(value is None for value in normalized_values):
        st.error("Primary-key values cannot be NULL.")
        return []

    rows = fetch_row_by_key(
        table_name, columns, primary_keys, normalized_values, credentials
    )
    if not rows:
        st.info("No record was found for that primary key.")
    else:
        st.caption("Record found.")
    return rows


def render_crud_page(credentials: dict[str, str]) -> None:
    st.header("Business data management")
    st.caption("Create, read, update and delete project records through Oracle.")
    st.warning(
        "Changes affect the connected database. Database constraints, foreign keys, "
        "privileges and Phase VI weekday/holiday triggers remain active."
    )
    role_records = query_records(
        "SELECT role FROM session_roles WHERE role = :role",
        {"role": "EWT_EMPLOYEE_ROLE"},
        credentials,
    )
    if not role_records:
        st.error(
            "CRUD is disabled for this account. Connect with a dedicated account "
            "granted EWT_EMPLOYEE_ROLE."
        )
        return

    table_name = st.selectbox("Business table", BUSINESS_TABLES, key="crud_table")
    columns = get_columns(table_name, credentials)
    primary_keys = get_primary_key(table_name, credentials)
    action = st.radio(
        "CRUD action",
        ["Browse", "Create", "Update", "Delete"],
        horizontal=True,
        key="crud_action",
    )

    if action == "Create":
        st.subheader(f"Create a {table_name} record")
        st.caption("Fields marked * are required. Leave optional fields blank for NULL.")
        render_create_form(table_name, columns, credentials)
        return

    if action == "Browse":
        rows = fetch_table_rows(table_name, columns, primary_keys, credentials)
        st.subheader(f"{table_name} records")
        st.caption("Showing up to 500 records. PASSWORD_HASH values are redacted.")
        if rows:
            st.dataframe(display_rows(rows), use_container_width=True, hide_index=True)
        else:
            st.info("No records are currently stored in this table.")
        return

    st.subheader(f"{action} a {table_name} record")
    selection_mode = st.radio(
        "Find an existing record",
        ["Browse first 500", "Find by primary key"],
        horizontal=True,
        key=f"crud_selection_mode_{table_name}",
    )
    if selection_mode == "Browse first 500":
        rows = fetch_table_rows(table_name, columns, primary_keys, credentials)
    else:
        rows = render_primary_key_lookup(
            table_name, columns, primary_keys, credentials
        )
    render_existing_record_form(
        action, table_name, columns, primary_keys, rows, credentials
    )
