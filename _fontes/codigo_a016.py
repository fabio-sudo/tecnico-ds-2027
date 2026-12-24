# -*- coding: utf-8 -*-
"""Gera os projetos C#, os arquivos CSV e os README da Aula 16 de LOG (entrega e apresentação do Monitor) e testa tudo.

Formato (docente, 23/12/2026: "pode continuar sem precisar da minha aprovação [...] com os exemplos como esta montado"):
o jogo da rubrica com quatro códigos que mostram a mesma tela, o roteiro de 5 minutos, a banca de quatro pessoas, cada uma
com um turno diferente, e a prova prática com um turno novo. Quem não atende algum critério recupera com a estufa de pintura.

O Git é testado com uma pasta do computador no lugar do GitHub, como na Aula 15.

Uso: python codigo_a016.py                    gera os arquivos
     python codigo_a016.py testar NOME...     refaz só os programas indicados
     python codigo_a016.py testar             compila e executa tudo em build/a016, refaz o roteiro do Git e o conferidor
"""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a010 as c10
import codigo_a014 as c14
import codigo_a015 as c15
from codigo_a008 import troca
from codigo_a013 import ARQ, CAB_TURNO, PRENSAS, por_hora
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_016'
ALUNO = AULA / 'Codigo_Fonte'
AVAL = AULA / 'Avaliacao'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a016'
SOLUCAO = c15.SOLUCAO

# ---------------------------------------------------------------- os turnos (dados fictícios): prensas x 4 horas
VIB = [[3.1, 3.0, 3.2, 3.0], [5.2, 5.6, 5.9, 5.5], [4.8, 5.0, 5.1, 4.7]]


def turno(p03, p07, p09):
    """Um arquivo do coletor. Texto no lugar do número é o defeito da linha."""
    temps = [[t if isinstance(t, str) else f'{t:.1f}' for t in p] for p in (p03, p07, p09)]
    return por_hora(CAB_TURNO, PRENSAS, temps, [[f'{v:.1f}' for v in p] for p in VIB])


TURNOS = {
    'banca_1': turno([62.0, 63.5, 64.0, 62.5], [71.0, 74.5, 78.0, 76.5], [64.5, 66.0, 67.5, 66.0]),        # P-07 quente o turno todo
    'banca_2': turno([60.5, 62.0, 86.0, 61.5], [66.0, 67.0, 68.5, 66.5], [64.0, 65.5, 67.0, 65.5]),        # um pico só, na P-03
    'banca_3': turno([62.0, 64.0, 73.0, 63.0], [67.0, 68.5, 79.5, 69.0], [65.0, 66.5, 76.5, 68.0]),        # as três na hora 3
    'banca_4': turno([61.0, 62.5, 62.0, 62.5], [66.0, 'SEM SINAL', 67.0, 68.0], [66.5, 69.0, 71.5, 75.0]),  # a P-09 sobe; falha do coletor
}
PROVA = {
    'turno_X': turno([68.0, 70.0, 'ERRO', 66.0], [69.5, 72.0, 75.5, 77.0], [64.0, 65.0, 68.5, 70.5]),
    'turno_Y': turno([64.5, 66.0, 67.0, 70.5], [66.0, 70.0, 68.0, 'SEM SINAL'], [71.0, 72.5, 74.0, 78.5]),
    'conferencia': turno([70.0, 61.0, 63.0, 62.0], ['ERRO', 71.5, 73.0, 74.5], [65.0, 66.5, 69.5, '']),
}

# ---------------------------------------------------------------- AT01 — quatro códigos, a mesma tela
TITULO = 'Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");\n'
CARTA_LIMPA = """// Média de pontos no basquete

const int MetaDePontos = 15;
const int Partidas = 3;

string[] nomes = { "Ana", "Bia", "Leo" };
int[,] pontos = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };

Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    double media = CalcularMedia(pontos, jogador);
    string situacao = DizerSituacao(media);
    Console.WriteLine($"{nomes[jogador]}: média {media:F1} - {situacao}");
}

double CalcularMedia(int[,] tabela, int jogador)
{
    double soma = 0;

    for (int partida = 0; partida < Partidas; partida++)
    {
        soma = soma + tabela[jogador, partida];
    }

    return soma / Partidas;
}

string DizerSituacao(double media)
{
    string situacao = "abaixo da meta";

    if (media >= MetaDePontos)
    {
        situacao = "na meta";
    }

    return situacao;
}
"""
CARTA_DESLIZES = troca(CARTA_LIMPA, ('const int Partidas = 3;\n', ''),
                       ('    double media = CalcularMedia(pontos, jogador);\n    string situacao = DizerSituacao(media);\n    Console.WriteLine($"{nomes[jogador]}: média {media:F1} - {situacao}");',
                        '    double x = CalcularMedia(pontos, jogador);\n    string situacao = DizerSituacao(x);\n    Console.WriteLine($"{nomes[jogador]}: média {x:F1} - {situacao}");'),
                       ('partida < Partidas', 'partida < 3'), ('soma / Partidas', 'soma / 3'))


