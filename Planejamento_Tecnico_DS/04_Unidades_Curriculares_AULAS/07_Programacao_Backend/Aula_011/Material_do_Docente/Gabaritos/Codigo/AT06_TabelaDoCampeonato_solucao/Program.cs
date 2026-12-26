using System.Text.Json;
using AT06_TabelaDoCampeonato_solucao.Times;

// AT06 - A tabela que veio de outro programa (complementar)
// Abra o campeonato.json. Que classe combina com ele?

string caminho = "../../../campeonato.json";

string lido = File.ReadAllText(caminho);
List<TimeNaTabela> times = JsonSerializer.Deserialize<List<TimeNaTabela>>(lido)
    ?? new List<TimeNaTabela>();

List<TimeNaTabela> tabela = times
    .OrderByDescending(time => time.Pontos)
    .ThenByDescending(time => time.Saldo)
    .ToList();

Console.WriteLine("CLASSIFICAÇÃO");

foreach (TimeNaTabela time in tabela)
{
    Console.WriteLine($"{time.Nome,-14}{time.Pontos,3} pontos, saldo {time.Saldo}");
}

var lideres = tabela.Take(3).Select(time => new { time.Nome, time.Pontos }).ToList();

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;
File.WriteAllText("../../../lideres.json", JsonSerializer.Serialize(lideres, formato));
