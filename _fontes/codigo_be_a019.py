# -*- coding: utf-8 -*-
"""Cria, liga e testa os projetos da Aula 19 de Programação Back-End (projeto da API: planejamento e primeira rota).

Sequência: cada um por si (AT01, papel); a tabela de rotas da oficina (AT02, papel); o quadro do projeto (AT03, cartões); a primeira rota do
campeonato, num controller (AT04); a API da oficina, em dupla e no GitHub (AT05); as partidas (AT06, complementar); complete o controller
(AT07, apoio).

Duas frases: primeiro o combinado, depois o código; uma coisa, um controller.

O projeto nasce do modelo de verdade: "dotnet new webapi --use-controllers", que é o "API Web do ASP.NET Core" do Visual Studio. Sem a
documentação OpenAPI (ela pede um pacote e entra na Aula 25) e sem HTTPS, como na Aula 17. Nada é baixado.

Uso: python codigo_be_a019.py              cria os projetos e testa tudo; guarda as respostas em build/be_a019/execucoes.json
     python codigo_be_a019.py laboratorio  o roteiro do Git, com um repositório de teste neste computador, e os problemas de laboratório
     python codigo_be_a019.py gerar        só grava os arquivos das pastas da aula, a partir de build/
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import codigo_a005 as c5
import codigo_be_a017 as c17
from codigo_be_a001 import UC

AULA = UC / 'Aula_019'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a019'
PORTA = 5080
CAMP, OFI, JOGOS, APOIO = 'ApiDoCampeonato', 'ApiDaOficina', 'Exemplo_ApiDeJogos', 'AT07_CompleteOController'
c17.BUILD = BUILD                                           # Ligado() liga os projetos desta aula
rodar, escrever = c17.rodar, c17.escrever


class Ligado(c17.Ligado):
    """O mesmo da Aula 17, sem esperar um programa que já parou."""
    def __enter__(self):
        amb = {**os.environ, 'ASPNETCORE_URLS': f'http://localhost:{PORTA}', 'ASPNETCORE_ENVIRONMENT': 'Development', 'DOTNET_ENVIRONMENT': 'Development'}
        self.p = subprocess.Popen([str(self.pasta / 'bin' / 'Debug' / 'net10.0' / f'{self.nome}.exe')], cwd=self.pasta, env=amb, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW)
        self.leitor = threading.Thread(target=lambda: self.linhas.extend(iter(self.p.stdout.readline, b'')), daemon=True)
        self.leitor.start()
        for _ in range(200):
            if b'Now listening' in b''.join(self.linhas):
                return self
            if self.p.poll() is not None:
                break
            time.sleep(0.05)
        raise RuntimeError(self.tela())

PROGRAMA = '''var builder = WebApplication.CreateBuilder(args);

// Add services to the container.

builder.Services.AddControllers();

var app = builder.Build();

// Configure the HTTP request pipeline.

app.UseAuthorization();

app.MapControllers();

app.Run();
'''


def modelo(projeto, nome, comentario, dados):
    """Uma classe só com dados, como as que a turma já escreve. dados: (tipo, nome) na ordem do construtor."""
    minusculo = lambda n: n[0].lower() + n[1:]
    return (f'namespace {projeto}.Modelos\n{{\n    // {comentario}\n    public class {nome}\n    {{\n'
            + ''.join(f'        public {t} {n} {{ get; private set; }}\n' for t, n in dados)
            + f"\n        public {nome}({', '.join(f'{t} {minusculo(n)}' for t, n in dados)})\n        {{\n"
            + ''.join(f'            {n} = {minusculo(n)};\n' for _, n in dados) + '        }\n    }\n}\n')


def controller(projeto, plural, singular, rota, lista, extra=''):
    campo = plural[0].lower() + plural[1:]
    return f'''using {projeto}.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace {projeto}.Controllers
{{
    [ApiController]
    [Route("{rota}")]
    public class {plural}Controller : ControllerBase
    {{
{lista}
        [HttpGet]
        public List<{singular}> Listar()
        {{
            return {campo};
        }}
{extra}    }}
}}
'''


def listagem(tipo, campo, itens, recuo=8):
    e = ' ' * recuo
    return f'{e}private List<{tipo}> {campo} = new List<{tipo}>\n{e}{{\n' + ',\n'.join(f'{e}    new {tipo}({i})' for i in itens) + f'\n{e}}};\n'


def http(projeto, *caminhos):
    return f'@{projeto}_HostAddress = http://localhost:{PORTA}\n\n' + '\n'.join(f'GET {{{{{projeto}_HostAddress}}}}{x}\nAccept: application/json\n\n###\n' for x in caminhos)


# ---------------------------------------------------------------- AT04: o campeonato
TIME = modelo(CAMP, 'Time', 'Um time do campeonato', [('int', 'Id'), ('string', 'Nome'), ('int', 'Pontos')])
ITENS_TIMES = ['1, "Azul", 7', '2, "Verde", 4', '3, "Laranja", 9', '4, "Roxo", 1']
TIMES = listagem('Time', 'times', ITENS_TIMES)
LIDER = '''
        [HttpGet("lider")]
        public Time Lider()
        {
            return times.OrderByDescending(time => time.Pontos).First();
        }
'''
AT04A = controller(CAMP, 'Times', 'Time', 'api/times', TIMES)
AT04 = controller(CAMP, 'Times', 'Time', 'api/times', TIMES, LIDER)

# ---------------------------------------------------------------- AT05: a oficina
EQUIPAMENTO = modelo(OFI, 'Equipamento', 'Um equipamento da oficina', [('int', 'Id'), ('string', 'Nome'), ('string', 'Tipo'), ('int', 'Ano')])
ITENS_EQUIP = ['1, "PRENSA-02", "Prensa", 2015', '2, "PRENSA-05", "Prensa", 2019', '3, "PRENSA-08", "Prensa", 2012', '4, "PRENSA-11", "Prensa", 2021',
               '5, "TORNO-01", "Torno", 2025', '6, "TORNO-02", "Torno", 2026']
EQUIPAMENTOS = listagem('Equipamento', 'equipamentos', ITENS_EQUIP)
AT05 = controller(OFI, 'Equipamentos', 'Equipamento', 'api/equipamentos', EQUIPAMENTOS)

# ---------------------------------------------------------------- AT06: as partidas
PARTIDA = modelo(CAMP, 'Partida', 'Uma partida do campeonato, com o placar', [('int', 'Id'), ('string', 'Casa'), ('int', 'GolsDaCasa'), ('string', 'Visitante'), ('int', 'GolsDoVisitante')])
PARTIDAS = controller(CAMP, 'Partidas', 'Partida', 'api/partidas', listagem('Partida', 'partidas', ['1, "Azul", 3, "Verde", 1', '2, "Laranja", 2, "Roxo", 0', '3, "Verde", 2, "Laranja", 2']), '''
        [HttpGet("empates")]
        public List<Partida> Empates()
        {
            return partidas.Where(partida => partida.GolsDaCasa == partida.GolsDoVisitante).ToList();
        }
''')

# ---------------------------------------------------------------- o exemplo do Material Teórico
JOGO = modelo(JOGOS, 'Jogo', 'Um jogo da coleção', [('int', 'Id'), ('string', 'Nome'), ('string', 'Estilo'), ('int', 'Horas')])
EXEMPLO = controller(JOGOS, 'Jogos', 'Jogo', 'api/jogos', listagem('Jogo', 'jogos', ['1, "Pista Molhada", "Corrida", 42', '2, "Vila dos Blocos", "Construção", 180', '3, "Último Pênalti", "Futebol", 95']), '''
        [HttpGet("mais-jogado")]
        public Jogo MaisJogado()
        {
            return jogos.OrderByDescending(jogo => jogo.Horas).First();
        }
''')

# ---------------------------------------------------------------- AT07: apoio
ESCOLHAS = [('1. O endereço desta coisa: /api/times', '    ', '[Route("api/verTimes")]', '[Route("api/times")]'),
            ('2. Este método atende o GET', '        ', '[HttpGet]', '[HttpPost]'),
            ('3. O endereço do líder: /api/times/lider', '        ', '[HttpGet("lider")]', '[HttpGet("/lider")]'),
            ('4. Quem tem mais pontos', '        ', 'public Time Lider() { return times.OrderBy(time => time.Pontos).First(); }', 'public Time Lider() { return times.OrderByDescending(time => time.Pontos).First(); }')]
CERTAS = '1001'                                             # 1b, 2a, 3a, 4b


def complete(marcas=None):
    """AT07: em cada item, duas linhas comentadas. marcas diz qual fica sem as barras, em cada um ('-' deixa as duas)."""
    def item(i):
        nome, e, a, b = ESCOLHAS[i]
        return f'{e}// {nome}\n' + ''.join(e + ('' if marcas and marcas[i] == str(k) else '//') + li + '\n' for k, li in enumerate((a, b)))
    return f'''// AT07 — Complete o controller dos times.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha a do item 1 antes de ligar pela primeira vez.
using {APOIO}.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace {APOIO}.Controllers
{{
    [ApiController]

{item(0)}
    public class TimesController : ControllerBase
    {{
{TIMES}
{item(1)}
        public List<Time> Listar()
        {{
            return times;
        }}

{item(2)}
{item(3)}    }}
}}
'''


# ---------------------------------------------------------------- os três papéis do repositório
def rotas(pronta):
    v = '______'
    linhas = [('ver os equipamentos', '`GET /api/equipamentos`', 'nada', 'lista todos', '200 e a lista', 'pronta'),
              ('ver as ordens', '`GET /api/ordens`', 'nada', 'lista todas', '200 e a lista', 'combinada'),
              ('ver só as ordens abertas', '`GET /api/ordens?status=Aberta`', 'o status, no filtro', 'separa as que têm esse status', '200 e a lista, mesmo vazia', 'combinada'),
              ('ver uma ordem, a 12', '`GET /api/ordens/12`', 'o número, no caminho', 'procura pelo número', '200 e a ordem; 404 se não existe', 'combinada'),
              ('abrir uma ordem', '`POST /api/ordens`', 'o equipamento e o problema, no corpo', 'confere os dados, dá o número e guarda como Aberta', '201 e a ordem criada; 400 se falta dado', 'combinada'),
              ('corrigir a ordem 12 inteira', '`PUT /api/ordens/12`', 'o número, no caminho; a ordem inteira, no corpo', 'confere e troca os dados', '200 e a ordem; 400 se falta dado; 404 se não existe', 'combinada'),
              ('concluir a ordem 12', '`PATCH /api/ordens/12`', 'o número, no caminho; status, técnico e data, no corpo', 'só conclui se há técnico e data', '200 e a ordem; 400 se falta técnico ou data; 404 se não existe', 'combinada'),
              ('apagar a ordem 15, aberta por engano', '`DELETE /api/ordens/15`', 'o número, no caminho', 'procura e tira da lista', '204, sem corpo; 404 se não existe', 'combinada')]
    if not pronta:
        linhas = linhas[:2] + [(p, v, v, v, v, 'combinada') for p, *_ in linhas[2:]]
    return ('# Tabela de rotas da API da oficina\n\nÉ o combinado entre a API e quem vai usar a API. Mudou o combinado? Mude esta tabela **antes** do código.\n\n## As regras\n\n'
            '- Todo endereço começa com `/api`.\n- O endereço diz a coisa, no plural. O método diz a ação.\n- Uma só: o número vai no caminho. Algumas: o filtro vai depois do `?`.\n- O status de uma ordem é `Aberta`, `EmAndamento` ou `Concluida`.\n\n'
            '## As rotas\n\n| Para... | Método e endereço | Entra | O que a API faz | Sai | Situação |\n|---|---|---|---|---|---|\n' + ''.join('| ' + ' | '.join(li) + ' |\n' for li in linhas))


CARTOES = [('O projeto no GitHub', 'as duas pessoas têm a cópia e executam', 19), ('GET /api/equipamentos', 'volta 200 e a lista das máquinas', 19), ('GET /api/ordens', 'volta 200 e a lista das ordens', 20),
           ('GET /api/ordens/12', 'volta a ordem 12, e um número que não existe dá 404', 20), ('GET /api/ordens?status=Aberta', 'voltam só as abertas', 20), ('POST /api/ordens', 'a ordem nova aparece na lista, e a sem equipamento dá 400', 21),
           ('PUT e PATCH /api/ordens/12', 'a ordem muda, e sem técnico e data ela não conclui', 22), ('DELETE /api/ordens/15', 'a ordem some da lista e volta 204', 22), ('As regras num lugar só', 'o controller só recebe e responde', 23),
           ('As ordens num banco de memória', 'a API usa o banco no lugar da lista', 24), ('A coleção de pedidos', 'cada rota tem um pedido certo e um errado', 25), ('A documentação', 'um colega usa a API só lendo', 25)]

A_COMPLETAR = (3, 5, 7)                                     # nestes, é a dupla que escreve o "Pronto quando", com a tabela de rotas na mão


def quadro(pronto):
    cartao = lambda i, quem: f"- **{CARTOES[i][0]}** · quem: {quem} · pronto quando {'______' if i in A_COMPLETAR and not pronto else CARTOES[i][1]}\n"
    if pronto:
        nomes = ('Ana', 'Rui')
        a = ''.join(cartao(i, nomes[i % 2]) for i in range(2, 12))
        fazendo, feito = '', cartao(0, 'Ana') + cartao(1, 'Rui')
    else:
        a, fazendo, feito = ''.join(cartao(i, '______') for i in range(12)), '', ''
    return ('# Quadro do projeto — Etapa 1 (Aulas 19 a 25)\n\nComo usar: recorte a linha do cartão e cole embaixo do título certo. Cada pessoa tem **um** cartão em Fazendo por vez.\n\n'
            f'## A fazer\n\n{a}\n## Fazendo\n\n{fazendo}\n## Feito\n\n{feito}').rstrip('\n') + '\n'


def leia(pronto):
    v = '______'
    nomes = 'Ana e Rui (nomes fictícios)' if pronto else '______________________ e ______________________'
    return f'''# API da oficina

O serviço que guarda as ordens de manutenção da Metalúrgica Horizonte (empresa **fictícia**).
Projeto da SA4 de Programação Back-End, do curso Técnico em Desenvolvimento de Sistemas.

## Como executar

1. Tenha o .NET 10 e o Visual Studio 2026.
2. Baixe o projeto: `git clone` e o endereço deste repositório.
3. Abra o arquivo `ApiDaOficina.csproj` e aperte **Ctrl + F5**. Fica aberta uma janela preta: é o servidor.
4. No navegador, abra `http://localhost:{PORTA if pronto else v}/api/equipamentos`.

## Os papéis do projeto

- [Tabela de rotas](ROTAS.md): o que a API responde.
- [Quadro do projeto](QUADRO.md): o que falta, quem faz e o que já está pronto.

## Quem faz

{nomes}
'''


PAPEIS = {'README.md': leia, 'ROTAS.md': rotas, 'QUADRO.md': quadro}

base04 = {'Program.cs': PROGRAMA, 'Modelos/Time.cs': TIME, 'Controllers/TimesController.cs': AT04, f'{CAMP}.http': http(CAMP, '/api/times', '/api/times/lider')}
base05 = {'Program.cs': PROGRAMA, 'Modelos/Equipamento.cs': EQUIPAMENTO, 'Controllers/EquipamentosController.cs': AT05, f'{OFI}.http': http(OFI, '/api/equipamentos')}
TIME07 = TIME.replace(CAMP, APOIO)
PROJETOS = {                                                # pasta em build: (nome do projeto, arquivos). O modelo fica como nasce.
    'modelo': (CAMP, None),
    'at04a': (CAMP, {**base04, 'Controllers/TimesController.cs': AT04A, f'{CAMP}.http': http(CAMP, '/api/times')}),
    'at04': (CAMP, base04),
    'at05': (OFI, {**base05, **{n: f(True) for n, f in PAPEIS.items()}}),
    'at06': (CAMP, {**base04, 'Modelos/Partida.cs': PARTIDA, 'Controllers/PartidasController.cs': PARTIDAS, f'{CAMP}.http': http(CAMP, '/api/times', '/api/times/lider', '/api/partidas', '/api/partidas/empates')}),
    'exemplo': (JOGOS, {'Program.cs': PROGRAMA, 'Modelos/Jogo.cs': JOGO, 'Controllers/JogosController.cs': EXEMPLO, f'{JOGOS}.http': http(JOGOS, '/api/jogos', '/api/jogos/mais-jogado')}),
    'at07': (APOIO, {'Program.cs': PROGRAMA, 'Modelos/Time.cs': TIME07, 'Controllers/TimesController.cs': complete(), f'{APOIO}.http': http(APOIO, '/api/times', '/api/times/lider')}),
    'at07_certo': (APOIO, {'Program.cs': PROGRAMA, 'Modelos/Time.cs': TIME07, 'Controllers/TimesController.cs': complete(CERTAS), f'{APOIO}.http': http(APOIO, '/api/times', '/api/times/lider')}),
    'at07_errado': (APOIO, {'Program.cs': PROGRAMA, 'Modelos/Time.cs': TIME07, 'Controllers/TimesController.cs': complete(''.join('10'[int(x)] for x in CERTAS))}),
    'at07_so_um': (APOIO, {'Program.cs': PROGRAMA, 'Modelos/Time.cs': TIME07, 'Controllers/TimesController.cs': complete('1---')}),
    'numa_linha': (CAMP, {'Program.cs': PROGRAMA.replace('app.Run();', TIMES.replace('private ', '').replace('\n        ', '\n').strip() + '\n\napp.MapGet("/api/times", () => times);\n\napp.Run();').replace('var builder', f'using {CAMP}.Modelos;\n\nvar builder', 1), 'Modelos/Time.cs': TIME}),
}
T = lambda **k: {'Program.cs': k.get('programa', PROGRAMA), 'Modelos/Time.cs': k.get('time', TIME), 'Controllers/TimesController.cs': k.get('controller', AT04)}
ERROS = {                                                   # o que muda no projeto da AT04, e o que o .NET responde de verdade
    'controller_internal': T(controller=AT04.replace('public class TimesController', 'internal class TimesController')),
    'modelo_internal': T(time=TIME.replace('public class Time', 'internal class Time')),
    'sem_using_modelos': T(controller=AT04.replace(f'using {CAMP}.Modelos;\n', '')),
    'sem_using_mvc': T(controller=AT04.replace('using Microsoft.AspNetCore.Mvc;\n', '')),
    'sem_return': T(controller=AT04.replace('return times;', 'times;')),
    'rota_sem_api': T(controller=AT04.replace('"api/times"', '"times"')),
    'sem_route': T(controller=AT04.replace('    [Route("api/times")]\n', '')),
    'sem_httpget': T(controller=AT04A.replace('        [HttpGet]\n', '')),
    'dois_httpget_iguais': T(controller=AT04.replace('[HttpGet("lider")]', '[HttpGet]')),
    'lider_com_barra': T(controller=AT04.replace('"lider"', '"/lider"')),
    'lider_repetindo_a_rota': T(controller=AT04.replace('"lider"', '"api/times/lider"')),
    'metodo_private': T(controller=AT04A.replace('public List<Time> Listar', 'private List<Time> Listar')),
    'sem_mapcontrollers': T(programa=PROGRAMA.replace('app.MapControllers();\n\n', '')),
    'sem_heranca': T(controller=AT04.replace(' : ControllerBase', '')),
    'nome_sem_controller': T(controller=AT04.replace('class TimesController', 'class Times')),
    'sem_virgula': T(controller=AT04.replace('new Time(1, "Azul", 7),', 'new Time(1, "Azul", 7)')),
}


def preparar(chave, nome, arquivos):
    """Cria o projeto pelo modelo do .NET; se há arquivos, tira o exemplo da previsão do tempo e põe os da aula; compila."""
    pasta = BUILD / 'programas' / chave / nome
    shutil.rmtree(pasta, ignore_errors=True)
    pasta.parent.mkdir(parents=True, exist_ok=True)
    cod, criou = rodar('dotnet', 'new', 'webapi', '--use-controllers', '--no-openapi', '--no-https', '--kestrelHttpPort', PORTA, '-n', nome, pasta=pasta.parent)
    assert cod == 0, criou
    if arquivos is None:
        assert (pasta / 'Program.cs').read_text(encoding='utf-8-sig').replace('\r\n', '\n') == PROGRAMA, 'o modelo do .NET mudou'
    else:
        (pasta / 'WeatherForecast.cs').unlink()
        (pasta / 'Controllers' / 'WeatherForecastController.cs').unlink()
        escrever(pasta, arquivos)
    cod, saida = rodar('dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary', pasta=pasta)
    return chave, {'criou': criou, 'build_ok': cod == 0, 'arquivos': sorted(str(x.relative_to(pasta)).replace('\\', '/') for x in pasta.rglob('*') if x.is_file() and not {'bin', 'obj'} & set(x.relative_to(pasta).parts)),
                   'avisos_erros': sorted({re.sub(r'^.*[\\/]([\w.]+\.(?:cs|csproj))', r'\1', li.split(' [')[0]).strip() for li in saida.splitlines() if ': warning ' in li or ': error ' in li or ': aviso ' in li or ': erro ' in li})}


TODOS = ['GET /api/times', 'GET /api/times/lider']
PEDIDOS = {'modelo': ['GET /weatherforecast', 'GET /WeatherForecast', 'GET /'], 'at04a': ['GET /api/times', 'GET /api/times/lider', 'GET /times', 'GET /weatherforecast', 'POST /api/times', 'GET /'],
           'at04': TODOS + ['GET /api/Times', 'GET /api/time'], 'at05': ['GET /api/equipamentos', 'GET /api/ordens', 'GET /api/equipamentos/1', 'GET /'], 'at06': TODOS + ['GET /api/partidas', 'GET /api/partidas/empates'],
           'exemplo': ['GET /api/jogos', 'GET /api/jogos/mais-jogado'], 'at07_certo': TODOS, 'at07_errado': TODOS + ['GET /api/verTimes', 'POST /api/verTimes', 'GET /lider'], 'at07_so_um': ['GET /api/times', 'POST /api/times'],
           'numa_linha': ['GET /api/times']}
EXTRAS = {'sem_httpget': ['GET /api/times', 'POST /api/times', 'DELETE /api/times'], 'lider_com_barra': TODOS + ['GET /lider'], 'lider_repetindo_a_rota': TODOS + ['GET /api/times/api/times/lider'], 'rota_sem_api': TODOS + ['GET /times']}


def testar():
    t0 = time.time()
    todos = {**PROJETOS, **{f'erro_{k}': (CAMP, a) for k, a in ERROS.items()}}
    with ThreadPoolExecutor(4) as ex:
        res = dict(ex.map(lambda i: preparar(i[0], *i[1]), todos.items()))
    print(f'{len(res)} projetos criados e compilados em {time.time() - t0:.0f} s')
    for chave, (nome, _) in todos.items():
        if not res[chave]['build_ok']:
            continue
        pedidos = PEDIDOS.get(chave) or EXTRAS.get(chave.removeprefix('erro_'), TODOS)
        if not chave.startswith('erro_'):
            assert not res[chave]['avisos_erros'], (chave, res[chave])
        try:
            with Ligado(chave, nome) as s:
                res[chave]['respostas'] = [s.pedir(*p.split()) for p in pedidos]
                res[chave]['janela'] = s.tela().replace('Aula17', 'Aula19')
        except RuntimeError as e:
            res[chave]['nao_ligou'] = str(e)
    (BUILD / 'respostas.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    assert all(res[k]['build_ok'] and 'nao_ligou' not in res[k] for k in PROJETOS if k != 'at07'), 'um projeto da aula falhou'
    juntar()
    for chave, r in res.items():
        print(f'\n== {chave}', '' if r['build_ok'] else 'NÃO COMPILA', *r['avisos_erros'], sep='\n   ')
        if 'nao_ligou' in r:
            print('   NÃO LIGOU', r['nao_ligou'][:900])
        for x in r.get('respostas', []):
            print(f"   {x['pedido']:34} {x['codigo']}  {x['tipo']:32} {x['corpo'][:170]!r}")
    print(f'\ntotal {time.time() - t0:.0f} s')


def laboratorio():
    """O roteiro da AT05: Pessoa 1 cria e envia; Pessoa 2 clona, executa, põe os papéis e envia; Pessoa 1 traz. O GitHub é trocado por um repositório nesta pasta."""
    lab, res, t0 = BUILD / 'laboratorio', {}, time.time()
    if lab.exists():
        c5._apagar(lab)
    lab.mkdir(parents=True)
    (lab / 'vazio.cfg').write_text('')
    amb = {'GIT_CONFIG_GLOBAL': str(lab / 'vazio.cfg'), 'GIT_CONFIG_NOSYSTEM': '1'}
    rodar('git', 'init', '--bare', '-b', 'main', 'api-da-oficina.git', pasta=lab, **amb)
    p1, p2 = lab / 'pessoa1', lab / 'pessoa2'
    p1.mkdir(), p2.mkdir()
    rodar('dotnet', 'new', 'webapi', '--use-controllers', '--no-openapi', '--no-https', '--kestrelHttpPort', PORTA, '-n', OFI, pasta=p1)
    proj = p1 / OFI
    (proj / 'WeatherForecast.cs').unlink(), (proj / 'Controllers' / 'WeatherForecastController.cs').unlink()
    escrever(proj, {**base05, 'README.md': leia(True)})
    rodar('dotnet', 'build', '-nologo', pasta=proj)
    quem = {'1': ('Ana Souza', 'ana.souza@example.com'), '2': ('Rui Lima', 'rui.lima@example.com')}

    def git(n, pasta, *passos):
        for x in passos:
            res[f'pessoa {n}: ' + ' '.join(str(y) for y in x).replace(str(lab), '...')] = rodar(*x, pasta=pasta, **amb)
    git('1', proj, ('git', 'init', '-b', 'main'), ('dotnet', 'new', 'gitignore'), ('git', 'config', 'user.name', quem['1'][0]), ('git', 'config', 'user.email', quem['1'][1]), ('git', 'add', '.'), ('git', 'status', '--short'),
        ('git', 'commit', '-m', 'Primeira rota: GET /api/equipamentos'), ('git', 'remote', 'add', 'origin', str(lab / 'api-da-oficina.git')), ('git', 'branch', '-M', 'main'), ('git', 'push', '-u', 'origin', 'main'))
    git('2', p2, ('git', 'clone', str(lab / 'api-da-oficina.git')))
    copia = p2 / 'api-da-oficina'
    res['pessoa 2: dotnet build'] = rodar('dotnet', 'build', '-nologo', pasta=copia)
    s = Ligado('x', OFI)
    s.pasta = copia
    with s:
        res['pessoa 2: GET /api/equipamentos'] = [200, json.dumps(s.pedir('GET', '/api/equipamentos'), ensure_ascii=False)]
    escrever(copia, {'ROTAS.md': rotas(True), 'QUADRO.md': quadro(True)})
    git('2', copia, ('git', 'config', 'user.name', quem['2'][0]), ('git', 'config', 'user.email', quem['2'][1]), ('git', 'add', '.'), ('git', 'commit', '-m', 'Tabela de rotas e quadro do projeto'), ('git', 'push'), ('git', 'status'))
    git('1', proj, ('git', 'pull'), ('git', 'log', '--oneline'), ('git', 'shortlog', '-sn', 'HEAD'), ('git', 'ls-files'))
    with Ligado('at05', OFI):
        res['porta ocupada'] = rodar('dotnet', 'run', '--no-build', pasta=BUILD / 'programas' / 'at04' / CAMP)
    (BUILD / 'laboratorio.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    juntar()
    for k, v in res.items():
        print(f'\n== {k}  [{v[0]}]', v[1][:1200], sep='\n')
    print(f'\ntotal {time.time() - t0:.0f} s')


def juntar():
    """Une as duas rodadas no formato das outras aulas, para confere_textos_be.py e para os slides."""
    ler = lambda n: json.loads((BUILD / n).read_text(encoding='utf-8')) if (BUILD / n).exists() else {}
    programas = {k: {'build_ok': r['build_ok'], 'avisos_erros': r['avisos_erros'], 'execucoes': [{'caso': f"{k} {x['pedido']}", 'tela': x['corpo'], 'erro': []} for x in r.get('respostas', [])]
                     + [{'caso': f'{k} {n}', 'tela': r.get(n) or '', 'erro': r['avisos_erros']} for n in ('janela', 'nao_ligou')]} for k, r in ler('respostas.json').items()}
    roteiro = [{'comando': k, 'codigo_saida': v[0], 'saida': v[1]} for k, v in ler('laboratorio.json').items()]
    (BUILD / 'execucoes.json').write_text(json.dumps({'data': '28/12/2026', 'dotnet_versao': '10.0.100', 'programas': programas, 'roteiro': roteiro}, ensure_ascii=False, indent=1), encoding='utf-8')


def gerar():
    """Grava nas pastas da aula o que já foi compilado e testado em build/, sem bin e obj."""
    copiar = lambda chave, destino: (c5._apagar(destino) if destino.exists() else None, shutil.copytree(BUILD / 'programas' / chave / PROJETOS[chave][0], destino, ignore=shutil.ignore_patterns('bin', 'obj', '.vs')))
    copiar('at07', ALUNO / APOIO)
    copiar('exemplo', ALUNO / JOGOS)
    aviso = '// Copie para dentro da classe do controller, antes do [HttpGet].'
    escrever(ALUNO / 'AT04_ParaCopiar', {'Time.cs': TIME, 'Times.txt': f'{aviso} Os times são fictícios: troque pelos seus.\n' + TIMES})
    escrever(ALUNO / 'AT05_ParaCopiar', {'Equipamentos.txt': f'{aviso} A oficina é fictícia.\n' + EQUIPAMENTOS, **{n: f(False) for n, f in PAPEIS.items()}})
    for chave, nome in (('at04', f'AT04_{CAMP}'), ('at05', f'AT05_{OFI}'), ('at06', f'AT06_{CAMP}_com_partidas'), ('at07_certo', f'{APOIO}_resolvido')):
        copiar(chave, GAB / nome)
    copiar('modelo', DOC / 'Plano_B' / CAMP)
    print('gerado em', AULA)


if __name__ == '__main__':
    laboratorio() if 'laboratorio' in sys.argv else gerar() if 'gerar' in sys.argv else testar()
