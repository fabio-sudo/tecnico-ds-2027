using System.Text.Json;
using AT06_PainelDaOficina.Ordens;

// AT06 - O painel da oficina (complementar)
// O ordens.json foi gravado pelo sistema da oficina. Este é outro programa.

string lido = File.ReadAllText("../../../ordens.json");
List<OrdemLida> ordens = JsonSerializer.Deserialize<List<OrdemLida>>(lido)
    ?? new List<OrdemLida>();

Console.WriteLine($"Ordens no arquivo: {ordens.Count}");
