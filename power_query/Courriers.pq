let
    Source = Excel.Workbook(File.Contents(DataRoot & "/01_Bureau_ordre/Registre_bureau_ordre_2024_2025.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Registre", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"N° d'ordre", type text}, {"Sens", type text}, {"Correspondant", type text}, {"Objet", type text}, {"Service destinataire", type text}, {"Priorité", type text}, {"Statut", type text}, {"Date d'enregistrement", type date}, {"Date de réponse", type date}}, "fr-FR"),
    Dedup = Table.Distinct(Types, {"N° d'ordre"}),
    Clean = Table.TransformColumns(Dedup, {{"Service destinataire", each if _ = null then null else Text.Trim(Text.Clean(_)), type text}}),
    Keys = Table.AddColumn(Clean, "Code service", each
        let s = if [Service destinataire] = null then "" else Text.Lower([Service destinataire])
        in if List.Contains({"dct", "collectivités territoriales", "div collectivités territoriales"}, s) then "DCT"
        else if List.Contains({"dai", "affaires intérieures", "div. affaires intérieures"}, s) then "DAI"
        else if List.Contains({"dbm", "budget et marchés", "budget & marchés"}, s) then "DBM"
        else if List.Contains({"drh", "rh", "ressources humaines"}, s) then "DRH"
        else if List.Contains({"das", "action sociale"}, s) then "DAS"
        else if List.Contains({"daec", "affaires économiques", "affaires economiques"}, s) then "DAEC"
        else if List.Contains({"due", "urbanisme", "urbanisme et environnement"}, s) then "DUE"
        else if List.Contains({"dsi", "informatique", "systèmes d'information"}, s) then "DSI"
        else if List.Contains({"boc", "bureau d'ordre central"}, s) then "BOC"
        else if List.Contains({"scj", "juridique", "affaires juridiques"}, s) then "SCJ" else "Non renseigné", type text),
    Delay = Table.AddColumn(Keys, "Délai réponse", each if [Date de réponse] = null or [#"Date d'enregistrement"] = null then null
        else Duration.Days([Date de réponse] - [#"Date d'enregistrement"]), Int64.Type)
in
    Delay
