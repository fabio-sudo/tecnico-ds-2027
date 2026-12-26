# -*- coding: utf-8 -*-
"""Gera os dois servidores prontos da Aula 13 de Programação Back-End (o que acontece quando o navegador pede uma página) e testa tudo.

Sequência: o palpite (AT01, Parte A); a retomada do primeiro semestre, no papel (AT02); a lanchonete (AT03); o site do campeonato por
dentro, com o F12 (AT04); a oficina no navegador (AT05); o caminho certo (AT01, Parte B); a pergunta da pesquisa (AT06); a resposta por
escrito, com o curl.exe (AT07). O aluno executa e observa os servidores: escrever o primeiro é assunto da Aula 17.

Regra única da aula: tudo começa com um pedido do navegador e termina com uma resposta do servidor. A tela do servidor mostra cada um.

Uso: python codigo_be_a013.py testar     compila, liga os servidores e guarda as respostas reais em build/be_a013/execucoes.json
     python codigo_be_a013.py            só gera os arquivos
"""
import re
import json
import subprocess
import sys
import threading
import time
from http.client import HTTPConnection
from pathlib import Path

import codigo_a005 as c5
import codigo_be_base as base
from codigo_be_a001 import UC

AULA = UC / 'Aula_013'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a013'
ORDENS = UC / 'Aula_012' / 'Material_do_Docente' / 'Gabaritos' / 'Codigo' / 'Turno_X' / 'SA1_CadastroDaOficina' / 'ordens.json'
SITE, OFICINA = 'AT04_SiteDoCampeonato', 'AT05_OficinaNaWeb'
ORDENS_Y = Path(str(ORDENS).replace('Turno_X', 'Turno_Y'))
PORTAS = {SITE: 5080, OFICINA: 5090}

CSPROJ = c5.CSPROJ.replace('Microsoft.NET.Sdk"', 'Microsoft.NET.Sdk.Web"').replace('    <OutputType>Exe</OutputType>\n', '')


def ajustes(porta):
    """O Visual Studio lê este arquivo ao executar: abre o navegador no endereço certo."""
    return json.dumps({'profiles': {'http': {'commandName': 'Project', 'launchBrowser': True, 'hotReloadEnabled': False,
                                             'applicationUrl': f'http://localhost:{porta}'}}}, indent=2) + '\n'


# ---------------------------------------------------------------- comum aos dois servidores
LISTA = '''namespace PROJETO.Servidor
{
    // Mostra na tela preta cada pedido que chega e a resposta que sai.
    public class ListaDePedidos
    {
        int Quantos = 0;

        public ListaDePedidos(string titulo, string endereco)
        {
            Console.WriteLine(titulo);
            Console.WriteLine($"Endereço: {endereco}");
            Console.WriteLine("Para desligar, feche esta janela.");
            Console.WriteLine();
            Console.WriteLine("    Hora      Pedido                        Resposta");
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

            resposta.Headers.CacheControl = "no-store";   // o navegador pede tudo de novo a cada F5
            await proximo(conversa);

            lock (this)
            {
                Quantos = Quantos + 1;
                string texto = $"{pedido.Method} {pedido.Path}";
                Console.WriteLine($"{Quantos,3} {DateTime.Now:HH:mm:ss}  {texto,-30}{resposta.StatusCode}");
            }
        }
    }
}
'''

TEXTO = '''using System.Text.Encodings.Web;
using System.Text.Unicode;

namespace PROJETO.Paginas
{
    // Um nome com < ou & não pode virar pedaço da página. Os acentos ficam como estão.
    public class Texto
    {
        static HtmlEncoder Codificador = HtmlEncoder.Create(UnicodeRanges.All);

        public static string Limpar(string texto)
        {
            return Codificador.Encode(texto);
        }
    }
}
'''