def _bloco(i, media, nome, meta, p='pontos'):
    return f"""double {media} = ({p}[{i}, 0] + {p}[{i}, 1] + {p}[{i}, 2]) / 3.0;

if ({media} >= {meta})
{{
    Console.WriteLine($"{nome}: média {{{media}:F1}} - na meta");
}}
else
{{
    Console.WriteLine($"{nome}: média {{{media}:F1}} - abaixo da meta");
}}
"""


_blocos = '\n'.join(_bloco(i, f'mediaDe{n}', n, 'MetaDePontos').replace('3.0', 'Partidas') for i, n in enumerate(('Ana', 'Bia', 'Leo')))
CARTA_REPETE = """// Média de pontos no basquete

const int MetaDePontos = 15;
const double Partidas = 3;

int[,] pontos = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };

Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

""" + _blocos
CARTA_SUJA = """int[,] p = { { 12, 18, 21 }, { 9, 14, 10 }, { 20, 15, 19 } };
Console.WriteLine("MÉDIA DE PONTOS NO BASQUETE");

""" + '\n'.join(_bloco(i, v, n, 15, 'p') for i, (v, n) in enumerate((('a', 'Ana'), ('a2', 'Bia'), ('aux', 'Leo'))))
CARTAS = {'A': (CARTA_REPETE, 2), 'B': (CARTA_LIMPA, 4), 'C': (CARTA_SUJA, 1), 'D': (CARTA_DESLIZES, 3)}   # letra: (código, nível)

# ---------------------------------------------------------------- AT06 — quem é o cestinha?
_LACO = CARTA_LIMPA[CARTA_LIMPA.index('for (int jogador'):CARTA_LIMPA.index('double CalcularMedia')]
CESTINHA_INICIO = troca(CARTA_LIMPA, ('// Média de pontos no basquete\n', '// AT06 - Quem é o cestinha?\n'),
                        (_LACO, _LACO + '// Aqui: chame o seu método e mostre o nome do cestinha.\n\n'),
                        ('    return situacao;\n}\n', '    return situacao;\n}\n\n// Aqui: escreva o método AcharCestinha. Ele recebe a tabela e devolve o número (int) de quem tem a maior média.\n'))
CESTINHA = troca(CESTINHA_INICIO, ('// Aqui: chame o seu método e mostre o nome do cestinha.\n', 'int cestinha = AcharCestinha(pontos);\nConsole.WriteLine($"Cestinha: {nomes[cestinha]}");\n'),
                 ('// Aqui: escreva o método AcharCestinha. Ele recebe a tabela e devolve o número (int) de quem tem a maior média.\n', """int AcharCestinha(int[,] tabela)
{
    int melhor = 0;   // até aparecer outro, o melhor é o primeiro

    for (int jogador = 1; jogador < nomes.Length; jogador++)
    {
        if (CalcularMedia(tabela, jogador) > CalcularMedia(tabela, melhor))
        {
            melhor = jogador;
        }
    }

    return melhor;
}
"""))

# ---------------------------------------------------------------- a entrega da SA3 (gabarito) e o README do exemplo de apresentação
MONITOR = troca(c15.MONITOR_COM_NOME, ('// Autora: Ana Souza\n', '// Autora: Ana Souza. Entrega da SA3 (Aula 16)\n'))
README_PASSOS = """# Relatório dos passos

Mostra ao professor de Educação Física quem está perto da meta de 8.000 passos por dia.

## O que ele faz

- Lê o arquivo do relógio (`passos.csv`), com 3 pessoas e 4 dias
- Mostra a média e os dias na meta de cada pessoa
- Avisa a linha com defeito e segue
- Grava o relatório em `relatorio_passos.txt`

## Como executar

1. Abra a pasta `Exemplo_Apresentacao_Passos` no Visual Studio
2. Execute com **Ctrl + F5**

## Exemplo

```text
{exemplo}
```

## Os dados

As pessoas e os passos são fictícios, criados para a aula.
"""

