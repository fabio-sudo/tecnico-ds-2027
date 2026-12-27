# -*- coding: utf-8 -*-
"""Gera o portal do campeonato, pronto, da Aula 15 de Programação Back-End (códigos de status, cabeçalhos e tipos de mídia) e testa tudo.

Sequência: as frases do balcão (AT01); o jogo dos códigos, primeiro tempo (AT02); provocar cada família (AT03); as etiquetas do pedido e da
resposta (AT04); os tipos de mídia (AT05); o quadro de consulta, pronto (AT06); consertar o servidor (AT07); a AT03 com pistas (AT08).

Regra única da aula: o primeiro número do código diz de quem é a vez.

Uso: python codigo_be_a015.py testar     compila, liga o portal e guarda as respostas reais em build/be_a015/execucoes.json
     python codigo_be_a015.py            só gera os arquivos de código (os do campeonato saem de arquivos_be_a015.py)
"""
import base64
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
from http.client import HTTPConnection

import codigo_a005 as c5
import codigo_be_a013 as c13
import codigo_be_a014 as c14
import codigo_be_base as base
from codigo_be_a001 import UC

AULA = UC / 'Aula_015'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a015'
API, PORTA = 'AT03_PortalDoCampeonato', 5080
L = '/api/jogadores'


def troque(texto, *trocas):
    for de, para in trocas:
        assert texto.count(de) == 1, (texto.count(de), de)
        texto = texto.replace(de, para)
    return texto


PROGRAM = '''using PROJETO.Jogadores;
using PROJETO.Paginas;
using PROJETO.Servidor;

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
'''

ETIQUETAS = '''using System.Text;
using Microsoft.Net.Http.Headers;
using PROJETO.Jogadores;

namespace PROJETO.Servidor
{
    // Lê as etiquetas (cabeçalhos) do pedido.
    public class Etiquetas
    {
        static string[] Conhecidas = ["Host", "User-Agent", "Accept", "Accept-Language", "Content-Type", "Authorization"];

        // O que chegou, sem mudar nada. As etiquetas que não são assunto de hoje só entram na conta.
        public static Dictionary<string, string> Espelhar(HttpRequest pedido)
        {
            Dictionary<string, string> espelho = new Dictionary<string, string>();
            espelho["Método"] = pedido.Method;

            foreach (string nome in Conhecidas)
            {
                espelho[nome] = pedido.Headers.ContainsKey(nome) ? pedido.Headers[nome].ToString() : "(não veio)";
            }

            espelho["Outras"] = pedido.Headers.Keys.Count(nome => !Conhecidas.Contains(nome, StringComparer.OrdinalIgnoreCase)).ToString();
            return espelho;
        }

        // Accept: text/csv
        public static bool QuerPlanilha(HttpRequest pedido)
        {
            return pedido.GetTypedHeaders().Accept.Any(tipo => tipo.MediaType == "text/csv");
        }

        public static string FazerCsv(List<Jogador> jogadores)
        {
            StringBuilder texto = new StringBuilder("ficha;nome;time;posicao;gols\\n");

            foreach (Jogador jogador in jogadores)
            {
                texto.Append($"{jogador.Id};{jogador.Nome};{jogador.Time};{jogador.Posicao};{jogador.Gols}\\n");
            }

            return texto.ToString();
        }

        // Accept-Language: o primeiro idioma da lista que nós sabemos. Se não souber nenhum, português.
        public static string EscolherIdioma(HttpRequest pedido)
        {
            foreach (StringWithQualityHeaderValue pedida in pedido.GetTypedHeaders().AcceptLanguage.OrderByDescending(pedida => pedida.Quality ?? 1))
            {
                string idioma = pedida.Value.ToString().Split('-')[0].ToLower();

                if (idioma == "pt" || idioma == "en" || idioma == "es")
                {
                    return idioma;
                }
            }

            return "pt";
        }

        public static string Aviso(string idioma)
        {
            if (idioma == "en") return "The Saturday games start at 9 am.";
            if (idioma == "es") return "Los partidos del sábado empiezan a las 9.";
            return "Os jogos de sábado começam às 9h.";
        }
    }
}
'''

