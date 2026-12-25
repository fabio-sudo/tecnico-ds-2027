# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 1 de Programação Back-End (classes e objetos: dos vetores soltos à ficha) e testa tudo.

Sequência: o elenco em três vetores (diagnóstico de Lógica), as cartas soltas e as fichas (dinâmica), a ficha do jogador
escrita com o docente, os personagens do jogo num vetor de fichas e, na oficina, a classe Maquina com três objetos.

Regras únicas da aula: a classe é o modelo da ficha e fica no fim do Program.cs; new cria uma ficha nova; o ponto escolhe
o campo; cada dado mora na ficha do dono. Sem métodos próprios (chegam a Lógica na LOG-A014, depois desta aula), sem
propriedades (BE-A003) e sem namespace (BE-A004). Os atributos são campos públicos, de propósito: a Aula 3 protege.

Uso: python codigo_be_a001.py                    gera os arquivos
     python codigo_be_a001.py testar NOME...     refaz só os programas indicados
     python codigo_be_a001.py testar             compila e executa tudo em build/be_a001 e refaz o roteiro do Git
"""
import ctypes
import json
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a009 as c9
from codigo_a008 import troca
from estilo import RAIZ

UC = RAIZ / '04_Unidades_Curriculares_AULAS' / '07_Programacao_Backend'
AULA = UC / 'Aula_001'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'be_a001'

# ---------------------------------------------------------------- dados fictícios
# O elenco é o mesmo do arquivo elenco.csv da Aula 13 de Lógica.
ELENCO = [('Ana', 10, 7), ('Bia', 4, 3), ('Caio', 8, 5), ('Duda', 11, 9)]
PERSONAGENS = [('Lia', 5, 80), ('Theo', 12, 60), ('Kai', 9, 100)]
# As placas das máquinas (o certo). Na planilha, alguém ordenou só a coluna do limite, do menor para o maior.
PLACAS = [('PRENSA-02', 80, 2015, 'Operando'), ('PRENSA-05', 95, 2019, 'Em manutenção'), ('PRENSA-08', 70, 2012, 'Operando')]
LIMITES_PLANILHA = sorted(p[1] for p in PLACAS)
ORDENS = [(101, 'PRENSA-02', 'Trocar o sensor de temperatura', 'Concluída', 'Carla Dias'),
          (102, 'PRENSA-05', 'Trocar a correia do motor', 'Concluída', ''),
          (103, 'PRENSA-08', 'Lubrificar as guias', 'Aberta', '')]


def vetor(tipo, nome, valores):
    itens = ', '.join(f'"{v}"' if isinstance(v, str) else str(v) for v in valores)
    return f'{tipo}[] {nome} = {{ {itens} }};\n'


# ---------------------------------------------------------------- AT01 — o elenco em três vetores
ELENCO_VETORES = '// AT01 - O elenco do time em três vetores\n\n' + vetor('string', 'nomes', [e[0] for e in ELENCO]) + \
    vetor('int', 'camisas', [e[1] for e in ELENCO]) + vetor('int', 'gols', [e[2] for e in ELENCO]) + """int total = 0;   // acumulador

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{camisas[i]} - {nomes[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
"""
_LINHA_AT01 = '    Console.WriteLine($"{camisas[i]} - {nomes[i]}: {gols[i]} gols");\n'
ELENCO_5_GOLS = troca(ELENCO_VETORES, (_LINHA_AT01, '\n    if (gols[i] >= 5)\n    {\n    ' + _LINHA_AT01 + '    }\n\n'),
                      ('{\n\n    if', '{\n    if'))
ELENCO_EVA_SO_NOME = troca(ELENCO_VETORES, ('"Duda" }', '"Duda", "Eva" }'))
ELENCO_EVA = troca(ELENCO_EVA_SO_NOME, ('8, 11 }', '8, 11, 7 }'), ('5, 9 }', '5, 9, 12 }'))
SO_OS_GOLS = troca(ELENCO_VETORES, ('// AT01 - O elenco do time em três vetores', '// Exemplo: alguém organizou só os gols, do maior para o menor'),
                   ('{ 7, 3, 5, 9 }', '{ 9, 7, 5, 3 }'))

# ---------------------------------------------------------------- a classe Jogador
JOGADOR = """class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
"""


def ficha(classe, variavel, campos):
    """O objeto criado e preenchido, uma linha por campo."""
    return f'{classe} {variavel} = new {classe}();\n' + ''.join(
        f'{variavel}.{c} = ' + (f'"{v}"' if isinstance(v, str) else str(v)) + ';\n' for c, v in campos)


def jogador(e):
    return ficha('Jogador', e[0].lower(), [('Nome', e[0]), ('Camisa', e[1]), ('Gols', e[2])])


MOSTRA = 'Console.WriteLine($"{%s.Camisa} - {%s.Nome}: {%s.Gols} gols");\n'
mostra = lambda v: MOSTRA % (v, v, v)
UMA_FICHA = '// Exemplo resolvido: a ficha de uma jogadora\n\n' + jogador(ELENCO[0]) + '\n' + mostra('ana') + '\n' + JOGADOR
DUAS_FICHAS = ('// Exemplo resolvido: duas fichas do mesmo modelo\n\n' + jogador(ELENCO[0]) + '\n' + jogador(ELENCO[1]) +
               '\nana.Gols = ana.Gols + 1;   // a Ana fez mais um gol\n\n' + mostra('ana') + mostra('bia') + '\n' + JOGADOR)
_CONFERE = 'Console.WriteLine($"Nome: [{novo.Nome}] Camisa: {novo.Camisa} Gols: {novo.Gols}");\n'
FICHA_EM_BRANCO = ('// Exemplo resolvido: o que há numa ficha nova, antes e depois de preencher\n\nJogador novo = new Jogador();\n' + _CONFERE +
                   '\nnovo.Nome = "Caio";\nnovo.Camisa = 8;\nnovo.Gols = 5;\n' + _CONFERE + '\n' + JOGADOR)
_TODOS = '\n'.join(jogador(e) for e in ELENCO)
_VETOR_TIME = '\nJogador[] time = { ana, bia, caio, duda };   // um vetor só: de fichas\n'
_LACO_TIME = """
for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine($"{time[i].Camisa} - {time[i].Nome}: {time[i].Gols} gols");
}
"""
TIME = '// Exemplo resolvido: um vetor de fichas\n\n' + _TODOS + _VETOR_TIME + _LACO_TIME + '\n' + JOGADOR

LUGAR_VAZIO = ('// Exemplo: o vetor tem três lugares, mas só duas fichas. O programa para no meio, de propósito.\n\n' + jogador(ELENCO[0]) + '\n' + jogador(ELENCO[1]) +
               '\nJogador[] time = new Jogador[3];   // três lugares, todos vazios\ntime[0] = ana;\ntime[1] = bia;\n' + _LACO_TIME + '\n' + JOGADOR)

# ---------------------------------------------------------------- AT03 — a ficha do jogador, escrita do zero
_AT03 = '// AT03 - A ficha do jogador (prática guiada)\n\n'
AT03_P1 = _AT03 + JOGADOR
AT03_P2 = _AT03 + jogador(ELENCO[0]) + '\n' + mostra('ana') + '\n' + JOGADOR
AT03_P3 = _AT03 + jogador(ELENCO[0]) + '\n' + jogador(ELENCO[1]) + '\n' + mostra('ana') + mostra('bia') + '\n' + JOGADOR
AT03_P4 = troca(AT03_P3, ('bia.Gols = 3;\n', 'bia.Gols = 3;\n\nana.Gols = ana.Gols + 1;   // gol da Ana\n'))
_CAIO = '\nJogador caio = new Jogador();\n' + mostra('caio')
AT03_P5 = troca(AT03_P4, (mostra('bia'), mostra('bia') + _CAIO))
AT03 = troca(AT03_P4, ('    public int Gols;\n', '    public int Gols;\n    public string Posicao = "";\n'),
             ('ana.Gols = 7;\n', 'ana.Gols = 7;\nana.Posicao = "atacante";\n'), ('bia.Gols = 3;\n', 'bia.Gols = 3;\nbia.Posicao = "goleira";\n'),
             (mostra('ana'), mostra('ana').replace(' gols"', ' gols, {ana.Posicao}"')), (mostra('bia'), mostra('bia').replace(' gols"', ' gols, {bia.Posicao}"')))

# ---------------------------------------------------------------- AT04 — os personagens do jogo
AT04 = '// AT04 - Os personagens do jogo (prática guiada)\n// Alguém organizou só os níveis, do maior para o menor.\n\n' + \
    vetor('string', 'nomes', [p[0] for p in PERSONAGENS]) + vetor('int', 'niveis', sorted((p[1] for p in PERSONAGENS), reverse=True)) + \
    vetor('int', 'vidas', [p[2] for p in PERSONAGENS]) + """
Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i]}: nível {niveis[i]}, vida {vidas[i]}");
}
"""
PERSONAGEM = 'class Personagem\n{\n    public string Nome = "";\n    public int Nivel;\n    public int Vida;\n}\n'
_GRUPO = '\n'.join(ficha('Personagem', p[0].lower(), [('Nome', p[0]), ('Nivel', p[1]), ('Vida', p[2])]) for p in PERSONAGENS)
AT04_B = '// AT04 - Os personagens do jogo (prática guiada)\n// Cada personagem é uma ficha.\n\n' + _GRUPO + """
Personagem[] grupo = { lia, theo, kai };

