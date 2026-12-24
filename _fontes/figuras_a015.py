# -*- coding: utf-8 -*-
"""Figuras da Aula 15 de LOG: o computador e a nuvem, onde fica o README, o Markdown que vira página, a tela do Monitor para o
README (AT06) e as cartas do jogo "Caça ao README" (AT02).

Os projetos das cartas são fictícios. Os números de commits são os da AT03 e da AT04 (codigo_a015.py).
Uso: python figuras_a015.py
"""
import json

import markdown
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a015 import AULA, BUILD, GAB
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar


def flecha(d, x0, x1, y, texto, cor):
    s = 1 if x1 > x0 else -1
    d.line((x0, y, x1 - 26 * s, y), fill=cor, width=12)
    d.polygon([(x1, y), (x1 - 40 * s, y - 26), (x1 - 40 * s, y + 26)], fill=cor)
    d.text(((x0 + x1) / 2, y - 44), texto, font=MONO(40), fill=ESCURO, anchor='mm')


def computador_e_nuvem():
    """O mesmo repositório em dois lugares. Três commits no computador; push leva, clone traz."""
    im = Image.new('RGB', (1760, 760), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 60, 660, 520), 30, fill='white', outline=AZUL, width=10)           # o computador
    d.polygon([(280, 520), (420, 520), (460, 596), (240, 596)], fill=AZUL)
    d.rounded_rectangle((170, 590, 530, 616), 10, fill=AZUL)
    for x, y, r in ((1230, 330, 130), (1390, 230, 160), (1560, 320, 140), (1400, 380, 150)):    # a nuvem
        d.ellipse((x - r, y - r, x + r, y + r), fill=CLARO, outline=LARANJA, width=20)
    for x, y, r in ((1230, 330, 120), (1390, 230, 150), (1560, 320, 130), (1400, 380, 140)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=CLARO)
    d.rectangle((1230, 260, 1560, 440), fill=CLARO)
    for x0, y0 in ((90, 130), (1205, 186)):
        for i, t in enumerate(('Placar em 3 sets', 'README do placar', 'Sem parar com letras')):
            y = y0 + i * 92 + (40 if x0 == 90 else 0)
            w = 520 if x0 == 90 else 390
            d.rounded_rectangle((x0, y, x0 + w, y + 74), 16, fill='white', outline=VERDE, width=5)
            d.ellipse((x0 + 18, y + 22, x0 + 48, y + 52), fill=VERDE)
            d.text((x0 + 64, y + 37), t, font=F(34 if x0 == 90 else 28, False), fill=ESCURO, anchor='lm')
    d.text((350, 112), 'os commits', font=F(36), fill=VERDE, anchor='mm')
    d.text((350, 676), 'No computador', font=F(46), fill=AZUL, anchor='mm')
    d.text((1395, 606), 'Na nuvem: GitHub', font=F(46), fill=LARANJA, anchor='mm')
    flecha(d, 700, 1070, 250, 'git push', LARANJA)
    d.text((885, 296), 'envia', font=F(34, False), fill=ESCURO, anchor='mm')
    flecha(d, 1070, 700, 440, 'git clone', AZUL)
    d.text((885, 486), 'traz uma cópia', font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'computador_e_nuvem.png')