CRACHA = '''namespace PROJETO.Servidor
{
    // Quem pede a súmula precisa mostrar um crachá na etiqueta Authorization.
    // Os dois crachás são de mentira, só para a aula. Senha de verdade nunca fica escrita no código: isso é assunto da SA6.
    public class Cracha
    {
        public static void Conferir(HttpContext conversa)
        {
            string etiqueta = conversa.Request.Headers.Authorization.ToString();

            if (etiqueta == "Bearer arbitragem-2027")
            {
                return;
            }

            if (etiqueta == "Bearer torcida-2027")
            {
                throw new ErroDoPedido(403, "Sei quem você é: torcida. Mas a súmula é só da arbitragem.");
            }

            conversa.Response.Headers.WWWAuthenticate = "Bearer";
            throw new ErroDoPedido(401, etiqueta == "" ? "Não sei quem está pedindo. Falta o crachá, na etiqueta Authorization." : "Não conheço este crachá. Confira a etiqueta Authorization.");
        }
    }
}
'''

ARQUIVOS_CS = '''namespace PROJETO.Servidor
{
    // Cada arquivo sai com uma etiqueta: Content-Type. É ela que diz ao navegador o que ele recebeu.
    public class Arquivos
    {
        public static string DizerTipo(string nome)
        {
            if (nome == "regulamento.txt") return "text/plain; charset=utf-8";
            if (nome == "regulamento.pdf") return "application/pdf";
            if (nome == "escudo.png") return "image/png";
            if (nome == "gol.mp4") return "video/mp4";
            if (nome == "tabela.xlsx") return "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
            if (nome == "escudo-trocado.png") return "text/plain";   // a imagem, com a etiqueta de texto
            throw new ErroDoPedido(404, $"Não temos o arquivo {nome}.");
        }

        public static string DizerArquivo(string nome)
        {
            return nome == "escudo-trocado.png" ? "escudo.png" : nome;
        }
    }
}
'''

CANAL = '''using System.Net.WebSockets;
using System.Text;

namespace PROJETO.Servidor
{
    // Manda um lance a cada 3 segundos, enquanto a página estiver aberta.
    public class CanalAoVivo
    {
        static string[] Lances = ["Começou: Laranja x Roxo", "Falta para o Roxo", "Iara chuta, e Enzo defende", "GOL do Roxo! Iara", "Fim do primeiro tempo"];

        public static async Task Contar(WebSocket canal)
        {
            try
            {
                for (int i = 0; canal.State == WebSocketState.Open; i++)
                {
                    string lance = Lances[i % Lances.Length];
                    await canal.SendAsync(Encoding.UTF8.GetBytes(lance), WebSocketMessageType.Text, true, CancellationToken.None);
                    await Task.Delay(3000);
                }
            }
            catch (WebSocketException)
            {
                // a página foi fechada: a conversa acabou
            }
        }
    }
}
'''

