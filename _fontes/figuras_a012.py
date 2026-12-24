# -*- coding: utf-8 -*-
"""Figuras da Aula 12 de LOG: a matriz desenhada como uma tabela com linhas e colunas numeradas, e a folha da batalha naval.

Os valores são os dos programas de codigo_a012.py.
Uso: python figuras_a012.py
"""
from PIL import Image, ImageDraw

from estilo import RAIZ
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_012'
ATV = AULA / 'Atividades'
LAR_CLARO = '#FDEBD9'


def tabela(nome, valores, destino, linhas=None, colunas=None, destaque=(), faixa=None, legenda=None, lw=170, lh=118):
    """A matriz: o número da coluna em cima, o da linha à esquerda. faixa=('l', n) ou ('c', n) pinta uma linha ou coluna.
    linhas e colunas: os nomes para as pessoas (jogadora, jogo), mais à esquerda e mais em cima."""
    nl, nc = len(valores), len(valores[0])
    esq, topo = 150 + (190 if linhas else 0), 150 + (58 if colunas else 0)
    larg, alt = max(esq + nc * lw + 40, 40 + (len(legenda) * 17 if legenda else 0)), topo + nl * lh + (84 if legenda else 34)
    im = Image.new('RGB', (larg, alt), 'white')
    d = ImageDraw.Draw(im)
    d.text((30, 42), nome, font=MONO(44), fill=ESCURO, anchor='lm')
    d.text((esq + nc * lw / 2, topo - 100 - (58 if colunas else 0)), 'coluna', font=F(34), fill=AZUL, anchor='mm')
    d.text((esq - 26, topo - 48), 'linha', font=F(34), fill=LARANJA, anchor='rm')
    for c in range(nc):
        x = esq + c * lw
        d.text((x + lw / 2, topo - 46), str(c), font=F(48), fill=AZUL, anchor='mm')
        if colunas:
            d.text((x + lw / 2, topo - 102), colunas[c], font=F(32, False), fill=CINZA, anchor='mm')
    for l in range(nl):
        y = topo + l * lh
        d.text((esq - 58, y + lh / 2), str(l), font=F(48), fill=LARANJA, anchor='mm')
        if linhas:
            d.text((30, y + lh / 2), linhas[l], font=F(34, False), fill=CINZA, anchor='lm')
        for c in range(nc):
            x = esq + c * lw
            na = faixa and ((faixa[0] == 'l' and faixa[1] == l) or (faixa[0] == 'c' and faixa[1] == c))
            forte = (l, c) in destaque
            d.rectangle((x, y, x + lw, y + lh), fill=LAR_CLARO if forte or na else CLARO, outline=AZUL, width=4)
            if valores[l][c] is not None:
                d.text((x + lw / 2, y + lh / 2), str(valores[l][c]), font=F(54), fill=ESCURO, anchor='mm')
    for l, c in destaque:
        x, y = esq + c * lw, topo + l * lh
        d.rectangle((x, y, x + lw, y + lh), outline=LARANJA, width=9)
    if legenda:
        d.text((30, alt - 40), legenda, font=F(34, False), fill=ESCURO, anchor='lm')
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, optimize=True, dpi=(220, 220))
    print(destino.relative_to(AULA), im.size)


def grade(d, x0, y0, lado, titulo, cor, sub):
    d.text((x0, y0 - 172), titulo, font=F(46), fill=cor, anchor='lm')
    d.text((x0, y0 - 120), sub, font=F(28, False), fill=CINZA, anchor='lm')
    for c in range(5):
        d.text((x0 + 70 + c * lado + lado / 2, y0 - 36), str(c), font=F(44), fill=AZUL, anchor='mm')
    for l in range(4):
        d.text((x0 + 30, y0 + l * lado + lado / 2), str(l), font=F(44), fill=LARANJA, anchor='mm')
        for c in range(5):
            x, y = x0 + 70 + c * lado, y0 + l * lado
            d.rectangle((x, y, x + lado, y + lado), outline=ESCURO, width=4)


