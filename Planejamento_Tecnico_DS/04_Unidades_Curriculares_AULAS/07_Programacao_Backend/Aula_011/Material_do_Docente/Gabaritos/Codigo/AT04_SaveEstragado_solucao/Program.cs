using System.Text.Json;
using AT04_SaveEstragado_solucao.Saves;

// AT03 - O jogo que lembra

string caminho = "../../../saves.json";   // na pasta do projeto

List<JogoSalvo> saves = new List<JogoSalvo>();

try
{
    string lido = File.ReadAllText(caminho);
    saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido) ?? saves;
}
catch (JsonException erro)
{
    Console.WriteLine($"O arquivo parou na linha {erro.LineNumber + 1}.");
    File.Copy(caminho, "../../../saves_com_erro.json", true);   // guarda uma cópia
}

Console.WriteLine("JOGOS SALVOS");

foreach (JogoSalvo save in saves)
{
    save.PassarDeFase();   // todo mundo jogou hoje
    save.GanharMoedas(10);
    Console.WriteLine($"{save.Jogador,-8}fase {save.Fase}, zerado: {save.Zerado}, {save.Moedas} moedas");
}

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(saves, formato);
File.WriteAllText(caminho, texto);
