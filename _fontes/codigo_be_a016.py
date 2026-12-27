# -*- coding: utf-8 -*-
"""Gera a API do campeonato com duas portas, pronta, da Aula 16 de Programação Back-End (web services: REST, JSON e XML) e testa tudo.

Sequência: o que este endereço faz? (AT01); monte o pedido, com cartões (AT02); conserte os endereços (AT03); o mesmo time em JSON e em XML
(AT04); conserte e escreva um XML (AT05); as rotas da oficina, individual (AT06); a carta do serviço antigo, SOAP (AT07); a AT03 com
pistas (AT08).

Duas regras: o endereço diz a coisa, o método diz a ação; o dado é o mesmo, só muda a roupa.

Uso: python codigo_be_a016.py testar     compila, liga a API e guarda as respostas reais em build/be_a016/execucoes.json
     python codigo_be_a016.py            só gera os arquivos de código
"""
import json
import re
import subprocess
import sys
import time

import codigo_a005 as c5
import codigo_be_a013 as c13
import codigo_be_a014 as c14
import codigo_be_a015 as c15
from codigo_be_a001 import UC

AULA = UC / 'Aula_016'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a016'
API, PORTA = 'AT03_DuasPortas', 5080
troque = c15.troque

PROGRAM = '''using System.Xml.Linq;
using PROJETO.Campeonato;
using PROJETO.Paginas;
using PROJETO.Servidor;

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
'''

TIME = '''namespace PROJETO.Campeonato
{
    public class Time
    {
        public int Id { get; set; }
        public string Nome { get; set; } = "";
        public int Pontos { get; set; }
        public bool Inscrito { get; set; }
        public List<string> Cores { get; set; } = new List<string>();
    }
}
'''

CADASTRO = troque(c14.CADASTRO,
    ('''        List<Jogador> Fichas;
''', '''        List<Time> Times;
        List<Jogador> Fichas;
'''),
    ('''        public Cadastro(string caminho)
        {
            string texto = File.ReadAllText(caminho);
            Fichas = JsonSerializer.Deserialize<List<Jogador>>(texto, JsonSerializerOptions.Web) ?? new List<Jogador>();
''', '''        public Cadastro(string pasta)
        {
            Times = Carregar<Time>(Path.Combine(pasta, "times.json"));
            Fichas = Carregar<Jogador>(Path.Combine(pasta, "jogadores.json"));
'''),
    ('''        public List<Jogador> Listar(string? time, string? posicao)
''', '''        static List<T> Carregar<T>(string caminho)
        {
            return JsonSerializer.Deserialize<List<T>>(File.ReadAllText(caminho), JsonSerializerOptions.Web) ?? new List<T>();
        }

        public List<Time> ListarTimes()
        {
            return Times;
        }

        public Time BuscarTime(int id)
        {
            return Times.FirstOrDefault(time => time.Id == id) ?? throw new ErroDoPedido(404, $"Não temos o time {id}.");
        }

        public List<Jogador> JogadoresDoTime(int id, string? posicao)
        {
            return Listar(BuscarTime(id).Nome, posicao);
        }

        public List<Jogador> Listar(string? time, string? posicao)
'''),
    ('''        public Jogador Criar(FichaRecebida ficha)
''', '''        // Confere todas antes de criar a primeira: ou entram todas, ou nenhuma
        public List<Jogador> CriarTodos(List<FichaRecebida> fichas)
        {
            fichas.ForEach(ficha => Conferir(ficha, true));
            return fichas.Select(Criar).ToList();
        }

        public Jogador Criar(FichaRecebida ficha)
'''))

FORMATO = '''namespace PROJETO.Servidor
{
    // Quem pede escolhe o formato com a etiqueta Accept. Se não escolher, recebe JSON.
    public class Formato
    {
        public static bool QuerXml(HttpRequest pedido)
        {
            string primeiro = pedido.Headers.Accept.ToString().Split(',', ';')[0].Trim().ToLower();
            return primeiro == "application/xml" || primeiro == "text/xml";
        }
    }
}
'''

FILTROS = '''namespace PROJETO.Servidor
{
    // O que vem depois do ? é filtro. Um filtro que não existe é avisado, e não ignorado.
    public class Filtros
    {
        public static void Conferir(HttpRequest pedido, params string[] conhecidos)
        {
            foreach (string nome in pedido.Query.Keys)
            {
                if (!conhecidos.Contains(nome, StringComparer.OrdinalIgnoreCase))
                {
                    throw new ErroDoPedido(400, $"Não existe o filtro {nome} neste endereço. Quer um só? O número vai no caminho, depois de uma barra.");
                }
            }
        }
    }
}
'''

