# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 8 de LOG (entrega da SA2: classificador da P-07) e testa as atividades.

Formato autorizado pelo docente em 22/12/2026: revisão curta com um exemplo de jogo; prova individual (o aluno termina o
programa das três faixas com a recusa e faz os commits que faltarem; o docente confere com uma bateria de casos pronta);
conversa rápida sobre a ordem das perguntas (LOG-SA2-CR06); o fluxograma e o relato do defeito da Aula 7 valem como
evidência; autoavaliação; roteiro de recuperação (compressor de ar, LOG-SA2 §18).

Projetos console .NET 10 (LTS), com leitura do teclado como nas Aulas 4 a 7.
Uso: python codigo_a008.py           gera os arquivos
     python codigo_a008.py testar NOME...   refaz só os programas indicados
     python codigo_a008.py testar    compila e executa os casos em build/a008 (em paralelo); refaz o repositório da SA1
                                     como ficou no fim da Aula 7 (8 commits) e repete nele o roteiro da entrega; grava
                                     build/a008/execucoes.json
"""
import ctypes
import json
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a006 as c6
import codigo_a007 as c7
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_008'
ALUNO = AULA / 'Codigo_Fonte'
AVAL = AULA / 'Avaliacao'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
FONTES = Path(__file__).resolve().parent
BUILD = FONTES / 'build' / 'a008'
CSPROJ = c5.CSPROJ


def troca(texto, *pares):
    for a, b in pares:
        assert texto.count(a) == 1, (texto.count(a), a)
        texto = texto.replace(a, b)
    return texto


# ---------------------------------------------------------------- exemplo resolvido: o controle do videogame
C_INV = """if (bateria < 0 || bateria > 100 || sinal < 0 || sinal > 100)
{
    Console.WriteLine("Leitura inválida: confira o controle.");
}
"""
C_SEM = """else if (bateria <= 5 || sinal <= 10)
{
    Console.WriteLine("SEM JOGO: carregue ou chegue mais perto.");
}
"""
C_ALERTA = """else if (bateria <= 20 || sinal <= 40)
{
    Console.WriteLine("ALERTA: salve o jogo.");
}
"""
C_PRONTO = """else
{
    Console.WriteLine("PRONTO: pode jogar.");
}
"""
CONTROLE = """// Exemplo resolvido: o controle do videogame (revisão da SA2)
// Regra (fictícia): bateria ou sinal fora de 0 a 100 = leitura inválida;
// bateria <= 5 ou sinal <= 10 = SEM JOGO; bateria <= 20 ou sinal <= 40 = ALERTA; nos outros casos = PRONTO.

Console.Write("Bateria do controle (%): ");
int bateria = Convert.ToInt32(Console.ReadLine());
Console.Write("Sinal do controle (%): ");
int sinal = Convert.ToInt32(Console.ReadLine());

""" + C_INV + C_SEM + C_ALERTA + C_PRONTO

# AT02 — jogo "detetive do código": cada rodada é uma versão do controle com um defeito (ou nenhum)
RODADAS = {
    1: troca(CONTROLE, (C_SEM + C_ALERTA, C_ALERTA + C_SEM)),                                   # 1: ordem
    2: troca(CONTROLE, ('bateria <= 5 || sinal <= 10', 'bateria <= 5 && sinal <= 10')),         # 2: && no lugar de ||
    3: troca(CONTROLE, ('bateria <= 20 ||', 'bateria < 20 ||')),                                # 3: faltou o igual
    4: troca(CONTROLE, (C_INV + 'else if (bateria <= 5', 'if (bateria <= 5'),
             (C_PRONTO, 'else ' + C_INV + C_PRONTO)),                                           # 4: recusa no fim
    5: CONTROLE,                                                                                # 5: sem defeito
    6: troca(CONTROLE, ('bateria < 0 || bateria > 100 || sinal < 0 || sinal > 100',
                        'bateria < 0 && bateria > 100 && sinal < 0 && sinal > 100')),           # 2: && na recusa
    7: troca(CONTROLE, ('5 || sinal <= 10', '5 || sinal < 10')),                                   # 3: faltou o igual
}
VALORES_RODADAS = {1: (3, 80), 2: (3, 80), 3: (20, 80), 4: (-5, 80), 5: (50, 10), 6: (150, 80), 7: (50, 10)}
RESPOSTAS_RODADAS = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 2, 7: 3}

# ---------------------------------------------------------------- AT01 — prática guiada: a parada nos boxes
BOXES_INICIO = """// AT01 - A parada nos boxes (prática guiada)
// Regra do jogo de corrida (fictícia), do mais grave para o mais leve:
//   desgaste ou combustível fora de 0 a 100   = leitura inválida
//   desgaste >= 90 ou combustível <= 5        = BOX AGORA
//   desgaste >= 70 ou combustível <= 20       = PREPARE A PARADA
//   nos outros casos                          = SIGA NA PISTA

