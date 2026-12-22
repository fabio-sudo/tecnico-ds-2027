# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 4 de LOG (entrega da SA1): exemplos resolvidos, arquivo inicial da AT04, ponto de
partida da prova, soluções e a recuperação paralela. Recorte definido pelo docente em 18/12/2026: ensino com exemplo e
depois a prova; o programa lê os números do teclado (Convert.ToInt32(Console.ReadLine())), só inteiros, sem validação.
Projetos console .NET 10 (LTS).

Uso: python codigo_a004.py           gera os arquivos
     python codigo_a004.py testar    copia para build/a004, compila, executa os casos e grava build/a004/execucoes.json
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_004'
ALUNO = AULA / 'Codigo_Fonte'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a004'

CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>
"""

BOAS_VINDAS = """Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================");
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
"""

PROGRAMAS = {
    # ---------------------------------------------------------------- material do aluno
    ALUNO / 'Exemplo_FichaPersonagem': """// Exemplo resolvido: a ficha do personagem no jogo
// Uma variável guarda um valor com um nome. O tipo diz que valor ela pode guardar.
const int VidasIniciais = 3;      // constante: não muda durante o programa

string personagem = "Raio";       // string: texto
int vidas = VidasIniciais;        // int: número inteiro
int moedas = 0;
double tempo = 0.0;               // double: número com casas decimais

Console.WriteLine($"Personagem: {personagem}");
Console.WriteLine($"Começo da fase: {vidas} vidas e {moedas} moedas");

// A atribuição (=) guarda um novo valor na variável
moedas = moedas + 10;             // pegou 10 moedas
vidas = vidas - 1;                // bateu no obstáculo
tempo = 42.5;                     // segundos desde o começo da fase

Console.WriteLine($"Depois do obstáculo: {vidas} vidas e {moedas} moedas");
Console.WriteLine($"Tempo: {tempo} segundos");
""",
    ALUNO / 'Exemplo_MediaBasquete': """// Exemplo resolvido: a média de pontos no basquete
int jogo1 = 20;
int jogo2 = 25;
int jogo3 = 16;
int total = jogo1 + jogo2 + jogo3;

// Cuidado: int dividido por int corta as casas decimais
int mediaCortada = total / 3;

// Com 3.0 na conta, o resultado tem casas decimais
double media = total / 3.0;

Console.WriteLine($"Total de pontos: {total}");
Console.WriteLine($"Média com int / int: {mediaCortada}");
Console.WriteLine($"Média com 3.0: {media:F1}");
""",
    ALUNO / 'Exemplo_TreinoCorrida': """// Exemplo resolvido: o treino de corrida na pista
// O programa lê os números digitados, faz as contas e mostra o resultado.
const int MetrosPorVolta = 400;

// Entrada
Console.Write("Voltas na pista: ");
int voltas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de treino: ");
int minutos = Convert.ToInt32(Console.ReadLine());

// Processamento
int metros = voltas * MetrosPorVolta;
double quilometros = metros / 1000.0;
double horas = minutos / 60.0;
double velocidade = quilometros / horas;

// Saída
Console.WriteLine($"Distância: {metros} metros ({quilometros:F1} km)");
Console.WriteLine($"Velocidade média: {velocidade:F1} km/h");
""",
    ALUNO / 'AT04_CampanhaComErros': """// AT04 - Caça aos erros de cálculo
// Este programa compila, mas mostra resultados errados.
// Teste com os casos da tabela, encontre os 2 erros e corrija.
const int PontosPorVitoria = 3;

Console.Write("Vitórias: ");
int vitorias = Convert.ToInt32(Console.ReadLine());
Console.Write("Empates: ");
int empates = Convert.ToInt32(Console.ReadLine());
Console.Write("Derrotas: ");
int derrotas = Convert.ToInt32(Console.ReadLine());

int jogos = vitorias + empates + derrotas;
int pontos = vitorias + empates * PontosPorVitoria;
double aproveitamento = pontos / (jogos * PontosPorVitoria) * 100;

Console.WriteLine($"Jogos: {jogos}");
Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
""",
    # ---------------------------------------------------------------- soluções (só docente)
    GAB / 'AT02_Aproveitamento': """// AT02 - Aproveitamento nos chutes ao gol (futsal)
