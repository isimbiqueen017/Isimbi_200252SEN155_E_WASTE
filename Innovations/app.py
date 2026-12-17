# Name: Isimbi queen
# Student ID: 20252SEN155
# Group: I Monday evening
# Project: E-WasteTrace Rwanda

import os
from typing import TypedDict

import oracledb
import pandas as pd
import streamlit as st
from innovation.crud import render_crud_page


class DatabaseCredentials(TypedDict):
    user: str
    password: str
    dsn: str


TABLE_FILTERS = [
    "All",
    "COLLECTIONS",
    "CUSTOMERS",
    "DISPOSAL_RECORDS",
    "E_WASTE_ITEMS",
    "RECYCLING_FACILITIES",
    "RECYCLING_RECORDS",
    "TRANSPORTERS",
    "TRANSPORT_RECORDS",
    "USERS",
    "WASTE_CATEGORIES",
]
PAGES = [
    "Overview",
    "Audit analytics",
    "Audit records",
    "Operations analytics",
    "Holidays",
    "CRUD management",
    "About",
]


def verify_connection(credentials: DatabaseCredentials) -> None:
    connection = oracledb.connect(**credentials)
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1 FROM dual")
            cursor.fetchone()
    finally:
        connection.close()


def fetch_rows(
    sql: str, binds: dict, credentials: DatabaseCredentials
) -> tuple[list[str], list[tuple]]:
    connection = oracledb.connect(**credentials)
    try:
        with connection.cursor() as cursor:
            cursor.execute(sql, binds)
            columns = [description[0] for description in cursor.description]
            return columns, cursor.fetchall()
    finally:
        connection.close()


def disconnect_database() -> None:
    st.session_state.pop("db_credentials", None)
    st.session_state.pop("db_username", None)
    st.session_state.pop("db_password", None)
    st.session_state.pop("db_dsn", None)


def render_connection_sidebar() -> DatabaseCredentials | None:
    st.sidebar.subheader("Oracle database connection")
    with st.sidebar.form("database_connection_form"):
        username = st.text_input(
            "Database user",
            value=os.environ.get("DB_USER", ""),
            key="db_username",
        )
        password = st.text_input(
            "Password",
            value=os.environ.get("DB_PASSWORD", ""),
            type="password",
            key="db_password",
        )
        dsn = st.text_input(
            "Database DSN",
            value=os.environ.get(
                "DB_DSN", "localhost:1522/I_20252SEN155_ISI_EWASTE_DB"
            ),
            key="db_dsn",
            help="For example: host:port/service_name",
        )
        connect_clicked = st.form_submit_button("Connect")

    if connect_clicked:
        if not username.strip() or not password or not dsn.strip():
            st.sidebar.error("Enter the database user, password and DSN.")
            st.session_state.pop("db_credentials", None)
        else:
            credentials: DatabaseCredentials = {
                "user": username.strip(),
                "password": password,
                "dsn": dsn.strip(),
            }
            try:
                verify_connection(credentials)
            except oracledb.Error as exc:
                st.session_state.pop("db_credentials", None)
                st.sidebar.error(f"Database connection failed: {exc}")
            else:
                st.session_state["db_credentials"] = credentials

    credentials = st.session_state.get("db_credentials")
    if credentials:
        st.sidebar.success(f"Connected as {credentials['user']}")
        st.sidebar.button(
            "Disconnect",
            key="db_disconnect",
            on_click=disconnect_database,
        )
        st.sidebar.caption(
            "Credentials are held in this Streamlit session and are not written to files."
        )
        return credentials

    st.sidebar.info("Enter your Oracle credentials and select Connect.")
    return None


def as_records(columns: list[str], rows: list[tuple]) -> list[dict]:
    return [dict(zip(columns, row)) for row in rows]


def query_records(
    sql: str, binds: dict, credentials: DatabaseCredentials
) -> list[dict]:
    columns, rows = fetch_rows(sql, binds, credentials)
    return as_records(columns, rows)


def show_records(records: list[dict], empty_message: str) -> pd.DataFrame:
    frame = pd.DataFrame(records)
    if frame.empty:
        st.info(empty_message)
    else:
        st.dataframe(frame, use_container_width=True, hide_index=True)
    return frame


