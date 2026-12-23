# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 9 de LOG (abertura da SA3, Monitor de Turno, e o laço while) e testa as atividades.

Formato autorizado pelo docente em 22/12/2026: a ideia de repetição com jogo, primeiro no papel e no fluxograma (a seta que
volta) e depois no Visual Studio; prática guiada de esporte; o programa que nunca para, provocado de propósito; o
planejamento em grupo no quadro "A fazer, Fazendo, Feito"; e o desafio: o menu do Monitor de Turno, individual, com o
primeiro commit do projeto. O for, os contadores e os totais ficam para a Aula 10.

Um padrão só na aula inteira: a variável começa com um valor que deixa entrar, o while pergunta, e a leitura fica DENTRO
do laço, no fim da volta.

Uso: python codigo_a009.py                    gera os arquivos
     python codigo_a009.py testar NOME...     refaz só os programas indicados
     python codigo_a009.py testar             compila e executa tudo em build/a009 e refaz o roteiro do Git (as datas dos
                                              commits são fixas: os códigos não mudam de uma vez para outra)
"""
import ctypes
import json
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
from codigo_a008 import final, troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_009'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a009'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos
LER_VIDAS = '    vidas = Convert.ToInt32(Console.ReadLine());\n'
VIDAS = """// Exemplo resolvido: a partida continua enquanto houver vidas (laço while)
// O jogador começa com 3 vidas. Depois de cada fase, ele digita quantas restaram.

int vidas = 3;

while (vidas > 0)
{
    Console.WriteLine("A partida continua!");
    Console.Write("Quantas vidas restaram? ");
""" + LER_VIDAS + """}

Console.WriteLine("FIM DE JOGO");
"""
VOLTAS = """// Exemplo resolvido: as voltas do treino na pista (laço while)
// O treino continua enquanto a resposta for 1.

int resposta = 1;

