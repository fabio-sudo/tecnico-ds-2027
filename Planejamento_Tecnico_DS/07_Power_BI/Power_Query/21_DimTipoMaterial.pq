let
    Fonte = fnTabelaBase("tbDimTipoMaterial"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdTipoMaterial", type text}, {"TipoMaterial", type text}, {"ArquivoOuPasta", type text}, {"Publico", type text}, {"Obrigatorio", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdTipoMaterial] <> null)
in
    Linhas
