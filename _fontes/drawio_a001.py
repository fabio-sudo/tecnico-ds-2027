# -*- coding: utf-8 -*-
"""Gera os arquivos .drawio da Aula 1 de LOG (v0.2): exemplos resolvidos, arquivos iniciais das atividades e soluções.

Diagrama de passos (Aula 1): caixas em sequência, com Início e Fim. Os símbolos oficiais de fluxograma entram na Aula 2.
Abre no draw.io (app.diagrams.net ou aplicativo de computador). Uso: python drawio_a001.py
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

from estilo import RAIZ
import sa1_dados as sd

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_001'
ALUNO = AULA / 'Atividades' / 'drawio'
GABARITO = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'

EST_TERM = ('ellipse;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;fontSize=16;fontStyle=1;')
EST_PASSO = ('rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=15;')
EST_SETA = 'endArrow=classic;html=1;rounded=0;strokeWidth=2;strokeColor=#333333;'
EST_TITULO = 'text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=15;fontStyle=1;fontColor=#0B3C73;'
EST_NOTA = ('text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=13;fontColor=#333333;'
            'fillColor=#FFF4D6;strokeColor=#E8B04B;spacing=8;')

LARG, ALT, PASSO_Y, X0 = 260, 56, 90, 140


def _celula(i, valor, estilo, x, y, w, h):
    return (f'<mxCell id="c{i}" value="{escape(valor, {chr(34): "&quot;"})}" style="{estilo}" vertex="1" parent="1">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def _seta(i, a, b):
    return (f'<mxCell id="e{i}" style="{EST_SETA}" edge="1" parent="1" source="c{a}" target="c{b}">'
            f'<mxGeometry relative="1" as="geometry"/></mxCell>')


def _arquivo(nome_pagina, celulas):
    corpo = ''.join(celulas)
    return ('<mxfile host="drawio" type="device">'
            f'<diagram id="aula1" name="{escape(nome_pagina)}">'
            '<mxGraphModel dx="900" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
            'fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0"><root>'
            '<mxCell id="0"/><mxCell id="1" parent="0"/>' + corpo + '</root></mxGraphModel></diagram></mxfile>')


def sequencia(titulo, passos, nota=None):
    """Diagrama resolvido: Início, passos ligados por setas, Fim."""
    cel, y = [], 20
    cel.append(_celula(100, titulo, EST_TITULO, 40, y, 520, 30))
    y += 50
    itens = ['Início'] + passos + ['Fim']
    for i, txt in enumerate(itens):
        term = i in (0, len(itens) - 1)
        w = 140 if term else LARG
        cel.append(_celula(i, txt, EST_TERM if term else EST_PASSO, X0 + (LARG - w) / 2, y, w, ALT))
        y += PASSO_Y
    cel += [_seta(i, i, i + 1) for i in range(len(itens) - 1)]
    if nota:
        cel.append(_celula(101, nota, EST_NOTA, 40, y, 520, 70))
    return _arquivo(titulo, cel)


def embaralhado(titulo, instrucao, passos, semente, com_inicio_fim=True):
    """Arquivo inicial: caixas soltas, sem setas, fora de ordem. O aluno organiza e liga."""
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 620, 30), _celula(101, instrucao, EST_NOTA, 40, 60, 620, 60)]
    caixas = list(passos)
    random.Random(semente).shuffle(caixas)
    for k, txt in enumerate(caixas):
        col, lin = k % 2, k // 2
        cel.append(_celula(k, txt, EST_PASSO, 40 + col * 330, 150 + lin * 90, LARG, ALT))
    if com_inicio_fim:
        y = 150 + ((len(caixas) + 1) // 2) * 90 + 20
        cel.append(_celula(50, 'Início', EST_TERM, 100, y, 140, ALT))
        cel.append(_celula(51, 'Fim', EST_TERM, 430, y, 140, ALT))
    return _arquivo(titulo, cel)


def so_inicio_fim(titulo, instrucao):
    cel = [_celula(100, titulo, EST_TITULO, 40, 20, 620, 30), _celula(101, instrucao, EST_NOTA, 40, 60, 620, 80),
           _celula(0, 'Início', EST_TERM, X0 + (LARG - 140) / 2, 170, 140, ALT),
           _celula(1, 'Fim', EST_TERM, X0 + (LARG - 140) / 2, 620, 140, ALT)]
    return _arquivo(titulo, cel)


ESCOVAR = ['Pegar a escova de dentes', 'Colocar pasta na escova', 'Escovar os dentes por 2 minutos',
           'Enxaguar a boca com água', 'Lavar e guardar a escova']
CAFE = ['Ferver 500 ml de água', 'Colocar o filtro de papel no suporte', 'Colocar 4 colheres de pó no filtro',
        'Despejar a água quente sobre o pó', 'Esperar a água passar pelo filtro', 'Servir o café na xícara']
DOIS_TURNOS = ['Ler as peças produzidas no turno A', 'Ler as peças produzidas no turno B',
               'Calcular total = turno A + turno B', 'Mostrar o total de peças']
PECAS_BOAS = ['Ler as peças produzidas', 'Ler as peças refugadas',
              'Calcular peças boas = produzidas − refugadas', 'Mostrar as peças boas']
REFUGO_EXTRA = ['Calcular percentual de refugo = refugadas ÷ produzidas × 100', 'Mostrar o percentual de refugo']

f = sd.FICHA_AULA1
PENALTI = ['Colocar a bola na marca do pênalti', 'Dar 4 passos para trás', 'Escolher o canto do gol',
           'Esperar o apito do árbitro', 'Correr até a bola', 'Chutar no canto escolhido']
VIDEOGAME = ['Ligar o console e a TV', 'Pegar o controle', 'Abrir o jogo', 'Escolher o modo de jogo',
             'Escolher o time ou o personagem', 'Apertar o botão para começar a partida']

ARQUIVOS = {
    # Material de apoio do aluno (exemplos resolvidos e arquivos iniciais)
    ALUNO / 'Exemplo_Escovar_os_Dentes.drawio': sequencia(
        'Exemplo resolvido: escovar os dentes', ESCOVAR,
        'Exemplo montado pelo docente na E5. Cada caixa tem uma ação e começa com um verbo.'),
    ALUNO / 'Exemplo_Cobrar_Penalti.drawio': sequencia(
        'Exemplo resolvido: cobrar um pênalti', PENALTI,
        'Se o jogador correr antes do apito, a cobrança não vale. No esporte, como no computador, a ordem importa.'),
    ALUNO / 'Exemplo_Comecar_Partida_Videogame.drawio': sequencia(
        'Exemplo resolvido: começar uma partida no videogame', VIDEOGAME,
        'O jogo só deixa começar a partida depois de escolher o modo e o time. Cada caixa tem uma ação e um verbo.'),
    ALUNO / 'Exemplo_Total_de_Dois_Turnos.drawio': sequencia(
        'Exemplo resolvido: total de peças de dois turnos', DOIS_TURNOS,
        'Teste: turno A = 900 e turno B = 1.000. Total = 900 + 1.000 = 1.900 peças.'),
    ALUNO / 'AT03_Fazer_Cafe_embaralhado.drawio': embaralhado(
        'AT03 — Fazer café', 'Arraste as caixas para a ordem certa, de cima para baixo. Ligue Início, as caixas e '
        'Fim com setas. Depois salve o arquivo na sua pasta LOG\\Aula01.', CAFE, 7),
    ALUNO / 'AT05_Pecas_Boas_inicio.drawio': so_inicio_fim(
        'AT05 — Desafio: peças boas do turno', 'Crie as caixas entre Início e Fim. Use a ficha do turno A. Cada caixa: '
        'uma ação, começando com verbo. Teste o seu diagrama com os números da ficha.'),
    ALUNO / 'AT07_Pecas_Boas_embaralhado.drawio': embaralhado(
        'AT07 — Apoio: peças boas do turno', 'As caixas já estão prontas, mas fora de ordem. Organize de cima para '
        'baixo e ligue com setas, de Início até Fim.', PECAS_BOAS, 3),
    # Soluções (só para o docente)
    GABARITO / 'AT03_Fazer_Cafe_solucao.drawio': sequencia(
        'Solução da AT03: fazer café', CAFE,
        'Também é correto ferver a água depois de preparar o filtro e o pó. Errado: despejar a água antes de '
        'colocar o pó, ou servir antes de a água passar.'),
    GABARITO / 'AT05_Pecas_Boas_solucao.drawio': sequencia(
        'Solução da AT05 e da AT07: peças boas do turno', PECAS_BOAS,
        f'Teste com a ficha do turno A: {f["produzidas"]} − {f["refugadas"]} = '
        f'{f["produzidas"] - f["refugadas"]} peças boas. O líder anotou {f["boas_anotada_lider"]}: somou em vez de subtrair.'),
    GABARITO / 'AT06_Percentual_de_Refugo_solucao.drawio': sequencia(
        'Solução da AT06: peças boas e percentual de refugo', PECAS_BOAS + REFUGO_EXTRA,
        f'Teste: {f["refugadas"]} ÷ {f["produzidas"]} × 100 = {f["refugadas"] / f["produzidas"] * 100:.0f} %.'),
}


def main():
    for caminho, xml in ARQUIVOS.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(xml, encoding='utf-8')
        print('drawio:', caminho.relative_to(AULA))


if __name__ == '__main__':
    main()
