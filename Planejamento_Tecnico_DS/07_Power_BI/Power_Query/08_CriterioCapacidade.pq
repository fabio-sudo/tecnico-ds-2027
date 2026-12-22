let
    Fonte = fnTabelaBase("tbCriterioCapacidade"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdCriterio", type text}, {"IdCapacidade", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdCriterio] <> null)
in
    Linhas
