# -*- coding: utf-8 -*-
"""Aula 17 de LOG: onde fica a resposta em cada página oficial (AT05). Só o cabeçalho e o título do trecho; a resposta fica coberta.

As páginas mudam: refazer antes de reutilizar. Navegador sem conta e sem aceitar cookies.
Uso: python capturas_a017.py
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

from codigo_a017 import AULA
from figuras_a011 import F, LARANJA

DADOS = Path(__file__).parent / 'dados'
# nome: endereço, título do trecho, recorte (largura, altura), faixa coberta a partir do título (topo, base)
PAGINAS = {
    'github': ('https://docs.github.com/pt/get-started/learning-about-github/githubs-plans', 'GitHub Free para contas pessoais', 700, (44, 210)),
    'bitbucket': ('https://www.atlassian.com/br/software/bitbucket/pricing', 'Free', 292, (30, 150)),
    'azure': ('https://learn.microsoft.com/pt-br/azure/devops/organizations/billing/billing-faq?view=azure-devops', 'Posso usar o Azure DevOps gratuitamente?', 545, (74, 262)),
}


def capturar(item):
    nome, (url, titulo, larg, (a, b)) = item
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        pg = nav.new_page(viewport={'width': 1100, 'height': 760}, locale='pt-BR', color_scheme='light', device_scale_factor=2)
        pg.goto(url, timeout=20000, wait_until='domcontentloaded')
        pg.wait_for_timeout(1500)
        h = next(e for e in pg.get_by_role('heading', name=titulo, exact=True).all() if e.is_visible())
        h.evaluate('e => window.scrollTo({top: e.getBoundingClientRect().top + scrollY - 200, behavior: "instant"})')
        pg.wait_for_timeout(400)
        c = h.bounding_box()
        x = max(0, c['x'] - (14 if nome != 'bitbucket' else 12))
        pg.screenshot(path=str(DADOS / f'a017_{nome}.png'), clip={'x': x, 'y': c['y'] - 14, 'width': min(larg, 1100 - x), 'height': b + 20})
        nav.close()
    return nome, c


def montar():
    ims = []
    for nome, (_, _, _, (a, b)) in PAGINAS.items():
        im = Image.open(DADOS / f'a017_{nome}.png').convert('RGB')
        im = im.crop((0, 0, min(im.width, 1080), im.height))
        d = ImageDraw.Draw(im)
        x1 = im.width
        d.rectangle((0, 2 * a + 32, x1, im.height), fill=LARANJA)
        d.text((x1 / 2, (2 * a + 32 + im.height) / 2), 'a resposta está aqui', font=F(40 if nome != 'bitbucket' else 34), fill='white', anchor='mm')
        ims.append((nome, im))
    alt = max(i.height for _, i in ims)
    tela = Image.new('RGB', (sum(i.width for _, i in ims) + 40 * 4, alt + 130), 'white')
    d, x = ImageDraw.Draw(tela), 40
    for nome, im in ims:
        d.text((x, 48), {'github': 'GitHub', 'bitbucket': 'Bitbucket', 'azure': 'Azure Repos'}[nome], font=F(48), fill='#0B4F9C', anchor='lm')
        d.rectangle((x - 3, 97, x + im.width + 2, 102 + im.height), outline='#5B6B7F', width=3)
        tela.paste(im, (x, 100))
        x += im.width + 40
    tela.thumbnail((2000, 2000))
    tela.save(AULA / 'img' / 'onde_procurar.png', optimize=True, dpi=(220, 220))
    print('onde_procurar.png', tela.size)


if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex:
        print(list(ex.map(capturar, PAGINAS.items())))
    montar()