# ---------------------------------------------------------------- recuperação: a estufa de secagem da pintura
ARQ_ESTUFA, REL_ESTUFA = 'leituras_estufa.csv', 'relatorio_estufa.txt'
_CAB_E = """// Recuperação da SA3 - Monitor da Estufa (Metalúrgica Horizonte, empresa fictícia)
// {etapa}
"""
ETAPA1 = _CAB_E.format(etapa='Etapa 1: lê as temperaturas de uma zona e mostra o resumo') + """
const int TemperaturaMinima = 60;     // abaixo disso, a tinta não seca: é alerta de estufa fria
const int TemperaturaDoSensor = 120;  // o limite do sensor, em °C
const int MaximoDeLeituras = 6;

int quantidade = LerQuantidade();
double[] temperaturas = new double[quantidade];

for (int i = 0; i < temperaturas.Length; i++)
{
    temperaturas[i] = LerTemperatura(i + 1);
}

double soma = 0;                       // acumulador
double maxima = 0;                     // qualquer leitura ganha
double minima = TemperaturaDoSensor;   // qualquer leitura ganha
int frias = 0;                         // contador

for (int i = 0; i < temperaturas.Length; i++)
{
    soma = soma + temperaturas[i];

    if (temperaturas[i] > maxima)
    {
        maxima = temperaturas[i];
    }

    if (temperaturas[i] < minima)
    {
        minima = temperaturas[i];
    }

    if (temperaturas[i] < TemperaturaMinima)
    {
        frias = frias + 1;
    }
}

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {soma / quantidade:F1} °C");
Console.WriteLine($"Máxima: {maxima:F1} °C");
Console.WriteLine($"Mínima: {minima:F1} °C");
Console.WriteLine($"Leituras frias: {frias}");

int LerQuantidade()
{
    int lidas = 0;   // ainda não foi digitada

    while (lidas < 1 || lidas > MaximoDeLeituras)
    {
        Console.Write($"Quantas leituras, de 1 a {MaximoDeLeituras}? ");

        if (!int.TryParse(Console.ReadLine(), out lidas))
        {
            lidas = 0;   // letra não é quantidade
        }
    }

    return lidas;
}

double LerTemperatura(int numero)
{
    double temperatura = -1;   // ainda não foi feita

    while (temperatura < 0 || temperatura > TemperaturaDoSensor)
    {
        Console.Write($"Temperatura {numero}, de 0 a {TemperaturaDoSensor} °C: ");

        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura
        }
    }

    return temperatura;
}
"""
SUJO = """// Monitor da Estufa, versão antiga: funciona, mas ninguém entende

int n = 0;
while (n < 1 || n > 6)
{
    Console.Write("Quantas leituras, de 1 a 6? ");
    if (!int.TryParse(Console.ReadLine(), out n))
    {
        n = 0;
    }
}

double[] v = new double[n];
double x = 0;
int y = 0;
for (int i = 0; i < n; i++)
{
    double t = -1;
    while (t < 0 || t > 120)
    {
        Console.Write($"Temperatura {i + 1}, de 0 a 120 °C: ");
        if (!double.TryParse(Console.ReadLine(), out t))
        {
            t = -1;
        }
    }
    v[i] = t;
    x = x + t;
    if (t < 60)
    {
        y = y + 1;
    }
}

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {x / n:F1} °C");
if (x / n < 60)
{
    Console.WriteLine("A estufa está fria.");
}
Console.WriteLine($"Leituras frias: {y}");
"""
SUJO_LIMPO = """// Monitor da Estufa

const int TemperaturaMinima = 60;     // abaixo disso, a tinta não seca
const int TemperaturaDoSensor = 120;
const int MaximoDeLeituras = 6;

int quantidade = LerQuantidade();
double soma = 0;   // acumulador
int frias = 0;     // contador

for (int leitura = 1; leitura <= quantidade; leitura++)
{
    double temperatura = LerTemperatura(leitura);
    soma = soma + temperatura;

    if (temperatura < TemperaturaMinima)
    {
        frias = frias + 1;
    }
}

double media = soma / quantidade;

Console.WriteLine("RESUMO DA ESTUFA");
Console.WriteLine($"Média: {media:F1} °C");

if (media < TemperaturaMinima)
{
    Console.WriteLine("A estufa está fria.");
}

Console.WriteLine($"Leituras frias: {frias}");
""" + ETAPA1[ETAPA1.index('\nint LerQuantidade()'):]
_TABELA = """string[] relatorio = new string[quantasZonas + 4];   // título, cabeçalho, zonas, frias e ignoradas
relatorio[0] = "TABELA DA ESTUFA - temperatura em °C";
relatorio[1] = "         Hora 1  Hora 2  Hora 3  Hora 4  Hora 5   Média  Frias";

for (int zona = 0; zona < quantasZonas; zona++)
{
    string linha = $"{zonas[zona]}     ";   // acumulador de texto

    for (int hora = 0; hora < horas; hora++)
    {
        linha = linha + $"{tabela[zona, hora],8:F1}";
    }

    double media = CalcularMedia(tabela, zona);
    int frias = ContarFrias(tabela, zona);
    relatorio[zona + 2] = linha + $"{media,8:F1}{frias,7}";
}

int totalDeFrias = 0;
string linhaDasFrias = "Frias  ";   // acumulador de texto

for (int hora = 0; hora < horas; hora++)
{
    int friasDaHora = 0;   // contador: começa de novo a cada hora

    for (int zona = 0; zona < quantasZonas; zona++)
    {
        if (tabela[zona, hora] > 0 && tabela[zona, hora] < TemperaturaMinima)
        {
            friasDaHora = friasDaHora + 1;
        }
    }

    linhaDasFrias = linhaDasFrias + $"{friasDaHora,8}";
    totalDeFrias = totalDeFrias + friasDaHora;
}

relatorio[quantasZonas + 2] = linhaDasFrias + $"   Total: {totalDeFrias}";
relatorio[quantasZonas + 3] = $"Linhas ignoradas: {ignoradas}. O 0,0 quer dizer sem leitura.";
"""
_METODOS_E = """
// ---------- Métodos ----------

double CalcularMedia(double[,] tabela, int zona)
{
    double soma = 0;   // acumulador
    int validas = 0;   // contador: só as leituras que chegaram

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[zona, hora] > 0)   // 0 quer dizer sem leitura
        {
            soma = soma + tabela[zona, hora];
            validas = validas + 1;
        }
    }

    return soma / validas;
}

int ContarFrias(double[,] tabela, int zona)
{
    int frias = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[zona, hora] > 0 && tabela[zona, hora] < TemperaturaMinima)
        {
            frias = frias + 1;
        }
    }

    return frias;
}
"""
_MOSTRAR = """
void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
"""
ETAPA2 = _CAB_E.format(etapa='Etapa 2: a tabela das zonas, com médias e leituras frias') + """
const int TemperaturaMinima = 60;   // abaixo disso, a tinta não seca: é alerta de estufa fria

string[] zonas = { "Z1", "Z2" };
int quantasZonas = 2;
int horas = 5;
double[,] tabela = { { 58.0, 60.0, 64.5, 66.0, 65.0 }, { 55.5, 59.5, 62.0, 63.0, 61.0 } };

""" + troca(_TABELA, ('quantasZonas + 4];   // título, cabeçalho, zonas, frias e ignoradas', 'quantasZonas + 3];   // título, cabeçalho, zonas e frias'),
            ('relatorio[quantasZonas + 3] = $"Linhas ignoradas: {ignoradas}. O 0,0 quer dizer sem leitura.";\n', '')) + '\nMostrarLinhas(relatorio);\n' + _METODOS_E + _MOSTRAR
