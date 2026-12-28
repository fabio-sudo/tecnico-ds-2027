# -*- coding: utf-8 -*-
"""Cria, liga e testa os projetos da Aula 21 de Programação Back-End (POST: abrir uma ordem com dados validados).

Sequência: o personagem novo (AT01, papel); o balcão de inscrições (AT02, cartões); a inscrição no campeonato (AT03); abrir uma ordem, em dupla
(AT04); a outra dupla tenta enganar (AT05); cadastrar uma máquina (AT06, complementar); complete o POST (AT07, apoio).

Duas frases: peça só o que a pessoa sabe, o resto é com a API. E: certo, 201 e guardou; errado, 400 e nada mudou.

Os projetos continuam os da Aula 20 (codigo_be_a020.py), com o mesmo modelo do .NET. Nada é baixado.

Uso: python codigo_be_a021.py              cria os projetos e testa tudo; guarda as respostas em build/be_a021/execucoes.json
     python codigo_be_a021.py laboratorio  o roteiro do Git da dupla, com um repositório de teste neste computador
     python codigo_be_a021.py gerar        só grava os arquivos das pastas da aula, a partir de build/
"""
import json
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection

import codigo_a005 as c5
import codigo_be_a017 as c17
import codigo_be_a019 as c19
import codigo_be_a020 as c20
from codigo_be_a001 import UC

AULA = UC / 'Aula_021'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = c5.BUILD.parent / 'be_a021'
PORTA, CAMP, OFI, JOGOS, APOIO = c19.PORTA, c19.CAMP, c19.OFI, c19.JOGOS, 'AT07_CompleteOPost'
c17.BUILD = c19.BUILD = c20.BUILD = BUILD                   # Ligado(), preparar() e juntar() usam a pasta desta aula
rodar, escrever, PROGRAMA, trocar = c19.rodar, c19.escrever, c19.PROGRAMA, c20.trocar
JSON = 'application/json'


class Ligado(c19.Ligado):
    def pedir(self, metodo, caminho, corpo=None, tipo=JSON, nome=''):
        """Um pedido com corpo. nome: o apelido do corpo, para achar a resposta depois."""
        h = HTTPConnection('localhost', PORTA, timeout=10)
        h.request(metodo, caminho, body=None if corpo is None else corpo.encode('utf-8'), headers={'Content-Type': tipo} if corpo is not None and tipo else {})
        r = h.getresponse()
        return {'pedido': f'{metodo} {caminho}' + (f' [{nome}]' if nome else ''), 'codigo': r.status, 'tipo': r.getheader('Content-Type') or '', 'etiquetas': dict(r.getheaders()), 'corpo': r.read().decode('utf-8', 'replace')}


def ficha(projeto, nome, comentario, dados):
    """A classe que recebe o corpo do pedido. dados: (tipo, nome, regra ou '')."""
    usa = 'using System.ComponentModel.DataAnnotations;\n\n' if any(r for *_, r in dados) else ''
    linhas = [(f'        [{r}]\n' if r else '') + f'        public {t} {n} {{ get; set; }}' + (' = "";\n' if t == 'string' else '\n') for t, n, r in dados]
    return f'{usa}namespace {projeto}.Modelos\n{{\n    // {comentario}\n    public class {nome}\n    {{\n' + ('\n' if usa else '').join(linhas) + '    }\n}\n'


def com_post(texto, lista, contador, proximo, metodo, estatico=True):
    """Põe no controller da Aula 20 o número da vez, o static e, no fim da classe, o método do POST."""
    s = 'static ' if estatico else ''
    a = next(li for li in texto.splitlines() if f' {lista} = new List' in li)
    texto = texto.replace(a, f'        private {s}int {contador} = {proximo};\n\n' + a.replace('private ', 'private ' + s))
    assert texto.endswith('    }\n}\n')
    return texto[:-len('    }\n}\n')] + '\n' + metodo + '    }\n}\n'


def post(nome, tipo, var, ficha_, fvar, dados, rota, lista, contador, chave):
    return f'''        [HttpPost]
        public ActionResult<{tipo}> {nome}({ficha_} {fvar})
        {{
            {tipo} {var} = new {tipo}({contador}, {dados});
            {lista}.Add({var});
            {contador}++;

            return Created($"{rota}/{{{var}.{chave}}}", {var});
        }}
'''


