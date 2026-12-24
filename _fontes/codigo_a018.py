# -*- coding: utf-8 -*-
"""Gera os programas e os arquivos da Aula 18 de LOG (branches, pull request e revisão de código) e testa tudo.

O trio tem um repositório só, com uma versão curta do Monitor de Turno. Cada pessoa recebe uma melhoria pronta, que funciona e
tem dois pontos de código limpo para o colega achar na revisão. As três mexem em lugares diferentes do Program.cs: juntam em
qualquer ordem, sem conflito. O método Classificar não é mexido hoje: é o conflito da Aula 19.

Uso: python codigo_a018.py            gera os arquivos
     python codigo_a018.py testar     compila e executa tudo em build/a018, junta as melhorias em todas as ordens e refaz os roteiros
O caminho no GitHub de verdade (repositório privado de teste) é o de github_a018.py.
"""
import itertools
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import codigo_a005 as c5
import codigo_a014 as c14
import codigo_a015 as c15
from codigo_a008 import troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_018'
ALUNO = AULA / 'Codigo_Fonte'
DOC = AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a018'
REPO, SOL = 'monitor-do-trio', 'MonitorDoTrio'

# ---------------------------------------------------------------- AT01 — a jogada de treino (sem acentos, de propósito: o "type" do Terminal)
PLANO = """PLANO DE JOGO - FINAL DE DOMINGO
Goleira: Duda
Falta: Nina chuta direto
Escanteio: bola curta
Lateral: Leo
"""
ESCANTEIO = ('Escanteio: bola curta', 'Escanteio: bola no segundo poste')
LATERAL = ('Lateral: Leo', 'Lateral: Bia')

# ---------------------------------------------------------------- o Monitor do Trio
ARQ = 'leituras_turno.csv'
LEITURAS = {'P-03': (62.0, 63.5, 64.0, 66.0), 'P-07': (66.5, 69.5, 72.0, 74.5), 'P-09': (64.0, 68.0, 70.0, 71.5)}
CSV = 'maquina;hora;temperatura\n' + ''.join(f'{m};{h + 1};{t[h]:.1f}\n' for h in range(4) for m, t in LEITURAS.items())

BASE = """// Monitor do Trio - Metalúrgica Horizonte (empresa fictícia)
// Versão curta do Monitor de Turno: lê o arquivo do coletor e mostra as leituras das prensas.

using System.Globalization;

const double TemperaturaDeAlerta = 70;   // em °C

string[] linhas = File.ReadAllLines("leituras_turno.csv");   // a linha 0 é o cabeçalho

MostrarTitulo();
MostrarLeituras();
MostrarResumo();

// ---------- Métodos ----------

void MostrarTitulo()
{
    Console.WriteLine("==========================================");
    Console.WriteLine("  MONITOR DO TRIO - Linha de prensas");
    Console.WriteLine("==========================================");
}

void MostrarLeituras()
{
    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');   // maquina;hora;temperatura
        double temperatura = TemperaturaDaLinha(linhas[i]);
        string texto = $"{campos[0]}  hora {campos[1]}  {temperatura:F1} °C  {Classificar(temperatura)}";
        Console.WriteLine(texto);
    }
}

void MostrarResumo()
{
    int alertas = 0;   // contador

    for (int i = 1; i < linhas.Length; i++)
    {
        if (TemperaturaDaLinha(linhas[i]) >= TemperaturaDeAlerta)
        {
            alertas = alertas + 1;
        }
    }

    Console.WriteLine($"Alertas no turno: {alertas}");
}

string Classificar(double temperatura)
{
    if (temperatura >= TemperaturaDeAlerta)
    {
        return "ALERTA";
    }

    return "normal";
}

double TemperaturaDaLinha(string linha)
{
    string[] campos = linha.Split(';');
    return Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);
}
"""
_TIT = '    Console.WriteLine("  MONITOR DO TRIO - Linha de prensas");\n'
_ESC = '        Console.WriteLine(texto);\n'
_ALE = '    Console.WriteLine($"Alertas no turno: {alertas}");\n'
_CON = 'const double TemperaturaDeAlerta = 70;   // em °C\n'

