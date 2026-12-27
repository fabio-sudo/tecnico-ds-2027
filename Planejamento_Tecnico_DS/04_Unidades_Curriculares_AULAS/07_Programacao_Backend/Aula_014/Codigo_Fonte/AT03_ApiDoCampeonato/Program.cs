using AT03_ApiDoCampeonato.Jogadores;
using AT03_ApiDoCampeonato.Paginas;
using AT03_ApiDoCampeonato.Servidor;

// A API do campeonato: a mesma turma da Aula 13, agora com um endereço para cada ficha de jogador.
// Hoje é só ligar e conversar com ela pelo Postman. Escrever uma API começa na Aula 17.

const string Endereco = "http://localhost:5080";

WebApplicationBuilder preparo = WebApplication.CreateSlimBuilder(args);
preparo.Logging.ClearProviders();
preparo.WebHost.UseUrls(Endereco);
preparo.Services.ConfigureHttpJsonOptions(Json.Configurar);
WebApplication servidor = preparo.Build();

// As fichas ficam na memória: ao ligar de novo, tudo volta ao começo. Pode errar sem medo.
Cadastro cadastro = new Cadastro(Path.Combine(servidor.Environment.ContentRootPath, "jogadores.json"));
ListaDePedidos lista = new ListaDePedidos("API DO CAMPEONATO", Endereco + "/api/jogadores");

servidor.Use(lista.Anotar);
servidor.UseStatusCodePages(Avisos.Escrever);   // 404 e 405 com uma explicação
servidor.Use(Avisos.TratarErros);               // 400, 404 e 415 que o nosso código lança
servidor.UseStaticFiles();                      // o estilo e os escudos da página

// A página, para ver o efeito dos pedidos no navegador
servidor.MapGet("/", (HttpContext conversa) =>
{
    lista.Explicar(conversa, "montou a página da artilharia");
    return Results.Content(PaginaDaArtilharia.Montar(cadastro.Listar(null, null)), "text/html; charset=utf-8");
});

// GET: ver a lista, inteira ou filtrada
servidor.MapGet("/api/jogadores", (HttpContext conversa, string? time, string? posicao) =>
{
    List<Jogador> jogadores = cadastro.Listar(time, posicao);
    lista.Explicar(conversa, $"mostrou {jogadores.Count} de {cadastro.Quantos}");
    return Results.Ok(jogadores);
});

// GET: ver uma ficha
servidor.MapGet("/api/jogadores/{id:int}", (HttpContext conversa, int id) =>
{
    Jogador jogador = cadastro.Buscar(id);
    lista.Explicar(conversa, $"mostrou a ficha {id}");
    return Results.Ok(jogador);
});

// POST: criar uma ficha nova. Quem dá o número é o servidor
servidor.MapPost("/api/jogadores", async (HttpContext conversa) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador novo = cadastro.Criar(ficha);
    lista.Explicar(conversa, $"criou a ficha {novo.Id}");
    return Results.Created($"/api/jogadores/{novo.Id}", novo);
});

// PUT: trocar a ficha inteira. O que não veio no corpo se perde
servidor.MapPut("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador trocado = cadastro.TrocarTudo(id, ficha);
    lista.Explicar(conversa, $"trocou a ficha {id} inteira");
    return Results.Ok(trocado);
});

// PATCH: trocar só o que veio no corpo
servidor.MapPatch("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador trocado = cadastro.TrocarParte(id, ficha);
    lista.Explicar(conversa, $"trocou só {ficha.DizerCampos()} na ficha {id}");
    return Results.Ok(trocado);
});

// DELETE: apagar uma ficha
servidor.MapDelete("/api/jogadores/{id:int}", (HttpContext conversa, int id) =>
{
    cadastro.Apagar(id);
    lista.Explicar(conversa, $"apagou a ficha {id}");
    return Results.NoContent();
});

// OPTIONS: dizer o que este endereço aceita
servidor.MapMethods("/api/jogadores", ["OPTIONS"], (HttpContext conversa) => Opcoes(conversa, "GET, POST, OPTIONS"));
servidor.MapMethods("/api/jogadores/{id:int}", ["OPTIONS"], (HttpContext conversa) => Opcoes(conversa, "GET, PUT, PATCH, DELETE, OPTIONS"));

try
{
    servidor.Run();
}
catch (IOException)
{
    Console.WriteLine("Já existe um servidor ligado neste endereço, talvez o site da Aula 13. Feche a outra janela e execute de novo.");
}

IResult Opcoes(HttpContext conversa, string metodos)
{
    conversa.Response.Headers.Allow = metodos;
    lista.Explicar(conversa, "disse o que aceita");
    return Results.NoContent();
}
