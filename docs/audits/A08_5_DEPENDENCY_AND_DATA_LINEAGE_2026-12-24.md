# A08.5 — Import and Data Dependency Graph
Date: 2026-12-24
Candidate ref: `feat/seven-domain-command-20261027` @ `8042d74f8389a6665f277fa3b9d22e5744297d97`
Target audit branch: `audit/a08-4-consolidation-20261224`

## Key architectural correction

The earlier concern that `main.tsx` imports the wrong command-center module was overstated. The exact source shows:

- `main.tsx` imports `TargetCommandCenter` from `./NationalCommandCenter` (an import alias).
- `NationalCommandCenter.tsx` imports the actual `./TargetCommandCenter` component and uses it for the old/detail mode.

This is intentional composition/aliasing, not a missing import. It still deserves a naming cleanup because it obscures the overview/detail relationship, but it is not itself a confirmed runtime defect.

## Dependency graph findings

The accompanying CSV records 32 verified dependency edges. Major chains:

1. Main -> NationalCommandCenter -> TargetCommandCenter (legacy/detail) + CommandDataWall -> LegacyCatalogPanels.ts + LegacyDataBridge.
2. Main -> CommandAccessExplorer -> normalized access JSON + province GeoJSON.
3. MessagingPlatforms -> PlatformActivityReport / MordadPlatformReport -> static platform datasets.
4. PlatformReportExplorer and PlatformSourceAudit -> platform report complete/supplement JSON.
5. CommandWorkbookViews -> command-workbooks.json.
6. Offline packager -> public/data assets + legacy V9.17 HTML.

## Confirmed build and reproducibility issues

### 1. Workbook source custody is missing
Both `import-command-workbooks.py` and `normalize-command-access.py` expect a sibling `upload/` directory containing XLSX files. That directory is absent from the candidate Git tree. The committed JSON is labelled user-supplied/unverified. Rebuilds cannot be independently reproduced from this repository alone. Do not copy the workbooks into this public repo until their release authorization and sensitivity review are complete. Preferred solution: private evidence store with SHA-256 manifests and controlled build input.

### 2. Important validators are not in the build pipeline
`package.json` default build runs V9.17 extraction, migration verification, native legacy tests, province preparation, TypeScript and Vite. It does NOT run:
- `build-domain-registry.py`
- `import-command-workbooks.py`
- `normalize-command-access.py`
- `verify-command-coverage.cjs`
- `verify-normalized-access.py`

`build:offline` runs TypeScript, Vite and the offline packager, but also does not invoke those data validators. The 33-sheet / 52,468-cell assertion exists in a script but is not part of standard CI. Add explicit data-contract/registry validation to CI without silently rebuilding committed data.

### 3. Network-dependent geometry preparation
Default `npm run build` runs `prepare-iran-provinces.mjs`, which uses a local GeoJSON if present, otherwise downloads from a third-party GitHub repository. It validates 31 province IDs and coordinate bounds and notes ODbL attribution. This makes clean builds network-dependent unless a reviewed, hashed GeoJSON snapshot is supplied. For deterministic builds, vendor an approved snapshot with source URL, license, retrieval date and SHA-256, subject to repository publication policy.

### 4. Entry-point composition and naming
The entrypoint alias is valid, but `NationalCommandCenter` is the new overview while `TargetCommandCenter` is embedded as a previous/detail mode. Rename the alias or component props in a controlled refactor only after route parity tests. Do not rename during initial asset transfer.

### 5. Data-source caveat
The platform report dataset's own metadata records primary source HTTP 403 and retains historical secondary transcription. Preserve this status in every visualization/export; the 108 rows are not primary-source reverified.

## Porting decision

- UI modules and styles: candidate for selective port after route/import tests.
- JSON datasets: hold pending data owner, privacy and publication authorization.
- Scripts reading `../upload`: hold until private source custody and deterministic input manifest exist.
- QA scripts: port and wire into CI after checking their runtime dependencies.
- External GeoJSON: pin and hash; avoid unreviewed live download in release build.
- 10 shared-file changes: manual three-way merge; no wholesale overwrite.

## Acceptance checks

A08.5 is static analysis only. No TypeScript build, Playwright run, Python script, data rebuild or production test was executed. All acceptance tests remain NOT RUN. The dependency graph is evidence for planning, not proof of runtime success.
