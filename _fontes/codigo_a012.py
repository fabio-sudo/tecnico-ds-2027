# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 12 de LOG (matrizes; a tabela máquina × hora do turno) e testa as atividades.

Formato (docente, 23/12/2026: "pode continuar sem precisar da minha aprovação [...] com os exemplos como esta montado"):
a tabela no papel, a batalha naval em duplas, o campeonato e o videogame no Visual Studio, a troca de linha com coluna
provocada de propósito e a tabela das três prensas no Monitor de Turno. As contas continuam direto no programa: os métodos
são da Aula 14. A tabela vem escrita no código; na Aula 13 ela vem do arquivo do coletor.

Regras únicas da aula: primeiro a linha, depois a coluna; as duas contam a partir do 0; o laço de dentro dá a volta
completa para cada volta do laço de fora; o total nasce dentro do laço de fora.

Uso: python codigo_a012.py                    gera os arquivos
     python codigo_a012.py testar NOME...     refaz só os programas indicados
     python codigo_a012.py testar             compila e executa tudo em build/a012 e refaz o roteiro do Git
"""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a009 as c9
import codigo_a010 as c10
import codigo_a011 as c11
from codigo_a008 import final, troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_012'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a012'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos: de três vetores para uma matriz
CESTAS_VETORES = """// Exemplo resolvido: as cestas de três jogadoras, um vetor para cada uma
// Três vetores, três laços iguais. E se fossem 10 jogadoras?

int[] ana = { 4, 9, 2, 7 };
int[] bia = { 6, 3, 8, 5 };
int[] lia = { 1, 10, 0, 12 };

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{ana[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{bia[jogo],4}");
}

Console.WriteLine();

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{lia[jogo],4}");
}

Console.WriteLine();
"""
CESTAS_MATRIZ = """// Exemplo resolvido: as cestas de três jogadoras, com uma matriz
// linha: jogadora (3); coluna: jogo (4)

int[,] cestas =
{
    { 4, 9, 2, 7 },
    { 6, 3, 8, 5 },
    { 1, 10, 0, 12 }
};

for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        Console.Write($"{cestas[linha, coluna],4}");
    }

    Console.WriteLine();
}
"""
DEMO = troca(CESTAS_VETORES, (
    '// Exemplo resolvido: as cestas de três jogadoras, um vetor para cada uma\n// Três vetores, três laços iguais. E se fossem 10 jogadoras?\n',
    '// Demonstração do docente (E2): de três vetores para uma matriz\n// Ponto de partida: um vetor e um laço para cada jogadora. A matriz é escrita ao vivo, no lugar dos três.\n'))
_M = CESTAS_MATRIZ[CESTAS_MATRIZ.index('int[,]'):CESTAS_MATRIZ.index('for (int linha')]
QUANTAS_VEZES = _M + """int escritas = 0;
int trocas = 0;

for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        escritas = escritas + 1;
    }

    trocas = trocas + 1;
}

Console.WriteLine($"{escritas} escritas e {trocas} trocas de linha");
"""

CESTAS_TOTAIS = """// Exemplo resolvido: as cestas com o total de cada jogadora e o de cada jogo
// linha: jogadora (3); coluna: jogo (4)

string[] nomes = { "Ana", "Bia", "Lia" };
""" + _M.rstrip() + """
int jogadoras = 3;
int jogos = 4;

// total da linha: a jogadora fica no laço de fora
for (int jogadora = 0; jogadora < jogadoras; jogadora++)
{
    int total = 0;   // começa de novo a cada jogadora

    for (int jogo = 0; jogo < jogos; jogo++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"{nomes[jogadora]}: {total} cestas");
}

// total da coluna: o jogo passa para o laço de fora
for (int jogo = 0; jogo < jogos; jogo++)
{
    int total = 0;   // começa de novo a cada jogo

    for (int jogadora = 0; jogadora < jogadoras; jogadora++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"Jogo {jogo + 1}: {total} cestas");
}
"""

# ---------------------------------------------------------------- linha trocada com coluna (para no meio, de propósito)
TROCADA = """// Exemplo: a linha trocada com a coluna
// Este programa para no meio, de propósito. A matriz tem 3 linhas (0, 1 e 2) e 4 colunas (0, 1, 2 e 3).

