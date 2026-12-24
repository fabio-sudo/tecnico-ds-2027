# -*- coding: utf-8 -*-
"""Gera os programas e os arquivos da Aula 19 de LOG (conflitos: provocar, entender e resolver) e testa tudo.

O conflito do trio foi preparado: a pessoa 1 acrescenta a faixa OBSERVAR em cima de `return "normal";` e a pessoa 2 troca essa linha
por `return "OK";`. As duas mudanças estão certas. A pessoa 3 mexe só no README, e essa junta sozinha. O ponto de partida é a main
que a Aula 18 deixou (as três melhorias revisadas), com o método Classificar ainda igual ao original.

Uso: python codigo_a019.py            gera os arquivos
     python codigo_a019.py testar     compila e executa tudo em build/a019 e provoca cada conflito de verdade
O caminho no GitHub (repositório privado de teste) é o de github_a019.py.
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
import codigo_a018 as c18
from codigo_a008 import troca
from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_019'
ALUNO, DOC = AULA / 'Codigo_Fonte', AULA / 'Material_do_Docente'
GAB = DOC / 'Gabaritos' / 'Codigo'
BUILD = Path(__file__).resolve().parent / 'build' / 'a019'
REPO, SOL, ARQ, CSV = c18.REPO, c18.SOL, c18.ARQ, c18.CSV

# ---------------------------------------------------------------- AT01 — duas ideias para a mesma falta (sem acentos nas linhas que mudam)
PLANO = """PLANO DE JOGO - FINAL DE DOMINGO
Goleira: Duda
Falta: Nina chuta direto
Escanteio: bola no segundo poste
Lateral: Leo
"""
FALTA = 'Falta: Nina chuta direto'
FALTA_LIA, FALTA_RUI = FALTA + ', no canto esquerdo', FALTA + ', por cima da barreira'
FALTA_OS_DOIS = FALTA + ', por cima da barreira, no canto esquerdo'

# ---------------------------------------------------------------- o Monitor do Trio: a main que a Aula 18 deixou e os três pedidos
PARTIDA = c18.FINAL
_CON, _NOR = c18._CON, '    return "normal";\n'
CONSTANTE = 'const double TemperaturaDeObservacao = 66;   // 4 °C antes do alerta\n'
BLOCO = """    if (temperatura >= TemperaturaDeObservacao)
    {
        return "OBSERVAR";
    }

"""
OK = '    return "OK";\n'
P1 = [(_CON, _CON + CONSTANTE), (_NOR, BLOCO + _NOR)]
P2 = [(_NOR, OK)]
JUNTO = troca(PARTIDA, (_CON, _CON + CONSTANTE), (_NOR, BLOCO + OK))            # as duas mudanças: é o gabarito
TABELA = """
## O que cada palavra quer dizer

