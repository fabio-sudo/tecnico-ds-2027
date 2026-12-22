let
    Fonte = fnTabelaBase("tbAulaCapacidade"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"CodigoAula", type text}, {"IdCapacidade", type text}, {"Avaliada", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [CodigoAula] <> null)
in
    Linhas
