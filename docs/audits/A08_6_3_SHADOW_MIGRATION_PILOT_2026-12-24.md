# A08.6.3 — First Shadow Migration Pilot
Date: 2026-12-24
Branch: `audit/a08-4-consolidation-20261224`
Mode: `SHADOW_PILOT_NOT_PRODUCTION`

## Objective
Test the V2 evidence model against real legacy records without changing production APIs, dashboard output, legacy JSON, or existing V1 contracts.

## Pilot scope
Selected the first two Rubika records from `src/platform-report-complete.json`:
- `NCC1405H1-001`: reported content volume, 227.7 million.
- `NCC1405H1-002`: reported active channels/pages, 512.9 thousand.

The records are attributed to user-provided primary text associated with the six-month 1405 report. The original source image/PDF was not available in this audit context; prior retrieval status was HTTP 403. They are therefore represented as `SOURCE_REPORTED`, not independently verified official statistics.

## V2 records created
- 1 source record.
- 2 draft indicator definitions.
- 2 observation records.
- 1 attributed claim.
- 1 observation assessment.

The records are stored in `data/migration-pilots/A08_6_3_platform_evidence_pilot.json`. A populated crosswalk is stored in `docs/audits/A08_6_3_PLATFORM_PILOT_CROSSWALK.csv`.

## Important design correction: Persian calendar preservation
The first test fixture exposed a contract issue: requiring Gregorian start/end dates would force the migration process to invent conversions for source-native Persian reporting periods when only the label is known. The V2 observation and claim contracts were amended to preserve the original `period_label`, with ISO dates nullable. No Gregorian dates are inferred in this pilot.

## Validation and CI
A JSON Schema validation test was added using `jsonschema` and the existing API test workflow.
- Initial CI run: 1 new test failed because optional page/sheet/cell locators were serialized as null although the schema defines them as optional strings/integers. This was corrected by omitting unavailable fields rather than fabricating values.
- Re-run: **55 tests passed, 0 failed** (5 existing warnings).
- Workflow run: https://github.com/neisiani531-cyber/iran-internet-radar-v10/actions/runs/51605058491

## Admission decision
The two observations are admitted for `RESEARCH_CONTEXT` only. They are not admitted for public dashboard, national KPI, comparison across platforms, or decision support. The assessment records partial source identity/transcription checks and leaves originality, methodology, independence and conflicts unverified.

## What this pilot proves
- V2 can represent a reported platform value while preserving source attribution and limitations.
- Source-native Persian reporting periods can be retained without inventing Gregorian dates.
- Claims can explicitly state that a value was reported, not independently verified.
- CI can validate the sample records against all five record schemas used in this pilot.
- The V1 observation contract remains unchanged; migration is additive and shadow-only.

## What this pilot does not prove
- It does not validate all 108 platform records.
- It does not resolve the 3 known platform discrepancy clusters.
- It does not admit any CRA57 indicator or establish its denominator.
- It does not inspect the original report image/PDF or raw workbook files.
- It does not migrate production data, alter dashboard/API behavior, or prove the full historical inventory has been preserved.

## Next acceptance gate
Expand the same method to the full 108 platform records, retaining record-level source status and conflicts. In parallel, create metadata-only indicator candidates for the 130 CRA57 rows; do not create numeric observations until page-image transcription and denominator/method review are complete. Then pilot one fixed-access workbook sheet with original XLSX formulas available and explicit provider/aggregate lineage.
