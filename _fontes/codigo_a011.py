# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 11 de LOG (vetores; as leituras do turno guardadas uma a uma) e testa as atividades.

Formato autorizado pelo docente em 23/12/2026 ("Pode começar"): os armários numerados no papel, o vetor humano com
cartões, os gols jogo a jogo e o ranking do videogame no Visual Studio, a posição que não existe provocada de propósito e o
Monitor de Turno com as leituras da P-07 guardadas, listadas e com alertas. As contas ficam direto no programa: os métodos
são da Aula 14.

Regras únicas da aula: a primeira posição é a 0; o laço vai de 0 até "menor que o tamanho"; para as pessoas, a contagem
começa em 1, e por isso a tela mostra i + 1.

O repositório da SA3 continua: Aula 9 (menu), Aula 10 (Etapa 1) e, hoje, o terceiro commit.

Uso: python codigo_a011.py                    gera os arquivos
     python codigo_a011.py testar NOME...     refaz só os programas indicados
     python codigo_a011.py testar             compila e executa tudo em build/a011 e refaz o roteiro do Git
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
from codigo_a008 import final, troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_011'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a011'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos: de cinco variáveis para um vetor
CAMISAS_SEM = """// Exemplo resolvido: as camisas do vestiário, uma variável para cada armário
// Com 5 armários já são 10 linhas. E se fossem 24?

int camisa0 = 10;
int camisa1 = 7;
int camisa2 = 9;
int camisa3 = 23;
int camisa4 = 5;

Console.WriteLine($"Armário 0: camisa {camisa0}");
Console.WriteLine($"Armário 1: camisa {camisa1}");
Console.WriteLine($"Armário 2: camisa {camisa2}");
Console.WriteLine($"Armário 3: camisa {camisa3}");
Console.WriteLine($"Armário 4: camisa {camisa4}");
"""
CAMISAS_COM = """// Exemplo resolvido: as camisas do vestiário, com um vetor
// Um nome só para todos os armários. O número entre colchetes escolhe o armário.

int[] camisas = { 10, 7, 9, 23, 5 };

for (int i = 0; i < camisas.Length; i++)
{
    Console.WriteLine($"Armário {i}: camisa {camisas[i]}");
}
"""
DEMO = troca(CAMISAS_SEM, (
    '// Exemplo resolvido: as camisas do vestiário, uma variável para cada armário\n// Com 5 armários já são 10 linhas. E se fossem 24?\n',
    '// Demonstração do docente (E2): de cinco variáveis para um vetor\n// Ponto de partida: uma variável para cada armário. O vetor é escrito ao vivo, no lugar das cinco.\n'))

# ---------------------------------------------------------------- a posição que não existe (Guia do Visual Studio, seção 16)
PARA = """// Exemplo: a posição que não existe
// Este programa para no meio, de propósito. O vetor tem 4 posições: 0, 1, 2 e 3.

int[] gols = { 2, 0, 3, 1 };

for (int i = 0; i <= gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}
"""

# ---------------------------------------------------------------- AT01 — os baús do jogo (papel): programas de conferência
BAUS = 'int[] moedas = { 15, 8, 30, 8, 12, 20 };\n\n'
BAUS_A = BAUS + ''.join(f'Console.WriteLine({e});\n' for e in ('moedas.Length', 'moedas[0]', 'moedas[2]', 'moedas[5]', 'moedas[2] + 1', 'moedas[2 + 1]', 'moedas[moedas.Length - 1]'))
BAUS_B = BAUS + """moedas[1] = 50;
moedas[4] = moedas[4] + 3;
moedas[0] = moedas[5];

for (int i = 0; i < moedas.Length; i++)
{
    Console.WriteLine($"{i}: {moedas[i]}");
}
"""
BAUS_C = BAUS + """int bausCheios = 0;
int i = 0;

for (i = 0; i < moedas.Length; i++)
{
    if (moedas[i] > 10)
    {
        bausCheios = bausCheios + 1;
    }

    Console.WriteLine($"{i}: {moedas[i]} -> {bausCheios}");
}

Console.WriteLine($"i no fim: {i}");
"""

