# -*- coding: utf-8 -*-
"""Gera os projetos C# e os README da Aula 15 de LOG (GitHub, README e o método que lê com recusa) e testa tudo.

Formato (docente, 23/12/2026: "pode continuar sem precisar da minha aprovação [...] com os exemplos como esta montado"):
o save do jogo no papel (o que está no computador e o que está na nuvem), a caça ao README em equipe, o placar de vôlei que
vai para o GitHub, o método que não para com letra e, no Monitor de Turno, a Etapa 4: código limpo, README e publicação.

Regras únicas da aula: commit guarda no computador, push envia para a nuvem; o README fica na pasta de fora, a do .git; o
repositório é privado, com o docente convidado; nenhuma letra digitada para o programa (método Ler..., com TryParse).

O Git é testado com uma pasta do computador no lugar do GitHub ("nuvem" simulada). O envio de verdade foi feito uma vez,
com a autorização do docente, para um repositório privado de teste; as respostas estão em dados/a015_github.json, com o
nome do usuário trocado por SEU-USUARIO.

Uso: python codigo_a015.py                    gera os arquivos
     python codigo_a015.py testar NOME...     refaz só os programas indicados
     python codigo_a015.py testar             compila e executa tudo em build/a015 e refaz os roteiros do Git
"""
import json
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a009 as c9
import codigo_a010 as c10
import codigo_a014 as c14
from codigo_a008 import troca
from codigo_a013 import ARQ, TURNO_A
from codigo_a014 import TURNO_DEFEITO
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_015'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a015'
SOLUCAO = c9.SOLUCAO
USUARIO = 'SEU-USUARIO'

# ---------------------------------------------------------------- exemplo resolvido: ler com recusa, dentro de uma faixa
NIVEL = """// Exemplo resolvido: um método que só aceita um nível de 1 a 10

const int NivelMaximo = 10;

int nivel = LerNivel("Nível do jogo, de 1 a 10: ");
Console.WriteLine($"Começando no nível {nivel}.");

int LerNivel(string pergunta)
{
    int nivelLido = 0;   // ainda não foi digitado: 0 não vale

    while (nivelLido < 1 || nivelLido > NivelMaximo)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out nivelLido))
        {
            nivelLido = 0;   // letra não é nível: pergunta de novo
        }
    }

    return nivelLido;
}
"""

# ---------------------------------------------------------------- AT03 e AT04 — o placar de vôlei
VOLEI = """// Placar de vôlei: quem ganhou mais sets?

const int Sets = 3;
int setsDoAzul = 0;    // contador
int setsDoVerde = 0;   // contador

Console.WriteLine("PLACAR DE VÔLEI");

for (int numero = 1; numero <= Sets; numero++)
{
    Console.WriteLine($"Set {numero}");
    Console.Write("  Pontos do Azul: ");
    int azul = Convert.ToInt32(Console.ReadLine());
    Console.Write("  Pontos do Verde: ");
    int verde = Convert.ToInt32(Console.ReadLine());

    if (azul > verde)
    {
        setsDoAzul = setsDoAzul + 1;
    }
    else
    {
        setsDoVerde = setsDoVerde + 1;
    }
}

Console.WriteLine($"Azul {setsDoAzul} x {setsDoVerde} Verde");
"""
LER_PONTOS = """
// ---------- Métodos ----------

int LerPontos(string pergunta)
{
    int pontos = -1;   // ainda não foi digitado

    while (pontos < 0)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out pontos))
        {
            pontos = -1;   // letra não é ponto: pergunta de novo
        }
    }

    return pontos;
}
"""
VOLEI_PRONTO = troca(VOLEI, ("""    Console.Write("  Pontos do Azul: ");
    int azul = Convert.ToInt32(Console.ReadLine());
    Console.Write("  Pontos do Verde: ");
    int verde = Convert.ToInt32(Console.ReadLine());
""", """    int azul = LerPontos("  Pontos do Azul: ");
    int verde = LerPontos("  Pontos do Verde: ");
""")) + LER_PONTOS

