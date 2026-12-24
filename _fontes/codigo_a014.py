# -*- coding: utf-8 -*-
"""Gera os projetos C# e os arquivos da Aula 14 de LOG (gravar o relatório; linha com defeito; métodos) e testa tudo.

Formato (docente, 23/12/2026: "pode continuar sem precisar da minha aprovação [...] com os exemplos como esta montado"):
a súmula no papel, a caixa misteriosa (jogo do método), o placar sujo que fica limpo no Visual Studio, a largada queimada
que para o programa e, no Monitor de Turno, o relatorio_turno.txt com métodos e com a linha com defeito tratada.

Regras únicas da aula: monte as linhas num vetor e grave o vetor (File.WriteAllLines grava por cima); antes de usar um
texto como número, pergunte (TryParse); um método tem nome com verbo, recebe pelos parênteses e devolve com return; os
dados entram pelos parênteses e só os valores fixos ficam no começo do programa; valor fixo tem nome (const).

Os testes rodam o .exe com a pasta atual em bin/Debug/net10.0, como o Visual Studio faz, e guardam o que foi gravado.

Uso: python codigo_a014.py                    gera os arquivos
     python codigo_a014.py testar NOME...     refaz só os programas indicados
     python codigo_a014.py testar             compila e executa tudo em build/a014 e refaz o roteiro do Git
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
import codigo_a013 as c13
from codigo_a008 import final, troca
from codigo_a013 import ARQ, TURNO_A, TURNO_B, por_hora, recuar
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_014'
ALUNO = AULA / 'Codigo_Fonte'
CSV = ALUNO / 'Arquivos_CSV'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a014'
REL = 'relatorio_turno.txt'

# ---------------------------------------------------------------- os arquivos (dados fictícios)
TURNO_DEFEITO = troca(TURNO_A, ('P-07;3;91.0;11.6', 'P-07;3;ERRO;11.6'))
TURNO_VARIOS = troca(TURNO_A, ('P-07;3;91.0;11.6', 'P-07;3;ERRO;11.6'), ('P-03;2;63.5;3.3', 'P-03;2'), ('P-09;4;69.5;4.7', 'P-09;9;69.5;4.7'))
TEMPOS = 'corredor;segundos\nNina;13.4\nTheo;queimou\nIris;14.2\nDavi;13.1\n'
PASSOS_CSV = troca(c13.PASSOS_CSV, ('Leo;3;', 'Leo;3;sem bateria#'))
PASSOS_CSV = re.sub(r'sem bateria#\d+', 'sem bateria', PASSOS_CSV)

# ---------------------------------------------------------------- gravar: do vetor para o arquivo
GRAVAR = """// Exemplo resolvido: gravar as linhas de um vetor num arquivo de texto

string[] sumula = new string[4];
sumula[0] = "SÚMULA DO JOGO DE VÔLEI";
sumula[1] = "Time Azul: 2 sets";
sumula[2] = "Time Verde: 1 set";
sumula[3] = "Público: 120 pessoas";

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
"""
CRESCE = """// Exemplo resolvido: um texto que cresce dentro do laço

int[] pontos = { 25, 23, 27 };
string linha = "Time Azul:";   // acumulador de texto

for (int i = 0; i < pontos.Length; i++)
{
    linha = linha + $"{pontos[i],4}";
}

Console.WriteLine(linha);
"""
DEMO = """// Demonstração do docente (E2): a súmula vai para um arquivo

string[] times = { "Azul", "Verde" };
int[,] sets =
{
    { 25, 23, 27 },
    { 20, 25, 25 }
};

Console.WriteLine("SÚMULA DO JOGO");

for (int time = 0; time < 2; time++)
{
    Console.Write($"{times[time],-6}");

    for (int set = 0; set < 3; set++)
    {
        Console.Write($"{sets[time, set],4}");
    }

    Console.WriteLine();
}
"""
DEMO_PRONTA = """// Demonstração do docente (E2): a súmula vai para um arquivo

string[] times = { "Azul", "Verde" };
int[,] sets =
{
    { 25, 23, 27 },
    { 20, 25, 25 }
};

string[] sumula = new string[3];   // título e dois times
sumula[0] = "SÚMULA DO JOGO";

for (int time = 0; time < 2; time++)
{
    string linha = $"{times[time],-6}";   // acumulador de texto

    for (int set = 0; set < 3; set++)
    {
        linha = linha + $"{sets[time, set],4}";
    }

    sumula[time + 1] = linha;
}

for (int i = 0; i < sumula.Length; i++)
{
    Console.WriteLine(sumula[i]);
}

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
"""

# ---------------------------------------------------------------- métodos
REPETIDO = """// Antes: a mesma conta, escrita três vezes

Console.WriteLine($"Time Azul: {5 * 3 + 2} pontos");
Console.WriteLine($"Time Verde: {4 * 3 + 4} pontos");
Console.WriteLine($"Time Branco: {6 * 3 + 0} pontos");
"""
METODO = """// Exemplo resolvido: um método que devolve um número

