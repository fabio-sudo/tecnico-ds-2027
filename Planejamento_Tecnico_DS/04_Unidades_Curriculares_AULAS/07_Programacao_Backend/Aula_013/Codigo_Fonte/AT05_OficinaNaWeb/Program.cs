using System.Text.Json;
using AT05_OficinaNaWeb.Ordens;
using AT05_OficinaNaWeb.Paginas;
using AT05_OficinaNaWeb.Servidor;

// AT05 - A oficina no navegador: as mesmas ordens da SA2, agora com um servidor na frente.
// Hoje é só executar e observar. Na SA4, você constrói a API da oficina.

const string Endereco = "http://localhost:5090";

WebApplicationBuilder preparo = WebApplication.CreateSlimBuilder(args);
preparo.Logging.ClearProviders();
preparo.WebHost.UseUrls(Endereco);
WebApplication servidor = preparo.Build();

string pasta = servidor.Environment.ContentRootPath;
ArquivoDeOrdens arquivo = new ArquivoDeOrdens(Path.Combine(pasta, "ordens.json"));
ListaDePedidos lista = new ListaDePedidos("SERVIDOR DA OFICINA", Endereco);

servidor.Use(lista.Anotar);
servidor.UseStaticFiles();

// a página com todas as ordens
servidor.MapGet("/", () =>
{
    try
    {
        return Results.Content(PaginaDaOficina.Montar(arquivo.Carregar()), "text/html; charset=utf-8");
    }
    catch (JsonException erro)
    {
        return Aviso.Montar(500, "Deu erro no servidor", $"O pedido chegou, mas o ordens.json tem um erro na linha {erro.LineNumber + 1}.");
    }
});

// a página de uma ordem só
servidor.MapGet("/ordens/{numero}", (string numero) =>
{
    Ordem? ordem = arquivo.Carregar().FirstOrDefault(ordem => ordem.Numero.ToString() == numero);

    if (ordem == null)
    {
        return Aviso.Montar(404, "Não temos essa ordem", $"O pedido chegou ao servidor, mas a ordem {numero} não existe.");
    }

    return Results.Content(PaginaDaOficina.MontarOrdem(ordem), "text/html; charset=utf-8");
});

// os mesmos dados, sem página, para outros programas
servidor.MapGet("/api/ordens", () => Results.File(arquivo.Caminho, "application/json; charset=utf-8"));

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