# ---------------------------------------------------------------- AT05 — a Etapa 4 no Monitor de Turno
_CONST = '\n'.join(['const int TemperaturaDeAlerta = 70;   // em °C',
                    'const int TemperaturaMaxima = 150;    // o limite do sensor, em °C',
                    'const int MaximoDeLeituras = 8;', ''])
_OPCAO1 = c14.MONITOR[c14.MONITOR.index('        quantidade = 0;   // registro novo'):c14.MONITOR.index('        Console.WriteLine("Leituras registradas.");')]
_OPCAO1_LIMPA = """        quantidade = LerQuantidade();
        temperaturas = new double[quantidade];

        for (int i = 0; i < temperaturas.Length; i++)
        {
            temperaturas[i] = LerTemperatura(i + 1);
        }

"""
LER_QUANTIDADE = """int LerQuantidade()
{
    int lidas = 0;   // ainda não foi digitada

    while (lidas < 1 || lidas > MaximoDeLeituras)
    {
        Console.Write($"Quantas leituras, de 1 a {MaximoDeLeituras}? ");

        if (!int.TryParse(Console.ReadLine(), out lidas))
        {
            lidas = 0;   // letra não é quantidade: pergunta de novo
        }
    }

    return lidas;
}
"""
LER_TEMPERATURA = """double LerTemperatura(int numero)
{
    double temperatura = -1;   // leitura nova: ainda não foi feita

    while (temperatura < 0 || temperatura > TemperaturaMaxima)
    {
        Console.Write($"Temperatura {numero}, de 0 a {TemperaturaMaxima} °C: ");

        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura: pergunta de novo
        }
    }

    return temperatura;
}
"""
MONITOR = troca(c14.MONITOR, (c14.CONST_ALERTA, _CONST), (_OPCAO1, _OPCAO1_LIMPA),
                ('            double minima = 150;      // o maior valor do sensor: qualquer leitura ganha\n',
                 '            double minima = TemperaturaMaxima;   // o maior valor do sensor: qualquer leitura ganha\n'),
                (c14.TIT_METODOS, c14.TIT_METODOS + LER_QUANTIDADE + '\n' + LER_TEMPERATURA + '\n'),
                ('// Etapa 3: lê o arquivo do coletor, avisa a linha com defeito e grava o relatório do turno.',
                 '// Etapa 4: lê o arquivo do coletor, grava o relatório do turno e não para com letras.'))
MONITOR_COM_NOME = troca(MONITOR, ('empresa fictícia)\n', 'empresa fictícia)\n// Autora: Ana Souza\n'))
PONTO_AULA14 = c14.MONITOR

# ---------------------------------------------------------------- os README
MODELO_README = """# Nome do projeto

Uma frase: o que o programa faz e para quem ele serve.

## O que ele faz

- Primeira coisa que o programa faz
- Segunda coisa

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o projeto no Visual Studio
3. Execute com **Ctrl + F5**

## Exemplo

```text
Cole aqui um pedaço da tela do programa.
```

## Autoria

Seu primeiro nome, no curso Técnico em Desenvolvimento de Sistemas.
"""
README_VOLEI = """# Placar de vôlei

Mostra quem ganhou mais sets numa partida de vôlei.

## O que ele faz

- Pergunta os pontos dos dois times, em 3 sets
- Conta os sets de cada time e mostra o placar

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o projeto no Visual Studio
3. Execute com **Ctrl + F5**

## Exemplo

```text
{exemplo}
```

## Autoria

Ana, no curso Técnico em Desenvolvimento de Sistemas.
"""
README_MONITOR = """# Monitor de Turno

Ajuda a supervisão a acompanhar a temperatura das prensas durante o turno.

## O que ele faz

- Lê o arquivo do coletor (`leituras_turno.csv`), com 3 prensas e 4 horas
- Mostra a média e os alertas de cada prensa, a partir de 70 °C
- Avisa a linha com defeito e segue
- Grava o relatório do turno em `relatorio_turno.txt`
- Registra leituras digitadas e mostra o resumo

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o arquivo `SA3_MonitorDeTurno.slnx` no Visual Studio
3. Execute com **Ctrl + F5** e escolha a opção **4**

## Exemplo

```text
{exemplo}
```

O relatório fica na pasta `bin\\Debug\\net10.0`.

## Os dados

A Metalúrgica Horizonte e as leituras são fictícias, criadas para a aula.

## Autoria

Ana, no curso Técnico em Desenvolvimento de Sistemas.
"""

