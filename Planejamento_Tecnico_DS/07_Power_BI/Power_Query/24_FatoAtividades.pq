let
    Fonte = fnTabelaBase("tbFatoAtividades"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdAtividade", type text}, {"CodigoAula", type text}, {"IdUC", type text}, {"IdSA", type text}, {"TipoAtividade", type text}, {"Descricao", type text}, {"StatusProducao", type text}, {"Caminho", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdAtividade] <> null)
in
    Linhas
