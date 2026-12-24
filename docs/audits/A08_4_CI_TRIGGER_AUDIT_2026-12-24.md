# A08.4 CI Trigger Audit — 2026-12-24

## Observed workflow behavior

Two workflows were inspected at candidate SHA `8042d74f8389a6665f277fa3b9d22e5744297d97`.

### `.github/workflows/frontend-build.yml`
- Push trigger is restricted to `integration/radar-v10-20261017`.
- Pull-request trigger is path-filtered and includes `src/**`, `public/**`, `packages/contracts/**`, `scripts/**`, package manifests, TypeScript/Vite config and the workflow itself.
- Performs `npm ci`, `npm run build`, offline artifact checks, then Playwright Chromium visual smoke.

### `.github/workflows/browser-visual.yml`
- Push trigger is restricted to Integration and path-filtered.
- Has `workflow_dispatch`.
- No pull-request trigger is defined.
- Performs build and Playwright screenshot smoke.

## Observed result

The GitHub Actions runs endpoint for `audit/a08-4-consolidation-20261224` returned zero runs at the time checked. This is consistent with the workflow trigger definitions: a push to the audit branch does not trigger either workflow automatically.

## Required CI correction before migration acceptance

1. Add pull-request triggers to the browser visual workflow, or add a dedicated audit-branch workflow.
2. Ensure the frontend workflow's pull-request path filters include every relevant build input, including Docker files and API source/tests where applicable.
3. Define a branch protection/ruleset policy requiring build, API tests, data-contract checks and browser smoke before merge.
4. Trigger and inspect an actual run on the audit branch or a PR; a workflow file existing in Git is not evidence that tests passed.

Status: CI configuration gap confirmed. No test run or build result is claimed.