ETAPA3 = _CAB_E.format(etapa='Etapa 3: lê o arquivo do coletor da estufa e grava o relatório') + """
using System.Globalization;

const int TemperaturaMinima = 60;   // abaixo disso, a tinta não seca: é alerta de estufa fria

string[] zonas = { "Z1", "Z2" };
int quantasZonas = 2;
int horas = 5;
string arquivo = "leituras_estufa.csv";   // gravado pelo coletor

if (File.Exists(arquivo))
{
    double[,] tabela = LerTabela();
    string[] relatorio = MontarRelatorio(tabela);
    MostrarLinhas(relatorio);
    File.WriteAllLines("relatorio_estufa.txt", relatorio);
    Console.WriteLine("Relatório gravado em relatorio_estufa.txt.");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
}
"""
# A Etapa 3 usa só o que a turma viu: a leitura fica no bloco do if, como no Monitor de Turno, sem método que devolve matriz.
_LEITURA = """double[,] tabela = new double[quantasZonas, horas];   // vazia: os valores vêm do arquivo
int ignoradas = 0;   // contador: linhas com defeito
string[] linhas = File.ReadAllLines(arquivo);

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int hora = Convert.ToInt32(campos[1]);

    if (double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura))
    {
        for (int zona = 0; zona < quantasZonas; zona++)   // de qual zona é esta linha?
        {
            if (zonas[zona] == campos[0])
            {
                tabela[zona, hora - 1] = temperatura;
            }
        }
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
        ignoradas = ignoradas + 1;
    }
}

"""


