let
    Fonte = fnTabelaBase("tbDimSituacaoAprendizagem"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdSA", type text}, {"IdUC", type text}, {"Titulo", type text}, {"Estrategia", type text}, {"CargaHoraria", type number}, {"AulaInicial", Int64.Type}, {"AulaFinal", Int64.Type}, {"StatusProducao", type text}, {"Desafio", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdSA] <> null)
in
    Linhas