def folha_naval():
    """Uma folha A4 deitada por dupla: o mapa da dupla, os tiros no adversário e o registro dos 8 tiros."""
    L, A = 2339, 1654
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((80, 80), 'AT02 · Batalha naval · uma folha por dupla', font=F(44), fill=ESCURO, anchor='lm')
    d.text((L - 80, 80), 'Dupla: ____________________________', font=F(34, False), fill=ESCURO, anchor='rm')
    d.text((80, 144), 'Primeiro a linha (laranja), depois a coluna (azul). As duas começam em 0.', font=F(34, False), fill=CINZA, anchor='lm')
    grade(d, 80, 420, 180, 'MEU MAPA', VERDE, 'Escreva 1 em 6 quadrados: são os navios. Não mostre à outra dupla.')
    grade(d, 1230, 420, 180, 'MEUS TIROS', LARANJA, 'Anote a resposta da outra dupla: 1 = navio, 0 = água.')
    d.text((80, 1214), 'REGISTRO DOS TIROS: escreva antes de falar', font=F(38), fill=ESCURO, anchor='lm')
    cw = (L - 160) / 8
    for k in range(8):
        x = 80 + k * cw
        for i, (h, alt) in enumerate(((1250, 60), (1310, 110), (1420, 80))):
            d.rectangle((x, h, x + cw, h + alt), outline=ESCURO, width=3, fill=CLARO if i == 0 else None)
        d.text((x + cw / 2, 1280), f'tiro {k + 1}', font=F(30), fill=ESCURO, anchor='mm')
        d.text((x + cw / 2, 1365), 'mapa[__, __]', font=MONO(33), fill=ESCURO, anchor='mm')
        d.text((x + 14, 1460), 'valor:', font=F(26, False), fill=CINZA, anchor='lm')
    d.text((80, 1570), 'Navios que acertei: _______     Posição que não existe (exemplo: linha 4): perde a vez.', font=F(34, False), fill=ESCURO, anchor='lm')
    im.save(ATV / 'Folha_BatalhaNaval_AT02.pdf', resolution=200)
    (ATV / 'img').mkdir(exist_ok=True)
    im.save(ATV / 'img' / 'folha_batalha_naval.png', optimize=True)
    print('Atividades/Folha_BatalhaNaval_AT02.pdf', im.size)


CESTAS = [[4, 9, 2, 7], [6, 3, 8, 5], [1, 10, 0, 12]]
MAPA = [[5, 0, 8, 2], [1, 9, 6, 4], [7, 3, 12, 0]]
NAVAL = [[0, 1, 0, 0, 0], [0, 0, 0, 1, 0], [1, 0, 0, 0, 1], [0, 0, 1, 0, 1]]


def main():
    G = AULA / 'Material_do_Docente/Gabaritos/img'
    nomes, jogos = ['Ana', 'Bia', 'Lia'], ['jogo 1', 'jogo 2', 'jogo 3', 'jogo 4']
    tabela('cestas', CESTAS, AULA / 'img/matriz_cestas.png', linhas=nomes, colunas=jogos, destaque=((1, 2),),
           legenda='cestas[1, 2] = 8: linha 1, coluna 2.')
    tabela('cestas', CESTAS, AULA / 'img/matriz_linha.png', faixa=('l', 1), legenda='A linha 1 inteira: a coluna muda de 0 a 3.')
    tabela('cestas', CESTAS, AULA / 'img/matriz_coluna.png', faixa=('c', 2), legenda='A coluna 2 inteira: a linha muda de 0 a 2.')
    tabela('pontos', [[0] * 3 for _ in range(2)], AULA / 'img/matriz_vazia.png', legenda='new int[2, 3]: 6 lugares com 0.')
    tabela('mapa', MAPA, ATV / 'img/at01_mapa.png')
    tabela('mapa', [[None] * 4 for _ in range(3)], ATV / 'img/at01_mapa_vazio.png')
    tabela('mapa', [[5, 10, 8, 2], [2, 9, 6, 4], [7, 3, 13, 0]], G / 'at01_mapa_depois.png', destaque=((0, 1), (1, 0), (2, 2)))
    tabela('mapa', NAVAL, G / 'at02_mapa_de_treino.png', destaque=((1, 3), (3, 1), (3, 4)), lw=130)
    folha_naval()


if __name__ == '__main__':
    main()
