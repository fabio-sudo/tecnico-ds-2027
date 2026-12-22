let
    Fonte = fnTabelaBase("tbAtividadeCapacidade"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdAtividade", type text}, {"IdCapacidade", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdAtividade] <> null)
in
    Linhas
