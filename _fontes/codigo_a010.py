# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 10 de LOG (laço for, contadores e totais; Etapa 1 do Monitor de Turno) e testa as atividades.

Formato autorizado pelo docente em 22/12/2026 ("Pode começar"): o for nasce do while, com esporte; contar e somar com o
campeonato; o recorde do videogame (a máxima), feito junto com a turma; e o desafio individual, em que as opções 1 e 2 do
Monitor de Turno deixam de responder "em construção". A mínima o aluno faz sozinho, invertendo a ideia do recorde.

Regra única da aula para as variáveis: o que o programa precisa LEMBRAR de uma volta para outra nasce antes do laço; o que é
NOVO em cada volta nasce dentro dele.

A recusa de valores usa o mesmo padrão da "senha da fase" (Aula 9): a variável começa com um valor que não serve, e o while
pergunta de novo enquanto o valor não servir.

Uso: python codigo_a010.py                    gera os arquivos
     python codigo_a010.py testar NOME...     refaz só os programas indicados
     python codigo_a010.py testar             compila e executa tudo em build/a010 e refaz o roteiro do Git (as datas dos
                                              commits são fixas: os códigos não mudam de uma vez para outra)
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
from codigo_a008 import final, troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_010'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a010'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos: o for nasce do while
AQUEC_WHILE = """// Exemplo resolvido: as voltas do aquecimento, contadas com while
// As três peças do laço ficam em três lugares diferentes.

int volta = 1;

while (volta <= 5)
{
    Console.WriteLine($"Volta {volta} de 5");
    volta = volta + 1;
}

Console.WriteLine("Aquecimento completo!");
"""
AQUEC_FOR = """// Exemplo resolvido: as voltas do aquecimento, contadas com for
// As três peças do laço ficam juntas, na mesma linha.

for (int volta = 1; volta <= 5; volta++)
{
    Console.WriteLine($"Volta {volta} de 5");
}

Console.WriteLine("Aquecimento completo!");
"""
DEMO_AQUEC = troca(AQUEC_WHILE, (
    '// Exemplo resolvido: as voltas do aquecimento, contadas com while\n// As três peças do laço ficam em três lugares diferentes.\n',
    '// Demonstração do docente (E2): do while para o for\n// Ponto de partida: a contagem com while. O for é escrito ao vivo, no lugar das três peças.\n'))

# ---------------------------------------------------------------- AT01 — a contagem da largada
LARGADA_WHILE = """// AT01 - A contagem da largada
// O programa conta de 5 até 1 e dá a largada. Está escrito com while: reescreva com for (parte C).

int segundo = 5;

while (segundo >= 1)
{
    Console.WriteLine(segundo);
    segundo = segundo - 1;
}

Console.WriteLine("LARGOU!");
"""
LARGADA_FOR = """// AT01 - A contagem da largada (solução da parte C, com for)

for (int segundo = 5; segundo >= 1; segundo--)
{
    Console.WriteLine(segundo);
}

Console.WriteLine("LARGOU!");
"""

# ---------------------------------------------------------------- exemplo do contador e do acumulador (e base da AT02)
SE_GOL = """    if (gols > 0)
    {
        jogosComGol = jogosComGol + 1;
    }
"""
CRAQUE = """// Exemplo resolvido: os gols do craque em 4 jogos (contador e acumulador)
// O contador soma 1. O acumulador soma o valor.

int jogosComGol = 0;   // contador
int total = 0;         // acumulador

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.Write($"Gols no jogo {jogo}: ");
    int gols = Convert.ToInt32(Console.ReadLine());

""" + SE_GOL + """
    total = total + gols;
}

Console.WriteLine($"Jogos com gol: {jogosComGol}");
Console.WriteLine($"Total de gols: {total}");
"""
RODADAS = {   # AT02, o placar vivo: número: (código, resultados, contador, total)
    1: (CRAQUE, [2, 0, 3, 1], 3, 6),
    2: (troca(CRAQUE, ('int total = 0;         // acumulador', 'int total = 10;        // acumulador')), [1, 0, 0, 2], 2, 13),
    3: (troca(CRAQUE, (SE_GOL, '    jogosComGol = jogosComGol + 1;\n')), [0, 0, 1, 0], 4, 1),
    4: (troca(CRAQUE, ('jogo <= 4', 'jogo < 4')), [2, 2, 2, 2], 3, 6),
    5: (troca(CRAQUE, ('    total = total + gols;', '    total = gols;')), [3, 1, 0, 2], 3, 2),
}
BONUS = [0, 5, 0, 0]   # no programa da rodada 1: 1 jogo com gol e 5 gols no total