# ---------------------------------------------------------------- exemplo da contagem com vetor
PASSOS = """// Exemplo resolvido: os passos da semana, no relógio
// O vetor já nasce com os valores. O programa conta em quantos dias a meta foi batida.

int[] passos = { 8200, 5400, 10150, 7900, 8000, 12300, 4600 };
int diasNaMeta = 0;   // contador

for (int i = 0; i < passos.Length; i++)
{
    if (passos[i] >= 8000)
    {
        diasNaMeta = diasNaMeta + 1;
    }
}

Console.WriteLine($"Dias na meta: {diasNaMeta} de {passos.Length}");
"""

# ---------------------------------------------------------------- respostas da verificação do Material Teórico (seção 16)
_C = 'int[] cestas = { 4, 9, 2, 7 };\n\n'
SALTOS = '''double[] saltos = { 4.82, 5.31, 5.10 };
double melhor = 0;
int tentativa = 1;

for (int i = 0; i < saltos.Length; i++)
{
    if (saltos[i] > melhor)
    {
        melhor = saltos[i];
        tentativa = i + 1;
    }
}

Console.WriteLine($"Melhor marca: {melhor} m, na tentativa {tentativa}");
'''
CESTAS = _C + ''.join(f'Console.WriteLine({e});\n' for e in ('cestas[0]', 'cestas[3]', 'cestas.Length', 'cestas[1] + 1', 'cestas[1 + 1]')) + 'cestas[2] = 5;\nConsole.WriteLine(cestas[2]);\nConsole.WriteLine(cestas[4]);\n'

# ---------------------------------------------------------------- exemplo que serve de modelo para a AT05
VOLTAS = """// Exemplo resolvido: os tempos das voltas da corrida
// O vetor guarda todos os tempos. Depois, o programa mostra cada um e acha a melhor volta.

Console.Write("Quantas voltas? ");
int voltas = Convert.ToInt32(Console.ReadLine());

double[] tempos = new double[voltas];   // um lugar para cada volta

for (int i = 0; i < tempos.Length; i++)
{
    Console.Write($"Tempo da volta {i + 1}, em segundos: ");
    tempos[i] = Convert.ToDouble(Console.ReadLine());
}

double melhor = 999;    // qualquer tempo ganha dele
int melhorVolta = 1;    // até aparecer outra, a melhor é a primeira

Console.WriteLine();

for (int i = 0; i < tempos.Length; i++)
{
    if (tempos[i] <= 90)
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s - META");
    }
    else
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s");
    }

    if (tempos[i] < melhor)
    {
        melhor = tempos[i];
        melhorVolta = i + 1;
    }
}

Console.WriteLine($"Melhor volta: {melhorVolta}, com {melhor:F1} s");
"""

# ---------------------------------------------------------------- AT02 — o vetor humano
JOGO = """// AT02 - O vetor humano
int[] pontos = { 30, 10, 40, 20 };

"""
RODADAS = {   # número: (linhas do programa, resultado na tela, posições que se levantam)
    1: ('Console.WriteLine(pontos[0]);\n', 30, [0]),
    2: ('Console.WriteLine(pontos[pontos.Length - 1]);\n', 20, [3]),
    3: ('pontos[1] = 25;\nConsole.WriteLine(pontos[1] + pontos[2]);\n', 65, [1, 2]),
    4: ('Console.WriteLine(pontos[1] + 2);\n', 12, [1]),
    5: ('int total = 0;\n\nfor (int i = 1; i < 4; i++)\n{\n    total = total + pontos[i];\n}\n\nConsole.WriteLine(total);\n', 70, [1, 2, 3]),
}
DESEMPATE = JOGO + 'Console.WriteLine(pontos[4]);\n'
SOMA_DA_POSICAO = JOGO + 'Console.WriteLine(pontos[1 + 2]);\n'   # para comparar com a rodada 4