Console.Write("Desgaste dos pneus (%): ");
int desgaste = Convert.ToInt32(Console.ReadLine());
Console.Write("Combustível no tanque (%): ");
int combustivel = Convert.ToInt32(Console.ReadLine());

if (desgaste < 0 || desgaste > 100 || combustivel < 0 || combustivel > 100)
{
    Console.WriteLine("Leitura inválida: confira o painel.");
}
// Escreva aqui os dois else if: BOX AGORA e PREPARE A PARADA.
else
{
    Console.WriteLine("SIGA NA PISTA");
}
"""
B_BOX = """else if (desgaste >= 90 || combustivel <= 5)
{
    Console.WriteLine("BOX AGORA");
}
"""
B_PREPARE = """else if (desgaste >= 70 || combustivel <= 20)
{
    Console.WriteLine("PREPARE A PARADA");
}
"""
MARCA_BOXES = '// Escreva aqui os dois else if: BOX AGORA e PREPARE A PARADA.\n'
BOXES_SOLUCAO = troca(BOXES_INICIO, (MARCA_BOXES, B_BOX + B_PREPARE))
# AT06 — complementar: a parada diz o que fazer (o && na pergunta mais restrita)
BOXES_MOTIVO = troca(BOXES_SOLUCAO,
                     ('// AT01 - A parada nos boxes (prática guiada)', '// AT06 - A parada nos boxes diz o que fazer (complementar)'),
                     (B_BOX, """else if (desgaste >= 90 && combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: trocar os pneus e abastecer");
}
else if (desgaste >= 90)
{
    Console.WriteLine("BOX AGORA: trocar os pneus");
}
else if (combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: abastecer");
}
"""))
MOTIVO_E_POR_ULTIMO = troca(BOXES_SOLUCAO, (B_BOX, """else if (desgaste >= 90)
{
    Console.WriteLine("BOX AGORA: trocar os pneus");
}
else if (combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: abastecer");
}
else if (desgaste >= 90 && combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: trocar os pneus e abastecer");
}
"""))

# ---------------------------------------------------------------- SA2 — a entrega
TITULO_SA2 = '// SA2 - Alerta de condição da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)\n'
SA2_ENTREGA = troca(c7.SA2_SOLUCAO, (TITULO_SA2, TITULO_SA2 + '// Autora: Ana Souza. Entrega da SA2 (Aula 8).\n'))
FAIXA_CRITICO = 'temperatura >= 85 || vibracao >= 11'
FAIXA_ATENCAO = 'temperatura >= 70 || vibracao >= 7'
RECUSA = 'temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50'
S = c7.SA2_SOLUCAO
ERROS_P07 = {   # versões com um erro típico, para saber quais casos da bateria revelam cada um
    'P07_aula6_so_critico': c7.SA2_AULA6,
    'P07_sem_recusa': c7.SA2_TRES_FAIXAS,
    'P07_recusa_no_fim': c7.SA2_RECUSA_NO_FIM,
    'P07_recusa_com_iguais': c7.SA2_RECUSA_COM_IGUAIS,
    'P07_recusa_so_temperatura': troca(S, (RECUSA, 'temperatura < 0 || temperatura > 150')),
    'P07_atencao_primeiro': troca(S, (FAIXA_CRITICO, '#'), (FAIXA_ATENCAO, FAIXA_CRITICO), ('#', FAIXA_ATENCAO),
                                  ('"Faixa: CRÍTICO"', '"#"'), ('"Faixa: ATENÇÃO"', '"Faixa: CRÍTICO"'), ('"#"', '"Faixa: ATENÇÃO"')),
    'P07_85_sem_igual': troca(S, (FAIXA_CRITICO, 'temperatura > 85 || vibracao >= 11')),
    'P07_11_sem_igual': troca(S, (FAIXA_CRITICO, 'temperatura >= 85 || vibracao > 11')),
    'P07_70_sem_igual': troca(S, (FAIXA_ATENCAO, 'temperatura > 70 || vibracao >= 7')),
    'P07_7_sem_igual': troca(S, (FAIXA_ATENCAO, 'temperatura >= 70 || vibracao > 7')),
    'P07_critico_com_e': troca(S, (FAIXA_CRITICO, FAIXA_CRITICO.replace('||', '&&'))),
    'P07_atencao_com_e': troca(S, (FAIXA_ATENCAO, FAIXA_ATENCAO.replace('||', '&&'))),
}
# A bateria do docente (LOG-SA2 §12): 12 casos, com os limites 70, 85, 7 e 11 e a faixa do sensor
BATERIA = [('25,0', '2,0'), ('69,8', '6,8'), ('70,0', '2,0'), ('40,0', '7,0'), ('84,9', '10,9'), ('85,0', '3,0'),
           ('45,0', '11,0'), ('-0,5', '4,0'), ('151,0', '4,0'), ('60,0', '-1,0'), ('40,0', '50,5'), ('0,0', '50,0')]
CASOS_BATERIA = [(f'B{k}', list(v)) for k, v in enumerate(BATERIA, 1)]
PROVA = [('30,0', '1,5'), ('69,5', '6,5'), ('70,0', '4,0'), ('50,0', '7,0'), ('85,0', '5,0'), ('58,0', '11,0'),
         ('-1,0', '3,0'), ('90,0', '51,0')]                                              # AT05, Parte B: P1 a P8
DUPLAS = [('70,0', '6,9'), ('84,9', '11,0'), ('0,0', '0,1'), ('150,1', '3,0'), ('69,9', '10,9')]   # AT03, D1 a D5

# ---------------------------------------------------------------- recuperação: o compressor de ar (LOG-SA2 §18)
COMPRESSOR = """// Recuperação da SA2 - Alerta do compressor de ar CP-02 (Metalúrgica Horizonte, empresa fictícia)
// Limites didáticos: CRÍTICO quando a pressão >= 10 bar ou a temperatura >= 100 °C;
// ATENÇÃO quando a pressão >= 8 bar ou a temperatura >= 80 °C.
// Faixa do sensor (ficha didática, fictícia): pressão de 0 a 16 bar; temperatura de 0 a 150 °C.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Compressor CP-02");
Console.WriteLine("==============================================");

