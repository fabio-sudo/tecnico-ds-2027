// Função auxiliar: lê uma tabela do Excel da base pelo nome.
(nome as text) as table =>
let
    Origem = Excel.Workbook(File.Contents(CaminhoBase), null, true),
    Tabela = Origem{[Item = nome, Kind = "Table"]}[Data]
in
    Tabela