def http(projeto, *pedidos):
    """Cada pedido: (o que se espera, caminho) para GET ou (o que se espera, caminho, corpo) para POST."""
    t = f'@{projeto}_HostAddress = http://localhost:{PORTA}\n'
    for titulo, caminho, *corpo in pedidos:
        t += f'\n### {titulo}\n' + ('POST' if corpo else 'GET') + f' {{{{{projeto}_HostAddress}}}}{caminho}\n' + (f'Content-Type: {JSON}\n\n{corpo[0]}\n' if corpo else f'Accept: {JSON}\n')
    return t


def corpo(**campos):
    return '{\n' + ',\n'.join(f'    "{k}": {json.dumps(v, ensure_ascii=False)}' for k, v in campos.items()) + '\n}'


# ---------------------------------------------------------------- AT03: a inscrição no campeonato
DADOS_JOGADOR = [('string', 'Nome', 'Required(ErrorMessage = "Escreva o nome do jogador.")'), ('string', 'Time', 'Required(ErrorMessage = "Escreva o time.")'), ('string', 'Posicao', 'Required(ErrorMessage = "Escreva a posição.")')]
sem_regra = lambda dados: [(t, n, '') for t, n, _ in dados]
FICHA_J = 'A ficha de inscrição: só o que a pessoa escreve. Id e gols são com a API'
NOVO_JOGADOR_A = ficha(CAMP, 'NovoJogador', FICHA_J, sem_regra(DADOS_JOGADOR))
NOVO_JOGADOR = ficha(CAMP, 'NovoJogador', FICHA_J, DADOS_JOGADOR)
INSCREVER = post('Inscrever', 'Jogador', 'jogador', 'NovoJogador', 'novo', 'novo.Nome, novo.Time, novo.Posicao, 0', '/api/jogadores', 'jogadores', 'proximoId', 'Id')
AT03A = com_post(c20.AT03, 'jogadores', 'proximoId', 7, INSCREVER, False)
AT03 = com_post(c20.AT03, 'jogadores', 'proximoId', 7, INSCREVER)
NINA = corpo(nome='Nina', time='Roxo', posicao='Ala')
PED03 = [('Inscrever a Nina: 201 e a jogadora', '/api/jogadores', NINA), ('Sem o nome: 400 e a mensagem', '/api/jogadores', corpo(time='Roxo', posicao='Ala')), ('Todos: 200 e a lista, com a Nina', '/api/jogadores')]

# ---------------------------------------------------------------- AT04: abrir uma ordem
DADOS_ORDEM = [('string', 'Equipamento', 'Required(ErrorMessage = "Escreva o equipamento.")'), ('string', 'Problema', 'Required(ErrorMessage = "Escreva o problema.")')]
FICHA_O = 'O que o operador escreve para abrir uma ordem. O resto é com a API'
NOVA_ORDEM_A = ficha(OFI, 'NovaOrdem', FICHA_O, sem_regra(DADOS_ORDEM))
NOVA_ORDEM = ficha(OFI, 'NovaOrdem', FICHA_O, DADOS_ORDEM)
ABRIR = post('Abrir', 'OrdemDeServico', 'ordem', 'NovaOrdem', 'nova', 'nova.Equipamento, nova.Problema, StatusDaOrdem.Aberta, null, null', '/api/ordens', 'ordens', 'proximoNumero', 'Numero')
AT04 = com_post(c20.AT04, 'ordens', 'proximoNumero', 16, ABRIR)
TORNO = corpo(equipamento='TORNO-01', problema='Faz barulho quando liga')
PED04 = [('Abrir uma ordem: 201 e a ordem 16', '/api/ordens', TORNO), ('A ordem nova: 200', '/api/ordens/16'), ('Sem o problema: 400 e a mensagem', '/api/ordens', corpo(equipamento='TORNO-01')), ('Equipamento vazio: 400 e a mensagem', '/api/ordens', corpo(equipamento='', problema='Faz barulho quando liga'))]

