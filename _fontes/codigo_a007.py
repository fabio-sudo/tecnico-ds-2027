# -*- coding: utf-8 -*-
"""Gera os projetos C# da Aula 7 de LOG (decisões encadeadas, teste de mesa e depuração) e testa as atividades.

Recorte definido pelo docente em 22/12/2026:
- a recusa de leituras inválidas usa a faixa fictícia do sensor (válido: temperatura de 0 a 150 °C e vibração de 0 a
  50 mm/s), apresentada como dado didático, não como norma técnica;
- o depurador é treinado primeiro num exemplo de videogame com defeito (as estrelas da fase, depuradas junto com o
  docente) e depois na versão antiga da P-07, que o aluno depura sozinho (defeito > no lugar de >=, LOG-SA2 §17);
- o teste de mesa é feito no papel, numa tabela pronta, com os valores-limite 70, 85, 7 e 11.

Projetos console .NET 10 (LTS), com leitura do teclado como nas Aulas 4 a 6.
Uso: python codigo_a007.py           gera os arquivos
     python codigo_a007.py testar    compila e executa os casos em build/a007; refaz o repositório da SA1 como ficou
                                     no fim da Aula 6 (5 commits) e repete nele o roteiro de Git da AT05; grava
                                     build/a007/execucoes.json
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import codigo_a005 as c5
import codigo_a006 as c6
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_007'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
FONTES = Path(__file__).resolve().parent
BUILD = FONTES / 'build' / 'a007'
CSPROJ = c5.CSPROJ

# ---------------------------------------------------------------- exemplos resolvidos (material do aluno)
BARRA = """// Exemplo resolvido: a barra de energia completa (decisão encadeada)
// Três situações, testadas em ordem: a mais grave primeiro (Aula 5).

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
"""

PARTIDA = """// Exemplo resolvido: o resultado da partida (campeonato de futsal da escola, fictício)
// Três caminhos: vitória, empate ou derrota. Só um deles acontece.

Console.Write("Gols do nosso time: ");
int golsTime = Convert.ToInt32(Console.ReadLine());
Console.Write("Gols do adversário: ");
int golsAdversario = Convert.ToInt32(Console.ReadLine());

if (golsTime > golsAdversario)
{
    Console.WriteLine("VITÓRIA: +3 pontos");
}
else if (golsTime == golsAdversario)
{
    Console.WriteLine("EMPATE: +1 ponto");
}
else
{
    Console.WriteLine("DERROTA: 0 pontos");
}
"""

# ---------------------------------------------------------------- AT02 — prática guiada: o nível do jogador
NIVEL_INICIO = """// AT02 - O nível do jogador (prática guiada)
// Regra do jogo (fictícia): 1000 XP ou mais = OURO; 500 ou mais = PRATA; 100 ou mais = BRONZE; menos de 100 = INICIANTE.

Console.Write("XP do jogador: ");
int xp = Convert.ToInt32(Console.ReadLine());

