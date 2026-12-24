# -*- coding: utf-8 -*-
"""Gera os projetos C# e os arquivos CSV da Aula 13 de LOG (ler o arquivo do coletor; dependências) e testa tudo.

Formato (docente, 23/12/2026: "pode continuar sem precisar da minha aprovação [...] com os exemplos como esta montado"):
o arquivo no papel, o bingo do CSV, o placar do videogame no Visual Studio, o ponto que vira outro número, o arquivo que
falta e, no Monitor de Turno, a tabela das prensas lida do arquivo do coletor. As contas continuam direto no programa.

Regras únicas da aula: cada linha do arquivo vira um lugar do vetor; o Split corta a linha em campos, também num vetor;
a linha 0 é o cabeçalho; campo é texto até ser convertido; número com ponto pede CultureInfo.InvariantCulture; antes de
ler, perguntar se o arquivo existe.

Os testes rodam o .exe com a pasta atual em bin/Debug/net10.0, como o Visual Studio faz.
O pacote Newtonsoft.Json 13.0.4 (licença MIT) já estava no cache do NuGet deste computador: nada foi baixado.

Uso: python codigo_a013.py                    gera os arquivos
     python codigo_a013.py testar NOME...     refaz só os programas indicados
     python codigo_a013.py testar             compila e executa tudo em build/a013 e refaz o roteiro do Git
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
import codigo_a010 as c10
import codigo_a011 as c11
import codigo_a012 as c12
from codigo_a008 import final, troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_013'
ALUNO = AULA / 'Codigo_Fonte'
CSV = ALUNO / 'Arquivos_CSV'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a013'
PACOTE = ('Newtonsoft.Json', '13.0.4')


def csproj(copia=(), pacote=False):
    """O projeto comum das aulas, com o que o Visual Studio e o dotnet acrescentam: o arquivo copiado e o pacote."""
    extra = ''
    if pacote:
        extra += f'  <ItemGroup>\n    <PackageReference Include="{PACOTE[0]}" Version="{PACOTE[1]}" />\n  </ItemGroup>\n\n'
    if copia:
        extra += '  <ItemGroup>\n' + ''.join(
            f'    <None Update="{a}">\n      <CopyToOutputDirectory>Always</CopyToOutputDirectory>\n    </None>\n' for a in copia) + '  </ItemGroup>\n\n'
    return troca(c5.CSPROJ, ('</PropertyGroup>\n\n', '</PropertyGroup>\n\n' + extra)) if extra else c5.CSPROJ


# ---------------------------------------------------------------- os arquivos CSV (dados fictícios)
def por_hora(cab, nomes, *colunas):
    """Uma linha por nome e por hora, na ordem em que um coletor grava: primeiro todos na hora 1, depois na hora 2..."""
    n = len(colunas[0][0])
    linhas = [cab] + [';'.join([nome, str(h + 1)] + [c[i][h] for c in colunas]) for h in range(n) for i, nome in enumerate(nomes)]
    return '\n'.join(linhas) + '\n'


ELENCO = 'nome;camisa;gols\nAna;10;7\nBia;4;3\nCaio;8;5\nDuda;11;9\n'
ELENCO_NOVO = 'nome;camisa;gols\nEva;7;12\nRui;9;8\n'
TREINO = 'dia;quilometros\n1;5.2\n2;4.8\n3;6.5\n'
PASSOS_CSV = por_hora('pessoa;dia;passos', ['Ana', 'Bia', 'Leo'],
                      [['6000', '9500', '8000', '4500'], ['10200', '7800', '12000', '10000'], ['3000', '5000', '8100', '3900']])
PONTOS = por_hora('jogador;fase;pontos', ['Bia', 'Leo'], [['300', '450', '200'], ['250', '500', '400']])
PONTOS_NOVO = troca(PONTOS, ('Leo;3;400', 'Leo;3;700'))
TEMPOS_CSV = 'corredor;segundos\nNina;13.4\nTheo;12.9\nIris;14.2\nDavi;13.1\n'
PRENSAS = ['P-03', 'P-07', 'P-09']
CAB_TURNO = 'maquina;hora;temperatura;vibracao'
TURNO_A = por_hora(CAB_TURNO, PRENSAS,
                   [['61.0', '63.5', '66.0', '64.0'], ['68.0', '72.5', '91.0', '64.5'], ['70.0', '75.5', '73.0', '69.5']],
                   [['3.1', '3.3', '3.2', '3.0'], ['5.2', '7.4', '11.6', '5.5'], ['4.8', '5.0', '5.1', '4.7']])
TURNO_B = por_hora(CAB_TURNO, PRENSAS,
                   [['70.0'] * 4, ['50.0', '60.0', '70.0', '80.0'], ['69.5'] * 4],
                   [['3.4', '3.5', '3.4', '3.6'], ['4.0', '4.6', '5.3', '6.1'], ['4.9', '4.9', '5.0', '4.8']])
ARQ = 'leituras_turno.csv'

# ---------------------------------------------------------------- exemplos resolvidos
LER = """// Exemplo resolvido: ler um arquivo de texto
// Cada linha do arquivo vira um lugar do vetor.

