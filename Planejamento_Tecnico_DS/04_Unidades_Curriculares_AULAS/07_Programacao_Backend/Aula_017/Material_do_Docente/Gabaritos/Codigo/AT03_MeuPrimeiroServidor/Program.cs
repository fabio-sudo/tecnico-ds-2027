var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");

app.Run();
