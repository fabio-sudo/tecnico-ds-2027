# -*- coding: utf-8 -*-
"""Cria, liga e testa os projetos da Aula 20 de Programação Back-End (GET: listar e buscar ordens).

Sequência: o álbum de figurinhas (AT01, papel); o quebra-cabeça do método (AT02, tiras de papel); os jogadores do campeonato (AT03); as ordens
da oficina, em dupla (AT04); a outra dupla testa (AT05); só os tornos (AT06, complementar); complete o controller (AT07, apoio).

Duas frases: uma, achou ou 404; algumas, a lista, mesmo vazia. E: teste o certo e teste o errado.

Os projetos continuam os da Aula 19 (codigo_be_a019.py), com o mesmo modelo do .NET. Nada é baixado.

Uso: python codigo_be_a020.py              cria os projetos e testa tudo; guarda as respostas em build/be_a020/execucoes.json
     python codigo_be_a020.py laboratorio  o roteiro do Git da dupla, com um repositório de teste neste computador
     python codigo_be_a020.py gerar        só grava os arquivos das pastas da aula, a partir de build/
"""
import json
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import codigo_a005 as c5
import codigo_be_a017 as c17
import codigo_be_a019 as c19
from codigo_be_a001 import UC

AULA = UC / 'Aula_020'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a020'
PORTA, CAMP, OFI, JOGOS, APOIO = c19.PORTA, c19.CAMP, c19.OFI, c19.JOGOS, 'AT07_CompleteOController'
c17.BUILD = c19.BUILD = BUILD                               # Ligado(), preparar() e juntar() usam a pasta desta aula
Ligado, rodar, escrever, modelo, listagem, PROGRAMA = c19.Ligado, c19.rodar, c19.escrever, c19.modelo, c19.listagem, c19.PROGRAMA


def controller(projeto, plural, singular, rota, lista, chave, filtro=None, busca=True, topo=''):
    """O controller da aula: Listar, com ou sem filtro, e Buscar. filtro: (tipo, nome, propriedade). chave: o nome do número no endereço."""
    campo = plural[0].lower() + plural[1:]
    item = singular[0].lower() + singular[1:] if singular != 'OrdemDeServico' else 'ordem'
    achado = 'achada' if singular == 'OrdemDeServico' else 'achado'
    prop = chave[0].upper() + chave[1:]
    listar = f'''        [HttpGet]
        public List<{singular}> Listar()
        {{
            return {campo};
        }}
''' if not filtro else f'''        [HttpGet]
        public List<{singular}> Listar({filtro[0]}? {filtro[1]})
        {{
            if ({filtro[1]} == null)
            {{
                return {campo};
            }}

            return {campo}.Where({item} => {item}.{filtro[2]} == {filtro[1]}).ToList();
        }}
'''
    buscar = f'''
        [HttpGet("{{{chave}}}")]
        public ActionResult<{singular}> Buscar(int {chave})
        {{
            {singular}? {achado} = {campo}.FirstOrDefault({item} => {item}.{prop} == {chave});

            if ({achado} == null)
            {{
                return NotFound();
            }}

            return Ok({achado});
        }}
''' if busca else ''
    return f'''using {projeto}.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace {projeto}.Controllers
{{
    [ApiController]
    [Route("{rota}")]
    public class {plural}Controller : ControllerBase
    {{
{lista}
{listar}{topo}{buscar}    }}
}}
'''


def http(projeto, *pedidos):
    """Cada pedido: (o que se espera, caminho). O título fica na linha ###, como no Pedidos.http da Aula 14."""
    return f'@{projeto}_HostAddress = http://localhost:{PORTA}\n' + ''.join(f'\n### {t}\nGET {{{{{projeto}_HostAddress}}}}{x}\nAccept: application/json\n' for t, x in pedidos)


