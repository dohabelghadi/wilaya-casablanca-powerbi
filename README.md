# Wilaya de Casablanca — Decision Support & Business Intelligence

**An end-to-end Power BI portfolio project for administrative correspondence, citizen complaints and development-project monitoring.**

**Power BI Desktop · Power Query (M) · DAX · Dimensional Modeling · Python Validation · GitHub Actions**

Developed by **Doha Belghadi** — Master Big Data and Intelligent Systems (BDSI), Semester 3.

> Academic training scenario using authorized course-provided data for 2024–2025. The dashboards are not an official Wilaya deployment or real-time public statistics.

[Open Power BI report](powerbi/Wilaya_Casablanca.pbix) · [Full technical report (French, PDF)](report/Rapport_PowerBI_Wilaya_Belghadi_Doha_Final.pdf) · [Reproduction guide](docs/refresh-guide.md)

## Overview

Administrative information is distributed across Excel registers, monthly complaint workbooks and development-project tracking sheets. This project integrates these sources into an interactive decision-support report with consistent business definitions, a reusable dimensional model, and context-dependent DAX indicators. The executive view connects service workload, response times and project delivery; the other pages provide operational and financial detail.

| Data integration | Semantic model | Reporting | Validation |
|---|---|---|---|
| 15 original workbooks | 4 facts, 5 dimensions, 1 measure table | 3 dashboard pages | 24/24 global KPI checks matched |
| 7,186 unique administrative letters | 10 documented 1:* relationships | 48 DAX measures documented | 7 automated tests passed |
| 5,662 citizen complaints | 120 development projects, 773 quarterly observations | Alerts and conditional formatting | Independent Python recalculation |

## Dashboard preview

### Executive synthesis — Synthèse

![Executive synthesis dashboard](docs/images/dashboard-synthesis.png)

Six principal KPIs cover pending incoming letters, average mail and complaint response times, treatment rate, budget commitment and delayed projects. Visual breakdowns show monthly mail delays, administrative services with pending letters and delayed projects by prefecture.

### Citizen complaints — Réclamations

![Complaint dashboard](docs/images/dashboard-complaints.png)

The complaint dashboard combines 12 monthly files and tracks treatment rate, mean response delay, Chikaya portal share, prefecture and category breakdowns, monthly volume and complaint channel.

### Development projects — Projets

![Development project dashboard](docs/images/dashboard-projects.png)

The project page reports financial commitment, budget at risk, quarterly progress, status distribution and the largest delayed projects. The financial snapshot is as of 31 December 2025.

Screenshots are extracted from the original project report, not recreated mockups.

## System architecture

![End-to-end architecture](docs/images/architecture.png)

The pipeline runs locally in Power BI Desktop: Excel sources are ingested by Power Query, transformed to a reusable semantic model, and analyzed with DAX. No separate SQL warehouse, cloud deployment or SSIS package is claimed. Independent Python source validation and CI are portfolio-release additions, not components of the Power BI refresh pipeline.

## Data sources and ETL

| Source | Raw input | Power Query transformation |
|---|---:|---|
| Mail register | 7,231 rows | Deduplicate 45 identical records; parse French-locale text dates; normalize 30 service variants into 10 service keys; calculate nullable response delay |
| Monthly complaints | 12 workbooks; 5,662 rows | Combine with filename lineage; date typing; trim prefecture/category; unknown handling; channel grouping and delay |
| Development projects | 120 rows; 8 quarterly fields | Preserve project-level budget/status; unpivot progress into 773 non-null observations, retaining valid zeros |
| Reference tables | 4 sheets; 36 rows | Load dimensions; add two technical unknown members (PA00 and CAT00) |

The original 15 Excel files are included in [data/](data/) unchanged. The reconstructed [Power Query scripts](power_query/) expose the eight final loaded query definitions. The PBIX contains its original Power Query transformations.

### Data quality decisions

- A French date such as 04/01/2024 means **4 January**, not 1 April. The mail register has 503 text-format registration dates after deduplication.
- Missing response dates remain null; they are not treated as zero-day responses.
- 113 complaints without a prefecture and 85 without a category are represented explicitly as unknown dimension members.
- 187 missing project-quarter observations are not imputed. Keeping budgets separate from quarterly observations avoids financial double counting.

## Dimensional constellation

![Dimensional constellation](docs/images/data-model.png)

The semantic model contains shared service, prefecture, category, sector and calendar dimensions. Courriers and Reclamations use transaction-level granularity; Projets records the financial/status snapshot; SuiviProjets is project-quarter history. The project parent key filters its history, while the calendar filters mail and complaint transaction dates only. The disconnected Mesures table holds business and presentation calculations.

See [model details, grains and all ten documented relationships](docs/data-model.md).

## DAX methodology

The 48 documented measures consist of 24 business measures and 24 alert, color and dynamic-subtitle measures. A separate original DAX query calculates 24 global checks.

