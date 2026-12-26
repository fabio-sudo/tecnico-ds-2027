using System.Text.Json;
using AT06_PainelDaOficina_solucao.Ordens;

// AT06 - O painel da oficina (complementar)
// O ordens.json foi gravado pelo sistema da oficina. Este é outro programa.

string lido = File.ReadAllText("../../../ordens.json");
List<OrdemLida> ordens = JsonSerializer.Deserialize<List<OrdemLida>>(lido)
    ?? new List<OrdemLida>();

Console.WriteLine($"Ordens no arquivo: {ordens.Count}");

List<OrdemLida> pendentes = ordens.Where(ordem => ordem.Status != "Concluida").ToList();

var painel = new
{
    Ordens = ordens.Count,
    Pendentes = pendentes.Count,
    MinutosQueFaltam = pendentes.Sum(ordem => ordem.CalcularMinutos()),
    PorTecnico = pendentes
        .Where(ordem => ordem.Tecnico != "")
        .GroupBy(ordem => ordem.Tecnico)
        .Select(monte => new { Tecnico = monte.Key, Ordens = monte.Count() })
        .ToList()
};

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(painel, formato);
File.WriteAllText("../../../painel.json", texto);
Console.WriteLine(texto);