# ---------------------------------------------------------------- AT03: os jogadores do campeonato, os mesmos da Aula 14
JOGADOR = modelo(CAMP, 'Jogador', 'Um jogador do campeonato', [('int', 'Id'), ('string', 'Nome'), ('string', 'Time'), ('string', 'Posicao'), ('int', 'Gols')])
ITENS_JOGADORES = ['1, "Bia", "Azul", "Ala", 3', '2, "Caio", "Azul", "Pivô", 5', '3, "Duda", "Verde", "Fixo", 1', '4, "Enzo", "Laranja", "Gol", 0', '5, "Iara", "Roxo", "Ala", 4', '6, "Léo", "Verde", "Ala", 2']
JOGADORES = listagem('Jogador', 'jogadores', ITENS_JOGADORES)
dos_jogadores = lambda **k: controller(CAMP, 'Jogadores', 'Jogador', 'api/jogadores', JOGADORES, 'id', **k)
AT03A = dos_jogadores(busca=False)
AT03B = dos_jogadores()
AT03 = dos_jogadores(filtro=('string', 'time', 'Time'))
SE = '''            if (achado == null)
            {
                return NotFound();
            }
'''
SEM_SE = ''.join('            //' + li[12:] + '\n' for li in SE.splitlines())
PED03 = [('Todos: 200 e a lista', '/api/jogadores'), ('O 3: 200 e o jogador', '/api/jogadores/3'), ('O 99 não existe: 404', '/api/jogadores/99'), ('Só os do Azul: 200 e dois', '/api/jogadores?time=Azul'),
         ('Amarelo não tem ninguém: 200 e lista vazia', '/api/jogadores?time=Amarelo')]

# ---------------------------------------------------------------- AT04: as ordens da oficina
STATUS = f'''using System.Text.Json.Serialization;

namespace {OFI}.Modelos
{{
    // As três palavras do nosso combinado. Com a linha de baixo, o JSON mostra "Aberta" no lugar do número 0.
    [JsonConverter(typeof(JsonStringEnumConverter))]
    public enum StatusDaOrdem
    {{
        Aberta,
        EmAndamento,
        Concluida
    }}
}}
'''
ORDEM = modelo(OFI, 'OrdemDeServico', 'Uma ordem de serviço da oficina. A interrogação quer dizer: pode vir vazio', [('int', 'Numero'), ('string', 'Equipamento'), ('string', 'Problema'), ('StatusDaOrdem', 'Status'), ('string?', 'Tecnico'), ('DateOnly?', 'ConcluidaEm')])
ITENS_ORDENS = ['8, "PRENSA-02", "Sensor de temperatura falhando", StatusDaOrdem.Concluida, "Carla Dias", new DateOnly(2027, 8, 19)', '9, "TORNO-01", "Vazamento de óleo", StatusDaOrdem.Concluida, "Davi Reis", new DateOnly(2027, 8, 20)',
                '10, "PRENSA-08", "Barulho forte no motor", StatusDaOrdem.EmAndamento, "Carla Dias", null', '11, "PRENSA-05", "Correia gasta", StatusDaOrdem.Aberta, null, null',
                '12, "PRENSA-11", "Grade de proteção solta", StatusDaOrdem.EmAndamento, "Davi Reis", null', '13, "TORNO-02", "Luz de aviso queimada", StatusDaOrdem.Aberta, null, null',
                '14, "PRENSA-08", "Guias sem lubrificação", StatusDaOrdem.Aberta, null, null', '15, "PRENSA-08", "Guias sem lubrificação", StatusDaOrdem.Aberta, null, null']
ORDENS = listagem('OrdemDeServico', 'ordens', ITENS_ORDENS)
das_ordens = lambda **k: controller(OFI, 'Ordens', 'OrdemDeServico', 'api/ordens', ORDENS, 'numero', **k)
AT04A = das_ordens()
AT04 = das_ordens(filtro=('StatusDaOrdem', 'status', 'Status'))
PED04 = [('Os equipamentos: 200 e a lista', '/api/equipamentos'), ('Todas as ordens: 200 e a lista', '/api/ordens'), ('A ordem 12: 200 e a ordem', '/api/ordens/12'), ('A ordem 99 não existe: 404', '/api/ordens/99'),
         ('Só as abertas: 200 e a lista', '/api/ordens?status=Aberta'), ('Um status que não existe: 400', '/api/ordens?status=Banana')]