int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};

for (int time = 0; time < 3; time++)
{
    for (int rodada = 0; rodada < 4; rodada++)
    {
        Console.Write($"{gols[rodada, time],5}");
    }

    Console.WriteLine();
}
"""

# ---------------------------------------------------------------- AT01 — o mapa do jogo (papel): programas de conferência
MAPA = """int[,] mapa =
{
    { 5, 0, 8, 2 },
    { 1, 9, 6, 4 },
    { 7, 3, 12, 0 }
};

"""
MAPA_A = MAPA + ''.join(f'Console.WriteLine({e});\n' for e in ('mapa[0, 2]', 'mapa[2, 0]', 'mapa[1, 3]', 'mapa[1, 1] + 1', 'mapa[1, 1 + 1]', 'mapa[2, 3]'))
MAPA_B = MAPA + """mapa[0, 1] = 10;
mapa[2, 2] = mapa[2, 2] + 1;
mapa[1, 0] = mapa[0, 3];

for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        Console.Write($"{mapa[linha, coluna],4}");
    }

    Console.WriteLine();
}
"""
MAPA_C = MAPA + """for (int linha = 0; linha < 3; linha++)
{
    int total = 0;

    for (int coluna = 0; coluna < 4; coluna++)
    {
        total = total + mapa[linha, coluna];
    }

    Console.WriteLine($"Linha {linha}: {total} moedas");
}
"""

# ---------------------------------------------------------------- AT02 — batalha naval: o mapa de treino do slide
NAVAL = """int[,] mapa =
{
    { 0, 1, 0, 0, 0 },
    { 0, 0, 0, 1, 0 },
    { 1, 0, 0, 0, 1 },
    { 0, 0, 1, 0, 1 }
};

"""
TIROS = [('mapa[1, 3]', '1'), ('mapa[3, 1]', '0'), ('mapa[4, 2]', 'não existe'), ('mapa[3, 4]', '1')]   # o treino, na ordem
NAVAL_TREINO = NAVAL + ''.join(f'Console.WriteLine({e});\n' for e, r in TIROS if r != 'não existe')
NAVAL_FORA = NAVAL + 'Console.WriteLine(mapa[4, 2]);\n'
NAVAL_TOTAIS = NAVAL + """for (int linha = 0; linha < 4; linha++)
{
    int navios = 0;

    for (int coluna = 0; coluna < 5; coluna++)
    {
        navios = navios + mapa[linha, coluna];
    }

    Console.Write($"L{linha}={navios} ");
}

for (int coluna = 0; coluna < 5; coluna++)
{
    int navios = 0;

    for (int linha = 0; linha < 4; linha++)
    {
        navios = navios + mapa[linha, coluna];
    }

    Console.Write($"C{coluna}={navios} ");
}

Console.WriteLine();
"""

# ---------------------------------------------------------------- AT03 — prática guiada: a tabela do campeonato
CAMP_INICIO = """// AT03 - A tabela do campeonato (prática guiada)
// Um vetor e um laço para cada time. Com 3 times, já são três laços iguais.

int[] gols1A = { 2, 0, 3, 1 };
int[] gols1B = { 1, 1, 0, 2 };
int[] gols1C = { 0, 4, 1, 2 };

int total1A = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1A = total1A + gols1A[rodada];
}

Console.WriteLine($"1A: {total1A} gols");

int total1B = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1B = total1B + gols1B[rodada];
}

Console.WriteLine($"1B: {total1B} gols");

int total1C = 0;

for (int rodada = 0; rodada < 4; rodada++)
{
    total1C = total1C + gols1C[rodada];
}