# ---------------------------------------------------------------- AT03 — prática guiada: os gols jogo a jogo
GOLS_INICIO = """// AT03 - Os gols jogo a jogo (prática guiada)
// O programa soma os gols, mas esquece quantos foram em cada jogo.

int total = 0;   // acumulador

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.Write($"Gols no jogo {jogo}: ");
    int gols = Convert.ToInt32(Console.ReadLine());

    total = total + gols;
}

Console.WriteLine($"Total de gols: {total}");
"""
G_CAB = """// AT03 - Os gols jogo a jogo (prática guiada)
// O vetor guarda os gols de cada jogo. Dá para mostrar todos e consultar um só.

"""
G_LER = """int[] gols = new int[4];   // 4 lugares, todos começando com 0
int total = 0;             // acumulador

for (int i = 0; i < gols.Length; i++)
{
    Console.Write($"Gols no jogo {i + 1}: ");
    gols[i] = Convert.ToInt32(Console.ReadLine());

    total = total + gols[i];
}

Console.WriteLine($"Total de gols: {total}");
"""
G_LISTA = """
for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}
"""
G_CONSULTA = """
Console.Write("Qual jogo você quer ver? ");
int numero = Convert.ToInt32(Console.ReadLine());

Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");
"""
G_RECUSA = """
int numero = 0;   // ainda não escolheu nenhum jogo

while (numero < 1 || numero > gols.Length)
{
    Console.Write("Qual jogo você quer ver? ");
    numero = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");
"""
GOLS = G_CAB + G_LER + G_LISTA + G_RECUSA
GOLS_P2 = G_CAB + G_LER
GOLS_P3 = GOLS_P2 + G_LISTA
GOLS_P4 = GOLS_P3 + G_CONSULTA
GOLS_5_JOGOS = troca(GOLS, ('new int[4];   // 4 lugares', 'new int[5];   // 5 lugares'))

# ---------------------------------------------------------------- AT04 — o ranking da rodada
RANK_INICIO = """// AT04 - O ranking da rodada
// Os pontos das 5 partidas já estão no vetor. O programa mostra todos, mas não diz qual foi a melhor partida.

int[] pontos = { 1200, 900, 2500, 1800, 2100 };

for (int i = 0; i < pontos.Length; i++)
{
    Console.WriteLine($"Partida {i + 1}: {pontos[i]}");
}
"""
RANK = """// AT04 - O ranking da rodada
// Mostra as partidas, acha o recorde, diz em qual partida ele aconteceu e conta as partidas com 2000 pontos ou mais.

int[] pontos = { 1200, 900, 2500, 1800, 2100 };
int recorde = 0;          // qualquer pontuação ganha dele
int melhorPartida = 1;    // até aparecer outra, a melhor é a primeira
int partidasBoas = 0;     // contador: 2000 pontos ou mais

for (int i = 0; i < pontos.Length; i++)
{
    Console.WriteLine($"Partida {i + 1}: {pontos[i]}");

    if (pontos[i] > recorde)
    {
        recorde = pontos[i];
        melhorPartida = i + 1;
    }

    if (pontos[i] >= 2000)
    {
        partidasBoas = partidasBoas + 1;
    }
}

Console.WriteLine($"Recorde: {recorde}, na partida {melhorPartida}");
Console.WriteLine($"Partidas com 2000 pontos ou mais: {partidasBoas}");
"""
V5 = '{ 1200, 900, 2500, 1800, 2100 }'
RANK_T2 = troca(RANK, (V5, '{ 3000, 100, 200 }'))
RANK_T3 = troca(RANK, (V5, '{ 1999, 2000, 500, 2000, 700, 100 }'))

# ---------------------------------------------------------------- AT05 — desafio: as leituras do turno num vetor
ALERTA = 70   # começo da faixa ATENÇÃO da P-07 (LOG-SA2, seção 9)
_V = c10.VARS.splitlines(keepends=True)     # opcao, quantidade, soma, maxima, minima
VETOR = 'double[] temperaturas = new double[0];   // as leituras do turno: ainda não há nenhuma\n'
QUANTAS_B = """        quantidade = 0;   // registro novo: ainda não foi digitada

        while (quantidade < 1 || quantidade > 8)
        {
            Console.Write("Quantas leituras, de 1 a 8? ");
            quantidade = Convert.ToInt32(Console.ReadLine());
        }

        temperaturas = new double[quantidade];

"""
FOR_B = '        for (int i = 0; i < temperaturas.Length; i++)\n        {\n'
LEITURA_B = troca(c10.LEITURA, ('Temperatura {leitura},', 'Temperatura {i + 1},'))
GUARDA = '\n            temperaturas[i] = temperatura;\n'
CAB_B = ('// Etapa 1: o menu, as leituras da P-07 com recusa e o resumo do turno.', '// Etapa 2, em andamento: as leituras da P-07 ficam guardadas num vetor, com lista e alertas.')
PARTE_B = troca(c10.ETAPA1, CAB_B, (_V[1], _V[1] + VETOR), (c10.QUANTAS, QUANTAS_B), (c10.FOR, FOR_B),
                (c10.LEITURA, LEITURA_B + GUARDA))