while (resposta == 1)
{
    Console.WriteLine("Mais uma volta na pista!");
    Console.Write("Continua o treino? (1 = sim, 0 = não): ");
    resposta = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Treino encerrado. Hora de alongar.");
"""
# Demonstração do docente: a partida sem repetição; o while é escrito ao vivo
VIDAS_SEM_LACO = """// Demonstração do docente (E2): a partida continua enquanto houver vidas
// Ponto de partida: o programa pergunta uma vez só e termina. O while é escrito ao vivo.

int vidas = 3;

Console.WriteLine("A partida continua!");
Console.Write("Quantas vidas restaram? ");
vidas = Convert.ToInt32(Console.ReadLine());

Console.WriteLine("FIM DE JOGO");
"""

# ---------------------------------------------------------------- AT01 — a senha da fase (papel, draw.io e execução)
SENHA = """// AT01 - A senha da fase
// O jogo pergunta a senha enquanto ela for diferente de 2027.

int senha = 0;

while (senha != 2027)
{
    Console.Write("Digite a senha da fase: ");
    senha = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Fase liberada!");
"""

# ---------------------------------------------------------------- AT02 — jogo "quantas vezes?"
MSG_JOGO, MSG_VOLTA, MSG_FIM = 'A partida continua!', 'Mais uma volta na pista!', 'FIM DE JOGO'
RODADAS = {   # número: (código, valores digitados, mensagem contada, resposta)
    1: (VIDAS, [3, 1, 0], MSG_JOGO, 3),
    2: (VIDAS, [0], MSG_JOGO, 1),
    3: (troca(VIDAS, ('int vidas = 3;', 'int vidas = 0;')), [], MSG_JOGO, 0),
    4: (troca(VIDAS, ('while (vidas > 0)', 'while (vidas >= 0)')), [0, -1], MSG_JOGO, 2),
    5: (VOLTAS, [1, 1, 1, 0], MSG_VOLTA, 4),
    6: (troca(VIDAS, ('    Console.Write("Quantas vidas restaram? ");\n' + LER_VIDAS, '')), None, MSG_JOGO, 'nunca para'),
    7: (troca(VIDAS, (LER_VIDAS + '}\n\nConsole.WriteLine("FIM DE JOGO");\n',
                      LER_VIDAS + '    Console.WriteLine("FIM DE JOGO");\n}\n')), [1, 0], MSG_FIM, 2),
}
BONUS = [3, 2, 2, 1, 0]   # na rodada 1, a mensagem aparece exatamente 5 vezes

# ---------------------------------------------------------------- AT03 — prática guiada: o narrador da partida
N_LER = """Console.Write("Lance (1 = nosso gol, 2 = gol deles, 0 = fim): ");
lance = Convert.ToInt32(Console.ReadLine());
"""
N_DECIDE = """if (lance == 1)
{
    Console.WriteLine("GOOOL do nosso time!");
}
else if (lance == 2)
{
    Console.WriteLine("Gol do adversário.");
}
"""
NARRADOR_INICIO = """// AT03 - O narrador da partida (prática guiada)
// O narrador digita cada lance: 1 = gol do nosso time; 2 = gol do adversário; 0 = fim da partida.
// Do jeito que está, o programa narra um lance só e termina.

int lance = -1;   // ainda não houve nenhum lance

""" + N_LER + '\n' + N_DECIDE + """
Console.WriteLine("Fim da partida.");
"""


def recuar(texto):
    return ''.join('    ' + l if l.strip() else l for l in texto.splitlines(True))


NARRADOR = troca(NARRADOR_INICIO, ('// Do jeito que está, o programa narra um lance só e termina.', '// O while repete a narração até o lance 0.'),
                 (N_LER + '\n' + N_DECIDE, 'while (lance != 0)\n{\n' + recuar(N_LER + '\n' + N_DECIDE) + '}\n'))
NARRADOR_NAO_PARA = troca(NARRADOR, ('    lance = Convert.ToInt32(Console.ReadLine());', '    // lance = Convert.ToInt32(Console.ReadLine());'))
# AT06 — complementar: while com if/else if por dentro, sem contador (os contadores ficam para a Aula 10)
CAMISA = """// AT06 - Adivinhe a camisa do craque (complementar)
// O jogador tenta até acertar. O programa diz se o número é maior ou menor.

int camisa = 10;    // o número secreto
int palpite = 0;    // ainda não houve palpite

Console.WriteLine("Adivinhe a camisa do craque (de 1 a 99).");

while (palpite != camisa)
{
    Console.Write("Seu palpite: ");
    palpite = Convert.ToInt32(Console.ReadLine());

    if (palpite < camisa)
    {
        Console.WriteLine("É um número maior.");
    }
    else if (palpite > camisa)
    {
        Console.WriteLine("É um número menor.");
    }
}

Console.WriteLine($"Acertou! É a camisa {camisa}.");
"""
CAMISA_COMECA_IGUAL = troca(CAMISA, ('int palpite = 0;    // ainda não houve palpite', 'int palpite = 10;'))

# ---------------------------------------------------------------- AT05 — desafio: o menu do Monitor de Turno
CAB = """// SA3 - Monitor de Turno (Metalúrgica Horizonte, empresa fictícia)
// Etapa 1: o menu que volta até o usuário escolher Sair.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Monitor de Turno - Linha de prensas");
Console.WriteLine("==============================================");
"""
M_MOSTRA = """    Console.WriteLine();
    Console.WriteLine("1 - Registrar leitura");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("0 - Sair");
"""
M_LE = """    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());
"""
M_ZERO = """    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
"""
M_DECIDE = """
    if (opcao == 1)
    {
        Console.WriteLine("Registrar leitura: em construção.");
    }
    else if (opcao == 2)
    {
        Console.WriteLine("Resumo do turno: em construção.");
    }
""" + M_ZERO + """    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2 ou 0.");
    }
