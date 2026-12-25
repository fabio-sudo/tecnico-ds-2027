# -*- coding: utf-8 -*-
"""Telas reais do draw.io para a Aula 8 de Programação Back-End: prender o triângulo da herança (arquivo de início da AT04) e apagar
uma linha da caixa (arquivo de início da AT05).

O Microsoft Edge instalado, sem janela, abre o arquivo do aluno e faz os mesmos gestos do roteiro: primeiro o triângulo, na base; depois
a outra ponta, na filha. Precisa de internet. Uso: python capturas_be_a008.py
"""
import re
from concurrent.futures import ThreadPoolExecutor

from PIL import Image
from playwright.sync_api import sync_playwright

import capturas_drawio as cd
import codigo_be_a008 as c
from capturas_be_a005 import Editor
from drawio_be_a008 import ALUNO

IMG = c.AULA / 'Atividades' / 'img'


def abrir(p, arquivo):
    nav = p.chromium.launch(channel='msedge', headless=True)
    pg = nav.new_context(viewport={'width': 1500, 'height': 900}, device_scale_factor=cd.ESCALA, locale='pt-BR').new_page()
    ed = Editor(pg, arquivo)
    pg.mouse.click(pg.viewport_size['width'] / 2 + 152, pg.viewport_size['height'] - 22)
    return nav, pg, ed


def escala(ed, arquivo, a, b):
    """Leva o ponto da página do diagrama para o ponto da tela, a partir dos nomes de duas caixas."""
    t = arquivo.read_text(encoding='utf-8')
    geo = {n: tuple(map(float, re.search(rf'id="{n}".*?<mxGeometry x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', t).groups())) for n in re.findall(r'id="([A-Z]\w+)"', t)}
    cen = {n: (g[0] + g[2] / 2, g[1] + 19) for n, g in geo.items()}
    ma, mb = ed.meio(a, 0), ed.meio(b, 0)
    k = (mb[0] - ma[0]) / (cen[b][0] - cen[a][0])
    ox, oy = ma[0] - cen[a][0] * k, ma[1] - cen[a][1] * k
    solta = {s: tuple(map(float, v)) for s, *v in re.findall(r'id="(s\w)".*?x="([\d.]+)" y="([\d.]+)" as="sourcePoint"/><mxPoint x="([\d.]+)" y="([\d.]+)"', t)}
    tela = lambda x, y: (ox + x * k, oy + y * k)
    return tela, solta, {n: tela(*m) for n, m in cen.items()}


def foto(pg, nome, marcas=(), corte=None):
    arq = IMG / f'tela_{nome}.png'
    arq.parent.mkdir(parents=True, exist_ok=True)
    pg.screenshot(path=arq)
    cd.marcar(arq, marcas)
    if corte:
        a, b, l, h = (int(v * cd.ESCALA) for v in corte)
        Image.open(arq).crop((a, b, a + l, b + h)).save(arq, optimize=True)
    print(arq.name, flush=True)


def triangulo():
    """AT04, Parte B: do triângulo solto até a primeira herança pronta."""
    arquivo = ALUNO / 'AT04_JogosEscolares.drawio'
    with sync_playwright() as p:
        nav, pg, ed = abrir(p, arquivo)
        tela, solta, nome = escala(ed, arquivo, 'Corredor', 'Nadador')
        x0, y0 = tela(20, 10)
        x1, y1 = tela(868, 630)
        corte = (x0, y0, x1 - x0, y1 - y0)

        def prenda(peca, filha, base, conta=False):
            s = solta[peca]
            pe, ponta = tela(*s[:2]), tela(*s[2:])
            pg.mouse.click((pe[0] + ponta[0]) / 2, (pe[1] + ponta[1]) / 2)
            pg.wait_for_timeout(300)
            if conta:
                foto(pg, '01_triangulo_escolhido', [(ponta[0] - 34, ponta[1] + 4, 0, 0, 1), (pe[0] - 34, pe[1] - 4, 0, 0, 2)], (ponta[0] - 90, ponta[1] - 40, 300, pe[1] - ponta[1] + 70))
            ed.arrasta(ponta, nome[base], (lambda: foto(pg, '02_prender_na_base', corte=corte)) if conta else None)
            ed.arrasta(pe, nome[filha], (lambda: foto(pg, '03_prender_na_filha', corte=corte)) if conta else None)
            ed.solta()

        prenda('s0', 'Corredor', 'Atleta', True)
        foto(pg, '04_primeira_heranca', corte=corte)
        prenda('s1', 'Nadador', 'Atleta')
        pg.screenshot(path=c.BUILD / 'at04_feito_na_tela.png')       # é a resposta: fica fora do material
        nav.close()


def apagar():
    """AT05, Parte D: apagar uma linha da caixa de cima com Delete; as outras sobem, e a caixa encolhe."""
    arquivo = ALUNO / 'AT05_Oficina_v3.drawio'
    with sync_playwright() as p:
        nav, pg, ed = abrir(p, arquivo)
        for _ in range(3):
            pg.mouse.move(700, 450)
            pg.keyboard.down('Control')
            pg.mouse.wheel(0, -120)
            pg.keyboard.up('Control')
            pg.wait_for_timeout(300)
        pg.mouse.wheel(260, 0)
        pg.wait_for_timeout(300)
        x, y = ed.meio('+ RegistrarLeitura(temperatura: int)', 0)
        pg.mouse.click(x, y)
        pg.wait_for_timeout(400)
        corte = (x - 125, y - 250, 330, 390)
        foto(pg, '05_linha_escolhida', [(x + 150, y, 0, 0, 1)], corte)
        pg.keyboard.press('Delete')
        pg.wait_for_timeout(500)
        foto(pg, '06_linha_apagada', corte=corte)
        nav.close()


if __name__ == '__main__':
    with ThreadPoolExecutor(2) as ex:
        for f in [ex.submit(triangulo), ex.submit(apagar)]:
            f.result()