XML = '''using System.Text.RegularExpressions;
using System.Xml;
using System.Xml.Linq;
using PROJETO.Campeonato;

namespace PROJETO.Servidor
{
    // Escreve os objetos como XML e lê o XML que chega no corpo do pedido.
    public class Xml
    {
        public static string Escrever(XElement raiz)
        {
            return "<?xml version=\\"1.0\\" encoding=\\"utf-8\\"?>" + Environment.NewLine + raiz;
        }

        public static XElement Montar(object dado)
        {
            if (dado is Time time)
            {
                return new XElement("time",
                    new XAttribute("id", time.Id),
                    new XElement("nome", time.Nome),
                    new XElement("pontos", time.Pontos),
                    new XElement("inscrito", time.Inscrito),
                    new XElement("cores", time.Cores.Select(cor => new XElement("cor", cor))));
            }

            if (dado is Jogador jogador)
            {
                return new XElement("jogador",
                    new XAttribute("id", jogador.Id),
                    new XElement("nome", jogador.Nome),
                    new XElement("time", jogador.Time),
                    new XElement("posicao", jogador.Posicao),
                    new XElement("gols", jogador.Gols));
            }

            if (dado is List<Time> times) return new XElement("times", times.Select(Montar));
            if (dado is List<Jogador> jogadores) return new XElement("jogadores", jogadores.Select(Montar));
            throw new ArgumentException("Não sei escrever este dado em XML.");
        }

        // Um <jogador>, ou vários dentro de <jogadores>
        public static List<FichaRecebida> LerFichas(string texto)
        {
            XElement raiz = Abrir(texto);

            if (raiz.Name == "jogador") return [LerFicha(raiz)];
            if (raiz.Name == "jogadores" && raiz.Elements("jogador").Any()) return raiz.Elements("jogador").Select(LerFicha).ToList();
            throw new ErroDoPedido(400, $"A tag de fora é <{raiz.Name}>. Aqui ela deve ser <jogador>, ou <jogadores> com as fichas dentro.");
        }

        static FichaRecebida LerFicha(XElement jogador)
        {
            string? gols = jogador.Element("gols")?.Value.Trim();

            // No XML, tudo chega como texto. Quem confere se é número é o programa.
            if (gols != null && !int.TryParse(gols, out _))
            {
                throw new ErroDoPedido(400, $"A tag <gols> traz \\"{gols}\\", e isso não é um número inteiro.");
            }

            return new FichaRecebida
            {
                Nome = jogador.Element("nome")?.Value.Trim(),
                Time = jogador.Element("time")?.Value.Trim(),
                Posicao = jogador.Element("posicao")?.Value.Trim(),
                Gols = gols == null ? null : int.Parse(gols)
            };
        }

        public static XElement Abrir(string texto)
        {
            try
            {
                return XDocument.Parse(texto.Trim()).Root!;
            }
            catch (XmlException erro)
            {
                throw new ErroDoPedido(400, Explicar(erro));
            }
        }

        // As mensagens do .NET vêm em inglês. Aqui, os erros mais comuns ganham uma frase em português.
        static string Explicar(XmlException erro)
        {
            Match tags = Regex.Match(erro.Message, "'(.+?)' start tag on line (\\\\d+) .*end tag of '(.+?)'");

            if (tags.Success)
            {
                string abriu = tags.Groups[1].Value, linha = tags.Groups[2].Value, fechou = tags.Groups[3].Value;

                return abriu.ToLower() == fechou.ToLower()
                    ? $"Linha {linha}: abriu <{abriu}> e fechou </{fechou}>. No XML, maiúscula e minúscula são diferentes."
                    : $"A tag <{abriu}> abriu na linha {linha} e não fechou.";
            }

            if (erro.Message.Contains("multiple root")) return $"Linha {erro.LineNumber}: começou outra tag de fora. Um XML tem uma só, que abraça todo o resto.";
            if (erro.Message.Contains("EntityName") || erro.Message.Contains("entity")) return $"Linha {erro.LineNumber}: há um & solto. No XML, ele se escreve &amp;.";
            if (erro.Message.Contains("not closed")) return "O texto acabou, e ainda há tag aberta.";
            if (erro.Message.Contains("expected token is '\\"'")) return $"Linha {erro.LineNumber}: o valor de um atributo vai sempre entre aspas.";
            return $"O XML tem um erro na linha {erro.LineNumber}. Confira se toda tag que abre também fecha.";
        }
    }
}
'''

