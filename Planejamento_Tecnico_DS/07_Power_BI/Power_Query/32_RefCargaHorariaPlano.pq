let
    Fonte = fnTabelaBase("tbRefCargaHorariaPlano"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"Variante", type text}, {"IdUC", type text}, {"Semestre", Int64.Type}, {"HorasPresenciais", type number}, {"HorasNaoPresenciais", type number}, {"Fonte", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [Variante] <> null)
in
    Linhas
