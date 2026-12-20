let
    Source = Projets,
    Columns = Table.SelectColumns(Source, {"Code projet", "Avancement 2024-T1 (%)", "Avancement 2024-T2 (%)", "Avancement 2024-T3 (%)", "Avancement 2024-T4 (%)", "Avancement 2025-T1 (%)", "Avancement 2025-T2 (%)", "Avancement 2025-T3 (%)", "Avancement 2025-T4 (%)"}),
    Unpivot = Table.UnpivotOtherColumns(Columns, {"Code projet"}, "Trimestre", "Avancement (%)"),
    Clean = Table.TransformColumns(Unpivot, {{"Trimestre", each Text.Replace(Text.Replace(_, "Avancement ", ""), " (%)", ""), type text}}),
    Types = Table.TransformColumnTypes(Clean, {{"Code projet", type text}, {"Avancement (%)", Int64.Type}})
in
    Types