R1 = """    int x = linhas.Length - 1;   // sem a linha do cabeçalho
    Console.WriteLine($"  Leituras recebidas: {x} de 12");
"""
R2 = """
        if (temperatura < 70)
        {
            double d = 70 - temperatura;
            texto = texto + $" (faltam {d:F1} °C)";
        }

"""
R3 = """
    double m = 0;
    string p = "";

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');

        if (TemperaturaDaLinha(linhas[i]) > m)
        {
            m = TemperaturaDaLinha(linhas[i]);
            p = campos[0];
        }
    }

    Console.WriteLine($"Maior do turno: {m:F1} °C, na {p}");
"""
MOSTRAR_MAIOR = """void MostrarMaior()
{
    double maior = 0;   // começa abaixo de qualquer leitura das prensas
    string prensa = "";

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        double temperatura = TemperaturaDaLinha(linhas[i]);

        if (temperatura > maior)
        {
            maior = temperatura;
            prensa = campos[0];
        }
    }

    Console.WriteLine($"Maior do turno: {maior:F1} °C, na {prensa}");
}

"""
# As trocas de cada melhoria, sempre a partir da BASE: o rascunho enviado e a versão depois da revisão
RASCUNHO = {1: [(_TIT, _TIT + R1)], 2: [(_ESC, R2 + _ESC)], 3: [(_ALE, _ALE + R3)]}
REVISADA = {
    1: [(_CON, _CON + 'const int LeiturasDoTurno = 12;   // 3 prensas, 4 horas\n'),
        (_TIT, _TIT + R1.replace('int x =', 'int recebidas =').replace('{x} de 12', '{recebidas} de {LeiturasDoTurno}'))],
    2: [(_ESC, R2.replace('70', 'TemperaturaDeAlerta').replace('double d =', 'double margem =').replace('{d:F1}', '{margem:F1}') + _ESC)],
    3: [('MostrarResumo();\n\n', 'MostrarResumo();\nMostrarMaior();\n\n'), ('string Classificar(', MOSTRAR_MAIOR + 'string Classificar(')]}
RAMOS = {1: 'melhoria-titulo', 2: 'melhoria-leituras', 3: 'melhoria-resumo'}
MSG = {1: 'Mostra quantas leituras chegaram', 2: 'Mostra quanto falta para o alerta', 3: 'Mostra a maior temperatura do turno'}
MSG_REV = {1: 'Revisão: nome e constante no título', 2: 'Revisão: usa a constante do alerta', 3: 'Revisão: método próprio para a maior'}
ONDE = {1: 'no método MostrarTitulo, embaixo da linha que mostra "MONITOR DO TRIO"',
        2: 'no método MostrarLeituras, acima de Console.WriteLine(texto);',
        3: 'no método MostrarResumo, embaixo da linha que mostra "Alertas no turno"'}
PORQUE = {1: 'Quem lê precisa saber se o coletor mandou o turno inteiro.', 2: 'A manutenção quer ver, antes do alerta, quem está chegando perto.',
          3: 'A troca de turno começa pela prensa que mais esquentou.'}


def versao(*trocas):
    return troca(BASE, *[p for t in trocas for p in t])


FINAL = versao(*REVISADA.values())
RASCUNHOS_JUNTOS = versao(*RASCUNHO.values())
MEDIA = """void MostrarMedia()
{
    double soma = 0;   // acumulador

    for (int i = 1; i < linhas.Length; i++)
    {
        soma = soma + TemperaturaDaLinha(linhas[i]);
    }

    Console.WriteLine($"Média do turno: {soma / (linhas.Length - 1):F1} °C");
}

"""
# Só para um grupo de quatro pessoas (o docente entrega). Fica longe das outras três: a chamada em cima de MostrarLeituras e o método no fim
_CHA = 'MostrarTitulo();\nMostrarLeituras();\n'
_FIM = '    return Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);\n}\n'
R4 = """
void MostrarMedia()
{
    double s = 0;

    for (int i = 1; i < linhas.Length; i++)
    {
        s = s + TemperaturaDaLinha(linhas[i]);
    }

    Console.WriteLine($"Média do turno: {s / 12:F1} °C");
}
"""
R4_OK = troca(R4, ('double s = 0;', 'double soma = 0;   // acumulador\n    int leituras = linhas.Length - 1;   // sem a linha do cabeçalho'),
              ('s = s + Temp', 'soma = soma + Temp'), ('{s / 12:F1}', '{soma / leituras:F1}'))
