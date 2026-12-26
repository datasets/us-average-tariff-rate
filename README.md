The average tariff the United States collected on its imports more than tripled in 2025, from 2.3% to 7.8% of the value of its goods imports, the highest since 1947. This dataset gives that rate for every year from 1821 to 2025: from the US International Trade Commission (USITC) for 1891 to 2025, with duties collected, the value of dutiable and duty-free imports and the tariff law in force, and from the Census Bureau's Historical Statistics of the United States for 1821 to 1895.

## What stands out

- **2025 reached the highest rate since 1947.** Duties collected rose from $76 billion in 2024 to $264 billion in 2025, while the value of goods imports grew 4%. The rate, 7.8%, was last that high in 1947 (7.9%). On dutiable goods alone it went from 7.5% to 19.7%, and the share of imports entering duty-free fell from 69% to 60%. In February 2026 the [Supreme Court ruled](https://www.supremecourt.gov/opinions/25pdf/24-1287_4gcj.pdf) that the emergency-powers law behind many of the new tariffs did not allow them.
- **Tariffs were highest in the 19th century.** Duties reached 57% of the value of all imports in 1830, after the 1828 "Tariff of Abominations", and had fallen to 16% by 1837. They were back above 30% in 1844, then fell to 14% in fiscal 1861 after the low tariffs of 1846 and 1857 (the Morrill tariff took effect only in April 1861), and rose to 47% in 1868 under the Civil War tariffs.
- **They were still high in the McKinley and Dingley years.** Around 1900 the US collected 20% to 29% of the value of all its imports (29% in 1899), and about half the value of dutiable goods.
- **Smoot-Hawley pushed the rate back up to 20%.** After the Tariff Act of 1930, duties reached 19.8% of all imports in 1933 and 59% of dutiable imports in 1932, partly because many duties were fixed amounts per unit that weighed more as prices fell in the Depression ([Irwin 1998](https://www.nber.org/system/files/working_papers/w5509/w5509.pdf)).
- **The fall after 1945 was steep.** The rate went from 9.6% in 1945 to 5.3% in 1952. It climbed back to 7.6% in the 1960s, then fell to 3.1% in 1980 and a low of 1.2% in 2008, through trade agreements, free-trade deals and inflation eroding per-unit duties ([Acosta et al. 2026](https://www.aeaweb.org/articles?id=10.1257/jep.20251488)). From 2008 to 2024 it never went above 3.0%, though it rose in 2019 after the [2018 tariffs](https://www.usitc.gov/research_and_analysis/trade_shifts_2018/special_topic.htm) on China, steel and aluminium.

## Data

- `data/tariff-rate.csv`: one row per year, 1891 to 2025 (135 rows): duties collected as a percentage of all imports and of dutiable imports, the duty-free share, the values (thousand dollars of the day) and the tariff law in force. Fiscal years (ending 30 June) to 1918, calendar years from 1919. 1930 adds up USITC's two periods either side of the Tariff Act of 1930 (18 June). 1918 is fiscal year 1918 (July 1917 to June 1918, which USITC's table labels "Jan. - June"); the half-year July to December 1918, which bridges the switch to calendar years, is left out here and kept in the next file.
- `data/tariff-rate-since-1821.csv`: one row per year, 1821 to 2025 (205 rows): duties as a percentage of all imports and of dutiable imports, from Historical Statistics of the US to 1890 and USITC from 1891, as in the chart.
- `data/tariff-rate-1821-1895.csv`: the Historical Statistics series for 1821 to 1895 (75 rows): duties calculated as a percentage of all and of dutiable imports, and the values in million dollars. Fiscal years end on 30 September to 1842; 1843 covers nine months (October 1842 to June 1843); fiscal years end on 30 June from 1844.
- `data/tariff-rate-by-period.csv`: the same numbers exactly as USITC tabulates them (137 rows): fiscal year 1918 plus the July-December 1918 bridge, and 1930 in two periods.

## Caveats

- **This is the average tariff actually charged (duties calculated to 1890, collected from 1891), not the tariff schedule.** USITC itself warns that the ratio understates how restrictive tariffs are: goods priced out by a high duty are not imported at all, so they do not appear, and the average moves with the mix of imports and with prices as well as with tariff rates.
- **Before 1993 dutiable values and duties are overstated**, USITC warns, because they were not adjusted for the non-dutiable part of goods processed or assembled abroad from US parts (HTSUS 9802.00.60 and 9802.00.80); Commerce began this adjustment with June 1992 data.
- **The two sources differ slightly where they overlap.** Historical Statistics gives duties calculated; USITC gives duties collected. For 1891 to 1895 the rates on all imports agree within 0.3 points (1891: 25.65% against 25.5%), and on dutiable imports within 0.5 points. The long series switches source in 1891.
- **The 1821-1895 figures were transcribed by hand** from the Census scan, which has no text layer; every row was checked against its own totals and ratios (free plus dutiable equals total; both ratios agree with the duties within rounding), and an independent check found no transcription errors. One source row, 1870, is 0.01 points outside strict rounding (44.89% published; $192 million of duties on $426 million implies at least 44.90%); it is kept as published.
- Values are in dollars of the day, not adjusted for inflation; the percentages are unaffected.

## Source and licence

US International Trade Commission, Office of Analysis and Research Services, [U.S. imports for consumption, duties collected, and ratio of duties to value, 1891-2025](https://www.usitc.gov/documents/dataweb/ave_table.pdf) (Table 1), March 2026, compiled from official statistics of the US Department of Commerce. usitc.gov returned HTTP 403 to our scripted download on 13 December 2026, so the PDF was retrieved that day from the [Internet Archive capture of 22 November 2026](https://web.archive.org/web/20261122180623/https://www.usitc.gov/documents/dataweb/ave_table.pdf) and is kept in `archive/`.

US Bureau of the Census (1975), [Historical Statistics of the United States, Colonial Times to 1970](https://www2.census.gov/library/publications/1975/compendia/hist_stats_colonial-1970/hist_stats_colonial-1970p2-chU.pdf), Bicentennial Edition, Part 2, series U 207-212 (printed page 888), kept in `archive/` with the transcription.

Licence: works of the US federal government, in the public domain in the United States (17 U.S.C. § 105). Please credit the US International Trade Commission and the US Census Bureau.

## Upkeep

Frozen snapshot of USITC's March 2026 edition, retrieved on 13 December 2026, and the Census Bureau's 1975 Historical Statistics. Check USITC for newer editions; `scripts/build.py` rebuilds the four CSVs from the USITC PDF and the archived Historical Statistics transcription, with checks.
