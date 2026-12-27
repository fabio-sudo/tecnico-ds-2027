using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<Jogador> elenco = new List<Jogador>
{
    new Jogador("Lia", "Gol", 0),
    new Jogador("Bia", "Pivô", 5),
    new Jogador("Caio", "Ala", 3)
};

DateTime ultimoJogo = DateTime.Today.AddDays(-3);

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");
app.MapGet("/jogadores", () => elenco);
app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());
app.MapGet("/ultimo-jogo", () => $"Último jogo: {ultimoJogo.Humanize()}");
app.MapGet("/narrador", () => $"Azul {3.ToWords()}, Verde {1.ToWords()}!");

app.Run();