# ---------------------------------------------------------------- AT05: a outra dupla tenta enganar
ERRADO = '{\n    "equipamento": "TORNO-01"\n    "problema": "Faz barulho quando liga"\n}'                    # falta a vírgula
ATAQUE = [('1. Uma ordem certa', '/api/ordens', corpo(equipamento='PRENSA-02', problema='Vazamento de óleo no cilindro')), ('2. A ordem que nasceu: troque o 16 pelo número que voltou', '/api/ordens/16'), ('3. Sem o problema', '/api/ordens', corpo(equipamento='PRENSA-02')),
          ('4. O problema só com espaços', '/api/ordens', corpo(equipamento='PRENSA-02', problema='   ')), ('5. Um esperto: escolheu o número e já veio concluída', '/api/ordens', corpo(numero=1, equipamento='PRENSA-02', problema='Trocar a correia', status='Concluida')),
          ('6. Falta uma vírgula', '/api/ordens', ERRADO), ('7. Uma máquina que a oficina não tem', '/api/ordens', corpo(equipamento='PRENSA-99', problema='Não liga'))]

# ---------------------------------------------------------------- AT06: cadastrar uma máquina
DADOS_MAQ = [('string', 'Nome', 'Required(ErrorMessage = "Escreva o nome da máquina.")'), ('string', 'Tipo', 'Required(ErrorMessage = "Escreva o tipo.")'), ('int', 'Ano', 'Range(1950, 2027, ErrorMessage = "O ano vai de 1950 a 2027.")')]
NOVO_EQUIP = ficha(OFI, 'NovoEquipamento', 'O que se escreve para cadastrar uma máquina', DADOS_MAQ)
NOVO_EQUIP_SEM = ficha(OFI, 'NovoEquipamento', 'O que se escreve para cadastrar uma máquina', DADOS_MAQ[:2] + [('int', 'Ano', '')])
CADASTRAR = post('Cadastrar', 'Equipamento', 'equipamento', 'NovoEquipamento', 'novo', 'novo.Nome, novo.Tipo, novo.Ano', '/api/equipamentos', 'equipamentos', 'proximoId', 'Id')
AT06 = com_post(c20.AT06, 'equipamentos', 'proximoId', 7, CADASTRAR)
FRESA = corpo(nome='FRESA-01', tipo='Fresa', ano=2024)
PED06 = [('Cadastrar a fresa: 201 e a máquina 7', '/api/equipamentos', FRESA), ('Sem o ano: 400 e a mensagem', '/api/equipamentos', corpo(nome='FRESA-02', tipo='Fresa')), ('Só as fresas: 200 e uma', '/api/equipamentos?tipo=Fresa')]

# ---------------------------------------------------------------- o exemplo do Material Teórico
DADOS_JOGO = [('string', 'Nome', 'Required(ErrorMessage = "Escreva o nome do jogo.")'), ('string', 'Estilo', 'Required(ErrorMessage = "Escreva o estilo.")')]
NOVO_JOGO = ficha(JOGOS, 'NovoJogo', 'O que a pessoa escreve para guardar um jogo na coleção', DADOS_JOGO)
EXEMPLO = com_post(c20.EXEMPLO, 'jogos', 'proximoId', 4, post('Guardar', 'Jogo', 'jogo', 'NovoJogo', 'novo', 'novo.Nome, novo.Estilo, 0', '/api/jogos', 'jogos', 'proximoId', 'Id'))
DEFESA = corpo(nome='Defesa Total', estilo='Luta')
PEDEX = [('Guardar um jogo: 201 e o jogo', '/api/jogos', DEFESA), ('Sem o estilo: 400 e a mensagem', '/api/jogos', corpo(nome='Defesa Total')), ('Todos: 200 e a lista, com o jogo novo', '/api/jogos')]

# ---------------------------------------------------------------- AT07: apoio
ESCOLHAS = [('1. O número da próxima ficha. Ele não pode voltar ao 7 a cada pedido', '        ', 'private int proximoId = 7;', 'private static int proximoId = 7;'),
            ('2. Este método cria: qual é a etiqueta?', '        ', '[HttpPost]', '[HttpGet]'),
            ('3. O jogador nasce com os dados da ficha, na ordem do construtor: id, nome, time, posição e gols', '            ', 'Jogador jogador = new Jogador(proximoId, novo.Time, novo.Nome, novo.Posicao, 0);', 'Jogador jogador = new Jogador(proximoId, novo.Nome, novo.Time, novo.Posicao, 0);'),
            ('4. A resposta de quem criou', '            ', 'return Created($"/api/jogadores/{jogador.Id}", jogador);', 'return Ok(jogador);')]