def onde_fica_o_readme():
    im = Image.new('RGB', (1640, 660), 'white')
    d = ImageDraw.Draw(im)
    itens = [(0, 'SA3_MonitorDeTurno', 'a pasta de fora: o Terminal fica aqui', False), (1, '.git', 'o repositório (pasta oculta)', False), (1, '.gitignore', '', False),
             (1, 'README.md', 'aqui, ao lado do .slnx', True), (1, 'SA3_MonitorDeTurno.slnx', '', False), (1, 'SA3_MonitorDeTurno', 'a pasta de dentro', False),
             (2, 'Program.cs', '', False), (2, 'leituras_turno.csv', '', False)]
    pastas = {'SA3_MonitorDeTurno', '.git'}
    for i, (n, nome, obs, forte) in enumerate(itens):
        x, y = 50 + n * 76, 54 + i * 78
        if n:
            pai = max(j for j in range(i) if itens[j][0] == n - 1)
            d.line((x - 46, 54 + pai * 78 + 30, x - 46, y, x - 8, y), fill=CINZA, width=4)
        cor = LARANJA if forte else AZUL
        if nome in pastas:
            d.rounded_rectangle((x, y - 26, x + 24, y - 6), 5, fill=cor)
            d.rounded_rectangle((x, y - 18, x + 52, y + 26), 6, fill=cor)
        else:
            d.polygon([(x, y - 26), (x + 30, y - 26), (x + 44, y - 12), (x + 44, y + 26), (x, y + 26)], fill='white', outline=cor, width=5)
        d.text((x + 70, y), nome, font=MONO(38), fill=cor if forte else ESCURO, anchor='lm')
        if obs:
            d.text((880, y), obs, font=F(34, forte), fill=cor if forte else CINZA, anchor='lm')
    salvar(im, IMG / 'onde_fica_o_readme.png')


def tela_do_monitor():
    """A tela do Monitor para o README da AT06: o texto é o da execução real; a janela é desenhada."""
    t = json.loads((BUILD / 'execucoes.json').read_text(encoding='utf-8'))['programas']['SA3_MonitorDeTurno_aula15']['execucoes'][0]['tela']
    t = t[t.index('Arquivo leituras'):]
    linhas = t[:t.index('\n\n1 - Registrar')].split('\n')
    assert len(linhas) == 10
    f = MONO(26)
    im = Image.new('RGB', (1010, 40 + 38 * len(linhas)), '#0C0C0C')
    d = ImageDraw.Draw(im)
    for i, l in enumerate(linhas):
        d.text((24, 38 + 38 * i), l, font=f, fill='#CCCCCC', anchor='lm')
    salvar(im, GAB.parent / 'README' / 'monitor-de-turno' / 'img' / 'tela.png', 96)


# ---------------------------------------------------------------- AT02 — caça ao README
CARTAS = {
    'A': """# Caça ao Tesouro

Jogo de adivinhar em que casa do mapa está o tesouro.

## O que ele faz

- Esconde o tesouro numa casa de 1 a 20
- Diz se o palpite está quente ou frio
- Conta os palpites

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra a pasta `CacaAoTesouro` no Visual Studio
3. Execute com **Ctrl + F5**
4. Digite um número de 1 a 20

## Exemplo

```text
Palpite: 8
Está quente!
Palpite: 9
Achou, em 2 palpites.
```

## Autoria

Duda, no curso Técnico em Desenvolvimento de Sistemas.
""",
    'B': """# projeto final v2

fiz para o trabalho. agora vai!!

ainda falta arrumar umas coisas. se der erro, feche e abra de novo

obs: não mexer no arquivo antigo
""",
    'C': """# Cronômetro do Kart

Mostra a volta mais rápida e a média das voltas de uma corrida de kart.

## O que ele faz

- Pergunta o tempo de 5 voltas, em segundos
- Mostra a volta mais rápida e a média

## Exemplo

```text
Volta 1: 42,5
Volta 2: 41,8
Volta 3: 43,0
Volta 4: 41,2
Volta 5: 42,0
Mais rápida: volta 4, com 41,2 s
Média: 42,1 s
```

## Autoria

Caio e Nina, no curso Técnico em Desenvolvimento de Sistemas.
""",
    'D': """# MetaPassos

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra a pasta `MetaPassos` no Visual Studio
3. Execute com **Ctrl + F5**
4. Digite os passos de cada dia, de segunda a sexta

## Exemplo

```text
Segunda: 6000
Terça: 9500
Quarta: 8000
Quinta: 4500
Sexta: 10200
Dias na meta: 3
```
""",
}
assert round((42.5 + 41.8 + 43.0 + 41.2 + 42.0) / 5, 1) == 42.1 and sum(p >= 8000 for p in (6000, 9500, 8000, 4500, 10200)) == 3
CSS = """
* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 }
h1 { font-size: 21pt; border-bottom: 1px solid #d1d9e0; padding-bottom: 5px; margin: 0 0 9px } h2 { font-size: 14.5pt; border-bottom: 1px solid #d1d9e0; padding-bottom: 3px; margin: 13px 0 7px }
p, li { font-size: 11.5pt; line-height: 1.4; margin: 5px 0 } ul, ol { padding-left: 24px; margin: 5px 0 }
code { font-family: Consolas, monospace; background: #eff1f3; padding: 1px 5px; border-radius: 5px; font-size: 10.5pt }
pre { background: #f6f8fa; padding: 9px 13px; border-radius: 6px; margin: 7px 0 } pre code { background: none; padding: 0; line-height: 1.35 }
"""


