# -*- coding: utf-8 -*-
"""Gera a API do campeonato, pronta, da Aula 14 de Programação Back-End (métodos HTTP e parâmetros) e testa tudo.

Sequência: do objeto ao JSON, no papel (AT01); a secretaria do campeonato, com fichas (AT02); ver, no Postman (AT03); criar, trocar e
apagar, no Postman (AT04); o dia de transferência, guardado num arquivo .http (AT05); entrada, processamento e saída (AT06); mandar
duas vezes (AT07). O aluno liga a API e conversa com ela: escrever uma é assunto das Aulas 17 em diante.

Regra única da aula: o método diz o que fazer; o endereço diz com quem; o corpo leva os dados.

Uso: python codigo_be_a014.py testar     compila, liga a API e guarda as respostas reais em build/be_a014/execucoes.json
     python codigo_be_a014.py            só gera os arquivos
"""
import json
import re
import subprocess
import sys
import threading
import time
from http.client import HTTPConnection
from pathlib import Path

import codigo_a005 as c5
import codigo_be_a013 as c13
import codigo_be_base as base
from codigo_be_a001 import UC

AULA = UC / 'Aula_014'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a014'
API, PORTA = 'AT03_ApiDoCampeonato', 5080

PROGRAM = '''using PROJETO.Jogadores;
using PROJETO.Paginas;
using PROJETO.Servidor;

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
'''

JOGADOR = '''namespace PROJETO.Jogadores
{
    public class Jogador
    {
        public int Id { get; set; }
        public string Nome { get; set; } = "";
        public string Time { get; set; } = "";
        public string Posicao { get; set; } = "";
        public int Gols { get; set; }
    }
}
'''

FICHA = '''namespace PROJETO.Jogadores
{
    // O que chega no corpo do pedido. O "?" quer dizer: pode não ter vindo.
    // Não existe Id aqui: quem escolhe o número da ficha é o servidor.
    public class FichaRecebida
    {
        public string? Nome { get; set; }
        public string? Time { get; set; }
        public string? Posicao { get; set; }
        public int? Gols { get; set; }

        public string DizerCampos()
        {
            List<string> campos = new List<string>();

            if (Nome != null) campos.Add("nome");
            if (Time != null) campos.Add("time");
            if (Posicao != null) campos.Add("posicao");
            if (Gols != null) campos.Add("gols");

            return string.Join(", ", campos);
        }
    }
}
'''

CADASTRO = '''using System.Text.Json;
using PROJETO.Servidor;

namespace PROJETO.Jogadores
{
    public class Cadastro
    {
        List<Jogador> Fichas;
        int Proximo;

        public int Quantos => Fichas.Count;

        public Cadastro(string caminho)
        {
            string texto = File.ReadAllText(caminho);
            Fichas = JsonSerializer.Deserialize<List<Jogador>>(texto, JsonSerializerOptions.Web) ?? new List<Jogador>();
            Proximo = Fichas.Count == 0 ? 1 : Fichas.Max(ficha => ficha.Id) + 1;
        }

        public List<Jogador> Listar(string? time, string? posicao)
        {
            return Fichas.Where(ficha => Combina(ficha.Time, time) && Combina(ficha.Posicao, posicao)).ToList();
        }

        public Jogador Buscar(int id)
        {
            return Fichas.FirstOrDefault(ficha => ficha.Id == id) ?? throw new ErroDoPedido(404, $"Não temos a ficha {id}.");
        }

        public Jogador Criar(FichaRecebida ficha)
        {
            Conferir(ficha, true);
            Jogador novo = new Jogador { Id = Proximo };
            Preencher(novo, ficha);
            Fichas.Add(novo);
            Proximo = Proximo + 1;   // um número apagado não volta a ser usado
            return novo;
        }

        public Jogador TrocarTudo(int id, FichaRecebida ficha)
        {
            Jogador jogador = Buscar(id);
            Conferir(ficha, true);
            Preencher(jogador, ficha);
            return jogador;
        }

        public Jogador TrocarParte(int id, FichaRecebida ficha)
        {
            Jogador jogador = Buscar(id);
            Conferir(ficha, false);
            jogador.Nome = ficha.Nome ?? jogador.Nome;
            jogador.Time = ficha.Time ?? jogador.Time;
            jogador.Posicao = ficha.Posicao ?? jogador.Posicao;
            jogador.Gols = ficha.Gols ?? jogador.Gols;
            return jogador;
        }

        public void Apagar(int id)
        {
            Fichas.Remove(Buscar(id));
        }

        // a ficha inteira: o que não veio fica vazio, ou zero
        static void Preencher(Jogador jogador, FichaRecebida ficha)
        {
            jogador.Nome = ficha.Nome ?? "";
            jogador.Time = ficha.Time ?? "";
            jogador.Posicao = ficha.Posicao ?? "";
            jogador.Gols = ficha.Gols ?? 0;
        }

        static void Conferir(FichaRecebida ficha, bool inteira)
        {
            if (!inteira && ficha.DizerCampos() == "")
            {
                throw new ErroDoPedido(400, "O corpo não tem nenhum campo da ficha: nome, time, posicao ou gols.");
            }

            if (inteira && ficha.Nome == null || ficha.Nome != null && ficha.Nome.Trim() == "")
            {
                throw new ErroDoPedido(400, "Falta o nome. Sem nome, não há ficha.");
            }

            if (ficha.Gols < 0)
            {
                throw new ErroDoPedido(400, "Os gols não podem ser menores que zero.");
            }
        }

        static bool Combina(string valor, string? filtro)
        {
            return string.IsNullOrWhiteSpace(filtro) || valor.Equals(filtro.Trim(), StringComparison.CurrentCultureIgnoreCase);
        }
    }
}
'''