Console.WriteLine($"1C: {total1C} gols");
"""
C_CAB = """// AT03 - A tabela do campeonato (prática guiada)
// linha: time (3); coluna: rodada (4)

string[] nomes = { "1A", "1B", "1C" };
int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};
int times = 3;
int rodadas = 4;

"""
CAMP_P2 = C_CAB + """for (int time = 0; time < times; time++)
{
    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.WriteLine($"{nomes[time]}, rodada {rodada + 1}: {gols[time, rodada]}");
    }
}
"""
CAMP_P3 = C_CAB + """Console.WriteLine("     R1   R2   R3   R4");

for (int time = 0; time < times; time++)
{
    Console.Write(nomes[time]);

    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.Write($"{gols[time, rodada],5}");
    }

    Console.WriteLine();
}
"""
CAMP = C_CAB + """Console.WriteLine("     R1   R2   R3   R4   Total");

for (int time = 0; time < times; time++)
{
    int total = 0;   // acumulador: começa de novo a cada time

    Console.Write(nomes[time]);

    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.Write($"{gols[time, rodada],5}");
        total = total + gols[time, rodada];
    }

    Console.WriteLine($"{total,8}");
}
"""
CAMP_4_TIMES = troca(CAMP, ('{ "1A", "1B", "1C" }', '{ "1A", "1B", "1C", "1D" }'), ('    { 0, 4, 1, 2 }\n', '    { 0, 4, 1, 2 },\n    { 3, 3, 0, 1 }\n'),
                     ('int times = 3;', 'int times = 4;'), ('time (3)', 'time (4)'))

# ---------------------------------------------------------------- AT04 — o placar das fases
PLACAR_INICIO = """// AT04 - O placar das fases
// linha: jogador (2); coluna: fase (3). A tabela mostra o total de cada jogador, mas não o de cada fase.

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos = new int[jogadores, fases];   // 2 x 3 = 6 lugares, todos começando com 0

for (int jogador = 0; jogador < jogadores; jogador++)
{
    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"Pontos de {nomes[jogador]} na fase {fase + 1}: ");
        pontos[jogador, fase] = Convert.ToInt32(Console.ReadLine());
    }
}

Console.WriteLine();
Console.WriteLine("        F1    F2    F3   Total");

for (int jogador = 0; jogador < jogadores; jogador++)
{
    int totalDoJogador = 0;

    Console.Write($"{nomes[jogador]} ");

    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"{pontos[jogador, fase],6}");
        totalDoJogador = totalDoJogador + pontos[jogador, fase];
    }

    Console.WriteLine($"{totalDoJogador,8}");
}
"""
PLACAR_COLUNA = """
int totalGeral = 0;

Console.Write("Soma");

for (int fase = 0; fase < fases; fase++)
{
    int totalDaFase = 0;   // acumulador: começa de novo a cada fase

    for (int jogador = 0; jogador < jogadores; jogador++)
    {
        totalDaFase = totalDaFase + pontos[jogador, fase];
    }

    Console.Write($"{totalDaFase,6}");
    totalGeral = totalGeral + totalDaFase;
}

Console.WriteLine($"{totalGeral,8}");
"""
PLACAR = troca(PLACAR_INICIO, ('A tabela mostra o total de cada jogador, mas não o de cada fase.', 'A tabela mostra o total de cada jogador e o de cada fase.')) + PLACAR_COLUNA

# ---------------------------------------------------------------- exemplo que serve de modelo para a AT05
P_CAB = """// Exemplo resolvido: os passos do grupo, no relógio
// linha: pessoa (3); coluna: dia (4). A meta é de 8000 passos por dia.

string[] nomes = { "Ana", "Bia", "Leo" };
int[,] passos =
{
    { 6000, 9500, 8000, 4500 },
    { 10200, 7800, 12000, 10000 },
    { 3000, 5000, 8100, 3900 }
};
int pessoas = 3;
int dias = 4;

