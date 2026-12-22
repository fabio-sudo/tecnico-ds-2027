// Cópia de trabalho do docente: uma linha por aula; datas e horas atualizadas e execução.
let
    Fonte = fnTabelaCronograma("tbCronogramaAtualizado"),
    Linhas = Table.SelectRows(Fonte, each [CodigoAula] <> null),
    Seleciona = Table.SelectColumns(Linhas, {"CodigoAula", "SiglaUC", "Semestre", "Modalidade", "DataPrevista",
        "DataSimulada", "HorasPrevistas", "DataRealizada", "HorasRealizadas", "StatusExecucao", "MotivoAlteracao",
        "Observacoes", "CaminhoMaterial"}),
    Tipos = Table.TransformColumnTypes(Seleciona, {
        {"CodigoAula", type text}, {"SiglaUC", type text}, {"Semestre", Int64.Type}, {"Modalidade", type text},
        {"DataPrevista", type date}, {"DataSimulada", type date}, {"HorasPrevistas", type number},
        {"DataRealizada", type date}, {"HorasRealizadas", type number}, {"StatusExecucao", type text},
        {"MotivoAlteracao", type text}, {"Observacoes", type text}, {"CaminhoMaterial", type text}}),
    DataAtual = Table.AddColumn(Tipos, "DataPrevistaAtual",
        each if [DataPrevista] <> null then [DataPrevista] else [DataSimulada], type date),
    Status = Table.ReplaceValue(DataAtual, null, "Prevista", Replacer.ReplaceValue, {"StatusExecucao"}),
    Renomeia = Table.RenameColumns(Status, {{"SiglaUC", "IdUC"}, {"HorasPrevistas", "HorasPrevistasAtual"}})
in
    Renomeia