LISTA = '''namespace PROJETO.Servidor
{
    // Mostra na tela preta cada pedido que chega, o que o servidor fez e o código da resposta.
    public class ListaDePedidos
    {
        int Quantos = 0;

        public ListaDePedidos(string titulo, string endereco)
        {
            Console.WriteLine(titulo);
            Console.WriteLine($"Endereço: {endereco}");
            Console.WriteLine("Para desligar, feche esta janela. Ao ligar de novo, as fichas voltam ao começo.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Pedido                                    Código  O que o servidor fez");
        }

        public void Explicar(HttpContext conversa, string oQueFez)
        {
            conversa.Items["fez"] = oQueFez;
        }

        public async Task Anotar(HttpContext conversa, RequestDelegate proximo)
        {
            HttpRequest pedido = conversa.Request;
            HttpResponse resposta = conversa.Response;

            // O navegador faz alguns pedidos por conta própria. Eles ficam fora da lista.
            if (pedido.Path == "/favicon.ico" || pedido.Path.StartsWithSegments("/.well-known") || pedido.Headers.ContainsKey("Sec-Purpose"))
            {
                resposta.StatusCode = 204;
                return;
            }

            resposta.Headers.CacheControl = "no-store";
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
        }
    }
}
'''

CORPO = '''using System.Text.Json;
using PROJETO.Jogadores;

namespace PROJETO.Servidor
{
    // Lê o corpo do pedido e transforma o JSON num objeto. Se não der, explica o motivo.
    public class Corpo
    {
        public static async Task<FichaRecebida> Ler(HttpRequest pedido)
        {
            string texto = await new StreamReader(pedido.Body).ReadToEndAsync();

            if (texto.Trim() == "")
            {
                throw new ErroDoPedido(400, "O pedido chegou sem corpo. No Postman: Body, raw e JSON.");
            }

            if (!pedido.HasJsonContentType())
            {
                throw new ErroDoPedido(415, "O corpo não chegou como JSON. No Postman: Body, raw e, na lista ao lado, JSON.");
            }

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

ERRO = '''namespace PROJETO.Servidor
{
    // Um pedido que não dá para atender: leva o código e a explicação.
    public class ErroDoPedido : Exception
    {
        public int Codigo { get; private set; }

        public ErroDoPedido(int codigo, string mensagem) : base(mensagem)
        {
            Codigo = codigo;
        }
    }
}
'''

AVISOS = '''using Microsoft.AspNetCore.Diagnostics;

namespace PROJETO.Servidor
{
    // Todo erro volta como JSON, com uma frase que ajuda quem pediu.
    public class Avisos
    {
        public static async Task TratarErros(HttpContext conversa, RequestDelegate proximo)
        {
            try
            {
                await proximo(conversa);
            }
            catch (ErroDoPedido erro)
            {
                await Responder(conversa, erro.Codigo, erro.Message);
            }
        }

