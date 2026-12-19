"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "us-births",
    "title": "US Births and Fertility Rate since 1909",
    "description": "The US general fertility rate fell to 53.2 births per 1,000 women aged 15-44 in 2025, the lowest since the series began in 1909 and less than half the 123 of the 1957 baby boom. Births per year, the general fertility rate and the crude birth rate for the United States, every year from 1909 to 2025, from the National Center for Health Statistics.",
    "status": "enriched",
    "version": "2026.12.0",
    "keywords": [
        "US births per year", "US fertility rate history", "general fertility rate United States", "baby boom births",
        "birth rate US since 1909", "US births 2025", "falling birth rate US", "NCHS natality data",
        "crude birth rate US", "baby bust", "number of babies born US", "US birth statistics",
    ],
    "licenses": [{"name": "US-PD", "title": "Public domain in the United States: works of the National Center for Health Statistics (CDC), 17 U.S.C. 105",
                  "path": "https://www.law.cornell.edu/uscode/text/17/105"}],
    "sources": [
        {"title": "NCHS, Births and General Fertility Rates: United States, 1909-2018 (data.cdc.gov e6fc-ccez)", "path": "https://data.cdc.gov/NCHS/NCHS-Births-and-General-Fertility-Rates-United-St/e6fc-ccez"},
        {"title": "NCHS, Births: Final Data for 2024, National Vital Statistics Reports 75(2), June 2026, Table 1", "path": "https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-02.pdf"},
        {"title": "NCHS Data Brief No. 571, Births in the United States, 2025, October 2026", "path": "https://www.cdc.gov/nchs/products/databriefs/db571.htm"},
    ],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19"},
    "resources": [{
        "path": "data/us-births.csv", "name": "births-per-year", "title": "US births, general fertility rate and crude birth rate, 1909 to 2025",
        "mediatype": "text/csv", "encoding": "utf-8",
        "schema": {"fields": [
            F("year", "integer", "Year."),
            F("births", "integer", "Live births in the United States (1909-1958 adjusted for under-registration and rounded to thousands; registered births from 1959)."),
            F("general_fertility_rate", "number", "Births per 1,000 females aged 15-44."),
            F("crude_birth_rate", "number", "Births per 1,000 population (blank for 2025, which the data brief does not give)."),
            F("source", "string", "Which NCHS publication the year comes from."),
        ], "primaryKey": ["year"]},
    }],
    "views": [{
        "name": "general-fertility-rate",
        "title": "The US fertility rate is the lowest since the series began in 1909",
        "description": "General fertility rate, births per 1,000 women aged 15-44, United States, 1909 to 2025. Its baby-boom peak was 123 in 1957; in 2025 it was 53.2.",
        "resourceName": "births-per-year",
        "specType": "plot",
        "spec": {
            "height": 340, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": None},
            "y": {"grid": True, "label": "Births per 1,000 women aged 15-44", "domain": [0, 130]},
            "marks": [{"type": "line", "x": "year", "y": "general_fertility_rate", "stroke": "#111827"}],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