string[] linhas = File.ReadAllLines("elenco.csv");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");

for (int i = 0; i < linhas.Length; i++)
{
    Console.WriteLine($"linhas[{i}]: {linhas[i]}");
}
"""
SEPARAR = """// Exemplo resolvido: separar os campos de cada linha
// O Split corta a linha no ponto e vírgula. Cada pedaço vira um lugar do vetor campos.

string[] linhas = File.ReadAllLines("elenco.csv");
int total = 0;

for (int i = 1; i < linhas.Length; i++)   // começa na 1: a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int gols = Convert.ToInt32(campos[2]);   // o texto vira número

    Console.WriteLine($"{campos[0]}, camisa {campos[1]}: {gols} gols");
    total = total + gols;
}

Console.WriteLine($"Total: {total} gols");
"""
DEMO = """// Demonstração do docente (E2): os dados saem do código e vão para o arquivo
// Ponto de partida: o elenco está escrito no programa. Elenco novo é programa novo.

string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
int total = 0;

for (int i = 0; i < nomes.Length; i++)
{
    Console.WriteLine($"{nomes[i]}, camisa {camisas[i]}: {gols[i]} gols");
    total = total + gols[i];
}

Console.WriteLine($"Total: {total} gols");
"""
PONTO_VIRGULA = """// Exemplo resolvido: o número com ponto
// O relógio grava os quilômetros com ponto. O Windows em português usa vírgula.

using System.Globalization;

string[] linhas = File.ReadAllLines("treino.csv");

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double errado = Convert.ToDouble(campos[1]);
    double certo = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);

    Console.WriteLine($"Dia {campos[0]}: no arquivo está {campos[1]}. Errado: {errado:F1} km. Certo: {certo:F1} km.");
}
"""
FALTA = """// Exemplo resolvido: o arquivo pode faltar
// O arquivo campeonato.csv não existe, de propósito.

string arquivo = "campeonato.csv";