int chutes = 12;
int gols = 3;
double aproveitamento = gols * 100.0 / chutes;

Console.WriteLine($"Chutes: {chutes}");
Console.WriteLine($"Gols: {gols}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
""",
    GAB / 'AT03_PontuacaoCorrida': """// AT03 - Pontuação na corrida do videogame
const int PontosPorVolta = 100;

Console.Write("Voltas completadas: ");
int voltas = Convert.ToInt32(Console.ReadLine());
Console.Write("Moedas coletadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Voltas sem batida: ");
int voltasSemBatida = Convert.ToInt32(Console.ReadLine());

int pontos = voltas * PontosPorVolta + moedas;
double percentualSemBatida = voltasSemBatida * 100.0 / voltas;

Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Voltas sem batida: {percentualSemBatida:F1} %");
""",
    GAB / 'AT04_Campanha_corrigido': """// AT04 - Caça aos erros de cálculo (corrigido)
const int PontosPorVitoria = 3;

Console.Write("Vitórias: ");
int vitorias = Convert.ToInt32(Console.ReadLine());
Console.Write("Empates: ");
int empates = Convert.ToInt32(Console.ReadLine());
Console.Write("Derrotas: ");
int derrotas = Convert.ToInt32(Console.ReadLine());

int jogos = vitorias + empates + derrotas;
int pontos = vitorias * PontosPorVitoria + empates;                      // erro 1: a vitória vale 3, o empate vale 1
double aproveitamento = pontos * 100.0 / (jogos * PontosPorVitoria);     // erro 2: int / int cortava para 0

Console.WriteLine($"Jogos: {jogos}");
Console.WriteLine($"Pontos: {pontos}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
""",
    GAB / 'SA1_FechamentoTurno': """// Fechamento do turno - versão 2 (Aula 4, entrega da SA1)
// Metalúrgica Horizonte (empresa fictícia)
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 120;       // peças boas por hora

""" + BOAS_VINDAS + """Console.WriteLine();

// Entrada: os números da ficha do turno
Console.Write("Peças produzidas: ");
int pecasProduzidas = Convert.ToInt32(Console.ReadLine());
Console.Write("Peças refugadas: ");
int pecasRefugadas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de parada: ");
int minutosParada = Convert.ToInt32(Console.ReadLine());

// Processamento: os quatro indicadores
int pecasBoas = pecasProduzidas - pecasRefugadas;
double percentualRefugo = pecasRefugadas * 100.0 / pecasProduzidas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double producaoPorHora = pecasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = pecasBoas * 100.0 / metaDoTurno;

// Saída
Console.WriteLine();
Console.WriteLine("RESULTADO DO TURNO");
Console.WriteLine($"Peças boas: {pecasBoas}");
Console.WriteLine($"Percentual de refugo: {percentualRefugo:F1} %");
Console.WriteLine($"Produção por hora efetiva: {producaoPorHora:F1} peças/h");
Console.WriteLine($"Atingimento da meta: {percentualMeta:F1} %");
""",
    GAB / 'Recuperacao_Embalagem': """// Recuperação da SA1 - Fechamento do turno do setor de embalagem
// Metalúrgica Horizonte (empresa fictícia)
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 200;       // caixas boas por hora

Console.WriteLine("FECHAMENTO DO TURNO - SETOR DE EMBALAGEM");
Console.WriteLine();

Console.Write("Caixas montadas: ");
int caixasMontadas = Convert.ToInt32(Console.ReadLine());
Console.Write("Caixas com defeito: ");
int caixasDefeito = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de parada: ");
int minutosParada = Convert.ToInt32(Console.ReadLine());

int caixasBoas = caixasMontadas - caixasDefeito;
double percentualDefeito = caixasDefeito * 100.0 / caixasMontadas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double caixasPorHora = caixasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = caixasBoas * 100.0 / metaDoTurno;

Console.WriteLine();
Console.WriteLine($"Caixas boas: {caixasBoas}");
Console.WriteLine($"Percentual de defeito: {percentualDefeito:F1} %");
Console.WriteLine($"Caixas por hora efetiva: {caixasPorHora:F1} caixas/h");
Console.WriteLine($"Atingimento da meta: {percentualMeta:F1} %");
""",
}

# Ponto de partida da prova (para quem perdeu o projeto AT05 da Aula 3): só a tela de boas-vindas e o plano.
PONTO_DE_PARTIDA = """// Fechamento do turno - versão 2 (Aula 4)
// Metalúrgica Horizonte (empresa fictícia)
// Copie estas linhas para o Program.cs do projeto SA1_FechamentoTurno.
""" + BOAS_VINDAS + """
// Plano (pseudocódigo da Aula 2):
// leia pecas_produzidas
// leia pecas_refugadas
// pecas_boas <- pecas_produzidas - pecas_refugadas
// percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
// escreva pecas_boas
// escreva percentual_refugo
"""

# Casos executados no teste: projeto -> [(nome do caso, entradas)]. Sem entradas: o programa não lê nada.
CASOS = {
    'Exemplo_FichaPersonagem': [('Execução', [])],
    'Exemplo_MediaBasquete': [('Execução', [])],
    'Exemplo_TreinoCorrida': [('Caso do exemplo', [10, 20]), ('Outro treino', [12, 30])],
    'AT02_Aproveitamento': [('Execução', [])],
    'AT03_PontuacaoCorrida': [('Caso A', [5, 37, 4]), ('Caso B', [3, 15, 2])],
    'AT04_CampanhaComErros': [('Caso A', [5, 2, 3]), ('Caso B', [10, 0, 0]), ('Caso C', [0, 3, 1])],
    'AT04_Campanha_corrigido': [('Caso A', [5, 2, 3]), ('Caso B', [10, 0, 0]), ('Caso C', [0, 3, 1])],
    'SA1_FechamentoTurno': [('Caso 1 - Turno A', [900, 27, 45]), ('Caso 2 - Turno B', [1000, 50, 0]),
                            ('Caso 3 - Turno C', [410, 41, 240]), ('AT06 - parada total', [900, 27, 480])],
    'Recuperacao_Embalagem': [('Caso 1', [1500, 30, 60]), ('Caso 2', [1800, 90, 0]), ('Caso 3', [600, 48, 180])],
}


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))
    (ALUNO / 'SA1_ponto_de_partida.txt').write_text(PONTO_DE_PARTIDA, encoding='utf-8-sig')
    print('arquivo:', (ALUNO / 'SA1_ponto_de_partida.txt').relative_to(AULA))


def tela(saida: str, codigo: str, entradas: list) -> str:
    """Monta a tela do console como o aluno a vê: cada número digitado aparece depois do texto do Console.Write,
    seguido da quebra de linha do Enter. Os textos dos Console.Write são lidos do código, na ordem."""
    prompts = [linha.split('Console.Write("', 1)[1].rsplit('");', 1)[0]
               for linha in codigo.splitlines() if linha.strip().startswith('Console.Write("')]
    assert len(prompts) == len(entradas), (prompts, entradas)
    pos, partes = 0, []
    for p, valor in zip(prompts, entradas):
        i = saida.index(p, pos) + len(p)
        partes.append(saida[pos:i] + f'{valor}\n')
        pos = i
    return ''.join(partes) + saida[pos:]


def testar():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    resultado = {}
    for pasta, codigo in PROGRAMAS.items():
        destino = BUILD / pasta.name
        shutil.copytree(pasta, destino)
        b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino,
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
        avisos = [l for l in b.stdout.splitlines() if ': warning ' in l or ': error ' in l]
        execucoes = []
        for nome, entradas in CASOS[pasta.name]:
            r = subprocess.run(['dotnet', 'run', '--no-build'], cwd=destino, input=''.join(f'{v}\n' for v in entradas),
                               capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
            execucoes.append({'caso': nome, 'entradas': entradas, 'codigo_saida': r.returncode,
                              'tela': tela(r.stdout, codigo, entradas)})
        resultado[pasta.name] = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': execucoes}
        print(f'{pasta.name}: build {"ok" if b.returncode == 0 else "FALHOU"}, {len(avisos)} avisos/erros')
        for e in execucoes:
            print(f'  -- {e["caso"]} (saída {e["codigo_saida"]})')
            print('     ' + e['tela'].rstrip().replace('\n', '\n     '))
    (BUILD / 'execucoes.json').write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    gerar()
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar()
