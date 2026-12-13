# Provenance

Retrieved 2026-12-13. `https://www.usitc.gov/documents/dataweb/ave_table.pdf` returned HTTP 403 (Akamai "Access Denied") to our scripted requests on 2026-12-13 (a later scripted request by the fact checker succeeded, with identical bytes), so the file was taken from the Internet Archive's capture of that URL on 2026-11-22 (`https://web.archive.org/web/20261122180623id_/https://www.usitc.gov/documents/dataweb/ave_table.pdf`, raw bytes via `id_`). The PDF's metadata gives creation date 26 March 2026; its cover says "March 2026" and Table 1 runs to 2025.

| File here | Source | Notes |
|---|---|---|
| `usitc-ave-table-1891-2025.pdf` | USITC, see above | Table 1 (imports for consumption, duties collected, ratio of duties to value, 1891-2025, thousand $) and Tables 2A/2B (imports under preference programmes, not used). Byte for byte. |

`sources.json` records URL, size, sha256 and retrieval date.

## What the build does

`scripts/build.py` extracts Table 1 with `pdftotext -layout`, skips USITC's "Annual average" rows and records the tariff law heading each row sits under. Checks (the build stops if any fails): every year 1891-2025 present; 137 rows (FY1918 plus the July-December 1918 bridge, 1930 in two periods); duty-free plus dutiable equals total within rounding; USITC's two ratios match the values to 0.05 points. The annual file adds the two halves of 1930, keeps fiscal year 1918 and leaves out July-December 1918 (see README), and recomputes the ratios to one decimal.

## Licence

Work of the US federal government (USITC), public domain in the US under 17 U.S.C. § 105.
