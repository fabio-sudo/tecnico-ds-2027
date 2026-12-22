# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 6 de LOG (decisões: if/else, operadores lógicos e tabela-verdade) e testa as atividades.

Recorte definido pelo docente em 22/12/2026: o programa da SA2 vai só até CRÍTICO ou NÃO CRÍTICO (if/else composto com
||; a faixa ATENÇÃO e o else if são da Aula 7, conhecimento 3.4.3); gameficação com cartões V/F por equipe; a recusa de
leituras inválidas fica para a Aula 7. O código da SA2 fica no mesmo repositório da SA1 (como a Aula 5 anunciou), num
projeto novo da solução.

Projetos console .NET 10 (LTS). Leitura do teclado com Convert.ToInt32 (Aula 4) e Convert.ToDouble (SA2: leituras com
casas decimais; no Windows em português, o aluno digita a vírgula).

Uso: python codigo_a006.py           gera os arquivos
     python codigo_a006.py testar    compila e executa os casos em build/a006; repete o fluxo Git da AT05 num
                                     repositório da SA1 como o da Aula 5; grava build/a006/execucoes.json
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import codigo_a005 as c5
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_006'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
FONTES = Path(__file__).resolve().parent
BUILD = FONTES / 'build' / 'a006'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos (material do aluno)
BARRA = """// Exemplo resolvido: a barra de energia no jogo
// if simples: o programa só faz algo quando a condição é verdadeira.
// if/else (composto): o programa escolhe um entre dois caminhos.

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

// 1) if simples: o aviso só aparece quando a energia está baixa
if (energia <= 25)
{
    Console.WriteLine("Aviso: procure um item de cura!");
}

// 2) if/else: a barra fica vermelha OU verde, nunca as duas
if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}

Console.WriteLine("Fim da verificação.");
"""

PASSA_FASE = """// Exemplo resolvido: passa de fase?
// Regra do jogo: passa de fase quem juntou pelo menos 100 moedas E ainda tem energia.
// && (E): o resultado só é verdadeiro quando as DUAS condições são verdadeiras.

Console.Write("Moedas juntadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Energia: ");
int energia = Convert.ToInt32(Console.ReadLine());

if (moedas >= 100 && energia > 0)
{
    Console.WriteLine("PASSOU DE FASE!");
}
else
{
    Console.WriteLine("Ainda não: tente de novo.");
}
"""

CARTOES = """// Exemplo resolvido: o jogador é expulso? (futsal, regra simplificada para o exemplo)
// Regra: é expulso quem recebeu 2 cartões amarelos OU 1 cartão vermelho.
// || (OU): o resultado é verdadeiro quando PELO MENOS UMA das condições é verdadeira.

Console.Write("Cartões amarelos: ");
int amarelos = Convert.ToInt32(Console.ReadLine());
Console.Write("Cartões vermelhos: ");
int vermelhos = Convert.ToInt32(Console.ReadLine());

if (amarelos >= 2 || vermelhos >= 1)
{
    Console.WriteLine("EXPULSO: o jogador sai da quadra.");
}
else
{
    Console.WriteLine("O jogador continua em quadra.");
}
"""

