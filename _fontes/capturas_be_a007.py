# -*- coding: utf-8 -*-
"""Telas reais do draw.io para a Aula 7 de Programação Back-End: prender a ligação com losango, no arquivo de início da AT04.

O Microsoft Edge instalado, sem janela, abre o arquivo do aluno e faz os mesmos gestos do roteiro: primeiro a ponta, depois o losango.
Precisa de internet. Uso: python capturas_be_a007.py
"""
from PIL import Image
from playwright.sync_api import sync_playwright

import capturas_drawio as cd
import codigo_be_a007 as c
from capturas_be_a005 import Editor
from drawio_be_a007 import ALUNO

IMG = c.AULA / 'Atividades' / 'img'


def main():
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        pg = nav.new_context(viewport={'width': 1500, 'height': 900}, device_scale_factor=cd.ESCALA, locale='pt-BR').new_page()
        ed = Editor(pg, ALUNO / 'AT04_Campeonato.drawio')
        try:
            pg.mouse.click(pg.viewport_size['width'] / 2 + 152, pg.viewport_size['height'] - 22)
        except Exception:
            pass
        import re
        t = (ALUNO / 'AT04_Campeonato.drawio').read_text(encoding='utf-8')
        geo = {n: tuple(map(float, re.search(rf'id="{n}".*?<mxGeometry x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', t).groups())) for n in ('Time', 'Jogador', 'Partida', 'Gol')}
        solta = {k: tuple(map(float, re.search(rf'id="{k}".*?x="([\d.]+)" y="([\d.]+)" as="sourcePoint"/><mxPoint x="([\d.]+)" y="([\d.]+)"', t).groups())) for k in ('s0', 's1', 's2')}
        meio = {n: ed.meio(n, 0) for n in ('Time', 'Gol')}
        cen = {n: (g[0] + g[2] / 2, g[1] + 19) for n, g in geo.items()}
        k = (meio['Gol'][0] - meio['Time'][0]) / (cen['Gol'][0] - cen['Time'][0])
        ox, oy = meio['Time'][0] - cen['Time'][0] * k, meio['Time'][1] - cen['Time'][1] * k
        tela = lambda x, y: (ox + x * k, oy + y * k)
        print('escala', round(k, 3), 'origem', round(ox), round(oy))
        x0, y0 = tela(20, 10)
        x1, y1 = tela(965, 700)

        def foto(nome, marcas=(), corte=None):
            arq = IMG / f'tela_{nome}.png'
            pg.screenshot(path=arq)
            cd.marcar(arq, marcas)
            a, b, l, h = (int(v * cd.ESCALA) for v in (corte or (x0, y0, x1 - x0, y1 - y0)))
            Image.open(arq).crop((a, b, a + l, b + h)).save(arq, optimize=True)
            print(arq.name)

        def prenda(peca, de, para, nome=None):
            s = solta[peca]
            comeco, ponta = tela(*s[:2]), tela(*s[2:])
            pg.mouse.click((comeco[0] * .45 + ponta[0] * .55), (comeco[1] * .45 + ponta[1] * .55))
            pg.wait_for_timeout(300)
            if nome:
                foto('01_peca_escolhida', [(ponta[0], ponta[1] - 38, 0, 0, 1), (comeco[0], comeco[1] - 38, 0, 0, 2)], (comeco[0] - 70, comeco[1] - 80, ponta[0] - comeco[0] + 140, 130))
            ed.arrasta(ponta, tela(*cen[para]), (lambda: foto('02_prender_ponta')) if nome else None)
            ed.arrasta(comeco, tela(*cen[de]), (lambda: foto('03_prender_losango')) if nome else None)
            ed.solta()

        prenda('s1', 'Time', 'Jogador', 'x')
        foto('04_primeira_pronta')
        prenda('s2', 'Partida', 'Gol')
        prenda('s0', 'Gol', 'Jogador')
        pg.screenshot(path=c.BUILD / 'at04_feito_na_tela.png')       # é a resposta: fica fora do material
        nav.close()


if __name__ == '__main__':
    main()