def html(md):
    return markdown.markdown(md, extensions=['fenced_code', 'sane_lists', 'tables'])


def cartas(nav):
    """Quatro cartas, duas por página A4 deitada: um jogo por dupla."""
    corpo = ''.join(f'<section><div class="aba"><b>{c}</b><span>README.md</span></div><div class="md">{html(t)}</div></section>' for c, t in CARTAS.items())
    css = CSS + """@page { size: A4 landscape; margin: 0 } main { width: 297mm; display: grid; grid-template-columns: 148.5mm 148.5mm }
    section { height: 209.5mm; padding: 8mm; break-inside: avoid; border-right: 1px dashed #8c959f; overflow: hidden }
    .aba { display: flex; align-items: center; gap: 12px; margin-bottom: 9px; color: #59636e; font-size: 11pt } .aba b { background: #E8771E; color: white; font-size: 20pt; border-radius: 9px; padding: 1px 13px }
    .md { border: 1px solid #d1d9e0; border-radius: 8px; padding: 14px 18px }"""
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main>{corpo}</main>')
    estouro = pag.evaluate("[...document.querySelectorAll('section')].map(s => s.scrollHeight - s.clientHeight)")
    assert max(estouro) <= 0, estouro
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_Caca_ao_README_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    pag.set_viewport_size({'width': 1123, 'height': 792})
    img = ATV / 'img' / 'cartas_readme.png'
    img.parent.mkdir(exist_ok=True)
    pag.screenshot(path=str(img))
    pag.close()
    print('cartas: 4, em 2 páginas')


FONTE_MD = """# Placar de vôlei

Mostra quem ganhou **mais sets**.

## Como executar

1. Baixe o projeto
2. Tecle `Ctrl + F5`

- Pergunta os pontos
- Mostra o placar
"""


def markdown_vira_pagina(nav):
    css = CSS + """body { width: 1160px; padding: 14px; background: white } main { display: grid; grid-template-columns: 1fr 70px 1fr; align-items: center }
    .cx { border: 2px solid #8c959f; border-radius: 10px; overflow: hidden; height: 430px } .t { background: #5B6B7F; color: white; font-weight: 700; font-size: 14pt; padding: 7px 16px }
    .f { background: #1e1e1e } .f pre { background: none; color: #dcdcdc; margin: 0; padding: 14px 18px; font: 14.5pt/1.42 Consolas, monospace } .r { padding: 14px 22px }
    .f b { color: #F6A65B; font-weight: 700 } .s { text-align: center; font-size: 44pt; color: #E8771E; font-weight: 700 }"""
    import re
    fonte = re.sub(r'^(#+|\d\.|-)', r'<b>\1</b>', FONTE_MD.strip(), flags=re.M).replace('**mais sets**', '<b>**</b>mais sets<b>**</b>').replace('`Ctrl + F5`', '<b>`</b>Ctrl + F5<b>`</b>')
    pag = nav.new_page(viewport={'width': 1160, 'height': 470}, device_scale_factor=1.6)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main><div class="cx f"><div class="t">O que você escreve: README.md</div><pre>{fonte}</pre></div><div class="s">&#8594;</div>'
                    f'<div class="cx"><div class="t">O que aparece no GitHub</div><div class="r">{html(FONTE_MD)}</div></div></main>')
    pag.screenshot(path=str(IMG / 'markdown_vira_pagina.png'), full_page=True)
    pag.close()
    print('img/markdown_vira_pagina.png')


if __name__ == '__main__':
    computador_e_nuvem()
    onde_fica_o_readme()
    tela_do_monitor()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        markdown_vira_pagina(nav)
        nav.close()