# ---------------------------------------------------------------- erros comuns (cada um roda ou deixa de compilar de verdade)
_SE = """        if (!int.TryParse(Console.ReadLine(), out pontos))
        {
            pontos = -1;   // letra não é ponto: pergunta de novo
        }
"""
_SET = [25, 20, 'vinte', 22, 25, 25, 18]
V, M = {}, {ARQ: TURNO_DEFEITO}
ERROS = {   # nome: (código, arquivos, casos)
    'E1_letra_vira_zero': (troca(VOLEI_PRONTO, (_SE, '        int.TryParse(Console.ReadLine(), out pontos);\n')), V, [[25, 20, 'vinte', 25, 25, 18]]),
    'E2_convert_no_metodo': (troca(VOLEI_PRONTO, (_SE, '        pontos = Convert.ToInt32(Console.ReadLine());\n')), V, [_SET]),
    'E3_return_dentro_do_while': (troca(VOLEI_PRONTO, ('        }\n    }\n\n    return pontos;\n}', '        }\n\n        return pontos;\n    }\n}')), V, []),
    'E4_chamada_sem_a_pergunta': (troca(VOLEI_PRONTO, ('int azul = LerPontos("  Pontos do Azul: ");', 'int azul = LerPontos();')), V, []),
    'E5_resposta_perdida': (troca(MONITOR, ('temperaturas[i] = LerTemperatura(i + 1);', 'LerTemperatura(i + 1);')), M, [[1, 2, 68, '72,5', 2, 0]]),
    'E6_faixa_com_e': (troca(MONITOR, ('temperatura < 0 || temperatura > TemperaturaMaxima', 'temperatura < 0 && temperatura > TemperaturaMaxima')), M, [[1, 2, 2, 0]]),
    'E7_letra_vira_zero_grau': (troca(MONITOR, ("""        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura: pergunta de novo
        }
""", '        double.TryParse(Console.ReadLine(), out temperatura);\n')), M, [[1, 2, 'a', '72,5', 3, 0]]),
    'E8_metodo_int': (troca(MONITOR, ('double LerTemperatura(int numero)', 'int LerTemperatura(int numero)')), M, []),
    'E9_constante_escrita_errada': (troca(MONITOR, ('temperatura > TemperaturaMaxima)', 'temperatura > TemperaturaMaxma)')), M, []),
    'E10_sem_out': (troca(VOLEI_PRONTO, ('out pontos', 'pontos')), V, []),
}