AVISO = '''namespace PROJETO.Paginas
{
    // As páginas de aviso, que o servidor também escreve.
    public class Aviso
    {
        public static IResult Montar(int codigo, string titulo, string texto)
        {
            string html = $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>{Texto.Limpar(titulo)}</title>
                  <link rel="icon" href="data:,">
                </head>
                <body style="font-family: Calibri, Arial, sans-serif; font-size: 20px; margin: 48px">
                  <h1>{Texto.Limpar(titulo)}</h1>
                  <p>{Texto.Limpar(texto)}</p>
                  <p>Quem escreveu esta página foi o servidor. Código da resposta: {codigo}</p>
                </body>
                </html>
                """;
            return Results.Content(html, "text/html; charset=utf-8", null, codigo);
        }
    }
}
'''

FIM = '''
try
{
    servidor.Run();
}
catch (IOException)
{
    Console.WriteLine("Este servidor já está ligado em outra janela. Feche a outra e execute de novo.");
}
'''

# ---------------------------------------------------------------- AT04 — o site do campeonato
SITE_PROGRAM = '''using System.Text.Json;
using PROJETO.Jogos;
using PROJETO.Paginas;
using PROJETO.Servidor;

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
''' + FIM

JOGO = '''namespace PROJETO.Jogos
{
    public class Jogo
    {
        public string Casa { get; set; } = "";
        public int GolsCasa { get; set; }
        public string Visitante { get; set; } = "";
        public int GolsVisitante { get; set; }
    }
}
'''
ARQUIVO_JOGOS = '''using System.Text.Json;

namespace PROJETO.Jogos
{
    public class ArquivoDeJogos
    {
        public string Caminho { get; private set; }

        public ArquivoDeJogos(string caminho)
        {
            Caminho = caminho;
        }

        public List<Jogo> Carregar()
        {
            string texto = File.ReadAllText(Caminho);
            return JsonSerializer.Deserialize<List<Jogo>>(texto) ?? new List<Jogo>();
        }
    }
}
'''
PAGINA_SITE = '''using PROJETO.Jogos;

namespace PROJETO.Paginas
{
    public class PaginaDoCampeonato
    {
        public static string Montar(List<Jogo> jogos, int visitas)
        {
            string linhas = "";

            foreach (Jogo jogo in jogos)
            {
                linhas = linhas + MontarJogo(jogo);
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
                  <h2>Placar da rodada</h2>
                {linhas}
                  <p class="rodape">Pedidos desta página desde que o servidor ligou: {visitas}</p>
                </body>
                </html>
                """;
        }

        static string MontarJogo(Jogo jogo)
        {
            string casa = Texto.Limpar(jogo.Casa);
            string visitante = Texto.Limpar(jogo.Visitante);

            return $"""
                  <div class="jogo">
                    <img src="/escudos/{casa.ToLower()}.svg" alt="Escudo do {casa}">
                    <span class="time">{casa}</span>
                    <b>{jogo.GolsCasa}</b> x <b>{jogo.GolsVisitante}</b>
                    <span class="time">{visitante}</span>
                    <img src="/escudos/{visitante.ToLower()}.svg" alt="Escudo do {visitante}">
                  </div>

                """;
        }
    }
}
'''
JOGOS = '''[
  {
    "Casa": "Azul",
    "GolsCasa": 2,
    "Visitante": "Verde",
    "GolsVisitante": 1
  },
  {
    "Casa": "Laranja",
    "GolsCasa": 3,
    "Visitante": "Roxo",
    "GolsVisitante": 3
  }
]
'''
ESTILO = '''body { font-family: Calibri, Arial, sans-serif; max-width: 760px; margin: 32px auto; padding: 0 16px; color: #1F2933; }
h1 { background: #0B4F9E; color: white; padding: 14px 20px; border-radius: 10px; }
.jogo { display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 30px; padding: 14px; margin: 12px 0; border: 2px solid #D5DBE1; border-radius: 10px; }
.jogo img { width: 64px; height: 64px; }
.time { width: 130px; text-align: center; }
.rodape { color: #56606B; }
'''
CORES = {'azul': '#0B4F9E', 'verde': '#2E8B57', 'laranja': '#E87722', 'roxo': '#6A3FA0'}