CERTAS = '1010'                                             # 1b, 2a, 3b, 4a


def complete(marcas='----'):
    """AT07: em cada item, duas linhas comentadas. marcas diz qual fica sem as barras, em cada um ('-' deixa as duas)."""
    def item(i):
        nome, e, a, b = ESCOLHAS[i]
        return f'{e}// {nome}\n' + ''.join(e + ('' if marcas[i] == str(k) else '//') + li + '\n' for k, li in enumerate((a, b)))
    busca = c20.AT03B[c20.AT03B.index('        [HttpGet("{id}")]'):-len('    }\n}\n')]
    return f'''// AT07 — Complete o POST dos jogadores.
// Em cada item, tire as duas barras (//) de UMA das linhas: a certa. Escolha nos quatro itens antes de executar.
using {APOIO}.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace {APOIO}.Controllers
{{
    [ApiController]
    [Route("api/jogadores")]
    public class JogadoresController : ControllerBase
    {{
{item(0)}
{c20.JOGADORES.replace('private ', 'private static ')}
{item(1)}        public ActionResult<Jogador> Inscrever(NovoJogador novo)
        {{
{item(2)}            jogadores.Add(jogador);
            proximoId++;

{item(3)}        }}

        [HttpGet]
        public List<Jogador> Listar()
        {{
            return jogadores;
        }}

{busca}    }}
}}
'''


# ---------------------------------------------------------------- os papéis do repositório, depois da aula
def rotas():
    t = c20.rotas()
    li = next(x for x in t.splitlines() if '`POST /api/ordens`' in x)
    return t.replace(li, li.replace('201 e a ordem criada; 400 se falta dado | combinada |', '201, a ordem criada e o endereço dela; 400 e a mensagem se falta dado | pronta |'))


def quadro():
    t = c20.quadro()
    li = next(x for x in t.splitlines() if '**POST /api/ordens**' in x) + '\n'
    return t.replace(li, '') + li