# ---------------------------------------------------------------- o que é gerado e o que é testado
PROGRAMAS = {   # pasta: (código, arquivos dentro do projeto)
    ALUNO / 'Exemplo_LerNivel': (NIVEL, V),
    ALUNO / 'AT03_PlacarDeVolei': (VOLEI, V),
    DOC / 'PontoDePartida_Aula14': (PONTO_AULA14, M),
    GAB / 'AT04_PlacarDeVolei_solucao': (VOLEI_PRONTO, V),
    GAB / 'SA3_MonitorDeTurno_aula15': (MONITOR_COM_NOME, M),
}
CASOS = {
    'Exemplo_LerNivel': [['a', 15, 3], [10]],
    'AT03_PlacarDeVolei': [[25, 20, 22, 25, 25, 18], _SET],
    'AT04_PlacarDeVolei_solucao': [_SET, [25, 20, 22, 25, 25, 18], [-5, '', 25, 20, 22, 25, 25, 18]],
    'PontoDePartida_Aula14': [[4, 0], [1, 'oito'], [1, 2, 68, 'quente']],
    'SA3_MonitorDeTurno_aula15': [[4, 0], [1, 'oito', 2, 68, 'quente', '72,5', 2, 3, 0], ['a', 1, 9, 4, 68, '72,5', 200, 91, '64,5', 2, 0],
                                  ([4, 0], {ARQ: TURNO_A}), ([4, 0], {ARQ: None}), [1, 1, '72.5', '72,5', 2, 0]],
}
# As perguntas que passam pelo parêntese do método: o testador precisa delas para mostrar o que foi digitado em cada uma
PERGUNTAS = ''.join(f'\n    Console.Write("{p}");' for p in ('Nível do jogo, de 1 a 10: ', '  Pontos do Azul: ', '  Pontos do Verde: '))
VARIANTES = {}
for _n, (_c, _a, _v) in ERROS.items():
    VARIANTES[_n], CASOS[_n] = (_c, _a), _v

MSG_LEITURA = 'Etapa 4: leituras sem parar com letras'
MSG_README = 'Etapa 4: README do Monitor de Turno'
REPO = 'monitor-de-turno'


def _exemplo(nome, i, inicio, fim=None):
    """Um pedaço da tela real, para o README."""
    t = json.loads((BUILD / 'execucoes.json').read_text(encoding='utf-8'))['programas'][nome]['execucoes'][i]['tela']
    a = t.index(inicio)
    return t[a:t.index(fim, a) if fim else len(t)].rstrip()


def readmes():
    return {ALUNO / 'Modelo_README' / 'README.md': MODELO_README,
            GAB.parent / 'README' / 'placar-de-volei' / 'README.md':
                README_VOLEI.replace('{exemplo}', _exemplo('AT04_PlacarDeVolei_solucao', 1, 'PLACAR')),
            GAB.parent / 'README' / 'monitor-de-turno' / 'README.md':
                README_MONITOR.replace('{exemplo}', _exemplo('SA3_MonitorDeTurno_aula15', 0, 'Arquivo leituras', '\n\n1 - Registrar'))}


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c14.c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    if (BUILD / 'execucoes.json').exists():
        for f, texto in readmes().items():
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(texto, encoding='utf-8', newline='\n')
            print('arquivo:', f.relative_to(AULA))


class RoteiroNuvem(c9.RoteiroFixo):
    """O Git de verdade, com uma pasta do computador no lugar do GitHub. O endereço da pasta não aparece nas respostas."""
    trocas = ()

    def git(self, *args, checar=True):
        r = super().git(*args, checar=checar)
        for a, b in self.trocas:
            self.passos[-1] = {k: v.replace(a, b) if isinstance(v, str) else v for k, v in self.passos[-1].items()}
        return r


def nuvem(nome):
    """Um repositório vazio, com a linha principal main, como o GitHub cria."""
    p = BUILD / 'nuvem' / f'{nome}.git'
    p.mkdir(parents=True)
    c5.git(p, 'init', '--bare', '-b', 'main')
    return p