def escudo(nome):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path d="M32 4 L58 12 V32 C58 46 46 56 32 61 C18 56 6 46 6 32 V12 Z" '
            f'fill="{CORES[nome]}" stroke="#1F2933" stroke-width="3"/><text x="32" y="42" font-family="Arial" font-size="30" '
            f'font-weight="bold" fill="white" text-anchor="middle">{nome[0].upper()}</text></svg>\n')


# ---------------------------------------------------------------- AT05 — a oficina no navegador
OFI_PROGRAM = '''using System.Text.Json;
using PROJETO.Ordens;
using PROJETO.Paginas;
using PROJETO.Servidor;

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
''' + FIM
ORDEM = '''namespace PROJETO.Ordens
{
    public class Ordem
    {
        public int Numero { get; set; }
        public string Equipamento { get; set; } = "";
        public string Tecnico { get; set; } = "";
        public string Status { get; set; } = "";
        public List<Servico> Servicos { get; set; } = new List<Servico>();

        public int CalcularMinutos()
        {
            return Servicos.Sum(servico => servico.Minutos);
        }

        public string DescreverStatus()
        {
            return Status == "EmAndamento" ? "Em andamento" : Status == "Concluida" ? "Concluída" : Status;
        }
    }
}
'''
SERVICO = '''namespace PROJETO.Ordens
{
    public class Servico
    {
        public string Descricao { get; set; } = "";
        public int Minutos { get; set; }
    }
}
'''
ARQUIVO_ORDENS = ARQUIVO_JOGOS.replace('PROJETO.Jogos', 'PROJETO.Ordens').replace('ArquivoDeJogos', 'ArquivoDeOrdens').replace('<Jogo>', '<Ordem>')
PAGINA_OFICINA = '''using PROJETO.Ordens;

namespace PROJETO.Paginas
{
    public class PaginaDaOficina
    {
        public static string Montar(List<Ordem> ordens)
        {
            int falta = ordens.Where(ordem => ordem.Status != "Concluida").Sum(ordem => ordem.CalcularMinutos());
            string linhas = "";

            foreach (Ordem ordem in ordens)
            {
                linhas = linhas + $"    <tr><td><a href=\\"/ordens/{ordem.Numero}\\">{ordem.Numero}</a></td><td>{Texto.Limpar(ordem.Equipamento)}</td>"
                    + $"<td>{ordem.DescreverStatus()}</td><td>{Texto.Limpar(ordem.Tecnico)}</td><td>{ordem.CalcularMinutos()} min</td></tr>\\n";
            }

            return Moldura("Ordens de serviço", $"""
                  <p class="falta">Falta fazer: <b>{falta} min</b></p>
                  <table>
                    <tr><th>Ordem</th><th>Equipamento</th><th>Status</th><th>Técnico</th><th>Tempo</th></tr>
                {linhas}  </table>
                """);
        }

        public static string MontarOrdem(Ordem ordem)
        {
            string itens = "";

            foreach (Servico servico in ordem.Servicos)
            {
                itens = itens + $"    <li>{Texto.Limpar(servico.Descricao)}: {servico.Minutos} min</li>\\n";
            }

            return Moldura($"Ordem {ordem.Numero}", $"""
                  <p>{Texto.Limpar(ordem.Equipamento)} · {ordem.DescreverStatus()} · {Texto.Limpar(ordem.Tecnico)}</p>
                  <ul>
                {itens}  </ul>
                  <p class="falta">Total: <b>{ordem.CalcularMinutos()} min</b></p>
                  <p><a href="/">Voltar</a></p>
                """);
        }

        static string Moldura(string titulo, string miolo)
        {
            return $"""
                <!DOCTYPE html>
                <html lang="pt-BR">
                <head>
                  <meta charset="utf-8">
                  <title>Oficina Horizonte</title>
                  <link rel="icon" href="data:,">
                  <link rel="stylesheet" href="/estilo.css">
                </head>
                <body>
                  <h1><img src="/engrenagem.svg" alt=""> Oficina Horizonte</h1>
                  <h2>{titulo}</h2>
                {miolo}
                </body>
                </html>
                """;
        }
    }
}
'''
ESTILO_OFICINA = '''body { font-family: Calibri, Arial, sans-serif; max-width: 860px; margin: 32px auto; padding: 0 16px; color: #1F2933; }
h1 { background: #0B4F9E; color: white; padding: 12px 20px; border-radius: 10px; display: flex; align-items: center; gap: 14px; }
h1 img { width: 44px; height: 44px; }
table { border-collapse: collapse; width: 100%; font-size: 18px; }
th, td { border-bottom: 1px solid #D5DBE1; padding: 7px 10px; text-align: left; }
.falta { font-size: 22px; }
.rodape { color: #56606B; }
'''
ENGRENAGEM = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g fill="#E87722">'
              + ''.join(f'<rect x="27" y="2" width="10" height="16" rx="2" transform="rotate({a} 32 32)"/>' for a in range(0, 360, 45))
              + '<circle cx="32" cy="32" r="21"/></g><circle cx="32" cy="32" r="9" fill="#0B4F9E"/></svg>\n')