| Palavra | Quando aparece |
|---|---|
| OK | abaixo de 66 °C |
| OBSERVAR | de 66 °C até menos de 70 °C |
| ALERTA | de 70 °C para cima |
"""
LEIAME = c18.README
LEIAME_3 = LEIAME + TABELA
RAMOS = {1: 'faixa-observar', 2: 'palavra-ok', 3: 'tabela-no-readme', 4: 'nome-da-linha'}
MSG = {1: 'Avisa antes do alerta', 2: 'Mostra OK no lugar de normal', 3: 'Explica as palavras no README', 4: 'Mostra o nome da linha no título'}
QUEM = {1: 'manutenção', 2: 'operação', 3: 'supervisão', 4: 'supervisão'}
PORQUE = {1: 'A manutenção quer tempo para chegar antes do alerta. De 66 °C até menos de 70 °C, a palavra deve ser OBSERVAR.',
          2: 'O painel das prensas já usa OK. Com a mesma palavra na tela, o operador não precisa traduzir.',
          3: 'Quem chega ao turno precisa saber o que cada palavra quer dizer, sem abrir o código.',
          4: 'A fábrica vai ter uma segunda linha de prensas. O título precisa dizer de qual linha é.'}
_TIT4 = ('MONITOR DO TRIO - Linha de prensas', 'MONITOR DO TRIO - Linha de prensas 1')
MSG_JUNTA = 'Junta a main: OBSERVAR e OK'

# As três saídas que perdem trabalho (para o gabarito e para o docente reconhecer na tela)
SO_A_MINHA = troca(PARTIDA, (_CON, _CON + CONSTANTE), *P2)                       # fica só o "return OK": a constante sobra
SO_A_DELE = troca(PARTIDA, *P1)                                                  # fica só o bloco e o "normal"
OS_DOIS_BLOCOS = troca(PARTIDA, (_CON, _CON + CONSTANTE), (_NOR, OK + BLOCO + _NOR))   # "aceitar os dois", com HEAD primeiro
OS_DOIS_AO_CONTRARIO = troca(PARTIDA, (_CON, _CON + CONSTANTE), (_NOR, BLOCO + _NOR + OK))

# ---------------------------------------------------------------- AT06 — o conflito que o Git não vê
RENOMEADO = JUNTO.replace('TemperaturaDeObservacao', 'LimiteDeObservacao')
CONTA = """void MostrarObservacoes()
{
    int observar = 0;   // contador

    for (int i = 1; i < linhas.Length; i++)
    {
        double temperatura = TemperaturaDaLinha(linhas[i]);

        if (temperatura >= TemperaturaDeObservacao && temperatura < TemperaturaDeAlerta)
        {
            observar = observar + 1;
        }
    }

    Console.WriteLine($"Leituras para observar: {observar}");
}
"""
_FIM = '    return Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);\n}\n'
CONTADO = troca(JUNTO, ('MostrarResumo();\nMostrarMaior();\n', 'MostrarResumo();\nMostrarMaior();\nMostrarObservacoes();\n'), (_FIM, _FIM + '\n' + CONTA))
JUNTOU_QUEBRADO = CONTADO.replace('const double TemperaturaDeObservacao', 'const double LimiteDeObservacao').replace(BLOCO, BLOCO.replace('TemperaturaDeObservacao', 'LimiteDeObservacao'))
JUNTOU_CERTO = JUNTOU_QUEBRADO.replace('TemperaturaDeObservacao', 'LimiteDeObservacao')

# ---------------------------------------------------------------- a demonstração do docente e o exemplo do Material Teórico
CANTINA = c18.CANTINA_OK
_COP = 'Console.WriteLine($"Copos de açaí: {copos}");'
COP_1, COP_2 = _COP.replace('açaí:', 'açaí de 300 ml:'), _COP.replace('açaí:', 'açaí com granola:')
COP_JUNTO = _COP.replace('açaí:', 'açaí de 300 ml com granola:')
CANTINA_1, CANTINA_2, CANTINA_JUNTA = (troca(CANTINA, (_COP, x)) for x in (COP_1, COP_2, COP_JUNTO))
RAMOS_CANTINA = {1: 'tamanho-do-copo', 2: 'copo-com-granola'}
MSG_CANTINA = {1: 'Mostra o tamanho do copo', 2: 'Mostra que vem com granola'}
MSG_JUNTA_CANTINA = 'Junta a main: tamanho e granola'
DEMO = DOC / 'Demonstracao_Cantina_do_Time'

# ---------------------------------------------------------------- AT02 — as seis cartas. (base, HEAD, a outra branch, nome da outra)
CARTAS = {
    1: dict(onde='Aviso do time', base='Treino: terça, 18h', a='Treino: terça, 18h, na quadra 2', b='Treino: terça, 18h. Levar colete', ramo='aviso-do-colete',
            qa='O ginásio trocou a quadra.', qb='Vai ter jogo-treino.', monte='Os dois cabem', fica='Treino: terça, 18h, na quadra 2. Levar colete'),
    2: dict(onde='Jogo de plataforma', base='int vidas = 3;', a='int vidas = 5;', b='int vidas = 1;', ramo='modo-campeonato',
            qa='Quem está começando perde rápido demais.', qb='O campeonato da escola é com uma vida só.', monte='Precisa perguntar', fica=''),
    3: dict(onde='Cartaz do campeonato', base='Proximo jogo: sabado', a='Próximo jogo: sábado', b='Proximo jogo: sábado', ramo='corrige-sabado',
            qa='Faltavam os acentos.', qb='Faltava o acento de sábado.', monte='Só um vale', fica='Próximo jogo: sábado'),
    4: dict(onde='Placar do vôlei', base='if (pontos > 25)', a='if (pontos >= 25)', b='if (pontos > 25 && vantagem >= 2)', ramo='regra-da-vantagem',
            qa='Com 25 pontos, o set não terminava.', qb='Faltava a regra dos dois pontos de vantagem.', monte='Os dois cabem', fica='if (pontos >= 25 && vantagem >= 2)'),
    5: dict(onde='Tela final do jogo', base='Console.WriteLine("Fim");', a='Console.WriteLine("Fim de jogo!");', b='Console.WriteLine($"Fim. Placar: {placar}");', ramo='mostra-placar',
            qa='"Fim" sozinho parecia erro.', qb='O jogador quer ver quantos pontos fez.', monte='Os dois cabem', fica='Console.WriteLine($"Fim de jogo! Placar: {placar}");'),
    6: dict(onde='Ingresso do ginásio', base='const double PrecoDoIngresso = 8.00;', a='const double PrecoDoIngresso = 9.00;', b='const double PrecoDoIngresso = 9.50;', ramo='preco-de-abril',
            qa='O preço que vale desde março.', qb='O preço que vale desde abril. Estamos em maio.', monte='Só um vale', fica='const double PrecoDoIngresso = 9.50;')}
CARTA_4 = """// Carta 4: o set termina com 25 pontos ou mais e 2 de vantagem.
int pontos = 25;
int vantagem = 3;