def _dentro(texto):
    return ''.join(('    ' + l if l.strip() else l) for l in texto.splitlines(keepends=True))


ETAPA3 = ETAPA3[:ETAPA3.index('    double[,] tabela = LerTabela();')] + _dentro(_LEITURA + _TABELA) + """
    MostrarLinhas(relatorio);
    File.WriteAllLines("relatorio_estufa.txt", relatorio);
    Console.WriteLine("Relatório gravado em relatorio_estufa.txt.");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
}
""" + _METODOS_E + _MOSTRAR
CAB_ESTUFA = 'zona;hora;temperatura'
ESTUFA = por_hora(CAB_ESTUFA, ['Z1', 'Z2'], [['58.0', '60.0', '64.5', '66.0', '65.0'], ['55.5', '59.5', '62.0', '63.0', '61.0']])
ESTUFA_DEFEITO = troca(ESTUFA, ('Z2;3;62.0', 'Z2;3;FALHA'))

# ---------------------------------------------------------------- o que cada erro típico faz na bateria (Critérios, seção 2)
V, X = {}, {ARQ: PROVA['turno_X']}
OPCAO1 = [1, 'oito', 9, 4, '69,9', '70,0', 'quente', 151, '85,5', '60,6', 2, 3, 0]
BATERIA = [([4, 0], {ARQ: PROVA['conferencia']}), ([4, 0], {ARQ: None}), (['a', 0], {}), (OPCAO1, {})]
_LETRA = """        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura: pergunta de novo
        }
"""
_DEF = """                    Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
"""
ERROS = {
    'E1_maior_sem_igual': (('>= TemperaturaDeAlerta', '> TemperaturaDeAlerta'),),
    'E2_media_com_o_zero': (('    return soma / validas;', '    return soma / horas;'),),
    'E3_para_na_linha_com_defeito': (('double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura)', 'File.Exists(arquivo)'),
                                     ('                    for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?',
                                      '                    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);\n\n                    for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?')),
    'E4_sem_perguntar_pelo_arquivo': (('if (File.Exists(arquivo))', 'if (arquivo != "")'),),
    'E5_sem_a_regra_do_ponto': (('double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura)', 'double.TryParse(campos[2], out double temperatura)'),),
    'E6_nao_grava': (('            File.WriteAllLines(arquivoDoRelatorio, relatorio);\n', ''),),
    'E7_letra_no_menu_para': (("""    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }
""", '    opcao = Convert.ToInt32(Console.ReadLine());\n'),),
    'E8_letra_na_leitura_para': ((_LETRA, '        temperatura = Convert.ToDouble(Console.ReadLine());\n'),),
    'E9_recusa_com_e': (('temperatura < 0 || temperatura > TemperaturaMaxima', 'temperatura < 0 && temperatura > TemperaturaMaxima'),),
    'E10_minima_comeca_em_zero': (('double minima = TemperaturaMaxima;', 'double minima = 0;'),),
    'E11_nao_zera_a_hora': (('                int alertasDaHora = 0;   // contador: começa de novo a cada hora\n\n', ''),
                            ('            int totalDeAlertas = 0;\n', '            int totalDeAlertas = 0;\n            int alertasDaHora = 0;\n')),
    'E12_numero_da_linha': ((_DEF, _DEF.replace('{i + 1}', '{i}')),),
}


