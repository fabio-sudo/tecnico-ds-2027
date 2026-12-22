// Calendário de 2027 e 2028 com os dias não letivos do cronograma.
let
    Origem = Excel.Workbook(File.Contents(CaminhoCronograma), null, true),
    NaoLetivo = Table.TransformColumnTypes(Origem{[Item = "tbNaoLetivo", Kind = "Table"]}[Data], {{"Data", type date}}),
    Inicio = #date(2027, 1, 1),
    Fim = #date(2028, 12, 31),
    Datas = List.Dates(Inicio, Duration.Days(Fim - Inicio) + 1, #duration(1, 0, 0, 0)),
    Tabela = Table.TransformColumnTypes(Table.FromList(Datas, Splitter.SplitByNothing(), {"Data"}), {{"Data", type date}}),
    Ano = Table.AddColumn(Tabela, "Ano", each Date.Year([Data]), Int64.Type),
    Mes = Table.AddColumn(Ano, "Mes", each Date.Month([Data]), Int64.Type),
    NomeMes = Table.AddColumn(Mes, "NomeMes", each Text.Proper(Date.MonthName([Data], "pt-BR")), type text),
    AnoMes = Table.AddColumn(NomeMes, "AnoMes", each Date.ToText([Data], "yyyy-MM"), type text),
    DiaNum = Table.AddColumn(AnoMes, "DiaSemanaNumero", each Date.DayOfWeek([Data], Day.Monday) + 1, Int64.Type),
    Dia = Table.AddColumn(DiaNum, "DiaSemana",
        each {"Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"}{Date.DayOfWeek([Data], Day.Monday)}, type text),
    SemMes = Table.AddColumn(Dia, "SemanaDoMes", each Date.WeekOfMonth([Data], Day.Monday), Int64.Type),
    Semana = Table.AddColumn(SemMes, "InicioSemana", each Date.StartOfWeek([Data], Day.Monday), type date),
    Junta = Table.NestedJoin(Semana, {"Data"}, NaoLetivo, {"Data"}, "NL", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "NL", {"Descricao", "Tipo"}, {"DescricaoNaoLetivo", "TipoNaoLetivo"}),
    TiposNL = Table.TransformColumnTypes(Expande, {{"DescricaoNaoLetivo", type text}, {"TipoNaoLetivo", type text}}),
    Util = Table.AddColumn(TiposNL, "EhDiaUtil", each [DiaSemanaNumero] <= 5, type logical),
    NaoLet = Table.AddColumn(Util, "EhNaoLetivo", each [DescricaoNaoLetivo] <> null, type logical),
    Ordena = Table.Sort(NaoLet, {{"Data", Order.Ascending}})
in
    Ordena
