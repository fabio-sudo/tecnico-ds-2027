# -*- coding: utf-8 -*-
"""Tela real do draw.io para a Aula 6 de Back-End: a linha que faltava no diagrama da demonstração. Precisa de internet.

Uso: python capturas_be_a006.py
"""
from PIL import Image
from playwright.sync_api import sync_playwright

import capturas_drawio as cd
import codigo_be_a006 as c
from capturas_be_a005 import Editor
from drawio_be_a006 import DEMO

with sync_playwright() as p:
    nav = p.chromium.launch(channel='msedge', headless=True)
    pg = nav.new_context(viewport={'width': 1366, 'height': 768}, device_scale_factor=cd.ESCALA, locale='pt-BR').new_page()
    ed = Editor(pg, DEMO)
    x, y, w, h = ed.onde('+ Jogar()')
    arq = c.AULA / 'img' / 'drawio_linha_nova.png'

    def foto():
        pg.screenshot(path=arq)
        cd.marcar(arq, [(x - 14, y + h + 6, 208, 26, 1)])
        im = Image.open(arq)
        im.crop(tuple(int(v * cd.ESCALA) for v in (x - 60, y - 192, x + 222, y + 66))).save(arq, optimize=True)

    ed.linhas('+ Jogar()', ['+ Jogar()', '+ Carregar()'], foto=foto)
    ed.solta()
    print('linha escrita:', ed.onde('+ Carregar()'))
    nav.close()