if (File.Exists(arquivo))
{
    string[] linhas = File.ReadAllLines(arquivo);
    Console.WriteLine($"{linhas.Length} linhas lidas.");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
"""
NAO_ENCONTRADO = """// Exemplo: o nome do arquivo escrito errado
// Este programa para no meio, de propósito: o arquivo se chama elenco.csv, e não elenco.cvs.

string[] linhas = File.ReadAllLines("elenco.cvs");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");
"""
LEITURA_PASSOS = """string[] linhas = File.ReadAllLines("passos.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
    {
        if (nomes[pessoa] == campos[0])
        {
            passos[pessoa, dia - 1] = valor;
        }
    }
}

"""
PASSOS = """// Exemplo resolvido: os passos do grupo, lidos do arquivo do relógio
// linha: pessoa (3); coluna: dia (4). A meta é de 8000 passos por dia.

string[] nomes = { "Ana", "Bia", "Leo" };
int pessoas = 3;
int dias = 4;
int[,] passos = new int[pessoas, dias];   // vazia: os valores vêm do arquivo

""" + LEITURA_PASSOS + c12.P_LINHAS

# ---------------------------------------------------------------- AT01 — a mochila do jogo (papel)
MOCHILA = 'item;quantidade;peso\nespada;1;4\nescudo;2;7\nflecha;30;0\npedra;5;3\n'
_L = 'string[] linhas = File.ReadAllLines("mochila.csv");\n'
AT01_A = _L + """Console.WriteLine(linhas[0]);
Console.WriteLine(linhas[2]);
Console.WriteLine(linhas.Length);

string[] campos = linhas[3].Split(';');

Console.WriteLine(campos[0]);
Console.WriteLine(campos[1]);
Console.WriteLine(campos.Length);
"""
AT01_A_FORA = AT01_A + 'Console.WriteLine(campos[3]);\n'
AT01_B = _L + """string[] campos = linhas[3].Split(';');

Console.WriteLine(campos[1] + campos[1]);
Console.WriteLine(Convert.ToInt32(campos[1]) + Convert.ToInt32(campos[1]));
"""
AT01_C = _L + """int total = 0;

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    int quantidade = Convert.ToInt32(campos[1]);
    total = total + quantidade;
    Console.WriteLine($"{campos[0]}: {quantidade}");
}

Console.WriteLine($"Total: {total} itens");
"""

# ---------------------------------------------------------------- AT03 — o placar que vem do arquivo
PLACAR_TABELA = """Console.WriteLine("        F1    F2    F3   Total");

for (int jogador = 0; jogador < jogadores; jogador++)
{
    int total = 0;

    Console.Write($"{nomes[jogador]} ");

    for (int fase = 0; fase < fases; fase++)
    {
        Console.Write($"{pontos[jogador, fase],6}");
        total = total + pontos[jogador, fase];
    }

    Console.WriteLine($"{total,8}");
}
"""
PLACAR_INICIO = """// AT03 - O placar que vem do arquivo (prática guiada)
// linha: jogador (2); coluna: fase (3). Os pontos estão escritos no código: placar novo, programa novo.

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos =
{
    { 300, 450, 200 },
    { 250, 500, 400 }
};

""" + PLACAR_TABELA
PLACAR_LER = 'string[] linhas = File.ReadAllLines("pontos_fases.csv");\n'
PLACAR_P2 = PLACAR_LER + """
Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");
Console.WriteLine(linhas[0]);
"""
PLACAR_P3 = PLACAR_LER + """
for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    Console.WriteLine($"{campos[0]} fez {campos[2]} na fase {campos[1]}");
}
"""
PLACAR_LEITURA = PLACAR_LER + """
for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int fase = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int jogador = 0; jogador < jogadores; jogador++)   // de quem é esta linha?
    {
        if (nomes[jogador] == campos[0])
        {
            pontos[jogador, fase - 1] = valor;
        }
    }
}

"""
PLACAR_CAB = """// AT03 - O placar que vem do arquivo (prática guiada)
// linha: jogador (2); coluna: fase (3). Placar novo: troca-se só o arquivo.

string[] nomes = { "Bia", "Leo" };
int jogadores = 2;
int fases = 3;
int[,] pontos = new int[jogadores, fases];   // vazia: os valores vêm do arquivo

"""
PLACAR = PLACAR_CAB + PLACAR_LEITURA + PLACAR_TABELA
PLACAR_COM_P2 = troca(PLACAR_INICIO, ('};\n\nConsole', '};\n\n' + PLACAR_P2 + '\nConsole'))
PLACAR_COM_P3 = troca(PLACAR_INICIO, ('};\n\nConsole', '};\n\n' + PLACAR_P3 + '\nConsole'))

# ---------------------------------------------------------------- AT04 — o ponto que virou outro número; o arquivo que falta
TEMPOS_INICIO = """// AT04 - Os tempos da corrida de 100 metros
// O cronômetro da pista grava os segundos com ponto.

