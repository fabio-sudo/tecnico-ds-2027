let
    Fonte = fnTabelaBase("tbFatoMateriais"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdMaterial", type text}, {"CodigoAula", type text}, {"IdUC", type text}, {"IdTipoMaterial", type text}, {"Aplicavel", type text}, {"StatusProducao", type text}, {"Versao", type text}, {"DataAtualizacao", type date}, {"Responsavel", type text}, {"Caminho", type text}, {"Observacao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdMaterial] <> null)
in
    Linhas
