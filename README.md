The US general fertility rate fell to 53.2 births per 1,000 women aged 15-44 in 2025, the lowest since the series began in 1909 and less than half its baby-boom peak of 123 in 1957. About 3.6 million babies were born in 2025, 16% fewer than the record 4.3 million in 2007 (just ahead of the estimated 4.3 million of 1957). This dataset has births, the general fertility rate and the crude birth rate for the United States every year from 1909 to 2025, from the National Center for Health Statistics.

## What stands out

- **The lowest fertility on record.** The general fertility rate has fallen in most years since 2007 and set a new low in 2025. It is well below the Depression low of 76 in 1936.
- **Births have fallen too.** Births peaked at 4.3 million in 2007 and were 3.6 million in 2025, about the same as in 2020 and 2023.
- **The baby boom stands out.** The rate rose from 76 in 1936 to 123 in 1957, then fell to 65 by 1976.

## Data

`data/us-births.csv`: one row per year, 1909-2025, with births, the general fertility rate (births per 1,000 women aged 15-44), the crude birth rate (births per 1,000 people) and which NCHS publication the year comes from.

## Caveats

- **Early years are estimates.** Before 1933 not all states registered births; NCHS adjusts 1909-1958 for under-registration and rounds those births to thousands. Registered births are used from 1959, when Alaska joined the registration area (Hawaii followed in 1960).
- **2025 has no crude birth rate,** because the NCHS data brief for 2025 gives only births and the general fertility rate.

## Source and licence

National Center for Health Statistics (CDC): [Births and General Fertility Rates: United States, 1909-2018](https://data.cdc.gov/NCHS/NCHS-Births-and-General-Fertility-Rates-United-St/e6fc-ccez) for 1909-2009; [Births: Final Data for 2024](https://www.cdc.gov/nchs/data/nvsr/nvsr75/nvsr75-02.pdf) (National Vital Statistics Reports 75(2), June 2026), Table 1, for 2010-2024; and [Births in the United States, 2025](https://www.cdc.gov/nchs/products/databriefs/db571.htm) (NCHS Data Brief No. 571, October 2026) for 2025. All retrieved 19 December 2026 and archived in `archive/`.

Public domain: works of the US federal government (17 U.S.C. 105). Credit "National Center for Health Statistics".

Changes made here: the three sources spliced, each year taken from the most recent; births for 2010-2018 agree exactly between the first two.

## Upkeep

Frozen snapshot (to 2025). NCHS publishes final data for each year in the autumn of the next; to update, add the new report to `archive/` and run `python3 scripts/build.py`.
