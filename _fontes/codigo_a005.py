# -*- coding: utf-8 -*-
"""Gera os projetos e repositórios Git da Aula 5 de LOG (Git local; apresentação da SA2) e testa os fluxos das atividades.

Recorte definido pelo docente em 22/12/2026: Terminal primeiro (os seis comandos da ementa, PC p. 30: init, add, status,
config, commit, log); repositório de treino com um exemplo de videogame e depois o projeto SA1_FechamentoTurno da Aula 4;
apresentação da SA2 com a tabela das faixas da P-07 no papel.

Os repositórios prontos (exemplo do futsal e repositório do colega da AT04) são gerados com autor e datas fixos,
fictícios, e com core.autocrlf=true na configuração local (o padrão do Git para Windows), para que o git status seja o
mesmo em qualquer computador do laboratório. Nenhuma configuração do usuário desta máquina entra nos repositórios: o Git
roda com uma configuração global vazia.

Uso: python codigo_a005.py           gera os arquivos
     python codigo_a005.py testar    repete em build/a005 os fluxos da AT02, AT03, AT04, AT06 e do exemplo, com Git e
                                     .NET, e grava build/a005/execucoes.json com a saída real de cada comando
"""
import json
import os
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_005'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
SA1_SOLUCAO = (RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_004' / 'Material_do_Docente'
               / 'Gabaritos' / 'Codigo' / 'SA1_FechamentoTurno' / 'Program.cs')
FONTES = Path(__file__).resolve().parent
BUILD = FONTES / 'build' / 'a005'
GLOBAL_VAZIO = FONTES / 'build' / 'git_global_vazio'

CSPROJ = """<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>
"""

# ---------------------------------------------------------------- AT02: treino (videogame)
TREINO = """// Treino de Git: a ficha do jogador
string jogador = "Raio";
int vidas = 3;
int moedas = 0;

Console.WriteLine($"Jogador: {jogador}");
Console.WriteLine($"Vidas: {vidas}");
Console.WriteLine($"Moedas: {moedas}");
"""
TREINO_LINHA_FASE = 'Console.WriteLine("Fase atual: 1 - Floresta");\n'
TREINO_V2 = TREINO + TREINO_LINHA_FASE
TREINO_V4 = TREINO_V2.replace('"Raio"', '"Trovão"')          # passo opcional: o aluno troca pelo nome do seu personagem
TREINO_AT06 = TREINO_V4.replace('int moedas = 0;', 'int moedas = 25;')

# ---------------------------------------------------------------- exemplo resolvido (esporte): o placar do futsal
PLACAR_V1 = """// Exemplo resolvido: o placar do futsal, versionado com Git
string timeA = "Azul";
string timeB = "Verde";
int golsA = 2;
int golsB = 1;

Console.WriteLine($"{timeA} {golsA} x {golsB} {timeB}");
"""
PLACAR_V2 = PLACAR_V1 + """
int totalGols = golsA + golsB;
Console.WriteLine($"Total de gols: {totalGols}");
"""
PLACAR_V3 = PLACAR_V2 + """
const int MinutosDeJogo = 40;
Console.WriteLine($"Tempo de jogo: {MinutosDeJogo} minutos");
"""

# ---------------------------------------------------------------- AT04: o repositório do colega (campanha do time)
CAMPANHA_V1 = """// Campanha do time no campeonato
int vitorias = 5;
int empates = 2;
int derrotas = 3;

int jogos = vitorias + empates + derrotas;
int pontos = vitorias + empates;

Console.WriteLine($"Jogos: {jogos}");
Console.WriteLine($"Pontos: {pontos}");
"""
CAMPANHA_V2 = CAMPANHA_V1 + """double aproveitamento = pontos * 100.0 / (jogos * 3);
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
"""
CAMPANHA_V3 = CAMPANHA_V2.replace('// Campanha do time no campeonato\n',
                                  '// Campanha do time no campeonato\nconst int PontosPorVitoria = 3;\n'
                                  ).replace('int pontos = vitorias + empates;',
                                            'int pontos = vitorias * PontosPorVitoria + empates;')
