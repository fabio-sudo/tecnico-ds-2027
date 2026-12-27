var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/placar", () =>
{
    Console.WriteLine("  >>> O framework chamou o meu código.");
    return "Azul 3 x 1 Verde";
});

Console.WriteLine("Vou ligar. Daqui em diante, quem manda é o framework.");
app.Run();
Console.WriteLine("Esta linha só aparece quando o servidor desliga.");