"""
P_LINHAS = """Console.WriteLine("      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta");

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    double soma = 0;      // acumulador: começa de novo a cada pessoa
    int diasNaMeta = 0;   // contador: começa de novo a cada pessoa

    Console.Write($"{nomes[pessoa]} ");

    for (int dia = 0; dia < dias; dia++)
    {
        Console.Write($"{passos[pessoa, dia],7}");
        soma = soma + passos[pessoa, dia];

        if (passos[pessoa, dia] >= 8000)
        {
            diasNaMeta = diasNaMeta + 1;
        }
    }

    double media = soma / dias;
    Console.WriteLine($"{media,8:F0}{diasNaMeta,6}");
}
"""
P_COLUNAS = """
int total = 0;

Console.Write("Meta");

for (int dia = 0; dia < dias; dia++)
{
    int pessoasNaMeta = 0;   // contador: começa de novo a cada dia

    for (int pessoa = 0; pessoa < pessoas; pessoa++)
    {
        if (passos[pessoa, dia] >= 8000)
        {
            pessoasNaMeta = pessoasNaMeta + 1;
        }
    }

    Console.Write($"{pessoasNaMeta,7}");
    total = total + pessoasNaMeta;
}

Console.WriteLine($"   Total: {total}");
"""
PASSOS = P_CAB + P_LINHAS + P_COLUNAS

# ---------------------------------------------------------------- AT05 — desafio: a tabela das prensas (Etapa 2)
TURNO_A = """    { 61.0, 63.5, 66.0, 64.0 },
    { 68.0, 72.5, 91.0, 64.5 },
    { 70.0, 75.5, 73.0, 69.5 }
"""
TURNO_B = """    { 70.0, 70.0, 70.0, 70.0 },
    { 50.0, 60.0, 70.0, 80.0 },
    { 69.5, 69.5, 69.5, 69.5 }
"""
DADOS = """
// A tabela do turno: linha = prensa (3); coluna = hora (4)
string[] prensas = { "P-03", "P-07", "P-09" };
double[,] tabela =
{
""" + TURNO_A + """};
int maquinas = 3;
int horas = 4;
"""
CAB = ('// Etapa 2, em andamento: as leituras da P-07 ficam guardadas num vetor, com lista e alertas.', '// Etapa 2: as leituras da P-07 num vetor e a tabela das prensas numa matriz, com média e alertas.')
M_LEIT = '    Console.WriteLine("3 - Ver leituras do turno");\n'
SAIR = '    else if (opcao == 0)\n'
MENU4 = [CAB, (c11.VETOR, c11.VETOR + DADOS), (M_LEIT, M_LEIT + '    Console.WriteLine("4 - Ver tabela das prensas");\n'), ('Escolha 1, 2, 3 ou 0.', 'Escolha 1, 2, 3, 4 ou 0.')]
T_TIT = '        Console.WriteLine("TABELA DO TURNO - temperatura em °C");\n'
B_CORPO = """        Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4");

        for (int maquina = 0; maquina < maquinas; maquina++)
        {
            Console.Write($"{prensas[maquina]}   ");

            for (int hora = 0; hora < horas; hora++)
            {
                Console.Write($"{tabela[maquina, hora],8:F1}");
            }

            Console.WriteLine();
        }
"""
C_CORPO = """        Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas");

        for (int maquina = 0; maquina < maquinas; maquina++)
        {
            double soma = 0;   // acumulador: começa de novo a cada prensa
            int alertas = 0;   // contador: começa de novo a cada prensa

            Console.Write($"{prensas[maquina]}   ");

            for (int hora = 0; hora < horas; hora++)
            {
                Console.Write($"{tabela[maquina, hora],8:F1}");
                soma = soma + tabela[maquina, hora];

                if (tabela[maquina, hora] >= 70)
                {
                    alertas = alertas + 1;
                }
            }

            double media = soma / horas;
            Console.WriteLine($"{media,8:F1}{alertas,9}");
        }
