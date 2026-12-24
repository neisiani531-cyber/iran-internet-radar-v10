# A08.6.2 — Canonical Evidence Model and Admission Policy
Date: 2026-12-24
Branch: `audit/a08-4-consolidation-20261224`

## 1. Purpose
This is an additive contract proposal. Existing V1 schemas, records, APIs and dashboard payloads are not overwritten. V2 defines a common evidence chain for future ingestion and controlled migration.

## 2. Canonical entities
1. **Source** — the immutable origin and custody record for a document, dataset, API or user-supplied artifact.
2. **Observation** — one value or categorical result tied to an indicator, source, time, geography, population and exact extraction locator.
3. **Claim** — a scoped statement supported, contradicted or qualified by one or more observations.
4. **Assessment** — a dated, attributable review of a source, observation or claim, with explicit checks, decision and allowed uses.
5. **Indicator** — a separately governed definition: concept, unit, value kind, numerator/denominator, aggregation, directionality, periodicity and comparability rules. Indicator V2 contract is a follow-on task; existing indicator catalog remains authoritative until then.

## 3. Non-negotiable invariants
- Source identity is not evidence admission. Presence in the repository does not authorize public display.
- Raw values are immutable. Normalization, rounding, aggregation and unit conversion are separately versioned transformations.
- An observation must resolve to one source and an exact locator (page, table, sheet/cell, API query or dataset key).
- Missing, zero, suppressed, not applicable and unknown are distinct states. Never coerce missing to zero.
- Period, time basis, geography, population and denominator travel with the value.
- Provider rows, province aggregates and national totals are not independent observations. Derived and duplicate lineage must be explicit.
- A claim can have both supporting and contradicting evidence. Conflicts are retained, not averaged away.
- Research use, historical display, public dashboard and decision support are separate admission permissions.
- Every assessment has reviewer, timestamp, rationale, checks and (where needed) expiry/review date.
- Sensitive or licensed raw material remains in controlled custody; public repositories receive only approved metadata or derived extracts.

## 4. Admission ladder
| Decision | Meaning | Permitted use |
|---|---|---|
| ADMIT_RESEARCH | Traceable enough for attributed research with limitations | Research context |
| ADMIT_HISTORICAL_DISPLAY | Verified transcription and period, but not a current operational measure | Historical display |
| ADMIT_PUBLIC_DASHBOARD | Source, definition, scope, integrity and rights checks passed | Public dashboard |
| ADMIT_DECISION_SUPPORT | Reproducible, denominator/method/uncertainty fit for the stated decision | Decision support |
| HOLD | Missing critical evidence or unresolved conflict | No numeric publication |
| QUARANTINE | Integrity, semantic or privacy concern | No analytical use until cleared |
| REJECT | Invalid, irreproducible or inadmissible for the intended purpose | Not used |

Admission is purpose-specific. A source can be suitable for research context and simultaneously unsuitable for national KPI or decision support.

## 5. Confidence and independence
Do not collapse evidence quality into one opaque score. Keep separate check results for source identity, originality, integrity, transcription, definition, time/geography, denominator, method, reproducibility, independence, conflicts, rights/privacy and uncertainty.

Multiple rows copied from the same source, repeated aggregate columns, syndicated articles, or mirrors of one report count as one evidence lineage, not independent corroboration.

## 6. Migration policy
- Freeze V1 contracts and retain their exact historical behavior.
- Add V2 schemas under `packages/contracts/v2/`.
- Create crosswalks from legacy source IDs, evidence IDs, indicator IDs and observation rows; never mint a new canonical ID when a stable prior ID exists.
- Migrate in shadow mode: validate V2 records without changing production APIs or user-visible values.
- Reconcile counts and hashes; retain unmapped/ambiguous records in a migration exception register.
- Promote a domain only after source-level and observation-level acceptance tests pass.

## 7. Immediate application to current open findings
- CRA57: keep all 130 entries at pending visual/source verification; denominator and method remain explicit.
- Workbooks: preserve all 6 workbooks/33 sheets/52,468 extracted cells and existing hashes; raw workbook bytes are required for independent reproduction.
- Access tables: do not treat 234 raw non-integer encodings as 234 errors. Keep 77 TD-LTE provider-level cells and their aggregate lineage separate; investigate formulas. Three WIFI values are within floating-point distance of integers but require original workbook display/formula check.
- Messaging platforms: preserve 108 + 67 + 17 reported records with their distinct provenance and three unresolved conflict clusters.
- No existing values are rounded, merged, deleted or silently promoted by this contract.

## 8. Acceptance criteria for A08.6.2
- Four JSON Schemas are valid JSON and have unique IDs.
- Every schema has `additionalProperties=false` at record and nested object boundaries.
- Admission decisions are purpose-specific and cannot be inferred from source type alone.
- Observation requires source, exact locator, period/time basis, geography and denominator status.
- Claims support contradictory evidence and preserve scope.
- Assessment stores checks, decision, reviewer and timestamp.
- V1 files remain byte-for-byte unchanged.
- No production API or dashboard behavior changes in this phase.

## 9. Status
Contract design and additive schema authoring only. Runtime validation, sample-record validation, migration, API integration and browser tests are not yet executed.