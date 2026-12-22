let
    Fonte = fnTabelaBase("tbDimCriterio"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdCriterio", type text}, {"IdSA", type text}, {"IdUC", type text}, {"TipoCriterio", type text}, {"Criterio", type text}, {"Instrumentos", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdCriterio] <> null)
in
    Linhas