"""
D_CORPO = """
        int totalDeAlertas = 0;

        Console.Write("Alertas");

        for (int hora = 0; hora < horas; hora++)
        {
            int alertasDaHora = 0;   // contador: começa de novo a cada hora

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                if (tabela[maquina, hora] >= 70)
                {
                    alertasDaHora = alertasDaHora + 1;
                }
            }

            Console.Write($"{alertasDaHora,8}");
            totalDeAlertas = totalDeAlertas + alertasDaHora;
        }

        Console.WriteLine($"   Total: {totalDeAlertas}");
"""


def opcao4(corpo):
    return '    else if (opcao == 4)\n    {\n' + T_TIT + corpo + '    }\n'


def monitor(corpo):
    return troca(c11.AULA11, *MENU4, (SAIR, opcao4(corpo) + SAIR))


PARTE_B, PARTE_C, ETAPA2 = monitor(B_CORPO), monitor(C_CORPO), monitor(C_CORPO + D_CORPO)
ETAPA2_COM_NOME = troca(ETAPA2, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
ETAPA2_B = troca(ETAPA2, (TURNO_A, TURNO_B))
PONTO_AULA11 = c11.AULA11
OPCAO4 = opcao4(C_CORPO + D_CORPO)

# ---------------------------------------------------------------- AT06 — complementar: batalha naval no computador
BATALHA = """// AT06 - Batalha naval no computador (complementar)
// linha: 0 a 3; coluna: 0 a 4. No mapa, 1 é navio e 0 é água.

int[,] mapa =
{
    { 0, 1, 0, 0, 0 },
    { 0, 0, 0, 1, 0 },
    { 1, 0, 0, 0, 1 },
    { 0, 0, 1, 0, 1 }
};
int acertos = 0;

for (int tiro = 1; tiro <= 5; tiro++)
{
    int linha = -1;    // ainda não escolheu
    int coluna = -1;   // ainda não escolheu

    while (linha < 0 || linha > 3)
    {
        Console.Write($"Tiro {tiro}, linha de 0 a 3: ");
        linha = Convert.ToInt32(Console.ReadLine());
    }

    while (coluna < 0 || coluna > 4)
    {
        Console.Write($"Tiro {tiro}, coluna de 0 a 4: ");
        coluna = Convert.ToInt32(Console.ReadLine());
    }

    if (mapa[linha, coluna] == 1)
    {
        Console.WriteLine("Acertou!");
        acertos = acertos + 1;
        mapa[linha, coluna] = 0;   // o navio afundou
    }
    else
    {
        Console.WriteLine("Água.");
    }
}

Console.WriteLine($"Acertos: {acertos} em 5 tiros");
"""

# ---------------------------------------------------------------- respostas da verificação do Material Teórico
_N = 'int[,] notas = { { 10, 20, 30 }, { 40, 50, 60 } };\n\n'
MT_VERIFICA = _N + ''.join(f'Console.WriteLine({e});\n' for e in ('notas[0, 2]', 'notas[1, 0]', 'notas[1, 2]', 'notas[0, 1] + 1', 'notas[0, 1 + 1]', 'notas.Length')) + 'notas[1, 1] = 55;\nConsole.WriteLine(notas[1, 1]);\nConsole.WriteLine(notas[2, 0]);\n'
MT_VAZIA = 'int[,] placar = new int[2, 3];\nplacar[1, 2] = 8;\nConsole.WriteLine($"{placar[0, 0]} {placar[1, 2]} {placar.Length}");\n'

C1 = [300, 450, 200, 250, 500, 400]
C2 = [100, 100, 100, 0, 0, 0]
_TROCA_CONTADORES = ("""            double soma = 0;   // acumulador: começa de novo a cada prensa
            int alertas = 0;   // contador: começa de novo a cada prensa

