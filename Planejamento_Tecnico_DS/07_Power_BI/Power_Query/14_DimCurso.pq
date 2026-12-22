let
    Fonte = fnTabelaBase("tbDimCurso"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdCurso", type text}, {"Curso", type text}, {"Eixo", type text}, {"Area", type text}, {"Segmento", type text}, {"NivelQualificacao", Int64.Type}, {"CBO", type text}, {"CargaHorariaTotal", type number}, {"Objetivo", type text}, {"Fonte", type text}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [IdCurso] <> null)
in
    Linhas