M_RES = '    Console.WriteLine("2 - Ver resumo do turno");\n'
INVALIDA = 'Escolha 1, 2 ou 0.'
LISTA = """    else if (opcao == 3)
    {
        if (quantidade == 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            Console.WriteLine("LEITURAS DO TURNO - Prensa P-07");

            for (int i = 0; i < temperaturas.Length; i++)
            {
                if (temperaturas[i] >= 70)
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C - ALERTA");
                }
                else
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C");
                }
            }
        }
    }
"""
SAIR = '    else if (opcao == 0)\n'
PARTE_C = troca(PARTE_B, (M_RES, M_RES + '    Console.WriteLine("3 - Ver leituras do turno");\n'), (INVALIDA, 'Escolha 1, 2, 3 ou 0.'), (SAIR, LISTA + SAIR))
CONTAS = """            double soma = 0;          // acumulador
            double maxima = 0;        // o menor valor do sensor: qualquer leitura ganha
            double minima = 150;      // o maior valor do sensor: qualquer leitura ganha
            int leituraDaMaxima = 1;  // até aparecer outra, a maior é a primeira
            int alertas = 0;          // contador

            for (int i = 0; i < temperaturas.Length; i++)
            {
                soma = soma + temperaturas[i];

                if (temperaturas[i] > maxima)
                {
                    maxima = temperaturas[i];
                    leituraDaMaxima = i + 1;
                }

                if (temperaturas[i] < minima)
                {
                    minima = temperaturas[i];
                }

                if (temperaturas[i] >= 70)
                {
                    alertas = alertas + 1;
                }
            }

"""
CONTAS_D4 = CONTAS.replace('            int leituraDaMaxima = 1;  // até aparecer outra, a maior é a primeira\n            int alertas = 0;          // contador\n', '').replace(
    '                    leituraDaMaxima = i + 1;\n', '').replace('\n                if (temperaturas[i] >= 70)\n                {\n                    alertas = alertas + 1;\n                }\n', '')
PARTE_D4 = troca(PARTE_C, (''.join(_V[2:]), ''), (c10.ZERAR, ''), (c10.SOMA + c10.MAX + c10.MIN, ''), (c10.MEDIA, CONTAS_D4 + c10.MEDIA))
R_MAX = '            Console.WriteLine($"Máxima: {maxima:F1} °C");\n'
R_MIN = '            Console.WriteLine($"Mínima: {minima:F1} °C");\n'
AULA11 = troca(PARTE_C, (''.join(_V[2:]), ''), (c10.ZERAR, ''), (c10.SOMA + c10.MAX + c10.MIN, ''), (c10.MEDIA, CONTAS + c10.MEDIA),
               (R_MAX, R_MAX.replace(' °C");', ' °C, na leitura {leituraDaMaxima}");')), (R_MIN, R_MIN + '            Console.WriteLine($"Alertas: {alertas}");\n'))