""", '')
ERROS = {   # nome: (código, casos) — versões com os erros típicos, para o gabarito e o guia
    'E1_linha_trocada_com_coluna': (troca(CAMP, ('{gols[time, rodada],5}', '{gols[rodada, time],5}')), [[]]),
    'E2_trocada_em_tabela_quadrada': (TROCADA.replace('{ 2, 0, 3, 1 }', '{ 2, 0, 3 }').replace('{ 1, 1, 0, 2 }', '{ 1, 1, 0 }').replace('{ 0, 4, 1, 2 }', '{ 0, 4, 1 }').replace('rodada < 4', 'rodada < 3'), [[]]),
    'E3_total_fora_do_laco_de_fora': (troca(CAMP, ('    int total = 0;   // acumulador: começa de novo a cada time\n\n', ''), ('int rodadas = 4;\n', 'int rodadas = 4;\nint total = 0;\n')), [[]]),
    'E4_total_dentro_do_laco_de_dentro': (troca(CAMP, ('    int total = 0;   // acumulador: começa de novo a cada time\n\n', ''), ('        Console.Write($"{gols[time, rodada],5}");\n', '        int total = 0;\n        Console.Write($"{gols[time, rodada],5}");\n')), []),
    'E5_writeline_em_cada_valor': (troca(CAMP_P3, ('        Console.Write($"{gols', '        Console.WriteLine($"{gols')), [[]]),
    'E6_sem_trocar_de_linha': (troca(CAMP_P3, ('\n    Console.WriteLine();\n', '')), [[]]),
    'E7_dois_colchetes': (troca(CAMP, ('{gols[time, rodada],5}', '{gols[time][rodada],5}')), []),
    'E8_um_indice_so': (troca(CAMP, ('total + gols[time, rodada]', 'total + gols[rodada]')), []),
    'E9_sem_a_virgula_no_tipo': (troca(CAMP, ('int[,] gols', 'int[] gols')), []),
    'E10_virgula_decimal_na_tabela': (troca(ETAPA2, ('{ 61.0, 63.5, 66.0, 64.0 }', '{ 61,0, 63,5, 66,0, 64,0 }')), []),
    'E11_linha_com_valor_a_menos': (troca(CAMP, ('{ 1, 1, 0, 2 }', '{ 1, 1, 0 }')), []),
    'E12_length_na_coluna': (troca(CAMP, ('rodada < rodadas', 'rodada < gols.Length')), [[]]),
    'E13_menor_ou_igual': (troca(CAMP, ('rodada < rodadas', 'rodada <= rodadas')), [[]]),
    'E14_mesmo_nome_nos_dois': (troca(CESTAS_MATRIZ, ('int coluna = 0; coluna < 4; coluna++', 'int linha = 0; linha < 4; linha++'), ('[linha, coluna]', '[linha, linha]')), []),
    'E15_incremento_do_outro_laco': (troca(CESTAS_MATRIZ, ('coluna < 4; coluna++', 'coluna < 4; linha++')), [[]]),
    'E16_falta_uma_linha_na_tabela': (troca(CAMP, ('    { 1, 1, 0, 2 },\n    { 0, 4, 1, 2 }\n', '    { 1, 1, 0, 2 }\n')), [[]]),
    'E17_dividiu_pelas_maquinas': (troca(ETAPA2, ('soma / horas', 'soma / maquinas')), [[4, 0]]),
    'E18_soma_sem_zerar': (troca(ETAPA2, (_TROCA_CONTADORES[0], ''), ('Média  Alertas");\n', 'Média  Alertas");\n        double soma = 0;\n        int alertas = 0;\n')), [[4, 0]]),
    'E19_maior_que_70': (troca(ETAPA2, ('                if (tabela[maquina, hora] >= 70)\n                {\n                    alertas = ', '                if (tabela[maquina, hora] > 70)\n                {\n                    alertas = ')), [[4, 0]]),
    'E20_coluna_sem_zerar': (troca(ETAPA2, ('            int alertasDaHora = 0;   // contador: começa de novo a cada hora\n\n', ''), ('        int totalDeAlertas = 0;\n', '        int totalDeAlertas = 0;\n        int alertasDaHora = 0;\n')), [[4, 0]]),
    'E21_coluna_sem_trocar_os_lacos': (troca(ETAPA2, ("""        for (int hora = 0; hora < horas; hora++)
        {
            int alertasDaHora""", """        for (int maquina = 0; maquina < maquinas; maquina++)
        {
            int alertasDaHora"""), ("""            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                if""", """            for (int hora = 0; hora < horas; hora++)
            {
                if""")), [[4, 0]]),
    'E22_media_inteira': (troca(PASSOS, ('double soma = 0;      //', 'int soma = 0;         //'), ('{ 6000, 9500, 8000, 4500 }', '{ 6000, 9500, 8000, 4501 }'), ('{media,8:F0}', '{media,8:F2}')), [[]]),
    'E23_tabela_dentro_do_while': (troca(c11.AULA11, *[t for t in MENU4 if t[0] != c11.VETOR], (SAIR, opcao4(DADOS.replace('\n', '\n        ').rstrip() + '\n\n' + C_CORPO + D_CORPO) + SAIR)), [[4, 4, 0]]),
    'E24_getlength': (troca(CAMP, ('time < times', 'time < gols.GetLength(0)'), ('rodada < rodadas', 'rodada < gols.GetLength(1)')), [[]]),
    'E25_coluna_num_vetor': (troca(PLACAR, (PLACAR_COLUNA, """
Console.Write("Soma");

for (int fase = 0; fase < fases; fase++)
{
    Console.Write($"{totais[fase],6}");
}

Console.WriteLine();
"""), ('Console.WriteLine();\nConsole.WriteLine("        F1', 'int[] totais = new int[fases];\n\nConsole.WriteLine();\nConsole.WriteLine("        F1'), ('        totalDoJogador = totalDoJogador + pontos[jogador, fase];\n', '        totalDoJogador = totalDoJogador + pontos[jogador, fase];\n        totais[fase] = totais[fase] + pontos[jogador, fase];\n')), [C1]),
}

PROGRAMAS = {
    ALUNO / 'Exemplo_CestasComVetores': CESTAS_VETORES,
    ALUNO / 'Exemplo_CestasComMatriz': CESTAS_MATRIZ,
    ALUNO / 'Exemplo_CestasComTotais': CESTAS_TOTAIS,
    ALUNO / 'Exemplo_PassosDoGrupo': PASSOS,
    ALUNO / 'Exemplo_LinhaTrocada': TROCADA,
    ALUNO / 'AT03_TabelaDoCampeonato': CAMP_INICIO,
    ALUNO / 'AT04_PlacarDasFases': PLACAR_INICIO,
    DOC / 'Demonstracao_Cestas': DEMO,
    DOC / 'PontoDePartida_Aula11': PONTO_AULA11,
    GAB / 'AT03_TabelaDoCampeonato_solucao': CAMP,
    GAB / 'AT04_PlacarDasFases_solucao': PLACAR,
    GAB / 'AT06_BatalhaNaval_solucao': BATALHA,
    GAB / 'SA3_MonitorDeTurno_etapa2': ETAPA2_COM_NOME,
}
P07 = c11.T2     # opção 1 com 68; 72,5; 91; 64,5: a mesma média da linha P-07 da tabela
CASOS = {
    **{n: [[]] for n in ('Exemplo_CestasComVetores', 'Exemplo_CestasComMatriz', 'Exemplo_CestasComTotais', 'Exemplo_PassosDoGrupo', 'Exemplo_LinhaTrocada', 'Demonstracao_Cestas',
                         'DEMO_quantas_vezes', 'DEMO_quatro_jogadoras', 'AT01_parteA', 'AT01_parteB', 'AT01_parteC', 'AT02_treino', 'AT02_fora', 'AT02_totais',
                         'AT03_TabelaDoCampeonato', 'AT03_TabelaDoCampeonato_solucao', 'AT03_passo2_um_por_linha', 'AT03_passo3_tabela', 'AT03_quatro_times',
                         'MT_verifica', 'MT_vazia')},
    'AT04_PlacarDasFases': [C1], 'AT04_PlacarDasFases_solucao': [C1, C2],
    'AT06_BatalhaNaval_solucao': [[1, 3, 3, 1, 4, -1, 2, 5, 4, 1, 3, 0, 1]],
    'PontoDePartida_Aula11': [P07 + [2, 3, 0]],
    'SA3_MonitorDeTurno_etapa2': [[4, 0], P07 + [2, 3, 4, 7, 0], [2, 3, 4, 4, 0]],
    'AT05_parteB': [[4, 0]], 'AT05_parteC': [[4, 0]], 'AT05_turno_B': [[4, 0]], 'AT05_conferencia_P03': [[4, 0]],
}
VARIANTES = {
    'DEMO_quantas_vezes': QUANTAS_VEZES,
    'DEMO_quatro_jogadoras': troca(CESTAS_MATRIZ, ('    { 1, 10, 0, 12 }\n', '    { 1, 10, 0, 12 },\n    { 11, 2, 5, 3 }\n'), ('linha < 3', 'linha < 4'), ('jogadora (3)', 'jogadora (4)')),
    'AT01_parteA': MAPA_A, 'AT01_parteB': MAPA_B, 'AT01_parteC': MAPA_C,
    'AT02_treino': NAVAL_TREINO, 'AT02_fora': NAVAL_FORA, 'AT02_totais': NAVAL_TOTAIS,
    'AT03_passo2_um_por_linha': CAMP_P2, 'AT03_passo3_tabela': CAMP_P3, 'AT03_quatro_times': CAMP_4_TIMES,
    'AT05_parteB': PARTE_B, 'AT05_parteC': PARTE_C, 'AT05_turno_B': ETAPA2_B,
    'AT05_conferencia_P03': troca(ETAPA2, ('{ 61.0, 63.5, 66.0, 64.0 }', '{ 70.0, 70.0, 70.0, 70.0 }')),
    'MT_verifica': MT_VERIFICA, 'MT_vazia': MT_VAZIA,
}
for _n, (_c, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = _c, _v

MSG_COMMIT = 'Etapa 2: tabela das prensas com média e alertas'
SOLUCAO = c9.SOLUCAO
c10.BUILD, c10.CASOS = BUILD, CASOS     # um_programa e tela são os da Aula 10, com os casos e a pasta desta aula


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def roteiro_aula12():
    """O repositório das Aulas 9 a 11 (3 commits) recebe o código de hoje: o quarto commit do projeto."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (proj / f'{SOLUCAO}.csproj').write_text(CSPROJ, encoding='utf-8')
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    antes = c9.RoteiroFixo('Aulas 9 a 11', sol)
    antes.git('init')
    antes.dotnet('new', 'gitignore')
    antes.git('config', 'user.name', 'Ana Souza')
    antes.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((c9.MENU_COM_NOME, c9.MSG_COMMIT), (c10.ETAPA1_COM_NOME, c10.MSG_COMMIT), (c11.AULA11_COM_NOME, c11.MSG_COMMIT)):
        (proj / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        antes.git('add', '.')
        antes.git('commit', '-m', msg)
    (proj / 'Program.cs').write_text(ETAPA2_COM_NOME, encoding='utf-8-sig')
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj
    r = c9.RoteiroFixo('AT05', sol)
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_COMMIT)
    r.git('log', '--oneline')
    r.git('status')
    return r.passos


def resumo(n, r):
    if not r['build_ok']:
        return f'{n}: NÃO COMPILA {r["avisos_erros"]}'
    partes = [f'{e["caso"]} -> {final(e["tela"])[:70]}' + (f' (código {e["codigo_saida"]}: {e["erro"][:1]})' if e['codigo_saida'] else '') for e in r['execucoes']]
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
    with ThreadPoolExecutor(9) as ex:   # 8 programas por vez e o roteiro do Git ao lado
        rot = None if nomes else ex.submit(roteiro_aula12)
        for n, r in ex.map(c10.um_programa, [(n, codigos[n]) for n in (nomes or codigos)]):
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
