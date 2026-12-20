let
    Source = Excel.Workbook(File.Contents(DataRoot & "/04_Referentiels/Referentiels.xlsx"), null, true),
    Headers = Table.PromoteHeaders(Source{[Item="Categories_reclamation", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {{"Code catégorie", type text}, {"Catégorie", type text}, {"Service traitant", type text}}, "fr-FR"),
    Unknown = Table.InsertRows(Types, Table.RowCount(Types), {[#"Code catégorie"="CAT00", #"Catégorie"="Non renseignée", #"Service traitant"=null]})
in
    Unknown