string arquivo = "tempos.csv";
string[] linhas = File.ReadAllLines(arquivo);
double soma = 0;

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double segundos = Convert.ToDouble(campos[1]);

    Console.WriteLine($"{campos[0]}: {segundos:F1} s");
    soma = soma + segundos;
}

double media = soma / (linhas.Length - 1);   // sem contar o cabeçalho
Console.WriteLine($"Média: {media:F1} s");
"""
TEMPOS_P1 = troca(TEMPOS_INICIO, ('com ponto.\n\n', 'com ponto.\n\nusing System.Globalization;\n\n'),
                  ('Convert.ToDouble(campos[1])', 'Convert.ToDouble(campos[1], CultureInfo.InvariantCulture)'))
TEMPOS_FALTA = troca(TEMPOS_P1, ('"tempos.csv"', '"tempo.csv"'))


def recuar(texto, n=4):
    return ''.join((' ' * n + l) if l.strip() else l for l in texto.splitlines(keepends=True))


_meio = TEMPOS_P1[TEMPOS_P1.index('string[] linhas'):]
TEMPOS = TEMPOS_P1[:TEMPOS_P1.index('string[] linhas')] + '\nif (File.Exists(arquivo))\n{\n' + recuar(_meio) + """}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
"""
TEMPOS_SOLUCAO_FALTA = troca(TEMPOS, ('"tempos.csv"', '"tempo.csv"'))

# ---------------------------------------------------------------- a dependência: o pacote Newtonsoft.Json
PACOTE_INICIO = """// Demonstração do docente (E5): usar uma peça pronta, feita por outra pessoa
// O site do campeonato pede o placar neste formato: [[300,450,200],[250,500,400]]

string[] nomes = { "Bia", "Leo" };
int[,] pontos =
{
    { 300, 450, 200 },
    { 250, 500, 400 }
};

Console.WriteLine($"{nomes.Length} jogadores e {pontos.Length} valores para enviar.");
"""
PACOTE_PRONTO = troca(PACOTE_INICIO, ('400]]\n\n', '400]]\n\nusing Newtonsoft.Json;\n\n'),
                      ('Console.WriteLine($"{nomes.Length} jogadores e {pontos.Length} valores para enviar.");\n',
                       'Console.WriteLine(JsonConvert.SerializeObject(nomes));\nConsole.WriteLine(JsonConvert.SerializeObject(pontos));\n'))
AT06 = troca(PLACAR, ('// AT03 - O placar que vem do arquivo (prática guiada)', '// AT06 - O placar em JSON, com um pacote do NuGet (complementar)'),
             ('só o arquivo.\n\n', 'só o arquivo.\n\nusing Newtonsoft.Json;\n\n')) + """
Console.WriteLine();
Console.WriteLine(JsonConvert.SerializeObject(nomes));
Console.WriteLine(JsonConvert.SerializeObject(pontos));
"""

# ---------------------------------------------------------------- AT05 — desafio: o Monitor lê o arquivo do coletor
_LITERAL = 'double[,] tabela =\n{\n' + c12.TURNO_A + '};\n'
CAB3 = ('// Etapa 2: as leituras da P-07 num vetor e a tabela das prensas numa matriz, com média e alertas.',
        '// Etapa 3, em andamento: a tabela das prensas vem do arquivo do coletor.')
_HORAS = ('int horas = 4;\n', f'int horas = 4;\nstring arquivo = "{ARQ}";   // gravado pelo coletor\n')
_ABRE4 = '    else if (opcao == 4)\n    {\n'
B_LEITURA = """        string[] linhas = File.ReadAllLines(arquivo);
        Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

        for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
        {
            string[] campos = linhas[i].Split(';');
            Console.WriteLine($"{campos[0]}, hora {campos[1]}: {campos[2]}");   // provisório, para conferir
        }