const int PontosPorVitoria = 3;

Console.WriteLine($"Time Azul: {CalcularPontos(5, 2)} pontos");
Console.WriteLine($"Time Verde: {CalcularPontos(4, 4)} pontos");
Console.WriteLine($"Time Branco: {CalcularPontos(6, 0)} pontos");

int CalcularPontos(int vitorias, int empates)
{
    int pontos = vitorias * PontosPorVitoria + empates;
    return pontos;
}
"""
METODO_VOID = """// Exemplo resolvido: um método que só faz, sem devolver nada

string[] escalacao = { "10 - Ana", "4 - Bia", "8 - Caio" };
string[] reservas = { "1 - Duda", "7 - Eva" };

Console.WriteLine("Titulares");
MostrarLinhas(escalacao);
Console.WriteLine("Reservas");
MostrarLinhas(reservas);

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine($"  {linhas[i]}");
    }
}
"""

# ---------------------------------------------------------------- a pergunta antes da conversão
PERGUNTA = """// Exemplo resolvido: perguntar se o texto vira número

using System.Globalization;

string[] textos = { "5.2", "sem sinal", "", "6.1" };

for (int i = 0; i < textos.Length; i++)
{
    if (double.TryParse(textos[i], CultureInfo.InvariantCulture, out double distancia))
    {
        Console.WriteLine($"[{textos[i]}] é número: {distancia:F1} km");
    }
    else
    {
        Console.WriteLine($"[{textos[i]}] não é número");
    }
}
"""
MENU_INICIO = """// Demonstração do docente (E5): a letra digitada no menu do jogo

int opcao = -1;   // ainda não escolheu

while (opcao != 0)
{
    Console.WriteLine("1 - Jogar   0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        Console.WriteLine("Partida iniciada.");
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida.");
    }
}
"""
_LE = '    opcao = Convert.ToInt32(Console.ReadLine());\n'
MENU_ARMADILHA = troca(MENU_INICIO, (_LE, '    int.TryParse(Console.ReadLine(), out opcao);\n'))
_LE_CERTO = """
    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }
"""
MENU_PRONTO = troca(MENU_INICIO, (_LE, _LE_CERTO))

# ---------------------------------------------------------------- exemplo resolvido do desafio: o relatório dos passos
PASSOS = """// Exemplo resolvido: o relatório dos passos do grupo
// linha: pessoa (3); coluna: dia (4)

const int MetaDePassos = 8000;

string[] nomes = { "Ana", "Bia", "Leo" };
int pessoas = 3;
int dias = 4;
int[,] passos = new int[pessoas, dias];   // vazia: 0 quer dizer sem registro
int ignoradas = 0;                        // contador

string[] linhas = File.ReadAllLines("passos.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);

    if (int.TryParse(campos[2], out int valor))
    {
        for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
        {
            if (nomes[pessoa] == campos[0])
            {
                passos[pessoa, dia - 1] = valor;
            }
        }
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
        ignoradas = ignoradas + 1;
    }
}

string[] relatorio = new string[pessoas + 2];   // cabeçalho, pessoas e ignoradas
relatorio[0] = "      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta";

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    string linha = $"{nomes[pessoa]} ";   // acumulador de texto

    for (int dia = 0; dia < dias; dia++)
    {
        linha = linha + $"{passos[pessoa, dia],7}";
    }

    double media = CalcularMedia(passos, pessoa);
    int naMeta = ContarDiasNaMeta(passos, pessoa);
    relatorio[pessoa + 1] = linha + $"{media,8:F0}{naMeta,6}";
}

relatorio[pessoas + 1] = $"Linhas ignoradas: {ignoradas}. O 0 quer dizer sem registro.";

MostrarLinhas(relatorio);
File.WriteAllLines("relatorio_passos.txt", relatorio);
Console.WriteLine("Relatório gravado em relatorio_passos.txt.");

// ---------- Métodos ----------

double CalcularMedia(int[,] passos, int pessoa)
{
    double soma = 0;   // acumulador
    int validos = 0;   // contador: só os dias com registro

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] > 0)
        {
            soma = soma + passos[pessoa, dia];
            validos = validos + 1;
        }
    }

    return soma / validos;
}

int ContarDiasNaMeta(int[,] passos, int pessoa)
{
    int naMeta = 0;   // contador

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] >= MetaDePassos)
        {
            naMeta = naMeta + 1;
        }
    }

    return naMeta;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
"""

# ---------------------------------------------------------------- AT01 — a súmula do jogo (papel)
AT01_A = """string[] sumula = new string[4];
sumula[0] = "SÚMULA DO JOGO";
sumula[1] = "Time Azul: 3 gols";
sumula[2] = "Time Verde: 2 gols";
sumula[3] = "Cartões: 1";

