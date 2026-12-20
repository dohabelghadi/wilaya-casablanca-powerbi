let
    Source = Excel.Workbook(File.Contents(DataRoot & "/04_Referentiels/Referentiels.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Secteurs", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Secteur", type text}}, "fr-FR")
in
    Types