# ---------------------------------------------------------------- AT06: só os tornos
AT06 = controller(OFI, 'Equipamentos', 'Equipamento', 'api/equipamentos', c19.EQUIPAMENTOS, 'id', filtro=('string', 'tipo', 'Tipo'))
PED06 = PED04[:1] + [('Só os tornos: 200 e dois', '/api/equipamentos?tipo=Torno'), ('A máquina 5: 200 e o torno', '/api/equipamentos/5'), ('A máquina 99 não existe: 404', '/api/equipamentos/99')] + PED04[1:]

# ---------------------------------------------------------------- o exemplo do Material Teórico
ITENS_JOGOS = ['1, "Pista Molhada", "Corrida", 42', '2, "Vila dos Blocos", "Construção", 180', '3, "Último Pênalti", "Futebol", 95']
EXEMPLO = controller(JOGOS, 'Jogos', 'Jogo', 'api/jogos', listagem('Jogo', 'jogos', ITENS_JOGOS), 'id', filtro=('string', 'estilo', 'Estilo'))
PEDEX = [('Todos: 200 e a lista', '/api/jogos'), ('Só os de futebol: 200 e um', '/api/jogos?estilo=Futebol'), ('Nenhum de xadrez: 200 e lista vazia', '/api/jogos?estilo=Xadrez'), ('O 2: 200 e o jogo', '/api/jogos/2'), ('O 99 não existe: 404', '/api/jogos/99')]

# ---------------------------------------------------------------- AT07: apoio
ESCOLHAS = [('1. O número do jogador vem no endereço: /api/jogadores/3', '        ', '[HttpGet("id")]', '[HttpGet("{id}")]'),
            ('2. Procura UM jogador. Se não há ninguém com esse número, a resposta é null', '            ', 'Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);', 'Jogador? achado = jogadores.First(jogador => jogador.Id == id);'),
            ('3. Não achou ninguém', '                ', 'return Ok();', 'return NotFound();'),
            ('4. Só os jogadores do time pedido', '            ', 'return jogadores.Where(jogador => jogador.Time == time).ToList();', 'return jogadores.Where(jogador => jogador.Time != time).ToList();')]
CERTAS = '1010'                                             # 1b, 2a, 3b, 4a


def complete(marcas='----'):
    """AT07: em cada item, duas linhas comentadas. marcas diz qual fica sem as barras, em cada um ('-' deixa as duas)."""
    def item(i):
        nome, e, a, b = ESCOLHAS[i]
        return f'{e}// {nome}\n' + ''.join(e + ('' if marcas[i] == str(k) else '//') + li + '\n' for k, li in enumerate((a, b)))
    return f'''// AT07 — Complete o controller dos jogadores.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha nos quatro itens antes de executar.
using {APOIO}.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace {APOIO}.Controllers
{{
    [ApiController]
    [Route("api/jogadores")]
    public class JogadoresController : ControllerBase
    {{
{JOGADORES}
{item(0)}        public ActionResult<Jogador> Buscar(int id)
        {{
{item(1)}
            if (achado == null)
            {{
{item(2)}            }}

            return Ok(achado);
        }}

        [HttpGet]
        public List<Jogador> Listar(string? time)
        {{
            if (time == null)
            {{
                return jogadores;
            }}

{item(3)}        }}
    }}
}}
'''


# ---------------------------------------------------------------- os papéis do repositório, depois da aula
def rotas():
    t = c19.rotas(True)
    for rota in ('| `GET /api/ordens` |', '| `GET /api/ordens?status=Aberta` |', '| `GET /api/ordens/12` |'):
        li = next(x for x in t.splitlines() if rota in x)
        t = t.replace(li, li.replace('| combinada |', '| pronta |'))
    return t.replace('| 200 e a lista, mesmo vazia | pronta |', '| 200 e a lista, mesmo vazia; 400 se o status não existe | pronta |')


def quadro():
    t = c19.quadro(True)
    prontos = [li + '\n' for li in t.splitlines() if '**GET /api/ordens' in li]
    assert len(prontos) == 3
    for li in prontos:
        t = t.replace(li, '')
    return t.rstrip('\n') + '\n' + ''.join(prontos)