Console.WriteLine("GRUPO DA MISSÃO");

for (int i = 0; i < grupo.Length; i++)
{
    Console.WriteLine($"{grupo[i].Nome}: nível {grupo[i].Nivel}, vida {grupo[i].Vida}");
}

""" + PERSONAGEM
AT04_C = troca(AT04_B, ('Personagem[] grupo = { lia, theo, kai };\n', 'Personagem[] grupo = { lia, theo, kai };\nint prontos = 0;   // contador\n'),
               ('vida {grupo[i].Vida}");\n}\n', 'vida {grupo[i].Vida}");\n\n    if (grupo[i].Nivel >= 9)\n    {\n        prontos = prontos + 1;\n    }\n}\n\n'
                'Console.WriteLine($"Prontos para a missão: {prontos}");\n'))

# ---------------------------------------------------------------- demonstração: trocar de lugar
_CAB_DEMO = '// Demonstração: trocar de lugar\n\n'
_MOSTRA_FILA = """
for (int i = 0; i < fila.Length; i++)
{
    Console.WriteLine($"{i}: {fila[i].Nome}, {fila[i].Gols} gols");
}
"""
DEMO = _CAB_DEMO + jogador(ELENCO[0]) + '\n' + jogador(ELENCO[3]) + '\nJogador[] fila = { ana, duda };\n' + _MOSTRA_FILA + '\n' + JOGADOR
DEMO_PRONTA = troca(DEMO, ('Jogador[] fila = { ana, duda };\n', 'Jogador[] fila = { ana, duda };\n\n// quem tem mais gols vai para a frente: a ficha vai inteira\n'
                           'Jogador guardada = fila[0];\nfila[0] = fila[1];\nfila[1] = guardada;\n'))

# ---------------------------------------------------------------- AT05 — o cadastro da oficina
OFICINA_ANTIGA = """// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)
// O programa antigo: um vetor para cada coluna da planilha.

