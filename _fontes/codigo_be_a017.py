# -*- coding: utf-8 -*-
"""Cria, instala, liga e testa os projetos da Aula 17 de Programação Back-End (o primeiro projeto ASP.NET Core).

Sequência: as três fichas da pesquisa (AT01, papel); quem cuida disso?, com cartões (AT02); o primeiro servidor (AT03); os endereços do
time (AT04); a peça de fora, um pacote do NuGet (AT05); do zero, sem ajuda (AT06); uma linha, e ele entrega arquivos (AT07); complete o
servidor (AT08).

Duas frases: o framework cuida do pedido, você cuida da resposta; cria, roda, instala.

O projeto nasce do modelo de verdade, com "dotnet new web". O pacote Humanizer.Core.pt-BR 3.0.10 foi baixado do nuget.org em 27/12/2026,
com a autorização do docente, e fica no cache do NuGet deste computador.

Uso: python codigo_be_a017.py            cria os projetos e testa tudo; guarda as respostas em build/be_a017/execucoes.json
     python codigo_be_a017.py laboratorio     provoca os problemas de laboratório (sem internet, porta ocupada...); guarda em laboratorio.json
     python codigo_be_a017.py gerar      só grava os arquivos das pastas da aula, a partir de build/
"""
import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
from pathlib import Path

import codigo_a005 as c5
from codigo_be_a001 import UC

AULA = UC / 'Aula_017'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a017'
PROJETO, PORTA = 'MeuPrimeiroServidor', 5080
PACOTE, VERSAO = 'Humanizer.Core.pt-BR', '3.0.10'
CP = f'cp{ctypes.windll.kernel32.GetOEMCP()}'

# ---------------------------------------------------------------- os programas, na ordem em que o projeto cresce
MODELO = '''var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => "Hello World!");

app.Run();
'''
AT03 = '''var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");

app.Run();
'''
JOGADOR = '''// Um jogador do time. É a mesma ideia das fichas que você já escreveu.
public class Jogador
{
    public string Nome { get; private set; }
    public string Posicao { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome, string posicao, int gols)
    {
        Nome = nome;
        Posicao = posicao;
        Gols = gols;
    }
}
'''
ELENCO = '''List<Jogador> elenco = new List<Jogador>
{
    new Jogador("Lia", "Gol", 0),
    new Jogador("Bia", "Pivô", 5),
    new Jogador("Caio", "Ala", 3)
};
'''
AT04 = '''var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

''' + ELENCO + '''
app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");
app.MapGet("/jogadores", () => elenco);
app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());

app.Run();
'''
ANTES = AT04.replace('\napp.MapGet("/",', '\nDateTime ultimoJogo = DateTime.Today.AddDays(-3);\n\napp.MapGet("/",').replace('\n\napp.Run', '\napp.MapGet("/ultimo-jogo", () => $"Último jogo: {ultimoJogo}");\n\napp.Run')
AT05 = 'using Humanizer;\n\n' + ANTES.replace('{ultimoJogo}', '{ultimoJogo.Humanize()}').replace('\n\napp.Run', '\napp.MapGet("/narrador", () => $"Azul {3.ToWords()}, Verde {1.ToWords()}!");\n\napp.Run')
AT06 = '''using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<string> pistas = new List<string> { "Praia", "Cidade", "Montanha" };
DateTime ultimaCorrida = DateTime.Today.AddDays(-1);

app.MapGet("/", () => "Este é o site do meu jogo de corrida.");
app.MapGet("/recorde", () => "Meu recorde é 1 minuto e 52 segundos.");
app.MapGet("/pistas", () => pistas);
app.MapGet("/ultima-corrida", () => $"Última corrida: {ultimaCorrida.Humanize()}.");

app.Run();
'''
AT07 = AT04.replace('\n\napp.Run', '\napp.MapStaticAssets();\n\napp.Run')
QUEM_CHAMA = '''var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/placar", () =>
{
    Console.WriteLine("  >>> O framework chamou o meu código.");
    return "Azul 3 x 1 Verde";
});

Console.WriteLine("Vou ligar. Daqui em diante, quem manda é o framework.");
app.Run();
Console.WriteLine("Esta linha só aparece quando o servidor desliga.");
'''
ESCOLHAS = [('1. A página de entrada', '/', 'app.MapGet("/", () => "Este é o site do Time Azul.");', 'app.MapGet("Este é o site do Time Azul.", () => "/");'),
            ('2. O placar, em http://localhost:5080/placar', '/placar', 'app.MapPost("/placar", () => "Azul 3 x 1 Verde");', 'app.MapGet("/placar", () => "Azul 3 x 1 Verde");'),
            ('3. A lista do elenco, em JSON', '/jogadores', 'app.MapGet("/jogadores", () => elenco);', 'app.MapGet("/jogadores", () => "elenco");'),
            ('4. Quem fez mais gols', '/artilheiro', 'app.MapGet("/artilheiro", () => elenco.OrderBy(jogador => jogador.Gols).First());', 'app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());')]