CORPO = '''using System.Text.Json;
using PROJETO.Campeonato;

namespace PROJETO.Servidor
{
    // Lê o corpo do pedido, em JSON ou em XML, e transforma em ficha. A etiqueta Content-Type diz qual dos dois chegou.
    public class Corpo
    {
        public static async Task<List<FichaRecebida>> Ler(HttpRequest pedido)
        {
            string texto = await new StreamReader(pedido.Body).ReadToEndAsync();
            string tipo = (pedido.ContentType ?? "").Split(';')[0].Trim().ToLower();

            if (texto.Trim() == "")
            {
                throw new ErroDoPedido(400, "O pedido chegou sem corpo. No Insomnia: aba Body, JSON ou XML.");
            }

            if (tipo == "application/xml" || tipo == "text/xml") return Xml.LerFichas(texto);
            if (tipo == "application/json") return [LerJson(texto)];
            throw new ErroDoPedido(415, "Só leio JSON ou XML. Confira a etiqueta Content-Type do pedido.");
        }

        public static async Task<FichaRecebida> LerUma(HttpRequest pedido)
        {
            return (await Ler(pedido))[0];
        }

        static FichaRecebida LerJson(string texto)
        {
            try
            {
                JsonDocument.Parse(texto).Dispose();
            }
            catch (JsonException erro)
            {
                throw new ErroDoPedido(400, $"O JSON do corpo tem um erro perto da linha {erro.LineNumber + 1}. Confira chaves, aspas e vírgulas.");
            }

            try
            {
                return JsonSerializer.Deserialize<FichaRecebida>(texto, JsonSerializerOptions.Web) ?? new FichaRecebida();
            }
            catch (JsonException erro)
            {
                string campo = (erro.Path ?? "$").Replace("$.", "").Replace("$", "corpo");
                throw new ErroDoPedido(400, $"O valor do campo {campo} não serve. Os gols são um número inteiro, sem aspas; os outros campos são textos, com aspas.");
            }
        }
    }
}
'''

ENVELOPE = '''using System.Xml.Linq;
using PROJETO.Campeonato;

namespace PROJETO.Servidor
{
    // Uma amostra de SOAP: o pedido e a resposta são cartas em XML, dentro de um envelope. A ação está escrita na carta.
    public class Envelope
    {
        static XNamespace Soap = "http://schemas.xmlsoap.org/soap/envelope/";

        public static XElement Abrir(string texto)
        {
            XElement envelope = Xml.Abrir(texto);

            return envelope.Element(Soap + "Body")?.Elements().FirstOrDefault()
                ?? throw new ErroDoPedido(400, "Isto não é um envelope: falta o Body com uma ação dentro.");
        }

        public static XElement Atender(XElement pedido, Cadastro cadastro)
        {
            if (pedido.Name.LocalName == "ListarTimes")
            {
                return new XElement("ListarTimesResposta", Xml.Montar(cadastro.ListarTimes()));
            }

            if (pedido.Name.LocalName == "BuscarTime")
            {
                int.TryParse(pedido.Element("numero")?.Value, out int numero);
                return new XElement("BuscarTimeResposta", Xml.Montar(cadastro.BuscarTime(numero)));
            }

            throw new ErroDoPedido(400, $"Não conheço a ação {pedido.Name.LocalName}. Conheço ListarTimes e BuscarTime.");
        }

        public static XElement Falha(string motivo)
        {
            return new XElement(Soap + "Fault", new XElement("faultcode", "soap:Client"), new XElement("faultstring", motivo));
        }

        public static string Fechar(XElement resposta)
        {
            return Xml.Escrever(new XElement(Soap + "Envelope", new XAttribute(XNamespace.Xmlns + "soap", Soap), new XElement(Soap + "Body", resposta)));
        }
    }
}
'''

JSON = troque(c14.JSON, ('using System.Text.Unicode;\n', ''), ('// O JSON sai com uma linha para cada campo e com os acentos como são.', '// O JSON sai com uma linha para cada campo. Os acentos e os sinais < > & saem como são, para dar para ler.'),
              ('JavaScriptEncoder.Create(UnicodeRanges.All)', 'JavaScriptEncoder.UnsafeRelaxedJsonEscaping'))