CABECA = '''                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Campeonato do Bairro</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
'''
PORTAL = '''namespace PROJETO.Paginas
{
    public class Portal
    {
        public static string Montar()
        {
            return """
''' + CABECA + '''                  <h1>Campeonato do Bairro</h1>
                  <ul class="menu">
                    <li><a href="/artilharia">Artilharia</a> quem fez mais gols</li>
                    <li><a href="/ao-vivo">Ao vivo</a> o jogo, lance por lance</li>
                    <li><a href="/arquivos">Arquivos</a> regulamento, escudo, vídeo e tabela</li>
                  </ul>
                  <p class="rodape">Campeonato, times e pessoas fictícios.</p>
                </body>
                </html>
                """;
        }
    }
}
'''
AOVIVO = '''namespace PROJETO.Paginas
{
    // A página abre uma conversa (WebSocket) com o servidor e escreve cada lance que chega.
    public class PaginaAoVivo
    {
        public static string Montar()
        {
            return """
''' + CABECA + '''                  <h1>Ao vivo</h1>
                  <ul id="lances" class="menu"></ul>
                  <p class="rodape">Os lances chegam sozinhos. Ninguém aperta F5.</p>
                  <script>
                    const canal = new WebSocket("ws://localhost:5080/ao-vivo/canal");
                    canal.onmessage = aviso => {
                      const linha = document.createElement("li");
                      linha.textContent = aviso.data;
                      document.getElementById("lances").prepend(linha);
                    };
                  </script>
                </body>
                </html>
                """;
        }
    }
}
'''
PAGINA_ARQUIVOS = '''namespace PROJETO.Paginas
{
    public class PaginaDosArquivos
    {
        public static string Montar()
        {
            return """
''' + CABECA + '''                  <h1>Arquivos</h1>
                  <ul class="menu">
                    <li><a href="/arquivos/regulamento.txt">regulamento.txt</a></li>
                    <li><a href="/arquivos/regulamento.pdf">regulamento.pdf</a></li>
                    <li><a href="/arquivos/escudo.png">escudo.png</a></li>
                    <li><a href="/arquivos/gol.mp4">gol.mp4</a></li>
                    <li><a href="/arquivos/tabela.xlsx">tabela.xlsx</a></li>
                    <li><a href="/arquivos/escudo-trocado.png">escudo-trocado.png</a></li>
                  </ul>
                </body>
                </html>
                """;
        }
    }
}
'''

CADASTRO = troque(c14.CADASTRO, ('''        // a ficha inteira: o que não veio fica vazio, ou zero
''', '''        // Quantos gols, em média, cada jogador do time fez
        public decimal Media(string? time)
        {
            List<Jogador> jogadores = Listar(time, null);
            decimal gols = jogadores.Sum(jogador => jogador.Gols);
            return gols / jogadores.Count;
        }

        // a ficha inteira: o que não veio fica vazio, ou zero
'''))
CONSERTADO = troque(CADASTRO, ('''            decimal gols = jogadores.Sum(jogador => jogador.Gols);
            return''', '''
            if (jogadores.Count == 0)
            {
                return 0;
            }

            decimal gols = jogadores.Sum(jogador => jogador.Gols);
            return'''))

LISTA = troque(c14.LISTA, ('"    Hora      Pedido                                    Código  O que o servidor fez"', '"    Hora      Pedido                              Código  O que o servidor fez"'), ('''            resposta.Headers.CacheControl = "no-store";
            await proximo(conversa);

            // O estilo e os escudos da página também não aparecem: hoje o assunto são as fichas.
            if (pedido.Path == "/estilo.css" || pedido.Path.StartsWithSegments("/escudos"))
            {
                return;
            }

            lock (this)
            {
                Quantos = Quantos + 1;
                string texto = $"{pedido.Method} {pedido.Path}{Uri.UnescapeDataString(pedido.QueryString.Value ?? "")}";
                Console.WriteLine($"{Quantos,3} {DateTime.Now:HH:mm:ss}  {texto,-42}{resposta.StatusCode,-8}{conversa.Items["fez"] ?? "nada mudou"}");
            }
''', '''            resposta.Headers.CacheControl = "no-store";
            await proximo(conversa);

            // O estilo e os escudos da página não aparecem. A conversa ao vivo foi anotada quando começou.
            if (pedido.Path != "/estilo.css" && !pedido.Path.StartsWithSegments("/escudos") && !conversa.WebSockets.IsWebSocketRequest)
            {
                Escrever(conversa, resposta.StatusCode, conversa.Items["fez"]?.ToString() ?? "nada mudou");
            }
        }

        public void Escrever(HttpContext conversa, int codigo, string oQueFez)
        {
            lock (this)
            {
                Quantos = Quantos + 1;
                HttpRequest pedido = conversa.Request;
                string texto = $"{pedido.Method} {pedido.Path}{Uri.UnescapeDataString(pedido.QueryString.Value ?? "")}";
                Console.WriteLine($"{Quantos,3} {DateTime.Now:HH:mm:ss}  {texto,-36}{codigo,-8}{oQueFez}");
            }
'''))
CORPO = troque(c14.CORPO, ('"O pedido chegou sem corpo. No Postman: Body, raw e JSON."', '"O pedido chegou sem corpo. No Insomnia: aba Body, JSON."'),
               ('"O corpo não chegou como JSON. No Postman: Body, raw e, na lista ao lado, JSON."', '"O corpo não chegou como JSON. Confira a etiqueta Content-Type: ela deve dizer application/json."'))
