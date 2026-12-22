// Dimensão de aulas derivada do cronograma atualizado (inclui reposições que o docente acrescentar).
let
    Fonte = FatoExecucaoAulas,
    Seleciona = Table.SelectColumns(Fonte, {"CodigoAula", "IdUC", "Semestre", "Modalidade", "CaminhoMaterial"}),
    Plan = Table.SelectColumns(FatoPlanejamentoAulas, {"CodigoAula", "NumeroAula", "SequenciaUC", "Tema", "IdSA"}),
    Junta = Table.NestedJoin(Seleciona, {"CodigoAula"}, Plan, {"CodigoAula"}, "P", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "P", {"NumeroAula", "SequenciaUC", "Tema", "IdSA"}),
    Unicas = Table.Distinct(Expande, {"CodigoAula"}),
    Tipos = Table.TransformColumnTypes(Unicas, {{"NumeroAula", Int64.Type}, {"SequenciaUC", Int64.Type},
        {"Tema", type text}, {"IdSA", type text}}),
    Rotulo = Table.AddColumn(Tipos, "Aula", each [CodigoAula] & " · " & (if [Tema] = null then "" else [Tema]),
        type text)
in
    Rotulo