Console.Write("Pressão (bar): ");
double pressao = Convert.ToDouble(Console.ReadLine());
Console.Write("Temperatura (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());

if (pressao < 0 || pressao > 16 || temperatura < 0 || temperatura > 150)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (pressao >= 10 || temperatura >= 100)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (pressao >= 8 || temperatura >= 80)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
"""
COMPRESSOR_ANTIGO = """// Recuperação da SA2 - Versão antiga do alerta do compressor CP-02 (Metalúrgica Horizonte, empresa fictícia)
// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador. Cada condição está guardada numa variável bool.

Console.Write("Pressão (bar): ");
double pressao = Convert.ToDouble(Console.ReadLine());
Console.Write("Temperatura (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());

bool pressaoCritica = pressao >= 10;
bool temperaturaCritica = temperatura >= 100;
bool pressaoAtencao = pressao >= 8;
bool temperaturaAtencao = temperatura > 80;

if (pressaoCritica || temperaturaCritica)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (pressaoAtencao || temperaturaAtencao)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
"""
assert COMPRESSOR_ANTIGO.splitlines()[12] == 'bool temperaturaAtencao = temperatura > 80;'   # linha 13
assert COMPRESSOR_ANTIGO.splitlines()[14].startswith('if (pressaoCritica')                   # linha 15
COMPRESSOR_ANTIGO_CORRIGIDO = troca(
    COMPRESSOR_ANTIGO, ('compressor CP-02 (Met', 'compressor CP-02, corrigida (Met'),
    ("""// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador. Cada condição está guardada numa variável bool.
""", """// Defeito (linha 12): temperatura > 80 deixava de fora o limite 80 °C. A regra é "maior ou igual": temperatura >= 80.
"""), ('temperatura > 80;', 'temperatura >= 80;'))
assert COMPRESSOR_ANTIGO_CORRIGIDO.splitlines()[11] == 'bool temperaturaAtencao = temperatura >= 80;'
CASOS_COMPRESSOR = [('7,9', '79,9'), ('8,0', '60,0'), ('6,0', '80,0'), ('9,9', '99,9'), ('10,0', '70,0'), ('7,0', '100,0'),
                    ('-1,0', '50,0'), ('16,0', '150,0'), ('5,0', '150,1'), ('16,1', '40,0')]
COMP = [(f'R{k}', list(v)) for k, v in enumerate(CASOS_COMPRESSOR, 1)]

PROGRAMAS = {
    ALUNO / 'Exemplo_ControleDoVideogame': CONTROLE,
    ALUNO / 'AT01_ParadaNosBoxes': BOXES_INICIO,
    AVAL / 'Recuperacao_SA2' / 'Compressor_VersaoAntiga': COMPRESSOR_ANTIGO,
    GAB / 'AT01_ParadaNosBoxes_solucao': BOXES_SOLUCAO,
    GAB / 'AT06_ParadaComMotivo_solucao': BOXES_MOTIVO,
    GAB / 'SA2_AlertaP07_entrega': SA2_ENTREGA,
    GAB / 'Recuperacao_Compressor_solucao': COMPRESSOR,
    GAB / 'Compressor_VersaoAntiga_corrigida': COMPRESSOR_ANTIGO_CORRIGIDO,
}
CTRL = [(80, 90), (20, 90), (21, 41), (5, 90), (60, 10), (60, 40), (0, 0), (-1, 50), (100, 101), (100, 100)]
BOX = [(30, 80), (69, 21), (70, 50), (40, 20), (89, 6), (90, 50), (40, 5), (95, 3), (101, 50), (50, -1)]
VARIANTES = {f'AT02_rodada{n}': c for n, c in RODADAS.items()}
VARIANTES.update(ERROS_P07)
VARIANTES['AT06_e_por_ultimo'] = MOTIVO_E_POR_ULTIMO
CASOS = {
    'Exemplo_ControleDoVideogame': [(f'{b} e {s}', [b, s]) for b, s in CTRL],
    'AT01_ParadaNosBoxes': [('arquivo inicial: 95 e 3', [95, 3])],
    'AT01_ParadaNosBoxes_solucao': [(f'{d} e {c}', [d, c]) for d, c in BOX],
    'AT06_ParadaComMotivo_solucao': [(f'{d} e {c}', [d, c]) for d, c in [(95, 3), (95, 50), (40, 5), (70, 50), (30, 80), (101, 50)]],
    'AT06_e_por_ultimo': [('95 e 3', [95, 3])],
    'SA2_AlertaP07_entrega': CASOS_BATERIA + [(f'P{k}', list(v)) for k, v in enumerate(PROVA, 1)] + [(f'D{k}', list(v)) for k, v in enumerate(DUPLAS, 1)] + [('90,0 e 12,5', ['90,0', '12,5'])],
    'Recuperacao_Compressor_solucao': COMP,
    'Compressor_VersaoAntiga': COMP,
    'Compressor_VersaoAntiga_corrigida': COMP,
}
for _n, _v in VALORES_RODADAS.items():
    CASOS[f'AT02_rodada{_n}'] = [(f'{_v[0]} e {_v[1]}', list(_v)), ('bônus: 3 e 5', [3, 5])]
for _n in ERROS_P07:
    CASOS[_n] = CASOS_BATERIA + [('90,0 e 12,5', ['90,0', '12,5'])]

MSG_ENTREGA = 'Versão entregue da SA2'


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def repositorio_fim_aula7(sol: Path):
    """O repositório da SA1 no fim da Aula 7: os 5 commits da Aula 6 e os 3 da AT05 da Aula 7."""
    c7.repositorio_fim_aula6(sol)
    prog = sol / 'SA2_AlertaP07' / 'Program.cs'
    for msg, codigo in ((c7.MSG_TRES, c7.SA2_TRES_FAIXAS), (c7.MSG_RECUSA, c7.SA2_SOLUCAO)):
        prog.write_text(codigo, encoding='utf-8-sig')
        c5.git(sol, 'add', '.')
        c5.git(sol, 'commit', '-q', '-m', msg)
    shutil.copyfile(c7.DOC / 'Gabaritos' / 'drawio' / 'AT05_P07_TresFaixas_solucao.drawio', sol / c7.ARQ_FLUXO)
    c5.git(sol, 'add', c7.ARQ_FLUXO)
    c5.git(sol, 'commit', '-q', '-m', c7.MSG_FLUXO)


def um_programa(item):
    nome, codigo = item
    destino = BUILD / 'programas' / nome
    destino.mkdir(parents=True)
    (destino / f'{nome}.csproj').write_text(CSPROJ, encoding='utf-8')
    (destino / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
    res = c7.compilar_e_executar(destino, codigo, [])   # só compila
    exe = destino / 'bin' / 'Debug' / 'net10.0' / f'{nome}.exe'
    pagina = f'cp{ctypes.windll.kernel32.GetOEMCP()}'
    for caso, entradas in CASOS[nome]:
        # Cada execução tem o seu console (sem janela): em paralelo, uma não troca a codificação da outra.
        r = subprocess.run([str(exe)], input=''.join(f'{v}\n' for v in entradas).encode('ascii'), capture_output=True,
                           timeout=60, creationflags=subprocess.CREATE_NO_WINDOW)
        res['execucoes'].append({'caso': caso, 'entradas': entradas, 'codigo_saida': r.returncode,
                                 'tela': c6.tela(r.stdout.decode(pagina).replace('\r\n', '\n'), codigo, entradas),
                                 'erro': r.stderr.decode(pagina).strip().splitlines()[:2]})
    return nome, res


def roteiro_entrega():
    sol = BUILD / 'LOG' / 'Aula04' / 'SA1_FechamentoTurno'
    repositorio_fim_aula7(sol)
    r = c5.Roteiro('AT05', sol)
    r.git('log', '--oneline')
    r.git('status')
    r.editar('SA2_AlertaP07/Program.cs', SA2_ENTREGA, 'acrescenta a linha com o nome da autora e a entrega')
    for t, v in [('85,0', '3,0')]:
        r.dotnet('run', '--project', 'SA2_AlertaP07', entrada=f'{t}\n{v}\n')
        r.passos[-1]['tela'] = c6.tela(r.passos[-1]['saida'], SA2_ENTREGA, [t, v])
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_ENTREGA)
    r.git('log', '--oneline')
    r.git('status')
    return r.passos


def testar_so(nomes):
    """Refaz só os programas indicados e atualiza execucoes.json, sem mexer no resto nem no roteiro do Git."""
    arq = BUILD / 'execucoes.json'
    dados = json.loads(arq.read_text(encoding='utf-8'))
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    for n in nomes:
        c5._apagar(BUILD / 'programas' / n)
    with ThreadPoolExecutor(4) as ex:
        for n, r in ex.map(um_programa, [(n, codigos[n]) for n in nomes]):
            dados['programas'][n] = r
            print(n, 'compila:', r['build_ok'], '; ' + '; '.join(f'{e["caso"]} -> {final(e["tela"])}' for e in r['execucoes']))
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')


def final(tela):
    return tela.rstrip().splitlines()[-1].strip() if tela.strip() else ''


def testar():
    c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    t0 = time.time()
    todos = [(p.name, c) for p, c in PROGRAMAS.items()] + list(VARIANTES.items())
    with ThreadPoolExecutor(5) as ex:   # 4 programas por vez e o roteiro do Git ao lado
        rot = ex.submit(roteiro_entrega)
        progs = dict(ex.map(um_programa, todos))
        passos = rot.result()
    resultado = {'git_versao': c5.git(BUILD, '--version'),
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(),
                 'data': time.strftime('%d/%m/%Y'), 'programas': progs, 'roteiros': {'AT05_entrega': passos}}
    (BUILD / 'execucoes.json').write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding='utf-8')
    ruins = [n for n, r in progs.items() if not r['build_ok'] or r['avisos_erros']]
    print(f'{len(progs)} programas, {len(progs) - len(ruins)} sem erros e sem avisos; com problema: {ruins}; {time.time() - t0:.0f} s')
    certo = [final(e['tela']) for e in progs['SA2_AlertaP07_entrega']['execucoes'][:12]]
    for n, r in progs.items():
        saidas = [final(e['tela']) for e in r['execucoes']]
        if n in ERROS_P07:
            dif = [f'{e["caso"]}={o.replace("Faixa: ", "")}' for e, o, c in zip(r['execucoes'], saidas, certo) if o != c]
            print(f'{n}: revelam {dif}; 90,0 e 12,5 = {saidas[-1]}')
        else:
            print(f'{n}: ' + '; '.join(f'{e["caso"]} -> {o}' for e, o in zip(r['execucoes'], saidas)))
    print('\nRoteiro da entrega:')
    for p in passos:
        print('>', p['comando'], f'[{p["codigo_saida"]}]')
        if p['saida']:
            print('  ' + p['saida'].replace('\n', '\n  '))


if __name__ == '__main__':
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar_so(sys.argv[2:]) if len(sys.argv) > 2 else testar()
