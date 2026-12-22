let
    Fonte = fnTabelaBase("tbHistoricoAlteracoes"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdAlteracao", type text}, {"Data", type date}, {"Item", type text}, {"Alteracao", type text}, {"Motivo", type text}, {"Responsavel", type text}, {"Versao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdAlteracao] <> null)
in
    Linhas