AVISOS = troque(c15.AVISOS, ('''                : $"Não temos o endereço {conversa.Request.Path}.";
''', '''                : $"Não temos o endereço {conversa.Request.Path}. As coisas daqui são times e jogadores.";
'''))
LISTA = troque(c15.LISTA, ('"    Hora      Pedido                              Código  O que o servidor fez"', '"    Hora      Pedido                                            Código  O que o servidor fez"'),
               ('{texto,-36}', '{texto,-50}'),
               ('''            // O estilo e os escudos da página não aparecem. A conversa ao vivo foi anotada quando começou.
            if (pedido.Path != "/estilo.css" && !pedido.Path.StartsWithSegments("/escudos") && !conversa.WebSockets.IsWebSocketRequest)
''', '''            // O estilo da página não aparece.
            if (pedido.Path != "/estilo.css")
'''))
PAGINA = '''namespace PROJETO.Paginas
{
    // A lista de endereços da API antiga. Repare: um clique num link é sempre um GET.
    public class PaginaDaApiAntiga
    {
        public static string Montar(int fichas)
        {
            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>API antiga do campeonato</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1>API antiga do campeonato</h1>
                  <table>
                    <tr><th></th><th>O que faz</th><th>Endereço</th></tr>
                    <tr><td>1</td><td>Mostra os times</td><td><a href="/antiga/listarTimes">/antiga/listarTimes</a></td></tr>
                    <tr><td>2</td><td>Mostra o time 1</td><td><a href="/antiga/time?numero=1">/antiga/time?numero=1</a></td></tr>
                    <tr><td>3</td><td>Mostra os jogadores do time 1</td><td><a href="/antiga/jogadoresDoTime1">/antiga/jogadoresDoTime1</a></td></tr>
                    <tr><td>4</td><td>Mostra quem joga no gol</td><td><a href="/antiga/buscarGoleiros">/antiga/buscarGoleiros</a></td></tr>
                    <tr><td>5</td><td>Cria um jogador</td><td>POST /antiga/salvarJogador</td></tr>
                    <tr><td>6</td><td>Muda a posição do jogador 3</td><td><a href="/antiga/mudarPosicao?jogador=3&amp;posicao=Ala">/antiga/mudarPosicao?jogador=3&amp;posicao=Ala</a></td></tr>
                    <tr><td>7</td><td>Apaga o jogador 4</td><td><a href="/antiga/apagarJogador?numero=4">/antiga/apagarJogador?numero=4</a></td></tr>
                    <tr><td>8</td><td>Mostra os times, em XML</td><td><a href="/antiga/timesEmXml">/antiga/timesEmXml</a></td></tr>
                  </table>
                  <p class="contador">Fichas no cadastro: <b>{fichas}</b></p>
                  <p class="rodape">Campeonato, times e pessoas fictícios.</p>
                </body>
                </html>
                """;
        }
    }
}
'''
ESTILO = '''body { font-family: Calibri, Arial, sans-serif; max-width: 860px; margin: 32px auto; padding: 0 16px; color: #1F2933; }
h1 { background: #0B4F9E; color: white; padding: 12px 20px; border-radius: 10px; }
table { border-collapse: collapse; width: 100%; font-size: 18px; }
th, td { border-bottom: 1px solid #D5DBE1; padding: 8px 12px; text-align: left; }
.contador { font-size: 22px; }
.rodape { color: #56606B; }
a { color: #0B4F9E; }
'''

TIMES = [(1, 'Azul', 6, True, ['azul', 'branco']), (2, 'Verde', 1, True, ['verde', 'preto']), (3, 'Laranja', 0, False, ['laranja', 'branco']), (4, 'Roxo', 4, True, ['roxo', 'amarelo'])]
DADOS_TIMES = json.dumps([dict(zip(('id', 'nome', 'pontos', 'inscrito', 'cores'), t)) for t in TIMES], ensure_ascii=False, indent=2) + '\n'

# ---------------------------------------------------------------- as fichas da AT05: cada uma com um erro só
CAB = '<?xml version="1.0" encoding="utf-8"?>\n'


def ficha(nome, time_, posicao, gols=0, recuo=''):
    return (f'{recuo}<jogador>\n{recuo}  <nome>{nome}</nome>\n{recuo}  <time>{time_}</time>\n{recuo}  <posicao>{posicao}</posicao>\n{recuo}  <gols>{gols}</gols>\n{recuo}</jogador>\n')


FICHAS_CERTAS = {1: CAB + ficha('Teca', 'Verde', 'Pivô'), 2: CAB + ficha('Rui', 'Roxo', 'Ala'), 3: CAB + ficha('Nina', 'Laranja', 'Ala &amp; Pivô'),
                 4: CAB + '<jogadores>\n' + ficha('Davi', 'Azul', 'Gol', 0, '  ') + ficha('Malu', 'Azul', 'Fixo', 0, '  ') + '</jogadores>\n'}
FICHAS = {1: troque(FICHAS_CERTAS[1], ('<time>Verde</time>', '<time>Verde')), 2: troque(FICHAS_CERTAS[2], ('</nome>', '</Nome>')),
          3: troque(FICHAS_CERTAS[3], ('&amp;', '&')), 4: CAB + ficha('Davi', 'Azul', 'Gol') + ficha('Malu', 'Azul', 'Fixo')}