""" + vetor('string', 'nomes', [p[0] for p in PLACAS]) + vetor('int', 'limites', LIMITES_PLANILHA).replace(';\n', ';   // em °C, copiados da planilha\n') + \
    vetor('string', 'status', [p[3] for p in PLACAS]) + """
Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite   Status");

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i],-10}{limites[i],6} °C   {status[i]}");
}
"""
MAQUINA = 'class Maquina\n{\n    public string Nome = "";\n    public int LimiteDeTemperatura;   // em °C\n    public string Status = "";\n}\n'


def maquina(p, ano=False):
    campos = [('Nome', p[0]), ('LimiteDeTemperatura', p[1]), ('Status', p[3])] + ([('Ano', p[2])] if ano else [])
    return ficha('Maquina', p[0].replace('PRENSA-', 'prensa'), campos)


_CAB5 = '// SA1 - Cadastro da oficina (Metalúrgica Horizonte, empresa fictícia)\n// Aula 1: cada máquina é um objeto. Os limites vieram das placas.\n\n'
PARTE_C = _CAB5 + '\n'.join(maquina(p) for p in PLACAS) + '\n' + ''.join(
    f'Console.WriteLine({v}.LimiteDeTemperatura);\n' for v in ('prensa02', 'prensa05', 'prensa08')) + '\n' + MAQUINA
PARTE_D = _CAB5 + '\n'.join(maquina(p) for p in PLACAS) + """
Maquina[] maquinas = { prensa02, prensa05, prensa08 };

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite   Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C   {maquinas[i].Status}");
}

