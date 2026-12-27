using AT03_PortalDoCampeonato.Jogadores;
using AT03_PortalDoCampeonato.Paginas;
using AT03_PortalDoCampeonato.Servidor;

// O portal do campeonato: a API da Aula 14, com páginas, arquivos e uma área só da arbitragem.
// Hoje é só ligar, pedir e ler a resposta inteira: o código, as etiquetas e o corpo. Escrever uma API começa na Aula 17.

const string Endereco = "http://localhost:5080";

WebApplicationBuilder preparo = WebApplication.CreateSlimBuilder(args);
preparo.Logging.ClearProviders();
preparo.WebHost.UseUrls(Endereco);
preparo.Services.ConfigureHttpJsonOptions(Json.Configurar);
WebApplication servidor = preparo.Build();

// As fichas ficam na memória: ao ligar de novo, tudo volta ao começo. Pode errar sem medo.
string pasta = servidor.Environment.ContentRootPath;
Cadastro cadastro = new Cadastro(Path.Combine(pasta, "jogadores.json"));
ListaDePedidos lista = new ListaDePedidos("PORTAL DO CAMPEONATO", Endereco);

servidor.UseWebSockets();                       // a conversa ao vivo
servidor.Use(lista.Anotar);
servidor.UseStatusCodePages(Avisos.Escrever);   // 404 e 405 com uma explicação
servidor.Use(Avisos.TratarErros);               // os erros de quem pediu e os do servidor
servidor.UseStaticFiles();                      // o estilo e os escudos da página

// ------------------------------------------------------------ as páginas
servidor.MapGet("/", (HttpContext conversa) => Pagina(conversa, "a página inicial", Portal.Montar()));
servidor.MapGet("/artilharia", (HttpContext conversa) => Pagina(conversa, "a artilharia", PaginaDaArtilharia.Montar(cadastro.Listar(null, null))));
servidor.MapGet("/ao-vivo", (HttpContext conversa) => Pagina(conversa, "a página ao vivo", PaginaAoVivo.Montar()));
servidor.MapGet("/arquivos", (HttpContext conversa) => Pagina(conversa, "a lista de arquivos", PaginaDosArquivos.Montar()));

// O endereço antigo da artilharia. Quem ainda usa é levado ao novo
servidor.MapGet("/ranking", (HttpContext conversa) =>
{
    lista.Explicar(conversa, "disse que mudou para /artilharia");
    return Results.Redirect("/artilharia", permanent: true);
});

// A conversa que fica aberta: o servidor manda os lances sem ninguém pedir de novo
servidor.MapGet("/ao-vivo/canal", async (HttpContext conversa) =>
{
    if (!conversa.WebSockets.IsWebSocketRequest)
    {
        throw new ErroDoPedido(400, "Este endereço é uma conversa ao vivo. Abra a página /ao-vivo no navegador.");
    }

    lista.Escrever(conversa, 101, "abriu a conversa ao vivo");
    await CanalAoVivo.Contar(await conversa.WebSockets.AcceptWebSocketAsync());
});

// Os arquivos, cada um com a sua etiqueta de tipo
servidor.MapGet("/arquivos/{nome}", (HttpContext conversa, string nome) =>
{
    string tipo = Arquivos.DizerTipo(nome);
    lista.Explicar(conversa, "mandou como " + tipo.Split(';')[0]);
    conversa.Response.Headers.XContentTypeOptions = "nosniff";   // o navegador deve acreditar na etiqueta
    return Results.File(Path.Combine(pasta, "Arquivos", Arquivos.DizerArquivo(nome)), tipo, enableRangeProcessing: true);
});

// ------------------------------------------------------------ as fichas (Aula 14)
servidor.MapGet("/api/jogadores", (HttpContext conversa, string? time, string? posicao) =>
{
    List<Jogador> jogadores = cadastro.Listar(time, posicao);

    if (Etiquetas.QuerPlanilha(conversa.Request))
    {
        lista.Explicar(conversa, $"mostrou {jogadores.Count} de {cadastro.Quantos}, em csv");
        return Results.Text(Etiquetas.FazerCsv(jogadores), "text/csv; charset=utf-8");
    }

    lista.Explicar(conversa, $"mostrou {jogadores.Count} de {cadastro.Quantos}");
    return Results.Ok(jogadores);
});

servidor.MapGet("/api/jogadores/{id:int}", (HttpContext conversa, int id) =>
{
    Jogador jogador = cadastro.Buscar(id);
    lista.Explicar(conversa, $"mostrou a ficha {id}");
    return Results.Ok(jogador);
});

servidor.MapPost("/api/jogadores", async (HttpContext conversa) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador novo = cadastro.Criar(ficha);
    lista.Explicar(conversa, $"criou a ficha {novo.Id}");
    return Results.Created($"/api/jogadores/{novo.Id}", novo);
});

servidor.MapPut("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador trocado = cadastro.TrocarTudo(id, ficha);
    lista.Explicar(conversa, $"trocou a ficha {id} inteira");
    return Results.Ok(trocado);
});

servidor.MapPatch("/api/jogadores/{id:int}", async (HttpContext conversa, int id) =>
{
    FichaRecebida ficha = await Corpo.Ler(conversa.Request);
    Jogador trocado = cadastro.TrocarParte(id, ficha);
    lista.Explicar(conversa, $"trocou só {ficha.DizerCampos()} na ficha {id}");
    return Results.Ok(trocado);
});

servidor.MapDelete("/api/jogadores/{id:int}", (HttpContext conversa, int id) =>
{
    cadastro.Apagar(id);
    lista.Explicar(conversa, $"apagou a ficha {id}");
    return Results.NoContent();
});

// ------------------------------------------------------------ o que é novo na Aula 15
// A média de gols por jogador. Com um dos times, a conta não funciona
servidor.MapGet("/api/media", (HttpContext conversa, string? time) =>
{
    decimal media = cadastro.Media(time);
    lista.Explicar(conversa, "calculou a média");
    return Results.Ok(new { time = time ?? "todos", media });
});

// O espelho: devolve as etiquetas que chegaram no pedido, com qualquer método
servidor.Map("/api/espelho", (HttpContext conversa) =>
{
    lista.Explicar(conversa, "devolveu as etiquetas do pedido");
    return Results.Ok(Etiquetas.Espelhar(conversa.Request));
});

// O mesmo aviso em três idiomas. Quem escolhe é a etiqueta Accept-Language
servidor.MapGet("/api/aviso", (HttpContext conversa) =>
{
    string idioma = Etiquetas.EscolherIdioma(conversa.Request);
    conversa.Response.Headers.ContentLanguage = idioma;
    lista.Explicar(conversa, $"deu o aviso em {idioma}");
    return Results.Ok(new { idioma, aviso = Etiquetas.Aviso(idioma) });
});

// A súmula: só com o crachá da arbitragem, na etiqueta Authorization
servidor.MapGet("/api/sumula", (HttpContext conversa) =>
{
    Cracha.Conferir(conversa);
    lista.Explicar(conversa, "conferiu o crachá e mostrou a súmula");
    return Results.Ok(new { jogo = "Azul 3 x 1 Verde", cartoes = new[] { "Caio (amarelo)" }, assinada = true });
});

try
{
    servidor.Run();
}
catch (IOException)
{
    Console.WriteLine("Já existe um servidor ligado neste endereço, talvez a API da Aula 14. Feche a outra janela e execute de novo.");
}

IResult Pagina(HttpContext conversa, string nome, string html)
{
    lista.Explicar(conversa, "montou " + nome);
    return Results.Content(html, "text/html; charset=utf-8");
}
