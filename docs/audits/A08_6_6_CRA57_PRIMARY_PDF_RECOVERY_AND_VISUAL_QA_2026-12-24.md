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
Rendered and manually inspected physical pages 3, 5, 10, 11, 14, 19 and 27. These pages contain 72 of the 130 indicator inventory rows. The text layer yielded exact numeric-token matches for 102/130 values across all cited pages. The 28 misses were concentrated on the seven pages rendered for visual inspection; most are text extraction/layout or decimal-format differences. This review does not certify the other pages visually.

## Confirmed transcription correction
On physical page 19, the table reports satellite bandwidth consumption as **32.01 MHz** (Persian digits: ۳۲/۰۱). The existing extracted inventory records **320.01 MHz**. This is a confirmed decimal-place transcription error. Preserve the old value in the raw lineage, but use 32.01 in any corrected canonical row after a traceable correction is applied.

## Confirmed semantic correction
Physical page 27 is headed “سرعت انتقال داده مشترکین در نسل سوم/چهارم (Mbps)” and reports download/data-transfer throughput. Six existing identifiers use the legacy `ping3g` / `ping4g` names despite the values being Mbps throughput. They are not ping or RTT measurements. Keep the legacy IDs as aliases only; canonical semantics must be `download_throughput_3g` and `download_throughput_4g`. Physical page 14 separately reports RTT and Jitter in milliseconds.

## What remains unapproved
- Only 7/28 pages and 72/130 indicators were manually image-reviewed in this cycle.
- The other 58 indicators still need page-image verification.
- Denominators, population definitions, calculation methods, period boundaries, and source table notes require indicator-level review even where the value itself matches.
- No decision-grade use is approved by this audit note.
- The recovered PDF's SHA-256 is computed from recovered bytes; the hash of an independently obtained CRA-hosted original has not been compared.

## Machine-readable correction register
See `data/quality-overrides/CRA57_130_VISUAL_QA_CORRECTIONS.json`.
