# E-WasteTrace Management Dashboard

This Streamlit app connects to Oracle for Phase VI audit monitoring, Phase V operational analytics, registered holidays and guarded business-record management. It contains no sample/demo-data fallback.

Pages are available in the horizontal navigation bar at the top of the app.

## Tools

- Python 3.14.2 (local authoring environment)
- Streamlit 1.68.0
- `python-oracledb` 3.4.2 Thin mode (no Oracle client required)
- Presentation/diagram tools: `python-pptx` 1.0.2 and Pillow 12.3.0
- Oracle Database 19c / PDB `I_20252SEN155_ISI_EWASTE_DB`

The installed versions above were verified locally with:

```powershell
python -m pip show streamlit oracledb
```

Record those versions in the final submission after installing and testing.

## Database access

Use a dedicated authenticated account rather than the schema owner. To use all features, have the DBA grant `CREATE SESSION`, `EWT_AUDITOR_ROLE`, `EWT_READONLY_ROLE` and `EWT_EMPLOYEE_ROLE` to that account. The security pages require `EWT_AUDITOR_ROLE`; **Operations analytics** requires `EWT_READONLY_ROLE`; and **CRUD management** requires `EWT_EMPLOYEE_ROLE`. Assign only the roles the account needs.

Example grants for a dedicated application account (run as a DBA after Phase VI roles exist):

```sql
GRANT CREATE SESSION TO ewastetrace_app;
GRANT ewt_auditor_role TO ewastetrace_app;
GRANT ewt_readonly_role TO ewastetrace_app;
GRANT ewt_employee_role TO ewastetrace_app;
```

Start the app from the project root and enter the auditor account, password and DSN in the sidebar:

```powershell
py -m pip install -r .\innovation\requirements.txt
py -m streamlit run .\innovation\app.py
```

The DSN defaults to `localhost:1522/I_20252SEN155_ISI_EWASTE_DB`; change it in the sidebar if your listener uses another host, port or service name. The app tests the login with `SELECT 1 FROM dual` before loading data. Optionally, set `DB_USER`, `DB_PASSWORD` and `DB_DSN` locally to prefill the form. The password field is masked. Credentials remain in the active Streamlit session only and are cleared when you select **Disconnect**; they are not written to files. Never commit `.env`, `secrets.toml`, a wallet or a password.

## What it shows

- **Overview:** recent attempt totals, denial rate and latest audit events.
- **Audit analytics:** allowed/denied trends, denials by table and operation summaries.
- **Audit records:** filterable, recent audit rows with actor, database user, operation, result and policy date.
- **Operations analytics:** Phase V facility/customer rankings, monthly recovery comparisons, running collection totals and item-weight comparisons.
- **Holidays:** registered dates that drive the Phase VI policy.
- **CRUD management:** browse up to 500 rows or find any row by primary key, then create, update or delete records in any of the ten business tables.
- **About:** security and access notes.

Analytics and filters use bind variables. CRUD table choices are allow-listed, column identifiers come from Oracle metadata and are validated, and every entered value is bound. Inserts and updates commit only after Oracle accepts the statement; failed operations are rolled back. Deletes require an explicit confirmation checkbox. The app also checks for `EWT_EMPLOYEE_ROLE` before enabling CRUD. `PASSWORD_HASH` is redacted in browse results; account creation and hash changes accept a precomputed hash, not plaintext passwords. Oracle constraints, grants and Phase VI weekday/holiday triggers remain active; a denied trigger error is shown to the user.

## Live-demo checklist

1. Start the app, enter a dedicated auditor account in the sidebar and show the PDB DSN without exposing the password.
2. Show an existing `DENIED` record in the audit table.
3. Trigger a weekday DML attempt in SQL Developer and refresh the dashboard.
4. Show the new denial with the database username and operation.
5. On a permitted date, test CRUD with clearly identified test rows; show a blocked weekday/holiday attempt and confirm its audit row.
6. Confirm a delete only for a disposable test row and show that foreign-key constraints prevent unsafe parent deletion.

## Evidence

Save screenshots of the connected dashboard, analytics and test CRUD results under `innovation/screenshots/`. The current workspace has no such live screenshots yet; a working Oracle connection and matching test evidence are still required.
