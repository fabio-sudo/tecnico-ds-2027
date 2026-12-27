// AT08 — Complete o servidor do Time Azul.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Depois, execute e teste no navegador.

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<Jogador> elenco = new List<Jogador>
{
    new Jogador("Lia", "Gol", 0),
    new Jogador("Bia", "Pivô", 5),
    new Jogador("Caio", "Ala", 3)
};

// 1. A página de entrada
//app.MapGet("/", () => "Este é o site do Time Azul.");
//app.MapGet("Este é o site do Time Azul.", () => "/");

// 2. O placar, em http://localhost:5080/placar
//app.MapPost("/placar", () => "Azul 3 x 1 Verde");
//app.MapGet("/placar", () => "Azul 3 x 1 Verde");

// 3. A lista do elenco, em JSON
//app.MapGet("/jogadores", () => elenco);
//app.MapGet("/jogadores", () => "elenco");

// 4. Quem fez mais gols
//app.MapGet("/artilheiro", () => elenco.OrderBy(jogador => jogador.Gols).First());
//app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());

app.Run();