// Escreva a decisão aqui (passos 1 a 3 do caderno).
"""
MARCA_NIVEL = '// Escreva a decisão aqui (passos 1 a 3 do caderno).\n'
NIVEL_PASSO1 = NIVEL_INICIO.replace(MARCA_NIVEL, """if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
""")
NIVEL_PASSO2 = NIVEL_INICIO.replace(MARCA_NIVEL, """if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
""")
DECISAO_NIVEL = """if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else if (xp >= 100)
{
    Console.WriteLine("Nível: BRONZE");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
"""
NIVEL_SOLUCAO = NIVEL_INICIO.replace(MARCA_NIVEL, DECISAO_NIVEL)

# AT06 — complementar: a recusa no nível do jogador (a recusa vem primeiro, como na P-07)
NIVEL_RECUSA = NIVEL_INICIO.replace(MARCA_NIVEL, """if (xp < 0)
{
    Console.WriteLine("XP inválido: o XP não pode ser negativo.");
}
else if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else if (xp >= 100)
{
    Console.WriteLine("Nível: BRONZE");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
""").replace('// AT02 - O nível do jogador (prática guiada)', '// AT06 - O nível do jogador com recusa (complementar)')

# ---------------------------------------------------------------- AT03 e AT04 — treino: as estrelas da fase
ESTRELAS = """// Treino: as estrelas da fase (este programa tem um defeito!)
// Regra do jogo (fictícia): 900 pontos ou mais = 3 estrelas; 600 ou mais = 2; 300 ou mais = 1; menos de 300 = nenhuma.
// Os jogadores reclamam: quem faz 950 pontos ganha só 1 estrela.

Console.Write("Pontos da fase: ");
int pontos = Convert.ToInt32(Console.ReadLine());
int estrelas = 0;

if (pontos >= 300)
{
    estrelas = 1;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 900)
{
    estrelas = 3;
}

Console.WriteLine($"Estrelas: {estrelas}");
"""
ESTRELAS_CORRIGIDO = (ESTRELAS
                      .replace('// Treino: as estrelas da fase (este programa tem um defeito!)',
                               '// Treino: as estrelas da fase (corrigido)')
                      .replace('// Os jogadores reclamam: quem faz 950 pontos ganha só 1 estrela.',
                               '// Correção: a condição mais difícil de alcançar (900) vem primeiro.')
                      .replace("""if (pontos >= 300)
{
    estrelas = 1;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 900)
{
    estrelas = 3;
}""", """if (pontos >= 900)
{
    estrelas = 3;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 300)
{
    estrelas = 1;
}"""))

# ---------------------------------------------------------------- demonstração do docente (E2)
DEMO_INICIO = """// Demonstração do docente (E2): a barra de energia completa
// Ponto de partida: a barra da Aula 6 (PERIGO ou OK). A terceira situação, FIM DE JOGO, é escrita ao vivo.

Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
"""
# 1ª tentativa ao vivo: o FIM DE JOGO entra depois do PERIGO (ordem errada; o compilador não avisa)
DEMO_ORDEM_ERRADA = DEMO_INICIO.replace("""else
{
    Console.WriteLine("Barra: OK (verde)");
}""", """else if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}""")

# ---------------------------------------------------------------- SA2 — prensa P-07
SA2_CABECALHO_TELA = """
Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Alerta de condição - Prensa P-07");
Console.WriteLine("==============================================");

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());
"""
SA2_AULA6 = c6.SA2_SOLUCAO   # o programa do aluno no fim da Aula 6 (commit 5)
assert SA2_AULA6.endswith(SA2_CABECALHO_TELA.split('\n', 1)[1] + """
if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else
{
    Console.WriteLine("Faixa: NÃO CRÍTICO");
}
""")

TRES_FAIXAS = """
if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (temperatura >= 70 || vibracao >= 7)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
"""
SA2_TRES_FAIXAS = ("""// SA2 - Alerta de condição da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Aula 7: classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL.
// Limites didáticos (LOG-SA2): CRÍTICO quando a temperatura >= 85 °C ou a vibração >= 11 mm/s;
// ATENÇÃO quando a temperatura >= 70 °C ou a vibração >= 7 mm/s.
""" + SA2_CABECALHO_TELA + TRES_FAIXAS)
RECUSA = """
if (temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (temperatura >= 85 || vibracao >= 11)
"""
SA2_SOLUCAO = (SA2_TRES_FAIXAS
               .replace('// Aula 7: classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL.\n',
                        '// Aula 7: recusa a leitura fora da faixa do sensor e classifica em CRÍTICO, ATENÇÃO ou NORMAL.\n'
                        '// Faixa do sensor (ficha didática, fictícia): temperatura de 0 a 150 °C; vibração de 0 a 50 mm/s.\n')
               .replace('\nif (temperatura >= 85 || vibracao >= 11)\n', RECUSA))
# Versões erradas, só para os testes e para os erros comuns do material
SA2_ATENCAO_PRIMEIRO = SA2_TRES_FAIXAS.replace(TRES_FAIXAS, """
if (temperatura >= 70 || vibracao >= 7)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
""")
SA2_RECUSA_NO_FIM = SA2_TRES_FAIXAS.replace("""else
{
    Console.WriteLine("Faixa: NORMAL");
}""", """else if (temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}""")

VERSAO_ANTIGA = """// SA2 - Versão antiga do alerta da prensa P-07 (Metalúrgica Horizonte, empresa fictícia)
// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador (AT05, Parte D). Cada condição está guardada numa variável bool.

Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
Console.Write("Vibração (mm/s): ");
double vibracao = Convert.ToDouble(Console.ReadLine());

bool temperaturaCritica = temperatura >= 85;
bool vibracaoCritica = vibracao > 11;
bool temperaturaAtencao = temperatura >= 70;
bool vibracaoAtencao = vibracao >= 7;

if (temperaturaCritica || vibracaoCritica)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (temperaturaAtencao || vibracaoAtencao)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
"""
VERSAO_ANTIGA_CORRIGIDA = (VERSAO_ANTIGA
                           .replace('// SA2 - Versão antiga do alerta da prensa P-07',
                                    '// SA2 - Versão antiga do alerta da prensa P-07, corrigida')
                           .replace("""// Recebida da equipe anterior. Classifica em CRÍTICO, ATENÇÃO e NORMAL, mas alguma leitura sai na faixa errada.
// Encontre o defeito com o depurador (AT05, Parte D). Cada condição está guardada numa variável bool.
""", """// Defeito (linha 11): vibracao > 11 deixava de fora o limite 11 mm/s. A regra é "maior ou igual": vibracao >= 11.
""")
                           .replace('bool vibracaoCritica = vibracao > 11;', 'bool vibracaoCritica = vibracao >= 11;'))
assert VERSAO_ANTIGA.splitlines()[10] == 'bool vibracaoCritica = vibracao > 11;'   # linha 11 no Visual Studio

PROGRAMAS = {
    ALUNO / 'Exemplo_BarraCompleta': BARRA,
    ALUNO / 'Exemplo_ResultadoDaPartida': PARTIDA,
    ALUNO / 'AT02_NivelDoJogador': NIVEL_INICIO,
    ALUNO / 'Treino_EstrelasDaFase': ESTRELAS,
    ALUNO / 'SA2_VersaoAntiga_P07': VERSAO_ANTIGA,
    DOC / 'Demonstracao_BarraCompleta': DEMO_INICIO,
    GAB / 'AT02_NivelDoJogador_solucao': NIVEL_SOLUCAO,
    GAB / 'Treino_EstrelasDaFase_corrigido': ESTRELAS_CORRIGIDO,
    GAB / 'SA2_AlertaP07': SA2_SOLUCAO,
    GAB / 'SA2_VersaoAntiga_P07_corrigida': VERSAO_ANTIGA_CORRIGIDA,
    GAB / 'AT06_NivelComRecusa_solucao': NIVEL_RECUSA,
}

# Leituras da AT05 da Aula 5 (mesmos números), com a vírgula que o aluno digita no Windows em português
LEITURAS = c6.LEITURAS
# Tabela do teste de mesa da AT05, Parte B: os valores-limite da LOG-SA2 e a faixa do sensor
TESTE_DE_MESA = [('69,9', '6,9'), ('70,0', '3,0'), ('84,9', '6,5'), ('85,0', '2,0'), ('60,0', '7,0'),
                 ('55,0', '10,9'), ('72,0', '11,0'), ('-300', '4,0'), ('150,0', '50,0'), ('80,0', '50,1')]
XP = [1200, 1000, 999, 500, 499, 100, 99, 0]
CASOS = {
    'AT02_bronze_antes_da_prata': [('999 XP', [999]), ('500 XP', [500]), ('1200 XP', [1200])],
    'AT02_else_if_depois_do_else': [],
    'AT06_recusa_no_fim': [('-10 XP', [-10]), ('50 XP', [50])],
    'AT06_sem_recusa': [('-10 XP', [-10])],
    'SA2_recusa_com_iguais': [('0 e 0', ['0', '0']), ('150,0 e 50,0', ['150,0', '50,0']), ('60,0 e 4,0', ['60,0', '4,0'])],
    'AT01_rodadas_partida': [('rodada 1: 3 x 1', [3, 1]), ('rodada 2: 1 x 1', [1, 1]), ('rodada 3: 0 x 4', [0, 4]),
                             ('rodada 4: 0 x 0', [0, 0])],
    'AT01_rodadas_bateria': [('rodada 5: 50', [50]), ('rodada 6: 20', [20]), ('rodada 7: 5', [5]), ('rodada 8: 6', [6])],
    'AT01_rodadas_ordem_trocada': [('rodada 9: 3', [3]), ('rodada 10: 5', [5]), ('bônus: 0', [0]), ('bônus: 21', [21]),
                                   ('bônus: -1', [-1])],
    'Exemplo_BarraCompleta': [(f'energia {e}', [e]) for e in (80, 26, 25, 1, 0, -5)],
    'Exemplo_ResultadoDaPartida': [('3 x 1', [3, 1]), ('2 x 2', [2, 2]), ('0 x 1', [0, 1]), ('0 x 0', [0, 0])],
    'AT02_NivelDoJogador': [('arquivo inicial, 1200 XP', [1200])],
    'AT02_NivelDoJogador_passo1': [(f'{x} XP', [x]) for x in (1200, 1000, 999, 0)],
    'AT02_NivelDoJogador_passo2': [(f'{x} XP', [x]) for x in (1000, 999, 500, 499)],
    'AT02_NivelDoJogador_solucao': [(f'{x} XP', [x]) for x in XP],
    'AT06_NivelComRecusa_solucao': [(f'{x} XP', [x]) for x in (-10, 0, 99, 100, 1500)],
    'Treino_EstrelasDaFase': [(f'{p} pontos', [p]) for p in (950, 600, 300, 299, 0)],
    'Treino_EstrelasDaFase_corrigido': [(f'{p} pontos', [p]) for p in (950, 900, 899, 600, 599, 300, 299, 0)],
    'Demonstracao_BarraCompleta': [(f'energia {e}', [e]) for e in (80, 25, 0)],
    'Demonstracao_ordem_errada': [(f'energia {e}', [e]) for e in (80, 25, 0, -5)],
    'SA2_VersaoAntiga_P07': ([(f'leitura {k}', list(v)) for k, v in enumerate(LEITURAS, 1)]
                             + [(f'T{k}', list(v)) for k, v in enumerate(TESTE_DE_MESA[:7], 1)]),
    'SA2_VersaoAntiga_P07_corrigida': [(f'leitura {k}', list(v)) for k, v in enumerate(LEITURAS, 1)],
    'SA2_AlertaP07_tres_faixas': [(f'leitura {k}', list(v)) for k, v in enumerate(LEITURAS, 1)],
    'SA2_AlertaP07': ([(f'T{k}', list(v)) for k, v in enumerate(TESTE_DE_MESA, 1)]
                      + [('0 e 0 (limites de baixo do sensor)', ['0', '0']), ('500 °C', ['500', '4,0']),
                         ('-4 mm/s', ['60,0', '-4']), ('letras', ['abc', '4,0'])]),
    'SA2_atencao_primeiro': [('leitura 8', ['90,0', '12,5']), ('leitura 10', ['86,0', '8,0']),
                             ('leitura 5', ['85,0', '2,0'])],
    'SA2_recusa_no_fim': [('500 °C', ['500', '4,0']), ('-300 °C', ['-300', '4,0'])],
}
BATERIA = """// AT01 - rodadas 5 a 8: a bateria do controle do videogame (fictício)

Console.Write("Bateria do controle (%): ");
int bateria = Convert.ToInt32(Console.ReadLine());

if (bateria <= 5)
{
    Console.WriteLine("1 - Desligando...");
}
else if (bateria <= 20)
{
    Console.WriteLine("2 - Bateria fraca");
}
else
{
    Console.WriteLine("3 - Bateria OK");
}
"""

BATERIA_ORDEM_TROCADA = """// AT01 - rodadas 9 e 10 (bônus): a mesma regra, com as perguntas na ordem trocada

Console.Write("Bateria do controle (%): ");
int bateria = Convert.ToInt32(Console.ReadLine());

if (bateria <= 20)
{
    Console.WriteLine("1 - Bateria fraca");
}
else if (bateria <= 5)
{
    Console.WriteLine("2 - Desligando...");
}
else
{
    Console.WriteLine("3 - Bateria OK");
}
"""

SA2_RECUSA_COM_IGUAIS = SA2_SOLUCAO.replace(
    'if (temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50)',
    'if (temperatura <= 0 || temperatura >= 150 || vibracao <= 0 || vibracao >= 50)')
assert SA2_RECUSA_COM_IGUAIS != SA2_SOLUCAO

NIVEL_RECUSA_NO_FIM = NIVEL_INICIO.replace(MARCA_NIVEL, """if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else if (xp >= 100)
{
    Console.WriteLine("Nível: BRONZE");
}
else if (xp < 0)
{
    Console.WriteLine("XP inválido: o XP não pode ser negativo.");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
""")

NIVEL_BRONZE_ANTES = NIVEL_INICIO.replace(MARCA_NIVEL, DECISAO_NIVEL.replace(
    'else if (xp >= 500)\n{\n    Console.WriteLine("Nível: PRATA");\n}\nelse if (xp >= 100)\n{\n    Console.WriteLine("Nível: BRONZE");\n}',
    'else if (xp >= 100)\n{\n    Console.WriteLine("Nível: BRONZE");\n}\nelse if (xp >= 500)\n{\n    Console.WriteLine("Nível: PRATA");\n}'))
assert 'else if (xp >= 100)\n{\n    Console.WriteLine("Nível: BRONZE");\n}\nelse if (xp >= 500)' in NIVEL_BRONZE_ANTES

NIVEL_ELSE_IF_DEPOIS = NIVEL_INICIO.replace(MARCA_NIVEL, """if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
""")

VARIANTES_TESTE = {  # versões intermediárias ou com erro, só para o teste (não vão para o material)
    'AT01_rodadas_partida': PARTIDA,
    'AT01_rodadas_bateria': BATERIA,
    'AT01_rodadas_ordem_trocada': BATERIA_ORDEM_TROCADA,
    'AT02_NivelDoJogador_passo1': NIVEL_PASSO1,
    'AT02_NivelDoJogador_passo2': NIVEL_PASSO2,
    'Demonstracao_ordem_errada': DEMO_ORDEM_ERRADA,
    'SA2_AlertaP07_tres_faixas': SA2_TRES_FAIXAS,
    'SA2_atencao_primeiro': SA2_ATENCAO_PRIMEIRO,
    'SA2_recusa_no_fim': SA2_RECUSA_NO_FIM,
    'SA2_recusa_com_iguais': SA2_RECUSA_COM_IGUAIS,
    'AT06_recusa_no_fim': NIVEL_RECUSA_NO_FIM,
    'AT02_bronze_antes_da_prata': NIVEL_BRONZE_ANTES,
    'AT02_else_if_depois_do_else': NIVEL_ELSE_IF_DEPOIS,
    'AT06_sem_recusa': NIVEL_SOLUCAO,
}

AUTOR_ALUNO = c5.AUTOR_ALUNO
MSG_TRES = 'Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL'
MSG_RECUSA = 'Recusa leituras fora da faixa do sensor'
MSG_FLUXO = 'Fluxograma com as três faixas e a recusa'
ARQ_FLUXO = c6.ARQ_FLUXO   # SA2_Fluxograma_P07.drawio


def gerar():
    for pasta, codigo in PROGRAMAS.items():
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f'{pasta.name}.csproj').write_text(CSPROJ, encoding='utf-8')
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')  # com BOM, como o Visual Studio grava
        print('projeto:', pasta.relative_to(AULA))


def compilar_e_executar(destino: Path, codigo: str, casos):
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    avisos = [l for l in b.stdout.splitlines() if ': warning ' in l or ': error ' in l]
    execucoes = []
    for nome, entradas in casos:
        r = subprocess.run(['dotnet', 'run', '--no-build'], cwd=destino, input=''.join(f'{v}\n' for v in entradas),
                           capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
        try:
            t = c6.tela(r.stdout, codigo, entradas)
        except ValueError:   # o programa parou antes da última pergunta (exceção)
            t = r.stdout
        execucoes.append({'caso': nome, 'entradas': entradas, 'codigo_saida': r.returncode, 'tela': t,
                          'erro': r.stderr.strip().splitlines()[:2]})
    return {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': execucoes}


def repositorio_fim_aula6(sol: Path):
    """O repositório da SA1 como ficou no fim da Aula 6: os 3 commits da Aula 5 e os 2 da AT05 da Aula 6."""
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
    shutil.copyfile(c6.DOC / 'Gabaritos' / 'drawio' / 'AT05_P07_Critico_solucao.drawio', sol / ARQ_FLUXO)
    c5.git(sol, 'add', ARQ_FLUXO)
    c5.git(sol, 'commit', '-q', '-m', c6.MSG_FLUXO)
    subprocess.run(['dotnet', 'new', 'console', '-n', 'SA2_AlertaP07'], cwd=sol, check=True, capture_output=True)
    subprocess.run(['dotnet', 'sln', 'add', 'SA2_AlertaP07'], cwd=sol, check=True, capture_output=True)
    (sol / 'SA2_AlertaP07' / 'Program.cs').write_text(SA2_AULA6, encoding='utf-8-sig')
    c5.git(sol, 'add', '.')
    c5.git(sol, 'commit', '-q', '-m', c6.MSG_SA2)
    subprocess.run(['dotnet', 'build', str(sol / 'SA1_FechamentoTurno.slnx')], check=True, capture_output=True)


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
            if e['codigo_saida']:
                print('     ' + ' | '.join(e['erro']))

    # AT05 — o repositório da SA1 do fim da Aula 6 e as etapas da SA2 de hoje
    sol = BUILD / 'LOG' / 'Aula04' / 'SA1_FechamentoTurno'
    repositorio_fim_aula6(sol)
    r = c5.Roteiro('AT05', sol)
    r.git('log', '--oneline')
    r.git('status')
    r.editar('SA2_AlertaP07/Program.cs', SA2_TRES_FAIXAS, 'troca o else pelo else if da faixa ATENÇÃO e o else NORMAL')
    for k in (2, 6, 7):
        t, v = LEITURAS[k - 1]
        r.dotnet('run', '--project', 'SA2_AlertaP07', entrada=f'{t}\n{v}\n')
        r.passos[-1]['tela'] = c6.tela(r.passos[-1]['saida'], SA2_TRES_FAIXAS, [t, v])
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_TRES)
    r.editar('SA2_AlertaP07/Program.cs', SA2_SOLUCAO, 'acrescenta a recusa como primeira pergunta')
    for t, v in [('-300', '4,0'), ('150,0', '50,0')]:
        r.dotnet('run', '--project', 'SA2_AlertaP07', entrada=f'{t}\n{v}\n')
        r.passos[-1]['tela'] = c6.tela(r.passos[-1]['saida'], SA2_SOLUCAO, [t, v])
    r.git('add', '.')
    r.git('commit', '-m', MSG_RECUSA)
    fluxo = DOC / 'Gabaritos' / 'drawio' / 'AT05_P07_TresFaixas_solucao.drawio'
    if fluxo.exists():
        shutil.copyfile(fluxo, sol / ARQ_FLUXO)
        r.passos.append({'comando': f'(draw.io) salva {ARQ_FLUXO} com as três faixas e a recusa', 'codigo_saida': 0,
                         'saida': ''})
        r.git('status')
        r.git('add', ARQ_FLUXO)
        r.git('commit', '-m', MSG_FLUXO)
    r.git('log', '--oneline')
    r.git('status')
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