if (pontos >= 25 && vantagem >= 2)
{
    Console.WriteLine("Fim do set!");
}
"""
CARTA_5 = """// Carta 5: a tela final do jogo.
int placar = 1200;
Console.WriteLine($"Fim de jogo! Placar: {placar}");
"""

PROGRAMAS = {DEMO / 'Cantina': (CANTINA, {}), GAB / 'Cantina_resolvida': (CANTINA_JUNTA, {}), GAB / 'MonitorDoTrio_resolvido': (JUNTO, {ARQ: CSV}),
             GAB / 'AT06_depois_da_juncao': (JUNTOU_CERTO, {ARQ: CSV}), DOC / 'Ponto_de_Partida' / 'Monitor_do_Trio' / SOL: (PARTIDA, {ARQ: CSV})}
QUATRO = troca(PARTIDA, _TIT4)
VARIANTES = {'Pedido_1': (troca(PARTIDA, *P1), {ARQ: CSV}), 'Pedido_2': (troca(PARTIDA, *P2), {ARQ: CSV}), 'So_a_minha': (SO_A_MINHA, {ARQ: CSV}), 'So_a_dele': (SO_A_DELE, {ARQ: CSV}),
             'Os_dois_blocos': (OS_DOIS_BLOCOS, {ARQ: CSV}), 'Os_dois_ao_contrario': (OS_DOIS_AO_CONTRARIO, {ARQ: CSV}), 'Contado': (CONTADO, {ARQ: CSV}), 'Pedido_4': (QUATRO, {ARQ: CSV}),
             'Juntou_quebrado': (JUNTOU_QUEBRADO, {ARQ: CSV}), 'Cantina_1': (CANTINA_1, {}), 'Cantina_2': (CANTINA_2, {}), 'Carta_4': (CARTA_4, {}), 'Carta_5': (CARTA_5, {}),
             # quem não juntou as melhorias da Aula 18 parte do programa original: o conflito é o mesmo
             'Da_base_da_aula_18': (troca(c18.BASE, (_CON, _CON + CONSTANTE), (_NOR, BLOCO + OK)), {ARQ: CSV})}

ROTEIRO_DEMO = f"""A DEMONSTRAÇÃO DO CONFLITO - CANTINA DO TIME

Prepare ANTES da aula (Guia do Docente, seção 2): duas branches, dois pull requests, e só o primeiro juntado.

A linha das duas mudanças, na main:
{_COP}

1) Branch {RAMOS_CANTINA[1]}   (mensagem: {MSG_CANTINA[1]})
{COP_1}

2) Branch {RAMOS_CANTINA[2]}   (mensagem: {MSG_CANTINA[2]})
{COP_2}

NA AULA (E5), na branch {RAMOS_CANTINA[2]}:

git switch main
git pull
git switch {RAMOS_CANTINA[2]}
git merge main

A linha resolvida, com as duas informações:
{COP_JUNTO}

git add .
git commit -m "{MSG_JUNTA_CANTINA}"
git push
"""


def texto_pedido(n):
    cab = f'PEDIDO {n} - {MSG[n]}   (quem pediu: a {QUEM[n]})\n\nPor que: {PORQUE[n]}\nBranch: {RAMOS[n]}\nMensagem do commit: {MSG[n]}\n\n'
    corpo = {1: f"""Arquivo: Program.cs. São dois lugares.

1) No começo do arquivo, embaixo da linha da TemperaturaDeAlerta, cole:

{CONSTANTE}
2) No método Classificar, em cima da linha   return "normal";   cole:

