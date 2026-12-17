# Dataset Card — E-WasteTrace Rwanda (Simulated Dataset)

## 1. Dataset name
E-WasteTrace Rwanda — Simulated Raw E-Waste Collection Records

## 2. Purpose
This dataset was created for academic practice in Phase II: Data Sourcing, Normalization and Logical Design. It supports the design of a database for recording discarded electronic devices and tracking their collection and recovery.

## 3. Source and provenance
- **Source:** Original synthetic dataset generated for this student project; it was not downloaded from REMA, ITU, Enviroserve or another external institution.
- **Source link:** Not applicable (synthetically generated).
- **External background references:** The REMA Rwanda e-waste study and the ITU Rwanda e-waste country information may be cited separately for background context, but they are not the source of these 500 records.
- **Licence:** Student-created academic sample dataset. No third-party dataset licence applies. Do not represent these records as official or observed Rwanda data.

## 4. File details
- **File:** `ewaste_rwanda_simulated_raw.csv`
- **Format:** CSV (comma-separated values), UTF-8
- **Records:** 500 data rows (excluding header)
- **Columns:** 20
- **File size:** 141,091 bytes
- **Date generated:** 2026-12-09
- **Date range in records:** 2025-01-01 to 2026-11-18
- **What one record represents:** One simulated discarded electronic device and its associated collection, receiving-centre and recovery information.

## 5. Fields
- `record_id`
- `device_id`
- `device_name`
- `category_name`
- `category_description`
- `brand`
- `model`
- `device_condition`
- `estimated_weight_kg`
- `collection_date`
- `collection_method`
- `collection_district`
- `collection_point`
- `center_name`
- `center_district`
- `center_type`
- `recommended_recovery_action`
- `recovery_status`
- `assessment_date`
- `completion_date`

## 6. Data quality profile (raw file; no cleaning performed)
- Total data rows: 500
- Duplicate full rows: 0
- Unique record IDs: 500
- Unique device IDs: 500
- Blank values by field:
  - `brand`: 17
  - `model`: 13
  - `completion_date`: 281

The blank values above are intentional in some optional fields (for example, brand/model not recorded, and completion date not yet available). They are reported rather than silently filled. This is a simulated dataset, so these quality counts describe the generated sample only, not the real e-waste situation in Rwanda.

## 7. Known limitations
- Records, collection points, device weights and recovery outcomes are simulated.
- The sample does not estimate actual national e-waste generation, collection or recycling rates.
- Names of collection centres and points are illustrative project examples and must be verified before any real deployment.
- No personal names, telephone numbers or national ID numbers are included.

## 8. Suggested use
Use this file as the immutable raw input for the normalization exercise. Keep it unchanged in `data/raw/`. Create derived tables or cleaned files separately; do not overwrite this source file.
