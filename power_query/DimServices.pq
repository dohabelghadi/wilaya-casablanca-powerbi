let
    Source = Excel.Workbook(File.Contents(DataRoot & "/04_Referentiels/Referentiels.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Services", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Code service", type text}, {"Service", type text}, {"Pôle", type text}}, "fr-FR")
in
    Types