File.WriteAllLines("sumula.txt", sumula);
"""
AT01_B = """int[] gols = { 1, 0, 2 };
string linha = "Azul:";

for (int i = 0; i < gols.Length; i++)
{
    linha = linha + $" {gols[i]}";
}

Console.WriteLine(linha);
"""
AT01_C = """string[] placar = new string[2];

placar[0] = "Azul 1";
placar[1] = "Verde 0";
File.WriteAllLines("placar.txt", placar);

placar[0] = "Azul 2";
File.WriteAllLines("placar.txt", placar);
"""

# ---------------------------------------------------------------- AT02 — a caixa misteriosa (jogo): os oito métodos secretos
CAIXAS = {   # carta: (código com nomes ruins, nome sugerido, chamadas de exemplo)
    'A': ('int Caixa(int x)\n{\n    return x * 2;\n}', 'CalcularDobro(numero)', ['Caixa(4)', 'Caixa(10)', 'Caixa(0)', 'Caixa(25)']),
    'B': ('int Caixa(int x, int y)\n{\n    int z = x;\n\n    if (y > x)\n    {\n        z = y;\n    }\n\n    return z;\n}', 'EscolherMaior(primeiro, segundo)',
          ['Caixa(3, 8)', 'Caixa(9, 2)', 'Caixa(5, 5)', 'Caixa(0, 7)']),
    'C': ('int Caixa(int x, int y)\n{\n    return x * 3 + y;\n}', 'CalcularPontos(vitorias, empates)', ['Caixa(1, 0)', 'Caixa(0, 1)', 'Caixa(5, 2)', 'Caixa(4, 4)']),
    'D': ('int Caixa(int x, int y, int z)\n{\n    int c = 0;\n\n    if (x >= 70) { c = c + 1; }\n    if (y >= 70) { c = c + 1; }\n    if (z >= 70) { c = c + 1; }\n\n    return c;\n}',
          'ContarAlertas(leitura1, leitura2, leitura3)', ['Caixa(75, 60, 90)', 'Caixa(10, 20, 30)', 'Caixa(70, 69, 71)', 'Caixa(100, 100, 100)']),
    'E': ('int Caixa(int x, int y)\n{\n    return 2 * (x + y);\n}', 'CalcularPerimetro(comprimento, largura)', ['Caixa(1, 1)', 'Caixa(28, 15)', 'Caixa(10, 0)', 'Caixa(0, 3)']),
    'F': ('int Caixa(int x, int y)\n{\n    return x - y;\n}', 'CalcularSaldo(golsFeitos, golsSofridos)', ['Caixa(5, 2)', 'Caixa(2, 5)', 'Caixa(4, 4)', 'Caixa(10, 1)']),
    'G': ('int Caixa(int x)\n{\n    return x / 100;\n}', 'CalcularNivel(pontos)', ['Caixa(300)', 'Caixa(350)', 'Caixa(99)', 'Caixa(1000)']),
    'H': ('string Caixa(string x)\n{\n    return $"Olá, {x}!";\n}', 'MontarSaudacao(nome)', ['Caixa("Bia")', 'Caixa("Leo")', 'Caixa("")', 'Caixa("mundo")']),
}


def caixa_testada(carta):
    codigo, _, chamadas = CAIXAS[carta]
    return f'// AT02 - Caixa {carta}\n\n' + ''.join(f'Console.WriteLine({c});\n' for c in chamadas) + '\n' + codigo + '\n'


def nome_do_metodo(carta):
    """O mesmo método, com o nome e os parâmetros sugeridos no gabarito."""
    codigo, sugestao, chamadas = CAIXAS[carta]
    nome, params = sugestao[:-1].split('(')
    for velho, novo in zip('xyz', params.split(', ')):
        codigo = re.sub(rf'\b{velho}\b(?!\w)', novo, codigo) if not (velho == 'z' and carta == 'B') else codigo
    if carta == 'D':
        codigo = re.sub(r'\bc\b', 'alertas', codigo)
    if carta == 'B':
        codigo = re.sub(r'\bz\b', 'maior', codigo)
    return codigo.replace('Caixa', nome), [c.replace('Caixa', nome) for c in chamadas]


def caixas_com_nome():
    partes, metodos = [], []
    for c in CAIXAS:
        codigo, chamadas = nome_do_metodo(c)
        partes.append(f'Console.WriteLine($"{c}: ' + ' | '.join('{' + (x.replace('"', '\\"') if False else x) + '}' for x in chamadas) + '");\n')
        metodos.append(codigo + '\n')
    return '// AT02 - As oito caixas, com nomes que dizem o que cada método faz\n\n' + ''.join(partes) + '\n' + '\n'.join(metodos)


# ---------------------------------------------------------------- AT03 — o placar da final: do código sujo ao código limpo
def _bloco(i, var):
    return f"""int {var} = p[{i}, 0] + p[{i}, 1] + p[{i}, 2];