base = {'Program.cs': PROGRAMA, 'Modelos/Jogador.cs': JOGADOR, 'Modelos/Time.cs': c19.TIME, 'Controllers/TimesController.cs': c19.AT04}
CJ, CO, CT = 'Controllers/JogadoresController.cs', 'Controllers/OrdensController.cs', 'Controllers/TimesController.cs'
baseofi = {'Program.cs': PROGRAMA, 'Modelos/Equipamento.cs': c19.EQUIPAMENTO, 'Controllers/EquipamentosController.cs': c19.AT05, 'Modelos/OrdemDeServico.cs': ORDEM, 'Modelos/StatusDaOrdem.cs': STATUS, CO: AT04, f'{OFI}.http': http(OFI, *PED04),
           'README.md': c19.leia(True), 'ROTAS.md': rotas(), 'QUADRO.md': quadro()}
JOG07 = JOGADOR.replace(CAMP, APOIO)
base07 = lambda m='----': {'Program.cs': PROGRAMA, 'Modelos/Jogador.cs': JOG07, CJ: complete(m), f'{APOIO}.http': http(APOIO, *PED03)}
errada = lambda i: ''.join('10'[int(x)] if k == i else x for k, x in enumerate(CERTAS))
PROJETOS = {                                                # pasta em build: (nome do projeto, arquivos)
    'partida': (CAMP, c19.base04), 'partida_ofi': (OFI, {**c19.base05, **{n: f(True) for n, f in c19.PAPEIS.items()}}),
    'at03a': (CAMP, {**base, CJ: AT03A}), 'at03b': (CAMP, {**base, CJ: AT03B}), 'at03_sem_if': (CAMP, {**base, CJ: AT03B.replace(SE, SEM_SE)}),
    'at03': (CAMP, {**base, CJ: AT03, f'{CAMP}.http': http(CAMP, ('Os times', '/api/times'), ('O líder', '/api/times/lider'), *PED03)}),
    'at04a': (OFI, {**baseofi, CO: AT04A}), 'at04a_http': (OFI, {**baseofi, CO: AT04A, **{n: v for n, v in c19.base05.items() if n.endswith('.http')}, **{n: f(True) for n, f in c19.PAPEIS.items()}}),
    'at04': (OFI, baseofi), 'at06': (OFI, {**baseofi, 'Controllers/EquipamentosController.cs': AT06, f'{OFI}.http': http(OFI, *PED06)}),
    'exemplo': (JOGOS, {'Program.cs': PROGRAMA, 'Modelos/Jogo.cs': c19.JOGO, 'Controllers/JogosController.cs': EXEMPLO, f'{JOGOS}.http': http(JOGOS, *PEDEX)}),
    'at07': (APOIO, base07()), 'at07_certo': (APOIO, base07(CERTAS)), **{f'at07_errado{i + 1}': (APOIO, base07(errada(i))) for i in range(4)},
}
J = lambda *trocas, de=AT03: {**base, CJ: trocar(de, *trocas)}
O = lambda *trocas, **k: {**baseofi, CO: trocar(AT04, *trocas), **k}


def trocar(t, *trocas):
    for a, b in trocas:
        assert a in t, a
        t = t.replace(a, b)
    return t


