# -*- coding: utf-8 -*-
"""Figuras da Aula 11 de LOG: o vetor desenhado como uma fileira de armários ou de baús numerados, e os cartões da AT02.

Os valores são os dos programas de codigo_a011.py.
Uso: python figuras_a011.py
"""
from PIL import Image, ImageDraw, ImageFont

from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_011'
ATV = AULA / 'Atividades'
AZUL, LARANJA, VERDE, CINZA, ESCURO, CLARO = '#0B4F9C', '#E8771E', '#2E8B57', '#5B6B7F', '#1B2430', '#EEF3F9'
F = lambda tam, negrito=True: ImageFont.truetype(f'C:/Windows/Fonts/arial{"bd" if negrito else ""}.ttf', tam)
MONO = lambda tam: ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', tam)


def fileira(nome, valores, destino, baixo=None, titulo_baixo=None, destaque=(), legenda=None, lado=190):
    """Uma fileira de armários: o número da posição em cima, o valor dentro e, se houver, um rótulo embaixo."""
    n, esq = len(valores), 300
    larg = esq + n * (lado + 18) + 40
    alt = 70 + 60 + lado + (70 if baixo else 0) + (70 if legenda else 0) + 40
    im = Image.new('RGB', (larg, alt), 'white')
    d = ImageDraw.Draw(im)
    y = 100
    d.text((30, 62), 'posição', font=F(36), fill=AZUL, anchor='lm')
    d.text((30, y + lado / 2), nome, font=MONO(46), fill=ESCURO, anchor='lm')
    if baixo:
        d.text((30, y + lado + 44), titulo_baixo, font=F(34, False), fill=CINZA, anchor='lm')
    for i, v in enumerate(valores):
        x = esq + i * (lado + 18)
        cor = LARANJA if i in destaque else AZUL
        d.text((x + lado / 2, 62), str(i), font=F(50), fill=cor, anchor='mm')
        d.rounded_rectangle((x, y, x + lado, y + lado), 16, fill='#FDEBD9' if i in destaque else CLARO, outline=cor, width=6)
        d.ellipse((x + lado - 30, y + lado / 2 - 8, x + lado - 14, y + lado / 2 + 8), fill=cor)      # o puxador da porta
        if v is not None:
            d.text((x + lado / 2 - 6, y + lado / 2), str(v), font=F(66), fill=ESCURO, anchor='mm')
        if baixo:
            d.text((x + lado / 2, y + lado + 44), baixo[i], font=F(34, False), fill=CINZA, anchor='mm')
    if legenda:
        d.text((30, alt - 52), legenda, font=F(34, False), fill=ESCURO, anchor='lm')
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, optimize=True, dpi=(220, 220))
    print(destino.relative_to(AULA), im.size)


def cartoes():
    """Uma folha A4 por equipe: 4 posições, 4 valores, o 25 da rodada 3 e um cartão em branco. Recortar nas linhas."""
    L, A, M, topo = 1654, 2339, 60, 120
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 60), 'AT02 · O vetor humano · uma folha por equipe · recorte nas linhas tracejadas', font=F(34, False), fill=CINZA, anchor='mm')
    itens = [('posição', '0', AZUL), ('valor', '30', LARANJA), ('posição', '1', AZUL), ('valor', '10', LARANJA), ('posição', '2', AZUL),
             ('valor', '40', LARANJA), ('posição', '3', AZUL), ('valor', '20', LARANJA), ('valor · rodada 3', '25', LARANJA), ('nossa resposta', '', VERDE)]
    cw, ch = (L - 2 * M) // 2, (A - topo - M) // 5
    for k, (rot, txt, cor) in enumerate(itens):
        x, y = M + (k % 2) * cw, topo + (k // 2) * ch
        cheio = rot == 'posição'
        d.rounded_rectangle((x + 24, y + 24, x + cw - 24, y + ch - 24), 34, fill=cor if cheio else 'white', outline=cor, width=10)
        d.text((x + 60, y + 66), rot, font=F(36), fill='white' if cheio else cor, anchor='lm')
        d.text((x + cw / 2, y + ch / 2 + 24), txt, font=F(270), fill='white' if cheio else ESCURO, anchor='mm')
    for i in range(6):
        for x in range(M, L - M, 30):
            d.line((x, topo + i * ch, x + 16, topo + i * ch), fill=CINZA, width=3)
    for i in range(3):
        for y in range(topo, topo + 5 * ch, 30):
            d.line((M + i * cw, y, M + i * cw, y + 16), fill=CINZA, width=3)
    im.save(ATV / 'Cartoes_AT02.pdf', resolution=200)
    im.save(ATV / 'img' / 'cartoes_at02.png', optimize=True)
    print('Atividades/Cartoes_AT02.pdf', im.size)


def main():
    fileira('camisas', [10, 7, 9, 23, 5], AULA / 'img/vetor_camisas.png', destaque=(3,),
            legenda='camisas[3] é o armário da posição 3. Dentro dele está a camisa 23.')
    fileira('gols', [2, 0, 3, 1], AULA / 'img/vetor_gols.png', baixo=['jogo 1', 'jogo 2', 'jogo 3', 'jogo 4'], titulo_baixo='para as pessoas')
    fileira('gols', [0, 0, 0, 0], AULA / 'img/vetor_vazio.png', legenda='int[] gols = new int[4];   Quatro lugares prontos, todos com 0.')
    fileira('moedas', [15, 8, 30, 8, 12, 20], ATV / 'img/at01_baus.png')
    fileira('moedas', [None] * 6, ATV / 'img/at01_baus_vazios.png')
    fileira('moedas', [20, 50, 30, 8, 15, 20], AULA / 'Material_do_Docente/Gabaritos/img/at01_baus_depois.png', destaque=(0, 1, 4))
    cartoes()


if __name__ == '__main__':
    main()
