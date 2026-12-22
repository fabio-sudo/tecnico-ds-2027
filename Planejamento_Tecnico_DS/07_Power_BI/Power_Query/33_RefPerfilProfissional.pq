let
    Fonte = fnTabelaBase("tbRefPerfilProfissional"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"Nivel", type text}, {"Codigo", type text}, {"Funcao", type text}, {"CodigoPai", type text}, {"Texto", type text}, {"Pagina", Int64.Type}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [Nivel] <> null)
in
    Linhas
