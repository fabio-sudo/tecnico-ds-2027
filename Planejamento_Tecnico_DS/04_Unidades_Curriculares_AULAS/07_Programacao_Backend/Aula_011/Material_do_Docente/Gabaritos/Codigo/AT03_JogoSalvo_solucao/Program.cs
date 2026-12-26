using System.Text.Json;
using AT03_JogoSalvo_solucao.Saves;

// AT03 - O jogo que lembra

string caminho = "../../../saves.json";   // na pasta do projeto

string lido = File.ReadAllText(caminho);
List<JogoSalvo> saves = JsonSerializer.Deserialize<List<JogoSalvo>>(lido)
    ?? new List<JogoSalvo>();

Console.WriteLine("JOGOS SALVOS");

foreach (JogoSalvo save in saves)
{
    save.PassarDeFase();   // todo mundo jogou hoje
    Console.WriteLine($"{save.Jogador,-8}fase {save.Fase}, zerado: {save.Zerado}");
}

JsonSerializerOptions formato = new JsonSerializerOptions();
formato.WriteIndented = true;

string texto = JsonSerializer.Serialize(saves, formato);
File.WriteAllText(caminho, texto);