# ---------------------------------------------------------------- AT03 — prática guiada: o campeonato
C_LER = """Console.Write("Nossos gols: ");
int nossos = Convert.ToInt32(Console.ReadLine());
Console.Write("Gols deles: ");
int deles = Convert.ToInt32(Console.ReadLine());
"""
C_DECIDE = """if (nossos > deles)
{
    Console.WriteLine("Vitória!");
}
"""
CAMP_INICIO = """// AT03 - O campeonato (prática guiada)
// Futsal da escola (fictício): 4 jogos. Do jeito que está, o programa lê um jogo só e termina.

Console.WriteLine("CAMPEONATO DE FUTSAL DA ESCOLA");

""" + C_LER + '\n' + C_DECIDE
C_VIT = '        vitorias = vitorias + 1;\n'
C_SOMA = '    total = total + nossos;\n'
CAMP = ("""// AT03 - O campeonato (prática guiada)
// Futsal da escola (fictício): 4 jogos. Conta as vitórias, soma os gols e calcula a média.

Console.WriteLine("CAMPEONATO DE FUTSAL DA ESCOLA");

int vitorias = 0;   // contador
int total = 0;      // acumulador: os gols do nosso time

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.WriteLine($"--- Jogo {jogo} ---");
""" + c9.recuar(C_LER) + '\n' + troca(c9.recuar(C_DECIDE), ('Vitória!");\n', 'Vitória!");\n' + C_VIT)) + '\n' + C_SOMA + """}

double media = total / 4.0;

Console.WriteLine();
Console.WriteLine($"Vitórias: {vitorias}");
Console.WriteLine($"Gols do nosso time: {total}");
Console.WriteLine($"Média de gols por jogo: {media:F1}");
""")
JOGOS = [3, 1, 0, 0, 2, 4, 5, 2]           # 3x1, 0x0, 2x4 e 5x2: 2 vitórias, 10 gols, média 2,5
_ini = CAMP.index('double media')
CAMP_PASSO2 = troca(CAMP[:_ini].rstrip('\n') + '\n', (C_VIT, ''), ('\n' + C_SOMA, ''),
                    ('int vitorias = 0;   // contador\nint total = 0;      // acumulador: os gols do nosso time\n\n', ''))
CAMP_ZERA = troca(CAMP, ('    Console.WriteLine($"--- Jogo {jogo} ---");\n', '    total = 0;\n    Console.WriteLine($"--- Jogo {jogo} ---");\n'))

# ---------------------------------------------------------------- AT04 — o recorde do videogame, junto com o docente
RECORDE_INICIO = """// AT04 - O recorde do videogame (junto com o docente)
// O programa lê os pontos de 5 partidas, mas não guarda o recorde.

Console.WriteLine("RANKING DA RODADA");

for (int partida = 1; partida <= 5; partida++)
{
    Console.Write($"Pontos na partida {partida}: ");
    int pontos = Convert.ToInt32(Console.ReadLine());
}
"""
RECORDE = troca(RECORDE_INICIO,
                ('// O programa lê os pontos de 5 partidas, mas não guarda o recorde.', '// O programa lê os pontos de 5 partidas e guarda o recorde: a maior pontuação.'),
                ('for (int partida', 'int recorde = 0;   // o menor valor possível: qualquer pontuação ganha dele\n\nfor (int partida'),
                ('Console.ReadLine());\n}\n', """Console.ReadLine());

    if (pontos > recorde)
    {
        recorde = pontos;
        Console.WriteLine("Novo recorde!");
    }
}

Console.WriteLine($"Recorde da rodada: {recorde}");
"""))
PONTOS = [1200, 900, 2500, 1800, 2100]

