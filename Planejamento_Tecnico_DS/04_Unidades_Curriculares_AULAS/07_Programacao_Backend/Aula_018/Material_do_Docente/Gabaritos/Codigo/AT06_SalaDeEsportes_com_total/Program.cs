using AT04_SalaDeEsportes.Materiais;
using AT04_SalaDeEsportes.Paginas;
using AT04_SalaDeEsportes.Prova;
using AT04_SalaDeEsportes.Servidor;

// A sala de esportes da escola. Na prova é só ligar e conversar com ela, pelo Postman, pelo Insomnia ou pelo Pedidos.http.
// Comece no navegador, em http://localhost:5080, com o seu nome e a letra do seu cartão.

const string Endereco = "http://localhost:5080";

var builder = WebApplication.CreateBuilder(args);
builder.Logging.ClearProviders();
builder.WebHost.UseUrls(Endereco);
builder.Services.ConfigureHttpJsonOptions(Json.Configurar);
var app = builder.Build();

// Os materiais ficam na memória: ao ligar de novo, tudo volta ao começo.
Cadastro cadastro = new Cadastro(Path.Combine(app.Environment.ContentRootPath, "materiais.json"));
Comprovante comprovante = new Comprovante(app.Environment.ContentRootPath, Endereco);

app.Use(comprovante.Anotar);                 // cada pedido à API vai para o comprovante
app.UseStatusCodePages(Avisos.Escrever);     // 404 e 405 com uma explicação
app.Use(Avisos.TratarErros);                 // 400, 404 e 415 que o nosso código lança
app.UseStaticFiles();                        // o estilo das páginas

// As páginas, para o navegador
app.MapGet("/", () => Pagina(PaginaDaSala.Montar(comprovante, cadastro.Listar(null, null))));
app.MapGet("/comprovante", () => Pagina(PaginaDoComprovante.Montar(comprovante)));
app.MapPost("/comecar", async (HttpRequest pedido) =>
{
    IFormCollection dados = await pedido.ReadFormAsync();
    comprovante.Comecar(dados["nome"].ToString(), dados["cartao"].ToString());
    return Results.Redirect("/");
});

// A API: a lista, uma ficha, criar, trocar tudo, trocar um pedaço e apagar
app.MapGet("/api/materiais", (string? esporte, string? armario) => cadastro.Listar(esporte, armario));
app.MapGet("/api/materiais/{id:int}", (int id) => cadastro.Buscar(id));
app.MapGet("/api/total", () => cadastro.Listar(null, null).Sum(material => material.Quantidade));
app.MapPost("/api/materiais", async (HttpRequest pedido) =>
{
    Material novo = cadastro.Criar(await Corpo.Ler(pedido));
    return Results.Created($"/api/materiais/{novo.Id}", novo);
});
app.MapPut("/api/materiais/{id:int}", async (HttpRequest pedido, int id) => cadastro.TrocarTudo(id, await Corpo.Ler(pedido)));
app.MapPatch("/api/materiais/{id:int}", async (HttpRequest pedido, int id) => cadastro.TrocarParte(id, await Corpo.Ler(pedido)));
app.MapDelete("/api/materiais/{id:int}", (int id) =>
{
    cadastro.Apagar(id);
    return Results.NoContent();
});

try
{
    app.Run();
}
catch (IOException)
{
    Console.WriteLine("Já existe um servidor ligado neste endereço, talvez o de outra aula. Feche a outra janela e execute de novo.");
}

IResult Pagina(string html)
{
    return Results.Content(html, "text/html; charset=utf-8");
}