CJ, CO, CE = 'Controllers/JogadoresController.cs', 'Controllers/OrdensController.cs', 'Controllers/EquipamentosController.cs'
FJ, FO = 'Modelos/NovoJogador.cs', 'Modelos/NovaOrdem.cs'
partida = {**c20.PROJETOS['at03'][1]}
base = {**partida, CJ: AT03, FJ: NOVO_JOGADOR}
PED_CAMP = [('Os times', '/api/times'), ('O líder', '/api/times/lider'), *c20.PED03]
baseofi = {**c20.baseofi, CO: AT04, FO: NOVA_ORDEM, f'{OFI}.http': http(OFI, *c20.PED04, *PED04), 'ROTAS.md': rotas(), 'QUADRO.md': quadro()}
base07 = lambda m='----': {'Program.cs': PROGRAMA, 'Modelos/Jogador.cs': c20.JOGADOR.replace(CAMP, APOIO), FJ: NOVO_JOGADOR.replace(CAMP, APOIO), CJ: complete(m), f'{APOIO}.http': http(APOIO, *PED03)}
errada = lambda i: ''.join('10'[int(x)] if k == i else x for k, x in enumerate(CERTAS))
PROJETOS = {                                                # pasta em build: (nome do projeto, arquivos)
    'partida': (CAMP, partida), 'partida_ofi': (OFI, c20.baseofi),
    'at03a': (CAMP, {**base, CJ: AT03A, FJ: NOVO_JOGADOR_A}), 'at03b': (CAMP, {**base, FJ: NOVO_JOGADOR_A}), 'at03': (CAMP, {**base, f'{CAMP}.http': http(CAMP, *PED_CAMP, *PED03)}),
    'at04a': (OFI, {**c20.baseofi, CO: AT04, FO: NOVA_ORDEM_A}), 'at04': (OFI, baseofi),
    'at06_sem_range': (OFI, {**baseofi, CE: AT06, 'Modelos/NovoEquipamento.cs': NOVO_EQUIP_SEM}), 'at06': (OFI, {**baseofi, CE: AT06, 'Modelos/NovoEquipamento.cs': NOVO_EQUIP, f'{OFI}.http': http(OFI, *c20.PED06, *PED04, *PED06)}),
    'exemplo': (JOGOS, {'Program.cs': PROGRAMA, 'Modelos/Jogo.cs': c19.JOGO, 'Modelos/NovoJogo.cs': NOVO_JOGO, 'Controllers/JogosController.cs': EXEMPLO, f'{JOGOS}.http': http(JOGOS, *c20.PEDEX, *PEDEX)}),
    'at07': (APOIO, base07()), 'at07_certo': (APOIO, base07(CERTAS)), **{f'at07_errado{i + 1}': (APOIO, base07(errada(i))) for i in range(4)},
}
J = lambda *trocas, **k: {**base, CJ: trocar(AT03, *trocas), **k}
F = lambda *trocas, de=NOVO_JOGADOR: {**base, FJ: trocar(de, *trocas)}
O = lambda *trocas, **k: {**baseofi, CO: trocar(AT04, *trocas), **k}
RECEBE = (('Inscrever(NovoJogador novo)', 'Inscrever(Jogador jogador)'), ('            Jogador jogador = new Jogador(proximoId, novo.Nome, novo.Time, novo.Posicao, 0);\n', ''))
ERROS = {                                                   # o que muda no projeto, e o que o .NET responde de verdade
    'so_a_lista_static': J(('private static int', 'private int')), 'so_o_numero_static': J(('private static List', 'private List')), 'sem_add': J(('            jogadores.Add(jogador);\n', '')), 'sem_mais_mais': J(('            proximoId++;\n', '')),
    'nome_e_time_trocados': J(('novo.Nome, novo.Time', 'novo.Time, novo.Nome')), 'sem_cifrao': J(('$"/api', '"/api')), 'ok_no_lugar': J(('return Created($"/api/jogadores/{jogador.Id}", jogador);', 'return Ok(jogador);')),
    'httpget_no_lugar': J(('[HttpPost]', '[HttpGet]')), 'sem_etiqueta': J(('        [HttpPost]\n', '')), 'recebe_jogador': J(*RECEBE), 'devolve_jogador': J(('ActionResult<Jogador> Inscrever', 'Jogador Inscrever')),
    'gols_da_ficha': J(('novo.Posicao, 0', 'novo.Posicao, novo.Gols')), 'falta_um_dado': J(('novo.Posicao, 0', 'novo.Posicao')), 'sem_apicontroller': J(('    [ApiController]\n', '')), 'add_na_ficha': J(('jogadores.Add(jogador)', 'jogadores.Add(novo)')),
    'numero_pelo_count': J(('new Jogador(proximoId', 'new Jogador(jogadores.Count + 1')), 'created_at_action': J(('return Created($"/api/jogadores/{jogador.Id}", jogador);', 'return CreatedAtAction(nameof(Buscar), new { id = jogador.Id }, jogador);')), 'required_sem_mensagem': F(('(ErrorMessage = "Escreva o nome do jogador.")', '')), 'falta_um_colchete_do_ponto': F(('[Required(ErrorMessage = "Escreva o time.")]', '[Required(ErrorMessage = "Escreva o time.")];')), 'post_com_id': J(('[HttpPost]', '[HttpPost("{id}")]')),
    'ficha_private_set': F(('get; set;', 'get; private set;')), 'ficha_sem_using': F(('using System.ComponentModel.DataAnnotations;\n\n', '')), 'ficha_sem_aspas_vazias': F((' = "";', '')), 'ficha_com_interrogacao': F(('string ', 'string? '), de=NOVO_JOGADOR_A),
    'ficha_sem_acento_no_nome': F(('string Posicao', 'string Posição')), 'regra_no_jogador': {**base, FJ: NOVO_JOGADOR_A, 'Modelos/Jogador.cs': trocar(c20.JOGADOR, ('namespace', 'using System.ComponentModel.DataAnnotations;\n\nnamespace'), ('        public string Nome', '        [Required(ErrorMessage = "Escreva o nome do jogador.")]\n        public string Nome'))},
}
ERROS_OFI = {'numero_pelo_count': O(('new OrdemDeServico(proximoNumero', 'new OrdemDeServico(ordens.Count + 1')), 'status_string': O(('StatusDaOrdem.Aberta, null', '"Aberta", null')), 'sem_os_null': O(('StatusDaOrdem.Aberta, null, null', 'StatusDaOrdem.Aberta')), 'ordem_recebe_o_status': {**O(('nova.Problema, StatusDaOrdem.Aberta', 'nova.Problema, nova.Status')), FO: trocar(NOVA_ORDEM, ('Problema { get; set; } = "";\n', 'Problema { get; set; } = "";\n\n        public StatusDaOrdem Status { get; set; }\n'))}}

