let
    Fonte = fnTabelaBase("tbDimConhecimento"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdConhecimento", type text}, {"IdUC", type text}, {"Codigo", type text}, {"Nivel", Int64.Type}, {"IdConhecimentoPai", type text}, {"Conhecimento", type text}, {"Pagina", Int64.Type}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdConhecimento] <> null)
in
    Linhas
