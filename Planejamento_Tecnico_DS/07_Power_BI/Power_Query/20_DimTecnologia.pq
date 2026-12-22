let
    Fonte = fnTabelaBase("tbDimTecnologia"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdTecnologia", type text}, {"Tecnologia", type text}, {"Categoria", type text}, {"Classificacao", type text}, {"UCs", type text}, {"RelacaoPlano", type text}, {"Versao", type text}, {"LicencaSuporte", type text}, {"URL", type text}, {"Verificacao", type text}, {"DataVerificacao", type date}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdTecnologia] <> null)
in
    Linhas
