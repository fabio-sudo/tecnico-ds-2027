# -*- coding: utf-8 -*-
"""Figuras da Aula 16 de LOG: as cartas do jogo da rubrica (AT01), o roteiro de 5 minutos, a banca e o número solto no editor.

Os códigos das cartas são os de codigo_a016.py: compilados e executados, os quatro mostram a mesma tela.
Uso: python figuras_a016.py
"""
import html
import re
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a016 import AULA, CARTAS
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, VERDE

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
BLOCOS = [('O problema', 'para quem é e\no que resolve'), ('O programa', 'executando, com o\nturno que você recebeu'), ('O achado', 'o que a supervisão\nprecisa saber'),
          ('O código', 'um método seu:\nrecebe, faz, devolve'), ('O repositório', 'o README e\nos commits')]


def roteiro():
    im = Image.new('RGB', (1840, 520), 'white')
    d = ImageDraw.Draw(im)
    x0, w = 40, 352
    for i, (t, s) in enumerate(BLOCOS):
        x, cor = x0 + i * w, LARANJA if i == 2 else AZUL
        d.polygon([(x, 90), (x + w - 34, 90), (x + w - 6, 230), (x + w - 34, 370), (x, 370), (x + 28 * (i > 0), 230)], fill=CLARO if i != 2 else '#FDEBD9', outline=cor, width=6)
        d.ellipse((x + 132, 36, x + 212, 116), fill=cor)
        d.text((x + 172, 76), str(i + 1), font=F(48), fill='white', anchor='mm')
        d.text((x + 172, 176), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 176, 274), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.line((x0, 430, x0 + 5 * w - 12, 430), fill=CINZA, width=6)
    for i in range(6):
        x = x0 + i * w - (12 if i == 5 else 0)
        d.line((x, 412, x, 448), fill=CINZA, width=6)
        d.text((x + (4 if i < 5 else -4), 478), f'{i} min', font=F(32), fill=CINZA, anchor='lm' if i < 5 else 'rm')
    salvar(im, IMG / 'roteiro_5_minutos.png')


def banca():
    """Quatro computadores vizinhos; as pessoas trocam de papel a cada rodada."""
    im = Image.new('RGB', (1640, 600), 'white')
    d = ImageDraw.Draw(im)
    for i in range(4):
        x = 60 + i * 400
        cor = LARANJA if i == 0 else CINZA
        d.rounded_rectangle((x, 60, x + 320, 250), 16, fill='white', outline=cor, width=8)
        d.polygon([(x + 130, 250), (x + 190, 250), (x + 215, 292), (x + 105, 292)], fill=cor)
        d.text((x + 160, 128), f'Turno {i + 1}', font=F(44), fill=cor, anchor='mm')
        d.text((x + 160, 190), 'Monitor de Turno', font=F(28, False), fill=ESCURO, anchor='mm')
    papeis = [('apresenta', LARANJA), ('marca o tempo', AZUL), ('pergunta', VERDE), ('anota', AZUL)]
    for i, (p, cor) in enumerate(papeis):
        cx = 150 + i * 200
        d.ellipse((cx - 38, 356, cx + 38, 432), fill=cor)
        d.text((cx, 394), str(i + 1), font=F(40), fill='white', anchor='mm')
        d.text((cx, 470), p, font=F(27), fill=cor, anchor='mm')
    d.line((960, 394, 1460, 394), fill=CINZA, width=10)
    d.polygon([(1490, 394), (1450, 368), (1450, 420)], fill=CINZA)
    d.text((1210, 350), 'a banca anda', font=F(34), fill=CINZA, anchor='mm')
    d.multiline_text((1210, 480), 'a cada rodada: outro computador\ne outro papel para cada pessoa', font=F(28, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    salvar(im, IMG / 'banca.png')


def numero_solto():
    """O editor do Visual Studio 2026 com o código da carta C (captura de 24/12/2026), sem a barra de título e as abas."""
    im = Image.open(Path(__file__).parent / 'dados' / 'a016_editor.png')
    d = ImageDraw.Draw(im)
    for n, (x, y) in enumerate(((230, 108), (240, 349), (250, 590)), 1):
        d.rectangle((x, y, x + 36, y + 24), outline='#E63946', width=3)
        d.ellipse((x + 60, y - 4, x + 90, y + 26), fill='#E63946')
        d.text((x + 75, y + 11), str(n), fill='white', font=F(20), anchor='mm')
    salvar(im, IMG / 'numero_solto_no_editor.png', 150)


# ---------------------------------------------------------------- AT01 — as cartas
def colorir(codigo):
    """Só três cores, para a carta impressa em preto e branco continuar clara."""
    t = html.escape(codigo.strip(), quote=False)
    t = re.sub(r'(//[^\n]*)', r'<i>\1</i>', t)
    return re.sub(r'\b(const|int|double|string|for|if|else|return)\b', r'<b>\1</b>', t)


CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 }
.aba { display: flex; align-items: center; gap: 12px; margin-bottom: 7px; color: #59636e; font-size: 11pt } .aba strong { background: #E8771E; color: white; font-size: 20pt; border-radius: 9px; padding: 0 13px }
pre { margin: 0; border: 1px solid #8c959f; border-radius: 8px; padding: 8px 10px; font-family: Consolas, monospace; font-size: 9pt; line-height: 1.31; background: #fafbfc } b { color: #0B4F9C } i { color: #2E7D32; font-style: normal }"""


def cartas(nav):
    """Quatro cartas, duas por página A4 deitada: um jogo por equipe de quatro."""
    sec = {c: f'<section><div class="aba"><strong>{c}</strong><span>Média de pontos no basquete</span></div><pre>{colorir(t)}</pre></section>' for c, (t, _) in CARTAS.items()}
    css = CSS + """@page { size: A4 landscape; margin: 0 } main { width: 297mm; display: grid; grid-template-columns: 148.5mm 148.5mm }
    section { height: 209.5mm; padding: 6mm; break-inside: avoid; border-right: 1px dashed #8c959f; overflow: hidden }"""
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main>{"".join(sec.values())}</main>')
    estouro = pag.evaluate("[...document.querySelectorAll('section, pre')].map(s => [s.scrollHeight - s.clientHeight, s.scrollWidth - s.clientWidth])")
    assert max(max(e) for e in estouro) <= 0, estouro
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_da_Rubrica_AT01.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    print('cartas: 4, em 2 páginas')
    pag = nav.new_page(viewport={'width': 2280, 'height': 800}, device_scale_factor=1)
    pag.set_content(f'<meta charset="utf-8"><style>{CSS} main {{ display: grid; grid-template-columns: repeat(4, 560px); gap: 12px; padding: 8px }} </style><main>{"".join(sec.values())}</main>')
    (ATV / 'img').mkdir(exist_ok=True)
    pag.locator('main').screenshot(path=str(ATV / 'img' / 'cartas_da_rubrica.png'))
    pag.close()


if __name__ == '__main__':
    roteiro()
    banca()
    numero_solto()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        nav.close()