RASCUNHO_4 = [(_CHA, 'MostrarTitulo();\nMostrarMedia();\nMostrarLeituras();\n'), (_FIM, _FIM + R4)]
REVISADA_4 = [RASCUNHO_4[0], (_FIM, _FIM + R4_OK)]
RAMO_4, MSG_4, MSG_REV_4 = 'melhoria-media', 'Mostra a média do turno', 'Revisão: nome e quantidade na média'
QUARTA = troca(FINAL, ('MostrarMaior();\n\n', 'MostrarMaior();\nMostrarMedia();\n\n'), ('string Classificar(', MEDIA + 'string Classificar('))

# ---------------------------------------------------------------- AT04 — os dois códigos do treino de revisor
SET = """// Placar do set de vôlei: vence quem chega a 25 com 2 pontos de vantagem.
int pontosDoAzul = 25;
int pontosDoVerde = 22;
int d = pontosDoAzul - pontosDoVerde;

if (pontosDoAzul >= 25 && d >= 2)
{
    Console.WriteLine("O Azul venceu o set!");
}
"""
SET_OK = troca(SET, ('int pontosDoAzul = 25;\n', 'const int PontosDoSet = 25;\nconst int VantagemMinima = 2;\n\nint pontosDoAzul = 25;\n'), ('int d =', 'int vantagem ='),
               ('>= 25 && d >= 2', '>= PontosDoSet && vantagem >= VantagemMinima'))
VIDA = """// Barra de vida: avisa quando o personagem está fraco.
int vida = 30;
int x = vida * 100 / 120;
Console.WriteLine($"Vida: {x}%");

if (x < 30)
{
    Console.WriteLine("Procure um kit médico!");
}
"""
VIDA_OK = troca(VIDA, ('int vida = 30;\n', 'const int VidaMaxima = 120;\nconst int PorcentagemDeAviso = 30;\n\nint vida = 30;\n'), ('int x = vida * 100 / 120', 'int porcentagem = vida * 100 / VidaMaxima'),
                ('{x}%', '{porcentagem}%'), ('if (x < 30)', 'if (porcentagem < PorcentagemDeAviso)'))

# ---------------------------------------------------------------- a demonstração do docente e o exemplo do Material Teórico
CANTINA = """// Cantina do time: o pedido de açaí depois do treino.

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí: {copos}");
"""
CANTINA_MUDANCA = """double t = 8.40 * copos;
Console.WriteLine($"Total: {t:F2}");
"""
CANTINA_RASCUNHO = CANTINA + CANTINA_MUDANCA
CANTINA_ACEITA = troca(CANTINA_RASCUNHO, ('Total: {t:F2}', 'Total: R$ {t:F2}'))        # depois de aceitar a sugestão no site
CANTINA_OK = troca(CANTINA_ACEITA, ('int copos = 3;\n', 'const double PrecoDoAcai = 8.40;\n\nint copos = 3;\n'), ('double t = 8.40 * copos', 'double total = PrecoDoAcai * copos'), ('{t:F2}', '{total:F2}'))
RAMO_CANTINA, MSG_CANTINA, MSG_REV_CANTINA = 'melhoria-total', 'Mostra o total do pedido', 'Revisão: constante e nome do total'
DEMO = DOC / 'Demonstracao_Cantina_do_Time'
MUDANCA_DEMO = f"""A MUDANÇA DA DEMONSTRAÇÃO

Branch: {RAMO_CANTINA}
Mensagem do commit: {MSG_CANTINA}

1) Antes do pull request: cole no fim do Program.cs

{CANTINA_MUDANCA}
2) O texto do pull request

Título: {MSG_CANTINA}

**O que mudou**
A tela mostra o total do pedido de açaí.

**Por que**
Quem está no caixa não precisa fazer a conta.

**Como testei**
Executei com 3 copos: apareceu "Total: 25,20".

3) A revisão (na E6)

Na linha do 8.40:
O `8.40` está solto na conta. É o preço do açaí: quando mudar, alguém vai esquecer de trocar aqui. Que tal `const double PrecoDoAcai = 8.40;` no começo do arquivo?

Comentário geral:
Executei com 3 copos, e a conta está certa. Deixei uma sugestão sobre o preço e outra sobre a tela.

4) A resposta de quem escreveu, depois de corrigir e enviar

Concordo. Criei a constante `PrecoDoAcai` e já enviei.
"""