AVISOS = troque(c14.AVISOS, ('using Microsoft.AspNetCore.Diagnostics;\n', 'using System.Diagnostics;\nusing Microsoft.AspNetCore.Diagnostics;\n'),
                ('''                await Responder(conversa, erro.Codigo, erro.Message);
            }
''', '''                await Responder(conversa, erro.Codigo, erro.Message);
            }
            catch (Exception erro)
            {
                // Um erro do nosso código. Quem pediu recebe só um aviso; o detalhe fica nesta janela, para quem cuida do servidor.
                StackFrame? onde = new StackTrace(erro, true).GetFrames().FirstOrDefault(passo => passo.GetFileName() != null);
                conversa.Items["fez"] = $"ERRO NOSSO: {erro.GetType().Name} em {Path.GetFileName(onde?.GetFileName())}, linha {onde?.GetFileLineNumber()}";
                await Responder(conversa, 500, "O servidor teve um problema. Não foi o seu pedido: quem cuida do portal já foi avisado.");
            }
'''))
PAGINA = troque(c14.PAGINA, ('Mudou alguma coisa pela API? Aperte F5.</p>', 'Mudou alguma coisa pela API? Aperte F5.</p>\n                  <p><a href="/">Voltar ao portal</a></p>'))
ESTILO = c14.ESTILO + '.menu { list-style: none; padding: 0; font-size: 22px; }\n.menu li { border-bottom: 1px solid #D5DBE1; padding: 12px; }\n.menu a { font-weight: bold; margin-right: 12px; }\na { color: #0B4F9E; }\n'

# ---------------------------------------------------------------- os pedidos da aula num arquivo: o plano B do docente, sem o Insomnia
PEDIDOS = '''# Aula 15: os pedidos das atividades 3 e 4. Plano B, para quando o Insomnia não abrir.
# Os itens do navegador (/ranking, /ao-vivo e /arquivos) continuam no navegador, com o F12.

@portal = http://localhost:5080

### AT03, 1
GET {{portal}}/api/jogadores

### AT03, 2: falta um dado
POST {{portal}}/api/jogadores
Content-Type: application/json

{
  "time": "Verde",
  "posicao": "Gol",
  "gols": 0
}

### AT03, 3: o mesmo pedido, corrigido
POST {{portal}}/api/jogadores
Content-Type: application/json

{
  "nome": "Gabi",
  "time": "Verde",
  "posicao": "Gol",
  "gols": 0
}

### AT03, 4
DELETE {{portal}}/api/jogadores/6

### AT03, 5
GET {{portal}}/api/jogadores/99

### AT03, 6
DELETE {{portal}}/api/jogadores

### AT03, 7
GET {{portal}}/api/sumula

### AT03, 8
GET {{portal}}/api/media?time=Amarelo

### AT04: o espelho
GET {{portal}}/api/espelho

### AT04: o aviso em inglês
GET {{portal}}/api/aviso
Accept-Language: en

### AT04: as fichas como planilha
GET {{portal}}/api/jogadores
Accept: text/csv

### AT04: a súmula, com o crachá
GET {{portal}}/api/sumula
Authorization: Bearer arbitragem-2027

### AT04: um corpo JSON com a etiqueta errada
POST {{portal}}/api/jogadores
Content-Type: text/plain

{
  "nome": "Rui",
  "time": "Roxo",
  "posicao": "Ala",
  "gols": 0
}
'''

