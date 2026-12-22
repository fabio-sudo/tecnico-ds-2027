let
    Fonte = fnTabelaBase("tbFatoAvaliacoes"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdRegistro", type text}, {"CodigoAluno", type text}, {"IdSA", type text}, {"IdCriterio", type text}, {"IdCapacidade", type text}, {"TipoAvaliacao", type text}, {"Instrumento", type text}, {"Data", type date}, {"Resultado", type text}, {"Nivel", Int64.Type}, {"Recuperacao", type text}, {"Observacao", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdRegistro] <> null)
in
    Linhas
