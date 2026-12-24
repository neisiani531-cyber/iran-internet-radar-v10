# A08.6.6 — Recovery of CRA57 Original PDF and First Visual QA
Date: 2026-12-24
Branch: `audit/a08-4-consolidation-20261224`
Mode: Audit branch only; no production deployment or default-branch mutation.

## Primary-source recovery
The original 28-page CRA57 Spring 1405 PDF was recovered from the embedded `data:application/pdf;base64` payload in the legacy `iran_internet_radar_v9.html` asset. The PDF bytes were decoded without transformation.

- Publisher: Communications Regulatory Authority of Iran (CRA)
- Report: Statistical Indicators of Communications and Information Technology, Spring 1405, No. 57
- PDF page count: 28
- File size: 2,518,778 bytes
- SHA-256: `3ca563e683de5aa30e55ae65b282dabca36d7d63fc63edbad83d6b304bfe0210`
- PDF metadata creation time: 2026-08-23 11:18:21 UTC
- Legacy container: `iran_internet_radar_v9.html`
- Recovered source file is retained in the current project Library/runtime evidence area; it has not yet been added as a binary Git object.

## First visual review
Rendered and manually inspected all 18 physical pages cited by the 130-indicator inventory: 3, 4, 5, 6, 10, 11, 12, 13, 14, 18, 19, 22, 23, 24, 25, 26, 27 and 28. This covers all 130 indicator rows. The text layer yielded exact numeric-token matches for 102/130 values. The remaining 28 values were visually checked on page images; 27 match the PDF and one is the confirmed satellite-bandwidth transcription error. Thus 129/130 source values agree with the extracted inventory; one correction is required. This completes value-level page-image QA for the full 130-row inventory, but not denominator/method/definition admission.

## Confirmed transcription correction
On physical page 19, the table reports satellite bandwidth consumption as **32.01 MHz** (Persian digits: ۳۲/۰۱). The existing extracted inventory records **320.01 MHz**. This is a confirmed decimal-place transcription error. Preserve the old value in the raw lineage, but use 32.01 in any corrected canonical row after a traceable correction is applied.

## Confirmed semantic correction
Physical page 27 is headed “سرعت انتقال داده مشترکین در نسل سوم/چهارم (Mbps)” and reports download/data-transfer throughput. Six existing identifiers use the legacy `ping3g` / `ping4g` names despite the values being Mbps throughput. They are not ping or RTT measurements. Keep the legacy IDs as aliases only; canonical semantics must be `download_throughput_3g` and `download_throughput_4g`. Physical page 14 separately reports RTT and Jitter in milliseconds.

## What remains unapproved
- All 130 indicator values have now been checked against the images of their cited source pages; one confirmed correction is recorded and applied to the canonical V9.17 catalog on this audit branch.
- Denominators, population definitions, calculation methods, period boundaries, and source table notes still require indicator-level review even where the value matches.
- No decision-grade use is approved by this audit note.
- The recovered PDF's SHA-256 is computed from recovered bytes; the hash of an independently obtained CRA-hosted original has not been compared.

## Machine-readable correction register
See `data/quality-overrides/CRA57_130_VISUAL_QA_CORRECTIONS.json`.

## Automated validation
The correction register, canonical catalog, legacy-lineage preservation, page-27 throughput semantics and 130-row visual-QA matrix are covered by regression tests. CI: **66 passed, 0 failed** (5 warnings), workflow run `51616032115`.
