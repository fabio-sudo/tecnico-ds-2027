using System.Text.Json;
using Exemplo_LeiturasDaPrensa.Sensores;

// Exemplo: as leituras que o sensor da PRENSA-02 gravou
// O programa do sensor é outro. O arquivo leituras.json é a conversa entre os dois.

string lido = File.ReadAllText("../../../leituras.json");
List<Leitura> leituras = JsonSerializer.Deserialize<List<Leitura>>(lido)
    ?? new List<Leitura>();

int limite = 80;   // da placa da PRENSA-02, em °C
List<Leitura> acima = leituras.Where(leitura => leitura.Temperatura > limite).ToList();

Console.WriteLine($"Leituras: {leituras.Count}");

foreach (Leitura leitura in acima)
{
    Console.WriteLine($"{leitura.Hora}  {leitura.Temperatura} °C, acima de {limite}");
}

// um resumo para outro programa ler: o tipo anônimo vai para o arquivo
var resumo = new { Maquina = "PRENSA-02", Leituras = leituras.Count, Acima = acima.Count };

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;
File.WriteAllText("../../../resumo.json", JsonSerializer.Serialize(resumo, formato));