if ({var} >= 1000)
{{
    Console.WriteLine($"{{n[{i}]}}: {{{var}}} pontos - passou");
}}
else
{{
    Console.WriteLine($"{{n[{i}]}}: {{{var}}} pontos - fora");
}}
"""


_P_CAB = '// AT03 - O placar da final (prática guiada)\n\n'
_P_DADOS = """string[] n = { "Bia", "Leo", "Nina" };
int[,] p =
{
    { 300, 450, 200 },
    { 250, 500, 400 },
    { 500, 200, 400 }
};
"""
PLACAR_SUJO = _P_CAB + _P_DADOS + '\nConsole.WriteLine("PLACAR DA FINAL");\n\n' + '\n'.join(_bloco(i, v) for i, v in enumerate('abc'))


def _renomear(t):
    return re.sub(r'\bp(?=\[|\s*=)', 'pontos', re.sub(r'\bn(?=\[|\s*=)', 'nomes', t)).replace('string[] n ', 'string[] nomes ').replace('int[,] p\n', 'int[,] pontos\n')


PLACAR_P2 = _renomear(PLACAR_SUJO)
_CONST = '// AT03 - O placar da final (prática guiada)\n\nconst int PontosParaPassar = 1000;\n\n'
PLACAR_P3 = PLACAR_P2.replace(_P_CAB, _CONST).replace('>= 1000', '>= PontosParaPassar')
_P_DADOS2 = _renomear(_P_DADOS)
_SOMAR = """
// ---------- Métodos ----------

int SomarPontos(int[,] pontos, int jogador)
{
    int total = 0;   // acumulador

    for (int fase = 0; fase < Fases; fase++)
    {
        total = total + pontos[jogador, fase];
    }

    return total;
}
"""
_CONST4 = _CONST.replace('= 1000;\n', '= 1000;\nconst int Fases = 3;\n')
PLACAR_P4 = _CONST4 + _P_DADOS2 + """
Console.WriteLine("PLACAR DA FINAL");

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    int total = SomarPontos(pontos, jogador);
    string situacao = "fora";

    if (total >= PontosParaPassar)
    {
        situacao = "passou";
    }

    Console.WriteLine($"{nomes[jogador]}: {total} pontos - {situacao}");
}
""" + _SOMAR
MOSTRAR = """
void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
"""
PLACAR = troca(PLACAR_P4, ('Console.WriteLine("PLACAR DA FINAL");\n', 'string[] placar = new string[nomes.Length + 1];   // o título e os jogadores\nplacar[0] = "PLACAR DA FINAL";\n'),
               ('    Console.WriteLine($"{nomes[jogador]}: {total} pontos - {situacao}");\n}\n',
                '    placar[jogador + 1] = $"{nomes[jogador]}: {total} pontos - {situacao}";\n}\n\nMostrarLinhas(placar);\nFile.WriteAllLines("placar.txt", placar);\nConsole.WriteLine("Placar gravado em placar.txt.");\n')) + MOSTRAR
PLACAR_NOVA_REGRA = troca(PLACAR, ('PontosParaPassar = 1000', 'PontosParaPassar = 900'))

# ---------------------------------------------------------------- AT04 — a largada queimada
TEMPOS_INICIO = """// AT04 - Os tempos da corrida, com uma largada queimada (prática guiada)

using System.Globalization;

string[] linhas = File.ReadAllLines("tempos.csv");
double soma = 0;   // acumulador

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    double segundos = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);
    Console.WriteLine($"{campos[0]}: {segundos:F1} s");
    soma = soma + segundos;
}

double media = soma / (linhas.Length - 1);
Console.WriteLine($"Média: {media:F1} s");
"""
TEMPOS_P2 = """// AT04 - Os tempos da corrida, com uma largada queimada (prática guiada)

using System.Globalization;

string[] linhas = File.ReadAllLines("tempos.csv");
double soma = 0;   // acumulador

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');

    if (double.TryParse(campos[1], CultureInfo.InvariantCulture, out double segundos))
    {
        Console.WriteLine($"{campos[0]}: {segundos:F1} s");
        soma = soma + segundos;
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
    }
}

double media = soma / (linhas.Length - 1);
Console.WriteLine($"Média: {media:F1} s");
"""
TEMPOS_PRONTO = troca(TEMPOS_P2, ('double soma = 0;   // acumulador\n', 'double soma = 0;   // acumulador\nint validos = 0;   // contador: só os tempos que valem\n'),
                      ('        soma = soma + segundos;\n', '        soma = soma + segundos;\n        validos = validos + 1;\n'),
                      ('double media = soma / (linhas.Length - 1);', 'double media = soma / validos;'))

# ---------------------------------------------------------------- AT05 — desafio: o relatório do turno, com métodos
_CAB = ('// Etapa 3, em andamento: a tabela das prensas vem do arquivo do coletor.',
        '// Etapa 3: lê o arquivo do coletor, avisa a linha com defeito e grava o relatório do turno.')
_CONV = '                double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);   // com ponto\n'
_ACHA = """                for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                {
                    if (prensas[maquina] == campos[0])
                    {
                        tabela[maquina, hora - 1] = temperatura;
                    }
                }
