let
    Fonte = fnTabelaBase("tbDimModulo"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdModulo", type text}, {"Modulo", type text}, {"Ordem", Int64.Type}, {"CargaHoraria", type number}, {"Origem", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdModulo] <> null)
in
    Linhas