# ---------------------------------------------------------------- atividades
BONUS_INICIO = """// AT02 - O bônus do artilheiro (prática guiada)
// Regra do campeonato da escola (fictícia): ganha o bônus quem fez pelo menos 3 gols
// OU deu pelo menos 2 assistências na partida.

Console.WriteLine("=== Campeonato de futsal da escola ===");
Console.Write("Gols do jogador na partida: ");
int gols = Convert.ToInt32(Console.ReadLine());
Console.Write("Assistências do jogador na partida: ");
int assistencias = Convert.ToInt32(Console.ReadLine());

// Escreva a decisão aqui (passos 1 a 3 do caderno).

Console.WriteLine("Fim da partida.");
"""
DECISAO_PASSO1 = """if (gols >= 3)
{
    Console.WriteLine("Bônus do artilheiro: +10 pontos no ranking!");
}
"""
DECISAO_PASSO2 = DECISAO_PASSO1.replace('if (gols >= 3)', 'if (gols >= 3 || assistencias >= 2)')
DECISAO_PASSO3 = DECISAO_PASSO2 + """else
{
    Console.WriteLine("Sem bônus nesta partida.");
}
"""
MARCA_BONUS = '// Escreva a decisão aqui (passos 1 a 3 do caderno).\n'
BONUS_PASSO1 = BONUS_INICIO.replace(MARCA_BONUS, DECISAO_PASSO1)
BONUS_PASSO2 = BONUS_INICIO.replace(MARCA_BONUS, DECISAO_PASSO2)
BONUS_SOLUCAO = BONUS_INICIO.replace(MARCA_BONUS, DECISAO_PASSO3)

FIM_PARTIDA = """// AT04 - Fim da partida de basquete 3x3 (caça aos erros, em dupla)
// Regra do exercício (simplificada): a partida termina quando o tempo chega a 10 minutos
// OU quando um time chega a 21 pontos.
// Este programa tem 2 erros na condição do if. Use a tabela da AT04 para encontrá-los.

Console.Write("Minutos jogados: ");
int minutos = Convert.ToInt32(Console.ReadLine());
Console.Write("Pontos do time que está na frente: ");
int pontos = Convert.ToInt32(Console.ReadLine());

if (minutos >= 10 && pontos > 21)
{
    Console.WriteLine("FIM DE JOGO!");
}
else
{
    Console.WriteLine("A partida continua.");
}
"""
FIM_PARTIDA_MEIO = FIM_PARTIDA.replace('minutos >= 10 && pontos > 21', 'minutos >= 10 || pontos > 21')
FIM_PARTIDA_CORRIGIDO = (FIM_PARTIDA.replace('minutos >= 10 && pontos > 21', 'minutos >= 10 || pontos >= 21')
                         .replace('// Este programa tem 2 erros na condição do if. Use a tabela da AT04 para encontrá-los.\n',
                                  '// Corrigido: || no lugar de && (basta uma condição) e >= no lugar de > (21 pontos já termina).\n'))

SA2_CABECALHO = """// SA2 - Alerta de condição da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Aula 6: classifica a leitura em CRÍTICO ou NÃO CRÍTICO.
// Limites didáticos (LOG-SA2): CRÍTICO quando a temperatura >= 85 °C ou a vibração >= 11 mm/s.

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Prensa P-07");
Console.WriteLine("==============================================");

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());
"""
SA2_PONTO_DE_PARTIDA = SA2_CABECALHO + """
// Escreva aqui a decisão: CRÍTICO ou NÃO CRÍTICO (AT05, Parte C).
"""
SA2_SOLUCAO = SA2_CABECALHO + """
if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else
{
    Console.WriteLine("Faixa: NÃO CRÍTICO");
}
"""
SA2_COM_E = SA2_SOLUCAO.replace('temperatura >= 85 || vibracao >= 11', 'temperatura >= 85 && vibracao >= 11')
SA2_COM_MAIOR = SA2_SOLUCAO.replace('temperatura >= 85 || vibracao >= 11', 'temperatura > 85 || vibracao > 11')

NORMAL = """// AT06 - Quando a prensa está NORMAL? (complementar)
// NORMAL: nenhum sensor chegou ao limite de ATENÇÃO (70 °C e 7 mm/s, limites didáticos da SA2).

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

if (temperatura < 70 && vibracao < 7)
{
    Console.WriteLine("NORMAL");
}
else
{
    Console.WriteLine("Não está NORMAL: ATENÇÃO ou CRÍTICO (as duas faixas entram na Aula 7).");
}
"""