def com_erro(trocas):
    t = MONITOR
    for a, b in trocas:
        assert a in t, a
        t = t.replace(a, b)     # o limite do alerta aparece em mais de um lugar
    return t


# ---------------------------------------------------------------- o que é gerado e o que é testado
EXEMPLO = 'Exemplo_Apresentacao_Passos'
PROGRAMAS = {   # pasta: (código, arquivos dentro do projeto)
    ALUNO / EXEMPLO: (c14.EXEMPLO_RELATORIO if hasattr(c14, 'EXEMPLO_RELATORIO') else None, None),
    ALUNO / 'AT06_Cestinha': (CESTINHA_INICIO, V),
    AVAL / 'Recuperacao_SA3' / 'Estufa_CodigoSujo': (SUJO, V),
    AVAL / 'Recuperacao_SA3' / 'Estufa_PartidaDaEtapa3': (ETAPA2, V),
    GAB / 'SA3_MonitorDeTurno_entrega': (MONITOR, X),
    GAB / 'AT06_Cestinha_solucao': (CESTINHA, V),
    **{GAB / f'AT01_Carta_{c}': (t, V) for c, (t, _) in CARTAS.items()},
    GAB / 'Recuperacao_Estufa_Etapa1_solucao': (ETAPA1, V),
    GAB / 'Recuperacao_Estufa_Etapa3_solucao': (ETAPA3, {ARQ_ESTUFA: ESTUFA_DEFEITO}),
    GAB / 'Recuperacao_Estufa_CodigoLimpo_solucao': (SUJO_LIMPO, V),
}
_p = next(p for p in c14.PROGRAMAS if p.name == 'Exemplo_RelatorioDePassos')
PROGRAMAS[ALUNO / EXEMPLO] = c14.PROGRAMAS[_p]       # o mesmo programa da Aula 14, com README, para a apresentação do docente
SOLTOS = {**{ALUNO / 'Arquivos_CSV' / n / ARQ: t for n, t in TURNOS.items()}, **{AVAL / 'Arquivos_da_Prova' / n / ARQ: t for n, t in PROVA.items()},
          AVAL / 'Recuperacao_SA3' / 'Arquivos_CSV' / 'estufa' / ARQ_ESTUFA: ESTUFA, AVAL / 'Recuperacao_SA3' / 'Arquivos_CSV' / 'estufa_com_defeito' / ARQ_ESTUFA: ESTUFA_DEFEITO}
_R = [3, '58,0', '60,0', '64,5']
CASOS = {
    'AT06_Cestinha': [[]],
    'SA3_MonitorDeTurno_entrega': [*BATERIA, *[([4, 0], {ARQ: t}) for t in (*TURNOS.values(), PROVA['turno_X'], PROVA['turno_Y'])], ['b', 1, 'quatro', 4, '69,9', '70,0', 'erro', 151, '85,5', '60,6', 2, 0]],
    'Recuperacao_Estufa_Etapa1_solucao': [['a', 7, 3, '58,0', 'frio', 121, '60,0', '64,5'], [1, '59,9'], [2, 60, 120]],
    'Recuperacao_Estufa_Etapa3_solucao': [([], {}), ([], {ARQ_ESTUFA: ESTUFA}), ([], {ARQ_ESTUFA: None})],
    'Estufa_CodigoSujo': [['a', 7, *_R], [2, '55,0', '58,0']],
    'Recuperacao_Estufa_CodigoLimpo_solucao': [['a', 7, *_R], [2, '55,0', '58,0']],
    **{n: BATERIA for n in ERROS},
}
VARIANTES = {n: (com_erro(t), X) for n, t in ERROS.items()}
PERGUNTAS = ''.join(f'\n    Console.Write("{p}");' for p in ('Quantas leituras, de 1 a 6? ', 'Quantas leituras, de 1 a 8? '))
MSG_AJUSTE = 'Ajuste do README: o que são as linhas ignoradas'
MSG_ENTREGA = 'Versão entregue da SA3'


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c14.c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in SOLTOS.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
    if (BUILD / 'execucoes.json').exists():
        t = json.loads((BUILD / 'execucoes.json').read_text(encoding='utf-8'))['programas'][EXEMPLO]['execucoes'][0]['tela'].rstrip()
        (ALUNO / EXEMPLO / 'README.md').write_text(README_PASSOS.replace('{exemplo}', t), encoding='utf-8', newline='\n')