ESCRITA = '{\n  "nome": "Vivi",\n  "time": "Roxo",\n  "posicao": "Gol",\n  "gols": 1\n}'                    # o JSON que a dupla reescreve em XML
CARTA = CAB + '''<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <BuscarTime>
      <numero>1</numero>
    </BuscarTime>
  </soap:Body>
</soap:Envelope>
'''

PEDIDOS = '''# Aula 16: os pedidos das atividades 4, 5 e 7. Plano B, para quando o Insomnia não abrir.
# Este arquivo não traz as respostas da AT03: ali, quem escreve os pedidos é a dupla.

@api = http://localhost:5080

### AT03: a API antiga, item 5
POST {{api}}/antiga/salvarJogador
Content-Type: application/json

{
  "nome": "Gabi",
  "time": "Verde",
  "posicao": "Gol",
  "gols": 0
}

### AT04: o time 1, em JSON
GET {{api}}/api/times/1

### AT04: o time 1, em XML
GET {{api}}/api/times/1
Accept: application/xml

### AT04: as fichas, em XML
GET {{api}}/api/jogadores
Accept: application/xml

### AT05: uma ficha em XML. Troque o corpo pelo de cada arquivo da pasta Fichas
POST {{api}}/api/jogadores
Content-Type: application/xml

''' + FICHAS[1] + '''
### AT07: a carta do serviço antigo
POST {{api}}/servico
Content-Type: text/xml

''' + CARTA

RENOMEADAS = {f'Campeonato/{n}.cs': t.replace('PROJETO.Jogadores', 'PROJETO.Campeonato') for n, t in (('Jogador', c14.JOGADOR), ('FichaRecebida', c14.FICHA), ('Cadastro', CADASTRO), ('Time', TIME))}
ARQUIVOS = {'Program.cs': PROGRAM, **RENOMEADAS, 'Dados/times.json': DADOS_TIMES, 'Dados/jogadores.json': c14.DADOS,
            'Servidor/Avisos.cs': AVISOS, 'Servidor/Corpo.cs': CORPO, 'Servidor/Envelope.cs': ENVELOPE, 'Servidor/ErroDoPedido.cs': c14.ERRO, 'Servidor/Filtros.cs': FILTROS,
            'Servidor/Formato.cs': FORMATO, 'Servidor/Json.cs': JSON, 'Servidor/ListaDePedidos.cs': LISTA, 'Servidor/Xml.cs': XML,
            'Paginas/PaginaDaApiAntiga.cs': PAGINA, 'wwwroot/estilo.css': ESTILO, 'Fichas/carta_soap.xml': CARTA, **{f'Fichas/ficha_{n}.xml': t for n, t in FICHAS.items()}}


def escrever(pasta):
    for arq, texto in ARQUIVOS.items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto.replace('PROJETO', API), encoding='utf-8-sig' if arq.endswith('.cs') else 'utf-8')
    (pasta / f'{API}.csproj').write_text(c13.CSPROJ, encoding='utf-8')
    (pasta / 'Properties').mkdir(exist_ok=True)
    (pasta / 'Properties' / 'launchSettings.json').write_text(c13.ajustes(PORTA), encoding='utf-8')


# ---------------------------------------------------------------- testes
class Ligado(c15.Ligado):
    """A API já compilada, ligada de verdade, com a tela guardada."""
    def __init__(self):
        super().__init__()
        self.pasta = BUILD / 'programas' / API

    def __enter__(self):
        antes, c15.API = c15.API, API
        try:
            return super().__enter__()
        finally:
            c15.API = antes

    def texto(self, metodo, caminho, corpo=None, **etiquetas):
        """Código, cabeçalhos e o corpo como texto."""
        cod, cab, corpo = self.cru(metodo, caminho, corpo, **etiquetas)
        return cod, cab, corpo.decode('utf-8').replace('\r\n', '\n')