""" + MAQUINA
OFICINA = _CAB5 + '\n'.join(maquina(p, True) for p in PLACAS) + """
Maquina[] maquinas = { prensa02, prensa05, prensa08 };
int emManutencao = 0;   // contador

Console.WriteLine("CADASTRO DA OFICINA");
Console.WriteLine("Máquina      Limite    Ano   Status");

for (int i = 0; i < maquinas.Length; i++)
{
    Console.WriteLine($"{maquinas[i].Nome,-10}{maquinas[i].LimiteDeTemperatura,6} °C{maquinas[i].Ano,7}   {maquinas[i].Status}");

    if (maquinas[i].Status == "Em manutenção")
    {
        emManutencao = emManutencao + 1;
    }
}

Console.WriteLine($"Em manutenção: {emManutencao}");

""" + troca(MAQUINA, ('    public string Status = "";\n', '    public string Status = "";\n    public int Ano;\n'))
_AUTORA = ('// Aula 1: cada máquina', '// Autora: Ana Souza\n// Aula 1: cada máquina')
OFICINA_COM_NOME = troca(OFICINA, _AUTORA)

# ---------------------------------------------------------------- AT06 — duas variáveis, uma ficha só
AT06 = '// AT06 - Duas variáveis, uma ficha só (complementar)\n\n' + ficha('Jogador', 'ana', [('Nome', 'Ana'), ('Gols', 7)]) + """
Jogador reserva = ana;      // a ideia era fazer uma cópia
reserva.Nome = "Eva";
reserva.Gols = 0;

Console.WriteLine($"{ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{reserva.Nome}: {reserva.Gols} gols");

class Jogador
{
    public string Nome = "";
    public int Gols;
}
"""
AT06_PRONTA = troca(AT06, ('Jogador reserva = ana;      // a ideia era fazer uma cópia\n', 'Jogador reserva = new Jogador();   // agora são duas fichas\n'))
AT06_NUMEROS = """// AT06 - A mesma experiência com números

int a = 7;
int b = a;
b = 0;

