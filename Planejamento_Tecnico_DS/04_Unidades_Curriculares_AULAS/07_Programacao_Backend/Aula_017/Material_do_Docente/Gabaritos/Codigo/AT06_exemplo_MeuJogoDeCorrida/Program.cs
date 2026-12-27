using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<string> pistas = new List<string> { "Praia", "Cidade", "Montanha" };
DateTime ultimaCorrida = DateTime.Today.AddDays(-1);

app.MapGet("/", () => "Este é o site do meu jogo de corrida.");
app.MapGet("/recorde", () => "Meu recorde é 1 minuto e 52 segundos.");
app.MapGet("/pistas", () => pistas);
app.MapGet("/ultima-corrida", () => $"Última corrida: {ultimaCorrida.Humanize()}.");

app.Run();
