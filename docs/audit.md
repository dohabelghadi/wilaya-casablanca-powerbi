# Portfolio release audit

## Verified in this review

- Extracted 15 original Excel workbooks and one report PBIX; checked their archive structure and preserved original bytes.
- Parsed the PBIX Report/Layout: three 1920 × 1080 pages, respectively 29, 18 and 22 visual containers, including shapes, labels, navigation, cards, charts, slicers and table. Identified all ten table names in DiagramLayout and extracted the original 24-KPI DAX query.
- Recalculated all 24 documented unfiltered KPI checks from workbooks using Python/openpyxl; all matched at report precision. The results are in validation/results.json.
- Verified identifier uniqueness after removing 45 identical mail duplicates, no conflicting duplicates, no negative non-null response delay, and source key coverage for business dimensions/calendar after cleaning.
- Ran seven unit/integration tests covering French dates, null/zero delay, conflicting duplicates, channel grouping, global KPI checks, grains and saved JSON reproducibility.
- Extracted the final dashboard screenshots from pages 32–34 of the original 35-page PDF and visually checked them.

## Known limitations / recommendations

- Power BI Desktop is Windows-only in this workflow; no live refresh or filter-interaction test was performed here. The original PBIX remains unchanged; relink the source paths locally and run the included DAX query. Internal model definitions and relationships are documented rather than independently extracted from the compressed DataModel.
- Power Query and DAX source references are reconstructed/transcribed from the original report, not exported model files. Their source-level interpretation was compared with Excel results; they have not been executed in Power BI in this review.
- The report refers to a file named Belghadi_Doha_BDSI_S3_Corrige.pbix; the supplied archive instead contains Belghadi_Doha_BDSI_S3.pbix. Its saved page layout and query agree with the documented project, and it was copied byte-for-byte to powerbi/Wilaya_Casablanca.pbix.
- Four rank-based color measures are documented but not applied to the corresponding uniform bar fills. Category response delay is in a tooltip, not a separate visible column. Some numeric formats show decimal points or two decimals rather than the French report's one decimal. These are cosmetic gaps, not failures of the validated global amounts.
- With no matching complaints, the existing DIVIDE(..., 0) rule may display a low-rate alert rather than "no data". Consider a blank-aware alert and a dynamic analytical subtitle in a future Power BI edit. No silent change was made to the original business rules.
- Progress means compare available observations across quarters, with different cohort sizes in the earlier periods. They are not evidence of a causal improvement.
- The data are provided as training workbooks and their publication is authorized by the project owner. The project is not represented as an official Wilaya deployment or an audited statement of public finances. No broad license has been assigned to third-party training data or report assets.
- The original PDF already identifies Doha Belghadi as sole student author and Mohamed El Far as supervisor. It is preserved with appropriate academic attribution.
