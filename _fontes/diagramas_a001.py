# -*- coding: utf-8 -*-
"""Diagramas SVG da v0.1 da Aula 1 de LOG (entrada-processamento-saída, estruturas, fluxograma do lote).
Não usados na Aula 1 v0.2 (simplificada); reservados para a Aula 2 e seguintes. Uso: python diagramas_a001.py <pasta_img>"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

AZUL, AZUL_ESC, LARANJA, VERDE, VERM, CINZA, CLARO = '#0B4F9C', '#0B3C73', '#E8771E', '#2E8B57', '#C0392B', '#5B6B7F', '#EEF3F9'
FONTE = "font-family='Arial, Helvetica, sans-serif'"


def svg(w, h, corpo, titulo):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' "
            f"aria-label='{escape(titulo)}'><title>{escape(titulo)}</title>"
            "<defs><marker id='s' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
            f"<path d='M0,0 L10,5 L0,10 z' fill='{CINZA}'/></marker></defs>"
            f"<rect width='{w}' height='{h}' fill='white'/>{corpo}</svg>")


def texto(x, y, linhas, tam=15, cor='#1B2430', peso='normal', ancora='middle'):
    if isinstance(linhas, str):
        linhas = [linhas]
    dy = tam * 1.25
    y0 = y - (len(linhas) - 1) * dy / 2
    return ''.join(f"<text x='{x}' y='{y0 + i * dy + tam * 0.35:.1f}' {FONTE} font-size='{tam}' fill='{cor}' "
                   f"font-weight='{peso}' text-anchor='{ancora}'>{escape(l)}</text>" for i, l in enumerate(linhas))


def seta(x1, y1, x2, y2):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{CINZA}' stroke-width='2.5' marker-end='url(#s)'/>"


def caixa(x, y, w, h, cor, fundo='white', r=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fundo}' stroke='{cor}' stroke-width='2.5'/>"


def eps():
    c = ''
    cols = [('ENTRADA', AZUL, ['Peças produzidas', 'Peças refugadas', 'Minutos de parada']),
            ('PROCESSAMENTO', LARANJA, ['Subtrair, dividir,', 'multiplicar', '(cálculos do turno)']),
            ('SAÍDA', VERDE, ['Produção líquida', '% de refugo', 'Produção por hora', '% da meta'])]
    for i, (t, cor, itens) in enumerate(cols):
        x = 30 + i * 270
        c += caixa(x, 40, 220, 200, cor)
        c += f"<rect x='{x}' y='40' width='220' height='44' rx='10' fill='{cor}'/>"
        c += f"<rect x='{x}' y='70' width='220' height='14' fill='{cor}'/>"
        c += texto(x + 110, 62, t, 17, 'white', 'bold')
        c += texto(x + 110, 162, itens, 15)
        if i < 2:
            c += seta(x + 225, 140, x + 265, 140)
    c += texto(420, 275, 'Constantes do turno: duração = 480 min · meta = 120 peças boas por hora', 14, CINZA)
    return svg(840, 300, c, 'Entrada, processamento e saída do fechamento do turno')


def estruturas():
    c = ''
    # Sequência
    c += texto(130, 24, 'SEQUÊNCIA', 17, AZUL, 'bold')
    for i, t in enumerate(['Passo 1', 'Passo 2', 'Passo 3']):
        y = 50 + i * 80
        c += caixa(60, y, 140, 46, AZUL)
        c += texto(130, y + 23, t, 15)
        if i < 2:
            c += seta(130, y + 48, 130, y + 78)
    c += texto(130, 300, ['Um passo depois do outro,', 'sempre na mesma ordem'], 13, CINZA)
    # Seleção
    x = 420
    c += texto(x, 24, 'SELEÇÃO (DECISÃO)', 17, LARANJA, 'bold')
    c += f"<polygon points='{x},50 {x + 80},95 {x},140 {x - 80},95' fill='white' stroke='{LARANJA}' stroke-width='2.5'/>"
    c += texto(x, 95, ['Temperatura', 'acima do limite?'], 12)
    c += caixa(x - 150, 170, 120, 44, LARANJA)
    c += texto(x - 90, 192, 'Parar a prensa', 13)
    c += caixa(x + 30, 170, 120, 44, LARANJA)
    c += texto(x + 90, 192, 'Continuar', 13)
    c += f"<polyline points='{x - 80},95 {x - 90},95 {x - 90},166' fill='none' stroke='{CINZA}' stroke-width='2.5' marker-end='url(#s)'/>"
    c += f"<polyline points='{x + 80},95 {x + 90},95 {x + 90},166' fill='none' stroke='{CINZA}' stroke-width='2.5' marker-end='url(#s)'/>"
    c += texto(x - 105, 82, 'sim', 13, CINZA) + texto(x + 105, 82, 'não', 13, CINZA)
    c += texto(x, 300, ['Escolhe um caminho', 'conforme uma condição'], 13, CINZA)
    # Repetição
    x = 710
    c += texto(x, 24, 'REPETIÇÃO', 17, VERDE, 'bold')
    c += caixa(x - 80, 60, 160, 46, VERDE)
    c += texto(x, 83, 'Medir uma peça', 14)
    c += f"<polygon points='{x},140 {x + 85},180 {x},220 {x - 85},180' fill='white' stroke='{VERDE}' stroke-width='2.5'/>"
    c += texto(x, 180, ['Já mediu', 'as 5 peças?'], 12)
    c += seta(x, 108, x, 138)
    c += f"<polyline points='{x - 85},180 {x - 115},180 {x - 115},83 {x - 84},83' fill='none' stroke='{CINZA}' stroke-width='2.5' marker-end='url(#s)'/>"
    c += texto(x - 130, 130, 'não', 13, CINZA)
    c += seta(x, 222, x, 252) + texto(x + 22, 238, 'sim', 13, CINZA)
    c += texto(x, 300, ['Repete passos enquanto', 'for preciso'], 13, CINZA)
    return svg(860, 330, c, 'As três estruturas de um algoritmo: sequência, seleção e repetição')


def fluxo_lote():
    c = ''
    passos = [('ini', 'Início'), ('io', ['Ler tamanho do lote, peças por golpe', 'e golpes por minuto']),
              ('p', 'golpes = lote ÷ peças por golpe'), ('p', 'minutos = golpes ÷ golpes por minuto'),
              ('p', 'horas = minutos ÷ 60'), ('io', 'Mostrar minutos e horas'), ('ini', 'Fim')]
    y = 20
    for i, (tipo, t) in enumerate(passos):
        h = 54
        if tipo == 'ini':
            c += f"<rect x='250' y='{y}' width='160' height='{h}' rx='27' fill='{CLARO}' stroke='{AZUL}' stroke-width='2.5'/>"
        elif tipo == 'io':
            c += f"<polygon points='{170},{y} {520},{y} {490},{y + h} {140},{y + h}' fill='#FFF4E5' stroke='{LARANJA}' stroke-width='2.5'/>"
        else:
            c += caixa(170, y, 320, h, AZUL_ESC, r=4)
        c += texto(330, y + h / 2, t, 14)
        if i < len(passos) - 1:
            c += seta(330, y + h + 2, 330, y + h + 26)
        y += h + 28
    return svg(660, y, c, 'Fluxograma do algoritmo do tempo para produzir um lote')


if __name__ == '__main__':
    pasta = Path(sys.argv[1])
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, f in [('entrada_processamento_saida', eps), ('estruturas_do_algoritmo', estruturas),
                    ('fluxograma_tempo_do_lote', fluxo_lote)]:
        (pasta / f'{nome}.svg').write_text(f(), encoding='utf-8')
    print('SVGs gerados em', pasta)
