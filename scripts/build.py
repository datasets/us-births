"""Build data/us-births.csv: US births, general fertility rate and crude birth rate per year since 1909.

Spliced from three NCHS sources, each year taken from the most recent:
- 1909-2009: NCHS, Births and General Fertility Rates: United States (data.cdc.gov e6fc-ccez), archive/nchs-births-gfr-1909-2018.csv
- 2010-2024: NCHS, Births: Final Data for 2024 (NVSR 75-2), Table 1, archive/nvsr75-02.txt (pdftotext -layout of the PDF)
- 2025: NCHS Data Brief No. 571, Births in the United States, 2025 (final data), archive/db571.htm
The overlap 2010-2018 is checked: births must agree exactly with the data.cdc.gov table.

    python3 scripts/build.py
"""
import csv, html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    rows = {}
    old = {int(r["year"]): r for r in csv.DictReader(open(ROOT / "archive" / "nchs-births-gfr-1909-2018.csv"))}
    for y, r in old.items():
        rows[y] = {"year": y, "births": int(float(r["birth_number"])), "general_fertility_rate": float(r["general_fertility_rate"]),
                   "crude_birth_rate": float(r["crude_birth_rate"]), "source": "NCHS historical table (data.cdc.gov)"}
    text = (ROOT / "archive" / "nvsr75-02.txt").read_text()
    i = text.index("Table 1. Births and birth rates: United States, 2010–2024")
    block = text[i:text.index("Non-Hispanic", i)]
    nvsr = {}
    for m in re.finditer(r"^\s*(20[12]\d)[ .]+\s([\d,]+)\s+([\d.]+)\s+([\d.]+)\s*$", block, re.M):
        nvsr[int(m[1])] = (int(m[2].replace(",", "")), float(m[3]), float(m[4]))
    assert sorted(nvsr) == list(range(2010, 2025)), sorted(nvsr)
    for y, (b, cbr, gfr) in nvsr.items():
        if y in old:
            assert int(float(old[y]["birth_number"])) == b, (y, old[y]["birth_number"], b)
        rows[y] = {"year": y, "births": b, "general_fertility_rate": gfr, "crude_birth_rate": cbr, "source": "NCHS NVSR 75-2 (final data for 2024), Table 1"}
    page = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (ROOT / "archive" / "db571.htm").read_text(errors="replace"))))
    m = re.search(r"In 2025, ([\d,]+) births were registered in the United States.*?The GFR was ([\d.]+) births per 1,000 females ages 15–44", page)
    assert m, "data brief text changed"
    rows[2025] = {"year": 2025, "births": int(m[1].replace(",", "")), "general_fertility_rate": float(m[2]), "crude_birth_rate": "",
                  "source": "NCHS Data Brief No. 571 (final data for 2025)"}
    out = [rows[y] for y in sorted(rows)]
    assert [r["year"] for r in out] == list(range(1909, 2026))
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "us-births.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(len(out), "years")


if __name__ == "__main__":
    main()
