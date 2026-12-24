# A08.6 — Evidence, Data Quality and Admission Audit
Date: 2026-12-24
Candidate source: `feat/seven-domain-command-20261027`
Target: `audit/a08-4-consolidation-20261224`

## Scope and method
Read-only inspection of committed source assets, schemas, audit matrices, data snapshots and normalization scripts. Counts below are computed from the committed JSON unless explicitly labelled as a recorded QA claim. No source XLSX, original publisher PDF image, browser build or production deployment was available for independent re-execution in this audit step. No source data was modified.

## Executive findings

### 1. CRA57 official indicator inventory: 130 candidates, zero admitted for decision use
The indicator-to-UI matrix contains 130 entries across eight groups (overview 16, fixed 18, services 16, reach 5, mobile 54, quality 8, citizen 3, other 10). All 130 are marked:
- `source_status=OFFICIAL_PDF`
- `source_admission=SOURCE_TRANSCRIPTION_PENDING_VISUAL_QA`
- `visual_qa=pending`
- `decision_use=not_approved_pending_visual_qa`

Only 24/130 have denominator_documented=true; 106/130 do not. All 130 have direct-row UI catalog coverage, but UI coverage is not evidence admission. None should be represented as fully validated decision-grade observations until source page image, exact transcription, period, unit, denominator and method are reviewed. The matrix itself says API-per-indicator verification is not done.

### 2. Workbook snapshots: extensive but not independently verified
The committed `command-workbooks.json` contains six workbook snapshots, 33 sheets and 52,468 populated cells. Every workbook is explicitly labelled `USER_SUPPLIED_WORKBOOK_NOT_INDEPENDENTLY_VERIFIED`. The source XLSX files are not in the candidate repository tree; import scripts read a sibling `../upload/*.xlsx` folder. SHA-256 strings are recorded, but without the original bytes those hashes cannot be independently recomputed here. The data is useful and should be preserved, but its evidentiary status must remain explicit.

### 3. Access normalization: a previously unmeasured class of 234 fractional port values
The normalized access JSON reports 12 speed tables (373 company rows), 14 port tables (434 province rows), zero unmapped provinces, and 39 fractional speed cells held as issues. The 39 count is consistent with the speed validator's scope: it scans speed rows plus reported totals.

A separate scan of the committed normalized JSON found **234 non-integer numeric values in province rows plus 9 in reported national total rows, for 243 port values overall**. Of these, 240 occur in TD-LTE (231 provincial + 9 national-total cells) and 3 in WiFi Format. They appear in count/port fields, including active and legal subscriber categories. Example: TD_LTE / IranCell / آذربایجان غربی / row 6 / column N = 34732.98197032075. The earlier normalization QA scanned speed values but did not scan port values for fractional counts. A08.6.5 now retains all 243 values verbatim and quarantines them from use; no rounding or overwriting was performed. Original workbook formulas and metric definitions still need inspection.

The stored QA file claims 49,819 exact source cells were checked and all provincial totals reconciled, but the raw workbooks are absent here; this audit records that as a prior QA claim, not a test rerun in this step.

### 4. Platform evidence: preserve the reported data, do not overstate verification
- Six-month platform dataset: 108 records, all `MATCHED_USER_PROVIDED_PRIMARY_TEXT_PENDING_IMAGE`; primary source retrieval status HTTP 403.
- Mordad dataset: 67 records, all `USER_PROVIDED_PRIMARY_TEXT_NOT_WEB_VERIFIED`; sample size and deduplication method are null, and images were not supplied.
- Supplement: 17 records, all `CONFERENCE_REPORT_PENDING_PRIMARY`.
- Three explicit discrepancy clusters remain open: Bale active channels/pages (216.2 thousand channels vs 26 thousand pages), Rubika political/security share (about 52% vs near 53%), and Soroush Plus average views per content (605 vs 65 in two reports). The dataset itself does not establish a definitive correction.

These records remain valuable as reported evidence and leads. They are not yet independently verified primary measurements.

### 5. Source admission and evidence metadata
The public source-admission register has 19 source families and is dated 2026-10-15. It contains materially different states, including REVIEW_ONLY, HOLD_NUMERIC and HOLD_NATIONAL_KPI. The evidence metadata contains 22 observations and zero entries marked `official_dashboard_approved=true`. No source's mere presence in a repository should be treated as blanket publication or dashboard approval.

### 6. Canonical record model
`command-statistics.json` has 769 records across 11 sections and no duplicate `section::row_id` keys. It explicitly warns that row count is not unique indicator count and that some observations overlap across sections. A scan found 317 rows without `raw.status`; these may be legacy evidence records rather than malformed official data, so they require section-specific status semantics rather than a blanket error. Cross-source canonical observation identity is still needed before aggregate KPI calculations.

## Decisions for A08.6
1. No source numbers were changed, rounded, merged or deleted.
2. Keep the 130 CRA57 rows visible only with explicit pending-validation labels; do not call them admitted or decision-grade.
3. Keep all six workbook snapshots and hashes, but label their origin and verification status; move raw workbooks into controlled private evidence custody before claiming reproducibility.
4. Quarantine all 243 fractional port values (234 provincial + 9 national-total) from decision-grade aggregation pending source formula review.\n5. Flag 86 port rows where active exceeds installed (51 provider-level and 35 aggregate-layer pairs), affecting 172 observations; retain as CONFLICTED pending original workbook review.\n6. Reconcile all 2,945 complete active/person/legal triples; observed identity is active = حقیقی + حقوقی with no mismatches, while 2,335 triples contain at least one missing component.
7. Keep the 108 + 67 + 17 platform records as attributed reported evidence; retain the three conflict clusters unresolved.
8. Reconcile source admission and evidence metadata into one claim-level register with review date, expiry, allowed use and approval owner.
9. Extend the repeatable access normalization QA pipeline to inspect both speed and port data, with metric-aware rules for integer counts, decimals, ratios and weighted estimates.

## Open issue register
See `A08_6_DATA_QUALITY_ISSUES.csv` for machine-readable findings, severity, decision and required action.

## Acceptance status
A08.6 is a static evidence and data-quality audit. It is not a full scientific re-verification of all source PDFs/XLSX files, and it is not a browser/runtime test. All eight findings remain OPEN. The A08.6.5 shadow migration is schema-validated and CI-tested, but source-level workbook verification remains open. The immediate critical blocker is the unexplained 234 fractional port values and the lack of visual QA/admission for the 130 CRA57 indicators.