AULA11_COM_NOME = troca(AULA11, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
PONTO_ETAPA1 = c10.ETAPA1

# ---------------------------------------------------------------- AT06 — complementar: o artilheiro do time
ARTILHEIRO = """// AT06 - O artilheiro do time (complementar)
// Dois vetores que andam juntos: a mesma posição é da mesma pessoa.

string[] jogadores = { "Ana", "Bia", "Caio", "Davi" };
int[] gols = { 3, 7, 5, 7 };
int maisGols = 0;
int posicao = 0;   // a posição do artilheiro no vetor

for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"{jogadores[i]}: {gols[i]}");

    if (gols[i] > maisGols)
    {
        maisGols = gols[i];
        posicao = i;
    }
}

Console.WriteLine($"Artilharia: {jogadores[posicao]}, com {maisGols} gols");
"""

T2 = [1, 4, 68, '72,5', 91, '64,5']         # média 74,0; máxima 91,0 na leitura 3; mínima 64,5; 2 alertas
T3 = [1, 0, 9, 2, 200, -5, 69, 70]          # recusas da quantidade e da temperatura; o 70 é alerta e o 69 não
T4 = [1, 1, 50]
JG = [2, 0, 3, 1]
ERROS = {   # nome: (código, casos) — versões com os erros típicos, para o gabarito e o guia
    'E1_menor_ou_igual': (troca(GOLS_P2, ('i < gols.Length', 'i <= gols.Length')), [JG + [5]]),
    'E2_comeca_em_1': (troca(GOLS_P3, ('for (int i = 0; i < gols.Length; i++)\n{\n    Console.Write(', 'for (int i = 1; i < gols.Length; i++)\n{\n    Console.Write(')), [JG[:3]]),
    'E3_sem_colchetes': (troca(GOLS_P2, ('    gols[i] = Convert', '    gols = Convert')), []),
    'E4_mostra_o_vetor_inteiro': (GOLS_P2 + '\nConsole.WriteLine(gols);\n', [JG]),
    'E5_tamanho_menor': (troca(GOLS_P2, ('new int[4]', 'new int[3]'), ('i < gols.Length', 'i < 4')), [JG]),
    'E6_mostra_i_sem_somar': (troca(GOLS_P3, ('"Jogo {i + 1}: {gols[i]}"', '"Jogo {i}: {gols[i]}"')), [JG]),
    'E7_length_com_parenteses': (troca(GOLS_P2, ('i < gols.Length', 'i < gols.Length()')), []),
    'E8_length_minusculo': (troca(GOLS_P2, ('i < gols.Length', 'i < gols.length')), []),
    'E9_colchete_no_nome': (troca(GOLS_P2, ('int[] gols = new int[4];', 'int gols[4];')), []),
    'E10_consulta_sem_recusa': (GOLS_P4, [JG + [2], JG + [5], JG + [0]]),
    'E11_consulta_sem_tirar_1': (troca(GOLS_P4, ('gols[numero - 1]', 'gols[numero]')), [JG + [2], JG + [4]]),
    'E12_sem_o_new': (troca(GOLS_P2, ('int[] gols = new int[4];   // 4 lugares, todos começando com 0', 'int[] gols;')), []),
    'E13_vetor_nasce_dentro': (troca(PARTE_B, ('        temperaturas = new double[quantidade];', '        double[] temperaturas = new double[quantidade];')), []),
    'E14_vetor_nao_cresce': (troca(PARTE_B, ('        temperaturas = new double[quantidade];\n\n', '')), [[1, 4, 2, 0]]),
    'E15_quantidade_sem_voltar_a_zero': (troca(PARTE_C, ('        quantidade = 0;   // registro novo: ainda não foi digitada\n\n', '')), [T2 + [1, 60, 61, 62, 63, 3, 0]]),
    'E16_quantidade_negativa': (troca(PARTE_B, ('quantidade < 1 || quantidade > 8', 'quantidade == 0')), [[1, -3]]),
    'E17_recusa_direto_no_vetor': (troca(AULA11, (LEITURA_B + GUARDA, """            while (temperaturas[i] < 0 || temperaturas[i] > 150)
            {
                Console.Write($"Temperatura {i + 1}, de 0 a 150 °C: ");
                temperaturas[i] = Convert.ToDouble(Console.ReadLine());
            }
""")), [[1, 2, 3, 0]]),
    'E18_recusa_direto_no_vetor_com_menos_1': (troca(AULA11, (LEITURA_B + GUARDA, """            temperaturas[i] = -1;

            while (temperaturas[i] < 0 || temperaturas[i] > 150)
            {
                Console.Write($"Temperatura {i + 1}, de 0 a 150 °C: ");
                temperaturas[i] = Convert.ToDouble(Console.ReadLine());
            }
""")), [T3 + [3, 2, 0]]),
    'E19_guarda_dentro_da_recusa': (troca(AULA11, (GUARDA, ''), ('                temperatura = Convert.ToDouble(Console.ReadLine());\n', '                temperatura = Convert.ToDouble(Console.ReadLine());\n                temperaturas[i] = temperatura;\n')), [T3 + [3, 2, 0]]),
    'E20_vetor_novo_a_cada_volta': (troca(AULA11, ('        temperaturas = new double[quantidade];\n\n', ''), (FOR_B, '        for (int i = 0; i < quantidade; i++)\n        {\n            temperaturas = new double[quantidade];\n')), [T2 + [3, 0]]),
    'E21_maior_que_70': (AULA11.replace('temperaturas[i] >= 70', 'temperaturas[i] > 70'), [T3 + [3, 2, 0]]),
    'E22_alerta_fora_do_if': (troca(AULA11, ("""                if (temperaturas[i] >= 70)
                {
                    alertas = alertas + 1;
                }
""", '                alertas = alertas + 1;\n')), [T2 + [2, 0]]),
    'E23_posicao_da_maxima_sem_somar': (troca(AULA11, ('leituraDaMaxima = i + 1;', 'leituraDaMaxima = i;')), [T2 + [2, 0]]),
    'E24_contas_fora_sem_zerar': (troca(AULA11, ('            double soma = 0;          // acumulador\n', ''), (VETOR, VETOR + 'double soma = 0;   // acumulador\n')), [T2 + [2, 2, 0]]),
    'E25_lista_sem_leituras': (troca(PARTE_C, ('quantidade == 0)', 'quantidade == 999)')), [[3, 0]]),
    'E26_vetor_sem_new_no_menu': (troca(PARTE_B, (VETOR, 'double[] temperaturas;\n'), ('        temperaturas = new double[quantidade];\n\n', '')), []),
    'E27_maximo_pronto': (troca(AULA11, ('            double media = soma / quantidade;\n', '            maxima = temperaturas.Max();\n            double media = temperaturas.Average();\n')), [T2 + [2, 0]]),
}

PROGRAMAS = {
    ALUNO / 'Exemplo_CamisasSemVetor': CAMISAS_SEM,
    ALUNO / 'Exemplo_CamisasComVetor': CAMISAS_COM,
    ALUNO / 'Exemplo_PassosDaSemana': PASSOS,
    ALUNO / 'Exemplo_PosicaoQueNaoExiste': PARA,
    ALUNO / 'Exemplo_VoltasDaCorrida': VOLTAS,
    ALUNO / 'AT03_GolsJogoAJogo': GOLS_INICIO,
    ALUNO / 'AT04_RankingDaRodada': RANK_INICIO,
    DOC / 'Demonstracao_Camisas': DEMO,
    DOC / 'PontoDePartida_Etapa1': PONTO_ETAPA1,
    GAB / 'AT03_GolsJogoAJogo_solucao': GOLS,
    GAB / 'AT04_RankingDaRodada_solucao': RANK,
    GAB / 'AT06_ArtilheiroDoTime_solucao': ARTILHEIRO,
    GAB / 'SA3_MonitorDeTurno_aula11': AULA11_COM_NOME,
}
CASOS = {
    'Exemplo_CamisasSemVetor': [[]], 'Exemplo_CamisasComVetor': [[]], 'Demonstracao_Camisas': [[]],
    'Exemplo_PassosDaSemana': [[]], 'Exemplo_PosicaoQueNaoExiste': [[]],
    'AT01_parteA': [[]], 'AT01_parteB': [[]], 'AT01_parteC': [[]],
    'Exemplo_VoltasDaCorrida': [[3, '95,2', '88,7', '91,4'], [3, 92, 90, 90]],
    'MT_cestas': [[]], 'MT_passos_maior': [[]], 'SL_saltos': [[]], 'DEMO_sete_camisas': [[]],
    'AT03_GolsJogoAJogo': [JG],
    'AT03_GolsJogoAJogo_solucao': [JG + [2], JG + [5, 0, 3]],
    'AT04_RankingDaRodada': [[]], 'AT04_RankingDaRodada_solucao': [[]],
    'AT06_ArtilheiroDoTime_solucao': [[]],
    'PontoDePartida_Etapa1': [[2, 1, 2, 200, -5, '71,5', '64,5', 2, 0]],
    'SA3_MonitorDeTurno_aula11': [[3, 2, 0], T2 + [3, 2, 0], T3 + [3, 2, 0], T4 + [3, 2, 0], [3] + T2 + [3, 2] + T3 + [3, 2] + T4 + [3, 2, 0],
                                  [1, 2, 0, 0, 2, 7, 0]],
    'AT02_desempate': [[]], 'AT02_soma_da_posicao': [[]],
    'AT03_passo2_vetor': [JG], 'AT03_passo3_lista': [JG], 'AT03_cinco_jogos': [JG + [4, 5]],
    'AT04_teste2': [[]], 'AT04_teste3': [[]], 'AT04_teste3_maior_ou_igual': [[]], 'AT06_maior_ou_igual': [[]],
    'AT05_parteB': [T2 + [2, 1, 9, -1, 1, 50, 2, 0]],
    'AT05_parteC': [[3] + T2 + [3, 2, 0]],
    'AT05_parteD_passo4': [T2 + [2, 2, 1, 1, 50, 2, 0]],
}
VARIANTES = {
    'SL_saltos': SALTOS, 'DEMO_sete_camisas': troca(CAMISAS_COM, ('23, 5 }', '23, 5, 11, 8 }')),
    'MT_cestas': CESTAS, 'MT_passos_maior': troca(PASSOS, ('>= 8000', '> 8000')),
    'AT01_parteA': BAUS_A, 'AT01_parteB': BAUS_B, 'AT01_parteC': BAUS_C,
    'AT02_desempate': DESEMPATE, 'AT02_soma_da_posicao': SOMA_DA_POSICAO,
    'AT03_passo2_vetor': GOLS_P2, 'AT03_passo3_lista': GOLS_P3, 'AT03_cinco_jogos': GOLS_5_JOGOS,
    'AT04_teste2': RANK_T2, 'AT04_teste3': RANK_T3, 'AT04_teste3_maior_ou_igual': troca(RANK_T3, ('pontos[i] > recorde', 'pontos[i] >= recorde')),
    'AT06_maior_ou_igual': troca(ARTILHEIRO, ('gols[i] > maisGols', 'gols[i] >= maisGols')),
    'AT05_parteB': PARTE_B, 'AT05_parteC': PARTE_C, 'AT05_parteD_passo4': PARTE_D4,
}
for _n, (_c, _r, _p) in RODADAS.items():
    VARIANTES[f'AT02_rodada{_n}'], CASOS[f'AT02_rodada{_n}'] = JOGO + _c, [[]]
for _n, (_c, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = _c, _v

MSG_COMMIT = 'Leituras do turno em vetor, com lista e alertas'
SOLUCAO = c9.SOLUCAO
c10.BUILD, c10.CASOS = BUILD, CASOS     # um_programa e tela são os da Aula 10, com os casos e a pasta desta aula


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def roteiro_aula11():
    """O repositório das Aulas 9 e 10 (2 commits) recebe o código de hoje: o terceiro commit do projeto."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (proj / f'{SOLUCAO}.csproj').write_text(CSPROJ, encoding='utf-8')
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    antes = c9.RoteiroFixo('Aulas 9 e 10', sol)
    antes.git('init')
    antes.dotnet('new', 'gitignore')
    antes.git('config', 'user.name', 'Ana Souza')
    antes.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((c9.MENU_COM_NOME, c9.MSG_COMMIT), (c10.ETAPA1_COM_NOME, c10.MSG_COMMIT)):
        (proj / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        antes.git('add', '.')
        antes.git('commit', '-m', msg)
    (proj / 'Program.cs').write_text(AULA11_COM_NOME, encoding='utf-8-sig')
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
    partes = []
    for e in r['execucoes']:
        conta = ''
        if n.startswith('AT02_rodada'):
            espera = str(RODADAS[int(n[-1])][1])
            conta = f' [esperado {espera}: {"OK" if e["tela"].strip() == espera else "DIFERENTE"}]'
        partes.append(f'{e["caso"]} -> {final(e["tela"])[:70]}{conta}' + (f' (código {e["codigo_saida"]}: {e["erro"][:1]})' if e['codigo_saida'] else ''))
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
        rot = None if nomes else ex.submit(roteiro_aula11)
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