ordens = ORDENS.read_text(encoding='utf-8').replace('\r\n', '\n')
PROJETOS = {
    SITE: {'Program.cs': SITE_PROGRAM, 'Servidor/ListaDePedidos.cs': LISTA, 'Jogos/Jogo.cs': JOGO, 'Jogos/ArquivoDeJogos.cs': ARQUIVO_JOGOS,
           'Paginas/PaginaDoCampeonato.cs': PAGINA_SITE, 'Paginas/Aviso.cs': AVISO, 'Paginas/Texto.cs': TEXTO, 'jogos.json': JOGOS, 'wwwroot/estilo.css': ESTILO,
           **{f'wwwroot/escudos/{n}.svg': escudo(n) for n in CORES}},
    OFICINA: {'Program.cs': OFI_PROGRAM, 'Servidor/ListaDePedidos.cs': LISTA, 'Ordens/Ordem.cs': ORDEM, 'Ordens/Servico.cs': SERVICO,
              'Ordens/ArquivoDeOrdens.cs': ARQUIVO_ORDENS, 'Paginas/PaginaDaOficina.cs': PAGINA_OFICINA, 'Paginas/Aviso.cs': AVISO, 'Paginas/Texto.cs': TEXTO,
              'ordens.json': ordens, 'wwwroot/estilo.css': ESTILO_OFICINA, 'wwwroot/engrenagem.svg': ENGRENAGEM},
}


def escrever(pasta, nome):
    for arq, texto in PROJETOS[nome].items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto.replace('PROJETO', nome), encoding='utf-8-sig' if arq.endswith('.cs') else 'utf-8')
    (pasta / f'{nome}.csproj').write_text(CSPROJ, encoding='utf-8')
    (pasta / 'Properties').mkdir(exist_ok=True)
    (pasta / 'Properties' / 'launchSettings.json').write_text(ajustes(PORTAS[nome]), encoding='utf-8')


