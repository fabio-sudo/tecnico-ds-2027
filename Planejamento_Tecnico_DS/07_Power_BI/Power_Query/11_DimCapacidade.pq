let
    Fonte = fnTabelaBase("tbDimCapacidade"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdCapacidade", type text}, {"IdUC", type text}, {"Tipo", type text}, {"Numero", Int64.Type}, {"Capacidade", type text}, {"Pagina", Int64.Type}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdCapacidade] <> null)
in
    Linhas
