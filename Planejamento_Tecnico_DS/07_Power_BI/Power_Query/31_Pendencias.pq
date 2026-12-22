let
    Fonte = fnTabelaBase("tbPendencias"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"Id", type text}, {"Informacao", type text}, {"NecessariaPara", type text}, {"QuemFornece", type text}, {"ImpactoSeFaltar", type text}, {"Situacao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [Id] <> null)
in
    Linhas
