# Reproduce the report locally

## 1. Open the existing report

Use Power BI Desktop on Windows (the supplied PBIX metadata indicates release 2026.05; use a compatible current Desktop). Download or clone the whole repository, not just the PBIX. Open [Wilaya_Casablanca.pbix](../powerbi/Wilaya_Casablanca.pbix). The report contains imported data, so you should be able to view the saved pages before refreshing.

## 2. Relink the data sources

The PBIX is preserved byte-for-byte; Power Query may retain original absolute Windows paths.

1. Open **Home → Transform data → Data source settings**.
2. In current-file data sources, select each Excel file or folder and use **Change Source** to repoint to the corresponding location inside **data/Donnees_Formation_PowerBI_Wilaya**.
3. Relink the register workbook, the complaints folder (all 12 monthly workbooks), the projects workbook, and the reference workbook. If a source is not exposed in the dialog, edit its Source step in Power Query or Advanced Editor. Check auxiliary sample-file queries for old folder paths.
4. Preserve French locale (fr-FR) for text dates. Do not delete rows with missing response dates or zero progress.
5. **Close & Apply**, then **Refresh**. Save the PBIX.

## 3. Verify

- Open the three pages and compare them with the original [screenshots](images/).
- With the year slicer cleared, open DAX Query View, paste [validate_24_kpis.dax](../dax/validate_24_kpis.dax), and run. Compare the 24 outputs with the [source-derived results](../validation/results.json).
- Check page navigation, year filters, tooltip showing complaint delays, and project status/sector cross-filtering. Project values are fixed to the 2025 year-end snapshot, not filtered by the mail/complaints calendar.

## 4. Independent validation (optional; no Power BI required)

On Windows, in a command prompt opened at the repository root:

    py -3.11 -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt
    python scripts/validate_data.py
    python -m unittest discover -s tests -v

On Linux/macOS, use python3 -m venv .venv and source .venv/bin/activate instead.

Expected: 24/24 matched KPI values and 7 passing tests. The validator reads only, so it does not alter the original data. To regenerate the JSON snapshot, use python scripts/validate_data.py --output validation/results.json.

## Rebuild from source references (optional)

The eight [Power Query reference scripts](../power_query/), [DAX catalogue](../dax/), and [relationship guide](data-model.md) are provided for transparency. They reproduce the documented transformations conceptually and must be tested in Desktop if used to rebuild the PBIX. The repository includes the original working file, so rebuilding is unnecessary.
