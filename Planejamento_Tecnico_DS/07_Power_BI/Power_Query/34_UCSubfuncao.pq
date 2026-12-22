let
    Fonte = fnTabelaBase("tbUCSubfuncao"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdUC", type text}, {"Subfuncao", type text}, {"Justificativa", type text}, {"Situacao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdUC] <> null)
in
    Linhas