DEMO_INICIO = """// Demonstração do docente (E3): passa de fase?
// Regra do jogo: passa de fase quem juntou pelo menos 100 moedas E ainda tem energia.
// As leituras já estão prontas. A decisão é escrita ao vivo, com a turma.

Console.Write("Moedas juntadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Energia: ");
int energia = Convert.ToInt32(Console.ReadLine());

"""

PROGRAMAS = {
    ALUNO / 'Exemplo_BarraDeEnergia': BARRA,
    ALUNO / 'Exemplo_PassaDeFase': PASSA_FASE,
    ALUNO / 'Exemplo_CartoesFutsal': CARTOES,
    ALUNO / 'AT02_BonusArtilheiro': BONUS_INICIO,
    ALUNO / 'AT04_FimDePartida': FIM_PARTIDA,
    DOC / 'Demonstracao_PassaDeFase': DEMO_INICIO,
    GAB / 'AT02_BonusArtilheiro_solucao': BONUS_SOLUCAO,
    GAB / 'AT04_FimDePartida_corrigido': FIM_PARTIDA_CORRIGIDO,
    GAB / 'SA2_AlertaP07': SA2_SOLUCAO,
    GAB / 'AT06_PrensaNormal_solucao': NORMAL,
}

# Leituras da AT05 da Aula 5 (mesmos números), com a vírgula que o aluno digita no Windows em português
LEITURAS = [('65,0', '4,2'), ('70,0', '3,0'), ('69,9', '6,9'), ('84,9', '6,5'), ('85,0', '2,0'),
            ('60,0', '7,0'), ('72,0', '11,0'), ('90,0', '12,5'), ('55,0', '10,9'), ('86,0', '8,0')]
CASOS_FIM = [('tempo acabou', [10, 15]), ('chegou a 21', [7, 21]), ('as duas', [10, 21]), ('nenhuma', [5, 12]),
             ('as duas, 22 pontos', [10, 22])]
CASOS = {
    'Exemplo_BarraDeEnergia': [('energia 80', [80]), ('energia 25 (limite)', [25]), ('energia 26', [26]),
                               ('energia 0', [0])],
    'Exemplo_PassaDeFase': [('120 moedas, energia 50', [120, 50]), ('100 moedas, energia 1 (limites)', [100, 1]),
                            ('99 moedas', [99, 80]), ('sem energia', [150, 0])],
    'Exemplo_CartoesFutsal': [('1 amarelo', [1, 0]), ('2 amarelos', [2, 0]), ('1 vermelho', [0, 1]),
                              ('1 amarelo e 1 vermelho', [1, 1])],
    'AT02_BonusArtilheiro': [('3 gols (arquivo inicial)', [3, 0])],
    'AT02_BonusArtilheiro_passo1': [('3 gols', [3, 0]), ('1 gol e 2 assistências', [1, 2])],
    'AT02_BonusArtilheiro_passo2': [('1 gol e 2 assistências', [1, 2]), ('2 gols e 1 assistência', [2, 1])],
    'AT02_BonusArtilheiro_solucao': [('3 gols', [3, 0]), ('1 gol e 2 assistências', [1, 2]),
                                     ('2 gols e 1 assistência', [2, 1]), ('nenhum', [0, 0]),
                                     ('4 gols e 3 assistências', [4, 3])],
    'AT04_FimDePartida': CASOS_FIM,
    'AT04_FimDePartida_meio': CASOS_FIM,
    'AT04_FimDePartida_corrigido': CASOS_FIM,
    'Demonstracao_PassaDeFase': [('sem decisão ainda', [120, 50])],
    'SA2_AlertaP07': [(f'leitura {k}', list(v)) for k, v in enumerate(LEITURAS, 1)]
                     + [('84.9 com ponto (erro comum)', ['84.9', '6,5']),
                        ('leitura impossível: -300 °C', ['-300', '2,0']),
                        ('leitura impossível: 500 °C e -4 mm/s', ['500', '-4'])],
    'SA2_AlertaP07_com_E': [('leitura 5', ['85,0', '2,0']), ('leitura 7', ['72,0', '11,0']),
                            ('leitura 8', ['90,0', '12,5'])],
    'SA2_AlertaP07_com_maior': [('leitura 5', ['85,0', '2,0']), ('leitura 7', ['72,0', '11,0'])],
    'AT06_PrensaNormal_solucao': [(f'leitura {k}', list(v)) for k, v in enumerate(LEITURAS, 1)],
}
VARIANTES_TESTE = {  # versões intermediárias ou com erro, só para o teste (não vão para o material)
    'AT02_BonusArtilheiro_passo1': BONUS_PASSO1,
    'AT02_BonusArtilheiro_passo2': BONUS_PASSO2,
    'AT04_FimDePartida_meio': FIM_PARTIDA_MEIO,
    'SA2_AlertaP07_com_E': SA2_COM_E,
    'SA2_AlertaP07_com_maior': SA2_COM_MAIOR,
}

