# Dimensional model

![Documented constellation](images/data-model.png)

The model contains four fact-like tables, five dimensions and one disconnected measure holder. The table names were independently identified in the PBIX DiagramLayout. Relationship definitions and measure formulas come from the supplied technical report; the embedded model itself is compressed and was not executed here.

## Grain and cardinality

| Table | Rows | Grain |
|---|---:|---|
| Courriers | 7,186 | One unique administrative letter |
| Reclamations | 5,662 | One citizen complaint |
| Projets | 120 | One project, snapshot at 2025-12-31 |
| SuiviProjets | 773 | One project-quarter with non-null progress |
| Calendrier | 731 | One date (2024-01-01 to 2025-12-31) |
| DimServices | 10 | One administrative service |
| DimPrefectures | 9 | One prefecture, including unknown |
| DimCategories | 10 | One complaint category, including unknown |
| DimSecteurs | 9 | One project sector |
| Mesures | 1 | Technical measure holder (48 measures documented) |

## Documented relationships

All use one-to-many cardinality and one-way filters, from the dimension or parent to the fact.

| One side | Key | Many side | Foreign key |
|---|---|---|---|
| Calendrier | Date | Courriers | Date d'enregistrement |
| Calendrier | Date | Reclamations | Date de dépôt |
| DimServices | Code service | Courriers | Code service |
| DimServices | Code service | Reclamations | Service traitant |
| DimServices | Code service | Projets | Service suiveur |
| DimPrefectures | Préfecture d'arrondissement | Reclamations | Préfecture d'arrondissement |
| DimPrefectures | Préfecture d'arrondissement | Projets | Préfecture d'arrondissement |
| DimCategories | Catégorie | Reclamations | Catégorie |
| DimSecteurs | Secteur | Projets | Secteur |
| Projets | Code projet | SuiviProjets | Code projet |

Calendrier is deliberately not joined to the project snapshot or its quarter strings. Sort Calendrier[Mois] by Calendrier[NumMois]. Mesures remains disconnected. PA00 and CAT00 are technical unknown labels, not official codes.

## Why separate project history?

A project's budget is an amount at the project grain, not an amount per quarter. Repeating it across up to eight progress observations would overstate budgets. Keep finances in Projets and progress in SuiviProjets. Unpivot preserves actual 0% values and does not invent observations for 187 blank cells. The quarterly trend is an average of available projects at that quarter; changing project coverage means it is not a balanced-panel growth estimate.