# ---------------------------------------------------------------- testes
class Ligado:
    """Liga um servidor já compilado, guarda a tela dele e desliga no fim."""
    def __init__(self, nome):
        self.nome, self.pasta = nome, BUILD / 'programas' / nome
        self.linhas = []

    def __enter__(self):
        self.p = subprocess.Popen([str(self.pasta / 'bin' / 'Debug' / 'net10.0' / f'{self.nome}.exe')], cwd=self.pasta, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        self.leitor = threading.Thread(target=lambda: self.linhas.extend(iter(self.p.stdout.readline, b'')), daemon=True)
        self.leitor.start()
        for _ in range(80):
            try:
                HTTPConnection('localhost', PORTAS[self.nome], timeout=1).connect()
                break
            except OSError:
                time.sleep(0.1)
        return self

    def __exit__(self, *_):
        self.p.kill()
        self.p.wait()
        self.leitor.join(3)

    def pedir(self, caminho, **cabecalhos):
        h = HTTPConnection('localhost', PORTAS[self.nome], timeout=10)
        h.request('GET', caminho, headers=cabecalhos)
        r = h.getresponse()
        return r.status, dict(r.getheaders()), r.read().decode('utf-8').replace('\r\n', '\n')

    def tela(self):
        time.sleep(0.2)
        pagina = f'cp{base.ctypes.windll.kernel32.GetOEMCP()}'
        return b''.join(self.linhas).decode(pagina, 'replace').replace('\r\n', '\n')


def curl(*partes):
    r = subprocess.run(['C:/Windows/System32/curl.exe', '-s', *partes], capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    return r.stdout.decode('utf-8').replace('\r\n', '\n'), r.stderr.decode('utf-8').replace('\r\n', '\n')


def testar():
    if BUILD.exists():
        c5._apagar(BUILD)
    dados = {'data': time.strftime('%d/%m/%Y'), 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(),
             'curl': curl('--version')[0].splitlines()[0], 'programas': {}}

    def compile_um(nome):
        escrever(BUILD / 'programas' / nome, nome)
        b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=BUILD / 'programas' / nome, capture_output=True, text=True,
                           encoding='utf-8', errors='replace')
        return nome, b.returncode == 0, sorted({l.strip()[-200:] for l in b.stdout.splitlines() if ': warning ' in l or ': error ' in l})
    for nome in PROJETOS:
        n, ok, avisos = compile_um(nome)
        dados['programas'][n] = {'build_ok': ok, 'avisos_erros': avisos, 'execucoes': []}
        assert ok and not avisos, (n, avisos)

    def guarde(nome, caso, tela):
        dados['programas'][nome]['execucoes'].append({'caso': caso, 'codigo_saida': 0, 'tela': tela, 'erro': [], 'linha_do_erro': ''})

    with Ligado(SITE) as s:
        cod, cab, pagina = s.pedir('/')
        assert cod == 200 and cab['Content-Type'] == 'text/html; charset=utf-8' and '<b>2</b> x <b>1</b>' in pagina and 'servidor ligou: 1<' in pagina
        assert 'GolsCasa' not in pagina and 'foreach' not in pagina          # nem o JSON nem o C# chegam
        guarde(SITE, 'a página inicial, como chega ao navegador', pagina)
        for c in ['/estilo.css'] + [f'/escudos/{n}.svg' for n in CORES]:
            cod, cab, _ = s.pedir(c)
            assert cod == 200, c
        cod, cab, api = s.pedir('/api/jogos')
        assert cod == 200 and api == JOGOS and cab['Content-Type'].startswith('application/json')
        cod, _, nao = s.pedir('/ranking')
        assert cod == 404 and 'Não temos essa página' in nao
        assert s.pedir('/.well-known/appspecific/com.chrome.devtools.json')[0] == 204 and s.pedir('/', **{'Sec-Purpose': 'prefetch;prerender'})[0] == 204
        assert 'servidor ligou: 2<' in s.pedir('/')[2]                             # os pedidos sozinhos não contam
        (s.pasta / 'jogos.json').write_text(JOGOS.replace('"GolsVisitante": 1', '"GolsVisitante": 4'), encoding='utf-8')
        assert '<b>2</b> x <b>4</b>' in s.pedir('/')[2]                      # mudou no servidor: muda para todos
        (s.pasta / 'jogos.json').write_text(JOGOS.replace('"GolsCasa": 2,', '"GolsCasa": 2', 1), encoding='utf-8')
        cod, _, erro = s.pedir('/')
        assert cod == 500 and 'linha 5' in erro, erro
        guarde(SITE, 'erro no jogos.json', erro)
        (s.pasta / 'jogos.json').write_text(JOGOS, encoding='utf-8')
        guarde(SITE, 'a tela do servidor', s.tela())
        outro = subprocess.run([str(s.pasta / 'bin' / 'Debug' / 'net10.0' / f'{SITE}.exe')], cwd=s.pasta, capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        dupla = outro.stdout.decode(f'cp{base.ctypes.windll.kernel32.GetOEMCP()}').replace('\r\n', '\n')
        assert 'já está ligado em outra janela' in dupla, dupla
        guarde(SITE, 'ligado duas vezes', dupla)
        for caso, partes in (('AT07 dados', ['-i', 'http://localhost:5080/api/jogos']), ('AT07 inexistente', ['-i', 'http://localhost:5080/ranking']),
                             ('AT07 conversa', ['-v', '-o', 'NUL', 'http://localhost:5080/estilo.css'])):
            out, err = curl(*partes)
            guarde(SITE, caso, out or err)
    out = subprocess.run(['C:/Windows/System32/curl.exe', '-i', 'http://localhost:5080/'], capture_output=True)
    guarde(SITE, 'AT07 desligado', out.stderr.decode('utf-8', 'replace').replace('\r\n', '\n').split('\r')[-1])

    with Ligado(OFICINA) as s:
        cod, _, pagina = s.pedir('/')
        assert cod == 200 and '<b>390 min</b>' in pagina and 'Concluída' in pagina
        guarde(OFICINA, 'a página inicial, como chega ao navegador', pagina)
        for c in ('/estilo.css', '/engrenagem.svg'):
            assert s.pedir(c)[0] == 200
        cod, _, uma = s.pedir('/ordens/111')
        assert cod == 200 and 'Testar o freio' in uma and '120 min' in uma
        assert s.pedir('/ordens/999')[0] == 404 and s.pedir('/ordens/abc')[0] == 404
        assert s.pedir('/api/ordens')[2] == ordens
        novo = ordens[:ordens.index('"Numero": 111')] + ordens[ordens.index('"Numero": 111'):].replace('EmAndamento', 'Concluida')
        (s.pasta / 'ordens.json').write_text(novo, encoding='utf-8')
        assert '<b>270 min</b>' in s.pedir('/')[2]                           # a mesma conta da Aula 12: 390 - 120
        (s.pasta / 'ordens.json').write_text(ordens, encoding='utf-8')
        guarde(OFICINA, 'a tela do servidor', s.tela())
    with Ligado(OFICINA) as s:                                               # a dupla que fez o cartão Y também usa o próprio arquivo
        (s.pasta / 'ordens.json').write_text(ORDENS_Y.read_text(encoding='utf-8-sig'), encoding='utf-8')
        cod, _, pagina = s.pedir('/')
        uma = s.pedir('/ordens/111')
        assert cod == 200 and uma[0] == 200
        guarde(OFICINA, 'com o arquivo do cartão Y', pagina + uma[2])
        (s.pasta / 'ordens.json').write_text(ordens, encoding='utf-8')

    # a AT02: o programa da questão 1 e a linha proibida da questão 2
    caderno = (AULA / 'Atividades' / 'Atividades_Aula_013.md').read_text(encoding='utf-8')
    q1 = re.search(r'<!-- programa: retomada_objetos -->\s*```csharp\n(.*?)```', caderno, re.S)[1]
    for nome, cod in (('retomada_objetos', q1), ('retomada_private_set', q1.replace('Console.WriteLine', 'caio.Gols = 10;\nConsole.WriteLine', 1))):
        dados['programas'][nome] = base.um_programa(BUILD, nome, cod)[1]
    assert dados['programas']['retomada_objetos']['execucoes'][0]['tela'] == 'Bia 2, Caio 0\n'
    assert 'CS0272' in dados['programas']['retomada_private_set']['avisos_erros'][0]
    errado = re.search(r'dois\*\* erros.*?```csharp\n(.*?)```', caderno, re.S)[1]      # a questão 5: um erro por vez, como a pessoa conserta
    for texto, coluna in ((errado, 'GolsCasa'), (errado.replace('"Azul"', '"Azul",'), 'Verde'), (errado.replace('"Azul"', '"Azul",').replace('Verde', '"Verde"'), None)):
        try:
            json.loads(texto)
            assert coluna is None
        except json.JSONDecodeError as e:
            assert coluna and coluna in texto[e.pos:e.pos + 12], (e, texto[e.pos:e.pos + 12])
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    for n, p in dados['programas'].items():
        for e in p['execucoes']:
            print(f"\n=== {n} · {e['caso']}\n{e['tela']}")


def gerar():
    for nome in PROJETOS:
        escrever(ALUNO / nome, nome)
        print('projeto:', nome)


if __name__ == '__main__':
    testar() if 'testar' in sys.argv else gerar()