"""
C_LEITURA = """        double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo
        string[] linhas = File.ReadAllLines(arquivo);
        Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

        for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
        {
            string[] campos = linhas[i].Split(';');
            int hora = Convert.ToInt32(campos[1]);
            double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);   // com ponto

            for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
            {
                if (prensas[maquina] == campos[0])
                {
                    tabela[maquina, hora - 1] = temperatura;
                }
            }
        }

"""
USING = ('coletor.\n\n', 'coletor.\n\nusing System.Globalization;\n\n')
PARTE_B = troca(c12.ETAPA2, CAB3, _HORAS, (_ABRE4, _ABRE4 + B_LEITURA))
PARTE_C = troca(c12.ETAPA2, CAB3, _HORAS, (_LITERAL, ''), (_ABRE4, _ABRE4 + C_LEITURA), USING)
_corpo4 = C_LEITURA + c12.T_TIT + c12.C_CORPO + c12.D_CORPO
MONITOR = troca(PARTE_C, (_corpo4, '        if (File.Exists(arquivo))\n        {\n' + recuar(_corpo4) + """        }
        else
        {
            Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
        }
"""))
MONITOR_COM_NOME = troca(MONITOR, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
OPCAO4 = MONITOR[MONITOR.index(_ABRE4):MONITOR.index(c12.SAIR)]
PONTO_ETAPA2 = c12.ETAPA2

# ---------------------------------------------------------------- material teórico: a verificação
FRUTAS = 'fruta;quantidade;preco\nbanana;12;4.50\nuva;3;9.90\n'
_F = 'string[] linhas = File.ReadAllLines("frutas.csv");\n'
MT_VERIFICA = """using System.Globalization;

""" + _F + """string[] campos = linhas[2].Split(';');