def render_overview(credentials: DatabaseCredentials) -> None:
    st.header("Security overview")
    days = st.slider("Look-back window (days)", 1, 90, 7, key="overview_days")
    binds = {"days": days}
    summary = query_records(
        """
        SELECT COUNT(*) AS total_attempts,
               SUM(CASE WHEN result = 'DENIED' THEN 1 ELSE 0 END) AS denied_attempts,
               SUM(CASE WHEN result = 'ALLOWED' THEN 1 ELSE 0 END) AS allowed_attempts,
               COUNT(DISTINCT database_user) AS database_users
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
        """,
        binds,
        credentials,
    )[0]
    recent = query_records(
        """
        SELECT audit_id, database_user, attempt_timestamp, table_name,
               operation, result, policy_date, affected_rows
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
         ORDER BY attempt_timestamp DESC, audit_id DESC
         FETCH FIRST 20 ROWS ONLY
        """,
        binds,
        credentials,
    )

    total = summary["TOTAL_ATTEMPTS"] or 0
    denied = summary["DENIED_ATTEMPTS"] or 0
    allowed = summary["ALLOWED_ATTEMPTS"] or 0
    denied_rate = denied / total * 100 if total else 0
    metric1, metric2, metric3, metric4 = st.columns(4)
    metric1.metric("Attempts", f"{total:,}")
    metric2.metric("Denied", f"{denied:,}")
    metric3.metric("Allowed", f"{allowed:,}")
    metric4.metric("Denied rate", f"{denied_rate:.1f}%")
    st.metric("Database users", f"{summary['DATABASE_USERS'] or 0:,}")
    st.subheader("Latest audit attempts")
    show_records(recent, "No audit attempts in this time window.")


def render_audit_analytics(credentials: DatabaseCredentials) -> None:
    st.header("Audit analytics")
    st.caption("Explore trends and denial patterns in the Phase VI audit log.")
    days = st.slider("Look-back window (days)", 1, 90, 30, key="audit_analytics_days")
    binds = {"days": days}

    daily = query_records(
        """
        SELECT TRUNC(CAST(attempt_timestamp AS DATE)) AS attempt_day,
               result,
               COUNT(*) AS attempt_count
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
         GROUP BY TRUNC(CAST(attempt_timestamp AS DATE)), result
         ORDER BY attempt_day, result
        """,
        binds,
        credentials,
    )
    by_table = query_records(
        """
        SELECT table_name,
               COUNT(*) AS total_attempts,
               SUM(CASE WHEN result = 'DENIED' THEN 1 ELSE 0 END) AS denied_attempts,
               ROUND(
                   100 * SUM(CASE WHEN result = 'DENIED' THEN 1 ELSE 0 END)
                       / NULLIF(COUNT(*), 0),
                   2
               ) AS denied_percent
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
         GROUP BY table_name
         ORDER BY denied_attempts DESC, total_attempts DESC
        """,
        binds,
        credentials,
    )
    by_operation = query_records(
        """
        SELECT table_name, operation, result, COUNT(*) AS attempt_count
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
         GROUP BY table_name, operation, result
         ORDER BY attempt_count DESC, table_name, operation
        """,
        binds,
        credentials,
    )

    daily_frame = pd.DataFrame(daily)
    if daily_frame.empty:
        st.info("No audit data is available for this time window.")
    else:
        trend = daily_frame.pivot(
            index="ATTEMPT_DAY", columns="RESULT", values="ATTEMPT_COUNT"
        ).fillna(0)
        st.subheader("Allowed and denied attempts over time")
        st.line_chart(trend, use_container_width=True)

    left, right = st.columns(2)
    with left:
        st.subheader("Denials by protected table")
        table_frame = show_records(by_table, "No table-level audit data to chart.")
        if not table_frame.empty:
            st.bar_chart(
                table_frame.set_index("TABLE_NAME")[["DENIED_ATTEMPTS"]],
                use_container_width=True,
            )
    with right:
        st.subheader("Attempts by operation and result")
        show_records(by_operation, "No operation-level audit data for this period.")


def render_audit_records(credentials: DatabaseCredentials) -> None:
    st.header("Audit records")
    days = st.slider("Look-back window (days)", 1, 90, 7, key="audit_records_days")
    left, right = st.columns(2)
    with left:
        result_filter = st.selectbox(
            "Decision", ["All", "ALLOWED", "DENIED"], key="audit_result_filter"
        )
    with right:
        table_filter = st.selectbox("Table", TABLE_FILTERS, key="audit_table_filter")
    records = query_records(
        """
        SELECT audit_id, actor_name, database_user, client_identifier,
               attempt_timestamp, table_name, operation, result,
               policy_date, affected_rows
          FROM phase6_audit_log
         WHERE attempt_timestamp >=
               SYSTIMESTAMP - NUMTODSINTERVAL(:days, 'DAY')
           AND (:result_filter IS NULL OR result = :result_filter)
           AND (:table_filter IS NULL OR table_name = :table_filter)
         ORDER BY attempt_timestamp DESC, audit_id DESC
         FETCH FIRST 500 ROWS ONLY
        """,
        {
            "days": days,
            "result_filter": None if result_filter == "All" else result_filter,
            "table_filter": None if table_filter == "All" else table_filter,
        },
        credentials,
    )
    st.caption("Showing at most 500 matching rows.")
    show_records(records, "No audit records match the selected filters.")


