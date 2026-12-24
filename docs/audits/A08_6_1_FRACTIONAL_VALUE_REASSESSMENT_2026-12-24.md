# A08.6.1 — Clarification of the 234 fractional numeric values
Date: 2026-12-24
Candidate source: `feat/seven-domain-command-20261027`
Target branch: `audit/a08-4-consolidation-20261224`

## Why this addendum exists
The A08.6 report identified 234 non-integer numeric values in the normalized port snapshot. A deeper, column-aware scan shows that this count is not 234 independent data-quality errors. It is a raw count of non-integer representations in rows, and it includes repeated aggregate columns and floating-point representation artifacts. The earlier wording that implied all 234 were suspicious subscriber/port counts was too strong and is corrected by this addendum.

## Recomputed distribution

| Source | Sheet | Non-integer values |
|---|---|---:|
| `Port _ Fcp & Unsp _ 1405.06.xlsx` | `TD_LTE` | 231 |
| `پورت 06-1405.xlsx` | `WIFI Format` | 3 |
| **Total** | | **234** |

### TD-LTE: 231 row-level values
The 231 values occur in nine columns:
- IranCell source columns N/O/P: 30 + 17 + 30 = 77 values.
- Provincial aggregate columns BP/BQ/BR: 30 + 17 + 30 = 77 values.
- TD-LTE UNSP aggregate columns BX/BY/BZ: 30 + 17 + 30 = 77 values.

Thus, the two aggregate groups repeat the same fractional pattern as the provider-level columns. These are not 231 independent observations. The underlying 77 provider-level cells and their two aggregate representations must be traced to workbook formulas and column definitions. The repeated aggregate columns must not be added to provider values or counted as independent evidence.

The affected metric labels are `کل دایری`, `حقیقی`, and `حقوقی`. The available normalized JSON does not establish whether the decimals arise from formula allocation, weighted distribution, an intentional estimate, or an erroneous source formula. The original workbook formulas and cached values are unavailable in this read-only repository review.

### WIFI Format: three non-integer representations
The three values are in columns EJ/EK/EL for one provider in Fars:
- `خانگی`: 1621.9999999999998
- `تجاری`: 28.000000000000007
- `دایری`: inspect exact source representation; the JSON scan records one non-integer value in this column.

All three are numerically indistinguishable from integers within ordinary floating-point tolerance: 1621.9999999999998 (difference 2.27e-13), 28.000000000000007 (difference 7.11e-15), and 1649.9999999999998 (difference 2.27e-13). They should be classified as likely floating-point artifacts, not substantive fractional counts, pending comparison with the workbook's formula and displayed value.

## Corrected interpretation

1. **234 is a raw serialization-level count, not a count of confirmed errors.**
2. **77 TD-LTE provider-level cells** are the primary values requiring formula/semantic review; the other 154 TD-LTE entries are aggregate representations and must be treated as derived/repeated, not independent observations.
3. **Three WIFI entries** require tolerance-aware inspection; at least two appear to be floating-point representation artifacts.
4. No source value should be rounded, rewritten or deleted before checking the original XLSX formulas, cached values, number formats, displayed values and the metric definitions.
5. Existing QA does not scan fractional port values at all. The validator must be extended to classify values by metric semantics and tolerance, but the acceptance rule must not blindly reject every non-integer number.

## Required source-level investigation

For the TD-LTE sheet, inspect:
- Formula text and cached value for N/P provider cells and BP/BR/BX/BZ aggregate cells.
- Whether provincial allocations use proportional formulas or weights.
- Whether aggregate columns are calculated from the same source range or independently reported.
- Number formats and displayed values.
- Definitions of `حقیقی` and `حقوقی` in the workbook/report.

For WIFI Format, inspect formulas and number formats for EJ:EL in the Fars row, compare raw values with displayed values, and test a documented numeric tolerance.

## Required validator design

The future validator must emit separate classes:
- `INTEGER_COUNT_OK`
- `FLOATING_POINT_ARTIFACT_WITHIN_TOLERANCE`
- `FRACTIONAL_ESTIMATE_EXPLAINED_BY_FORMULA`
- `FRACTIONAL_COUNT_UNEXPLAINED`
- `AGGREGATE_DUPLICATE_OR_DERIVED`
- `SOURCE_VALUE_MISSING`

It must preserve original numeric values and source cell coordinates. No rounding or coercion should occur in the ingestion layer. Only an explicitly documented presentation layer may display a rounded value, while retaining the raw value and method.

## Status
- Re-scan of committed normalized JSON: COMPLETE.
- Column-aware grouping: COMPLETE.
- Original XLSX formula inspection: BLOCKED (source XLSX files are not present in the repository).
- Definitive root cause: NOT ESTABLISHED.
- Data modification: NONE.
- Acceptance test: NOT RUN.

This addendum supersedes any interpretation of all 234 values as confirmed data errors. The 234 count remains a useful QA trigger, not a confirmed error count.
