# Phase V Test Results

**Name:** Isimbi queen  
**Student ID:** 20252SEN155  
**Group:** I Monday evening  
**Project:** E-WasteTrace Rwanda  
**PDB:** I_20252SEN155_ISI_EWASTE_DB

Executed through SQLcl connected to `ISIMBI_ADMIN` in PDB `I_20252SEN155_ISI_EWASTE_DB` (Oracle 19.3.0.0.0, NLS language AMERICAN, AUTOCOMMIT OFF). The test script inserts temporary fixture rows and rolls them back.

| Test | Input / boundary | Expected | Actual | Pass |
|---|---|---|---|---|
| Register collection | Valid customer, user and location | Collection ID created | Collection ID created | PASS |
| Add item | Valid collection, category, quantity 2, weight 12.5 | Item ID created | Item ID created | PASS |
| Update collection status | Valid PENDING to COLLECTED | Status COLLECTED | COLLECTED | PASS |
| Schedule transport | Valid collection, transporter, facility and user | Transport ID created | Transport ID created | PASS |
| Record recycling | Valid item/facility/user and positive weight | Recycling ID created | Recycling ID created | PASS |
| Item weight | Existing test item | 12.5 | 12.5 | PASS |
| Collection count | Test customer after registration | At least 1 | At least 1 | PASS |
| Pending days | Collected collection | 0 | 0 | PASS |
| Item status | Test item with recycling record | RECYCLED | RECYCLED | PASS |
| Quantity boundary | Quantity 1 | VALID | VALID | PASS |
| Bulk old pending | Threshold 0 | Procedure executes | Executed | PASS |
| Invalid quantity | Quantity 0 | ORA-20001 | ORA-20001 | PASS |
| Invalid status | Status LOST | ORA-20002 | ORA-20002 | PASS |
| Invalid weight | Recovered weight -1 | ORA-20003 | ORA-20003 | PASS |
| Transaction rollback | Collection insert succeeds, item insert fails | Collection count unchanged after rollback | 1 before, 1 after | PASS |

**Summary:** 16 checks emitted by the test script; all reported `PASS=YES`. All 13 Phase V package/procedure/function objects are `VALID`, and `USER_ERRORS` returned no rows.

All five analytics scripts executed successfully. They returned no rows because the pre-existing business tables are empty. The transaction test left `COLLECTIONS`, `E_WASTE_ITEMS`, `TRANSPORT_RECORDS`, `RECYCLING_RECORDS` and `DISPOSAL_RECORDS` at zero rows after rollback.

Screenshots showing the PDB name still need to be captured in SQL Developer and saved under `screenshots/`.