def roteiro_entrega():
    """O repositório da aluna fictícia no fim da Aula 15 recebe o ajuste e a entrega, com a "nuvem" simulada."""
    leia = c15.GAB.parent / 'README' / 'monitor-de-turno' / 'README.md'
    guardado, c15.BUILD, antes = c15.BUILD, BUILD, c15.readmes
    c15.readmes = lambda: {leia: leia.read_text(encoding='utf-8')}
    try:
        sol = c15.repositorio_aula14()
        remoto = c15.nuvem(c15.REPO)
        r = c15.RoteiroNuvem('AT05', sol)
        url = f'https://github.com/{c15.USUARIO}/{c15.REPO}.git'
        r.trocas = ((remoto.as_posix(), url), (str(remoto), url))
        c15.commits_da_etapa4(sol, r)
        r.git('remote', 'add', 'origin', remoto.as_posix())
        r.git('branch', '-M', 'main')
        r.git('push', '-u', 'origin', 'main')
    finally:
        c15.BUILD, c15.readmes = guardado, antes
    r.passos.clear()
    f = sol / 'README.md'
    f.write_text(troca(f.read_text(encoding='utf-8'), ('- Avisa a linha com defeito e segue\n', '- Avisa a linha com defeito, conta como ignorada e segue: ela não entra na média\n')), encoding='utf-8')
    r.git('add', '.')
    r.git('commit', '-m', MSG_AJUSTE)
    r.git('push')
    ajuste, r.passos = r.passos, []
    (sol / SOLUCAO / ARQ).write_text(PROVA['turno_X'], encoding='utf-8')
    (sol / SOLUCAO / 'Program.cs').write_text(MONITOR, encoding='utf-8-sig')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_ENTREGA)
    r.git('push')
    r.git('log', '--oneline')
    r.git('status')
    return {'ajuste': ajuste, 'entrega': r.passos}


def conferidor(sol):
    """O conferidor do docente no repositório da entrega e em cópias com erros."""
    ps1 = AVAL / 'Conferir_SA3.ps1'
    if not ps1.exists():
        return {}
    casos = {'certo': sol}
    for n in ERROS:
        p = BUILD / 'conferir' / n / SOLUCAO
        c14.c13.escrever(p, VARIANTES[n][0], X, False)
        casos[n] = p.parent

    def um(item):
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(ps1), '-Pasta', str(item[1])], capture_output=True, timeout=120, env=c5.ambiente_git())
        return item[0], r.stdout.decode('utf-8', 'replace').replace('\r\n', '\n')
    with ThreadPoolExecutor(4) as ex:
        return dict(ex.map(um, casos.items()))


def testar(nomes=()):
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    arq = BUILD / 'execucoes.json'
    t0 = time.time()
    c14.BUILD, c14.CASOS = BUILD, CASOS    # o mesmo testador das Aulas 14 e 15, com a pasta e os casos de hoje
    original = c10.tela
    c14.c10.tela = lambda saida, perguntas, entradas: original(saida, perguntas + PERGUNTAS, entradas)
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
    with ThreadPoolExecutor(8) as ex:
        for n, r in ex.map(c14.um_programa, [(n, codigos[n]) for n in (nomes or codigos)]):
            dados['programas'][n] = r
            print(c14.resumo(n, r)[:900])
    c14.c10.tela = original
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    if not nomes:
        dados['git'] = roteiro_entrega()
        dados['conferidor'] = conferidor(BUILD / 'LOG' / SOLUCAO)
        arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
        for titulo, passos in dados['git'].items():
            print('=====', titulo)
            for p in passos:
                print('>', p['comando'], f'[{p["codigo_saida"]}]')
                if p['saida']:
                    print('  ' + p['saida'].replace('\n', '\n  '))
    print(f'{len(nomes or codigos)} programas; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar(sys.argv[2:])
    gerar()