"""
_ACHA_SE = """                if (double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura))
                {
""" + recuar(_ACHA) + """                }
                else
                {
                    Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
                    ignoradas = ignoradas + 1;
                }
"""
PARTE_B = troca(c13.MONITOR, _CAB, (_LE, _LE_CERTO), (_CONV + '\n' + _ACHA, '\n' + _ACHA_SE),
                ('            string[] linhas = File.ReadAllLines(arquivo);\n', '            int ignoradas = 0;   // contador: linhas com defeito\n            string[] linhas = File.ReadAllLines(arquivo);\n'))
CONST_ALERTA = 'const int TemperaturaDeAlerta = 70;   // em °C\n'
_LACO_PRENSA = """                double soma = 0;   // acumulador: começa de novo a cada prensa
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
"""
_LACO_METODO = """                Console.Write($"{prensas[maquina]}   ");

                for (int hora = 0; hora < horas; hora++)
                {
                    Console.Write($"{tabela[maquina, hora],8:F1}");
                }

                double media = CalcularMedia(tabela, maquina);
                int alertas = ContarAlertas(tabela, maquina);
                Console.WriteLine($"{media,8:F1}{alertas,9}");
"""
CALCULAR_MEDIA = """double CalcularMedia(double[,] tabela, int maquina)
{
    double soma = 0;   // acumulador
    int validas = 0;   // contador: só as leituras que chegaram

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] > 0)   // 0 quer dizer sem leitura
        {
            soma = soma + tabela[maquina, hora];
            validas = validas + 1;
        }
    }

    return soma / validas;
}
"""
CONTAR_ALERTAS = """int ContarAlertas(double[,] tabela, int maquina)
{
    int alertas = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] >= TemperaturaDeAlerta)
        {
            alertas = alertas + 1;
        }
    }

    return alertas;
}
"""
TIT_METODOS = '\n// ---------- Métodos ----------\n\n'
PARTE_C = troca(PARTE_B, (_LACO_PRENSA, _LACO_METODO), ('using System.Globalization;\n\n', 'using System.Globalization;\n\n' + CONST_ALERTA + '\n'))
PARTE_C = PARTE_C.replace('>= 70', '>= TemperaturaDeAlerta') + TIT_METODOS + CALCULAR_MEDIA + '\n' + CONTAR_ALERTAS
_TITULOS = """            Console.WriteLine("TABELA DO TURNO - temperatura em °C");
            Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas");
"""
_TITULOS_REL = """            string[] relatorio = new string[maquinas + 4];   // título, cabeçalho, prensas, alertas e ignoradas
            relatorio[0] = "TABELA DO TURNO - temperatura em °C";
            relatorio[1] = "         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas";
"""
_LINHA_REL = """                string linha = $"{prensas[maquina]}   ";   // acumulador de texto

                for (int hora = 0; hora < horas; hora++)
                {
                    linha = linha + $"{tabela[maquina, hora],8:F1}";
                }

                double media = CalcularMedia(tabela, maquina);
                int alertas = ContarAlertas(tabela, maquina);
                relatorio[maquina + 2] = linha + $"{media,8:F1}{alertas,9}";
"""
_FECHO_REL = """            relatorio[maquinas + 2] = linhaDosAlertas + $"   Total: {totalDeAlertas}";
            relatorio[maquinas + 3] = $"Linhas ignoradas: {ignoradas}. O 0,0 quer dizer sem leitura.";

            MostrarLinhas(relatorio);
            File.WriteAllLines(arquivoDoRelatorio, relatorio);
            Console.WriteLine($"Relatório gravado em {arquivoDoRelatorio}.");
"""
MONITOR = troca(PARTE_C, (_TITULOS, _TITULOS_REL), (_LACO_METODO, _LINHA_REL),
                ('            Console.Write("Alertas");\n', '            string linhaDosAlertas = "Alertas";   // acumulador de texto\n'),
                ('                Console.Write($"{alertasDaHora,8}");\n', '                linhaDosAlertas = linhaDosAlertas + $"{alertasDaHora,8}";\n'),
                ('            Console.WriteLine($"   Total: {totalDeAlertas}");\n', _FECHO_REL),
                ('// gravado pelo coletor\n', f'// gravado pelo coletor\nstring arquivoDoRelatorio = "{REL}";   // gravado por este programa\n'),
                ('            int totalDeAlertas = 0;\n\n            string', '            int totalDeAlertas = 0;\n            string')) + MOSTRAR
MONITOR_COM_NOME = troca(MONITOR, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
PONTO_AULA13 = c13.MONITOR

# ---------------------------------------------------------------- AT06 — complementar: a linha passa na inspeção?
_AT06_SE = '                if (double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura))\n                {\n'
AT06 = troca(MONITOR, ('                int hora = Convert.ToInt32(campos[1]);\n\n' + _AT06_SE,
                       '\n                if (LinhaValida(campos))\n                {\n                    int hora = Convert.ToInt32(campos[1]);\n                    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);\n\n')) + """