CAMPANHA_V4 = CAMPANHA_V3.replace('int vitorias = 5;', 'int vitorias = 6;')
CAMPANHA_TRABALHO = CAMPANHA_V4 + 'Console.WriteLine($"Derrotas: {derrotas}");\n'   # modificado, sem commit
ANOTACOES = 'Lembrar: mostrar o saldo de gols na próxima versão.\n'
COMMITS_COLEGA = [  # (data e hora, mensagem, conteúdo do Program.cs)
    ('2026-12-22T08:10:00-03:00', 'Primeira versão da campanha do time', CAMPANHA_V1),
    ('2026-12-22T08:25:00-03:00', 'asdf', CAMPANHA_V2),
    ('2026-12-22T08:40:00-03:00', 'Corrige a conta dos pontos: vitória vale 3', CAMPANHA_V3),
    ('2026-12-22T09:05:00-03:00', 'mudanças', CAMPANHA_V4),
]
COMMITS_PLACAR = [
    ('2026-12-22T10:00:00-03:00', 'Primeira versão do placar', PLACAR_V1),
    ('2026-12-22T10:12:00-03:00', 'Mostra o total de gols da partida', PLACAR_V2),
    ('2026-12-22T10:20:00-03:00', 'Mostra o tempo de jogo', PLACAR_V3),
]
AUTOR_COLEGA = ('Bruno Lima', 'bruno.lima@example.com')        # pessoa fictícia; example.com é domínio reservado
AUTOR_PLACAR = ('Carla Mendes', 'carla.mendes@example.com')    # pessoa fictícia
AUTOR_ALUNO = ('Ana Souza', 'ana.souza@example.com')           # aluna fictícia usada nos testes e nas telas

SA1_CABECALHO = '// Autora: Ana Souza - LOG, Aula 5\n'
SA1_LINHA_HORAS = 'Console.WriteLine($"Horas efetivas: {horasEfetivas:F2} h");\n'


def _apagar(pasta: Path):
    """Remove uma pasta, inclusive os objetos do Git, que ficam somente leitura no Windows."""
    def liberar(func, caminho, _):
        os.chmod(caminho, stat.S_IWRITE)
        func(caminho)
    if pasta.exists():
        shutil.rmtree(pasta, onexc=liberar)


def ambiente_git(autor=None, data=None) -> dict:
    """Git com configuração global vazia (nada do usuário desta máquina) e, se pedido, autor e data fixos."""
    GLOBAL_VAZIO.parent.mkdir(parents=True, exist_ok=True)
    GLOBAL_VAZIO.write_text('', encoding='utf-8')
    env = dict(os.environ, GIT_CONFIG_GLOBAL=str(GLOBAL_VAZIO), GIT_TERMINAL_PROMPT='0', GIT_PAGER='cat', PAGER='cat')
    if autor:
        env.update(GIT_AUTHOR_NAME=autor[0], GIT_AUTHOR_EMAIL=autor[1], GIT_COMMITTER_NAME=autor[0],
                   GIT_COMMITTER_EMAIL=autor[1])
    if data:
        env.update(GIT_AUTHOR_DATE=data, GIT_COMMITTER_DATE=data)
    return env