# ---------------------------------------------------------------- exemplo do maior valor, com números decimais
SALTO = """// Exemplo resolvido: a melhor marca no salto em distância
// O atleta tem 3 tentativas. O programa guarda a maior distância.

double melhor = 0;   // o menor valor possível: qualquer salto ganha dele

for (int tentativa = 1; tentativa <= 3; tentativa++)
{
    Console.Write($"Distância da tentativa {tentativa}, em metros: ");
    double distancia = Convert.ToDouble(Console.ReadLine());

    if (distancia > melhor)
    {
        melhor = distancia;
    }
}

Console.WriteLine($"Melhor marca: {melhor:F2} m");
"""

# ---------------------------------------------------------------- exemplo da leitura que insiste
SKATE = """// Exemplo resolvido: as notas dos juízes no skate
// Cada nota vai de 0 a 10. Fora disso, o programa pergunta de novo.

double soma = 0;

for (int juiz = 1; juiz <= 3; juiz++)
{
    double nota = -1;   // nota nova: ainda não foi dada

    while (nota < 0 || nota > 10)
    {
        Console.Write($"Nota do juiz {juiz}, de 0 a 10: ");
        nota = Convert.ToDouble(Console.ReadLine());
    }

    soma = soma + nota;
}

double media = soma / 3;
Console.WriteLine($"Média da manobra: {media:F1}");
"""

# ---------------------------------------------------------------- AT05 — desafio: a Etapa 1 do Monitor de Turno
VARS = """int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double soma = 0;       // acumulador
double maxima = 0;     // o menor valor do sensor: qualquer leitura ganha
double minima = 150;   // o maior valor do sensor: qualquer leitura ganha
"""
ZERAR = """        soma = 0;
        maxima = 0;
        minima = 150;

"""
QUANTAS = """        Console.Write("Quantas leituras? ");
        quantidade = Convert.ToInt32(Console.ReadLine());

"""
LEITURA = """            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {leitura}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }
"""
SOMA = '\n            soma = soma + temperatura;\n'
MAX = """
            if (temperatura > maxima)
            {
                maxima = temperatura;
            }
"""
MIN = """
            if (temperatura < minima)
            {
                minima = temperatura;
            }
"""
FOR = '        for (int leitura = 1; leitura <= quantidade; leitura++)\n        {\n'
REGISTRA = '    if (opcao == 1)\n    {\n' + ZERAR + QUANTAS + FOR + LEITURA + SOMA + MAX + MIN + """        }

        Console.WriteLine("Leituras registradas.");
    }
"""
MEDIA = '            double media = soma / quantidade;\n\n'
R_MAXMIN = """            Console.WriteLine($"Máxima: {maxima:F1} °C");
            Console.WriteLine($"Mínima: {minima:F1} °C");
"""
RESUMO = """    else if (opcao == 2)
    {
        if (quantidade <= 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
""" + MEDIA + """            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
""" + R_MAXMIN + """        }
    }
"""
V_REG = '    if (opcao == 1)\n    {\n        Console.WriteLine("Registrar leitura: em construção.");\n    }\n'
V_RES = '    else if (opcao == 2)\n    {\n        Console.WriteLine("Resumo do turno: em construção.");\n    }\n'
V_OPCAO = 'int opcao = -1;   // ainda não escolheu nenhuma opção\n'
ETAPA1 = troca(c9.MENU, ('// Etapa 1: o menu que volta até o usuário escolher Sair.', '// Etapa 1: o menu, as leituras da P-07 com recusa e o resumo do turno.'),
               (V_OPCAO, VARS), ('1 - Registrar leitura"', '1 - Registrar leituras"'), (V_REG, REGISTRA), (V_RES, RESUMO))
