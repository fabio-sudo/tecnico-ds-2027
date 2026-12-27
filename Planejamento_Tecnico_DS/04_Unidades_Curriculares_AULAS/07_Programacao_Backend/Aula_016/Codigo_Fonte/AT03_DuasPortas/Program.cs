using System.Xml.Linq;
using AT03_DuasPortas.Campeonato;
using AT03_DuasPortas.Paginas;
using AT03_DuasPortas.Servidor;

// O mesmo campeonato, com duas portas de entrada: a API antiga, com endereços mal desenhados, e a nova, no estilo REST.
// Os dados e o cadastro são os mesmos. Só muda o desenho dos endereços.

const string Endereco = "http://localhost:5080";

WebApplicationBuilder preparo = WebApplication.CreateSlimBuilder(args);
preparo.Logging.ClearProviders();
preparo.WebHost.UseUrls(Endereco);
preparo.Services.ConfigureHttpJsonOptions(Json.Configurar);
WebApplication servidor = preparo.Build();

// As fichas ficam na memória: ao ligar de novo, tudo volta ao começo. Pode errar sem medo.
Cadastro cadastro = new Cadastro(Path.Combine(servidor.Environment.ContentRootPath, "Dados"));
ListaDePedidos lista = new ListaDePedidos("API DO CAMPEONATO: DUAS PORTAS", Endereco);

servidor.Use(lista.Anotar);
servidor.UseStatusCodePages(Avisos.Escrever);   // 404 e 405 com uma explicação
servidor.Use(Avisos.TratarErros);               // os erros de quem pediu e os do servidor
servidor.UseStaticFiles();                      // o estilo da página

// A página para gente: os endereços da API antiga
servidor.MapGet("/", (HttpContext conversa) =>
{
    lista.Explicar(conversa, "montou a página da API antiga");
    return Results.Content(PaginaDaApiAntiga.Montar(cadastro.Quantos), "text/html; charset=utf-8");
});

// ============================================================ A API ANTIGA: a ação está escrita no endereço
servidor.MapGet("/antiga/listarTimes", (HttpContext conversa) => Mostrar(conversa, "listou os times", cadastro.ListarTimes()));

servidor.MapGet("/antiga/time", (HttpContext conversa, int numero) =>
{
    try
    {
        return Mostrar(conversa, $"mostrou o time {numero}", cadastro.BuscarTime(numero));
    }
    catch (ErroDoPedido erro)
    {
        // Um defeito comum em API antiga: deu errado, mas o código diz que deu certo
        lista.Explicar(conversa, "não achou, mas disse 200");
        return Results.Ok(new { erro = erro.Message });
    }
});

servidor.MapGet("/antiga/jogadoresDoTime{numero:int}", (HttpContext conversa, int numero) =>
    Mostrar(conversa, $"listou os jogadores do time {numero}", cadastro.JogadoresDoTime(numero, null)));

servidor.MapGet("/antiga/buscarGoleiros", (HttpContext conversa) => Mostrar(conversa, "listou os goleiros", cadastro.Listar(null, "Gol")));

servidor.MapPost("/antiga/salvarJogador", async (HttpContext conversa) =>
{
    Jogador novo = cadastro.Criar(await Corpo.LerUma(conversa.Request));
    return Mostrar(conversa, $"criou a ficha {novo.Id}", novo);
});

servidor.MapGet("/antiga/mudarPosicao", (HttpContext conversa, int jogador, string posicao) =>
    Mostrar(conversa, $"MUDOU a ficha {jogador}", cadastro.TrocarParte(jogador, new FichaRecebida { Posicao = posicao })));

servidor.MapGet("/antiga/apagarJogador", (HttpContext conversa, int numero) =>
{
    cadastro.Apagar(numero);
    lista.Explicar(conversa, $"APAGOU a ficha {numero}");
    return Results.Ok(new { aviso = $"Ficha {numero} apagada." });
});

servidor.MapGet("/antiga/timesEmXml", (HttpContext conversa) =>
{
    lista.Explicar(conversa, "listou os times, em XML");
    return Results.Text(Xml.Escrever(Xml.Montar(cadastro.ListarTimes())), "application/xml; charset=utf-8");
});

