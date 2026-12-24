# A08.6.4 — Consolidated Legacy Evidence Migration
Date: 2026-12-24
Branch: `audit/a08-4-consolidation-20261224`
Mode: Shadow migration only; production contracts and dashboard remain unchanged.

## Executive result
Three legacy evidence families have been migrated or registered in V2 without promoting unverified values to public KPIs.

| Evidence family | Legacy scope | V2 result | Admission |
|---|---:|---:|---|
| Messaging/platform report | 108 records | 43 draft indicators, 108 observations, 108 assessments, 3 claims | Research context only; one ambiguous indicator quarantined |
| CRA Statistical Quarterly 57 | 130 catalog rows | 130 draft metadata indicators; zero observations | HOLD pending page-image QA |
| FCP/UNSP fixed access ADSL sheet | 22 provider rows + reported total; 7 speed bands + overall totals | 24 draft indicators, 406 non-null observations, 406 assessments | Research context only; original workbook formulas not inspected |

## 1. Messaging/platform report — complete 108-record shadow migration
- All 108 source rows are retained verbatim in `legacy_records`.
- 43 provisional indicator definitions are registered; all remain `DRAFT`.
- 108 observation records and 108 individual assessments are generated.
- Three discrepancy clusters are explicitly tracked:
  1. 1,088 billion in report text versus 1,100 billion in headline. The four platform values sum to approximately 1,088.2 billion. The text value is arithmetically consistent; headline rounding is plausible but not proven.
  2. The 995.9-million item labelled as a penetration coefficient has an undefined unit/definition. It is quarantined; associated penetration-related labels remain non-comparable until the original report is inspected.
  3. Conditional news/analysis percentages have an unresolved denominator and are kept separate from overall content-format shares.
- No Persian source period was converted to Gregorian dates.
- The original structured JSON snapshot and 108-row crosswalk are retained.

Files:
- `data/legacy-intake/platform-report-complete.source.json`
- `data/migration-pilots/A08_6_4_platform_full_migration.json`
- `docs/audits/A08_6_4_PLATFORM_FULL_CROSSWALK.csv`

## 2. CRA57 — 130-indicator metadata registry
- All 130 catalog rows and the 130-row UI mapping matrix are preserved as raw sidecars.
- 130 canonical V2 indicator candidates are registered as `DRAFT`.
- No numeric observations are created. Legacy numeric values remain only in the preserved source sidecar.
- The source assessment is `HOLD`; allowed use is `NOT_FOR_USE` until visual QA, denominator, population, and method checks are completed.
- The existing UI mapping is preserved as lineage metadata, not treated as proof that the values are source-verified or correctly implemented.

Files:
- `data/legacy-intake/cra57-v917-official-catalog.source.json`
- `data/legacy-intake/cra57-indicator-to-ui-matrix.source.json`
- `data/migration-pilots/A08_6_4_cra57_metadata_registry.json`
- `docs/audits/A08_6_4_CRA57_130_INDICATOR_CROSSWALK.csv`

## 3. Fixed access — ADSL sheet pilot
- 22 provider rows and one reported aggregate row are retained.
- 24 indicator definitions cover seven service-speed bands, three subscriber classes, and three overall totals.
- 406 non-null values are represented as V2 observations; null cells remain missing and are not imputed as zero.
- Provider rows and the reported aggregate are separate; the aggregate must not be added to provider observations.
- The seven band totals reconcile to provider overall totals for 16 rows with complete band data.
- Six providers have all seven band cells null while their overall row values are zero. Those band values remain missing, not zero.
- Twenty further partial null cells remain explicit missingness.
- The sum of reported provider overall totals equals the reported aggregate: 1,750,431; difference 0. This arithmetic check does not verify formulas.

Original workbook access:
- A Library catalog entry for `Speed _ Fcp & Unsp _ 1405.06.xlsx` was found.
- Raw-byte materialization is not authorized in this context, so original workbook formulas, cell addresses, hidden rows, and calculation settings could not be inspected.
- The SHA256 string was copied from the legacy source manifest and has not been recomputed against original workbook bytes.
- The ADSL pilot therefore uses `TRANSCRIBED_UNVERIFIED`, not `SOURCE_VERIFIED`.

Files:
- `data/legacy-intake/command-access-normalized.source.json`
- `data/migration-pilots/A08_6_4_adsl_fixed_access_sheet.json`
- `docs/audits/A08_6_4_ADSL_FIXED_ACCESS_CROSSWALK.csv`

## 4. Validation and CI
- The shared public data-contract validators passed.
- The full platform migration test suite passed in CI: 57 tests.
- The first combined CRA57/ADSL run exposed a source hash enum mismatch (`SHA-256` versus canonical `SHA256`). The source metadata was corrected and the validation rerun.
- A further exact-snapshot preservation test was added to compare each V2 bundle against its archived legacy source file byte-for-JSON-record.
- Final CI run: **60 passed, 0 failed** (5 existing warnings). The exact-snapshot preservation tests and all V2 schema validations passed.
- Workflow: https://github.com/neisiani531-cyber/iran-internet-radar-v10/actions/runs/51606846333

## 5. Boundaries
This is not a production migration. No dashboard/API output, V1 data, or default-branch files were changed. No unverified values were promoted to public dashboard, official KPI, or decision-support status.

## 6. Next controlled work
1. Extend fixed-access migration to the remaining 11 speed sheets and 14 port sheets only after validating their column schemas, missingness, aggregate lineage, and source manifests.
2. Obtain an authorized raw-byte copy of the original speed and port workbooks; compare formulas, cell coordinates, hidden rows, and workbook totals against the normalized extracts.
3. Run CRA57 page-image QA by page and indicator group; migrate numeric observations only after denominator and method review.
4. Reconcile all 108 platform rows against the original report image/PDF and resolve the three discrepancy clusters.
5. Keep all indicator definitions in DRAFT until source-level acceptance gates are passed.
