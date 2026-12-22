let
    Fonte = fnTabelaBase("tbDimUnidadeCurricular"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdUC", type text}, {"Ordem", Int64.Type}, {"UnidadeCurricular", type text}, {"IdModulo", type text}, {"CargaHoraria", type number}, {"PaginaInicial", Int64.Type}, {"PaginaFinal", Int64.Type}, {"Objetivo", type text}, {"Pasta", type text}, {"StatusPlanoEnsino", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdUC] <> null)
in
    Linhas