"""
MENU = CAB + '\nint opcao = -1;   // ainda não escolheu nenhuma opção\n\nwhile (opcao != 0)\n{\n' + M_MOSTRA + M_LE + M_DECIDE + '}\n'
MENU_COM_NOME = troca(MENU, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
ERROS = {   # nome: (código, casos) — versões com os erros típicos, para o gabarito e o guia
    'E1_leitura_fora_do_laco': (troca(MENU, (M_LE + M_DECIDE + '}\n', M_DECIDE + '}\n')), None),
    'E1b_leitura_antes_do_laco': (troca(MENU, (M_LE, ''), ('while (opcao != 0)\n', M_LE.replace('    ', '', 1).replace('\n    ', '\n') + '\nwhile (opcao != 0)\n')), [[0]]),
    'E2_int_de_novo_no_laco': (troca(MENU, ('    opcao = Convert', '    int opcao = Convert')), []),
    'E3_um_igual_so': (troca(MENU, ('while (opcao != 0)', 'while (opcao = 0)')), []),
    'E4_ponto_e_virgula_no_while': (troca(VIDAS, ('while (vidas > 0)\n', 'while (vidas > 0);\n')), None),
    'E5_condicao_ao_contrario': (troca(MENU, ('while (opcao != 0)', 'while (opcao == 0)')), [[]]),
    'E6_comeca_com_zero': (troca(MENU, ('int opcao = -1;   // ainda não escolheu nenhuma opção', 'int opcao = 0;')), [[]]),
    'E7_sem_a_pergunta_do_zero': (troca(MENU, (M_ZERO, '')), [[1, 0]]),
    'E8_sem_chaves': (troca(VIDAS, ('{\n', ''), (LER_VIDAS + '}\n', LER_VIDAS)), None),
    'E9_letra_no_menu': (MENU, [['a']]),
    'E10_menu_so_uma_vez': (troca(MENU, ('while (opcao != 0)\n{\n' + M_MOSTRA, M_MOSTRA + '\nwhile (opcao != 0)\n{\n')), [[1, 0]]),
}

PROGRAMAS = {
    ALUNO / 'Exemplo_Vidas': VIDAS,
    ALUNO / 'Exemplo_VoltasNaPista': VOLTAS,
    ALUNO / 'AT01_SenhaDaFase': SENHA,
    ALUNO / 'AT03_NarradorDaPartida': NARRADOR_INICIO,
    DOC / 'Demonstracao_Vidas': VIDAS_SEM_LACO,
    GAB / 'AT03_NarradorDaPartida_solucao': NARRADOR,
    GAB / 'AT06_CamisaDoCraque_solucao': CAMISA,
    GAB / 'SA3_MonitorDeTurno_aula9': MENU_COM_NOME,
}
CASOS = {   # None: programa que nunca para (executa por um instante e é encerrado)
    'Exemplo_Vidas': [[2, 1, 0], [0], [3, 3, 1, 0], [2, -1], BONUS],
    'Exemplo_VoltasNaPista': [[1, 1, 0], [0], [5]],
    'AT01_SenhaDaFase': [[1234, 2072, 2027], [2027]],
    'AT03_NarradorDaPartida': [[1], [0]],
    'Demonstracao_Vidas': [[2]],
    'AT03_NarradorDaPartida_solucao': [[1, 2, 1, 0], [0], [7, 1, 0]],
    'AT06_CamisaDoCraque_solucao': [[50, 5, 12, 10], [10]],
    'SA3_MonitorDeTurno_aula9': [[1, 2, 7, 0], [0], [-1, 0]],
    'AT03_nao_para': None,
    'AT06_comeca_igual': [[]],
    'AT05_parteB_menu_uma_vez': [[1], [2], [0], [7]],
}
VARIANTES = {'AT03_nao_para': NARRADOR_NAO_PARA, 'AT06_comeca_igual': CAMISA_COMECA_IGUAL,
             # AT05, Parte B: o menu uma vez, sem o while
             'AT05_parteB_menu_uma_vez': troca(MENU, ('while (opcao != 0)\n{\n', ''), (M_DECIDE + '}\n', M_DECIDE))}
for _n, (_c, _v, _m, _r) in RODADAS.items():
    VARIANTES[f'AT02_rodada{_n}'] = _c
    CASOS[f'AT02_rodada{_n}'] = None if _v is None else [_v]
for _n, (_c, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = _c, _v

MSG_COMMIT = 'Menu do Monitor de Turno com while'
SOLUCAO = 'SA3_MonitorDeTurno'


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def tela(saida, codigo, entradas):
    """Tela do console como o aluno a vê: cada valor digitado aparece depois da pergunta (as perguntas se repetem no laço)."""
    prompts = re.findall(r'^\s*Console\.Write\("(.*)"\);', codigo, flags=re.M)
    pos, partes = 0, []
    for valor in entradas:
        achados = [(saida.find(p, pos), p) for p in prompts if saida.find(p, pos) >= 0]
        if not achados:
            break
        i, p = min(achados)
        partes.append(saida[pos:i + len(p)] + f'{valor}\n')
        pos = i + len(p)
    return ''.join(partes) + saida[pos:]


def executar_um_instante(exe, pagina):
    """Programa que nunca para: lê o começo da saída por meio segundo e encerra o processo aberto aqui."""
    p = subprocess.Popen([str(exe)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, creationflags=subprocess.CREATE_NO_WINDOW)
    pedaco = []
    leitor = threading.Thread(target=lambda: pedaco.append(p.stdout.read(600)), daemon=True)
    leitor.start()
    time.sleep(1.5)
    rodando = p.poll() is None
    p.kill()
    p.wait()
    leitor.join(5)
    bruto = pedaco[0] if pedaco else b''
    return {'caso': 'nunca para', 'entradas': [], 'ainda_rodando': rodando, 'codigo_saida': None,
            'tela': bruto[:400].decode(pagina, errors='ignore').replace('\r\n', '\n'), 'erro': []}


def um_programa(item):
    nome, codigo = item
    destino = BUILD / 'programas' / nome
    destino.mkdir(parents=True)
    (destino / f'{nome}.csproj').write_text(CSPROJ, encoding='utf-8')
    (destino / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    avisos = sorted({re.sub(r'^.*Program\.cs', 'Program.cs', l).split(' [')[0] for l in b.stdout.splitlines()
                     if ': warning ' in l or ': error ' in l})
    res = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
    if not res['build_ok']:
        return nome, res
    exe = destino / 'bin' / 'Debug' / 'net10.0' / f'{nome}.exe'
    pagina = f'cp{ctypes.windll.kernel32.GetOEMCP()}'
    if CASOS[nome] is None:
        res['execucoes'].append(executar_um_instante(exe, pagina))
        return nome, res
    for entradas in CASOS[nome]:
        r = subprocess.run([str(exe)], input=''.join(f'{v}\n' for v in entradas).encode('ascii'), capture_output=True,
                           timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        res['execucoes'].append({'caso': ', '.join(map(str, entradas)) or 'nada digitado', 'entradas': entradas,
                                 'codigo_saida': r.returncode,
                                 'tela': tela(r.stdout.decode(pagina).replace('\r\n', '\n'), codigo, entradas),
                                 'erro': r.stderr.decode(pagina).strip().splitlines()[:2]})
    return nome, res


class RoteiroFixo(c5.Roteiro):
    """Como o c5.Roteiro, com a data dos commits fixa, para os códigos não mudarem de um teste para outro."""

    def git(self, *args, checar=True):
        r = subprocess.run(['git', *args], cwd=self.pasta, env=c5.ambiente_git(data='2027-04-05T21:30:00-03:00'),
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
        if checar and r.returncode != 0:
            raise RuntimeError(f'git {" ".join(args)}\n{r.stdout}{r.stderr}')
        self.passos.append({'comando': 'git ' + ' '.join(c5._aspas(a) for a in args), 'codigo_saida': r.returncode,
                            'saida': (r.stdout + r.stderr).rstrip('\n')})
        return r


def roteiro_projeto():
    """O projeto da SA3 como o Visual Studio cria (solução na pasta de fora) e o primeiro commit."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (proj / f'{SOLUCAO}.csproj').write_text(CSPROJ, encoding='utf-8')
    (proj / 'Program.cs').write_text(MENU_COM_NOME, encoding='utf-8-sig')
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj
    (sol / '.vs').mkdir()                                                               # o Visual Studio cria .vs
    (sol / '.vs' / 'estado.txt').write_text('pasta de trabalho do Visual Studio (simulada no teste)\n', encoding='utf-8')
    r = RoteiroFixo('AT05', sol)
    r.git('init')
    r.git('status')
    r.dotnet('new', 'gitignore')
    r.git('status')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', MSG_COMMIT)
    r.git('log', '--oneline')
    r.git('status')
    return r.passos


