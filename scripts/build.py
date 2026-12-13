#!/usr/bin/env python3
"""Build data/ from USITC Table 1 (archive/usitc-ave-table-1891-2025.pdf; needs pdftotext from poppler) and,
for 1821-1895, Historical Statistics of the United States series U 207-212 (archive/hsus-1975-chapter-u.pdf,
printed page 888, a scan without a text layer, transcribed by hand into archive/hsus-1975-series-u207-212-transcribed.csv)."""
import csv, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "archive" / "usitc-ave-table-1891-2025.pdf"
text = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
table1 = text.split("Table 2A")[0]

# USITC's section headings in Table 1. Rows after "Tariff Act of 1930" stay under it: the table names no later law.
ACTS = ["McKinley Law", "Wilson Law", "Dingley Law", "Payne-Aldrich Law", "Underwood Law", "Fordney-McCumber Law", "Tariff Act of 1930"]
num, pct = r"([\d,]+)", r"([\d.]+)"
row_re = re.compile(r"^\s*(\d{4})(?:\s*\(([^)]*)\))?\s+" + r"\s+".join([num, pct, num, pct, num, num, pct, pct]) + r"\s*$")


def i(v):
    return int(v.replace(",", ""))


rows, act = [], None
for line in table1.splitlines():
    if line.strip() in ACTS:
        act = line.strip()
        continue
    m = row_re.match(line)
    if not m:
        continue
    year, period, free, free_pct, dut, _dut_pct, total, duties, r_dut, r_tot = m.groups()
    period = re.sub(r"\s+", " ", (period or "Full year").replace("–", "-"))
    rows.append(dict(year=int(year), period=period, tariff_law=act,
                     duties_to_total_pct=float(r_tot), duties_to_dutiable_pct=float(r_dut), duty_free_share_pct=float(free_pct),
                     total_imports_thousand_usd=i(total), dutiable_imports_thousand_usd=i(dut), duty_free_imports_thousand_usd=i(free), duties_collected_thousand_usd=i(duties)))

# Checks: every year 1891-2025, 1918 and 1930 split in two, parts add up, USITC's ratios match the values.
years = sorted({r["year"] for r in rows})
assert years == list(range(1891, 2026)), (years[0], years[-1], len(years))
assert len(rows) == 137, len(rows)
for r in rows:
    assert r["tariff_law"], r
    assert abs(r["duty_free_imports_thousand_usd"] + r["dutiable_imports_thousand_usd"] - r["total_imports_thousand_usd"]) <= 2, r
    assert abs(100 * r["duties_collected_thousand_usd"] / r["total_imports_thousand_usd"] - r["duties_to_total_pct"]) < 0.06, r
    assert abs(100 * r["duties_collected_thousand_usd"] / r["dutiable_imports_thousand_usd"] - r["duties_to_dutiable_pct"]) < 0.06, r

out = ROOT / "data"
with open(out / "tariff-rate-by-period.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

# One row per year. 1930: the two halves add up to the calendar year. 1918: keep fiscal year 1918
# (USITC's "Jan. - June" row) and leave out July-Dec 1918, the half-year that bridges the switch
# from fiscal to calendar years in 1919.
annual = {}
for r in rows:
    if r["year"] == 1918 and r["period"].startswith("July"):
        continue
    a = annual.setdefault(r["year"], dict(year=r["year"], duty_free_imports_thousand_usd=0, dutiable_imports_thousand_usd=0, total_imports_thousand_usd=0, duties_collected_thousand_usd=0))
    for k in ("duty_free_imports_thousand_usd", "dutiable_imports_thousand_usd", "total_imports_thousand_usd", "duties_collected_thousand_usd"):
        a[k] += r[k]
    laws = a.setdefault("laws", [])
    if r["tariff_law"] not in laws:
        laws.append(r["tariff_law"])
for a in annual.values():
    a["tariff_law"] = " / ".join(a.pop("laws"))  # 1930 spans Fordney-McCumber and the Tariff Act of 1930
    a["year_basis"] = "fiscal" if a["year"] <= 1918 else "calendar"
    a["duties_to_total_pct"] = round(100 * a["duties_collected_thousand_usd"] / a["total_imports_thousand_usd"], 1)
    a["duties_to_dutiable_pct"] = round(100 * a["duties_collected_thousand_usd"] / a["dutiable_imports_thousand_usd"], 1)
    a["duty_free_share_pct"] = round(100 * a["duty_free_imports_thousand_usd"] / a["total_imports_thousand_usd"], 1)
fields = ["year", "year_basis", "duties_to_total_pct", "duties_to_dutiable_pct", "duty_free_share_pct",
          "total_imports_thousand_usd", "dutiable_imports_thousand_usd", "duty_free_imports_thousand_usd", "duties_collected_thousand_usd", "tariff_law"]
with open(out / "tariff-rate.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(annual[y] for y in sorted(annual))
print(f"ok: {len(rows)} period rows, {len(annual)} years")

# Historical Statistics of the United States, Colonial Times to 1970 (Census 1975), series U 207-212:
# imports for consumption and duties calculated, 1821-1895 (the right-hand column of the table on printed page 888).
hsus = list(csv.DictReader(open(ROOT / "archive" / "hsus-1975-series-u207-212-transcribed.csv")))
assert [int(r["year"]) for r in hsus] == list(range(1895, 1820, -1))
for r in hsus:
    t, f, d, du, rt, rd = (float(r[k]) for k in ("total", "free", "dutiable", "duties", "ratio_total", "ratio_dutiable"))
    # Values are rounded to $1 million, ratios computed from unrounded values: check they agree within rounding,
    # plus 0.02 points because one source row (1870: 44.89% on $192m of $426m) is just outside strict rounding.
    assert abs(f + d - t) <= 1, r
    assert 100 * (du - 0.5) / (t + 0.5) - 0.02 <= rt <= 100 * (du + 0.5) / (t - 0.5) + 0.02, r
    assert 100 * (du - 0.5) / (d + 0.5) - 0.02 <= rd <= 100 * (du + 0.5) / (d - 0.5) + 0.02, r


def basis(y):
    return "fiscal, ending 30 September" if y <= 1842 else "9 months, Oct 1842 to June 1843" if y == 1843 else "fiscal, ending 30 June"


early = [dict(year=int(r["year"]), year_basis=basis(int(r["year"])), duties_to_total_pct=float(r["ratio_total"]),
              duties_to_dutiable_pct=float(r["ratio_dutiable"]), total_imports_million_usd=int(r["total"]),
              dutiable_imports_million_usd=int(r["dutiable"]), duty_free_imports_million_usd=int(r["free"]),
              duties_calculated_million_usd=int(r["duties"])) for r in sorted(hsus, key=lambda r: int(r["year"]))]
with open(out / "tariff-rate-1821-1895.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(early[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(early)

# One long series for charts: HSUS to 1890, USITC from 1891.
long = [dict(year=r["year"], duties_to_total_pct=r["duties_to_total_pct"], duties_to_dutiable_pct=r["duties_to_dutiable_pct"],
             source="Historical Statistics of the US (duties calculated)") for r in early if r["year"] <= 1890]
long += [dict(year=a["year"], duties_to_total_pct=a["duties_to_total_pct"], duties_to_dutiable_pct=a["duties_to_dutiable_pct"],
              source="USITC (duties collected)") for a in (annual[y] for y in sorted(annual))]
with open(out / "tariff-rate-since-1821.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(long[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(long)
print(f"ok: {len(early)} HSUS years, {len(long)} years in the long series")