BUSCA_TIME = '''
        [HttpGet("{id}")]
        public ActionResult<Time> Buscar(int id)
        {
            Time? achado = times.FirstOrDefault(time => time.Id == id);

            if (achado == null)
            {
                return NotFound();
            }

            return Ok(achado);
        }
'''
ERROS = {                                                   # o que muda no projeto, e o que o .NET responde de verdade
    'sem_chaves_no_id': J(('"{id}"', '"id"')), 'nome_diferente': J(('"{id}"', '"{numero}"')), 'sem_int_no_metodo': J(('Buscar(int id)', 'Buscar(string id)')),
    'first': J(('FirstOrDefault', 'First')), 'where_no_lugar': J(('FirstOrDefault', 'Where')), 'um_igual_so': J(('jogador.Id == id', 'jogador.Id = id')),
    'mesmo_nome': J(('achado', 'jogador')), 'sem_interrogacao_no_filtro': J(('string? time', 'string time')), 'sem_interrogacao_no_achado': J(('Jogador? achado', 'Jogador achado')),
    'devolve_jogador': J(('ActionResult<Jogador>', 'Jogador')), 'sem_heranca': J((' : ControllerBase', '')), 'sem_parenteses': J(('return NotFound();', 'return NotFound;')), 'sem_tolist': J(('.ToList()', '')),
    'sem_o_if_do_filtro': J(('            if (time == null)\n            {\n                return jogadores;\n            }\n\n', '')),
    'dois_httpget': J(('\n        [HttpGet("{id}")]', '\n        [HttpGet]\n        public List<Jogador> DoAzul()\n        {\n            return jogadores.Where(jogador => jogador.Time == "Azul").ToList();\n        }\n\n        [HttpGet("{id}")]')),
    'id_com_int': J(('"{id}"', '"{id:int}"')), 'return_achado': J(('return Ok(achado);', 'return achado;')), 'if_ao_contrario': J(('achado == null', 'achado != null')),
    'lider_e_id': {**base, CT: c19.AT04.replace(c19.LIDER, c19.LIDER + BUSCA_TIME)}, 'classe_repetida': {**base, CJ: AT03, 'Controllers/JogadoresController2.cs': AT03},
}
ERROS_OFI = {
    'sem_conversor': O(**{'Modelos/StatusDaOrdem.cs': STATUS.replace('    [JsonConverter(typeof(JsonStringEnumConverter))]\n', '')}), 'status_string': O(('StatusDaOrdem? status', 'string? status')),
    'sem_o_status': {k: v for k, v in baseofi.items() if 'StatusDaOrdem' not in k}, 'status_texto_na_conta': O(('StatusDaOrdem? status', 'string? status'), ('ordem.Status == status', 'ordem.Status.ToString() == status')),
}

A = '/api/jogadores'
TODOS = [f'GET {A}', f'GET {A}/3', f'GET {A}/99', f'GET {A}?time=Azul', f'GET {A}?time=Amarelo']
MAIS = TODOS + [f'GET {A}/abc', f'GET {A}?time=azul', f'GET {A}?tme=Azul', f'GET {A}?time=', f'GET {A}/Azul', 'GET /api/jogador/3', f'POST {A}', f'GET {A}/id', f'GET {A}/numero']
R = '/api/ordens'
DAS_ORDENS = [f'GET {R}', f'GET {R}/12', f'GET {R}/99', f'GET {R}/abc', f'GET {R}?status=Aberta', f'GET {R}?status=EmAndamento', f'GET {R}?status=Concluida', f'GET {R}?status=aberta', f'GET {R}?status=Banana', f'GET {R}?status=Abertas',
              f'GET {R}?status=1', f'GET {R}?status=9', f'GET {R}?status=', f'GET {R}?situacao=Aberta', f'GET {R}?Status=Aberta', 'GET /api/equipamentos']
E = '/api/equipamentos'
PEDIDOS = {'partida': ['GET /api/times', f'GET {A}'], 'partida_ofi': [f'GET {E}', f'GET {R}'], 'at03': MAIS + ['GET /api/times', 'GET /api/times/lider'], 'at03a': MAIS, 'at03b': MAIS, 'at03_sem_if': TODOS, 'at04a': DAS_ORDENS, 'at04a_http': DAS_ORDENS[:3], 'at04': DAS_ORDENS,
           'at06': [f'GET {E}', f'GET {E}?tipo=Torno', f'GET {E}?tipo=torno', f'GET {E}?tipo=Fresa', f'GET {E}/5', f'GET {E}/99', f'GET {R}/12'], 'exemplo': ['GET ' + x for _, x in PEDEX]}
EXTRAS = {'sem_chaves_no_id': MAIS, 'nome_diferente': MAIS + [f'GET {A}/3?id=3'], 'sem_interrogacao_no_filtro': MAIS, 'id_com_int': MAIS, 'lider_e_id': ['GET /api/times', 'GET /api/times/lider', 'GET /api/times/2', 'GET /api/times/99']}