P = lambda nome, texto, tipo=JSON, rota='/api/jogadores': ('POST', rota, texto, tipo, nome)
G = lambda rota='/api/jogadores': ('GET', rota)
CURTOS = [P('nina', NINA), P('nina de novo', NINA), G(), G('/api/jogadores/7'), P('sem nome', corpo(time='Roxo', posicao='Ala')), P('nome vazio', corpo(nome='', time='Roxo', posicao='Ala'))]
LONGOS = [P('nina', NINA), G(), P('nina de novo', NINA), G('/api/jogadores/7'), G('/api/jogadores/8'), G('/api/jogadores?time=Roxo'), P('sem nome', corpo(time='Roxo', posicao='Ala')), P('nome vazio', corpo(nome='', time='Roxo', posicao='Ala')), P('nome com espaços', corpo(nome='   ', time='Roxo', posicao='Ala')),
          P('chaves vazias', '{}'), P('esperta', corpo(id=1, nome='Rita', time='Azul', posicao='Ala', gols=50)), P('NOME maiúsculo', corpo(Nome='Davi', TIME='Azul', posicao='Gol')), P('posição com acento', corpo(nome='Davi', time='Azul', posição='Gol')), P('nome é número', '{\n    "nome": 10,\n    "time": "Azul",\n    "posicao": "Ala"\n}'),
          P('nome null', '{\n    "nome": null,\n    "time": "Azul",\n    "posicao": "Ala"\n}'), P('sem vírgula', '{\n    "nome": "Nina"\n    "time": "Roxo",\n    "posicao": "Ala"\n}'), P('sem aspas', '{\n    "nome": Nina,\n    "time": "Roxo",\n    "posicao": "Ala"\n}'), P('vírgula sobrando', '{\n    "nome": "Nina",\n    "time": "Roxo",\n    "posicao": "Ala",\n}'),
          P('sem corpo', ''), P('texto', NINA, 'text/plain'), P('sem content-type', NINA, ''), P('lista', f'[{NINA}]'), P('com o 7 no endereço', NINA, rota='/api/jogadores/7'), P('endereço errado', NINA, rota='/api/jogador'), G()]
R = '/api/ordens'
DAS_ORDENS = [G(R), P('torno', TORNO, rota=R), G(R), G(f'{R}/16'), G(f'{R}?status=Aberta'), P('sem problema', corpo(equipamento='TORNO-01'), rota=R), P('equipamento vazio', corpo(equipamento='', problema='Faz barulho quando liga'), rota=R), P('chaves vazias', '{}', rota=R), P('torno de novo', TORNO, rota=R), P('texto', TORNO, 'text/plain', R)]
DO_ATAQUE = [P(t[:1], x[0], rota=c) if x else G(c) for t, c, *x in ATAQUE] + [G(R)]
E = '/api/equipamentos'
DAS_MAQ = [P('fresa', FRESA, rota=E), P('sem ano', corpo(nome='FRESA-02', tipo='Fresa'), rota=E), P('ano 20224', corpo(nome='FRESA-02', tipo='Fresa', ano=20224), rota=E), P('ano com aspas', corpo(nome='FRESA-02', tipo='Fresa', ano='2024'), rota=E), G(f'{E}/7'), G(f'{E}?tipo=Fresa'), G(E)]
BALCAO = [('1', 'Nina', NINA), ('2', 'Otto', corpo(nome='Otto', time='Azul', posicao='Gol')), ('3', 'sem o time', corpo(nome='Pedro', posicao='Fixo')), ('4', 'nome vazio', corpo(nome='', time='Verde', posicao='Ala')), ('5', 'a esperta', corpo(id=1, nome='Rita', time='Laranja', posicao='Ala', gols=50)),
          ('6', 'texto', 'Oi! Quero jogar. Sou a Sara, do Roxo, e jogo no gol.', 'text/plain'), ('7', 'falta a vírgula', '{\n    "nome": "Davi"\n    "time": "Verde",\n    "posicao": "Fixo"\n}'), ('8', 'Nina de novo', NINA)]          # os cartões da AT02, na ordem