ARQUIVOS = {**c14.ARQUIVOS, 'Program.cs': PROGRAM, 'Jogadores/Cadastro.cs': CADASTRO, 'Servidor/ListaDePedidos.cs': LISTA, 'Servidor/Corpo.cs': CORPO, 'Servidor/Avisos.cs': AVISOS,
            'Servidor/Etiquetas.cs': ETIQUETAS, 'Servidor/Cracha.cs': CRACHA, 'Servidor/Arquivos.cs': ARQUIVOS_CS, 'Servidor/CanalAoVivo.cs': CANAL,
            'Paginas/PaginaDaArtilharia.cs': PAGINA, 'Paginas/Portal.cs': PORTAL, 'Paginas/PaginaAoVivo.cs': AOVIVO, 'Paginas/PaginaDosArquivos.cs': PAGINA_ARQUIVOS, 'wwwroot/estilo.css': ESTILO}
del ARQUIVOS['Pedidos.http']


def escrever(pasta, nome=API, trocas=()):
    for arq, texto in {**ARQUIVOS, **dict(trocas)}.items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto.replace('PROJETO', API), encoding='utf-8-sig' if arq.endswith('.cs') else 'utf-8')
    (pasta / f'{nome}.csproj').write_text(c13.CSPROJ, encoding='utf-8')
    (pasta / 'Properties').mkdir(exist_ok=True)
    (pasta / 'Properties' / 'launchSettings.json').write_text(c13.ajustes(PORTA), encoding='utf-8')