def resumo(n, r):
    if not r['build_ok']:
        return f'{n}: NÃO COMPILA {r["avisos_erros"]}'
    partes = []
    for e in r['execucoes']:
        conta = ''
        if n.startswith('AT02_rodada'):
            _, _, msg, certo = RODADAS[int(n[-1])]
            k = e['tela'].count(msg)
            ok = e.get('ainda_rodando') if certo == 'nunca para' else k == certo
            conta = f' [{msg} x{k}; esperado {certo}: {"OK" if ok else "DIFERENTE"}]'
        partes.append(f'{e["caso"]} -> {final(e["tela"])[:60]}{conta}' + (f' (código {e["codigo_saida"]})' if e['codigo_saida'] else '')
                      + (' (ainda rodando)' if e.get('ainda_rodando') else ''))
    return f'{n}: ' + '; '.join(partes) + (f' AVISOS {r["avisos_erros"]}' if r['avisos_erros'] else '')


def testar(nomes=()):
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    arq = BUILD / 'execucoes.json'
    t0 = time.time()
    if nomes:
        dados = json.loads(arq.read_text(encoding='utf-8'))
        for n in nomes:
            c5._apagar(BUILD / 'programas' / n)
    else:
        c5._apagar(BUILD)
        BUILD.mkdir(parents=True)
        dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(5) as ex:   # 4 programas por vez e o roteiro do Git ao lado
        rot = None if nomes else ex.submit(roteiro_projeto)
        for n, r in ex.map(um_programa, [(n, codigos[n]) for n in (nomes or codigos)]):
            dados['programas'][n] = r
            print(resumo(n, r))
        if rot:
            dados['roteiro'] = rot.result()
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(nomes or codigos)} programas; {time.time() - t0:.0f} s')
    if not nomes:
        for p in dados['roteiro']:
            print('>', p['comando'], f'[{p["codigo_saida"]}]')
            if p['saida']:
                print('  ' + p['saida'].replace('\n', '\n  '))


if __name__ == '__main__':
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar(sys.argv[2:])