PEDIDOS = {'partida': [G(), P('nina', NINA)], 'partida_ofi': [G(R), P('torno', TORNO, rota=R)], 'at03a': LONGOS[:8], 'at03b': LONGOS, 'at03': LONGOS, 'at04a': DAS_ORDENS, 'at04': DAS_ORDENS, 'at06': DAS_MAQ, 'at06_sem_range': DAS_MAQ,
           'exemplo': [P('jogo', DEFESA, rota='/api/jogos'), P('sem estilo', corpo(nome='Defesa Total'), rota='/api/jogos'), G('/api/jogos'), G('/api/jogos/4')]}
EXTRAS = {k: LONGOS for k in ('recebe_jogador', 'ficha_com_interrogacao', 'sem_apicontroller', 'regra_no_jogador')} | {'post_com_id': CURTOS + [P('com o 7 no endereço', NINA, rota='/api/jogadores/7')]}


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
        pedidos = PEDIDOS.get(chave) or EXTRAS.get(chave.split('_', 1)[-1]) or (DAS_ORDENS if chave.startswith('errofi') else CURTOS)
        if chave in PROJETOS and chave != 'at07':
            assert not res[chave]['avisos_erros'], (chave, res[chave])
        try:
            with Ligado(chave, nome) as s:
                res[chave]['respostas'] = [s.pedir(*p) for p in pedidos]
                res[chave]['janela'] = s.tela().replace('Aula17', 'Aula21')
            if chave == 'at03':                             # os cartões da AT02, na ordem, na API de verdade
                with Ligado(chave, nome) as s:
                    res['at02'] = {'build_ok': True, 'avisos_erros': [], 'respostas': [s.pedir(*P(n, t, *tipo)) for n, _, t, *tipo in BALCAO] + [s.pedir(*G())], 'janela': ''}
            if chave == 'at04':                             # o ataque da AT05 e, depois, o que sobra quando a API desliga
                with Ligado(chave, nome) as s:
                    res['at05'] = {'build_ok': True, 'avisos_erros': [], 'respostas': [s.pedir(*p) for p in DO_ATAQUE], 'janela': ''}
                with Ligado(chave, nome) as s:
                    res['religou'] = {'build_ok': True, 'avisos_erros': [], 'respostas': [s.pedir(*G(R))], 'janela': ''}
        except RuntimeError as e:
            res[chave]['nao_ligou'] = str(e)
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / 'respostas.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    c19.juntar()
    for chave in [*todos, *(('at02',) if 'at03' in todos else ()), *(('at05', 'religou') if 'at04' in todos else ())]:
        r = res[chave]
        print(f'\n== {chave}', '' if r['build_ok'] else 'NÃO COMPILA', *r['avisos_erros'], sep='\n   ')
        if 'nao_ligou' in r:
            print('   NÃO LIGOU', r['nao_ligou'][:900])
        for x in r.get('respostas', []):
            c = x['corpo']
            if '"errors"' in c:
                c = json.dumps(json.loads(c)['errors'], ensure_ascii=False)
            print(f"   {x['pedido']:46} {x['codigo']} {x['etiquetas'].get('Location', ''):20} {c[:60] + ' ... ' + c[-150:] if len(c) > 230 else c!r}")
    assert all(res[k]['build_ok'] and 'nao_ligou' not in res[k] for k in PROJETOS if k != 'at07' and k in res), 'um projeto da aula falhou'
    print(f'\ntotal {time.time() - t0:.0f} s')


