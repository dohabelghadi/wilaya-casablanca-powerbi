let
    Source = Excel.Workbook(File.Contents(DataRoot & "/03_Projets/Suivi_projets_2024_2025.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Projets", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Code projet", type text}, {"Intitulé", type text}, {"Secteur", type text}, {"Préfecture d'arrondissement", type text}, {"Programme", type text}, {"Service suiveur", type text}, {"Statut au 31/12/2025", type text}, {"Date de démarrage", type date}, {"Date de fin prévue", type date}, {"Budget prévu (MDH)", type number}, {"Montant engagé (MDH)", type number}, {"Avancement 2024-T1 (%)", Int64.Type}, {"Avancement 2024-T2 (%)", Int64.Type}, {"Avancement 2024-T3 (%)", Int64.Type}, {"Avancement 2024-T4 (%)", Int64.Type}, {"Avancement 2025-T1 (%)", Int64.Type}, {"Avancement 2025-T2 (%)", Int64.Type}, {"Avancement 2025-T3 (%)", Int64.Type}, {"Avancement 2025-T4 (%)", Int64.Type}}, "fr-FR")
in
    Types