ETAPA1_COM_NOME = troca(ETAPA1, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
# O programa no fim de cada parte da AT05: todas têm de compilar e funcionar. Cada variável nasce na parte em que é usada.
_V = VARS.splitlines(keepends=True)
PARTE_A = troca(c9.MENU, ('1 - Registrar leitura"', '1 - Registrar leituras"'))
PARTE_B = troca(PARTE_A, (V_OPCAO, _V[0] + _V[1]), (V_REG, '    if (opcao == 1)\n    {\n' + QUANTAS + FOR + LEITURA + '        }\n\n        Console.WriteLine("Leituras registradas.");\n    }\n'))
PARTE_C = troca(PARTE_B, (_V[1], _V[1] + _V[2]), (QUANTAS, '        soma = 0;\n\n' + QUANTAS), (LEITURA + '        }\n', LEITURA + SOMA + '        }\n'),
                (V_RES, troca(RESUMO, (R_MAXMIN, ''))))

# ---------------------------------------------------------------- AT06 — complementar: a disputa de pênaltis
PENALTIS = """// AT06 - A disputa de pênaltis (complementar)
// 5 cobranças. Só valem as respostas 1 (gol) e 0 (perdeu).

int gols = 0;   // contador

for (int cobranca = 1; cobranca <= 5; cobranca++)
{
    int resposta = -1;   // cobrança nova: ainda não foi batida

    while (resposta != 0 && resposta != 1)
    {
        Console.Write($"Cobrança {cobranca} (1 = gol, 0 = perdeu): ");
        resposta = Convert.ToInt32(Console.ReadLine());
    }

    if (resposta == 1)
    {
        gols = gols + 1;
    }
}

double aproveitamento = gols * 100.0 / 5;
Console.WriteLine($"Gols: {gols} de 5");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
"""

ERROS = {   # nome: (código, casos) — versões com os erros típicos, para o gabarito e o guia. None: nunca para
    'E1_ponto_e_virgula_no_for': (troca(AQUEC_FOR, ('volta++)\n', 'volta++);\n')), []),
    'E2_virgulas_no_for': (troca(AQUEC_FOR, ('int volta = 1; volta <= 5; volta++', 'int volta = 1, volta <= 5, volta++')), []),
    'E3_pergunta_ao_contrario': (troca(AQUEC_FOR, ('volta <= 5', 'volta >= 5')), [[]]),
    'E4_diminui_em_vez_de_somar': (troca(AQUEC_FOR, ('volta++', 'volta--')), None),
    'E5_total_nasce_dentro': (troca(CAMP, ('int total = 0;      // acumulador: os gols do nosso time\n', ''),
                                    ('    Console.WriteLine($"--- Jogo {jogo} ---");\n', '    int total = 0;\n    Console.WriteLine($"--- Jogo {jogo} ---");\n')), []),
    'E6_divisao_de_inteiros': (troca(CAMP, ('total / 4.0', 'total / 4')), [JOGOS]),
    'E7_recorde_comeca_alto': (troca(RECORDE, ('int recorde = 0;', 'int recorde = 5000;')), [PONTOS]),
    'E8_minima_comeca_com_zero': (troca(ETAPA1, ('double minima = 150;   // o maior valor do sensor: qualquer leitura ganha', 'double minima = 0;'), ('        minima = 150;\n', '        minima = 0;\n')), [[1, 3, 60, 75, 90, 2, 0]]),
    'E9_sem_zerar_na_opcao_1': (troca(ETAPA1, (ZERAR, '')), [[1, 3, 60, 75, 90, 1, 1, 50, 2, 0]]),
    'E10_leitura_nasce_fora': (troca(ETAPA1, ('            double temperatura = -1;   // leitura nova: ainda não foi feita\n\n', ''),
                                     (FOR, '        double temperatura = -1;\n\n' + FOR)), [[1, 3, 60, 2, 0]]),
    'E11_soma_dentro_do_while': (troca(ETAPA1, (SOMA, ''), ('                temperatura = Convert.ToDouble(Console.ReadLine());\n', '                temperatura = Convert.ToDouble(Console.ReadLine());\n                soma = soma + temperatura;\n')), [[1, 2, 200, -5, '71,5', '64,5', 2, 0]]),
    'E12_sinal_da_maxima_trocado': (troca(ETAPA1, ('temperatura > maxima', 'temperatura < maxima')), [[1, 3, 60, 75, 90, 2, 0]]),
    'E13_media_sem_leituras': (troca(ETAPA1, ('quantidade <= 0', 'quantidade == 999')), [[2, 0]]),
    'E14_e_no_lugar_de_ou': (troca(ETAPA1, ('temperatura < 0 || temperatura > 150', 'temperatura < 0 && temperatura > 150')), [[1, 3, 2, 0]]),
    'E15_leitura_comeca_em_zero': (troca(ETAPA1, ('int leitura = 1;', 'int leitura = 0;')), [[1, 3, 60, 75, 90, 60, 2, 0]]),
    'E16_menor_sem_o_igual': (troca(ETAPA1, ('leitura <= quantidade', 'leitura < quantidade')), [[1, 3, 60, 75, 2, 0]]),
    'E17_ponto_no_lugar_da_virgula': (ETAPA1, [[1, 1, '71.5', '71,5', 2, 0], [1, 1, '7.5', 2, 0]]),
    'E18_media_dentro_do_for': (troca(CRAQUE, ('    total = total + gols;\n}\n', '    total = total + gols;\n    Console.WriteLine($"Total de gols: {total}");\n}\n'), ('Console.WriteLine($"Jogos com gol: {jogosComGol}");\nConsole.WriteLine($"Total de gols: {total}");\n', 'Console.WriteLine($"Jogos com gol: {jogosComGol}");\n')), [[2, 0, 3, 1]]),
    'E19_recusa_com_if': (troca(ETAPA1, ('            while (temperatura < 0 || temperatura > 150)\n', '            Console.Write($"Temperatura {leitura}, de 0 a 150 °C: ");\n            temperatura = Convert.ToDouble(Console.ReadLine());\n\n            if (temperatura < 0 || temperatura > 150)\n')), [[1, 1, 200, 70, 2, 0], [1, 1, 200, 300, 2, 0], [1, 2, 200, -5, '71,5', '64,5', 2, 0]]),
}

PROGRAMAS = {
    ALUNO / 'Exemplo_AquecimentoComWhile': AQUEC_WHILE,
    ALUNO / 'Exemplo_AquecimentoComFor': AQUEC_FOR,
    ALUNO / 'Exemplo_GolsDoCraque': CRAQUE,
    ALUNO / 'Exemplo_NotasDoSkate': SKATE,
    ALUNO / 'Exemplo_SaltoEmDistancia': SALTO,
    ALUNO / 'AT01_ContagemDaLargada': LARGADA_WHILE,
    ALUNO / 'AT03_Campeonato': CAMP_INICIO,
    ALUNO / 'AT04_RecordeDoVideogame': RECORDE_INICIO,
    DOC / 'Demonstracao_Aquecimento': DEMO_AQUEC,
    DOC / 'PontoDePartida_Menu': c9.MENU,
    GAB / 'AT01_ContagemDaLargada_solucao': LARGADA_FOR,
    GAB / 'AT03_Campeonato_solucao': CAMP,
    GAB / 'AT04_RecordeDoVideogame_solucao': RECORDE,
    GAB / 'AT06_DisputaDePenaltis_solucao': PENALTIS,
    GAB / 'SA3_MonitorDeTurno_aula10': ETAPA1_COM_NOME,
}
CASOS = {
    'Exemplo_AquecimentoComWhile': [[]], 'Exemplo_AquecimentoComFor': [[]], 'Demonstracao_Aquecimento': [[]],
    'Exemplo_GolsDoCraque': [[2, 0, 3, 1], BONUS],
    'Exemplo_NotasDoSkate': [['8,5', 12, 9, '6,5'], [10, 10, 10]],
    'Exemplo_SaltoEmDistancia': [['4,82', '5,31', '5,1']],
    'AT01_ContagemDaLargada': [[]], 'AT01_ContagemDaLargada_solucao': [[]],
    'AT03_Campeonato': [[3, 1]],
    'AT03_Campeonato_solucao': [JOGOS, [0, 1, 0, 2, 0, 3, 0, 1]],
    'AT04_RecordeDoVideogame': [PONTOS],
    'AT04_RecordeDoVideogame_solucao': [PONTOS, [3000, 100, 200, 300, 400], [0, 0, 0, 0, 0]],
    'AT06_DisputaDePenaltis_solucao': [[1, 0, 7, 1, 1, 0]],
    'PontoDePartida_Menu': [[1, 2, 7, 0]],
    'SA3_MonitorDeTurno_aula10': [[2, 0], [1, 3, 60, 75, 90, 2, 0], [1, 2, 200, -5, '71,5', '64,5', 2, 0],
                                  [1, 3, 60, 75, 90, 1, 1, 50, 2, 0], [1, 0, 2, 0], [7, 0], [1, 2, 0, 150, 2, 0]],
    'AT03_passo2_so_o_for': [JOGOS],
    'AT03_total_zera_dentro': [JOGOS],
    'AT05_parteA': [[1, 2, 7, 0]],
    'AT05_parteB': [[1, 2, 200, -5, '71,5', '64,5', 0]],
    'AT05_parteC': [[2, 1, 2, 200, -5, '71,5', '64,5', 2, 0]],
}
VARIANTES = {'AT03_passo2_so_o_for': CAMP_PASSO2, 'AT03_total_zera_dentro': CAMP_ZERA,
             'AT05_parteA': PARTE_A, 'AT05_parteB': PARTE_B, 'AT05_parteC': PARTE_C}
for _n, (_c, _v, _k, _t) in RODADAS.items():
    VARIANTES[f'AT02_rodada{_n}'], CASOS[f'AT02_rodada{_n}'] = _c, [_v]
for _n, (_c, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = _c, _v

MSG_COMMIT = 'Etapa 1: leituras com recusa e resumo do turno'
SOLUCAO = c9.SOLUCAO


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def tela(saida, codigo, entradas):
    """Tela do console como o aluno a vê. As perguntas com {variável} viram expressões: "Temperatura {leitura}, ..."."""
    brutas = re.findall(r'^\s*Console\.Write\(\$?"(.*)"\);', codigo, flags=re.M)
    perguntas = [re.compile(re.sub(r'\\\{.*?\\\}', '-?[0-9]+', re.escape(p))) for p in brutas]
    pos, partes = 0, []
    for valor in entradas:
        achados = [m for m in (p.search(saida, pos) for p in perguntas) if m]
        if not achados:
            break
        m = min(achados, key=lambda a: a.start())
        partes.append(saida[pos:m.end()] + f'{valor}\n')
        pos = m.end()
    return ''.join(partes) + saida[pos:]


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
        res['execucoes'].append(c9.executar_um_instante(exe, pagina))
        return nome, res
    for entradas in CASOS[nome]:
        r = subprocess.run([str(exe)], input=''.join(f'{v}\n' for v in entradas).encode('ascii'), capture_output=True,
                           timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        res['execucoes'].append({'caso': ' | '.join(map(str, entradas)) or 'nada digitado', 'entradas': entradas,
                                 'codigo_saida': r.returncode,
                                 'tela': tela(r.stdout.decode(pagina).replace('\r\n', '\n'), codigo, entradas),
                                 'erro': r.stderr.decode(pagina).strip().splitlines()[:2]})
    return nome, res


def roteiro_etapa1():
    """O repositório da Aula 9 (1 commit) recebe o código da Etapa 1: o segundo commit do projeto."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (proj / f'{SOLUCAO}.csproj').write_text(CSPROJ, encoding='utf-8')
    (proj / 'Program.cs').write_text(c9.MENU_COM_NOME, encoding='utf-8-sig')
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    antes = c9.RoteiroFixo('Aula 9', sol)
    antes.git('init')
    antes.dotnet('new', 'gitignore')
    antes.git('config', 'user.name', 'Ana Souza')
    antes.git('config', 'user.email', 'ana.souza@example.com')
    antes.git('add', '.')
    antes.git('commit', '-m', c9.MSG_COMMIT)
    (proj / 'Program.cs').write_text(ETAPA1_COM_NOME, encoding='utf-8-sig')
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
            _, _, k, t = RODADAS[int(n[-1])]
            ok = f'Jogos com gol: {k}\nTotal de gols: {t}' in e['tela']
            conta = f' [esperado {k} e {t}: {"OK" if ok else "DIFERENTE"}]'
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
    with ThreadPoolExecutor(9) as ex:   # 8 programas por vez e o roteiro do Git ao lado
        rot = None if nomes else ex.submit(roteiro_etapa1)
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
