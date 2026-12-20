let
    Source = Folder.Files(DataRoot & "/02_Reclamations"),
    Files = Table.SelectRows(Source, each [Attributes]?[Hidden]? <> true and [Extension] = ".xlsx" and Text.StartsWith([Name], "Reclamations_")),
    Tables = Table.AddColumn(Files, "Données", each Table.PromoteHeaders(
        Excel.Workbook([Content], null, true){[Item="Réclamations", Kind="Sheet"]}[Data], [PromoteAllScalars=true])),
    Names = Table.RenameColumns(Table.SelectColumns(Tables, {"Name", "Données"}), {{"Name", "Source.Name"}}),
    Expand = Table.ExpandTableColumn(Names, "Données", {"N° réclamation", "Date de dépôt", "Canal", "Préfecture d'arrondissement",
        "Catégorie", "Service traitant", "Date de réponse", "Suite donnée"}),
    Types = Table.TransformColumnTypes(Expand, {{"Source.Name", type text}, {"N° réclamation", type text}, {"Canal", type text}, {"Préfecture d'arrondissement", type text}, {"Catégorie", type text}, {"Service traitant", type text}, {"Suite donnée", type text}, {"Date de dépôt", type date}, {"Date de réponse", type date}}, "fr-FR"),
    Clean = Table.TransformColumns(Types, {
        {"Préfecture d'arrondissement", each if _ = null then "Non renseignée" else Text.Trim(Text.Clean(_)), type text},
        {"Catégorie", each if _ = null then "Non renseignée" else Text.Trim(Text.Clean(_)), type text}}),
    Channel = Table.AddColumn(Clean, "Canal regroupé", each if List.Contains({"Portail Chikaya", "Bureau d'accueil", "Courrier"}, [Canal])
        then [Canal] else "Autres canaux", type text),
    Delay = Table.AddColumn(Channel, "Délai réponse", each if [Date de réponse] = null or [Date de dépôt] = null then null
        else Duration.Days([Date de réponse] - [Date de dépôt]), Int64.Type)
in
    Delay
