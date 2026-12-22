// Histórico de validação; marca o registro vigente (o de maior IdValidacao) de cada item.
let
    Fonte = fnTabelaBase("tbFatoValidacao"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdValidacao", type text}, {"TipoItem", type text},
        {"Referencia", type text}, {"CodigoAula", type text}, {"IdUC", type text}, {"Descricao", type text},
        {"DataSubmissao", type date}, {"Responsavel", type text}, {"DataValidacao", type date}, {"Status", type text},
        {"Parecer", type text}, {"Versao", type text}}),
    Linhas = Table.SelectRows(Tipos, each [IdValidacao] <> null),
    Ultimos = Table.Group(Linhas, {"Referencia"}, {{"UltimoId", each List.Max([IdValidacao]), type text}}),
    Junta = Table.NestedJoin(Linhas, {"Referencia"}, Ultimos, {"Referencia"}, "U", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "U", {"UltimoId"}),
    Vigente = Table.AddColumn(Expande, "Vigente", each [IdValidacao] = [UltimoId], type logical),
    Remove = Table.RemoveColumns(Vigente, {"UltimoId"})
in
    Remove