        public static async Task Escrever(StatusCodeContext aviso)
        {
            HttpContext conversa = aviso.HttpContext;
            int codigo = conversa.Response.StatusCode;
            string mensagem = codigo == 405
                ? $"Este endereço não aceita {conversa.Request.Method}. Ele aceita: {conversa.Response.Headers.Allow}."
                : $"Não temos o endereço {conversa.Request.Path}.";
            await Responder(conversa, codigo, mensagem);
        }

        static async Task Responder(HttpContext conversa, int codigo, string mensagem)
        {
            conversa.Response.StatusCode = codigo;
            await conversa.Response.WriteAsJsonAsync(new { erro = mensagem });
        }
    }
}
'''

JSON = '''using System.Text.Encodings.Web;
using System.Text.Unicode;
using Microsoft.AspNetCore.Http.Json;

namespace PROJETO.Servidor
{
    // O JSON sai com uma linha para cada campo e com os acentos como são.
    public class Json
    {
        public static void Configurar(JsonOptions opcoes)
        {
            opcoes.SerializerOptions.WriteIndented = true;
            opcoes.SerializerOptions.Encoder = JavaScriptEncoder.Create(UnicodeRanges.All);
        }
    }
}
'''

PAGINA = '''using PROJETO.Jogadores;

namespace PROJETO.Paginas
{
    public class PaginaDaArtilharia
    {
        static string[] ComEscudo = ["azul", "verde", "laranja", "roxo"];