def render_operations_analytics(credentials: DatabaseCredentials) -> None:
    st.header("Operations analytics")
    st.caption("Read-only analyses based on the Phase V business questions.")
    analysis = st.selectbox(
        "Business question",
        [
            "Facility recovery ranking",
            "Monthly recovery comparison",
            "Customer collection ranking",
            "Daily collection running total",
            "Item weight comparison within collections",
        ],
        key="operations_analysis",
    )
    analyses = {
        "Facility recovery ranking": (
            """
            SELECT facility_id, total_recovered_weight, recovery_rank
              FROM (
                    SELECT facility_id,
                           total_recovered_weight,
                           RANK() OVER (ORDER BY total_recovered_weight DESC) AS recovery_rank
                      FROM (
                            SELECT facility_id, SUM(recovered_weight) AS total_recovered_weight
                              FROM recycling_records
                             GROUP BY facility_id
                           )
                   )
             ORDER BY recovery_rank, facility_id
             FETCH FIRST 100 ROWS ONLY
            """,
            "Ranks recycling facilities by total recovered weight; higher totals can guide capacity planning.",
            "TOTAL_RECOVERED_WEIGHT",
            "FACILITY_ID",
            "bar",
        ),
        "Monthly recovery comparison": (
            """
            SELECT month_start, monthly_weight, previous_month_weight, month_change
              FROM (
                    SELECT month_start,
                           monthly_weight,
                           LAG(monthly_weight) OVER (ORDER BY month_start) AS previous_month_weight,
                           monthly_weight - LAG(monthly_weight) OVER (ORDER BY month_start) AS month_change
                      FROM (
                            SELECT TRUNC(processed_date, 'MM') AS month_start,
                                   SUM(recovered_weight) AS monthly_weight
                              FROM recycling_records
                             GROUP BY TRUNC(processed_date, 'MM')
                           )
                   )
             ORDER BY month_start
            """,
            "Compares recovered weight with the previous month; negative changes may warrant investigation.",
            "MONTHLY_WEIGHT",
            "MONTH_START",
            "line",
        ),
        "Customer collection ranking": (
            """
            SELECT customer_id, collection_count, customer_rank
              FROM (
                    SELECT customer_id,
                           collection_count,
                           RANK() OVER (ORDER BY collection_count DESC) AS customer_rank
                      FROM (
                            SELECT customer_id, COUNT(*) AS collection_count
                              FROM collections
                             GROUP BY customer_id
                           )
                   )
             ORDER BY customer_rank, customer_id
             FETCH FIRST 100 ROWS ONLY
            """,
            "Ranks customers by number of collections; operations can use this to plan pickups and support.",
            "COLLECTION_COUNT",
            "CUSTOMER_ID",
            "bar",
        ),
        "Daily collection running total": (
            """
            SELECT collection_day, daily_collections, running_collection_total
              FROM (
                    SELECT collection_day,
                           daily_collections,
                           SUM(daily_collections) OVER (
                               ORDER BY collection_day
                               ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
                           ) AS running_collection_total
                      FROM (
                            SELECT TRUNC(collection_date) AS collection_day,
                                   COUNT(*) AS daily_collections
                              FROM collections
                             GROUP BY TRUNC(collection_date)
                           )
                   )
             ORDER BY collection_day
             FETCH FIRST 500 ROWS ONLY
            """,
            "Shows cumulative collections over time and can inform transport-capacity planning.",
            "RUNNING_COLLECTION_TOTAL",
            "COLLECTION_DAY",
            "line",
        ),
        "Item weight comparison within collections": (
            """
            SELECT collection_id, item_id, weight,
                   LAG(weight) OVER (
                       PARTITION BY collection_id ORDER BY item_id
                   ) AS previous_item_weight,
                   LEAD(weight) OVER (
                       PARTITION BY collection_id ORDER BY item_id
                   ) AS next_item_weight
              FROM e_waste_items
             ORDER BY collection_id, item_id
             FETCH FIRST 500 ROWS ONLY
            """,
            "Compares each item with adjacent items in its collection to help spot unusual weights.",
            None,
            None,
            "table",
        ),
    }
    sql, explanation, value_column, index_column, chart_kind = analyses[analysis]
    st.info(explanation)
    records = query_records(sql, {}, credentials)
    frame = show_records(records, "No operational records are available for this analysis.")
    if not frame.empty and chart_kind != "table":
        chart_frame = frame.set_index(index_column)[[value_column]]
        if chart_kind == "bar":
            st.bar_chart(chart_frame, use_container_width=True)
        else:
            st.line_chart(chart_frame, use_container_width=True)