{BLOCO}Para conferir: a P-07 na hora 2 (69,5 °C) deve mostrar OBSERVAR.
""", 2: """Arquivo: Program.cs. É uma linha só, no método Classificar.

Troque     return "normal";
por        return "OK";

Para conferir: a P-03 na hora 1 (62,0 °C) deve mostrar OK.
""", 3: f"""Arquivo: README.md, na pasta do repositório. Abra no Bloco de Notas.

No fim do arquivo, embaixo de tudo, cole:

--- copie daqui para baixo ---
{TABELA.strip(chr(10))}
--- até aqui ---

Para conferir: no site, na sua branch, a tabela aparece montada embaixo dos arquivos.
""", 4: f"""Arquivo: Program.cs. É uma linha só, no método MostrarTitulo.

Troque     {_TIT4[0]}
por        {_TIT4[1]}

Para conferir: o título mostra "Linha de prensas 1".
"""}[n]
    return cab + corpo


EXTRA = f"""PARA A ATIVIDADE 6 - O conflito que o Git não vê

Cole na branch conta-observar.

1) No começo do arquivo, embaixo da última chamada (MostrarMaior();), escreva:
MostrarObservacoes();

2) No fim do arquivo, embaixo de tudo, cole:

--- copie daqui para baixo ---
{CONTA.strip(chr(10))}
--- até aqui ---

Na tela deve aparecer, no fim: Leituras para observar: 4
"""
PARECER = {
    '1_o_que_aconteceu.md': """# 1. O que aconteceu

(Pessoa 1. De 6 a 10 linhas. Conte fatos, com o dia. Não procure culpado.)

## Os fatos

Na segunda-feira, ...

## As causas

- Causa técnica: ...
- Causa de combinação entre as pessoas: ...

## O prejuízo

Durante ... dias, ...
""",
    '2_o_que_a_empresa_mudou.md': """# 2. O que a empresa mudou

(Pessoa 2. De 6 a 10 linhas. Use as três medidas do caso e os resultados dos três meses.)

## As três medidas

1. ...
2. ...
3. ...

## O resultado

Em três meses, ...

## A nossa opinião

Concordamos com ..., porque ...
Mudaríamos ..., porque ...
""",
    '3_o_que_nos_vivemos.md': """# 3. O que nós vivemos

(Pessoa 3. De 6 a 10 linhas. Só o que o trio fez de verdade, com números.)

## O que fizemos

Em duas aulas, abrimos ... pull requests e juntamos ...

## O conflito

Duas pessoas mudaram ...
Resolvemos assim: ...

## O que aprendemos para a equipe

- ...
""",
    'leia_primeiro.txt': """RASCUNHO DO PARECER TÉCNICO

Hoje (Aula 19): cada pessoa do trio escreve uma parte, num arquivo só dela. Arquivos diferentes não dão conflito.

  Pessoa 1: 1_o_que_aconteceu.md         (use o Quadro de análise da Aula 17, partes 1 e 2)
  Pessoa 2: 2_o_que_a_empresa_mudou.md   (use o Quadro, parte 3, e o caso, seções 4 e 5)
  Pessoa 3: 3_o_que_nos_vivemos.md       (use o repositório do trio e este caderno)

Na Aula 20: a comparação dos três serviços, a recomendação e as fontes (partes 4 a 6), a revisão e o acordo de trabalho.