CERTAS = 'abab'.replace('a', '0').replace('b', '1')         # 1a, 2b, 3a, 4b


def complete(marcas=None):
    """AT08: cada item tem duas linhas comentadas. A pessoa tira as barras de uma. marcas diz qual (para testar)."""
    t = ('// AT08 — Complete o servidor do Time Azul.\n// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Depois, execute e teste no navegador.\n\n'
         'var builder = WebApplication.CreateBuilder(args);\nvar app = builder.Build();\n\n' + ELENCO + '\n')
    for i, (nome, _, a, b) in enumerate(ESCOLHAS):
        t += f'// {nome}\n' + ''.join(('' if marcas and marcas[i] == str(k) else '//') + li + '\n' for k, li in enumerate((a, b))) + '\n'
    return t + 'app.Run();\n'


PAGINA = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Time Azul</title>
  <link rel="stylesheet" href="/time.css">
</head>
<body>
  <img src="/escudo.png" alt="Escudo do Time Azul" width="120">
  <h1>Time Azul</h1>
  <p id="placar">Procurando o placar...</p>
  <table>
    <thead><tr><th>Nome</th><th>Posição</th><th>Gols</th></tr></thead>
    <tbody id="elenco"></tbody>
  </table>
  <script src="/time.js"></script>
</body>
</html>
'''
ESTILO = '''body { font-family: Calibri, Arial, sans-serif; max-width: 560px; margin: 32px auto; text-align: center; color: #1F2933; }
h1 { color: #0B4F9C; margin: 8px 0; }
#placar { font-size: 28px; font-weight: bold; }
table { margin: 0 auto; border-collapse: collapse; font-size: 20px; }
th, td { border-bottom: 1px solid #C9D3DC; padding: 8px 28px; }
'''
ROTEIRO_JS = '''// A página pede os dados aos endereços que VOCÊ criou: /placar e /jogadores.
async function montar() {
  const placar = await fetch("/placar");
  document.getElementById("placar").textContent = await placar.text();

  const resposta = await fetch("/jogadores");
  for (const jogador of await resposta.json()) {
    const linha = document.getElementById("elenco").insertRow();
    for (const dado of [jogador.nome, jogador.posicao, jogador.gols]) linha.insertCell().textContent = dado;
  }
}
montar();
'''
WWW = {'wwwroot/time.html': PAGINA, 'wwwroot/time.css': ESTILO, 'wwwroot/time.js': ROTEIRO_JS}
ESCUDO = UC / 'Aula_015' / 'Codigo_Fonte' / 'AT03_PortalDoCampeonato' / 'Arquivos' / 'escudo.png'

PROJETOS = {                                                # pasta em build: (nome do projeto, arquivos, tem pacote?)
    'modelo': (PROJETO, {}, False),
    'at03': (PROJETO, {'Program.cs': AT03}, False),
    'at04': (PROJETO, {'Program.cs': AT04, 'Jogador.cs': JOGADOR}, False),
    'antes': (PROJETO, {'Program.cs': ANTES, 'Jogador.cs': JOGADOR}, False),
    'at05': (PROJETO, {'Program.cs': AT05, 'Jogador.cs': JOGADOR}, True),
    'at06': ('MeuJogoDeCorrida', {'Program.cs': AT06}, True),
    'at07': (PROJETO, {'Program.cs': AT07, 'Jogador.cs': JOGADOR, **WWW}, False),
    'at08': ('AT08_CompleteOServidor', {'Program.cs': complete(), 'Jogador.cs': JOGADOR}, False),
    'at08_certo': ('AT08_CompleteOServidor', {'Program.cs': complete(CERTAS), 'Jogador.cs': JOGADOR}, False),
    'at08_errado': ('AT08_CompleteOServidor', {'Program.cs': complete(''.join('10'[int(x)] for x in CERTAS)), 'Jogador.cs': JOGADOR}, False),
    'quem_chama': ('Demonstracao_QuemChama', {'Program.cs': QUEM_CHAMA}, False),
}
# Erros que a turma vai encontrar: o que muda no projeto e o que o .NET responde de verdade
ERROS = {
    'sem_ponto_e_virgula': (AT03.replace('Time Azul.");', 'Time Azul.")'), False),
    'sem_a_seta': (AT03.replace('() => "Azul', '"Azul'), False),
    'sem_pacote': (AT05, False),
    'sem_using': (AT05.replace('using Humanizer;\n\n', ''), True),
    'depois_do_run': (AT03.replace('app.MapGet("/placar", () => "Azul 3 x 1 Verde");\n', '') + '\napp.MapGet("/placar", () => "Azul 3 x 1 Verde");\n', False),
    'endereco_repetido': (AT03.replace('\n\napp.Run', '\napp.MapGet("/placar", () => "Azul 4 x 1 Verde");\n\napp.Run'), False),
    'sem_barra': (AT03.replace('"/placar"', '"placar"'), False),
    'com_maiuscula': (AT03.replace('"/placar"', '"/Placar"'), False),
}


def rodar(*comando, pasta, **ambiente):
    r = subprocess.run([str(x) for x in comando], cwd=pasta, capture_output=True, env={**os.environ, **ambiente}, timeout=110)
    texto = (r.stdout + b'\n' + r.stderr).decode('utf-8', 'replace').replace('\r\n', '\n')
    return r.returncode, re.sub(r'[A-Z]:\\[^\n]*?\\be_a017\\', '...\\\\', texto).strip()


def escrever(pasta, arquivos):
    for arq, texto in arquivos.items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto, encoding='utf-8')
    if 'wwwroot/time.html' in arquivos:
        shutil.copy(ESCUDO, pasta / 'wwwroot' / 'escudo.png')


def preparar(chave, nome, arquivos, pacote):
    """Cria o projeto pelo modelo do .NET, põe os arquivos, instala o pacote se precisar e compila."""
    pasta = BUILD / 'programas' / chave / nome
    shutil.rmtree(pasta, ignore_errors=True)
    pasta.parent.mkdir(parents=True, exist_ok=True)
    cod, criou = rodar('dotnet', 'new', 'web', '--no-https', '--kestrelHttpPort', PORTA, '-n', nome, pasta=pasta.parent)
    assert cod == 0, criou
    if chave == 'modelo':
        assert (pasta / 'Program.cs').read_text(encoding='utf-8-sig').replace('\r\n', '\n') == MODELO, 'o modelo do .NET mudou'
    escrever(pasta, arquivos)
    res = {'criou': criou, 'csproj': '', 'instalou': ''}
    if pacote:
        cod, res['instalou'] = rodar('dotnet', 'add', 'package', PACOTE, '--version', VERSAO, pasta=pasta)
        assert cod == 0, res['instalou']
    cod, saida = rodar('dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary', pasta=pasta)
    res.update(csproj=(pasta / f'{nome}.csproj').read_text(encoding='utf-8-sig').replace('\r\n', '\n'), build_ok=cod == 0,
               avisos_erros=sorted({re.sub(r'^.*[\\/]([\w.]+\.(?:cs|csproj))', r'\1', li.split(' [')[0]).strip() for li in saida.splitlines() if ': warning ' in li or ': error ' in li or ': aviso ' in li or ': erro ' in li}))
    return chave, res


class Ligado:
    """O projeto já compilado, ligado de verdade, com a janela guardada."""
    def __init__(self, chave, nome):
        self.pasta, self.nome, self.linhas = BUILD / 'programas' / chave / nome, nome, []

    def __enter__(self):
        amb = {**os.environ, 'ASPNETCORE_URLS': f'http://localhost:{PORTA}', 'ASPNETCORE_ENVIRONMENT': 'Development', 'DOTNET_ENVIRONMENT': 'Development'}
        self.p = subprocess.Popen([str(self.pasta / 'bin' / 'Debug' / 'net10.0' / f'{self.nome}.exe')], cwd=self.pasta, env=amb, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        self.leitor = threading.Thread(target=lambda: self.linhas.extend(iter(self.p.stdout.readline, b'')), daemon=True)
        self.leitor.start()
        for _ in range(100):
            try:
                HTTPConnection('localhost', PORTA, timeout=1).connect()
                return self
            except OSError:
                time.sleep(0.1)
        raise RuntimeError(f'{self.nome} não ligou: {self.tela()[:400]}')

    def __exit__(self, *_):
        self.p.kill()
        self.p.wait()
        self.leitor.join(3)

    def pedir(self, metodo, caminho, corpo=None):
        h = HTTPConnection('localhost', PORTA, timeout=10)
        h.request(metodo, caminho, body=corpo)
        r = h.getresponse()
        dados = r.read()
        return {'pedido': f'{metodo} {caminho}', 'codigo': r.status, 'tipo': r.getheader('Content-Type') or '', 'etiquetas': dict(r.getheaders()),
                'corpo': f'({len(dados)} bytes)' if 'image' in (r.getheader('Content-Type') or '') else dados.decode('utf-8', 'replace').replace('\r\n', '\n')}

    def tela(self):
        time.sleep(0.3)
        return b''.join(self.linhas).decode(CP, 'replace').replace('\r\n', '\n').replace(str(self.pasta), f'C:\\BE\\Aula17\\{self.nome}')


PEDIDOS = {
    'modelo': ['GET /'], 'at03': ['GET /', 'GET /placar', 'GET /Placar', 'GET /placa'],
    'at04': ['GET /', 'GET /placar', 'GET /jogadores', 'GET /artilheiro', 'GET /xyz', 'POST /placar', 'DELETE /jogadores'],
    'antes': ['GET /ultimo-jogo'], 'at05': ['GET /ultimo-jogo', 'GET /narrador', 'GET /jogadores'],
    'at06': ['GET /', 'GET /recorde', 'GET /pistas', 'GET /ultima-corrida'],
    'at07': ['GET /', 'GET /time.html', 'GET /time.css', 'GET /time.js', 'GET /escudo.png', 'GET /jogadores'],
    'at08': ['GET /'], 'at08_certo': ['GET /', 'GET /placar', 'GET /jogadores', 'GET /artilheiro'], 'at08_errado': ['GET /', 'GET /placar', 'GET /jogadores', 'GET /artilheiro'],
    'quem_chama': ['GET /placar', 'GET /placar'],
}


CULTURA = 'using System.Globalization;\nusing Humanizer;\n\nCultureInfo.DefaultThreadCurrentCulture = new CultureInfo("CC");\nCultureInfo.DefaultThreadCurrentUICulture = new CultureInfo("CC");\n\n'
SEM_INTERNET = {'HTTP_PROXY': 'http://127.0.0.1:9', 'HTTPS_PROXY': 'http://127.0.0.1:9', 'NUGET_ENABLE_ENHANCED_HTTP_RETRY': 'false'}    # todo pedido para fora falha na hora


def laboratorio():
    """O que pode acontecer no laboratório: cada situação é provocada de verdade, em pastas de teste."""
    lab, res, t0 = BUILD / 'laboratorio', {}, time.time()
    if lab.exists():
        c5._apagar(lab)
    lab.mkdir(parents=True)

    def novo(onde, codigo=None, **amb):
        (lab / onde).mkdir(exist_ok=True)
        cod, s = rodar('dotnet', 'new', 'web', '--no-https', '--kestrelHttpPort', PORTA, '-n', PROJETO, pasta=lab / onde, **amb)
        assert cod == 0, s
        if codigo:
            escrever(lab / onde / PROJETO, {'Program.cs': codigo, 'Jogador.cs': JOGADOR})
        return lab / onde / PROJETO

    def versoes():
        return {'dotnet --version': rodar('dotnet', '--version', pasta=lab), 'dotnet new list web': rodar('dotnet', 'new', 'list', 'web', pasta=lab)}

    def pacote_nome_errado():
        return {'nome errado': rodar('dotnet', 'add', 'package', 'Humanizer.Core.ptBR', pasta=novo('nome'))}

    def pacote_sem_internet():
        isolado = lambda n: {**SEM_INTERNET, 'NUGET_PACKAGES': str(lab / f'pacotes_{n}'), 'NUGET_HTTP_CACHE_PATH': str(lab / f'http_{n}')}     # um computador que nunca baixou nada
        r, p = {}, novo('offline1', AT05)
        r['sem internet, sem cópia'] = rodar('dotnet', 'add', 'package', PACOTE, '--version', VERSAO, pasta=p, **isolado(1))
        pacotes = lab / 'Pacotes'
        pacotes.mkdir()
        casa = Path.home() / '.nuget' / 'packages'
        for n in (PACOTE.lower(), 'humanizer.core'):
            shutil.copy(casa / n / VERSAO / f'{n}.{VERSAO}.nupkg', pacotes)
        r['arquivos'] = [f'{x.name} {x.stat().st_size}' for x in sorted(pacotes.iterdir())]
        p = novo('offline2', AT05)
        r['sem internet, com a pasta'] = rodar('dotnet', 'add', 'package', PACOTE, '--version', VERSAO, '--source', pacotes, pasta=p, **isolado(2))
        r['compila depois'] = rodar('dotnet', 'build', '-nologo', pasta=p, **isolado(2))
        return r

    def pacote_no_cache():
        p = novo('cache', AT05)
        return {'sem internet, já baixado antes': rodar('dotnet', 'add', 'package', PACOTE, '--version', VERSAO, pasta=p, **SEM_INTERNET), 'compila': rodar('dotnet', 'build', '-nologo', pasta=p, **SEM_INTERNET)}

    def pasta_errada():
        (lab / 'vazia').mkdir()
        return {'pasta errada': rodar('dotnet', 'run', pasta=lab / 'vazia')}

    def idioma(cc):
        p = novo(f'cultura_{cc}', AT05.replace('using Humanizer;\n\n', CULTURA.replace('CC', cc)))
        rodar('dotnet', 'add', 'package', PACOTE, '--version', VERSAO, pasta=p)
        return {f'cultura {cc}': rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=p)}

    def roteiro_git():
        p, amb = novo('git', AT03), {'GIT_CONFIG_GLOBAL': str(lab / 'vazio.cfg'), 'GIT_CONFIG_NOSYSTEM': '1'}
        (lab / 'vazio.cfg').write_text('')
        rodar('dotnet', 'build', '-nologo', pasta=p)
        passos = [('git', 'init', '-b', 'main'), ('dotnet', 'new', 'gitignore'), ('git', 'config', 'user.name', 'Ana Souza'), ('git', 'config', 'user.email', 'ana.souza@example.com'), ('git', 'add', '.'),
                  ('git', 'commit', '-m', 'Primeiro projeto web'), ('git', 'log', '--oneline'), ('git', 'status')]
        return {' '.join(x): rodar(*x, pasta=p, **amb) for x in passos}

    with ThreadPoolExecutor(4) as ex:
        for f in [ex.submit(versoes), ex.submit(pacote_nome_errado), ex.submit(pacote_sem_internet), ex.submit(pacote_no_cache), ex.submit(pasta_errada), ex.submit(idioma, 'en-US'), ex.submit(idioma, 'pt-BR'), ex.submit(roteiro_git)]:
            res.update(f.result())
    for cc in ('en-US', 'pt-BR'):
        s = Ligado('at05', PROJETO)
        s.pasta = lab / f'cultura_{cc}' / PROJETO
        with s:
            res[f'resposta {cc}'] = [s.pedir('GET', x)['corpo'] for x in ('/ultimo-jogo', '/narrador')]
    with Ligado('at03', PROJETO):                           # com o servidor ligado: ligar outro na mesma porta e compilar de novo
        p = BUILD / 'programas' / 'at04' / PROJETO
        res['porta ocupada'] = rodar('dotnet', 'run', '--no-build', pasta=p)
        (BUILD / 'programas' / 'at03' / PROJETO / 'Program.cs').write_text(AT03.replace('3 x 1', '4 x 1'), encoding='utf-8')
        res['compilar ligado'] = rodar('dotnet', 'build', '-nologo', '-clp:NoSummary', pasta=BUILD / 'programas' / 'at03' / PROJETO)
        (BUILD / 'programas' / 'at03' / PROJETO / 'Program.cs').write_text(AT03, encoding='utf-8')
    (BUILD / 'laboratorio.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    juntar()
    for k, v in res.items():
        print(f'\n== {k}', v[0] if isinstance(v, tuple) else '', (v[1] if isinstance(v, tuple) else str(v))[:1500], sep='\n')
    print(f'\ntotal {time.time() - t0:.0f} s')


def juntar():
    """Une as duas rodadas no formato das outras aulas, para confere_textos_be.py e para os slides."""
    ler = lambda n: json.loads((BUILD / n).read_text(encoding='utf-8')) if (BUILD / n).exists() else {}
    programas = {k: {'build_ok': r['build_ok'], 'avisos_erros': r['avisos_erros'], 'execucoes': [{'caso': f"{k} {x['pedido']}", 'tela': x['corpo'], 'erro': []} for x in r.get('respostas', [])]
                     + [{'caso': f'{k} {n}', 'tela': r.get(n) or '', 'erro': r['avisos_erros']} for n in ('janela', 'criou', 'instalou', 'csproj')]} for k, r in ler('respostas.json').items()}
    roteiro = [{'comando': k, 'codigo_saida': v[0], 'saida': v[1]} for k, v in ler('laboratorio.json').items() if len(v) == 2 and isinstance(v[0], int)]
    (BUILD / 'execucoes.json').write_text(json.dumps({'data': '27/12/2026', 'dotnet_versao': '10.0.100', 'programas': programas, 'roteiro': roteiro}, ensure_ascii=False, indent=1), encoding='utf-8')


def gerar():
    """Grava nas pastas da aula o que já foi compilado e testado em build/, sem bin e obj."""
    copiar = lambda chave, destino: (c5._apagar(destino) if destino.exists() else None, shutil.copytree(BUILD / 'programas' / chave / PROJETOS[chave][0], destino, ignore=shutil.ignore_patterns('bin', 'obj', '.vs')))
    copiar('at08', ALUNO / 'AT08_CompleteOServidor')
    (ALUNO / 'AT04_ParaCopiar').mkdir(parents=True, exist_ok=True)
    (ALUNO / 'AT04_ParaCopiar' / 'Jogador.cs').write_text(JOGADOR, encoding='utf-8')
    (ALUNO / 'AT04_ParaCopiar' / 'Elenco.txt').write_text('// Copie para o Program.cs, embaixo da linha do Build. Os nomes são fictícios: troque pelos do seu time.\n' + ELENCO, encoding='utf-8')
    escrever(ALUNO / 'AT07_ParaCopiar', WWW)
    for chave, nome in (('at03', 'AT03'), ('at04', 'AT04'), ('at05', 'AT05'), ('at07', 'AT07')):
        copiar(chave, GAB / f'{nome}_{PROJETO}')
    copiar('at06', GAB / 'AT06_exemplo_MeuJogoDeCorrida')
    copiar('at08_certo', GAB / 'AT08_CompleteOServidor_resolvido')
    copiar('quem_chama', DOC / 'Demonstracao_QuemChama')
    copiar('modelo', DOC / 'Plano_B' / PROJETO)
    print('gerado em', AULA)


def testar():
    t0 = time.time()
    c5.BUILD.parent.mkdir(exist_ok=True)
    todos = {**PROJETOS, **{f'erro_{k}': (PROJETO, {'Program.cs': p, 'Jogador.cs': JOGADOR}, pac) for k, (p, pac) in ERROS.items()}}
    with ThreadPoolExecutor(4) as ex:
        res = dict(ex.map(lambda i: preparar(i[0], *i[1]), todos.items()))
    print(f'{len(res)} projetos criados e compilados em {time.time() - t0:.0f} s')
    for chave, (nome, _, _) in todos.items():
        if chave.startswith('erro_'):
            pedidos = ['GET /', 'GET /placar'] if res[chave]['build_ok'] else []
        else:
            assert res[chave]['build_ok'] and not res[chave]['avisos_erros'], (chave, res[chave])
            pedidos = PEDIDOS[chave]
        if pedidos:
            with Ligado(chave, nome) as s:
                res[chave]['respostas'] = [s.pedir(*p.split()) for p in pedidos]
                res[chave]['janela'] = s.tela()
    (BUILD / 'respostas.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    juntar()
    for chave, r in res.items():
        print(f'\n== {chave}', '' if r['build_ok'] else 'NÃO COMPILA', *r['avisos_erros'], sep='\n   ')
        for x in r.get('respostas', []):
            print(f"   {x['pedido']:22} {x['codigo']}  {x['tipo']:32} {x['corpo'][:150]!r}")
    print(f'\ntotal {time.time() - t0:.0f} s')


if __name__ == '__main__':
    if 'laboratorio' in sys.argv:
        laboratorio()
    elif 'gerar' in sys.argv:
        gerar()
    else:
        testar()