def git(pasta: Path, *args, env=None, checar=True) -> str:
    r = subprocess.run(['git', *args], cwd=pasta, env=env or ambiente_git(), capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if checar and r.returncode != 0:
        raise RuntimeError(f'git {" ".join(args)} falhou em {pasta}:\n{r.stdout}{r.stderr}')
    return (r.stdout + r.stderr).rstrip('\n')


def gitignore_dotnet(pasta: Path):
    """O mesmo .gitignore que o aluno cria com 'dotnet new gitignore'."""
    subprocess.run(['dotnet', 'new', 'gitignore', '-o', str(pasta)], check=True, capture_output=True)


def repositorio_pronto(pasta: Path, nome_proj: str, commits, autor, extra=None):
    """Cria um projeto com histórico de commits fixo (autor e datas fictícios)."""
    _apagar(pasta)
    pasta.mkdir(parents=True)
    gitignore_dotnet(pasta)
    (pasta / f'{nome_proj}.csproj').write_text(CSPROJ, encoding='utf-8')
    git(pasta, 'init', '-q', '-b', 'master')
    git(pasta, 'config', 'core.autocrlf', 'true')
    for data, msg, codigo in commits:
        (pasta / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        git(pasta, 'add', '.', env=ambiente_git(autor, data))
        git(pasta, 'commit', '-q', '-m', msg, env=ambiente_git(autor, data))
    if extra:
        extra(pasta)


def gerar():
    for p in [ALUNO / 'TreinoGit_FichaJogador', DOC / 'Demonstracao_PlacarFutsal']:
        _apagar(p)
    # Treino (AT02): projeto sem repositório; o aluno faz o git init
    t = ALUNO / 'TreinoGit_FichaJogador'
    t.mkdir(parents=True)
    (t / 'TreinoGit_FichaJogador.csproj').write_text(CSPROJ, encoding='utf-8')
    (t / 'Program.cs').write_text(TREINO, encoding='utf-8-sig')
    # Demonstração do docente: o placar ainda sem repositório
    d = DOC / 'Demonstracao_PlacarFutsal'
    d.mkdir(parents=True)
    (d / 'Demonstracao_PlacarFutsal.csproj').write_text(CSPROJ, encoding='utf-8')
    (d / 'Program.cs').write_text(PLACAR_V1, encoding='utf-8-sig')
    # Exemplo resolvido com histórico (o aluno explora com git log)
    repositorio_pronto(ALUNO / 'Exemplo_PlacarFutsal', 'Exemplo_PlacarFutsal', COMMITS_PLACAR, AUTOR_PLACAR)

    # AT04: repositório do colega, com um arquivo modificado e outro não rastreado
    def trabalho_em_andamento(pasta):
        (pasta / 'Program.cs').write_text(CAMPANHA_TRABALHO, encoding='utf-8-sig')
        (pasta / 'anotacoes.txt').write_text(ANOTACOES, encoding='utf-8')
    repositorio_pronto(ALUNO / 'AT04_RepositorioDoColega', 'AT04_RepositorioDoColega', COMMITS_COLEGA, AUTOR_COLEGA,
                       trabalho_em_andamento)
    # Gabarito: treino concluído (referência) com autor fictício
    tg = GAB / 'TreinoGit_FichaJogador_concluido'
    _apagar(tg)
    tg.mkdir(parents=True)
    (tg / 'TreinoGit_FichaJogador.csproj').write_text(CSPROJ, encoding='utf-8')
    git(tg, 'init', '-q', '-b', 'master')
    git(tg, 'config', 'core.autocrlf', 'true')
    passos_treino = [('2026-12-22T14:00:00-03:00', 'Primeira versão da ficha do jogador', TREINO, False),
                     ('2026-12-22T14:08:00-03:00', 'Mostra a fase atual', TREINO_V2, False),
                     ('2026-12-22T14:15:00-03:00', 'Ignora as pastas bin e obj', TREINO_V2, True),
                     ('2026-12-22T14:20:00-03:00', 'Troca o nome do jogador', TREINO_V4, False)]
    for data, msg, codigo, com_gitignore in passos_treino:   # o .gitignore entra no 3º commit, como na AT02
        (tg / 'Program.cs').write_text(codigo, encoding='utf-8-sig')
        if com_gitignore:
            gitignore_dotnet(tg)
        git(tg, 'add', '.', env=ambiente_git(AUTOR_ALUNO, data))
        git(tg, 'commit', '-q', '-m', msg, env=ambiente_git(AUTOR_ALUNO, data))
    print('Gerado:', ALUNO.relative_to(RAIZ), '|', GAB.relative_to(RAIZ))


# ---------------------------------------------------------------- testes dos fluxos das atividades
class Roteiro:
    """Executa comandos como o aluno faria no Terminal e guarda cada saída real."""

    def __init__(self, nome, pasta):
        self.nome, self.pasta, self.passos = nome, pasta, []

    def git(self, *args, checar=True):
        r = subprocess.run(['git', *args], cwd=self.pasta, env=ambiente_git(), capture_output=True, text=True,
                           encoding='utf-8', errors='replace')
        if checar and r.returncode != 0:
            raise RuntimeError(f'{self.nome}: git {" ".join(args)}\n{r.stdout}{r.stderr}')
        self.passos.append({'comando': 'git ' + ' '.join(_aspas(a) for a in args), 'codigo_saida': r.returncode,
                            'saida': (r.stdout + r.stderr).rstrip('\n')})
        return r

    def dotnet(self, *args, entrada=None):
        r = subprocess.run(['dotnet', *args], cwd=self.pasta, input=entrada, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', timeout=180)
        if r.returncode != 0:
            raise RuntimeError(f'{self.nome}: dotnet {" ".join(args)}\n{r.stdout}{r.stderr}')
        self.passos.append({'comando': 'dotnet ' + ' '.join(args), 'codigo_saida': r.returncode,
                            'saida': (r.stdout + r.stderr).rstrip('\n'), 'entrada': entrada})
        return r

    def editar(self, arquivo, conteudo, descricao):
        (self.pasta / arquivo).write_text(conteudo, encoding='utf-8-sig')
        self.passos.append({'comando': f'(edição) {descricao}', 'codigo_saida': 0, 'saida': ''})


def _aspas(a: str) -> str:
    return f'"{a}"' if (' ' in a or not a) else a


def testar():
    _apagar(BUILD)
    BUILD.mkdir(parents=True)
    resultado = {'git_versao': git(BUILD, '--version'),
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip(),
                 'data': time.strftime('%d/%m/%Y'), 'roteiros': {}}

    # AT02 — treino guiado, com a primeira tentativa de commit sem identidade
    pasta = BUILD / 'LOG' / 'Aula05' / 'TreinoGit_FichaJogador'
    shutil.copytree(ALUNO / 'TreinoGit_FichaJogador', pasta)
    r = Roteiro('AT02', pasta)
    r.git('--version')
    r.git('init')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', 'Primeira versão da ficha do jogador', checar=False)  # sem config: o Git pede identidade
    r.git('config', 'user.name', AUTOR_ALUNO[0])
    r.git('config', 'user.email', AUTOR_ALUNO[1])
    r.git('config', 'user.name')
    r.git('status')
    r.git('commit', '-m', 'Primeira versão da ficha do jogador')
    r.git('log')
    r.editar('Program.cs', TREINO_V2, 'acrescenta no fim a linha da fase atual')
    r.git('status')
    r.git('add', 'Program.cs')
    r.git('commit', '-m', 'Mostra a fase atual')
    r.git('log', '--oneline')
    r.dotnet('run')
    r.git('status')
    r.dotnet('new', 'gitignore')
    r.git('status')
    r.git('add', '.gitignore')
    r.git('commit', '-m', 'Ignora as pastas bin e obj')
    r.git('log', '--oneline')
    r.editar('Program.cs', TREINO_V4, 'troca o nome do jogador (passo opcional)')
    r.git('add', 'Program.cs')
    r.git('commit', '-m', 'Troca o nome do jogador')
    r.git('log', '--oneline')
    # AT06 — o que mudou? (git diff)
    r.editar('Program.cs', TREINO_AT06, 'AT06: troca moedas = 0 por moedas = 25')
    r.git('diff')
    r.git('add', 'Program.cs')
    r.git('commit', '-m', 'Começa a fase com 25 moedas')
    r.git('log', '--oneline')
    resultado['roteiros']['AT02_AT06_treino'] = r.passos

    # AT03 — o projeto da SA1 como o Visual Studio cria: solução (.slnx) na pasta de fora e o projeto numa subpasta
    sol = BUILD / 'LOG' / 'Aula04' / 'SA1_FechamentoTurno'
    proj = sol / 'SA1_FechamentoTurno'
    proj.mkdir(parents=True)
    (proj / 'SA1_FechamentoTurno.csproj').write_text(CSPROJ, encoding='utf-8')
    codigo_sa1 = SA1_SOLUCAO.read_text(encoding='utf-8-sig')
    (proj / 'Program.cs').write_text(codigo_sa1, encoding='utf-8-sig')
    (sol / 'SA1_FechamentoTurno.slnx').write_text(   # arquivo de solução no formato do Visual Studio 2026
        '<Solution>\n  <Project Path="SA1_FechamentoTurno/SA1_FechamentoTurno.csproj" />\n</Solution>\n',
        encoding='utf-8')
    subprocess.run(['dotnet', 'build', str(proj)], check=True, capture_output=True)    # cria bin e obj
    (sol / '.vs').mkdir()                                                               # o Visual Studio cria .vs
    (sol / '.vs' / 'estado.txt').write_text('pasta de trabalho do Visual Studio (simulada no teste)\n', encoding='utf-8')
    r = Roteiro('AT03', sol)
    r.git('init')
    r.git('status')                                  # antes do .gitignore: aparecem as pastas .vs, bin e obj
    r.dotnet('new', 'gitignore')
    r.git('status')
    r.git('config', 'user.name', AUTOR_ALUNO[0])
    r.git('config', 'user.email', AUTOR_ALUNO[1])
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', 'Versão entregue da SA1')
    r.editar('SA1_FechamentoTurno/Program.cs', SA1_CABECALHO + codigo_sa1, 'acrescenta o nome da autora no cabeçalho')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', 'Acrescenta o nome da autora no cabeçalho')
    marcador = 'Console.WriteLine($"Atingimento da meta:'
    assert marcador in codigo_sa1
    linhas = (SA1_CABECALHO + codigo_sa1).split('\n')
    i = next(k for k, l in enumerate(linhas) if l.startswith(marcador))
    nova = '\n'.join(linhas[:i] + [SA1_LINHA_HORAS.rstrip('\n')] + linhas[i:])
    r.editar('SA1_FechamentoTurno/Program.cs', nova, 'mostra as horas efetivas antes do atingimento da meta')
    r.dotnet('run', '--project', 'SA1_FechamentoTurno', entrada='900\n27\n45\n')
    r.git('add', '.')
    r.git('commit', '-m', 'Mostra as horas efetivas')
    r.git('log', '--oneline')
    r.git('log')
    r.git('status')
    resultado['roteiros']['AT03_SA1'] = r.passos

    # Problema comum: git add antes do .gitignore (bin e obj entram no repositório) e a correção
    errado = BUILD / 'erro_sem_gitignore'
    shutil.copytree(sol, errado, ignore=shutil.ignore_patterns('.git', '.gitignore'))
    r = Roteiro('sem_gitignore', errado)
    r.git('init', '-q')
    r.git('config', 'user.name', AUTOR_ALUNO[0])
    r.git('config', 'user.email', AUTOR_ALUNO[1])
    r.git('add', '.')
    r.git('commit', '-q', '-m', 'Versão entregue da SA1')
    r.git('ls-files')
    r.dotnet('new', 'gitignore')
    r.git('rm', '-r', '-q', '--cached', '.')
    r.git('add', '.')
    r.git('commit', '-m', 'Tira as pastas bin, obj e .vs do repositório')
    r.git('ls-files')
    resultado['roteiros']['problema_sem_gitignore'] = r.passos

    # AT04 — o repositório do colega copiado para outra pasta (datas dos arquivos mudam, como numa cópia pelo pendrive)
    col = BUILD / 'LOG' / 'Aula05' / 'AT04_RepositorioDoColega'
    shutil.copytree(ALUNO / 'AT04_RepositorioDoColega', col)
    agora = time.time()
    for f in col.rglob('*'):
        if '.git' not in f.parts:
            os.utime(f, (agora, agora))
    r = Roteiro('AT04', col)
    r.git('log')
    r.git('log', '--oneline')
    r.git('status')
    r.git('config', 'user.name', AUTOR_ALUNO[0])
    r.git('config', 'user.email', AUTOR_ALUNO[1])
    r.git('add', 'Program.cs')
    r.git('commit', '-m', 'Mostra as derrotas')
    r.git('log', '--oneline')
    r.git('status')
    r.dotnet('run')
    resultado['roteiros']['AT04_colega'] = r.passos

    # Exemplo resolvido: o placar do futsal com histórico
    ex = BUILD / 'LOG' / 'Aula05' / 'Exemplo_PlacarFutsal'
    shutil.copytree(ALUNO / 'Exemplo_PlacarFutsal', ex)
    r = Roteiro('Exemplo', ex)
    r.git('log', '--oneline')
    r.git('log')
    r.git('status')
    r.dotnet('run')
    resultado['roteiros']['Exemplo_PlacarFutsal'] = r.passos

    # Demonstração do docente (E3): do zero, como na projeção
    dm = BUILD / 'demo' / 'Demonstracao_PlacarFutsal'
    shutil.copytree(DOC / 'Demonstracao_PlacarFutsal', dm)
    r = Roteiro('Demonstracao', dm)
    r.git('init')
    r.dotnet('new', 'gitignore')
    r.git('config', 'user.name', 'Docente')
    r.git('config', 'user.email', 'docente@example.com')
    r.git('status')
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', 'Primeira versão do placar')
    r.editar('Program.cs', PLACAR_V2, 'acrescenta o total de gols')
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', 'Mostra o total de gols da partida')
    r.git('log', '--oneline')
    resultado['roteiros']['Demonstracao'] = r.passos

    (BUILD / 'execucoes.json').write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding='utf-8')
    for nome, passos in resultado['roteiros'].items():
        print(f'== {nome}')
        for p in passos:
            print(f"  > {p['comando']}  [{p['codigo_saida']}]")
            for l in p['saida'].splitlines():
                print('    ' + l)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'testar':
        testar()
    else:
        gerar()
