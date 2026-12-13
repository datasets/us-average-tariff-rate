The average tariff the United States collected on its imports more than tripled in 2025, from 2.3% to 7.8% of the value of everything it imported, the highest since 1947. This dataset gives that rate for every year from 1891 to 2025, from the US International Trade Commission (USITC): duties collected, the value of dutiable and duty-free imports, and the tariff law in force.

## What stands out

- **2025 undid 75 years of decline in one year.** Duties collected rose from $76 billion in 2024 to $264 billion in 2025, while imports grew 4%. The rate, 7.8%, was last that high in 1947 (7.9%). On dutiable goods alone it went from 7.5% to 19.7%, and the share of imports entering duty-free fell from 69% to 61%.
- **Tariffs were far higher in the McKinley and Dingley years.** Around 1900 the US collected 20% to 29% of the value of all its imports (29% in 1899), and about half the value of dutiable goods.
- **Smoot-Hawley pushed the rate back up to 20%.** After the Tariff Act of 1930, duties reached 19.8% of all imports in 1933 and 59% of dutiable imports in 1932, partly because many duties were fixed amounts per unit that weighed more as prices fell in the Depression.
- **The fall after 1945 was steep.** The rate went from 10% in 1945 to 6% by 1950, 3% by 1980 and a low of 1.2% in 2008, through trade agreements, free-trade deals and inflation eroding per-unit duties. It stayed under 3% until 2025, with a rise in 2019 after the 2018 tariffs on China, steel and aluminium.

## Data

- `data/tariff-rate.csv`: one row per year, 1891 to 2025 (135 rows): duties collected as a percentage of all imports and of dutiable imports, the duty-free share, the values (thousand dollars of the day) and the tariff law in force. Fiscal years (ending 30 June) to 1918, calendar years from 1919. 1930 adds up USITC's two halves of the year. 1918 is fiscal year 1918; the half-year July to December 1918, which bridges the switch to calendar years, is left out here and kept in the next file.
- `data/tariff-rate-by-period.csv`: the same numbers exactly as USITC tabulates them (137 rows), with 1918 and 1930 each split in two.

## Caveats

- **This is the average tariff actually paid, not the tariff schedule.** USITC itself warns that the ratio understates how restrictive tariffs are: goods priced out by a high duty are not imported at all, so they do not appear, and the average moves with the mix of imports and with prices as well as with tariff rates.
- **Before 1993 dutiable values and duties are slightly overstated**, because USITC did not deduct the US-made content of goods assembled abroad (HTSUS 9802), which Commerce began to adjust for in June 1992.
- Values are in dollars of the day, not adjusted for inflation; the percentages are unaffected.

## Source and licence

US International Trade Commission, Office of Analysis and Research Services, [U.S. imports for consumption, duties collected, and ratio of duties to value, 1891-2025](https://www.usitc.gov/documents/dataweb/ave_table.pdf) (Table 1), March 2026, compiled from official statistics of the US Department of Commerce. usitc.gov refuses scripted downloads, so the PDF was retrieved on 13 December 2026 from the [Internet Archive capture of 22 November 2026](https://web.archive.org/web/20261122180623/https://www.usitc.gov/documents/dataweb/ave_table.pdf) and is kept in `archive/`.

Licence: a work of the US federal government, in the public domain in the United States (17 U.S.C. § 105). Please credit the US International Trade Commission.

## Upkeep

Frozen snapshot of USITC's March 2026 edition, retrieved on 13 December 2026. USITC publishes a new edition each spring with the previous year added; `scripts/build.py` rebuilds both CSVs from the PDF, with checks.
