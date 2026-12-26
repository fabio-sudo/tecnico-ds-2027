# -*- coding: utf-8 -*-
"""Telas reais do draw.io para a Aula 12 de Programação Back-End: escolher as peças prontas num arquivo e colar no diagrama da dupla.

O Microsoft Edge instalado, sem janela, abre os dois arquivos em duas abas e faz os gestos do roteiro (AT02, Parte C). A caixa do
equipamento novo e as ligações não aparecem prontas: são a resposta da prova. Precisa de internet. Uso: python capturas_be_a012.py
"""
from PIL import Image
from playwright.sync_api import sync_playwright

import capturas_drawio as cd
import codigo_be_a012 as c
from capturas_be_a005 import Editor

IMG = c.AULA / 'Atividades' / 'img'


def foto(pg, nome, marcas, corte):
    arq = IMG / f'{nome}.png'
    pg.screenshot(path=arq)
    cd.marcar(arq, marcas)
    a, b, l, h = (int(v * cd.ESCALA) for v in corte)
    Image.open(arq).crop((a, b, a + l, b + h)).save(arq, optimize=True)
    print(arq.name, flush=True)


def aba(ctx, arquivo):
    pg = ctx.new_page()
    ed = Editor(pg, arquivo)
    pg.mouse.click(902, 879)      # fecha a faixa de propaganda
    pg.mouse.click(1466, 93)      # fecha os dois painéis
    pg.mouse.click(229, 93)
    pg.wait_for_timeout(400)
    return pg, ed


with sync_playwright() as p:
    nav = p.chromium.launch(channel='msedge', headless=True)
    ctx = nav.new_context(viewport={'width': 1500, 'height': 900}, device_scale_factor=cd.ESCALA, locale='pt-BR', permissions=['clipboard-read', 'clipboard-write'])
    pg, ed = aba(ctx, c.AULA / 'Atividades' / 'drawio' / 'AT02_Pecas_v5.drawio')
    ox, oy = ed.meio('OrdemGravada', 0)
    a = (ox - 210, oy - 14)
    b = (ox + 208, oy + 302)
    ed.arrasta(a, b, lambda: foto(pg, 'tela_01_escolher_pecas', [(a[0], a[1], 0, 0, 1), (b[0], b[1], 0, 0, 2)], (a[0] - 40, a[1] - 74, 940, 440)))
    pg.wait_for_timeout(300)
    pg.keyboard.press('Control+c')
    pg.wait_for_timeout(500)
    pg2, ed2 = aba(ctx, c.UC / 'Aula_009' / 'Material_do_Docente' / 'Gabaritos' / 'drawio' / 'AT05_Oficina_v4_solucao.drawio')
    menos = (1332, 870)
    for _ in range(4):
        pg2.mouse.click(*menos)
        pg2.wait_for_timeout(300)
    pg2.keyboard.press('Control+v')
    pg2.wait_for_timeout(1200)
    de = ed2.meio('OrdemGravada', 0)
    foto(pg2, 'tela_02_colar', [(menos[0] - 16, menos[1] - 16, 0, 0, 1), (de[0] - 90, de[1], 0, 0, 2)], (400, 210, 1100, 690))
    alvo = ed2.meio('QuadroDeFerramentas', 0)
    ed2.arrasta(de, (alvo[0] + 235, ed2.meio('OrdemDeServico', 0)[1]))
    ed2.pg.wait_for_timeout(500)
    ed2.pg.screenshot(path=c.BUILD / 'colado.png')
    ed2.pg.mouse.click(300, 860)
    ed2.pg.keyboard.press('Escape')
    ed2.pg.wait_for_timeout(400)
    foto(pg2, 'tela_03_afastar', [], (400, 210, 1100, 690))
    nav.close()
