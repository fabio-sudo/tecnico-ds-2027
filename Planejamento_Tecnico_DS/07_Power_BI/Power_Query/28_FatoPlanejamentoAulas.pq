// Linha de base do planejamento: uma linha por encontro presencial ou bloco não presencial (UC x semestre).
let
    Fonte = fnTabelaCronograma("tbCronogramaOriginal"),
    Linhas = Table.SelectRows(Fonte, each [CodigoAula] <> null),
    Tipos = Table.TransformColumnTypes(Linhas, {
        {"CodigoEncontro", type text}, {"CodigoAula", type text}, {"SequenciaUC", Int64.Type},
        {"NumeroAula", Int64.Type}, {"Variante", type text}, {"Semestre", Int64.Type}, {"SemanaLetiva", Int64.Type},
        {"DiaSemana", type text}, {"DataPrevista", type date}, {"DataSimulada", type date},
        {"SituacaoData", type text}, {"SiglaUC", type text}, {"Modalidade", type text}, {"Tema", type text},
        {"HorasPrevistas", type number}, {"IdSA", type text}, {"AtividadePrincipal", type text},
        {"Entregavel", type text}, {"Alocacao", type text}, {"CaminhoMaterial", type text}}),
    // Data usada nos visuais: a oficial quando existir; senão, a simulada.
    DataReferencia = Table.AddColumn(Tipos, "DataReferencia",
        each if [DataPrevista] <> null then [DataPrevista] else [DataSimulada], type date),
    Renomeia = Table.RenameColumns(DataReferencia, {{"SiglaUC", "IdUC"}}),
    // As colunas de horas acumuladas são calculadas por medida (evita dupla contagem).
    Remove = Table.RemoveColumns(Renomeia, {"HorasAcumuladasUC", "HorasAcumuladasCurso", "UnidadeCurricular",
        "Modulo", "StatusExecucao", "Observacoes", "Avaliacao"}, MissingField.Ignore)
in
    Remove