        public static string Montar(List<Jogador> jogadores)
        {
            string linhas = "";

            foreach (Jogador jogador in jogadores.OrderByDescending(jogador => jogador.Gols))
            {
                string time = jogador.Time.ToLower();
                string escudo = ComEscudo.Contains(time) ? $"<img src=\\"/escudos/{time}.svg\\" alt=\\"\\">" : "";
                linhas = linhas + $"    <tr><td>{jogador.Id}</td><td>{Texto.Limpar(jogador.Nome)}</td><td>{escudo}{Mostrar(jogador.Time)}</td>"
                    + $"<td>{Mostrar(jogador.Posicao)}</td><td class=\\"gols\\">{jogador.Gols}</td></tr>\\n";
            }

            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Campeonato do Bairro</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1>Campeonato do Bairro</h1>
                  <h2>Artilharia</h2>
                  <table>
                    <tr><th>Ficha</th><th>Nome</th><th>Time</th><th>Posição</th><th>Gols</th></tr>
                {linhas}  </table>
                  <p class="rodape">{jogadores.Count} fichas. Mudou alguma coisa pela API? Aperte F5.</p>
                </body>
                </html>
                """;
        }

        static string Mostrar(string texto)
        {
            return texto == "" ? "(vazio)" : Texto.Limpar(texto);
        }
    }
}
'''

ESTILO = '''body { font-family: Calibri, Arial, sans-serif; max-width: 760px; margin: 32px auto; padding: 0 16px; color: #1F2933; }
h1 { background: #0B4F9E; color: white; padding: 12px 20px; border-radius: 10px; }
table { border-collapse: collapse; width: 100%; font-size: 20px; }
th, td { border-bottom: 1px solid #D5DBE1; padding: 8px 12px; text-align: left; }
td img { width: 26px; height: 26px; vertical-align: middle; margin-right: 8px; }
.gols { font-weight: bold; font-size: 24px; }
.rodape { color: #56606B; }
'''

JOGADORES = [(1, 'Bia', 'Azul', 'Ala', 3), (2, 'Caio', 'Azul', 'Pivô', 5), (3, 'Duda', 'Verde', 'Fixo', 1), (4, 'Enzo', 'Laranja', 'Gol', 0),
             (5, 'Iara', 'Roxo', 'Ala', 4), (6, 'Léo', 'Verde', 'Ala', 2)]
CAMPOS = ('id', 'nome', 'time', 'posicao', 'gols')
DADOS = json.dumps([dict(zip(CAMPOS, j)) for j in JOGADORES], ensure_ascii=False, indent=2) + '\n'

# ---------------------------------------------------------------- o arquivo de pedidos (AT05)
PEDIDOS = '''# Dia de transferência: os pedidos da secretaria do campeonato
# Dupla:
#
# Como funciona:
#   - cada pedido começa numa linha com ###;
#   - o método e o endereço ficam na mesma linha;
#   - se tiver corpo: a linha Content-Type, uma linha em branco e o JSON.
# Para enviar, clique em "Enviar solicitação", em cima do pedido.

@api = http://localhost:5080/api/jogadores

### a) Quem joga no Verde? (pronto: é o modelo)
GET {{api}}?time=Verde

### b) Chegou gente nova: Nina, do Roxo, Ala, nenhum gol
POST {{api}}
Content-Type: application/json

{
  "nome": "Nina",
  "time": "Roxo",
  "posicao": "Ala",
  "gols": 0
}

### c) A ficha 2 marcou mais um gol. Agora são 6


### d) A ficha 3 estava toda errada. O certo: Duda, do Laranja, Ala, 2 gols


### e) A ficha 4 saiu do campeonato


### f) O que dá para fazer no endereço da lista?


### Para conferir: a lista no fim do dia
GET {{api}}
'''
PRONTO = (PEDIDOS.replace('Dupla:', 'Dupla: exemplo de resolução')
          .replace('Agora são 6\n\n', '''Agora são 6
PATCH {{api}}/2
Content-Type: application/json

{
  "gols": 6
}
''')
          .replace('Ala, 2 gols\n\n', '''Ala, 2 gols
PUT {{api}}/3
Content-Type: application/json

{
  "nome": "Duda",
  "time": "Laranja",
  "posicao": "Ala",
  "gols": 2
}
''')
          .replace('saiu do campeonato\n\n', 'saiu do campeonato\nDELETE {{api}}/4\n')
          .replace('endereço da lista?\n\n', 'endereço da lista?\nOPTIONS {{api}}\n'))

ARQUIVOS = {'Program.cs': PROGRAM, 'Jogadores/Jogador.cs': JOGADOR, 'Jogadores/FichaRecebida.cs': FICHA, 'Jogadores/Cadastro.cs': CADASTRO,
            'Servidor/ListaDePedidos.cs': LISTA, 'Servidor/Corpo.cs': CORPO, 'Servidor/ErroDoPedido.cs': ERRO, 'Servidor/Avisos.cs': AVISOS,
            'Servidor/Json.cs': JSON, 'Paginas/PaginaDaArtilharia.cs': PAGINA, 'Paginas/Texto.cs': c13.TEXTO, 'jogadores.json': DADOS,
            'Pedidos.http': PEDIDOS, 'wwwroot/estilo.css': ESTILO, **{f'wwwroot/escudos/{n}.svg': c13.escudo(n) for n in c13.CORES}}


def escrever(pasta):
    for arq, texto in ARQUIVOS.items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto.replace('PROJETO', API), encoding='utf-8-sig' if arq.endswith('.cs') else 'utf-8')
    (pasta / f'{API}.csproj').write_text(c13.CSPROJ, encoding='utf-8')
    (pasta / 'Properties').mkdir(exist_ok=True)
    (pasta / 'Properties' / 'launchSettings.json').write_text(c13.ajustes(PORTA), encoding='utf-8')


# ---------------------------------------------------------------- testes
class Ligada:
    """Liga a API já compilada, guarda a tela dela e desliga no fim."""
    def __init__(self):
        self.pasta, self.linhas = BUILD / 'programas' / API, []

    def __enter__(self):
        self.p = subprocess.Popen([str(self.pasta / 'bin' / 'Debug' / 'net10.0' / f'{API}.exe')], cwd=self.pasta, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        self.leitor = threading.Thread(target=lambda: self.linhas.extend(iter(self.p.stdout.readline, b'')), daemon=True)
        self.leitor.start()
        for _ in range(80):
            try:
                HTTPConnection('localhost', PORTA, timeout=1).connect()
                break
            except OSError:
                time.sleep(0.1)
        return self

    def __exit__(self, *_):
        self.p.kill()
        self.p.wait()
        self.leitor.join(3)

    def pedir(self, metodo, caminho, corpo=None, tipo='application/json'):
        """Devolve o código, os cabeçalhos, o texto e o JSON da resposta."""
        h = HTTPConnection('localhost', PORTA, timeout=10)
        dados = None if corpo is None else (corpo if isinstance(corpo, str) else json.dumps(corpo, ensure_ascii=False)).encode('utf-8')
        h.request(metodo, caminho, body=dados, headers={'Content-Type': tipo} if corpo is not None else {})
        r = h.getresponse()
        texto = r.read().decode('utf-8').replace('\r\n', '\n')
        ehjson = 'json' in (r.getheader('Content-Type') or '')
        return r.status, dict(r.getheaders()), texto, json.loads(texto) if ehjson else None

    def tela(self):
        time.sleep(0.2)
        return b''.join(self.linhas).decode(f'cp{base.ctypes.windll.kernel32.GetOEMCP()}', 'replace').replace('\r\n', '\n')


def ler_http(texto):
    """Lê um arquivo .http e devolve (título, método, endereço, tipo, corpo). Só o que a aula usa."""
    variaveis, pedidos = {}, []
    for bloco in re.split(r'(?m)^###', texto):
        linhas = [li for li in bloco.split('\n')]
        titulo, resto = linhas[0].strip(), linhas[1:] if pedidos or not bloco.startswith('#') else linhas
        for li in list(resto):
            m = re.match(r'@(\w+)\s*=\s*(.+)', li)
            if m:
                variaveis[m[1]] = m[2].strip()
        uteis = [li for li in resto if not li.startswith(('#', '@'))]
        while uteis and not uteis[0].strip():
            uteis.pop(0)
        if not uteis:
            continue
        linha = re.sub(r'\{\{(\w+)\}\}', lambda m: variaveis[m[1]], uteis[0])
        metodo, endereco = linha.split()
        vazia = next((i for i, li in enumerate(uteis) if not li.strip()), len(uteis))
        cab = dict(li.split(': ', 1) for li in uteis[1:vazia])
        corpo = '\n'.join(uteis[vazia:]).strip() or None
        pedidos.append((titulo, metodo, endereco, cab.get('Content-Type', ''), corpo))
    return pedidos


def testar():
    if BUILD.exists():
        c5._apagar(BUILD)
    dados = {'data': time.strftime('%d/%m/%Y'), 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(), 'programas': {}}
    escrever(BUILD / 'programas' / API)
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=BUILD / 'programas' / API, capture_output=True, text=True, encoding='utf-8', errors='replace')
    avisos = sorted({li.strip()[-220:] for li in b.stdout.splitlines() if ': warning ' in li or ': error ' in li})
    dados['programas'][API] = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
    assert b.returncode == 0 and not avisos, avisos

    def guarde(caso, tela):
        dados['programas'][API]['execucoes'].append({'caso': caso, 'codigo_saida': 0, 'tela': tela, 'erro': [], 'linha_do_erro': ''})
        return tela
    L = '/api/jogadores'

    # AT03: ver
    with Ligada() as s:
        cod, cab, texto, todos = s.pedir('GET', L)
        assert cod == 200 and [tuple(j.values()) for j in todos] == JOGADORES and 'Léo' in texto and 'Pivô' in texto and cab['Content-Type'].startswith('application/json')
        guarde('AT03 a lista toda', texto)
        guarde('AT03 a ficha 2', s.pedir('GET', f'{L}/2')[2])
        cod, _, texto, _ = s.pedir('GET', f'{L}/99')
        assert cod == 404
        guarde('AT03 a ficha 99', texto)
        cod, _, texto, r = s.pedir('GET', f'{L}?time=Azul')
        assert cod == 200 and [j['id'] for j in r] == [1, 2]
        guarde('AT03 filtro time', texto)
        assert [j['id'] for j in s.pedir('GET', f'{L}?posicao=Ala')[3]] == [1, 5, 6]
        r = s.pedir('GET', f'{L}?posicao=Ala&time=Verde')
        assert [j['id'] for j in r[3]] == [6]
        guarde('AT03 dois filtros', r[2])
        assert s.pedir('GET', f'{L}?time=Amarelo')[:1] == (200,) and s.pedir('GET', f'{L}?time=Amarelo')[3] == []      # filtro sem ninguém não é erro
        guarde('AT03 filtro vazio', s.pedir('GET', f'{L}?time=Amarelo')[2])
        assert [j['id'] for j in s.pedir('GET', f'{L}?time=azul')[3]] == [1, 2] and len(s.pedir('GET', f'{L}?tme=Azul')[3]) == 6     # nome errado: ignorado
        assert [j['id'] for j in s.pedir('GET', f'{L}?posicao=Piv%C3%B4')[3]] == [2]
        cod, _, texto, _ = s.pedir('GET', '/api/jogador')
        assert cod == 404 and 'Não temos o endereço' in texto
        guarde('AT03 endereço errado', texto)
        guarde('AT03 a tela do servidor', s.tela())

    # AT04: criar, trocar e apagar
    with Ligada() as s:
        cod, cab, texto, novo = s.pedir('POST', L, {'nome': 'Gabi', 'time': 'Verde', 'posicao': 'Gol', 'gols': 0})
        assert cod == 201 and novo['id'] == 7 and cab['Location'] == f'{L}/7'
        guarde('AT04 criar', texto)
        assert len(s.pedir('GET', L)[3]) == 7
        cod, _, texto, r = s.pedir('PATCH', f'{L}/1', {'gols': 4})
        assert cod == 200 and r == {'id': 1, 'nome': 'Bia', 'time': 'Azul', 'posicao': 'Ala', 'gols': 4}
        guarde('AT04 trocar um pedaço', texto)
        cod, _, texto, r = s.pedir('PUT', f'{L}/5', {'nome': 'Iara', 'time': 'Azul', 'posicao': 'Fixo', 'gols': 4})
        assert cod == 200 and r == {'id': 5, 'nome': 'Iara', 'time': 'Azul', 'posicao': 'Fixo', 'gols': 4}
        guarde('AT04 trocar tudo', texto)
        cod, _, texto, r = s.pedir('PUT', f'{L}/5', {'nome': 'Iara', 'gols': 5})
        assert cod == 200 and r == {'id': 5, 'nome': 'Iara', 'time': '', 'posicao': '', 'gols': 5}      # o PUT pela metade perde o resto
        guarde('AT04 trocar tudo, faltando campos', texto)
        assert '(vazio)' in s.pedir('GET', '/')[2]
        cod, _, texto, _ = s.pedir('DELETE', f'{L}/6')
        assert cod == 204 and texto == ''
        cod, _, texto, _ = s.pedir('DELETE', f'{L}/6')
        assert cod == 404
        guarde('AT04 apagar de novo', texto)
        cod, cab, texto, _ = s.pedir('OPTIONS', L)
        assert cod == 204 and cab['Allow'] == 'GET, POST, OPTIONS' and texto == ''
        assert s.pedir('OPTIONS', f'{L}/1')[1]['Allow'] == 'GET, PUT, PATCH, DELETE, OPTIONS'
        # os erros que a turma vai cometer
        for caso, args, esperado in (('texto no lugar de JSON', ('POST', L, '{"nome": "Gabi"}', 'text/plain'), 415), ('sem corpo', ('POST', L), 400),
                                     ('sem nome', ('POST', L, {'time': 'Azul'}), 400), ('gols com aspas', ('PATCH', f'{L}/1', {'gols': '4a'}), 400),
                                     ('falta vírgula', ('POST', L, '{\n  "nome": "Gabi"\n  "time": "Azul"\n}'), 400), ('campo que não existe', ('PATCH', f'{L}/1', {'gol': 4}), 400),
                                     ('gols negativos', ('PATCH', f'{L}/1', {'gols': -1}), 400), ('apagar a lista toda', ('DELETE', L), 405),
                                     ('criar numa ficha', ('POST', f'{L}/1', {'nome': 'x'}), 405), ('trocar ficha que não existe', ('PUT', f'{L}/99', {'nome': 'x'}), 404)):
            cod, cab, texto, r = s.pedir(*args)
            assert cod == esperado and r['erro'], (caso, cod, texto)
            guarde(f'erro: {caso} ({cod})', texto)
        assert s.pedir('PATCH', f'{L}/1', {'gols': '4'})[0] == 200               # "4" com aspas o servidor entende; "4a" não
        assert s.pedir('GET', f'{L}/1')[3]['nome'] == 'Bia'                    # nenhum erro mudou a ficha 1
        guarde('AT04 a tela do servidor', s.tela())
        outra = subprocess.run([str(s.pasta / 'bin' / 'Debug' / 'net10.0' / f'{API}.exe')], cwd=s.pasta, capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        dupla = outra.stdout.decode(f'cp{base.ctypes.windll.kernel32.GetOEMCP()}').replace('\r\n', '\n')
        assert 'Já existe um servidor ligado' in dupla, dupla
        guarde('ligada duas vezes', dupla)

    # AT05: os arquivos .http, o do aluno (só a e b) e o do gabarito (completo)
    assert [p[1] for p in ler_http(PEDIDOS)] == ['GET', 'POST', 'GET'] and [p[1] for p in ler_http(PRONTO)] == ['GET', 'POST', 'PATCH', 'PUT', 'DELETE', 'OPTIONS', 'GET']
    with Ligada() as s:
        assert len(s.pedir('GET', L)[3]) == 6                                                    # ligou de novo: voltou ao começo
        codigos = []
        for titulo, metodo, endereco, tipo, corpo in ler_http(PRONTO):
            cod, cab, texto, r = s.pedir(metodo, endereco.replace(f'http://localhost:{PORTA}', ''), corpo, tipo or 'application/json')
            codigos.append(cod)
        assert codigos == [200, 201, 200, 200, 204, 204, 200], codigos
        assert [tuple(j.values()) for j in r] == [(1, 'Bia', 'Azul', 'Ala', 3), (2, 'Caio', 'Azul', 'Pivô', 6), (3, 'Duda', 'Laranja', 'Ala', 2),
                                                   (5, 'Iara', 'Roxo', 'Ala', 4), (6, 'Léo', 'Verde', 'Ala', 2), (7, 'Nina', 'Roxo', 'Ala', 0)]
        guarde('AT05 a lista no fim do dia', texto)
        guarde('AT05 a tela do servidor', s.tela())

    # AT07: mandar duas vezes
    with Ligada() as s:
        nina = {'nome': 'Nina', 'time': 'Roxo', 'posicao': 'Ala', 'gols': 0}
        assert [s.pedir('POST', L, nina)[3]['id'] for _ in range(2)] == [7, 8]
        assert s.pedir('PATCH', f'{L}/2', {'gols': 6})[2] == s.pedir('PATCH', f'{L}/2', {'gols': 6})[2]
        inteira = {'nome': 'Duda', 'time': 'Laranja', 'posicao': 'Ala', 'gols': 2}
        assert s.pedir('PUT', f'{L}/3', inteira)[2] == s.pedir('PUT', f'{L}/3', inteira)[2]
        assert [s.pedir('DELETE', f'{L}/4')[0] for _ in range(2)] == [204, 404] and len(s.pedir('GET', L)[3]) == 7
        assert s.pedir('DELETE', f'{L}/8')[0] == 204 and s.pedir('POST', L, nina)[3]['id'] == 9          # o número apagado não volta
        guarde('AT07 a tela do servidor', s.tela())

    # AT06: as três notícias, a pergunta 4 e a dica do material teórico (GET, muda, PUT com a ficha inteira)
    with Ligada() as s:
        cod, _, texto, r = s.pedir('GET', f'{L}?time=Roxo')
        assert cod == 200 and [j['id'] for j in r] == [5]
        guarde('AT06 quem joga no Roxo', texto)
        cod, _, texto, r = s.pedir('PATCH', f'{L}/6', {'posicao': 'Fixo'})
        assert cod == 200 and r == {'id': 6, 'nome': 'Léo', 'time': 'Verde', 'posicao': 'Fixo', 'gols': 2}
        guarde('AT06 Léo agora é Fixo', texto)
        cod, _, texto, _ = s.pedir('DELETE', f'{L}/99')
        assert cod == 404
        guarde('AT06 apagar a ficha 99', texto)
        cod, _, texto, r = s.pedir('PUT', f'{L}/6', {'nome': 'Léo', 'posicao': 'Fixo'})
        assert cod == 200 and r == {'id': 6, 'nome': 'Léo', 'time': '', 'posicao': 'Fixo', 'gols': 0}
        guarde('AT06 Léo, com PUT pela metade', texto)
        cod, _, texto, r = s.pedir('PUT', f'{L}/6', {'posicao': 'Fixo'})
        assert cod == 400 and 'Falta o nome' in texto
        antes = s.pedir('GET', f'{L}/2')[3]
        cod, _, texto, r = s.pedir('PUT', f'{L}/2', {**antes, 'time': 'Verde'})                          # o corpo que voltou traz o id: pode ir junto
        assert cod == 200 and r == {**antes, 'time': 'Verde'}
        assert s.pedir('POST', L, {'nome': 'Rui', 'time': 'Azul', 'posicao': 'Ala', 'gol': 3})[3]['gols'] == 0     # um campo errado no meio dos certos é ignorado
        assert s.pedir('POST', L, {'nme': 'Rui', 'time': 'Azul'})[0] == 400 and s.pedir('POST', L, {'Nome': 'Rui'})[0] == 201     # letra maiúscula passa; letra faltando, não

    # Recuperação (Critérios, seção 3): seis pedidos novos, um de cada método
    with Ligada() as s:
        assert [j['nome'] for j in s.pedir('GET', f'{L}?posicao=Gol')[3]] == ['Enzo']
        cod, _, _, r = s.pedir('POST', L, {'nome': 'Rui', 'time': 'Laranja', 'posicao': 'Ala', 'gols': 0})
        assert cod == 201 and r['id'] == 7
        assert s.pedir('PATCH', f'{L}/1', {'gols': 4})[3] == {'id': 1, 'nome': 'Bia', 'time': 'Azul', 'posicao': 'Ala', 'gols': 4}
        assert s.pedir('PUT', f'{L}/5', {'nome': 'Iara', 'time': 'Verde', 'posicao': 'Fixo', 'gols': 4})[3] == {'id': 5, 'nome': 'Iara', 'time': 'Verde', 'posicao': 'Fixo', 'gols': 4}
        assert s.pedir('DELETE', f'{L}/50')[0] == 404
        cod, cab, _, _ = s.pedir('OPTIONS', f'{L}/1')
        assert cod == 204 and cab['Allow'] == 'GET, PUT, PATCH, DELETE, OPTIONS'
        guarde('recuperação: a tela do servidor', s.tela())

    # AT01: o trecho do caderno e as três fichas do Davi
    caderno = (AULA / 'Atividades' / 'Atividades_Aula_014.md').read_text(encoding='utf-8')
    q1 = re.search(r'<!-- programa: aquecimento -->\s*```csharp\n(.*?)```', caderno, re.S)[1]
    mostra = '\n'.join(f'Console.WriteLine($"{{{n}.Nome}}, {{{n}.Time}}, {{{n}.Gols}}");' for n in ('nina', 'davi'))
    classe = ('class Jogador\n{\n    public string Nome { get; private set; }\n    public string Time { get; private set; }\n    public int Gols { get; private set; }\n\n'
              '    public Jogador(string nome, string time)\n    {\n        Nome = nome;\n        Time = time;\n    }\n\n    public void MarcarGol()\n    {\n        Gols = Gols + 1;\n    }\n}\n')
    dados['programas']['aquecimento'] = base.um_programa(BUILD, 'aquecimento', f'{q1}{mostra}\n\n{classe}')[1]
    assert dados['programas']['aquecimento']['execucoes'][0]['tela'] == 'Nina, Roxo, 3\nDavi, Azul, 1\n' and not dados['programas']['aquecimento']['avisos_erros']
    fichas = re.search(r'\| A \| B \| C \|\n\|---\|---\|---\|\n\| `(.*?)` \| `(.*?)` \| `(.*?)` \|', caderno).groups()
    for ficha, certa in zip(fichas, (False, False, True)):
        try:
            assert json.loads(ficha) == {'nome': 'Davi', 'time': 'Azul', 'gols': 1} and certa, ficha
        except json.JSONDecodeError:
            assert not certa, ficha

    dados['entregues'] = {'Pedidos.http': PEDIDOS, 'Pedidos_exemplo.http': PRONTO}
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for e in dados['programas'][API]['execucoes']:
        print(f"\n=== {e['caso']}\n{e['tela']}")


def gerar():
    escrever(ALUNO / API)
    GAB.mkdir(parents=True, exist_ok=True)
    (GAB / 'Pedidos_exemplo.http').write_text(PRONTO, encoding='utf-8')
    print('projeto:', API, '+ gabarito do .http')


if __name__ == '__main__':
    testar() if 'testar' in sys.argv else gerar()