def render_holidays(credentials: DatabaseCredentials) -> None:
    st.header("Public holidays")
    st.caption("Dates in HOLIDAYS drive the Phase VI weekday/holiday DML policy.")
    records = query_records(
        """
        SELECT holiday_date, holiday_name, created_by, created_at
          FROM holidays
         ORDER BY holiday_date DESC
         FETCH FIRST 500 ROWS ONLY
        """,
        {},
        credentials,
    )
    show_records(records, "No holiday dates are currently registered.")


def render_about() -> None:
    st.header("About this dashboard")
    st.markdown(
        """
        **E-WasteTrace Rwanda** provides audit monitoring, Phase V operational
        analytics and controlled record management.

        - Oracle triggers and privileges enforce policy; this dashboard is not a security boundary.
        - Audit filters use bind variables. Analytics are selected from fixed SQL statements.
        - CRUD is available only to a connected account with `EWT_EMPLOYEE_ROLE`.
        - Security pages require `EWT_AUDITOR_ROLE`; operations analytics also require
          `EWT_READONLY_ROLE` so the account can read the business tables.
        """
    )


def run_dashboard() -> None:
    st.set_page_config(page_title="E-WasteTrace Management Dashboard", layout="wide")
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(180deg, #f8fbff 0%, #f1f5fa 100%);
            color: #172b45;
        }
        .block-container { max-width: 1500px; padding-top: 1.8rem; padding-bottom: 3rem; }
        h1, h2, h3 { color: #14263d; letter-spacing: -0.025em; }
        [data-testid="stSidebar"] { background: #eaf0f7; border-right: 1px solid #d5deea; }
        [data-testid="stMetric"] {
            background: #ffffff; border: 1px solid #e1e8f0;
            border-radius: 16px; padding: 18px 20px;
            box-shadow: 0 4px 14px rgba(20, 38, 61, 0.06);
        }
        div[role="radiogroup"] {
            gap: 0.35rem; background: #ffffff; padding: 0.45rem;
            border: 1px solid #dfe7f0; border-radius: 14px;
        }
        [data-testid="stSegmentedControl"] {
            background: #ffffff; border: 1px solid #dfe7f0;
            border-radius: 14px; padding: 0.35rem;
        }
        [data-testid="stVegaLiteChart"] {
            background: #ffffff; border: 1px solid #e1e8f0;
            border-radius: 16px; padding: 8px;
        }
        .stButton > button, [data-testid="stFormSubmitButton"] > button {
            border-radius: 10px; font-weight: 600; transition: all 120ms ease-in-out;
        }
        .stButton > button[kind="primary"],
        [data-testid="stFormSubmitButton"] > button[kind="primary"] {
            background: #087f82; border-color: #087f82; color: #ffffff;
        }
        [data-testid="stDataFrame"] {
            border: 1px solid #e1e8f0; border-radius: 12px; overflow: hidden;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.title("E-WasteTrace Rwanda")
    st.caption(
        "Security monitoring · operational analytics · controlled data management"
    )

    page = st.segmented_control(
        "Pages",
        options=PAGES,
        default=PAGES[0],
        key="dashboard_page",
        width="stretch",
    )
    page = page or PAGES[0]
    st.divider()
    credentials = render_connection_sidebar()
    if credentials is None:
        if page == "About":
            render_about()
        else:
            st.info("Connect to the project Oracle database using the sidebar.")
        st.stop()

    flash_message = st.session_state.pop("crud_flash_message", None)
    if flash_message:
        st.success(flash_message)

    try:
        if page == "Overview":
            render_overview(credentials)
        elif page == "Audit analytics":
            render_audit_analytics(credentials)
        elif page == "Audit records":
            render_audit_records(credentials)
        elif page == "Operations analytics":
            render_operations_analytics(credentials)
        elif page == "Holidays":
            render_holidays(credentials)
        elif page == "CRUD management":
            render_crud_page(credentials)
        else:
            render_about()
    except oracledb.Error as exc:
        st.error(f"Oracle query failed: {exc}")
    except (RuntimeError, ValueError) as exc:
        st.error(str(exc))


if __name__ == "__main__":
    run_dashboard()
