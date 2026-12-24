# A08.6.7 — Legacy Research Repository and V10 Reconciliation
Date: 2026-12-24
Target branch: `audit/a08-4-consolidation-20261224`

## Finding
The legacy research repository is still accessible as a private GitHub repository: [`neisiani53-create/iran-internet-research`](https://github.com/neisiani53-create/iran-internet-research). It is not merely an old HTML export. Its `main` branch contains 224 tracked files and its latest observed commit is `3a3458742f6b58fc2a9c376001b7c2a1aac44886`.

The V10 product repository is separate. Its audit branch contained 293 tracked files at the audited commit `4f35f9ac06f01e874a383bce7b98df92109f4034`; its default branch contained 96 files at the time of inspection.

## Path-level reconciliation

| Measure | Legacy research repository | V10 audit branch |
|---|---:|---:|
| Tracked files | 224 | 293 |
| Paths shared | multicolumn{2}{c}{2} |
| Legacy-only paths | 222 | — |
| V10-only paths | — | 291 |

The two shared paths are `.github/workflows/radar-v10-build.yml` and `README.md`. This is a path-level comparison, not a byte-for-byte comparison of every corresponding file.

## Legacy research registers
The legacy repository currently contains:
- 16 source-register rows
- 22 evidence-register rows
- 3 claim-register rows
- 8 conflict-register rows
- 20 dossier folders, with 0/20 marked finally accepted in the legacy research status

The low row counts in the central registers do not mean the underlying research is absent. The repository has 224 files across project control, source/evidence library, 20 research cases, data contracts, analysis/synthesis and dashboard/release assets. The original handover explicitly warns that central registers and dossier README status can lag substantive research.

## Additional archived assets
The 388-record information inventory consists of 164 source/catalog records and 224 snapshots of legacy repository files. Its catalog classes include 44 publisher/directory records, 38 external/discovery records, 60 document records, 16 source records and 6 framework records. Ten standalone tables sit outside the 388 detail records and are retained in the source HTML.

The final data-audit archive contains 98 structured records: 51 numeric candidates, 33 metric candidates, 8 claim candidates and 6 source-audit records. Most are explicitly held for missing raw data, denominator, method, sample, comparability or reproducibility. They must not be promoted merely because they appear in the archive.

The recovered CRA57 PDF is separately registered with its SHA-256 and source lineage in the A08.6.6 correction register.

## Decision
Do not bulk-copy 222 files or overwrite either repository. Preserve the legacy research repository and its commit history as the source of truth for prior research. Use V10 as the product implementation repository. The next integration work is a non-destructive crosswalk:
1. Map every legacy source, evidence, claim and conflict ID to a V10 record or an explicit `NOT_MIGRATED` state.
2. Compare the 224 legacy file paths and their latest contents against the archive inventory, identifying missing or changed files.
3. Prioritize import of the 16/22/3/8 registers and high-value source/measurement assets, preserving original IDs, statuses, conflicts and provenance.
4. Keep research-only, unverified and held claims out of decision-grade APIs and dashboard views.
5. Maintain two-way links from every migrated V10 object to its exact legacy repository path and commit.

No legacy repository file was modified in this audit.