PROGRAMAS = {DEMO / 'Cantina': (CANTINA, {}), GAB / 'Cantina_revisada': (CANTINA_OK, {}), ALUNO / 'Monitor_do_Trio' / SOL: (BASE, {ARQ: CSV}), GAB / 'MonitorDoTrio_revisado': (FINAL, {ARQ: CSV}),
             GAB / 'AT06_QuartaMelhoria': (QUARTA, {ARQ: CSV}), GAB / 'AT04_Set_revisado': (SET_OK, {}), GAB / 'AT04_Vida_revisada': (VIDA_OK, {})}
_SEM_ULTIMA = '\n'.join(CSV.splitlines()[:-1]) + '\n'
VARIANTES = {
    'Cantina_rascunho': (CANTINA_RASCUNHO, {}), 'Cantina_aceita': (CANTINA_ACEITA, {}),
    **{f'Rascunho_{n}': (versao(t), {ARQ: CSV}) for n, t in RASCUNHO.items()}, **{f'Revisada_{n}': (versao(t), {ARQ: CSV}) for n, t in REVISADA.items()},
    'Rascunhos_juntos': (RASCUNHOS_JUNTOS, {ARQ: CSV}), 'AT04_Set': (SET, {}), 'AT04_Vida': (VIDA, {}),
    'AT04_Set_25a24': (troca(SET, ('Verde = 22', 'Verde = 24')), {}),
    # Por que o 70 solto importa: o limite muda na constante, e o rascunho 2 continua contando até 70
    'Limite_65_no_rascunho_2': (troca(versao(RASCUNHO[2]), ('Alerta = 70;', 'Alerta = 65;')), {ARQ: CSV}),
    'Limite_65_na_revisada_2': (troca(versao(REVISADA[2]), ('Alerta = 70;', 'Alerta = 65;')), {ARQ: CSV}),
    'Uma_leitura_a_menos': (versao(REVISADA[1]), {ARQ: _SEM_ULTIMA}),
    # Por que o 12 solto importa na média: com 11 leituras, o rascunho divide pelo número errado
    'Quatro_rascunho': (versao(RASCUNHO_4), {ARQ: CSV}), 'Quatro_rascunho_11': (versao(RASCUNHO_4), {ARQ: _SEM_ULTIMA}),
    'Quatro_revisada_11': (versao(REVISADA_4), {ARQ: _SEM_ULTIMA}), 'Quatro_juntas': (versao(*REVISADA.values(), REVISADA_4), {ARQ: CSV})}

README = """# Monitor do Trio

Mostra as leituras de temperatura de três prensas em um turno e avisa quando alguma passa do limite.

## Como executar

1. Abra `MonitorDoTrio.slnx` no Visual Studio.
2. Aperte **Ctrl + F5**.

O programa lê o arquivo `leituras_turno.csv`, que já está no projeto.

## Combinados do trio

- Ninguém grava direto na `main`: cada mudança tem a sua *branch*.
- Toda mudança passa por um *pull request*.
- Outra pessoa do trio revisa antes de juntar.

Empresa e dados **fictícios**.
"""
MODELO_PR = """O QUE MUDOU
(uma ou duas frases)

POR QUE
(quem usa o programa ganha o que?)

COMO TESTEI
(o que executei e o que apareceu)
"""


def texto_melhoria(n):
    codigo = {1: R1, 2: R2, 3: R3}[n].strip('\n')
    return (f'MELHORIA {n} - {MSG[n]}\n\nPara que serve: {PORQUE[n]}\nBranch: {RAMOS[n]}\nMensagem do commit: {MSG[n]}\n\n'
            f'Onde colar: {ONDE[n]}\n\n--- copie daqui para baixo ---\n{codigo}\n--- até aqui ---\n\n'
            'Este rascunho funciona. Envie do jeito que está: a revisão existe para achar o que dá para melhorar.\n')


