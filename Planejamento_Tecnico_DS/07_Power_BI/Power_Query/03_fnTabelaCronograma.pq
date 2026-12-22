// Função auxiliar: lê uma tabela do cronograma (o nome termina com a variante, ex.: tbCronogramaOriginal3S).
(nome as text) as table =>
let
    Origem = Excel.Workbook(File.Contents(CaminhoCronograma), null, true),
    Tabela = Origem{[Item = nome & Variante, Kind = "Table"]}[Data]
in
    Tabela
