let
    Fonte = fnTabelaBase("tbDimStatus"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdStatus", type text}, {"Status", type text}, {"TipoStatus", type text}, {"Ordem", Int64.Type}, {"Descricao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdStatus] <> null)
in
    Linhas
