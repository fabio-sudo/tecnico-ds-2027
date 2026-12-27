var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<Jogador> elenco = new List<Jogador>
{
    new Jogador("Lia", "Gol", 0),
    new Jogador("Bia", "Pivô", 5),
    new Jogador("Caio", "Ala", 3)
};

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");
app.MapGet("/jogadores", () => elenco);
app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());
app.MapStaticAssets();

app.Run();
