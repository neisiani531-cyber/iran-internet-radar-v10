# A08.6.5 — Fixed-Access Speed and Port Migration
Date: 2026-12-24
Branch: `audit/a08-4-consolidation-20261224`
Mode: Shadow migration only. No production API, public dashboard, or default-branch data was changed.

## Executive result
The legacy fixed-access extract contains 12 speed sheets and 14 provincial port sheets. All non-null numeric cells, including explicit zeros and reported national totals, have been migrated into V2 observation records. Null cells remain missing.

| Family | Sheets | Indicators | Observations | Missing cells | Quarantined |
|---|---:|---:|---:|---:|---:|
| Speed distribution | 12 | 288 | 7,424 | 1,816 | 39 |
| Provincial port/capacity | 14 | 1,309 | 33,252 | 8,636 | 243 |
| **Total** | **26** | **1,597** | **40,676** | **10,452** | **282** |

The 40,676 observations preserve all non-null source values. The 30,518 explicit zero values remain numeric zeros; no null-to-zero imputation was performed.

## 1. Speed distribution
- All 12 sheets are migrated independently; duplicate service sheets from different workbooks are not merged.
- Each sheet has 24 draft indicators: seven service-speed bands × three subscriber classes (natural persons, legal persons, total), plus three overall totals.
- The 373 provider/entity rows and 12 reported total rows are retained.
- 39 fractional values in subscriber-count columns are quarantined without rounding: 12 in the FCP/UNSP TD-LTE sheet and 27 in the second workbook's WiFi sheet.
- Speed bands describe reported service tiers, not measured end-user speed.
- 1,816 null cells remain missing. Zero values are retained as explicit zero.

Migration files:
- `data/migration-pilots/A08_6_5_speed_speed-0.json` through `speed-11.json`
- Matching `docs/audits/A08_6_5_SPEED_SPEED-*_CROSSWALK.csv` files.

## 2. Provincial port/capacity tables
- All 14 sheets are migrated, with 1,309 source-native column indicators and 33,252 non-null observations.
- 434 province rows and 14 reported national total rows are retained.
- Provider columns, provincial aggregate columns, FCP/UNSP subtotals, and other aggregate layers remain separate. No automatic summation or roll-up is allowed.
- 8,636 null cells remain missing; zeros remain explicit.
- The source includes multiple overlapping layers. A total row is not added to provincial values; provider-level columns are not added to aggregate columns.
- Column shards are used to keep each migration artifact independently reviewable. The 36 JSON shards cover all 1,309 columns exactly once; each has a corresponding cell-level CSV crosswalk.
- 243 non-integer values in count/port fields are quarantined: 240 in the TD-LTE port sheet and 3 in WiFi Format. The three WiFi values are within floating-point tolerance of integers (1622, 28, 1650), but are preserved exactly as extracted and not rounded pending original workbook inspection.\n- A separate internal-consistency check found 86 rows where reported active ports exceed reported installed ports (51 provider-level and 35 aggregate-layer cases). The 172 paired observations are marked `CONFLICTED`, not corrected or dropped.\n- Where both active, natural-person, and legal-person values are present, all 2,945 complete triples satisfy active = natural + legal; 2,335 triples have at least one missing component and are excluded from this arithmetic check.\n- A final geography audit replaced non-unique fallback codes for Persian provider names with stable source-sheet/row identifiers. Provider names remain preserved verbatim.

Migration files:
- `data/migration-pilots/A08_6_5_port_*.json`
- Matching `docs/audits/A08_6_5_PORT_*.csv`

## 3. Evidence and quality controls
- Source SHA256 strings are carried over from the legacy source manifest; they have not been recomputed against original workbook bytes.
- The original XLSX files were identified in the project Library, but raw-byte materialization was not authorized in this context. Workbook formulas, hidden rows, display precision, merged cells, and cell-level provenance remain unverified.
- Each observation includes a source locator to the normalized JSON sheet/row/value index and a source worksheet cell reference.
- Each source is assessed as `ADMIT_RESEARCH` only. Indicators remain `DRAFT`.
- Normal observations are `TRANSCRIBED_UNVERIFIED` with `RESEARCH_CONTEXT` only.
- Fractional count observations are `QUARANTINED` with `NOT_FOR_USE`.
- No date conversion or cross-file harmonization was performed.

## 4. Validation
The new CI tests:
1. Reconcile all 12 speed sheets against the archived legacy source snapshot, including exact values and indicator mapping.
2. Reconcile all 14 port sheets against the archived source snapshot, verifying every column is represented exactly once and every non-null value is preserved.
3. Validate all 48 migration bundles against the V2 JSON Schemas.
4. Verify that 39 speed and 243 port fractional values are quarantined.
5. Verify the migration remains shadow-only.

Final CI after the geography-ID and port-consistency controls: **63 passed, 0 failed** (5 existing warnings). All 48 fixed-access migration bundles passed V2 schema validation and source-value reconciliation tests. Workflow: https://github.com/neisiani531-cyber/iran-internet-radar-v10/actions/runs/51610965288

## 5. Boundaries and next work
This is not a production migration. No dashboard/API output, V1 data, or default-branch files were changed.

Next controlled tasks:
1. Obtain authorized raw-byte copies of the four original workbooks and recompute SHA256 values.
2. Compare the 12 speed and 14 port sheets cell-by-cell against the original workbooks, including formulas, headers, number formats, hidden rows, and aggregate formulas.
3. Resolve the 282 quarantined fractional values, especially the 240 TD-LTE port values.
4. Review the semantics of port columns labelled `کل منصوبه`, `کل دایری`, `حقیقی`, `حقوقی`, `خانگی`, and `تجاری` against original workbook headers and notes.
5. Reconcile aggregate columns and provincial totals without double-counting.
6. Keep all 1,597 indicators in DRAFT until source-level review is complete.
