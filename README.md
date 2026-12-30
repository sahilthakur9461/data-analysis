# US commercial insurance analysis

**Sahil Thakur · SQL, Python, Excel and Power BI**

Which commercial line contributed most to US premium growth in 2025? Commercial auto liability accounted for **59.6% of the increase** across the three lines studied, even though commercial multi-peril had the largest premium volume.

## Premium growth across 50 states and Washington, D.C.

| Commercial line | 2024 | 2025 | Growth |
| --- | ---: | ---: | ---: |
| Auto liability | $55.44B | $60.50B | 9.1% |
| Auto physical damage | $16.19B | $16.61B | 2.6% |
| Commercial multi-peril | $65.95B | $68.97B | 4.6% |
| **Selected lines** | **$137.58B** | **$146.07B** | **6.2%** |

California added $769 million, the largest dollar increase. Illinois added $500 million and grew 9.0%, nearly twice California’s 4.8% rate. I would compare vehicle counts, renewal retention and rate changes in those states before attributing growth to new business.

## Property and buildings

The 2024 pure net loss ratio for the non-liability portion of commercial multi-peril fell 12.6 percentage points to 52.7%. The liability portion rose 4.5 points to 61.5%. The combined state premium figures cannot tell us how each component performed.

Warehouses and offices together accounted for about 35% of surveyed commercial floor area in 2018. This is a benchmark for building stock. Estimating insured exposure requires location-level values, occupancy and coverage limits.

## How I checked the figures

- **Python** reshaped 765 state, year and line observations and reconciled each line against national controls. The largest rounding difference was $4,000.
- **SQL** used window functions to compare annual premiums and rank states by size and dollar growth.
- **Excel** calculated growth contributions, market mix and four-year compound growth.
- **Power BI** separated state premiums, national loss ratios and commercial building estimates so filters do not imply relationships between unrelated datasets.

## Sources

[Triple-I historical premium tables](https://www.iii.org/table-archive/21241) · [2025 state premiums](https://www.iii.org/publication/a-firm-foundation-how-insurance-supports-the-economy/a-50-state-commitment/premiums) · [NAIC 2024 underwriting report](https://content.naic.org/sites/default/files/2024-annual-property-casualty-and-title-insurance-industries-analysis-report.pdf) · [EIA commercial buildings survey](https://www.eia.gov/consumption/commercial/data/2018/bc/html/b1.php)