Apague as linhas entre parênteses quando terminar.
"""}


def soltos():
    p = DOC / 'Ponto_de_Partida' / 'Monitor_do_Trio'
    d = {ALUNO / 'AT01_DuasIdeias' / 'plano_de_jogo.txt': PLANO, ALUNO / 'pedido_extra_AT06.txt': EXTRA, DEMO / 'Roteiro_da_Demonstracao.txt': ROTEIRO_DEMO,
         p / 'README.md': LEIAME, p / f'{SOL}.slnx': f'<Solution>\n  <Project Path="{SOL}/{SOL}.csproj" />\n</Solution>\n', DOC / 'Grupo_de_Quatro' / 'pedido_4.txt': texto_pedido(4)}
    d.update({ALUNO / 'Pedidos' / f'pedido_{n}.txt': texto_pedido(n) for n in (1, 2, 3)})
    d.update({ALUNO / 'parecer' / f: t for f, t in PARECER.items()})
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
def _ver(r, f, comando=None):
    r.passos.append({'comando': comando or f'type {f.name}', 'codigo_saida': 0, 'saida': f.read_text(encoding='utf-8-sig').replace('\r\n', '\n').rstrip()})


def duas_ideias():
    """AT01: o conflito resolvido (Partes A e B), a desistência (Parte C) e os erros mais prováveis."""
    p = BUILD / 'LOG' / 'Aula19' / 'ideias'
    p.mkdir(parents=True)
    f = p / 'plano_de_jogo.txt'
    escreve = lambda t: f.write_text(t, encoding='utf-8', newline='\r\n')
    plano = lambda falta=FALTA, lateral='Lateral: Leo': PLANO.replace(FALTA, falta).replace('Lateral: Leo', lateral)
    escreve(PLANO)
    r = c18.roteiro('AT01', p)
    r.git('init')
    r.git('branch', '-M', 'main')
    c18.quem(r, 'Ana Souza', 'ana.souza@example.com')
    r.git('add', '.')
    r.git('commit', '-m', 'Plano de jogo da final')
    r.git('switch', '-c', 'ideia-da-lia')
    escreve(plano(FALTA_LIA))
    r.git('add', '.')
    r.git('commit', '-m', 'Falta no canto esquerdo')
    r.git('switch', 'main')
    escreve(plano(FALTA_RUI))
    r.git('add', '.')
    r.git('commit', '-m', 'Falta por cima da barreira')
    r.git('merge', 'ideia-da-lia', checar=False)
    assert r.passos[-1]['codigo_saida'] == 1
    r.git('status')
    _ver(r, f)
    n = len(r.passos)
    # erros prováveis, com o conflito aberto
    r.git('commit', '-m', 'Junta', checar=False)
    r.git('switch', 'ideia-da-lia', checar=False)
    r.git('merge', 'ideia-da-lia', checar=False)
    erros, r.passos = r.passos[n:], r.passos[:n]
    escreve(plano(FALTA_OS_DOIS))
    _ver(r, f)
    r.git('add', '.')
    r.git('status')
    r.git('commit', '-m', 'Junta as duas ideias da falta')
    r.git('log', '--oneline', '--graph')
    certo = r.passos
    # Parte C: duas escalações para uma vaga
    r.passos = []
    r.git('switch', '-c', 'ideia-do-caio')
    escreve(plano(FALTA_OS_DOIS, 'Lateral: Bia'))
    r.git('commit', '-am', 'Bia na lateral')
    r.git('switch', 'main')
    escreve(plano(FALTA_OS_DOIS, 'Lateral: Davi'))
    r.git('commit', '-am', 'Davi na lateral')
    r.git('merge', 'ideia-do-caio', checar=False)
    _ver(r, f)
    r.git('merge', '--abort')
    r.git('status')
    _ver(r, f)
    desistir = r.passos
    # o que acontece com quem dá o add com as marcas ainda no arquivo: o Git aceita
    r.passos = []
    r.git('merge', 'ideia-do-caio', checar=False)
    r.git('add', '.')
    r.git('commit', '-m', 'Junta sem ler')
    _ver(r, f)
    r.git('merge', '--abort', checar=False)
    marcas = r.passos
    return {'certo': certo, 'erros': erros, 'desistir': desistir, 'com_as_marcas': marcas}


def _partida(pasta, codigo=None):
    """O repositório do trio como a Aula 18 deixou: a main com as três melhorias."""
    r = c18._repositorio(pasta)
    c18._gravar(pasta, codigo or PARTIDA)
    if r.git('status', '--short').stdout:
        r.git('commit', '-am', 'As três melhorias da Aula 18')
    return r


def _ramos(r, p, codigo=None, quatro=False):
    base = codigo or PARTIDA
    for n in (1, 2, 3, *((4,) if quatro else ())):
        r.git('switch', '-c', RAMOS[n], 'main')
        if n == 3:
            (p / 'README.md').write_text(LEIAME_3, encoding='utf-8')
        else:
            c18._gravar(p, troca(base, *{1: P1, 2: P2, 4: [_TIT4]}[n]))
        r.git('commit', '-am', MSG[n])
    r.git('switch', 'main')


def ordens():
    """Em qualquer ordem de junção, só o encontro da 1 com a 2 dá conflito, e a solução é a mesma. Vale para a main revisada, a de rascunhos e a original."""
    total = 0
    for k, base in enumerate((PARTIDA, c18.RASCUNHOS_JUNTOS, c18.BASE)):
        for quatro in ((False, True) if k == 0 else (False,)):
            p = BUILD / 'ordens' / f'{k}{int(quatro)}' / REPO
            r = _partida(p, base)
            _ramos(r, p, base, quatro)
            certo = troca(base, (_CON, _CON + CONSTANTE), (_NOR, BLOCO + OK), *([_TIT4] if quatro else []))
            for ordem in itertools.permutations((1, 2, 3, 4) if quatro else (1, 2, 3)):
                r.git('switch', '--detach', 'main')
                for i, n in enumerate(ordem):
                    m = r.git('merge', '--no-ff', '-m', f'junta {n}', RAMOS[n], checar=False)
                    esperado = n in (1, 2) and (3 - n) in ordem[:i]
                    assert (m.returncode == 1) == esperado, (ordem, n, m.stdout)
                    if esperado:
                        c18._gravar(p, certo if (not quatro or 4 in ordem[:i]) else troca(base, (_CON, _CON + CONSTANTE), (_NOR, BLOCO + OK)))
                        r.git('commit', '-am', MSG_JUNTA)
                assert (p / SOL / 'Program.cs').read_text(encoding='utf-8-sig') == certo, ordem
                assert '## O que cada palavra' in (p / 'README.md').read_text(encoding='utf-8')
                total += 1
    return total


def tres_computadores():
    """AT03 e AT04 com três computadores e uma pasta no lugar do GitHub: cada pessoa resolve na sua branch, e a da pessoa 2 é a que entra."""
    base = BUILD / 'tres'
    nuvem = base / 'nuvem.git'
    _partida(base / 'p1')
    c5.git(base, 'init', '--bare', '-b', 'main', str(nuvem))
    url = tuple((str(x), f'https://github.com/{c15.USUARIO}/{REPO}.git') for x in (nuvem, nuvem.as_posix(), nuvem.with_suffix('')))
    r = {1: c18.roteiro('p1', base / 'p1', *url)}
    r[1].git('remote', 'add', 'origin', str(nuvem))
    r[1].git('push', '-u', 'origin', 'main')
    for n, nome in ((2, 'Bruno Lima'), (3, 'Carla Dias')):
        c5.git(base, 'clone', str(nuvem), str(base / f'p{n}'))
        r[n] = c18.roteiro(f'p{n}', base / f'p{n}', *url)
        c18.quem(r[n], nome, nome.split()[0].lower() + '@example.com')
    for n in r:
        r[n].passos = []
        r[n].git('switch', 'main')
        r[n].git('pull')
        r[n].git('switch', '-c', RAMOS[n])
        if n == 3:
            (base / 'p3' / 'README.md').write_text(LEIAME_3, encoding='utf-8')
        else:
            c18._gravar(base / f'p{n}', troca(PARTIDA, *{1: P1, 2: P2}[n]))
        r[n].git('add', '.')
        r[n].git('commit', '-m', MSG[n])
        r[n].git('push', '-u', 'origin', RAMOS[n])
    s = base / 'site'
    c5.git(base, 'clone', str(nuvem), str(s))
    site = lambda n: (c5.git(s, 'fetch'), c5.git(s, '-c', 'user.name=Site', '-c', 'user.email=site@example.com', 'merge', '--no-ff', '-m', f'Merge pull request #{n} from {c15.USUARIO}/{RAMOS[n]}', f'origin/{RAMOS[n]}'), c5.git(s, 'push'))
    site(1), site(3)
    prog = lambda n: base / f'p{n}' / SOL / 'Program.cs'
    for n in r:
        r[n].git('switch', 'main')
        r[n].git('pull')
        r[n].git('switch', RAMOS[2])
        if n != 2:
            r[n].git('switch', '-c', f'resolucao-{n}')
        r[n].git('merge', 'main', checar=False)
        assert r[n].passos[-1]['codigo_saida'] == 1, (n, r[n].passos[-5:])
    for n in r:                    # só agora alguém envia: se a pessoa 2 enviasse antes, os outros dois receberiam o conflito já resolvido
        r[n].git('status')
        com_marcas = prog(n).read_text(encoding='utf-8-sig')
        c18._gravar(base / f'p{n}', JUNTO)
        r[n].git('add', '.')
        r[n].git('status')
        r[n].git('commit', '-m', MSG_JUNTA)
        r[n].git('log', '--oneline', '--graph', '-6')
        r[n].git('push', *(() if n == 2 else ('-u', 'origin', f'resolucao-{n}')))
    site(2)
    for n in r:
        r[n].git('switch', 'main')
        r[n].git('pull')
        assert prog(n).read_text(encoding='utf-8-sig') == JUNTO
        r[n].git('log', '--oneline', '--graph', '-9')
        r[n].git('branch', '-d', RAMOS[2], checar=False)
        if n != 2:
            r[n].git('branch', '-d', f'resolucao-{n}', checar=False)
    # a parte do parecer de cada um: arquivos diferentes, branches diferentes
    for n, arq in zip(r, PARECER):
        r[n].git('switch', '-c', f'parecer-{n}')
        (base / f'p{n}' / 'parecer').mkdir()
        (base / f'p{n}' / 'parecer' / arq).write_text(PARECER[arq], encoding='utf-8')
        r[n].git('add', '.')
        r[n].git('commit', '-m', f'Rascunho do parecer: parte {n}')
        r[n].git('push', '-u', 'origin', f'parecer-{n}')
    c5.git(s, 'fetch')
    for n in r:
        c5.git(s, '-c', 'user.name=Site', '-c', 'user.email=site@example.com', 'merge', '--no-ff', '-m', f'parecer {n}', f'origin/parecer-{n}')
    assert len(list((s / 'parecer').glob('*.md'))) == 3
    return {'com_marcas': com_marcas, **{f'pessoa_{n}': r[n].passos for n in r}}


def um_computador():
    """Plano sem internet: cada aluno, sozinho, com as três branches no próprio computador."""
    p = BUILD / 'LOG' / 'Aula19' / REPO
    r = _partida(p)
    n0 = len(r.passos)
    _ramos(r, p)
    r.git('merge', '--no-edit', RAMOS[1])
    r.git('merge', '--no-edit', RAMOS[3])
    r.git('switch', RAMOS[2])
    r.git('merge', 'main', checar=False)
    assert r.passos[-1]['codigo_saida'] == 1
    c18._gravar(p, JUNTO)
    r.git('add', '.')
    r.git('commit', '-m', MSG_JUNTA)
    r.git('switch', 'main')
    r.git('merge', RAMOS[2])
    r.git('log', '--oneline', '--graph')
    return r.passos[n0:]


def invisivel():
    """AT06: juntou sem conflito e não compila."""
    p = BUILD / 'at06' / REPO
    r = _partida(p, JUNTO)
    n0 = len(r.passos)
    r.git('switch', '-c', 'nome-do-limite', 'main')
    c18._gravar(p, RENOMEADO)
    r.git('commit', '-am', 'Renomeia o limite de observar')
    r.git('switch', '-c', 'conta-observar', 'main')
    c18._gravar(p, CONTADO)
    r.git('commit', '-am', 'Conta as leituras para observar')
    r.git('switch', '-c', 'treino-juncao', 'main')
    r.git('merge', 'nome-do-limite')
    r.git('merge', '--no-edit', 'conta-observar')
    assert (p / SOL / 'Program.cs').read_text(encoding='utf-8-sig') == JUNTOU_QUEBRADO
    return r.passos[n0:]


def cartas():
    """Cada carta da AT02 é um conflito de verdade: o bloco com as marcas sai do Git."""
    d = {}
    for n, c in CARTAS.items():
        p = BUILD / 'cartas' / str(n)
        p.mkdir(parents=True)
        f = p / 'arquivo.txt'
        grava = lambda t: f.write_text(f'// começo\n\n{t}\n\n// fim\n', encoding='utf-8')
        r = c18.roteiro(f'carta{n}', p)
        grava(c['base'])
        r.git('init')
        r.git('branch', '-M', 'main')
        c18.quem(r, 'Ana Souza', 'ana.souza@example.com')
        r.git('add', '.')
        r.git('commit', '-m', 'base')
        r.git('switch', '-c', c['ramo'])
        grava(c['b'])
        r.git('commit', '-am', 'b')
        r.git('switch', 'main')
        grava(c['a'])
        r.git('commit', '-am', 'a')
        r.git('merge', c['ramo'], checar=False)
        t = f.read_text(encoding='utf-8')
        d[n] = t[t.index('<<<<<<<'):t.index('\n\n// fim')]
        assert d[n] == f"<<<<<<< HEAD\n{c['a']}\n=======\n{c['b']}\n>>>>>>> {c['ramo']}", d[n]
    return d


def cantina():
    p = BUILD / 'LOG' / 'cantina-do-time'
    p.mkdir(parents=True)
    grava = lambda c: (p / 'Cantina' / 'Program.cs').write_text(c, encoding='utf-8-sig', newline='\r\n')
    c14.c13.escrever(p / 'Cantina', CANTINA, {}, False)
    grava(CANTINA)
    c5.gitignore_dotnet(p)
    r = c18.roteiro('cantina', p)
    r.git('init')
    r.git('branch', '-M', 'main')
    c18.quem(r, 'Bruno Lima', 'bruno.lima@example.com')
    r.git('add', '.')
    r.git('commit', '-m', 'Cantina do time')
    n0 = len(r.passos)
    for n, c in ((1, CANTINA_1), (2, CANTINA_2)):
        r.git('switch', '-c', RAMOS_CANTINA[n], 'main')
        grava(c)
        r.git('commit', '-am', MSG_CANTINA[n])
    r.git('switch', 'main')
    r.git('merge', '--no-edit', RAMOS_CANTINA[1])
    r.git('switch', RAMOS_CANTINA[2])
    r.git('merge', 'main', checar=False)
    r.git('status')
    _ver(r, p / 'Cantina' / 'Program.cs')
    r.git('diff')
    grava(CANTINA_JUNTA)
    r.git('add', '.')
    r.git('commit', '-m', MSG_JUNTA_CANTINA)
    r.git('log', '--oneline', '--graph')
    return r.passos[n0:]


def compilar_com_marcas(nome, codigo):
    d = BUILD / 'programas' / nome
    c14.c13.escrever(d, codigo, {ARQ: CSV} if ARQ in codigo else {}, False)
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=d, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return sorted({l.split('Program.cs')[1].split(' [')[0] for l in b.stdout.splitlines() if ': error ' in l or ': warning ' in l})


def testar():
    codigos = {**{p.name: c for p, c in PROGRAMAS.items()}, **VARIANTES}
    t0 = time.time()
    c14.BUILD, c14.CASOS = BUILD, {}
    if BUILD.exists():
        c5._apagar(BUILD)
    BUILD.mkdir(parents=True)
    dados = {'git_versao': c5.git(BUILD, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
             'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    com_aviso = {'So_a_minha', 'Os_dois_blocos', 'Os_dois_ao_contrario'}
    with ThreadPoolExecutor(8) as ex:
        provas = {f.__name__: ex.submit(f) for f in (duas_ideias, ordens, tres_computadores, um_computador, invisivel, cartas, cantina)}
        for n, r in ex.map(c14.um_programa, codigos.items()):
            dados['programas'][n] = r
            print(f'--- {n} {r["avisos_erros"]}\n{r["execucoes"][0]["tela"] if r["build_ok"] else "NÃO COMPILA"}')
            assert r['build_ok'] == (n != 'Juntou_quebrado') and bool(r['avisos_erros']) == (n in com_aviso or n == 'Juntou_quebrado'), (n, r)
        dados.update({k: f.result() for k, f in provas.items()})
    marcas = dados['tres_computadores']['com_marcas'].replace('\r\n', '\n')
    dados['erros_com_marcas'] = {'monitor': compilar_com_marcas('Com_marcas', marcas), 'cantina': compilar_com_marcas('Cantina_marcas', next(p['saida'] for p in dados['cantina'] if p['comando'].startswith('type')))}
    (BUILD / 'execucoes.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    tela = lambda n: dados['programas'][n]['execucoes'][0]['tela']
    assert [sum(l.split('°C')[1].strip().startswith(w) for l in tela('MonitorDoTrio_resolvido').splitlines() if 'hora' in l) for w in ('OK', 'OBSERVAR', 'ALERTA')] == [4, 4, 4]
    assert tela('AT06_depois_da_juncao').rstrip().endswith('Leituras para observar: 4') and 'OBSERVAR' not in tela('Os_dois_blocos') and 'OK' not in tela('Os_dois_ao_contrario')
    print('com as marcas:', json.dumps(dados['erros_com_marcas'], ensure_ascii=False, indent=1))
    print('##### o trecho com as marcas\n' + marcas[marcas.index('string Classificar('):marcas.index('double TemperaturaDaLinha')])
    for k in ('duas_ideias', 'tres_computadores', 'um_computador', 'invisivel', 'cantina'):
        for parte, passos in (dados[k].items() if isinstance(dados[k], dict) else ((k, dados[k]),)):
            if isinstance(passos, list):
                print(f'##### {k} {parte}')
                for p in passos:
                    print('>', p['comando'], f'[{p["codigo_saida"]}]\n' + p['saida'])
    print(f'{len(codigos)} programas; {dados["ordens"]} ordens de junção; 6 cartas; {time.time() - t0:.0f} s')


if __name__ == '__main__':
    gerar()
    if sys.argv[1:] == ['testar']:
        testar()