# item: (pedido antigo, corpo, pedido novo, corpo, etiquetas do novo). As respostas certas da AT03
GABI = json.dumps({'nome': 'Gabi', 'time': 'Verde', 'posicao': 'Gol', 'gols': 0}, ensure_ascii=False)
ROTAS = [
    ('GET /antiga/listarTimes', None, 'GET /api/times', None, {}),
    ('GET /antiga/time?numero=1', None, 'GET /api/times/1', None, {}),
    ('GET /antiga/jogadoresDoTime1', None, 'GET /api/times/1/jogadores', None, {}),
    ('GET /antiga/buscarGoleiros', None, 'GET /api/jogadores?posicao=Gol', None, {}),
    ('POST /antiga/salvarJogador', GABI, 'POST /api/jogadores', GABI, {'Content_Type': 'application/json'}),
    ('GET /antiga/mudarPosicao?jogador=3&posicao=Ala', None, 'PATCH /api/jogadores/3', '{ "posicao": "Ala" }', {'Content_Type': 'application/json'}),
    ('GET /antiga/apagarJogador?numero=4', None, 'DELETE /api/jogadores/4', None, {}),
    ('GET /antiga/timesEmXml', None, 'GET /api/times', None, {'Accept': 'application/xml'}),
]


def testar():
    if BUILD.exists():
        c5._apagar(BUILD)
    pasta = BUILD / 'programas' / API
    escrever(pasta)
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=pasta, capture_output=True, text=True, encoding='utf-8', errors='replace')
    avisos = sorted({li.strip()[-260:] for li in b.stdout.splitlines() if ': warning ' in li or ': error ' in li})
    assert b.returncode == 0 and not avisos, '\n'.join(avisos)
    dados = {'data': time.strftime('%d/%m/%Y'), 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(),
             'programas': {API: {'build_ok': True, 'avisos_erros': [], 'execucoes': []}}}

    def guarde(caso, tela):
        dados['programas'][API]['execucoes'].append({'caso': caso, 'codigo_saida': 0, 'tela': tela, 'erro': [], 'linha_do_erro': ''})
        return tela

    # AT03: cada pedido antigo e o corrigido dão a mesma resposta (cada lado parte dos mesmos dados)
    velhas, novas = [], []
    with Ligado() as s:
        assert 'Fichas no cadastro: <b>6</b>' in s.texto('GET', '/')[2]
        for i, (velho, corpo, *_) in enumerate(ROTAS, 1):
            cod, cab, texto = s.texto(*velho.split(), corpo, **({'Content_Type': 'application/json'} if corpo else {}))
            assert cod == 200, (velho, cod, texto)
            velhas.append(texto)
            guarde(f'AT03 antiga {i}', texto)
        assert 'Fichas no cadastro: <b>6</b>' in s.texto('GET', '/')[2]                      # entrou a Gabi, saiu o Enzo
        cod, _, texto = s.texto('GET', '/antiga/time?numero=99')
        assert cod == 200 and 'erro' in texto                                                # o defeito: diz 200 e traz erro
        guarde('AT03 antiga, time 99 (200)', texto)
        guarde('AT03 a tela da antiga', s.tela())
    with Ligado() as s:
        for i, (_, _, novo, corpo, etq) in enumerate(ROTAS, 1):
            cod, cab, texto = s.texto(*novo.split(), corpo, **etq)
            assert cod == {5: 201, 7: 204}.get(i, 200), (novo, cod, texto)
            novas.append(texto)
            if i == 5:
                assert cab['Location'] == '/api/jogadores/7'
            guarde(f'AT03 nova {i}', texto)
        assert [v == n for v, n in zip(velhas, novas)] == [True] * 6 + [False, True]         # só o apagar muda: 204, sem corpo
        assert s.texto('GET', '/api/jogadores?time=Azul')[2] == novas[2]                     # a outra resposta certa do item 3
        assert [j['nome'] for j in json.loads(s.texto('GET', '/api/times/1/jogadores?posicao=Ala')[2])] == ['Bia']
        for caso, pedido, codigo, trecho in (('time 99', 'GET /api/times/99', 404, 'Não temos o time 99.'), ('singular', 'GET /api/time/1', 404, 'times e jogadores'), ('verbo no endereço', 'GET /api/listarTimes', 404, 'times e jogadores'),
                                             ('número no filtro', 'GET /api/times?numero=1', 400, 'O número vai no caminho'), ('método errado', 'GET /api/jogadores/4/apagar', 404, 'Não temos o endereço'),
                                             ('POST para apagar', 'POST /api/jogadores/2', 405, 'Ele aceita: '), ('apagar todos', 'DELETE /api/jogadores', 405, 'GET, POST')):
            cod, cab, texto = s.texto(*pedido.split())
            assert cod == codigo and trecho in texto, (pedido, cod, texto)
            guarde(f'AT03 nova, {caso} ({cod})', texto)
        guarde('AT03 a tela da nova', s.tela())

    # AT04: o mesmo time em JSON e em XML
    with Ligado() as s:
        cod, cab, jason = s.texto('GET', '/api/times/1')
        cod2, cab2, xis = s.texto('GET', '/api/times/1', Accept='application/xml')
        assert (cod, cod2) == (200, 200) and cab['Content-Type'] == 'application/json; charset=utf-8' and cab2['Content-Type'] == 'application/xml; charset=utf-8'
        assert json.loads(jason) == {'id': 1, 'nome': 'Azul', 'pontos': 6, 'inscrito': True, 'cores': ['azul', 'branco']} and xis.startswith('<?xml') and '<time id="1">' in xis
        guarde('AT04 o time em JSON', jason), guarde('AT04 o time em XML', xis)
        todos_j, todos_x = s.cru('GET', '/api/jogadores')[2], s.cru('GET', '/api/jogadores', Accept='application/xml')[2]
        guarde('AT04 as fichas em XML', todos_x.decode('utf-8').replace('\r\n', '\n'))
        dados['bytes'] = {'time_json': len(s.cru('GET', '/api/times/1')[2]), 'time_xml': len(s.cru('GET', '/api/times/1', Accept='application/xml')[2]), 'fichas_json': len(todos_j), 'fichas_xml': len(todos_x)}
        assert s.texto('GET', '/api/times/1', Accept='text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8')[1]['Content-Type'].startswith('application/json')      # o navegador recebe JSON
        assert s.texto('GET', '/api/times/1', Accept='*/*')[2] == jason
        guarde('AT04 a tela do servidor', s.tela())

    # AT05: as quatro fichas com erro, depois consertadas, e a ficha escrita pela dupla
    with Ligado() as s:
        def mande(corpo, tipo='application/xml'):
            return s.texto('POST', '/api/jogadores', corpo, Content_Type=tipo)
        trechos = {1: 'A tag <time> abriu na linha 4 e não fechou.', 2: 'Linha 3: abriu <nome> e fechou </Nome>.', 3: 'Linha 5: há um & solto.', 4: 'Linha 8: começou outra tag de fora.'}
        for n, corpo in FICHAS.items():
            cod, _, texto = mande(corpo)
            assert cod == 400 and trechos[n] in json.loads(texto)['erro'], (n, cod, texto)
            guarde(f'AT05 ficha {n} com erro (400)', texto)
            cod, cab, texto = mande(FICHAS_CERTAS[n])
            assert cod == 201, (n, cod, texto)
            guarde(f'AT05 ficha {n} consertada (201)', texto)
        assert [f['nome'] for f in json.loads(s.texto('GET', '/api/jogadores')[2])][6:] == ['Teca', 'Rui', 'Nina', 'Davi', 'Malu']
        assert json.loads(s.texto('GET', '/api/jogadores/9')[2])['posicao'] == 'Ala & Pivô'                         # o &amp; volta a ser &
        assert mande(FICHAS_CERTAS[1], 'application/json')[0] == 400 and mande(FICHAS_CERTAS[1], 'text/plain')[0] == 415
        vivi = ficha('Vivi', 'Roxo', 'Gol', 1)
        assert mande(vivi)[0] == 201                                                                                # sem a primeira linha também vale
        for caso, corpo, trecho in (('gols por extenso', vivi.replace('>1<', '>um<'), 'não é um número inteiro'), ('sem o nome', vivi.replace('  <nome>Vivi</nome>\n', ''), 'Falta o nome'),
                                    ('a tag de fora com outro nome', vivi.replace('jogador>', 'ficha>'), 'A tag de fora é <ficha>'), ('atributo sem aspas', vivi.replace('<jogador>', '<jogador id=9>'), 'entre aspas'),
                                    ('sem o fim', vivi.replace('</jogador>\n', ''), 'ainda há tag aberta'), ('JSON na etiqueta XML', ESCRITA, 'tem um erro na linha 1'),
                                    ('tag com espaço', vivi.replace('<nome>', '<nome do jogador>'), 'linha 2')):
            cod, _, texto = mande(corpo)
            assert cod == 400 and trecho in json.loads(texto)['erro'], (caso, cod, texto)
            guarde(f'AT05 {caso} (400)', texto)
        cod, cab, texto = s.texto('POST', '/api/jogadores', vivi, Content_Type='application/xml', Accept='application/xml')
        assert cod == 201 and cab['Content-Type'].startswith('application/xml')
        guarde('AT05 mandou XML e pediu XML', texto)
        guarde('AT05 a tela do servidor', s.tela())

    # AT07: o serviço antigo
    with Ligado() as s:
        for tipo in ('text/xml', 'application/xml'):
            cod, cab, texto = s.texto('POST', '/servico', CARTA, Content_Type=tipo)
            assert cod == 200 and cab['Content-Type'] == 'text/xml; charset=utf-8' and '<nome>Azul</nome>' in texto
        guarde('AT07 a carta de volta', texto)
        for caso, corpo, trecho in (('time 99', CARTA.replace('>1<', '>99<'), 'Não temos o time 99.'), ('outra ação', CARTA.replace('BuscarTime', 'ApagarTime'), 'Conheço ListarTimes e BuscarTime')):
            cod, _, texto = s.texto('POST', '/servico', corpo, Content_Type='text/xml')
            assert cod == 500 and trecho in texto and 'soap:Fault' in texto
            guarde(f'AT07 {caso} (500)', texto)
        assert s.texto('POST', '/servico', CARTA.replace('BuscarTime', 'ListarTimes'), Content_Type='text/xml')[0] == 200 and s.texto('GET', '/servico')[0] == 405
        dados['bytes']['carta'] = len(CARTA.encode('utf-8'))
        guarde('AT07 a tela do servidor', s.tela())

    # o plano B
    with Ligado() as s:
        lidos = c15.ler_http(PEDIDOS)
        assert [s.cru(m, e.replace(f'http://localhost:{PORTA}', ''), corpo, **{k.replace('-', '_'): v for k, v in cab.items()})[0] for _, m, e, cab, corpo in lidos] == [200, 200, 200, 200, 400, 200]

    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for e in dados['programas'][API]['execucoes']:
        print(f'--- {e["caso"]}\n{e["tela"].rstrip()}')
    print('\ntudo certo;', dados['bytes'])


