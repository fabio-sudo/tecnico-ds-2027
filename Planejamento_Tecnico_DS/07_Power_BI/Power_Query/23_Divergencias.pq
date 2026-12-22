let
    Fonte = fnTabelaBase("tbDivergencias"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"Id", type text}, {"Tema", type text}, {"Descricao", type text}, {"Fontes", type text}, {"Impacto", type text}, {"Encaminhamento", type text}, {"Situacao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [Id] <> null)
in
    Linhas
