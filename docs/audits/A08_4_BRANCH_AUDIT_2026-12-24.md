# A08.4 Branch Audit — 2026-12-24

## Scope and immutable baseline

A dedicated audit branch was created:
- Branch: `audit/a08-4-consolidation-20261224`
- Base branch: `integration/radar-v10-20261017`
- Base SHA: `4372295cbcc3f35576942ace54c92c41b6283730`
- Seven-domain candidate: `feat/seven-domain-command-20261027`
- Candidate SHA: `8042d74f8389a6665f277fa3b9d22e5744297d97`

No production deployment, merge, or changes to the integration branch were performed.

## Exact tree comparison

Recursive Git tree comparison at the two immutable SHAs:
- Integration tree: 179 entries
- Seven-domain tree: 232 entries
- Seven-domain-only blobs: 53
- Existing blobs with different content: 10
- Integration-only blobs: 0
- Four additional tree-object changes are directory nodes, not file-content changes.

This exact tree comparison is the authoritative porting inventory. A commit-range comparison is not equivalent here because the branches have diverged (the seven-domain ref is five commits ahead and 69 commits behind Integration in ancestry terms).

## Major candidate asset groups

The 53 candidate-only blobs include:
- Seven-domain command-center UI components and styles.
- Command access, infrastructure, statistics, domain-registry and workbook JSON datasets.
- Messaging/platform reporting and source-audit assets.
- Workbook import and normalization scripts.
- Domain registry QA, coverage and source audit documents.

The exact file list is recoverable from the Git tree at the candidate SHA and must be preserved in the migration ledger. No files have been copied to this branch yet.

## Ten changed existing files

The content-changed existing blobs are:
- `package.json`
- `scripts/visual-smoke.mjs`
- `src/AnalyticsChart.tsx`
- `src/CommandNavigation.tsx`
- `src/IranProvinceMap.tsx`
- `src/ModularDashboard.tsx`
- `src/PanelExpandButton.tsx`
- `src/TargetCommandCenter.tsx`
- `src/main.tsx`
- `vite.config.ts`

Each requires a three-way review against Integration and the intended behavior. Do not overwrite Integration versions wholesale.

## Blocking observations

### B1 — Public repository and unprotected branches
Repository visibility is public. The new audit branch reports `protected=false` and protection disabled. Do not place private research material, credentials, personal information or non-public operator workbooks in this repository. Branch creation itself copied no new files; it points to the existing public Integration tree.

### B2 — User-supplied workbook data in candidate branch
`src/command-workbooks.json` contains six workbook-derived datasets:
- 33 worksheets
- 52,468 non-empty cells
- Every workbook is explicitly labelled `USER_SUPPLIED_WORKBOOK_NOT_INDEPENDENTLY_VERIFIED`.

The data is committed in the public candidate branch. This does not establish that the workbook contents are approved for public release. Publication rights, confidentiality, data classification and row-level personal/operational sensitivity must be confirmed before porting or promoting these assets. Treat as BLOCKED pending authorization.

### B3 — Entrypoint mismatch / potential dead component
Candidate `src/main.tsx` imports `TargetCommandCenter` from `./NationalCommandCenter`, while the newly added `src/TargetCommandCenter.tsx` is a separate component. Its intended use is not established by this import. Verify route ownership, imports and browser behavior before treating the new component as the seven-domain command-center replacement.

### B4 — Data provenance remains qualified
Candidate `src/platform-report-complete.json` identifies its source as a user-supplied primary text with historical secondary transcription retained; its `primaryStatus` is `HTTP_403`. The 108 records must not be presented as independently reverified primary-source data until the original report is accessible and reconciled.

### B5 — Workbook build pipeline dependency
`scripts/import-command-workbooks.py` reads XLSX files from a sibling `upload` directory. The runtime build and reproducibility contract must explicitly define how those source files are supplied, hashed and retained. The committed JSON snapshot alone is not proof that the original workbook inputs are available or independently validated.

### B6 — Docker and dependency controls
Candidate Docker files use `npm install` and a hard-coded HTTP API address in the frontend image; the API requirements are ranges and the Docker API image has no explicit non-root user or healthcheck in the reviewed Dockerfile. These are release blockers for production hardening, not reasons to discard the feature work.

## Limited secret-pattern screening

Selected candidate files (including package metadata, entrypoint, command components, workbook JSON, platform JSON, import scripts and Dockerfiles) were scanned for common private-key, OpenAI-key, GitHub-token, AWS-key and credential-URL patterns; no matches were found in that selected subset. GitHub code-search queries for `ghp_`, `BEGIN PRIVATE KEY`, `password =` and `OPENAI_API_KEY` returned no exposed literal credential, with expected code references to the environment variable. This is NOT a complete repository or full-history secret scan and must not be described as one.

## Next actions

1. Obtain owner authorization for public release of the six workbook-derived datasets and all other candidate data.
2. Run full-history secret scanning and publication/privacy review.
3. Build a machine-readable 53+10 migration ledger with source SHA, target path, provenance, dependency graph, test IDs, disposition and reviewer.
4. Review the 10 changed files individually; resolve the entrypoint mismatch and preserve existing route behavior.
5. Port only authorized, reviewed packages in small commits; run G1/G2 acceptance tests on this branch after each package.
6. Keep the audit branch separate from Integration and production until all G0-G4 gates pass.

## Status

- Audit branch: created at exact Integration SHA.
- Exact candidate tree inventory: complete.
- Selected-file secret-pattern scan: no matches; incomplete scope.
- Workbook publication authorization: NOT CONFIRMED — BLOCKED.
- Full-history secret scan: NOT RUN.
- Porting: NOT STARTED.
- Build/tests on audit branch: NOT RUN.
- Merge/deployment: NOT PERFORMED.