AUTOR_ALUNO = c5.AUTOR_ALUNO
MSG_FLUXO = 'Fluxograma da faixa CRÍTICO da P-07'
MSG_SA2 = 'Classifica a leitura da P-07 em CRÍTICO ou não'
ARQ_FLUXO = 'SA2_Fluxograma_P07.drawio'


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))
    (ALUNO / 'SA2_ponto_de_partida.txt').write_text(SA2_PONTO_DE_PARTIDA, encoding='utf-8-sig')
    print('arquivo:', (ALUNO / 'SA2_ponto_de_partida.txt').relative_to(AULA))


def tela(saida: str, codigo: str, entradas: list) -> str:
    """Tela do console como o aluno a vê: cada valor digitado aparece depois do texto do Console.Write."""
    prompts = [linha.split('Console.Write("', 1)[1].rsplit('");', 1)[0]
               for linha in codigo.splitlines() if linha.strip().startswith('Console.Write("')]
    assert len(prompts) == len(entradas), (prompts, entradas)
    pos, partes = 0, []
    for p, valor in zip(prompts, entradas):
        i = saida.index(p, pos) + len(p)
        partes.append(saida[pos:i] + f'{valor}\n')
        pos = i
    return ''.join(partes) + saida[pos:]


def compilar_e_executar(destino: Path, codigo: str, casos):
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    avisos = [l for l in b.stdout.splitlines() if ': warning ' in l or ': error ' in l]
    execucoes = []
    for nome, entradas in casos:
        r = subprocess.run(['dotnet', 'run', '--no-build'], cwd=destino, input=''.join(f'{v}\n' for v in entradas),
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        execucoes.append({'caso': nome, 'entradas': entradas, 'codigo_saida': r.returncode,
                          'tela': tela(r.stdout, codigo, entradas)})
    return {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': execucoes}


def testar():
    c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    resultado = {'git_versao': c5.git(BUILD, '--version'),
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(),
                 'data': time.strftime('%d/%m/%Y'), 'programas': {}, 'roteiros': {}}
    projetos = {p.name: (p, c) for p, c in PROGRAMAS.items()}
    projetos.update({n: (None, c) for n, c in VARIANTES_TESTE.items()})
    for nome, (pasta, codigo) in projetos.items():
        destino = BUILD / 'programas' / nome
        destino.mkdir(parents=True)
        (destino / f'{nome}.csproj').write_text(CSPROJ, encoding='utf-8')
        (destino / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        res = compilar_e_executar(destino, codigo, CASOS[nome])
        resultado['programas'][nome] = res
        print(f'{nome}: build {"ok" if res["build_ok"] else "FALHOU"}, {len(res["avisos_erros"])} avisos/erros')
        for e in res['execucoes']:
            print(f'  -- {e["caso"]} (saída {e["codigo_saida"]})')
            print('     ' + e['tela'].rstrip().replace('\n', '\n     '))

    # AT05 — o repositório da SA1 como ficou no fim da Aula 5 (três commits), e as etapas da SA2 de hoje
    sol = BUILD / 'LOG' / 'Aula04' / 'SA1_FechamentoTurno'
    proj = sol / 'SA1_FechamentoTurno'
    proj.mkdir(parents=True)
    (proj / 'SA1_FechamentoTurno.csproj').write_text(CSPROJ, encoding='utf-8')
    codigo_sa1 = c5.SA1_SOLUCAO.read_text(encoding='utf-8-sig')
    (sol / 'SA1_FechamentoTurno.slnx').write_text(
        '<Solution>\n  <Project Path="SA1_FechamentoTurno/SA1_FechamentoTurno.csproj" />\n</Solution>\n',
        encoding='utf-8')
    c5.gitignore_dotnet(sol)
    c5.git(sol, 'init', '-q', '-b', 'master')
    c5.git(sol, 'config', 'user.name', AUTOR_ALUNO[0])
    c5.git(sol, 'config', 'user.email', AUTOR_ALUNO[1])
    marcador = 'Console.WriteLine($"Atingimento da meta:'
    linhas = (c5.SA1_CABECALHO + codigo_sa1).split('\n')
    i = next(k for k, l in enumerate(linhas) if l.startswith(marcador))
    versoes = [('Versão entregue da SA1', codigo_sa1),
               ('Acrescenta o nome da autora no cabeçalho', c5.SA1_CABECALHO + codigo_sa1),
               ('Mostra as horas efetivas', '\n'.join(linhas[:i] + [c5.SA1_LINHA_HORAS.rstrip('\n')] + linhas[i:]))]
    for msg, codigo in versoes:
        (proj / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        c5.git(sol, 'add', '.')
        c5.git(sol, 'commit', '-q', '-m', msg)
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)   # bin e obj, ignorados

    r = c5.Roteiro('AT05', sol)
    r.git('log', '--oneline')
    r.git('status')
    fluxo = DOC / 'Gabaritos' / 'drawio' / 'AT05_P07_Critico_solucao.drawio'
    shutil.copyfile(fluxo, sol / ARQ_FLUXO)
    r.passos.append({'comando': f'(draw.io) salva {ARQ_FLUXO} na pasta do repositório', 'codigo_saida': 0, 'saida': ''})
    r.git('status')
    r.git('add', ARQ_FLUXO)
    r.git('commit', '-m', MSG_FLUXO)
    r.dotnet('new', 'console', '-n', 'SA2_AlertaP07')
    r.dotnet('sln', 'add', 'SA2_AlertaP07')
    resultado['slnx_depois'] = (sol / 'SA1_FechamentoTurno.slnx').read_text(encoding='utf-8')
    resultado['program_cs_modelo'] = (sol / 'SA2_AlertaP07' / 'Program.cs').read_text(encoding='utf-8-sig')
    r.git('status')
    r.editar('SA2_AlertaP07/Program.cs', SA2_SOLUCAO, 'cola o ponto de partida e escreve o if/else')
    for k, (t, v) in enumerate(LEITURAS[4:8], 5):
        r.dotnet('run', '--project', 'SA2_AlertaP07', entrada=f'{t}\n{v}\n')
        r.passos[-1]['tela'] = tela(r.passos[-1]['saida'], SA2_SOLUCAO, [t, v])
    r.git('status')
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', MSG_SA2)
    r.git('log', '--oneline')
    r.git('ls-files')
    resultado['roteiros']['AT05_SA2'] = r.passos
    (BUILD / 'execucoes.json').write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding='utf-8')
    print('\nRoteiro AT05:')
    for p in r.passos:
        print('>', p['comando'], f'[{p["codigo_saida"]}]')
        if p['saida']:
            print('  ' + p['saida'].replace('\n', '\n  '))


if __name__ == '__main__':
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar()