def roteiro_volei():
    """AT03 e AT04: o projeto do placar ganha repositório, vai para a "nuvem" e recebe a melhoria."""
    pasta = BUILD / 'LOG' / 'Aula15' / 'AT03_PlacarDeVolei'
    c14.c13.escrever(pasta, VOLEI, {}, False)
    subprocess.run(['dotnet', 'build', str(pasta)], check=True, capture_output=True)
    remoto = nuvem('placar-de-volei')
    r = RoteiroNuvem('AT03', pasta)
    r.trocas = ((remoto.as_posix(), f'https://github.com/{USUARIO}/placar-de-volei.git'), (str(remoto), f'https://github.com/{USUARIO}/placar-de-volei.git'))
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Ana Souza')
    r.git('config', 'user.email', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('commit', '-m', 'Placar de vôlei em 3 sets')
    r.git('remote', 'add', 'origin', remoto.as_posix())
    r.git('remote', '-v')
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main')
    (pasta / 'README.md').write_text(readmes()[GAB.parent / 'README' / 'placar-de-volei' / 'README.md'], encoding='utf-8')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', 'README do placar')
    r.git('status')
    r.git('push')
    r.git('status')
    (pasta / 'Program.cs').write_text(VOLEI_PRONTO, encoding='utf-8-sig')
    r.git('add', '.')
    r.git('commit', '-m', 'Pontos sem parar com letras')
    r.git('push')
    r.git('log', '--oneline')
    return r.passos


def repositorio_aula14():
    """O repositório da aluna fictícia no fim da Aula 14: os mesmos 6 commits, com os mesmos códigos."""
    guardado, c14.BUILD = c14.BUILD, BUILD
    try:
        c14.roteiro_aula14()
    finally:
        c14.BUILD = guardado
    return BUILD / 'LOG' / SOLUCAO


def commits_da_etapa4(sol, r):
    """AT05, Partes B e C: os dois commits da Etapa 4."""
    proj = sol / SOLUCAO
    r.git('status')
    (proj / 'Program.cs').write_text(MONITOR_COM_NOME, encoding='utf-8-sig')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_LEITURA)
    (sol / 'README.md').write_text(readmes()[GAB.parent / 'README' / 'monitor-de-turno' / 'README.md'], encoding='utf-8')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', MSG_README)
    r.git('log', '--oneline')