Console.WriteLine(linhas.Length);
Console.WriteLine(campos[0]);
Console.WriteLine(campos[1] + 1);
Console.WriteLine(Convert.ToInt32(campos[1]) + 1);
Console.WriteLine(Convert.ToDouble(campos[2]));
Console.WriteLine(Convert.ToDouble(campos[2], CultureInfo.InvariantCulture));
Console.WriteLine(File.Exists("legumes.csv"));
"""

# ---------------------------------------------------------------- versões com os erros típicos, para o gabarito e o guia
P, T, M = {'pontos_fases.csv': PONTOS}, {'tempos.csv': TEMPOS_CSV}, {ARQ: TURNO_A}
_PONTO = ', CultureInfo.InvariantCulture'
ERROS = {   # nome: (código, arquivos, casos). Caso: (o que é digitado, arquivos no lugar dos originais; None = sem o arquivo)
    'E1_comeca_no_zero': (troca(PLACAR, ('int i = 1;', 'int i = 0;')), P, [[]]),
    'E2_sem_avisar_do_ponto': (troca(MONITOR, (_PONTO, '')), M, [[4, 0]]),
    'E3_nome_errado': (troca(PLACAR, ('pontos_fases.csv', 'pontos_fase.csv')), P, [[]]),
    'E4_arquivo_sem_a_copia': (PLACAR, P, [([], {'pontos_fases.csv': None})]),
    'E5_split_com_virgula': (troca(PLACAR, ("Split(';')", "Split(',')")), P, [[]]),
    'E6_sem_o_using': (troca(MONITOR, ('using System.Globalization;\n\n', '')), M, []),
    'E7_sem_o_menos_1': (troca(MONITOR, ('tabela[maquina, hora - 1]', 'tabela[maquina, hora]')), M, [[4, 0]]),
    'E8_texto_em_double': (troca(MONITOR, ('Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);', 'campos[2];')), M, []),
    'E9_menor_ou_igual': (troca(PLACAR, ('i < linhas.Length', 'i <= linhas.Length')), P, [[]]),
    'E10_linha_em_branco_no_fim': (PLACAR, P, [([], {'pontos_fases.csv': PONTOS + '\n'})]),
    'E11_nome_diferente': (MONITOR, M, [([4, 0], {ARQ: TURNO_A.replace('P-09', 'P09')})]),
    'E12_arquivo_com_virgula': (MONITOR, M, [([4, 0], {ARQ: re.sub(r'(\d)\.(\d)', r'\1,\2', TURNO_A)})]),
    'E13_matriz_dentro_do_laco': (troca(MONITOR, ('            double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo\n', ''),
                                        ("                string[] campos = linhas[i].Split(';');\n", "                double[,] tabela = new double[maquinas, horas];\n                string[] campos = linhas[i].Split(';');\n")), M, []),
    'E14_exists_depois_de_ler': (troca(TEMPOS_FALTA, ('double media', 'if (!File.Exists(arquivo))\n{\n    Console.WriteLine("Arquivo não encontrado.");\n}\n\ndouble media')), T, [[]]),
    'E15_exist_sem_s': (troca(TEMPOS, ('File.Exists', 'File.Exist')), T, []),
    'E16_campo_trocado': (troca(MONITOR, ('Convert.ToInt32(campos[1])', 'Convert.ToInt32(campos[2])')), M, [[4, 0]]),
    'E17_readalltext': (troca(PLACAR, ('ReadAllLines', 'ReadAllText')), P, []),
    'E18_using_no_meio': (troca(TEMPOS_INICIO, ('string arquivo', 'string pista = "100 metros";\nusing System.Globalization;\nstring arquivo')), T, []),
    'E19_barra_no_caminho': (troca(PLACAR, ('"pontos_fases.csv"', '"C:\\LOG\\pontos_fases.csv"')), P, []),
    'E20_sem_o_cabecalho': (MONITOR, M, [([4, 0], {ARQ: TURNO_A.split('\n', 1)[1]})]),
    'E21_linha_invalida': (MONITOR, M, [([4, 0], {ARQ: TURNO_A.replace('P-07;3;91.0;11.6', 'P-07;3;ERRO;11.6')})]),
    'E22_pacote_faltando': (PACOTE_PRONTO, {}, []),
    'E23_split_com_texto': (troca(PLACAR, ("Split(';')", 'Split(";")')), P, [[]]),
    'E24_troca_ponto_por_virgula': (troca(MONITOR, ('Convert.ToDouble(campos[2], CultureInfo.InvariantCulture)', "Convert.ToDouble(campos[2].Replace('.', ','))")), M, [[4, 0]]),
    'E26_monitor_comeca_no_zero': (troca(MONITOR, ('int i = 1;', 'int i = 0;')), M, [[4, 0]]),
    'E27_json_sem_o_using': (troca(AT06, ('using Newtonsoft.Json;\n\n', '')), P, []),
    'E25_na_ordem_com_contador': (troca(PLACAR, (PLACAR_LEITURA, PLACAR_LER + """int proxima = 1;   // a linha 0 é o cabeçalho

for (int fase = 0; fase < fases; fase++)
{
    for (int jogador = 0; jogador < jogadores; jogador++)
    {
        string[] campos = linhas[proxima].Split(';');
        pontos[jogador, fase] = Convert.ToInt32(campos[2]);
        proxima = proxima + 1;
    }
}