def testar():
    t0 = time.time()
    todos = {**PROJETOS, **{f'erro_{k}': (CAMP, a) for k, a in ERROS.items()}, **{f'errofi_{k}': (OFI, a) for k, a in ERROS_OFI.items()}}
    so = [x for x in sys.argv[1:] if x in todos]            # para repetir só alguns
    res = json.loads((BUILD / 'respostas.json').read_text(encoding='utf-8')) if so else {}
    todos = {k: v for k, v in todos.items() if not so or k in so}
    with ThreadPoolExecutor(5) as ex:
        res.update(ex.map(lambda i: c19.preparar(i[0], *i[1]), todos.items()))
    print(f'{len(todos)} projetos criados e compilados em {time.time() - t0:.0f} s')
    for chave, (nome, _) in todos.items():
        if not res[chave]['build_ok']:
            continue
        curto = chave.split('_', 1)[-1]
        pedidos = PEDIDOS.get(chave) or EXTRAS.get(curto) or (DAS_ORDENS if chave.startswith('errofi') else TODOS)
        if chave in PROJETOS and chave != 'at07':
            assert not res[chave]['avisos_erros'], (chave, res[chave])
        try:
            with Ligado(chave, nome) as s:
                res[chave]['respostas'] = [s.pedir(*p.split()) for p in pedidos]
                res[chave]['janela'] = s.tela().replace('Aula17', 'Aula20')
        except RuntimeError as e:
            res[chave]['nao_ligou'] = str(e)
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / 'respostas.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    c19.juntar()
    for chave in todos:
        r = res[chave]
        print(f'\n== {chave}', '' if r['build_ok'] else 'NÃO COMPILA', *r['avisos_erros'], sep='\n   ')
        if 'nao_ligou' in r:
            print('   NÃO LIGOU', r['nao_ligou'][:900])
        for x in r.get('respostas', []):
            print(f"   {x['pedido']:36} {x['codigo']}  {x['tipo']:32} {x['corpo'][:150]!r}")
    assert all(res[k]['build_ok'] and 'nao_ligou' not in res[k] for k in PROJETOS if k != 'at07' and k in res), 'um projeto da aula falhou'
    print(f'\ntotal {time.time() - t0:.0f} s')


