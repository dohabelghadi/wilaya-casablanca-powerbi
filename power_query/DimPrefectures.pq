let
    Source = Excel.Workbook(File.Contents(DataRoot & "/04_Referentiels/Referentiels.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Prefectures", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Code préfecture", type text}, {"Préfecture d'arrondissement", type text}}, "fr-FR"),
    Unknown = Table.InsertRows(Types, Table.RowCount(Types), {[#"Code préfecture"="PA00", #"Préfecture d'arrondissement"="Non renseignée"]})
in
    Unknown