bool LinhaValida(string[] campos)
{
    bool valida = false;

    if (campos.Length == 4)
    {
        bool horaEhNumero = int.TryParse(campos[1], out int hora);
        bool temperaturaEhNumero = double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura);
        valida = horaEhNumero && temperaturaEhNumero && hora >= 1 && hora <= horas;
    }

    return valida;
}
"""

# ---------------------------------------------------------------- material teórico: a verificação
MT_VERIFICA = """string[] recado = new string[2];
recado[0] = "Treino";
recado[1] = MontarHorario(18);
File.WriteAllLines("recado.txt", recado);

string MontarHorario(int hora)
{
    return $"Começa às {hora}h";
}
"""

# ---------------------------------------------------------------- erros comuns (cada um roda ou deixa de compilar de verdade)
M, D = {ARQ: TURNO_A}, {ARQ: TURNO_DEFEITO}
T, P = {'tempos.csv': TEMPOS}, {'passos.csv': PASSOS_CSV}
_CHAMA = 'double media = CalcularMedia(tabela, maquina);'
ERROS = {   # nome: (código, arquivos, casos)
    'E1_gravar_dentro_do_laco': (troca(DEMO_PRONTA, ('    sumula[time + 1] = linha;\n', '    sumula[time + 1] = linha;\n    File.WriteAllText("sumula.txt", linha);\n'),
                                       ('File.WriteAllLines("sumula.txt", sumula);\n', '')), {}, [[]]),
    'E2_vetor_maior': (troca(PLACAR, ('new string[nomes.Length + 1]', 'new string[6]')), {}, [[]]),
    'E3_vetor_menor': (troca(MONITOR, ('new string[maquinas + 4]', 'new string[maquinas + 3]')), M, [[4, 0]]),
    'E4_sem_return': (troca(PLACAR, ('    return total;\n', '')), {}, []),
    'E5_resultado_perdido': (troca(PLACAR, ('    int total = SomarPontos(pontos, jogador);', '    int total = 0;\n    SomarPontos(pontos, jogador);')), {}, [[]]),
    'E6_void_com_return': (troca(METODO, ('int CalcularPontos', 'void CalcularPontos')), {}, []),
    'E7_faltou_um_valor': (troca(PLACAR, ('SomarPontos(pontos, jogador);', 'SomarPontos(jogador);')), {}, []),
    'E8_valores_trocados': (troca(PLACAR, ('SomarPontos(pontos, jogador);', 'SomarPontos(jogador, pontos);')), {}, []),
    'E9_media_em_int': (troca(MONITOR, (_CHAMA, _CHAMA.replace('double', 'int'))), M, []),
    'E10_nome_errado': (troca(PLACAR, ('SomarPontos(pontos, jogador);', 'SomarPonto(pontos, jogador);')), {}, []),
    'E11_sem_o_out': (troca(TEMPOS_PRONTO, ('out double segundos', 'double segundos')), T, []),
    'E11b_sem_o_out_menu': (troca(MENU_PRONTO, ('out opcao', 'opcao')), {}, []),
    'E12_sem_a_regra_do_ponto': (troca(TEMPOS_PRONTO, ('campos[1], CultureInfo.InvariantCulture, out', 'campos[1], out')), T, [[]]),
    'E13_todas_com_defeito': (TEMPOS_PRONTO, T, [([], {'tempos.csv': 'corredor;segundos\nNina;queimou\nTheo;queimou\n'})]),
    'E14_mudar_a_constante': (troca(PLACAR, ('string[] placar', 'PontosParaPassar = 900;\nstring[] placar')), {}, []),
    'E15_variavel_do_metodo_fora': (troca(MONITOR, ('                int alertas = ContarAlertas', '                Console.WriteLine(validas);\n                int alertas = ContarAlertas')), M, []),
    'E16_pasta_que_nao_existe': (troca(GRAVAR, ('"sumula.txt", sumula', '"jogos/sumula.txt", sumula')), {}, [[]]),
    'E17_falta_um_campo': (MONITOR, M, [([4, 0], {ARQ: TURNO_VARIOS})]),
    'E18_hora_9': (MONITOR, M, [([4, 0], {ARQ: troca(TURNO_A, ('P-09;4;', 'P-09;9;'))})]),
    'E19_prensa_inteira_com_defeito': (MONITOR, M, [([4, 0], {ARQ: re.sub(r'(P-07;\d;)[\d.]+', r'\1ERRO', TURNO_A)})]),
    'E20_return_dentro_do_laco': (troca(PLACAR, ('        total = total + pontos[jogador, fase];\n    }\n\n    return total;\n', '        total = total + pontos[jogador, fase];\n        return total;\n    }\n')), {}, []),
    'E21_ponto_e_virgula_no_metodo': (troca(METODO, ('int empates)\n', 'int empates);\n')), {}, []),
    'E22_media_com_o_zero': (troca(MONITOR, ('    return soma / validas;', '    return soma / horas;')), M, [([4, 0], {ARQ: TURNO_DEFEITO})]),
    'E23_convert_com_defeito': (c13.MONITOR, D, [[4, 0]]),
    'E24_letra_no_menu': (c13.MONITOR, M, [['a']]),
    'E25_dois_metodos_iguais': (PLACAR + MOSTRAR, {}, []),
    'E26_grava_vetor_vazio': (troca(PLACAR, ('File.WriteAllLines("placar.txt", placar);\n', ''), ('for (int jogador = 0; jogador < nomes.Length; jogador++)', 'File.WriteAllLines("placar.txt", placar);\n\nfor (int jogador = 0; jogador < nomes.Length; jogador++)')), {}, [[]]),
}

PROGRAMAS = {   # pasta: (código, arquivos dentro do projeto)
    ALUNO / 'Exemplo_GravarArquivo': (GRAVAR, {}),
    ALUNO / 'Exemplo_TextoQueCresce': (CRESCE, {}),
    ALUNO / 'Exemplo_MetodoPontos': (METODO, {}),
    ALUNO / 'Exemplo_MetodoMostrar': (METODO_VOID, {}),
    ALUNO / 'Exemplo_PerguntarNumero': (PERGUNTA, {}),
    ALUNO / 'Exemplo_RelatorioDePassos': (PASSOS, P),
    ALUNO / 'AT03_PlacarDaFinal': (PLACAR_SUJO, {}),
    ALUNO / 'AT04_LargadaQueimada': (TEMPOS_INICIO, T),
    DOC / 'Demonstracao_Sumula': (DEMO, {}),
    DOC / 'Demonstracao_LetraNoMenu': (MENU_INICIO, {}),
    DOC / 'PontoDePartida_Aula13': (PONTO_AULA13, M),
    GAB / 'Demonstracao_Sumula_pronta': (DEMO_PRONTA, {}),
    GAB / 'Demonstracao_LetraNoMenu_pronta': (MENU_PRONTO, {}),
    GAB / 'AT02_CaixasComNome': (caixas_com_nome(), {}),
    GAB / 'AT03_PlacarDaFinal_solucao': (PLACAR, {}),
    GAB / 'AT04_LargadaQueimada_solucao': (TEMPOS_PRONTO, T),
    GAB / 'AT06_LinhaValida_solucao': (AT06, {ARQ: TURNO_VARIOS}),
    GAB / 'SA3_MonitorDeTurno_aula14': (MONITOR_COM_NOME, D),
}
SOLTOS = {CSV / 'turno_com_defeito' / ARQ: TURNO_DEFEITO, CSV / 'turno_A' / ARQ: TURNO_A, CSV / 'turno_B' / ARQ: TURNO_B,
          CSV / 'varios_defeitos' / ARQ: TURNO_VARIOS}
A, B, V, SEM = {ARQ: TURNO_A}, {ARQ: TURNO_B}, {ARQ: TURNO_VARIOS}, {ARQ: None}
CASOS = {
    'Demonstracao_LetraNoMenu': [['a'], [1, 0]], 'Demonstracao_LetraNoMenu_pronta': [['a', 1, 0]], 'MENU_armadilha': [['a']],
    'PontoDePartida_Aula13': [[4, 0]], 'AT06_LinhaValida_solucao': [[4, 0], ([4, 0], A), ([4, 0], D)],
    'SA3_MonitorDeTurno_aula14': [[4, 0], ([4, 0], A), ([4, 0], B), ([4, 0], SEM), ['a', 4, 0], c12.P07 + [2, 3, 4, 7, 0], [4, 4, 0]],
    'AT05_parteB': [[4, 0], ['a', 0]], 'AT05_parteC': [[4, 0], ([4, 0], A)], 'AT04_solucao_sem_defeito': [([], {'tempos.csv': TEMPOS.replace('queimou', '12.9')})],
}
VARIANTES = {   # nome: (código, arquivos)
    'Repetido': (REPETIDO, {}), 'MENU_armadilha': (MENU_ARMADILHA, {}),
    'AT01_parteA': (AT01_A, {}), 'AT01_parteB': (AT01_B, {}), 'AT01_parteC': (AT01_C, {}),
    'AT03_passo2': (PLACAR_P2, {}), 'AT03_passo3': (PLACAR_P3, {}), 'AT03_passo4': (PLACAR_P4, {}), 'AT03_nova_regra': (PLACAR_NOVA_REGRA, {}),
    'AT04_passo2': (TEMPOS_P2, T), 'AT04_solucao_sem_defeito': (TEMPOS_PRONTO, T),
    'AT05_parteB': (PARTE_B, D), 'AT05_parteC': (PARTE_C, D), 'MT_verifica': (MT_VERIFICA, {}),
    'MT_media_que_mente': (troca(PASSOS, ('    return soma / validos;', '    return soma / dias;')), P), 'MT_convert_com_texto': (c13.PASSOS, P),
}
for _c in CAIXAS:
    VARIANTES[f'AT02_caixa_{_c}'] = (caixa_testada(_c), {})
for _n, (_c, _a, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = (_c, _a), _v

MSG_COMMIT = 'Etapa 3: relatório do turno e linha com defeito'
SOLUCAO = c9.SOLUCAO


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in SOLTOS.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
        print('arquivo:', f.relative_to(AULA))


def um_programa(item):
    nome, (codigo, arquivos) = item
    destino = BUILD / 'programas' / nome
    c13.escrever(destino, codigo, arquivos, False)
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
        for f in saida.glob('*.txt'):    # o que a execução anterior gravou
            f.unlink()
        r = subprocess.run([str(saida / f'{nome}.exe')], input=''.join(f'{v}\n' for v in entradas).encode('ascii'), cwd=saida,
                           capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW)
        erro = [l.replace(str(saida), '...') for l in r.stderr.decode(pagina).strip().splitlines()]
        res['execucoes'].append({'caso': (' | '.join(map(str, entradas)) or 'nada digitado') + (' [' + ', '.join(f'{a} {"ausente" if t is None else "trocado"}' for a, t in trocados.items()) + ']' if trocados else ''),
                                 'entradas': entradas, 'codigo_saida': r.returncode,
                                 'tela': c10.tela(r.stdout.decode(pagina).replace('\r\n', '\n'), perguntas, entradas),
                                 'gravados': {f.name: f.read_text(encoding='utf-8') for f in sorted(saida.glob('*.txt'))},
                                 'erro': erro[:2], 'linha_do_erro': next((l.split('Program.cs:')[1] for l in reversed(erro) if 'Program.cs:' in l), '')})
    return nome, res


def roteiro_aula14():
    """O repositório das Aulas 9 a 13 (5 commits) recebe o código de hoje e o arquivo com defeito: o sexto commit."""
    sol = BUILD / 'LOG' / SOLUCAO
    proj = sol / SOLUCAO
    proj.mkdir(parents=True)
    (sol / f'{SOLUCAO}.slnx').write_text(
        f'<Solution>\n  <Project Path="{SOLUCAO}/{SOLUCAO}.csproj" />\n</Solution>\n', encoding='utf-8')
    antes = c9.RoteiroFixo('Aulas 9 a 13', sol)
    antes.git('init')
    antes.dotnet('new', 'gitignore')
    antes.git('config', 'user.name', 'Ana Souza')
    antes.git('config', 'user.email', 'ana.souza@example.com')
    for codigo, msg in ((c9.MENU_COM_NOME, c9.MSG_COMMIT), (c10.ETAPA1_COM_NOME, c10.MSG_COMMIT), (c11.AULA11_COM_NOME, c11.MSG_COMMIT),
                        (c12.ETAPA2_COM_NOME, c12.MSG_COMMIT), (c13.MONITOR_COM_NOME, c13.MSG_COMMIT)):
        (proj / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        com_arquivo = msg == c13.MSG_COMMIT
        (proj / f'{SOLUCAO}.csproj').write_text(c13.csproj([ARQ] if com_arquivo else ()), encoding='utf-8')
        if com_arquivo:
            (proj / ARQ).write_text(TURNO_A, encoding='utf-8')
        antes.git('add', '.')
        antes.git('commit', '-m', msg)
    (proj / 'Program.cs').write_text(MONITOR_COM_NOME, encoding='utf-8-sig')
    (proj / ARQ).write_text(TURNO_DEFEITO, encoding='utf-8')
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj
    saida = proj / 'bin' / 'Debug' / 'net10.0'
    subprocess.run([str(saida / f'{SOLUCAO}.exe')], input=b'4\n0\n', cwd=saida, check=True, capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    assert (saida / REL).exists()    # o relatório nasceu dentro de bin, que o .gitignore deixa de fora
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
    partes = [f'{e["caso"]} -> {final(e["tela"])[:70]}' + (f' {list(e["gravados"])}' if e['gravados'] else '') +
              (f' (código {e["codigo_saida"]}: {e["erro"][:1]} {e["linha_do_erro"]})' if e['codigo_saida'] else '') for e in r['execucoes']]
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
        if BUILD.exists():
            c5._apagar(BUILD)
        BUILD.mkdir(parents=True)
        dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(9) as ex:   # 8 programas por vez e o roteiro do Git ao lado
        rot = None if nomes else ex.submit(roteiro_aula14)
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