// ============================================================ A API NOVA: o endereço diz a coisa, o método diz a ação
servidor.MapGet("/api/times", (HttpContext conversa) =>
{
    Filtros.Conferir(conversa.Request);
    return Mostrar(conversa, "listou os times", cadastro.ListarTimes());
});

servidor.MapGet("/api/times/{id:int}", (HttpContext conversa, int id) => Mostrar(conversa, $"mostrou o time {id}", cadastro.BuscarTime(id)));

servidor.MapGet("/api/times/{id:int}/jogadores", (HttpContext conversa, int id, string? posicao) =>
{
    Filtros.Conferir(conversa.Request, "posicao");
    return Mostrar(conversa, $"listou os jogadores do time {id}", cadastro.JogadoresDoTime(id, posicao));
});

servidor.MapGet("/api/jogadores", (HttpContext conversa, string? time, string? posicao) =>
{
    Filtros.Conferir(conversa.Request, "time", "posicao");
    List<Jogador> jogadores = cadastro.Listar(time, posicao);
    return Mostrar(conversa, $"listou {jogadores.Count} de {cadastro.Quantos} fichas", jogadores);
});

servidor.MapGet("/api/jogadores/{id:int}", (HttpContext conversa, int id) => Mostrar(conversa, $"mostrou a ficha {id}", cadastro.Buscar(id)));

servidor.MapPost("/api/jogadores", async (HttpContext conversa) =>
{
    List<Jogador> novos = cadastro.CriarTodos(await Corpo.Ler(conversa.Request));

    if (novos.Count > 1)
    {
        return Mostrar(conversa, $"criou {novos.Count} fichas", novos, 201);
    }

    conversa.Response.Headers.Location = $"/api/jogadores/{novos[0].Id}";
    return Mostrar(conversa, $"criou a ficha {novos[0].Id}", novos[0], 201);
});

servidor.MapPut("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    Jogador trocado = cadastro.TrocarTudo(id, await Corpo.LerUma(conversa.Request));
    return Mostrar(conversa, $"trocou a ficha {id} inteira", trocado);
});

servidor.MapPatch("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    FichaRecebida ficha = await Corpo.LerUma(conversa.Request);
    Jogador trocado = cadastro.TrocarParte(id, ficha);
    return Mostrar(conversa, $"trocou só {ficha.DizerCampos()} na ficha {id}", trocado);
});

servidor.MapDelete("/api/jogadores/{id:int}", (HttpContext conversa, int id) =>
{
    cadastro.Apagar(id);
    lista.Explicar(conversa, $"apagou a ficha {id}");
    return Results.NoContent();
});

// ============================================================ O serviço mais antigo de todos: SOAP, um endereço só para tudo
servidor.MapPost("/servico", async (HttpContext conversa) =>
{
    string acao = "nada";

    try
    {
        XElement pedido = Envelope.Abrir(await new StreamReader(conversa.Request.Body).ReadToEndAsync());
        acao = pedido.Name.LocalName;
        XElement resposta = Envelope.Atender(pedido, cadastro);
        lista.Explicar(conversa, $"abriu a carta: {acao}");
        return Results.Text(Envelope.Fechar(resposta), "text/xml; charset=utf-8");
    }
    catch (ErroDoPedido erro)
    {
        // No SOAP 1.1, todo erro volta com 500, mesmo quando o problema é do pedido
        lista.Explicar(conversa, $"abriu a carta: {acao}. Não deu");
        return Results.Text(Envelope.Fechar(Envelope.Falha(erro.Message)), "text/xml; charset=utf-8", null, 500);
    }
});

try
{
    servidor.Run();
}
catch (IOException)
{
    Console.WriteLine("Já existe um servidor ligado neste endereço, talvez o da Aula 15. Feche a outra janela e execute de novo.");
}

// O mesmo dado, na roupa que a etiqueta Accept pedir
IResult Mostrar(HttpContext conversa, string oQueFez, object dado, int codigo = 200)
{
    if (Formato.QuerXml(conversa.Request))
    {
        lista.Explicar(conversa, oQueFez + ", em XML");
        return Results.Text(Xml.Escrever(Xml.Montar(dado)), "application/xml; charset=utf-8", null, codigo);
    }

    lista.Explicar(conversa, oQueFez);
    return Results.Json(dado, statusCode: codigo);
}