# ---------------------------------------------------------------- testes
class Ligado(c14.Ligada):
    """O portal já compilado, ligado de verdade, com a tela guardada."""
    def __init__(self, pasta=API):
        self.pasta, self.linhas = BUILD / 'programas' / pasta, []

    def __enter__(self):
        c14.API, antes = API, c14.API          # o mesmo jeito de ligar da Aula 14, com outro programa
        try:
            return super().__enter__()
        finally:
            c14.API = antes

    def cru(self, metodo, caminho, corpo=None, **etiquetas):
        """Manda só as etiquetas escolhidas (o http.client acrescenta Host e Accept-Encoding). Devolve código, cabeçalhos e bytes."""
        h = HTTPConnection('localhost', PORTA, timeout=10)
        h.request(metodo, caminho, body=None if corpo is None else corpo.encode('utf-8'), headers={k.replace('_', '-'): v for k, v in etiquetas.items()})
        r = h.getresponse()
        return r.status, dict(r.getheaders()), r.read()

    def ao_vivo(self, lances=2):
        """Abre a conversa ao vivo na mão, para ver o 101 de verdade."""
        s = socket.create_connection(('localhost', PORTA), timeout=10)
        chave = base64.b64encode(os.urandom(16)).decode()
        s.sendall(f'GET /ao-vivo/canal HTTP/1.1\r\nHost: localhost:{PORTA}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {chave}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
        dados = b''
        while b'\r\n\r\n' not in dados:
            dados += s.recv(4096)
        cabeca, resto = dados.split(b'\r\n\r\n', 1)
        textos = []
        while len(textos) < lances:
            while len(resto) < 2 or len(resto) < 2 + resto[1]:
                resto += s.recv(4096)
            textos.append(resto[2:2 + resto[1]].decode('utf-8'))
            resto = resto[2 + resto[1]:]
        s.close()
        return cabeca.decode().split('\r\n'), textos


def testar():
    if BUILD.exists():
        c5._apagar(BUILD)
    dados = {'data': time.strftime('%d/%m/%Y'), 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(), 'programas': {}}
    projetos = {API: (), 'AT07_Consertado': {'Jogadores/Cadastro.cs': CONSERTADO}.items()}
    for nome, trocas in projetos.items():
        escrever(BUILD / 'programas' / nome, API, trocas)
        shutil.copytree(ALUNO / API / 'Arquivos', BUILD / 'programas' / nome / 'Arquivos')

    def compile_um(nome):
        return nome, subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=BUILD / 'programas' / nome, capture_output=True, text=True, encoding='utf-8', errors='replace')
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:
        for nome, b in ex.map(compile_um, projetos):
            avisos = sorted({li.strip()[-220:] for li in b.stdout.splitlines() if ': warning ' in li or ': error ' in li})
            dados['programas'][nome] = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
            assert b.returncode == 0 and not avisos, avisos

    def guarde(caso, tela, nome=API):
        dados['programas'][nome]['execucoes'].append({'caso': caso, 'codigo_saida': 0, 'tela': tela, 'erro': [], 'linha_do_erro': ''})
        return tela

    def mostre(codigo, cab, corpo, so=()):
        """Uma resposta como o curl -i mostra: a primeira linha, as etiquetas escolhidas e o corpo."""
        from http.client import responses
        linhas = [f'HTTP/1.1 {codigo} {responses.get(codigo, "")}'.strip()] + [f'{n}: {cab[n]}' for n in so if n in cab]
        return '\n'.join(linhas) + '\n\n' + (corpo.decode('utf-8') if isinstance(corpo, bytes) else corpo).replace('\r\n', '\n')

    # AT03: provocar cada família, na ordem do caderno
    with Ligado() as s:
        cod, cab, texto, todos = s.pedir('GET', L)
        assert cod == 200 and len(todos) == 6 and cab['Content-Type'] == 'application/json; charset=utf-8'
        cod, cab, texto, r = s.pedir('POST', L, {'time': 'Verde', 'posicao': 'Gol', 'gols': 0})
        assert cod == 400 and 'nome' in r['erro']
        guarde('AT03 criar sem o nome (400)', texto)
        cod, cab, texto, novo = s.pedir('POST', L, {'nome': 'Gabi', 'time': 'Verde', 'posicao': 'Gol', 'gols': 0})
        assert cod == 201 and novo['id'] == 7 and cab['Location'] == f'{L}/7'
        guarde('AT03 criar', mostre(cod, cab, texto, ('Content-Type', 'Location')))
        assert s.pedir('DELETE', f'{L}/6')[0::2][:2] == (204, '')
        for caso, args, esperado in (('ficha 99', ('GET', f'{L}/99'), 404), ('endereço errado', ('GET', '/api/jogador'), 404), ('apagar a lista', ('DELETE', L), 405),
                                     ('súmula sem crachá', ('GET', '/api/sumula'), 401)):
            cod, cab, texto, r = s.pedir(*args)
            assert cod == esperado and r['erro'], (caso, cod, texto)
            guarde(f'AT03 {caso} ({cod})', texto)
        assert cab['WWW-Authenticate'] == 'Bearer'
        for time_, media in (('Azul', 4), ('Verde', 0.5), ('Laranja', 0), ('Roxo', 4)):          # o Léo saiu e a Gabi entrou no Verde
            assert s.pedir('GET', f'/api/media?time={time_}')[3] == {'time': time_, 'media': media}
        guarde('AT03 média do Azul', s.pedir('GET', '/api/media?time=Azul')[2])
        cod, _, texto, r = s.pedir('GET', '/api/media?time=Amarelo')
        assert cod == 500 and 'Divide' not in texto and '.cs' not in texto                      # o detalhe não vai para quem pediu
        guarde('AT03 média do Amarelo (500)', texto)
        cod, cab, corpo = s.cru('GET', '/ranking')
        assert cod == 301 and cab['Location'] == '/artilharia' and corpo == b''
        assert s.pedir('GET', '/artilharia')[0] == 200
        cabeca, lances = s.ao_vivo()
        assert cabeca[0] == 'HTTP/1.1 101 Switching Protocols' and lances == ['Começou: Laranja x Roxo', 'Falta para o Roxo']
        assert s.pedir('GET', '/ao-vivo/canal')[0] == 400
        tela = guarde('AT03 a tela do servidor', s.tela())
        linha = int(re.search(r'ERRO NOSSO: DivideByZeroException em Cadastro\.cs, linha (\d+)', tela)[1])
        assert 'gols / jogadores.Count' in CADASTRO.split('\n')[linha - 1], linha
        dados['linha_do_erro_500'] = linha
        assert '101     abriu a conversa ao vivo' in tela and tela.count('ao-vivo/canal') == 2

    # AT04: as etiquetas
    with Ligado() as s:
        cod, cab, texto, r = s.pedir('GET', '/api/espelho')
        assert cod == 200 and r == {'Método': 'GET', 'Host': f'localhost:{PORTA}', 'User-Agent': '(não veio)', 'Accept': '(não veio)', 'Accept-Language': '(não veio)', 'Content-Type': '(não veio)',
                                    'Authorization': '(não veio)', 'Outras': '1'}
        assert json.loads(s.cru('POST', '/api/espelho', '{}', Content_Type='application/json')[2])['Método'] == 'POST'
        for idioma, comeco, esperado in (('en', 'The Saturday', 'en'), ('es', 'Los partidos', 'es'), ('pt-BR,pt;q=0.9,en;q=0.8', 'Os jogos', 'pt'), ('ja', 'Os jogos', 'pt'), ('ja, en;q=0.5', 'The Saturday', 'en')):
            cod, cab, corpo = s.cru('GET', '/api/aviso', Accept_Language=idioma)
            r = json.loads(corpo)
            assert cod == 200 and r['aviso'].startswith(comeco) and r['idioma'] == cab['Content-Language'] == esperado, (idioma, r)
            guarde(f'AT04 aviso, Accept-Language: {idioma}', corpo.decode('utf-8').replace('\r\n', '\n'))
        assert s.pedir('GET', '/api/aviso')[3]['idioma'] == 'pt'
        cod, cab, corpo = s.cru('GET', L, Accept='text/csv')
        assert cod == 200 and cab['Content-Type'] == 'text/csv; charset=utf-8' and corpo.decode('utf-8').split('\n')[:2] == ['ficha;nome;time;posicao;gols', '1;Bia;Azul;Ala;3']
        guarde('AT04 as fichas em csv', corpo.decode('utf-8'))
        assert s.cru('GET', L, Accept='application/json')[1]['Content-Type'].startswith('application/json') and s.cru('GET', L, Accept='application/xml')[1]['Content-Type'].startswith('application/json')
        cod, cab, corpo = s.cru('GET', '/api/sumula', Authorization='Bearer arbitragem-2027')
        assert cod == 200
        guarde('AT04 a súmula', corpo.decode('utf-8').replace('\r\n', '\n'))
        for cracha, esperado in (('Bearer torcida-2027', 403), ('Bearer arbitragem', 401), ('arbitragem-2027', 401)):
            cod, _, corpo = s.cru('GET', '/api/sumula', Authorization=cracha)
            assert cod == esperado
            guarde(f'AT04 súmula, {cracha} ({cod})', corpo.decode('utf-8').replace('\r\n', '\n'))
        rui = '{"nome": "Rui", "time": "Roxo", "posicao": "Ala", "gols": 0}'
        cod, _, corpo = s.cru('POST', L, rui, Content_Type='text/plain')
        assert cod == 415 and len(s.pedir('GET', L)[3]) == 6
        guarde('AT04 a etiqueta trocada (415)', corpo.decode('utf-8').replace('\r\n', '\n'))
        assert s.cru('POST', L, rui, Content_Type='application/json')[0] == 201 and s.cru('POST', L, rui[:-1], Content_Type='application/json')[0] == 400
        guarde('AT04 a tela do servidor', s.tela())

    # AT05: os tipos de mídia
    with Ligado() as s:
        tipos = {'regulamento.txt': 'text/plain; charset=utf-8', 'regulamento.pdf': 'application/pdf', 'escudo.png': 'image/png', 'gol.mp4': 'video/mp4',
                 'tabela.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'escudo-trocado.png': 'text/plain'}
        corpos = {}
        for nome, tipo in tipos.items():
            cod, cab, corpos[nome] = s.cru('GET', f'/arquivos/{nome}')
            assert cod == 200 and cab['Content-Type'] == tipo and cab['X-Content-Type-Options'] == 'nosniff', (nome, cab)
        assert corpos['escudo.png'] == corpos['escudo-trocado.png'] and corpos['escudo.png'][:4] == b'\x89PNG'      # o mesmo arquivo, duas etiquetas
        assert s.cru('GET', '/arquivos/gol.mp4', Range='bytes=0-99')[0] == 206                                       # o vídeo vai em pedaços
        assert s.cru('GET', '/arquivos/nada.zip')[0] == 404
        for p in ('/', '/artilharia', '/ao-vivo', '/arquivos'):
            assert s.cru('GET', p)[1]['Content-Type'] == 'text/html; charset=utf-8'
        assert s.cru('GET', '/estilo.css')[1]['Content-Type'] == 'text/css' and s.cru('GET', '/escudos/azul.svg')[1]['Content-Type'] == 'image/svg+xml'
        guarde('AT05 a tela do servidor', s.tela())

    # AT07: o servidor consertado
    with Ligado('AT07_Consertado') as s:
        cod, _, texto, r = s.pedir('GET', '/api/media?time=Amarelo')
        assert cod == 200 and r == {'time': 'Amarelo', 'media': 0} and s.pedir('GET', '/api/media?time=Verde')[3]['media'] == 1.5
        guarde('AT07 média do Amarelo, depois do conserto', texto, 'AT07_Consertado')
        guarde('AT07 a tela do servidor', s.tela(), 'AT07_Consertado')

    # o plano B: cada pedido do arquivo .http responde o que o caderno espera
    esperados = [200, 400, 201, 204, 404, 405, 401, 500, 200, 200, 200, 200, 415]
    with Ligado() as s:
        lidos = ler_http(PEDIDOS)
        assert [s.cru(m, e.replace(f'http://localhost:{PORTA}', ''), corpo, **{k.replace('-', '_'): v for k, v in cab.items()})[0] for _, m, e, cab, corpo in lidos] == esperados

    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for n, p in dados['programas'].items():
        for e in p['execucoes']:
            print(f'--- {n}: {e["caso"]}\n{e["tela"].rstrip()}')
    print('\ntudo certo; erro 500 na linha', dados['linha_do_erro_500'])


def ler_http(texto):
    """Como o da Aula 14, mas devolve todas as etiquetas do pedido."""
    variaveis = {m[1]: m[2].strip() for m in re.finditer(r'(?m)^@(\w+)\s*=\s*(.+)$', texto)}
    pedidos = []
    for bloco in re.split(r'(?m)^###', texto)[1:]:
        titulo, _, resto = bloco.partition('\n')
        cabeca, _, corpo = resto.strip('\n').partition('\n\n')
        primeira, *etiquetas = cabeca.split('\n')
        metodo, endereco = re.sub(r'\{\{(\w+)\}\}', lambda m: variaveis[m[1]], primeira).split()
        pedidos.append((titulo.strip(), metodo, endereco, dict(e.split(': ', 1) for e in etiquetas), corpo.strip() or None))
    return pedidos


def gerar():
    escrever(ALUNO / API)
    GAB.mkdir(parents=True, exist_ok=True)
    (GAB / 'Cadastro_consertado.cs').write_text(CONSERTADO.replace('PROJETO', API), encoding='utf-8-sig')
    plano_b = DOC / 'Plano_B'
    plano_b.mkdir(parents=True, exist_ok=True)
    (plano_b / 'Pedidos_da_Aula_015.http').write_text(PEDIDOS, encoding='utf-8')
    print('gerado em', ALUNO.relative_to(AULA))


if __name__ == '__main__':
    gerar()
    if 'testar' in sys.argv:
        testar()
