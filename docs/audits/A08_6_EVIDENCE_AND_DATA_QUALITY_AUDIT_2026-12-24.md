# A08.6 — Evidence, Data Quality and Admission Audit
Date: 2026-12-24
Candidate source: `feat/seven-domain-command-20261027`
Target: `audit/a08-4-consolidation-20261224`

## Scope and method
Read-only inspection of committed source assets, schemas, audit matrices, data snapshots and normalization scripts. Counts below are computed from the committed JSON unless explicitly labelled as a recorded QA claim. The original CRA57 publisher PDF was recovered from the legacy V9 HTML and seven pages were manually image-reviewed. Original source XLSX files, browser build and production deployment were not available for independent re-execution. Source values were not silently overwritten; confirmed corrections are recorded in a separate override register.

## Executive findings

### 1. CRA57 official indicator inventory: 130 candidates, zero admitted for decision use
The indicator-to-UI matrix contains 130 entries across eight groups (overview 16, fixed 18, services 16, reach 5, mobile 54, quality 8, citizen 3, other 10). All 130 remain candidates rather than admitted decision-grade observations. The recovered 28-page PDF has SHA-256 `3ca563e683de5aa30e55ae65b282dabca36d7d63fc63edbad83d6b304bfe0210`. All 18 physical pages cited by the inventory (3, 4, 5, 6, 10, 11, 12, 13, 14, 18, 19, 22, 23, 24, 25, 26, 27, 28), covering all 130 indicators, have now been manually image-reviewed. The text layer directly matched 102 values; visual review of the remaining 28 confirmed 27 and identified one transcription error. All 130 values now have page-image QA; definition, denominator, method and period admission remains outstanding. One confirmed transcription error is recorded: `CRA57-SAT-MHZ` is 32.01 MHz on page 19, not 320.01 MHz. Six page-27 legacy IDs named `ping3g`/`ping4g` are actually download-throughput measures in Mbps, not latency.

Only 24/130 have denominator_documented=true; 106/130 do not. All 130 have direct-row UI catalog coverage, but UI coverage is not evidence admission. Even the 72 visually reviewed rows remain blocked from decision-grade use until period, unit, denominator and method are reviewed. API-per-indicator verification is still not done.

### 2. Workbook snapshots: extensive but not independently verified
The committed `command-workbooks.json` contains six workbook snapshots, 33 sheets and 52,468 populated cells. Every workbook is explicitly labelled `USER_SUPPLIED_WORKBOOK_NOT_INDEPENDENTLY_VERIFIED`. The source XLSX files are not in the candidate repository tree; import scripts read a sibling `../upload/*.xlsx` folder. SHA-256 strings are recorded, but without the original bytes those hashes cannot be independently recomputed here. The data is useful and should be preserved, but its evidentiary status must remain explicit.

### 3. Access normalization: a previously unmeasured class of 234 fractional port values
The normalized access JSON reports 12 speed tables (373 company rows), 14 port tables (434 province rows), zero unmapped provinces, and 39 fractional speed cells held as issues. The 39 count is consistent with the speed validator's scope: it scans speed rows plus reported totals.

A separate scan of the committed normalized JSON found **234 non-integer numeric values in province rows plus 9 in reported national total rows, for 243 port values overall**. Of these, 240 occur in TD-LTE (231 provincial + 9 national-total cells) and 3 in WiFi Format. They appear in count/port fields, including active and legal subscriber categories. Example: TD_LTE / IranCell / آذربایجان غربی / row 6 / column N = 34732.98197032075. The earlier normalization QA scanned speed values but did not scan port values for fractional counts. A08.6.5 now retains all 243 values verbatim and quarantines them from use; no rounding or overwriting was performed. Original workbook formulas and metric definitions still need inspection.

The stored QA file claims 49,819 exact source cells were checked and all provincial totals reconciled, but the raw workbooks are absent here; this audit records that as a prior QA claim, not a test rerun in this step. The A08.6.5 shadow migration contains 86 rows where active exceeds installed (51 provider-level and 35 aggregate-layer pairs), affecting 172 observations marked CONFLICTED. A separate check found 2,945 complete active/person/legal triples with no mismatches in active = حقیقی + حقوقی; 2,335 further triples were incomplete and excluded from that check.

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
1. Preserve all original source values and extracted assets. Apply only traceable, source-backed corrections through the correction register; do not overwrite raw lineage.
2. Keep the 130 CRA57 rows visible only with explicit validation labels. All 130 indicators have page-image review; definition, denominator, method and period admission remains pending. Keep all 130 blocked from decision-grade use until definition, denominator and method review.
3. Keep all six workbook snapshots and hashes, but label their origin and verification status; move raw workbooks into controlled private evidence custody before claiming reproducibility.
4. Quarantine all 243 fractional port values (234 provincial + 9 national-total) from decision-grade aggregation pending source formula review.
5. Flag 86 port rows where active exceeds installed (51 provider-level and 35 aggregate-layer pairs), affecting 172 observations; retain as CONFLICTED pending original workbook review.
6. Reconcile all 2,945 complete active/person/legal triples; observed identity is active = حقیقی + حقوقی with no mismatches, while 2,335 triples contain at least one missing component.
7. Correct the page-19 satellite bandwidth transcription from 320.01 to 32.01 MHz through the canonical override workflow; retain the raw transcription in lineage.
8. Treat page-27 `ping3g`/`ping4g` IDs as legacy aliases for download throughput in Mbps; never classify them as latency.
9. Keep the 108 + 67 + 17 platform records as attributed reported evidence; retain the three conflict clusters unresolved.
10. Reconcile source admission and evidence metadata into one claim-level register with review date, expiry, allowed use and approval owner.
11. Extend the repeatable access normalization QA pipeline to inspect both speed and port data, with metric-aware rules for integer counts, decimals, ratios and weighted estimates.

## Open issue register
See `A08_6_DATA_QUALITY_ISSUES.csv` for machine-readable findings, severity, decision and required action.

## Acceptance status
A08.6 is a static evidence and data-quality audit. It is not a full scientific re-verification of all source PDFs/XLSX files, and it is not a browser/runtime test. Ten findings are tracked: nine remain OPEN and the page-19 satellite-bandwidth transcription issue is RESOLVED_IN_AUDIT_BRANCH. The correction passed CI; it remains isolated to the audit branch pending review/merge. The A08.6.5 shadow migration is schema-validated and CI-tested. The CRA57 correction/visual-QA regression suite passes (66 passed, 0 failed; 5 warnings). Source-level workbook verification remains open. The critical blockers are original workbook verification, the 243 fractional port values, the 172 conflicted active/installed observations, and completion of visual/definition QA for the 130 CRA57 indicators.