def laboratorio():
    """O roteiro da AT04. Quem fez o clone na Aula 19 digita primeiro; depois vem a outra pessoa; no fim, as duas enviam ao mesmo tempo. O GitHub é um repositório nesta pasta."""
    lab, res, t0 = BUILD / 'laboratorio', {}, time.time()
    if lab.exists():
        c5._apagar(lab)
    lab.mkdir(parents=True)
    (lab / 'vazio.cfg').write_text('')
    amb = {'GIT_CONFIG_GLOBAL': str(lab / 'vazio.cfg'), 'GIT_CONFIG_NOSYSTEM': '1'}
    amb_pull = {'GIT_CONFIG_GLOBAL': str(lab / 'vazio.cfg')}        # com a configuração do Git para Windows, como no laboratório
    ana, rui = lab / 'ana' / OFI, lab / 'rui' / 'api-da-oficina'
    ana.parent.mkdir(), rui.parent.mkdir()
    shutil.copytree(BUILD / 'programas' / 'partida_ofi' / OFI, ana, ignore=shutil.ignore_patterns('bin', 'obj'))

    def git(quem, pasta, *passos):
        for x in passos:
            res[f'{quem}: ' + ' '.join(x).replace(str(lab), '...')] = rodar(*x, pasta=pasta, **amb_pull)
    preparo = [('git', 'init', '-b', 'main'), ('dotnet', 'new', 'gitignore'), ('git', 'config', 'user.name', 'Ana Souza'), ('git', 'config', 'user.email', 'ana.souza@example.com'), ('git', 'add', '.'),
               ('git', 'commit', '-m', 'O projeto no fim da Aula 19'), ('git', 'remote', 'add', 'origin', str(lab / 'api-da-oficina.git')), ('git', 'push', '-u', 'origin', 'main')]
    rodar('git', 'init', '--bare', '-b', 'main', 'api-da-oficina.git', pasta=lab, **amb)
    for x in preparo:
        cod, s = rodar(*x, pasta=ana, **amb)
        assert cod == 0, (x, s)
    assert rodar('git', 'clone', str(lab / 'api-da-oficina.git'), pasta=lab / 'rui', **amb)[0] == 0
    rodar('git', 'config', 'user.name', 'Rui Lima', pasta=rui), rodar('git', 'config', 'user.email', 'rui.lima@example.com', pasta=rui)

    git('1 parte A', rui, ('git', 'pull'))
    escrever(rui, {n: baseofi[n] for n in ('Modelos/OrdemDeServico.cs', 'Modelos/StatusDaOrdem.cs')} | {CO: AT04A})
    res['1 parte A: dotnet build'] = rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=rui)
    git('1 parte A', rui, ('git', 'add', '.'), ('git', 'status', '--short'), ('git', 'commit', '-m', 'GET /api/ordens e GET /api/ordens/12'), ('git', 'push'))
    git('2 parte B', ana, ('git', 'pull'))
    escrever(ana, {CO: AT04})
    res['2 parte B: dotnet build'] = rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=ana)
    git('2 parte B', ana, ('git', 'add', '.'), ('git', 'commit', '-m', 'Filtro das ordens pelo status'), ('git', 'push'))
    git('1 parte C', rui, ('git', 'pull'))
    escrever(rui, {f'{OFI}.http': baseofi[f'{OFI}.http']})
    escrever(ana, {n: baseofi[n] for n in ('ROTAS.md', 'QUADRO.md')})
    git('1 parte C', rui, ('git', 'add', '.'), ('git', 'commit', '-m', 'Pedidos das ordens: certos e errados'), ('git', 'push'))
    git('2 parte C', ana, ('git', 'add', '.'), ('git', 'commit', '-m', 'Rotas e quadro da Aula 20'), ('git', 'push'), ('git', 'pull', '--no-edit'))
    res['2 parte C: git push de novo'] = rodar('git', 'push', pasta=ana, **amb_pull)
    res['1 parte C: git pull de novo'] = rodar('git', 'pull', pasta=rui, **amb_pull)
    git('1 parte C', rui, ('git', 'log', '--oneline'), ('git', 'shortlog', '-sn', 'HEAD'), ('git', 'status'))
    s = Ligado('x', OFI)
    s.pasta = rui
    rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=rui)
    with s:
        res['1 no fim: os seis pedidos'] = [0, '\n'.join(f"{r['pedido']} {r['codigo']}" for r in (s.pedir('GET', x) for _, x in PED04))]
    (BUILD / 'laboratorio.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    c19.juntar()
    for k, v in res.items():
        print(f'\n== {k}  [{v[0]}]', v[1][:900], sep='\n')
    print(f'\ntotal {time.time() - t0:.0f} s')


def gerar():
    """Grava nas pastas da aula o que já foi compilado e testado em build/, sem bin e obj."""
    copiar = lambda chave, destino: (c5._apagar(destino) if destino.exists() else None, shutil.copytree(BUILD / 'programas' / chave / PROJETOS[chave][0], destino, ignore=shutil.ignore_patterns('bin', 'obj', '.vs')))
    copiar('partida', ALUNO / f'AT03_{CAMP}')
    copiar('at07', ALUNO / APOIO)
    copiar('exemplo', ALUNO / JOGOS)
    aviso = '// Copie para dentro da classe do controller, antes do [HttpGet].'
    escrever(ALUNO / 'AT03_ParaCopiar', {'Jogador.cs': JOGADOR, 'Jogadores.txt': f'{aviso} Os jogadores são fictícios.\n' + JOGADORES})
    escrever(ALUNO / 'AT04_ParaCopiar', {'OrdemDeServico.cs': ORDEM, 'StatusDaOrdem.cs': STATUS, 'Ordens.txt': f'{aviso} A oficina, as pessoas e as ordens são fictícias.\n' + ORDENS})
    for chave, nome in (('at03', f'AT03_{CAMP}'), ('at04', f'AT04_{OFI}'), ('at06', f'AT06_{OFI}_com_tornos'), ('at07_certo', f'{APOIO}_resolvido')):
        copiar(chave, GAB / nome)
    copiar('partida_ofi', DOC / 'Plano_B' / f'{OFI}_da_Aula19')
    copiar('at04a_http', DOC / 'Plano_B' / f'{OFI}_depois_da_Parte_A')
    print('gerado em', AULA)


if __name__ == '__main__':
    laboratorio() if 'laboratorio' in sys.argv else gerar() if 'gerar' in sys.argv else testar()
