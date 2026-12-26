using System.Text.Json;
using AT04_SiteDoCampeonato.Jogos;
using AT04_SiteDoCampeonato.Paginas;
using AT04_SiteDoCampeonato.Servidor;

// AT04 - O site do campeonato: este é o programa que fica do outro lado do navegador.
// Hoje é só executar e observar. Na Aula 17, você cria o seu primeiro.

const string Endereco = "http://localhost:5080";

WebApplicationBuilder preparo = WebApplication.CreateSlimBuilder(args);
preparo.Logging.ClearProviders();
preparo.WebHost.UseUrls(Endereco);
WebApplication servidor = preparo.Build();

string pasta = servidor.Environment.ContentRootPath;
ArquivoDeJogos arquivo = new ArquivoDeJogos(Path.Combine(pasta, "jogos.json"));
ListaDePedidos lista = new ListaDePedidos("SERVIDOR DO CAMPEONATO", Endereco);
int visitas = 0;

servidor.Use(lista.Anotar);
servidor.UseStaticFiles();   // o estilo e os escudos, prontos na pasta wwwroot

// a página: lê os jogos e escreve o HTML na hora
servidor.MapGet("/", () =>
{
    try
    {
        List<Jogo> jogos = arquivo.Carregar();
        visitas = visitas + 1;
        return Results.Content(PaginaDoCampeonato.Montar(jogos, visitas), "text/html; charset=utf-8");
    }
    catch (JsonException erro)
    {
        return Aviso.Montar(500, "Deu erro no servidor", $"O pedido chegou, mas o jogos.json tem um erro na linha {erro.LineNumber + 1}.");
    }
});

// os mesmos dados, sem página, para outros programas
servidor.MapGet("/api/jogos", () => Results.File(arquivo.Caminho, "application/json; charset=utf-8"));

// qualquer outro endereço
servidor.MapFallback(() => Aviso.Montar(404, "Não temos essa página", "O pedido chegou ao servidor, mas este endereço não existe aqui."));

try
{
    servidor.Run();
}
catch (IOException)
{
    Console.WriteLine("Este servidor já está ligado em outra janela. Feche a outra e execute de novo.");
}