""")), P, [[], ([], {'pontos_fases.csv': 'jogador;fase;pontos\nLeo;1;250\nBia;1;300\nBia;2;450\nLeo;2;500\nBia;3;200\nLeo;3;400\n'})]),
}

SO_ARQUIVO = {**M, 'pontos_fases.csv': PONTOS}
PROGRAMAS = {   # pasta: (código, arquivos dentro do projeto, com o pacote?)
    ALUNO / 'Exemplo_LerArquivo': (LER, {'elenco.csv': ELENCO}, False),
    ALUNO / 'Exemplo_SepararCampos': (SEPARAR, {'elenco.csv': ELENCO}, False),
    ALUNO / 'Exemplo_PontoOuVirgula': (PONTO_VIRGULA, {'treino.csv': TREINO}, False),
    ALUNO / 'Exemplo_ArquivoQueFalta': (FALTA, {}, False),
    ALUNO / 'Exemplo_NomeErrado': (NAO_ENCONTRADO, {'elenco.csv': ELENCO}, False),
    ALUNO / 'Exemplo_PassosDoArquivo': (PASSOS, {'passos.csv': PASSOS_CSV}, False),
    ALUNO / 'AT03_PlacarDoArquivo': (PLACAR_INICIO, {}, False),        # o aluno põe o arquivo no projeto
    ALUNO / 'AT04_TemposDaCorrida': (TEMPOS_INICIO, T, False),
    DOC / 'Demonstracao_Elenco': (DEMO, {'elenco.csv': ELENCO}, False),
    DOC / 'Demonstracao_Pacote': (PACOTE_INICIO, {}, False),
    DOC / 'PontoDePartida_Etapa2': (PONTO_ETAPA2, {}, False),
    GAB / 'AT03_PlacarDoArquivo_solucao': (PLACAR, P, False),
    GAB / 'AT04_TemposDaCorrida_solucao': (TEMPOS, T, False),
    GAB / 'AT06_PlacarEmJson_solucao': (AT06, P, True),
    GAB / 'Demonstracao_Pacote_pronta': (PACOTE_PRONTO, {}, True),
    GAB / 'SA3_MonitorDeTurno_aula13': (MONITOR_COM_NOME, M, False),
}
SOLTOS = {CSV / 'pontos_fases.csv': PONTOS, CSV / 'turno_A' / ARQ: TURNO_A, CSV / 'turno_B' / ARQ: TURNO_B}
B = {ARQ: TURNO_B}
SEM = {ARQ: None}
CASOS = {
    'Demonstracao_Elenco': [[]], 'AT03_PlacarDoArquivo_solucao': [[], ([], {'pontos_fases.csv': PONTOS_NOVO})],
    'Exemplo_SepararCampos': [[], ([], {'elenco.csv': ELENCO_NOVO})],
    'PontoDePartida_Etapa2': [c12.P07 + [2, 3, 4, 0]],
    'SA3_MonitorDeTurno_aula13': [[4, 0], ([4, 0], B), ([4, 0], SEM), c12.P07 + [2, 3, 4, 7, 0], [4, 4, 0]],
    'AT05_teste3': [[4, *c12.P07, 2, 0]], 'AT05_parteB': [[4, 0]], 'AT05_parteC': [[4, 0], ([4, 0], SEM)],
}
VARIANTES = {   # nome: (código, arquivos, pacote)
    'AT01_parteA': (AT01_A, {'mochila.csv': MOCHILA}, False), 'AT01_parteA_fora': (AT01_A_FORA, {'mochila.csv': MOCHILA}, False),
    'AT01_parteB': (AT01_B, {'mochila.csv': MOCHILA}, False), 'AT01_parteC': (AT01_C, {'mochila.csv': MOCHILA}, False),
    'AT03_passo2': (PLACAR_COM_P2, P, False), 'AT03_passo3': (PLACAR_COM_P3, P, False),
    'AT04_com_o_ponto': (TEMPOS_P1, T, False), 'AT04_arquivo_errado': (TEMPOS_FALTA, T, False), 'AT04_arquivo_errado_com_if': (TEMPOS_SOLUCAO_FALTA, T, False),
    'AT05_teste3': (troca(MONITOR, (f'"{ARQ}"', '"leituras_manha.csv"')), M, False),
    'AT05_parteB': (PARTE_B, M, False), 'AT05_parteC': (PARTE_C, M, False),
    'MT_verifica': (MT_VERIFICA, {'frutas.csv': FRUTAS}, False),
}
for _n, (_c, _a, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = (_c, _a, _n == 'E27_json_sem_o_using'), _v

MSG_COMMIT = 'Leitura do arquivo do coletor'
SOLUCAO = c9.SOLUCAO


def escrever(pasta, codigo, arquivos, pacote):
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / f'{pasta.name}.csproj').write_text(csproj(arquivos, pacote), encoding='utf-8')
    (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
    for a, texto in arquivos.items():
        (pasta / a).write_text(texto, encoding='utf-8')


def gerar():
    for pasta, (codigo, arquivos, pacote) in PROGRAMAS.items():
        escrever(pasta, codigo, arquivos, pacote)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in SOLTOS.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
        print('arquivo:', f.relative_to(AULA))


def um_programa(item):
    nome, (codigo, arquivos, pacote) = item
    destino = BUILD / 'programas' / nome
    escrever(destino, codigo, arquivos, pacote)
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    avisos = sorted({re.sub(r'^.*Program\.cs', 'Program.cs', l).split(' [')[0] for l in b.stdout.splitlines()
                     if ': warning ' in l or ': error ' in l})
    res = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
    if not res['build_ok']:
        return nome, res
    saida = destino / 'bin' / 'Debug' / 'net10.0'
    perguntas = '\n'.join(re.findall(r'^\s*Console\.Write\(\$?".*[:?] "\);', codigo, flags=re.M))   # só as que esperam digitação
    pagina = f'cp{ctypes.windll.kernel32.GetOEMCP()}'
    for caso in CASOS.get(nome, [[]]):
        entradas, trocados = caso if isinstance(caso, tuple) else (caso, {})
        for a, texto in {**arquivos, **trocados}.items():    # o que o "Copiar sempre" faria antes de cada execução
            (saida / a).unlink(missing_ok=True)
            if texto is not None:
                (saida / a).write_text(texto, encoding='utf-8')
        r = subprocess.run([str(saida / f'{nome}.exe')], input=''.join(f'{v}\n' for v in entradas).encode('ascii'), cwd=saida,
                           capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        erro = [l.replace(str(saida), '...') for l in r.stderr.decode(pagina).strip().splitlines()]
        res['execucoes'].append({'caso': (' | '.join(map(str, entradas)) or 'nada digitado') + (' [' + ', '.join(f'{a} {"ausente" if t is None else "trocado"}' for a, t in trocados.items()) + ']' if trocados else ''),
                                 'entradas': entradas, 'codigo_saida': r.returncode,
                                 'tela': c10.tela(r.stdout.decode(pagina).replace('\r\n', '\n'), perguntas, entradas),
                                 'erro': erro[:2], 'linha_do_erro': next((l.split('Program.cs:')[1] for l in reversed(erro) if 'Program.cs:' in l), '')})
    return nome, res


def roteiro_aula13():
    """O repositório das Aulas 9 a 12 (4 commits) recebe o código, o arquivo e o projeto de hoje: o quinto commit."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (proj / f'{SOLUCAO}.csproj').write_text(c5.CSPROJ, encoding='utf-8')
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    antes = c9.RoteiroFixo('Aulas 9 a 12', sol)
    antes.git('init')
    antes.dotnet('new', 'gitignore')
    antes.git('config', 'user.name', 'Ana Souza')
    antes.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((c9.MENU_COM_NOME, c9.MSG_COMMIT), (c10.ETAPA1_COM_NOME, c10.MSG_COMMIT), (c11.AULA11_COM_NOME, c11.MSG_COMMIT),
                        (c12.ETAPA2_COM_NOME, c12.MSG_COMMIT)):
        (proj / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        antes.git('add', '.')
        antes.git('commit', '-m', msg)
    (proj / 'Program.cs').write_text(MONITOR_COM_NOME, encoding='utf-8-sig')
    (proj / f'{SOLUCAO}.csproj').write_text(csproj([ARQ]), encoding='utf-8')
    (proj / ARQ).write_text(TURNO_A, encoding='utf-8')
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
    partes = [f'{e["caso"]} -> {final(e["tela"])[:70]}' + (f' (código {e["codigo_saida"]}: {e["erro"][:1]} {e["linha_do_erro"]})' if e['codigo_saida'] else '') for e in r['execucoes']]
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
        rot = None if nomes else ex.submit(roteiro_aula13)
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
