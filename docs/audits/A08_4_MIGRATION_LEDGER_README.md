# A08.4 Migration Ledger — 2026-12-24

Baseline: Integration `4372295cbcc3f35576942ace54c92c41b6283730`
Candidate: Seven-domain `8042d74f8389a6665f277fa3b9d22e5744297d97`
Target: `audit/a08-4-consolidation-20261224`

This ledger contains exactly 63 blob-level changes: 53 additions and 10 modified existing files. Blob SHAs are recorded for reproducibility. Directory-tree SHA changes are intentionally excluded.

## Disposition policy

- `HOLD_NO_PORT`: no transfer until provenance, privacy, dependency and acceptance checks pass.
- `REVIEW_THREE_WAY_NO_OVERWRITE`: compare candidate and Integration versions; preserve both behavior sets where compatible.
- `BLOCKED_OWNER_RELEASE_AUTHORIZATION`: workbook-derived data is not approved for public redistribution.
- `BLOCKED_PRIMARY_SOURCE_RECONCILIATION`: claims remain qualified until the primary source is recovered and reconciled.

## Acceptance test groups

- DATA-01: schema, record identity, source mapping, unit/period integrity, registry coverage and deterministic rebuild.
- DATA-02: source provenance, primary/secondary reconciliation, completeness and uncertainty labels.
- DATA-03: workbook source custody, SHA-256 reproducibility, sheet/cell counts, sensitive-field review and import reproducibility.
- UI-01: navigation, route ownership, all domains, browser console and legacy route regression.
- UI-02: charts, map, filters, selected detail, responsive and accessibility checks.
- UI-03: messaging/platform report navigation, data provenance labels and filters.
- UI-04: visual smoke, expand/collapse, viewport and interaction regression.
- BUILD-01: clean install, TypeScript, Vite build, dependency lock integrity.
- BUILD-02: offline package output and self-contained asset resolution.

## Important limits

The dependency and purpose fields are preliminary classifications based on paths and the inspected entrypoint/package files. They are not a substitute for static import-graph analysis or code review. No asset in this ledger is approved for porting yet. All acceptance tests remain NOT RUN.

Full row-level ledger: `A08_4_MIGRATION_LEDGER.csv`.
