let
    Fonte = fnTabelaBase("tbAulaConhecimento"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"CodigoAula", type text}, {"IdConhecimento", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [CodigoAula] <> null)
in
    Linhas