| Metric | Calculation |
|---|---|
| Pending mail rate | Pending incoming letters / incoming letters |
| Mail response delay | Mean calendar-day delay for processed incoming letters |
| Complaint treatment rate | (All complaints − in-progress complaints) / all complaints |
| Chikaya share | Chikaya complaints / all complaints |
| Budget commitment | Sum of committed amounts / sum of planned amounts |
| Project progress | Mean available 2025-T4 progress, divided by 100 for percentage formatting |
| Quarterly progress | Mean non-null project progress for each quarter, divided by 100 |

The [DAX catalogue](dax/measures.dax) contains all 48 formulas transcribed from the report. See also [calculated tables](dax/calculated_tables.dax) and the [original validation query extracted from the PBIX](dax/validate_24_kpis.dax).

## Results

All results below are unfiltered and relate to the provided training dataset.

| Domain | Indicator | Verified value |
|---|---|---:|
| Mail | Unique records | 7,186 |
| Mail | Incoming letters | 5,138 |
| Mail | Pending incoming letters | 344 |
| Mail | Pending incoming rate | 6.7% |
| Mail | Average response delay (processed incoming) | 11.3 days |
| Complaints | Complaints received | 5,662 |
| Complaints | In progress / treated | 256 / 5,406 |
| Complaints | Treatment rate | 95.5% |
| Complaints | Average response delay | 12.1 days |
| Complaints | Chikaya portal share | 45.3% |
| Projects | Distinct projects | 120 |
| Projects | Planned budget | 2,259.0 MDH |
| Projects | Committed funds | 1,775.6 MDH |
| Projects | Commitment rate | 78.6% |
| Projects | Delayed projects | 26 |
| Projects | Planned budget of delayed projects | 571.4 MDH |
| Projects | Mean progress at 2025-T4 | 79.0% |
| Projects | Completed / in progress | 48 / 46 |

MDH = million Moroccan dirhams. Raw amounts and ratios have been independently recalculated from Excel, then compared at the report's presentation precision.

### Threshold-driven alerts

| Indicator | Alert condition | Observed | Status |
|---|---|---:|---|
| Pending incoming letters | > 300 | 344 | Alert |
| Mean mail delay | > 10 days | 11.3 days | Alert |
| Complaint treatment rate | < 95% | 95.5% | OK |
| Delayed projects | > 20 | 26 | Alert |

## Reproducibility and validation

1. Install a compatible Power BI Desktop on Windows.
2. Clone or download the entire repository and open [Wilaya_Casablanca.pbix](powerbi/Wilaya_Casablanca.pbix).
3. The saved imported report can be viewed before refreshing. For refresh, use Power Query **Data source settings → Change Source** and select your local Excel files and complaints folder under data/Donnees_Formation_PowerBI_Wilaya.
4. Close & Apply, refresh, and run [validate_24_kpis.dax](dax/validate_24_kpis.dax) in DAX Query View with filters cleared.

A detailed [step-by-step refresh guide](docs/refresh-guide.md) covers local paths, troubleshooting and rebuilding the documented model.

### Independent verification without Power BI

Install Python 3.11 (or a compatible version) and, from the repository root:

    python -m pip install -r requirements.txt
    python scripts/validate_data.py
    python -m unittest discover -s tests -v

Expected output: **24/24 KPI checks passed; 7 tests passed**.

The read-only validator checks raw Excel identifiers, duplicates, date parsing, normalized foreign-key coverage, fact grains and KPI formulas. The [JSON results](validation/results.json) record all 24 checks, monthly file counts and quarterly progress coverage. A GitHub Actions workflow runs the validation and tests on push and pull request.

The review inspected the PBIX layout, ten named model tables and saved DAX query; the original binary report is unchanged. It did not run Power BI Desktop or extract its compressed internal semantic model. The standalone M and DAX references were reconstructed/transcribed from the original report and require Desktop testing if used to rebuild. See the [release audit and limitations](docs/audit.md).

## Repository structure

    .
    ├── powerbi/                # Original PBIX, renamed for portfolio
    ├── data/                   # Original authorized Excel workbooks
    ├── power_query/            # Reconstructed M transformation scripts
    ├── dax/                    # Documented measures, tables, original validation query
    ├── docs/                   # Architecture, constellation, screenshots and guides
    ├── report/                 # Original 35-page academic technical report (French)
    ├── scripts/                # Independent source-level KPI audit
    ├── tests/                  # Unit and full-dataset regression tests
    ├── validation/             # Reproducible source-derived results
    ├── .github/workflows/      # Continuous validation
    └── requirements.txt

## Limitations and future improvements

- Existing absolute paths must be adapted when refreshing the PBIX on another machine.
- The training period and project snapshot are fixed; no live public-sector system or scheduled cloud refresh is asserted.
- The original rank-based color measures are documented but some bars retain uniform fills; a future Desktop revision could bind these measures and improve blank-filter behavior and locale formatting.
- Project progress means reflect changing coverage across quarters; they are not a balanced longitudinal sample.

## Credits

**Doha Belghadi** — project author, Master BDSI. Academic supervision: Mohamed El Far. Original training data supplied for the Power BI course and shared with permission confirmed by the project owner. The original French report retains its academic attribution. No blanket license is assigned to third-party materials.