def laboratorio():
    """O roteiro da AT04. Quem foi a Pessoa 2 na Aula 20 (Ana) digita primeiro; depois vem a outra; no fim, as duas enviam ao mesmo tempo. O GitHub é um repositório nesta pasta."""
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
    rodar('git', 'init', '--bare', '-b', 'main', 'api-da-oficina.git', pasta=lab, **amb)
    for x in [('git', 'init', '-b', 'main'), ('dotnet', 'new', 'gitignore'), ('git', 'config', 'user.name', 'Ana Souza'), ('git', 'config', 'user.email', 'ana.souza@example.com'), ('git', 'add', '.'),
              ('git', 'commit', '-m', 'O projeto no fim da Aula 20'), ('git', 'remote', 'add', 'origin', str(lab / 'api-da-oficina.git')), ('git', 'push', '-u', 'origin', 'main')]:
        cod, s = rodar(*x, pasta=ana, **amb)
        assert cod == 0, (x, s)
    assert rodar('git', 'clone', str(lab / 'api-da-oficina.git'), pasta=lab / 'rui', **amb)[0] == 0
    rodar('git', 'config', 'user.name', 'Rui Lima', pasta=rui), rodar('git', 'config', 'user.email', 'rui.lima@example.com', pasta=rui)

    git('1 parte A', ana, ('git', 'pull'))
    escrever(ana, {CO: AT04, FO: NOVA_ORDEM_A})
    res['1 parte A: dotnet build'] = rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=ana)
    git('1 parte A', ana, ('git', 'add', '.'), ('git', 'status', '--short'), ('git', 'commit', '-m', 'POST /api/ordens: abrir uma ordem'), ('git', 'push'))
    git('2 parte B', rui, ('git', 'pull'))
    escrever(rui, {FO: NOVA_ORDEM})
    res['2 parte B: dotnet build'] = rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=rui)
    git('2 parte B', rui, ('git', 'add', '.'), ('git', 'commit', '-m', 'Recusar ordem sem equipamento ou sem problema'), ('git', 'push'))
    git('1 parte C', ana, ('git', 'pull'))
    escrever(ana, {f'{OFI}.http': baseofi[f'{OFI}.http']})
    escrever(rui, {n: baseofi[n] for n in ('ROTAS.md', 'QUADRO.md')})
    git('1 parte C', ana, ('git', 'add', '.'), ('git', 'commit', '-m', 'Pedidos do POST: certo e errados'), ('git', 'push'))
    git('2 parte C', rui, ('git', 'add', '.'), ('git', 'commit', '-m', 'Rotas e quadro da Aula 21'), ('git', 'push'), ('git', 'pull', '--no-edit'))
    res['2 parte C: git push de novo'] = rodar('git', 'push', pasta=rui, **amb_pull)
    res['1 parte D: git pull'] = rodar('git', 'pull', pasta=ana, **amb_pull)
    git('1 parte D', ana, ('git', 'log', '--oneline'), ('git', 'shortlog', '-sn', 'HEAD'), ('git', 'status'))
    s = Ligado('x', OFI)
    s.pasta = ana
    rodar('dotnet', 'build', '-nologo', '-v', 'q', pasta=ana)
    with s:
        res['no fim: os quatro pedidos'] = [0, '\n'.join(f"{r['pedido']} {r['codigo']}" for r in (s.pedir('POST' if x else 'GET', c, *x) for _, c, *x in PED04))]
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
    escrever(ALUNO / 'AT05_Testes', {'TesteDaOutraDupla.http': http(OFI, *ATAQUE)})
    for chave, nome in (('at03', f'AT03_{CAMP}'), ('at04', f'AT04_{OFI}'), ('at06', f'AT06_{OFI}_com_cadastro'), ('at07_certo', f'{APOIO}_resolvido')):
        copiar(chave, GAB / nome)
    copiar('partida_ofi', DOC / 'Plano_B' / f'{OFI}_da_Aula20')
    copiar('at04a', DOC / 'Plano_B' / f'{OFI}_depois_da_Parte_A')
    print('gerado em', AULA)


if __name__ == '__main__':
    laboratorio() if 'laboratorio' in sys.argv else gerar() if 'gerar' in sys.argv else testar()
