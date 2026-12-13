# Fact check: us-average-tariff-rate

Claims to check: README lede, "What stands out", Data counts, the `description`, and the view (title and labels).

Rebuild: `python3 scripts/build.py` (needs `pdftotext`; must leave `data/` unchanged). Recompute every number from `data/tariff-rate.csv` and compare a sample of rows against the PDF in `archive/` (Table 1).

Spot values from the PDF: 1899 duties/total 29.3%; 1932 duties/dutiable 59.1%; 1933 duties/total 19.8%; 1947 7.9%; 2008 1.2%; 2024 duties collected 76,159,967 thousand, ratio 2.3%; 2025 duties collected 263,994,460 thousand, total imports 3,393,547,080 thousand, ratio 7.8%, dutiable 19.7%.

Claims not in the data: that per-unit (specific) duties weighed more as Depression prices fell, and that inflation later eroded them (Irwin, "The Smoot-Hawley Tariff: A Quantitative Assessment", Review of Economics and Statistics 1998; Acosta et al., JEP 2026 abstract); the 2018 tariffs on China, steel and aluminium (Section 301 and 232 actions).

## 1821-1895 (added 2026-12-13)

Spot values from Historical Statistics (archive/hsus-1975-chapter-u.pdf, page 31 of the PDF, printed page 888, right-hand column): 1830 57.32 / 61.69; 1861 14.21 / 18.84; 1868 46.56 / 48.70; 1843 (nine months) 20.13 / 29.19; 1891 25.65 / 46.50. Check at least 15 transcribed rows in archive/hsus-1975-series-u207-212-transcribed.csv against the scan (render the page with `pdftoppm -f 31 -l 31 -r 300`). Claims not in the data: the 1828 "Tariff of Abominations", the low tariffs of 1846 (Walker) and 1857, the Civil War tariffs.