TEXTO_4 = f"""MELHORIA 4 - {MSG_4}   (só para grupo de quatro pessoas)

Para que serve: A supervisão compara um turno com o outro pela média.
Branch: {RAMO_4}
Mensagem do commit: {MSG_4}

São dois lugares.

1) No começo do arquivo, em cima da linha MostrarLeituras(); escreva:
MostrarMedia();

2) No fim do arquivo, embaixo de tudo, cole:

--- copie daqui para baixo ---
{R4.strip(chr(10))}
--- até aqui ---

Na tela deve aparecer, embaixo do título: Média do turno: 67,6 °C

Este rascunho funciona. Envie do jeito que está: a revisão existe para achar o que dá para melhorar.
"""


def soltos():
    d = {ALUNO / 'AT01_JogadaDeTreino' / 'plano_de_jogo.txt': PLANO, ALUNO / 'Monitor_do_Trio' / 'README.md': README, ALUNO / 'modelo_pull_request.txt': MODELO_PR,
         ALUNO / 'Monitor_do_Trio' / f'{SOL}.slnx': f'<Solution>\n  <Project Path="{SOL}/{SOL}.csproj" />\n</Solution>\n'}
    d[DEMO / 'Roteiro_da_Demonstracao.txt'] = MUDANCA_DEMO
    d[DOC / 'Grupo_de_Quatro' / 'melhoria_4.txt'] = TEXTO_4
    d.update({ALUNO / 'Melhorias' / f'melhoria_{n}.txt': texto_melhoria(n) for n in RAMOS})
    return d


def gerar():
    for pasta, (codigo, arquivos) in PROGRAMAS.items():
        c14.c13.escrever(pasta, codigo, arquivos, False)
        print('projeto:', pasta.relative_to(AULA))
    for f, texto in soltos().items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(texto, encoding='utf-8')
        print('arquivo:', f.relative_to(AULA))


# ---------------------------------------------------------------- testes do Git
def roteiro(nome, pasta, *trocas):
    r = c15.RoteiroNuvem(nome, pasta)
    r.trocas = tuple(trocas)
    return r


def quem(r, nome, email):
    r.git('config', 'user.name', nome)
    r.git('config', 'user.email', email)