def gerar():
    escrever(ALUNO / API)
    GAB.mkdir(parents=True, exist_ok=True)
    for n, t in FICHAS_CERTAS.items():
        (GAB / f'ficha_{n}_consertada.xml').write_text(t, encoding='utf-8')
    plano_b = DOC / 'Plano_B'
    plano_b.mkdir(parents=True, exist_ok=True)
    (plano_b / 'Pedidos_da_Aula_016.http').write_text(PEDIDOS, encoding='utf-8')
    print('gerado em', ALUNO.relative_to(AULA))


# as opções erradas da AT08, na ordem das linhas: todas voltam com erro, e o corpo explica
ERRADAS_AT08 = ['GET /api/listar', 'GET /api/times?numero=1', 'GET /api/jogadoresDoTime/1', 'GET /api/goleiros', 'POST /api/salvar', 'GET /api/jogadores/3/mudar', 'GET /api/apagar/4', 'GET /api/timesEmXml']


def conferir():
    """Usa a API já compilada: as opções da AT08 e as seis situações da recuperação (Critérios, seção 3)."""
    js, xm = {'Content_Type': 'application/json'}, {'Content_Type': 'application/xml'}
    with Ligado() as s:
        for i, pedido in enumerate(ERRADAS_AT08, 1):
            corpo = GABI if i == 5 else None
            cod, _, texto = s.texto(*pedido.split(), corpo, **(js if corpo else {}))
            assert cod in (400, 404) and json.loads(texto)['erro'], (pedido, cod, texto)
            print('AT08 errada', i, cod, pedido, json.loads(texto)['erro'][:80])
        assert len(json.loads(s.texto('GET', '/api/jogadores')[2])) == 6                      # nenhuma opção errada mudou o cadastro
    with Ligado() as s:
        nomes = lambda e: [j['nome'] for j in json.loads(s.texto('GET', e)[2])]
        assert nomes('/api/times/3/jogadores') == nomes('/api/jogadores?time=Laranja') == ['Enzo'] and nomes('/api/jogadores?posicao=Fixo') == ['Duda']
        cod, _, texto = s.texto('PATCH', '/api/jogadores/2', '{ "posicao": "Fixo" }', **js)
        assert cod == 200 and (json.loads(texto)['nome'], json.loads(texto)['posicao']) == ('Caio', 'Fixo')
        cod, _, texto = s.texto('DELETE', '/api/jogadores/6')
        assert cod == 204 and texto == ''
        cod, _, texto = s.texto('GET', '/api/jogadores/1', Accept='application/xml')
        assert cod == 200 and '<jogador id="1">' in texto
        lia = '<jogador>\n  <nome>Lia</nome>\n  <time>Azul</Time>\n  <posicao>Ala</posicao>\n  <gols>0</gols>\n</jogador>\n'
        assert s.texto('POST', '/api/jogadores', lia, **xm)[0] == 400 and s.texto('POST', '/api/jogadores', lia.replace('</Time>', '</time>'), **xm)[0] == 201
    print('recuperação: as seis situações, certas')


if __name__ == '__main__':
    if 'conferir' in sys.argv:
        conferir()
        sys.exit()
    gerar()
    if 'testar' in sys.argv:
        testar()