def roteiro_monitor():
    """AT05: os dois commits da Etapa 4 e o envio, com a "nuvem" simulada; a cópia recuperada compila e mostra a tabela."""
    sol = repositorio_aula14()
    remoto = nuvem(REPO)
    r = RoteiroNuvem('AT05', sol)
    url = f'https://github.com/{USUARIO}/{REPO}.git'
    r.trocas = ((remoto.as_posix(), url), (str(remoto), url))
    commits_da_etapa4(sol, r)
    r.git('remote', 'add', 'origin', remoto.as_posix())
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main')
    r.git('status')
    outra = BUILD / 'LOG' / 'Aula15' / 'recuperado'
    outra.mkdir(parents=True, exist_ok=True)
    r2 = RoteiroNuvem('AT05', outra)
    r2.trocas = r.trocas
    r2.git('clone', remoto.as_posix())
    copia = outra / REPO / SOLUCAO
    subprocess.run(['dotnet', 'build', str(copia)], check=True, capture_output=True)
    saida = copia / 'bin' / 'Debug' / 'net10.0'
    t = subprocess.run([str(saida / f'{SOLUCAO}.exe')], input=b'4\n0\n', cwd=saida, check=True, capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    assert b'Total: 4' in t.stdout and (saida / c14.REL).exists()    # a cópia recuperada funciona
    return r.passos + r2.passos


def erros_git():
    """As mensagens que os alunos vão encontrar, provocadas de propósito."""
    base = BUILD / 'erros_git'
    casos = {}

    def projeto(nome, commit=True):
        p = base / nome
        c14.c13.escrever(p, VOLEI, {}, False)
        r = RoteiroNuvem(nome, p)
        r.trocas = ((base.as_posix(), 'https://github.com/' + USUARIO), (str(base).replace('\\', '/'), 'https://github.com/' + USUARIO))
        for a in (('init',), ('config', 'user.name', 'Ana Souza'), ('config', 'user.email', 'ana.souza@example.com')):
            r.git(*a)
        if commit:
            r.git('add', '.')
            r.git('commit', '-m', 'Placar de vôlei em 3 sets')
        r.passos.clear()
        return p, r

    def remoto(nome):
        p = base / f'{nome}.git'
        p.mkdir(parents=True)
        c5.git(p, 'init', '--bare', '-b', 'main')
        return p.as_posix()

    base.mkdir(parents=True)
    p, r = projeto('origem_repetida')
    u = remoto('placar-1')
    r.git('remote', 'add', 'origin', u)
    r.git('remote', 'add', 'origin', u, checar=False)
    r.git('remote', 'set-url', 'origin', u)
    r.git('remote', '-v')
    casos['origem_repetida'] = r.passos[:]
    p, r = projeto('sem_origem')
    r.git('push', checar=False)
    r.git('push', '-u', 'origin', 'main', checar=False)
    casos['sem_origem'] = r.passos[:]
    p, r = projeto('sem_branch_main')
    r.git('remote', 'add', 'origin', remoto('placar-2'))
    r.git('push', '-u', 'origin', 'main', checar=False)
    casos['sem_branch_main'] = r.passos[:]
    p, r = projeto('sem_commit', commit=False)
    r.git('remote', 'add', 'origin', remoto('placar-3'))
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main', checar=False)
    casos['sem_commit'] = r.passos[:]
    p, r = projeto('sem_u')
    r.git('remote', 'add', 'origin', remoto('placar-4'))
    r.git('branch', '-M', 'main')
    r.git('push', checar=False)
    casos['sem_u'] = r.passos[:]
    p, r = projeto('esqueceu_o_commit')
    r.git('remote', 'add', 'origin', remoto('placar-5'))
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main')
    r.passos.clear()
    (p / 'Program.cs').write_text(VOLEI_PRONTO, encoding='utf-8-sig')
    r.git('push', checar=False)
    r.git('status')
    casos['esqueceu_o_commit'] = r.passos[:]
    # o repositório da nuvem já nasceu com um README (a caixa "Add README" ligada)
    u = remoto('placar-6')
    q, r = projeto('site')
    (q / 'README.md').write_text('# placar-de-volei\n', encoding='utf-8')
    r.git('remote', 'add', 'origin', u)
    r.git('branch', '-M', 'main')
    r.git('add', '.')
    r.git('commit', '-m', 'Initial commit')
    r.git('push', '-u', 'origin', 'main')
    p, r = projeto('nuvem_com_readme')
    c5.git(p, 'commit', '--amend', '-m', 'Outro projeto')
    r.git('remote', 'add', 'origin', u)
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main', checar=False)
    casos['nuvem_com_readme'] = r.passos[:]
    with tempfile.TemporaryDirectory(prefix='a015_') as fora:    # fora de qualquer repositório: aqui o Git não acha o deste projeto
        assert subprocess.run(['git', 'rev-parse', '--git-dir'], cwd=fora, capture_output=True).returncode != 0
        r = RoteiroNuvem('pasta', Path(fora))
        r.git('push', checar=False)
        casos['pasta_errada'] = r.passos[:]
    p, r = projeto('esqueceu_o_remote')
    r.git('branch', '-M', 'main')
    r.git('push', '-u', 'origin', 'main', checar=False)
    casos['esqueceu_o_remote'] = r.passos[:]
    (base / 'clones').mkdir()
    r = RoteiroNuvem('clones', base / 'clones')
    r.trocas = ((base.as_posix(), 'https://github.com/' + USUARIO),)
    r.git('clone', u)
    r.git('clone', u, checar=False)
    casos['pasta_ja_existe'] = r.passos[:]
    return casos


def testar(nomes=()):
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    arq = BUILD / 'execucoes.json'
    t0 = time.time()
    c14.BUILD, c14.CASOS = BUILD, CASOS    # o mesmo testador da Aula 14, com a pasta e os casos de hoje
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
            print(c14.resumo(n, r))
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    if not nomes:
        with ThreadPoolExecutor(3) as ex:   # os roteiros usam as telas reais dos programas nos README
            dados['volei'], dados['monitor'], dados['erros_git'] = [f.result() for f in [ex.submit(x) for x in (roteiro_volei, roteiro_monitor, erros_git)]]
        arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
        for titulo, passos in (('VOLEI', dados['volei']), ('MONITOR', dados['monitor']), *dados['erros_git'].items()):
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