def jogada_de_treino():
    """AT01, e o que acontece quando a pessoa troca de branch com uma mudança sem commit."""
    p = BUILD / 'LOG' / 'Aula18' / 'jogada'
    p.mkdir(parents=True)
    f = p / 'plano_de_jogo.txt'
    escreve = lambda t: f.write_text(t, encoding='utf-8', newline='\r\n')
    escreve(PLANO)
    r = roteiro('AT01', p)
    r.git('init')
    r.git('branch', '-M', 'main')
    quem(r, 'Ana Souza', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('commit', '-m', 'Plano de jogo da final')
    r.git('switch', '-c', 'treino-escanteio')
    r.git('branch')
    escreve(troca(PLANO, ESCANTEIO))
    r.git('status')
    r.git('add', '.')
    r.git('commit', '-m', 'Treina o escanteio no segundo poste')
    ver = lambda: r.passos.append({'comando': 'type plano_de_jogo.txt', 'codigo_saida': 0, 'saida': f.read_text(encoding='utf-8').rstrip()})
    r.git('switch', 'main'), ver()
    r.git('switch', 'treino-escanteio'), ver()
    r.git('switch', 'main')
    r.git('merge', 'treino-escanteio'), ver()
    r.git('branch', '-d', 'treino-escanteio')
    r.git('log', '--oneline')
    r.git('branch')
    # o treino que não deu certo: ninguém junta, e a main nem fica sabendo
    n = len(r.passos)
    r.git('switch', '-c', 'treino-lateral')
    escreve(troca(PLANO, ESCANTEIO, LATERAL))
    r.git('add', '.')
    r.git('commit', '-m', 'Treina a Bia na lateral')
    r.git('switch', 'main'), ver()
    r.git('branch', '-d', 'treino-lateral', checar=False)
    r.git('branch', '-D', 'treino-lateral')
    treino_ruim, r.passos = r.passos[n:], r.passos[:n]
    # erros comuns
    e = roteiro('erros', p)
    e.git('switch', 'mian', checar=False)
    e.git('switch', '-c', 'main', checar=False)
    e.git('merge', 'treino-escanteio', checar=False)
    e.git('switch', '-c', 'treino-falta')
    escreve(troca(PLANO, ESCANTEIO, ('Falta: Nina chuta direto', 'Falta: ensaiada')))
    e.git('switch', 'main')                                     # a mudança sem commit vai junto
    e.git('switch', 'treino-falta')
    e.git('commit', '-am', 'Treina a falta ensaiada')
    escreve(troca(PLANO, ESCANTEIO, ('Falta: Nina chuta direto', 'Falta: outra')))
    e.git('switch', 'main', checar=False)                       # agora o Git recusa: a troca apagaria a mudança
    return {'certo': r.passos, 'treino_que_nao_deu': treino_ruim, 'erros': e.passos}


def _gravar(pasta, codigo):
    (pasta / SOL / 'Program.cs').write_text(codigo, encoding='utf-8-sig', newline='\r\n')


def _repositorio(pasta):
    """O repositório do trio, como a Pessoa 1 cria a partir da pasta do material."""
    pasta.mkdir(parents=True)
    c14.c13.escrever(pasta / SOL, BASE, {ARQ: CSV}, False)
    for f, t in soltos().items():
        if f.parent.name == 'Monitor_do_Trio':
            (pasta / f.name).write_text(t, encoding='utf-8')
    c5.gitignore_dotnet(pasta)
    _gravar(pasta, BASE)
    r = roteiro('trio', pasta)
    r.git('init')
    r.git('branch', '-M', 'main')
    quem(r, 'Pessoa 1', 'pessoa1@example.com')
    r.git('add', '.')
    r.git('commit', '-m', 'Monitor do trio: ponto de partida')
    r.git('ls-files')
    return r


def todas_as_ordens(quatro=False):
    """As melhorias (três, ou quatro) juntam sem conflito em qualquer ordem, com o rascunho e com a versão revisada."""
    p = BUILD / ('ordens4' if quatro else 'ordens') / REPO
    r = _repositorio(p)
    ras, rev = {**RASCUNHO, 4: RASCUNHO_4}, {**REVISADA, 4: REVISADA_4}
    ramos = {**RAMOS, **({4: RAMO_4} if quatro else {})}
    for n, ramo in ramos.items():
        r.git('switch', '-c', ramo, 'main')
        _gravar(p, versao(ras[n]))
        r.git('commit', '-am', {**MSG, 4: MSG_4}[n])
        r.git('tag', f'rascunho-{n}')
        _gravar(p, versao(rev[n]))
        r.git('commit', '-am', {**MSG_REV, 4: MSG_REV_4}[n])
    def lido():
        return (p / SOL / 'Program.cs').read_text(encoding='utf-8-sig')
    juntas = 0
    for final, nome in ((versao(*[rev[n] for n in ramos]), lambda n: ramos[n]), (versao(*[ras[n] for n in ramos]), lambda n: f'rascunho-{n}')):
        for ordem in itertools.permutations(ramos):
            r.git('switch', '--detach', 'main')
            for n in ordem:
                r.git('merge', '--no-ff', '-m', f'junta {n}', nome(n))
            assert lido() == final, ordem
            juntas += 1
    return juntas


def um_computador():
    """Plano sem internet: as três branches num computador só, com a revisão no git diff e no papel."""
    p = BUILD / 'LOG' / 'Aula18' / REPO
    r = _repositorio(p)
    n0 = len(r.passos)
    for n, ramo in RAMOS.items():
        r.git('switch', '-c', ramo, 'main')
        _gravar(p, versao(RASCUNHO[n]))
        r.git('add', '.')
        r.git('commit', '-m', MSG[n])
    r.git('switch', 'main')
    r.git('diff', 'main...melhoria-titulo')
    r.git('switch', 'melhoria-titulo')
    _gravar(p, versao(REVISADA[1]))
    r.git('add', '.')
    r.git('commit', '-m', MSG_REV[1])
    r.git('switch', 'main')
    for ramo in RAMOS.values():
        r.git('merge', '--no-edit', ramo)
    r.git('log', '--oneline', '--graph')
    return r.passos[n0:]


def dois_computadores():
    """O que acontece quando alguém esquece de criar a branch, ou envia direto para a main."""
    base = BUILD / 'dois'
    nuvem, um, dois = base / 'nuvem.git', base / 'um', base / 'dois'
    _repositorio(um)
    c5.git(base, 'init', '--bare', '-b', 'main', str(nuvem))
    url = tuple((str(x), f'https://github.com/{c15.USUARIO}/{REPO}.git') for x in (nuvem, nuvem.as_posix()))
    a = roteiro('um', um, *url)
    a.git('remote', 'add', 'origin', str(nuvem))
    a.git('push', '-u', 'origin', 'main')
    c5.git(base, 'clone', str(nuvem), str(dois))
    b = roteiro('dois', dois, *url)
    quem(b, 'Pessoa 2', 'pessoa2@example.com')
    # a Pessoa 1 grava na main, sem querer, e tira o commit de lá só criando a branch
    n = len(a.passos)
    _gravar(um, versao(RASCUNHO[1]))
    a.git('commit', '-am', MSG[1])
    a.git('switch', '-c', RAMOS[1])
    a.git('push', checar=False)
    a.git('push', '-u', 'origin', RAMOS[1])
    # o site junta (aqui, um clone faz esse papel) e a main dela recebe sem problema
    s = base / 'site'
    c5.git(base, 'clone', str(nuvem), str(s))
    c5.git(s, '-c', 'user.name=Site', '-c', 'user.email=site@example.com', 'merge', '--no-ff', '-m', f'Merge pull request #1 from {c15.USUARIO}/{RAMOS[1]}', f'origin/{RAMOS[1]}')
    c5.git(s, 'push')
    a.git('switch', 'main')
    a.git('pull')
    # a Pessoa 2 mudou o arquivo na main, sem commit: o switch -c leva a mudança junto
    _gravar(dois, versao(RASCUNHO[2]))
    b.git('switch', '-c', RAMOS[2])
    b.git('status')
    b.git('add', '.')
    b.git('commit', '-m', MSG[2])
    b.git('push', '-u', 'origin', RAMOS[2])
    # a Pessoa 1 revisa a Pessoa 2 e quer executar o código dela
    n_ver = len(a.passos)
    a.git('fetch')
    a.git('switch', RAMOS[2])
    assert (um / SOL / 'Program.cs').read_text(encoding='utf-8-sig') == versao(RASCUNHO[2])
    a.git('switch', 'main')
    ver, a.passos = a.passos[n_ver:], a.passos[:n_ver]
    b.git('switch', 'main')
    b.git('pull')
    b.git('pull')
    # e, se ela tentasse gravar na main antes de trazer, seria a recusa da Aula 17
    return {'um': a.passos[n:], 'dois': b.passos[2:], 'ver_o_do_colega': ver}


def testar():
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    t0 = time.time()
    c14.BUILD, c14.CASOS = BUILD, {}
    if BUILD.exists():
        c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
             'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(8) as ex:
        provas = {k: ex.submit(f) for k, f in (('at01', jogada_de_treino), ('ordens', todas_as_ordens), ('ordens_4', lambda: todas_as_ordens(True)), ('um_computador', um_computador), ('dois_computadores', dois_computadores))}
        for n, r in ex.map(c14.um_programa, codigos.items()):
            dados['programas'][n] = r
            assert r['build_ok'] and not r['avisos_erros'], (n, r)
            print(f'--- {n}\n{r["execucoes"][0]["tela"]}')
        dados.update({k: f.result() for k, f in provas.items()})
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    tela = lambda n: dados['programas'][n]['execucoes'][0]['tela']
    assert tela('Rascunhos_juntos') == tela('MonitorDoTrio_revisado')     # a revisão não muda o que o programa mostra
    assert 'Média do turno: 67,6 °C' in tela('Quatro_juntas') and tela('Quatro_rascunho_11') != tela('Quatro_revisada_11')
    for k in ('at01', 'dois_computadores'):
        for parte, passos in dados[k].items():
            print(f'##### {k} {parte}')
            for p in passos:
                print('>', p['comando'], f'[{p["codigo_saida"]}]\n' + p['saida'])
    print('##### um computador')
    for p in dados['um_computador']:
        print('>', p['comando'], f'[{p["codigo_saida"]}]\n' + p['saida'])
    print(f'{len(codigos)} programas; {dados["ordens"]} ordens de junção com três e {dados["ordens_4"]} com quatro, sem conflito; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    gerar()
    if sys.argv[1:] == ['testar']:
        testar()