Console.WriteLine($"a: {a}");
Console.WriteLine($"b: {b}");
"""

# ---------------------------------------------------------------- o que será gerado
PROGRAMAS = {
    ALUNO / 'AT01_ElencoDoTime': ELENCO_VETORES,
    ALUNO / 'Exemplo_SoOsGolsMudaram': SO_OS_GOLS,
    ALUNO / 'Exemplo_UmaFicha': UMA_FICHA,
    ALUNO / 'Exemplo_DuasFichas': DUAS_FICHAS,
    ALUNO / 'Exemplo_FichaEmBranco': FICHA_EM_BRANCO,
    ALUNO / 'Exemplo_TimeDeFichas': TIME,
    ALUNO / 'Exemplo_LugarVazio': LUGAR_VAZIO,
    ALUNO / 'AT04_PersonagensDoJogo': AT04,
    ALUNO / 'AT06_DuasVariaveis': AT06,
    ALUNO / 'SA1_CadastroDaOficina': OFICINA_ANTIGA,
    DOC / 'Demonstracao_TrocaDeLugar': DEMO,
    GAB / 'Demonstracao_TrocaDeLugar_pronta': DEMO_PRONTA,
    GAB / 'AT03_FichaDoJogador_solucao': AT03,
    GAB / 'AT04_PersonagensDoJogo_solucao': AT04_C,
    GAB / 'AT06_DuasVariaveis_solucao': AT06_PRONTA,
    GAB / 'SA1_CadastroDaOficina_aula01': OFICINA,
}
# Passos das atividades e versões com erro: só testadas, para o gabarito e a tabela de erros comuns.
VARIANTES = {
    'AT01_so_5_gols_ou_mais': ELENCO_5_GOLS, 'AT01_eva_completa': ELENCO_EVA, 'AT01_eva_so_no_nome': ELENCO_EVA_SO_NOME,
    'AT03_passo1': AT03_P1, 'AT03_passo2': AT03_P2, 'AT03_passo3': AT03_P3, 'AT03_passo4': AT03_P4, 'AT03_passo5': AT03_P5,
    'AT04_parteB': AT04_B, 'AT05_parteC': PARTE_C, 'AT05_parteD': PARTE_D, 'AT06_numeros': AT06_NUMEROS,
    'AT05_ano_sem_preencher': troca(OFICINA, ('prensa08.Ano = 2012;\n', '')),
    'ERRO_classe_no_comeco': _AT03 + JOGADOR + '\n' + jogador(ELENCO[0]) + '\n' + mostra('ana'),
    'ERRO_sem_public': troca(AT03_P2, ('    public string Nome', '    string Nome')),
    'ERRO_sem_new': troca(AT03_P2, ('Jogador ana = new Jogador();', 'Jogador ana;')),
    'ERRO_new_sem_parenteses': troca(AT03_P2, ('new Jogador();', 'new Jogador;')),
    'ERRO_na_classe_e_nao_no_objeto': troca(AT03_P2, ('ana.Nome = "Ana";', 'Jogador.Nome = "Ana";')),
    'ERRO_atributo_minusculo': troca(AT03_P2, ('ana.Nome = "Ana";', 'ana.nome = "Ana";')),
    'ERRO_classe_minuscula': troca(AT03_P2, ('Jogador ana = new Jogador();', 'jogador ana = new jogador();')),
    'ERRO_aspas_no_numero': troca(AT03_P2, ('ana.Gols = 7;', 'ana.Gols = "7";')),
    'ERRO_sem_ponto_e_virgula_no_atributo': troca(AT03_P2, ('    public int Camisa;\n', '    public int Camisa\n')),
    'ERRO_sem_chave_no_fim': AT03_P2.rstrip()[:-1],
    'ERRO_mesmo_nome_de_variavel': troca(AT03_P3, ('Jogador bia = new Jogador();\nbia.Nome', 'Jogador ana = new Jogador();\nana.Nome')).replace('bia.', 'ana.'),
    'ERRO_classe_duas_vezes': AT03_P2 + '\n' + JOGADOR,
    'ERRO_atributo_novo_so_no_uso': troca(AT03_P2, ('ana.Gols = 7;\n', 'ana.Gols = 7;\nana.Posicao = "atacante";\n')),
    'ERRO_vetor_de_nomes': troca(TIME, ('{ ana, bia, caio, duda }', '{ "Ana", "Bia", "Caio", "Duda" }')),
    'ERRO_vetor_sem_o_atributo': troca(TIME, ('{time[i].Nome}', '{time[i]}')),
    'ERRO_mostra_a_ficha': troca(AT03_P2, (mostra('ana'), 'Console.WriteLine(ana);\n')),
    'ERRO_nome_sem_valor_inicial': troca(AT03_P2, ('public string Nome = "";', 'public string Nome;')),
    'ERRO_bia_recebe_a_ficha_da_ana': troca(AT03_P3, ('Jogador bia = new Jogador();', 'Jogador bia = ana;')),
    'ERRO_oficina_com_os_limites_da_planilha': troca(PARTE_D, ('LimiteDeTemperatura = 80;', 'LimiteDeTemperatura = 70;'),
                                                    ('LimiteDeTemperatura = 95;', 'LimiteDeTemperatura = 80;'), ('prensa08.LimiteDeTemperatura = 70;', 'prensa08.LimiteDeTemperatura = 95;')),
    'ERRO_manutencao_sem_acento': troca(OFICINA, ('Status == "Em manutenção"', 'Status == "Em manutencao"')),
    'ERRO_limite_no_lugar_do_ano': troca(OFICINA, ('{maquinas[i].Ano,7}', '{maquinas[i].LimiteDeTemperatura,7}')),
    'ERRO_troca_sem_guardar': troca(DEMO_PRONTA, ('Jogador guardada = fila[0];\n', ''), ('fila[1] = guardada;', 'fila[1] = fila[0];')),
    'ERRO_vetor_antigo_ainda_usado': troca(OFICINA, ('maquinas.Length', 'nomes.Length')),
    'ERRO_projeto_dentro_de_outro': UMA_FICHA,
}
DENTRO = {'ERRO_projeto_dentro_de_outro': ('Exemplo_DuasFichas', DUAS_FICHAS)}    # um projeto copiado para dentro da pasta de outro
SOLUCAO = 'SA1_CadastroDaOficina'
_MT = AULA / 'Material_Teorico.md'
if _MT.exists():    # o programa das perguntas finais do Material Teórico (seção 18), lido do próprio texto
    VARIANTES['MT18_musicas'] = _MT.read_text(encoding='utf-8').split('## 18.')[1].split('```csharp\n')[1].split('```')[0]
MSG_1 = 'Programa antigo da oficina: um vetor para cada coluna'
MSG_2 = 'Cadastro com a classe Maquina e três objetos'


def escrever(pasta, codigo):
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / f'{pasta.name}.csproj').write_text(c5.CSPROJ, encoding='utf-8')
    (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        escrever(pasta, codigo)
        print('projeto:', pasta.relative_to(AULA))


def um_programa(item):
    nome, codigo = item
    destino = BUILD / 'programas' / nome
    escrever(destino, codigo)
    if nome in DENTRO:
        escrever(destino / DENTRO[nome][0], DENTRO[nome][1])
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    avisos = sorted({re.sub(r'^.*Program\.cs', 'Program.cs', l).split(' [C:')[0].strip() for l in b.stdout.splitlines()
                     if ': warning ' in l or ': error ' in l})
    res = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
    if res['build_ok']:
        saida = destino / 'bin' / 'Debug' / 'net10.0'
        pagina = f'cp{ctypes.windll.kernel32.GetOEMCP()}'
        r = subprocess.run([str(saida / f'{nome}.exe')], cwd=saida, capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        erro = [l.replace(str(saida), '...') for l in r.stderr.decode(pagina).strip().splitlines()]
        res['execucoes'].append({'caso': 'nada digitado', 'codigo_saida': r.returncode, 'tela': r.stdout.decode(pagina).replace('\r\n', '\n'),
                                 'erro': erro[:2], 'linha_do_erro': next((l.split('Program.cs:')[1] for l in reversed(erro) if 'Program.cs:' in l), '')})
    return nome, res


def roteiro_git():
    """O repositório novo da SA1: o programa antigo no primeiro commit e a classe Maquina no segundo."""
    proj = BUILD / 'BE' / SOLUCAO
    escrever(proj, OFICINA_ANTIGA)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj, como a primeira execução
    r = c9.RoteiroFixo('AT05', proj)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('commit', '-m', MSG_1)
    r.git('status')
    (proj / 'Program.cs').write_text(OFICINA_COM_NOME, encoding='utf-8-sig')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_2)
    r.git('log', '--oneline')
    r.git('status')
    return r.passos


def testar(nomes=()):
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    arq = BUILD / 'execucoes.json'
    t0 = time.time()
    if nomes:
        dados = json.loads(arq.read_text(encoding='utf-8'))
        for n in nomes:
            c5._apagar(BUILD / 'programas' / n)
    else:
        if BUILD.exists():
            c5._apagar(BUILD)
        BUILD.mkdir(parents=True)
        dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(9) as ex:   # 8 programas por vez e o roteiro do Git ao lado
        rot = None if nomes else ex.submit(roteiro_git)
        for n, r in ex.map(um_programa, [(n, codigos[n]) for n in (nomes or codigos)]):
            dados['programas'][n] = r
            print(f'\n[{n}]' + ('' if r['build_ok'] else ' NÃO COMPILA'), *r['avisos_erros'], sep='\n  ' if r['avisos_erros'] else '')
            for e in r['execucoes']:
                print(e['tela'].rstrip() + (f'\n  (código {e["codigo_saida"]}: {e["erro"]} {e["linha_do_erro"]})' if e['codigo_saida'] else ''))
        if rot:
            dados['roteiro'] = rot.result()
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'\n{len(nomes or codigos)} programas; {time.time() - t0:.0f} s')
    if not nomes:
        for p in dados['roteiro']:
            print('>', p['comando'], f'[{p["codigo_saida"]}]')
            if p['saida']:
                print('  ' + p['saida'].replace('\n', '\n  '))


if __name__ == '__main__':
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar(sys.argv[2:])
