# -*- coding: utf-8 -*-
"""Figuras da Aula 7 de Back-End: o vetor e a lista, a mesma ficha em duas listas, o que some com o todo, quem faz o new, onde fica o
losango, o ciclo da dupla no Git, as seis aulas da SA2 e, em PDF, as cartas e o tabuleiro da AT02.

Uso: python figuras_be_a007.py
"""
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import codigo_be_a007 as c
import figuras_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a002 import seta_h
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a005 import uml
from figuras_be_a006 import sem_estouro

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
f13.AULA = c.AULA
salvar = f13.salvar


def losango(d, x, y, cheio, w=70, h=34, cor=ESCURO):
    """Desenha a partir da ponta esquerda (x, y) e devolve o x da ponta direita."""
    p = [(x, y), (x + w / 2, y - h / 2), (x + w, y), (x + w / 2, y + h / 2)]
    d.polygon(p, fill=cor if cheio else 'white')
    d.line(p + [p[0], p[1]], fill=cor, width=7, joint='curve')
    return x + w


def seta_reta(d, x0, y0, x1, y1, cor=ESCURO, larg=6, ponta=26):
    """Seta em qualquer direção, com a ponta aberta."""
    import math
    d.line((x0, y0, x1, y1), fill=cor, width=larg)
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (-.45, .45):
        d.line((x1, y1, x1 - ponta * math.cos(a + s), y1 - ponta * math.sin(a + s)), fill=cor, width=larg)


def vetor_e_lista():
    im = Image.new('RGB', (1800, 720), 'white')
    d = ImageDraw.Draw(im)
    itens = ('Poção', 'Escudo', 'Mapa')
    d.text((40, 50), 'Vetor: string[3]', font=F(46), fill=VERMELHO, anchor='lm')
    d.text((40, 106), 'o tamanho é decidido no começo', font=F(34, False), fill=CINZA, anchor='lm')
    for i, t in enumerate(itens):
        x = 40 + i * 300
        d.rectangle((x, 150, x + 300, 270), fill=VERM_CLARO, outline=VERMELHO, width=6)
        d.text((x + 150, 210), t, font=F(42), fill=ESCURO, anchor='mm')
        d.text((x + 150, 298), str(i), font=MONO(34), fill=CINZA, anchor='mm')
    d.rounded_rectangle((1200, 150, 1480, 270), 18, fill='white', outline=CINZA, width=5)
    d.text((1340, 210), 'Chave', font=F(42), fill=ESCURO, anchor='mm')
    sinal(d, 1100, 210, 74, False)
    d.text((1510, 210), 'não cabe', font=F(38), fill=VERMELHO, anchor='lm')
    d.line((40, 356, 1760, 356), fill='#D5DBE3', width=4)
    d.text((40, 420), 'Lista: List<string>', font=F(46), fill=VERDE, anchor='lm')
    d.text((40, 476), 'cresce a cada Add', font=F(34, False), fill=CINZA, anchor='lm')
    for i, t in enumerate(itens + ('Chave',)):
        x = 40 + i * 300
        d.rectangle((x, 520, x + 300, 640), fill=LAR_CLARO if i == 3 else VERDE_CLARO, outline=LARANJA if i == 3 else VERDE, width=6)
        d.text((x + 150, 580), t, font=F(42), fill=ESCURO, anchor='mm')
        d.text((x + 150, 668), str(i), font=MONO(34), fill=CINZA, anchor='mm')
    seta_reta(d, 1384, 580, 1256, 580, LARANJA, 8, 30)
    d.text((1400, 580), 'Add("Chave")', font=MONO(42), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'vetor_e_lista.png')


def _ficha(d, x, y, w, nome, linhas, cor, tam=34, fundo='white'):
    h = 66 + 50 * len(linhas) + 16
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=fundo, outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + 62), 16, fill=cor)
    d.rectangle((x, y + 36, x + w, y + 62), fill=cor)
    d.text((x + w / 2, y + 33), nome, font=F(tam), fill='white', anchor='mm')
    for i, t in enumerate(linhas):
        d.text((x + 22, y + 92 + i * 50), t, font=F(tam - 2, False), fill=ESCURO, anchor='lm')
    return y + h


def mesma_ficha():
    """Uma jogadora, dois times: as listas guardam a mesma ficha, como em duas variáveis (Aula 1)."""
    im = Image.new('RGB', (1800, 760), 'white')
    d = ImageDraw.Draw(im)
    d.text((900, 42), 'A Bia está em duas listas. A ficha dela é uma só.', font=F(44), fill=ESCURO, anchor='mm')
    fim = [_ficha(d, 40, 130, 420, 'Escola', ['Elenco: 3'], AZUL), _ficha(d, 40, 510, 420, 'Seleção da cidade', ['Elenco: 2'], AZUL)]
    fichas = (('Caio', ['goleiro'], VERDE, 100), ('Lia', ['meia'], VERDE, 252), ('Bia', ['atacante', 'com lesão'], LARANJA, 404), ('Nina', ['zagueira'], VERDE, 606))
    for n, ls, cor, y in fichas:
        _ficha(d, 1080, y, 400, n, ls, cor, fundo=LAR_CLARO if n == 'Bia' else 'white')
    for y in (166, 318, 470):
        seta_reta(d, 470, 192, 1070, y)
    for y in (500, 672):
        seta_reta(d, 470, 572, 1070, y)
    d.multiline_text((1640, 480), 'Mudou aqui,\nos dois\ntimes veem.', font=F(36), fill=LARANJA, anchor='mm', align='center', spacing=10)
    salvar(im, IMG / 'mesma_ficha.png')


def apagou_o_todo():
    im = Image.new('RGB', (1800, 800), 'white')
    d = ImageDraw.Draw(im)
    for x, nome, cor, fundo, todo, partes, ok, t1, t2 in (
            (20, 'AGREGAÇÃO', VERDE, VERDE_CLARO, 'Time', ('Bia', 'Caio', 'Lia'), True, 'O time acabou.', 'Os jogadores continuam.'),
            (920, 'COMPOSIÇÃO', AZUL, CLARO, 'Partida', ('12 min', '35 min', '41 min'), False, 'A partida foi apagada.', 'Os gols somem junto.')):
        d.rounded_rectangle((x, 20, x + 860, 780), 26, fill=fundo, outline=cor, width=7)
        xt = losango(d, x + 250, 92, nome == 'COMPOSIÇÃO', 96, 48)
        d.text((xt + 30, 92), nome, font=F(50), fill=cor, anchor='lm')
        d.rounded_rectangle((x + 290, 170, x + 570, 280), 18, fill='white', outline=VERMELHO, width=6)
        d.line((x + 290, 280, x + 570, 170), fill='#EDB4AE', width=12)
        d.line((x + 290, 170, x + 570, 280), fill='#EDB4AE', width=12)
        d.text((x + 430, 225), todo, font=F(48), fill=ESCURO, anchor='mm')
        sinal(d, x + 570, 172, 62, False)
        for i, p in enumerate(partes):
            px = x + 40 + i * 270
            if ok:
                d.rounded_rectangle((px, 400, px + 240, 510), 18, fill='white', outline=cor, width=6)
                d.text((px + 120, 455), p, font=F(44), fill=ESCURO, anchor='mm')
            else:
                for k in range(0, 240, 30):
                    for yy in (400, 510):
                        d.line((px + k, yy, px + k + 16, yy), fill=CINZA, width=4)
                for k in range(0, 110, 28):
                    for xx in (px, px + 240):
                        d.line((xx, 400 + k, xx, 400 + k + 15), fill=CINZA, width=4)
                d.text((px + 120, 455), p, font=F(44, False), fill='#A9B3C0', anchor='mm')
        d.text((x + 430, 610), t1, font=F(42, False), fill=ESCURO, anchor='mm')
        d.text((x + 430, 690), t2, font=F(50), fill=cor, anchor='mm')
    salvar(im, IMG / 'apagou_o_todo.png')


def quem_faz_o_new():
    """As duas linhas que mostram a diferença no código."""
    im = Image.new('RGB', (1800, 720), 'white')
    d = ImageDraw.Draw(im)
    for y, nome, cor, fundo, ls, frase, cheio in (
            (20, 'Agregação', VERDE, VERDE_CLARO, ('public void Convocar(Jogador jogador)', '{', '    Elenco.Add(jogador);', '}'), 'O objeto chega pronto\npelos parênteses.', False),
            (380, 'Composição', AZUL, CLARO, ('public void RegistrarGol(int minuto, Jogador autor)', '{', '    Gols.Add(new Gol(minuto, autor));', '}'), 'O new fica aqui dentro:\na parte nasce com o todo.', True)):
        d.rounded_rectangle((20, y, 1780, y + 320), 24, fill=fundo, outline=cor, width=6)
        xt = losango(d, 50, y + 52, cheio, 80, 40)
        d.text((xt + 24, y + 52), nome, font=F(46), fill=cor, anchor='lm')
        d.rounded_rectangle((50, y + 96, 1230, y + 300), 14, fill='white', outline='#C6CFDA', width=3)
        for i, l in enumerate(ls):
            yy = y + 126 + i * 48
            if i == 2:
                d.rectangle((62, yy - 23, 1218, yy + 24), fill='#FFF0B8')
            d.text((74, yy), l, font=MONO(37), fill=ESCURO, anchor='lm')
        d.multiline_text((1505, y + 196), frase, font=F(38), fill=ESCURO, anchor='mm', align='center', spacing=14)
    salvar(im, IMG / 'quem_faz_o_new.png')


def onde_fica_o_losango():
    cx = c.ler(c.AT04_SOL)
    im = Image.new('RGB', (1800, 520), 'white')
    d = ImageDraw.Draw(im)
    p, g = cx['Partida'], cx['Gol']
    uml(d, 40, 60, 520, 'Partida', p['dados'], None, 36)
    uml(d, 1240, 60, 520, 'Gol', g['dados'], None, 36)
    y = 180
    x = losango(d, 566, y, True, 96, 46)
    seta_reta(d, x, y, 1234, y, larg=7, ponta=36)
    d.text((740, y - 44), '1', font=F(46), fill=ESCURO, anchor='mm')
    d.text((1130, y - 44), '0..*', font=F(46), fill=ESCURO, anchor='mm')
    for xx, yy, n in ((612, y + 82, 1), (1130, y + 82, 2)):
        d.line((xx, y + 26, xx, yy - 34), fill=LARANJA, width=5)
        d.ellipse((xx - 34, yy - 34, xx + 34, yy + 34), fill=LARANJA)
        d.text((xx, yy), str(n), font=F(42), fill='white', anchor='mm')
    for yy, n, t in ((400, 1, 'O losango fica do lado de quem guarda a lista. Procure o List<...> na caixa.'), (470, 2, 'O número da ponta diz quantas partes: uma partida tem nenhum, um ou vários gols.')):
        d.ellipse((40, yy - 26, 92, yy + 26), fill=LARANJA)
        d.text((66, yy), str(n), font=F(34), fill='white', anchor='mm')
        d.text((116, yy), t, font=F(36, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'onde_fica_o_losango.png')


def ciclo_da_dupla():
    im = Image.new('RGB', (1800, 640), 'white')
    d = ImageDraw.Draw(im)
    passos = (('git pull', 'traga o que\no colega enviou'), ('programe', 'uma pessoa digita,\na outra confere'), ('add + commit', 'com a mensagem\nda parte'), ('git push', 'e avise:\n“enviei”'))
    for k, (nome, cor, fundo, y) in enumerate((('Pessoa 1', AZUL, CLARO, 20), ('Pessoa 2', LARANJA, LAR_CLARO, 340))):
        d.rounded_rectangle((20, y, 1780, y + 280), 24, fill=fundo, outline=cor, width=6)
        d.text((150, y + 118), nome, font=F(46), fill=cor, anchor='mm')
        d.text((150, y + 176), 'no seu computador', font=F(26, False), fill=CINZA, anchor='mm')
        for i, (t, s) in enumerate(passos):
            x = 310 + i * 366
            d.rounded_rectangle((x, y + 46, x + 316, y + 236), 18, fill='white', outline=cor, width=5)
            d.text((x + 158, y + 90), t, font=MONO(36) if i != 1 else F(38), fill=ESCURO, anchor='mm')
            d.multiline_text((x + 158, y + 172), s, font=F(32, False), fill=ESCURO, anchor='mm', align='center', spacing=8)
            if i < 3:
                seta_h(d, x + 320, x + 362, y + 141, cor)
    d.line((1566, 260, 1566, 318, 468, 318, 468, 372), fill=ESCURO, width=7)
    d.polygon([(468, 386), (450, 356), (486, 356)], fill=ESCURO)
    d.rounded_rectangle((760, 296, 1290, 342), 10, fill='white')
    d.text((1025, 318), 'só depois do push, o outro começa', font=F(30), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'ciclo_da_dupla.png')


def mapa():
    """As seis aulas da SA2, em degraus."""
    im = Image.new('RGB', (1900, 760), 'white')
    d = ImageDraw.Draw(im)
    passos = (('Juntar', 'ordem com serviços,\nequipe com técnicos'), ('O comum', 'prensa e torno são\nequipamentos'), ('Do seu jeito', 'cada um responde\nà inspeção'),
              ('Perguntar', 'o que o supervisor\nquer saber'), ('Guardar', 'as ordens ficam\nno arquivo'), ('A entrega', 'o equipamento\nsurpresa'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (LARANJA, LAR_CLARO) if i == 0 else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 108, y + 18, x + 182, y + 92), fill=cor)
        d.text((x + 145, y + 55), str(i + 7), font=F(40), fill='white', anchor='mm')
        d.text((x + 145, y + 128), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'Uma oficina, muitos equipamentos', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), 'SA2, em dupla: aulas 7 a 12', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas_sa2.png')


# ---------------------------------------------------------------- AT02 — as cartas e o tabuleiro
CARTAS = (('A', 'uma casa', 'os cômodos dela', ''), ('B', 'um time', 'os jogadores do elenco', ''), ('C', 'uma partida', 'os gols dela', ''),
          ('D', 'uma playlist', 'as músicas que estão nela', ''), ('E', 'um grupo de mensagens', 'as mensagens dele', ''), ('F', 'um jogo de videogame', 'as fases dele', ''),
          ('G', 'uma turma da escola', 'os alunos dela', ''), ('H', 'um grupo de mensagens', 'as pessoas que participam', ''), ('I', 'a mochila do personagem', 'os itens que estão nela', ''))
_LOS = '<svg width="{w}" height="{h}" viewBox="-4 -4 108 58"><polygon points="0,25 50,0 100,25 50,50" fill="{f}" stroke="#1f2328" stroke-width="6"/></svg>'


def cartas(nav):
    """Um jogo por equipe: as nove cartas na página 1 e o tabuleiro na página 2, em A4 deitado."""
    sec = ''.join(f'<section><strong>{l}</strong><p>Apague</p><h2>{todo}</h2><p>O que acontece com</p><h3>{partes}?</h3></section>' for l, todo, partes, _ in CARTAS)
    lado = lambda t, s, ch: (f'<div class="lado"><h1>{t}</h1><p>{s}</p><div class="area">ponha as cartas aqui</div><footer>{_LOS.format(w=108, h=58, f="#1f2328" if ch else "#fff")}'
                             '<span>Nome desta ligação: ______________________</span></footer></div>')
    tab = f'''<article>{lado("SOMEM JUNTO", "Sem o todo, as partes não fazem sentido sozinhas.", True)}{lado("CONTINUAM", "As partes já existiam e seguem sem o todo.", False)}
    <div class="depende"><b>Depende da regra?</b> Se a equipe não chegou a um acordo, ponha a carta aqui e escreva a regra: ____________________________________</div></article>'''
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328; -webkit-print-color-adjust: exact } @page { size: A4 landscape; margin: 0 }
    main { width: 297mm; height: 209.5mm; display: grid; grid-template-columns: repeat(3, 99mm); grid-template-rows: repeat(3, 69.8mm); break-after: page }
    section { position: relative; border: 1px dashed #8c959f; padding: 10mm 7mm 4mm; text-align: center; overflow: hidden }
    section strong { position: absolute; left: 5mm; top: 5mm; background: #E8771E; color: white; font-size: 19pt; border-radius: 8px; padding: 0 12px }
    section p { margin: 0; font-size: 13pt; color: #59636e } h2 { margin: 1mm 0 5mm; font-size: 21pt; color: #0B4F9C; line-height: 1.15 } h3 { margin: 1mm 0 0; font-size: 19pt; line-height: 1.18 }
    article { width: 297mm; height: 209.5mm; padding: 9mm 11mm; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 22mm; gap: 6mm; overflow: hidden }
    .lado { border: 3px solid #0B4F9C; border-radius: 14px; padding: 5mm 7mm; display: flex; flex-direction: column } .lado + .lado { border-color: #2E7D32 }
    h1 { margin: 0; font-size: 28pt; color: #0B4F9C } .lado + .lado h1 { color: #2E7D32 } .lado p { margin: 1mm 0 3mm; font-size: 14pt }
    .area { flex: 1; border: 2px dashed #b8c2cf; border-radius: 10px; color: #b8c2cf; font-size: 15pt; display: flex; align-items: center; justify-content: center }
    footer { display: flex; align-items: center; gap: 6mm; margin-top: 4mm; font-size: 14pt } .depende { grid-column: 1 / 3; border: 2px solid #E8771E; border-radius: 12px; padding: 4mm 7mm; font-size: 13pt }"""
    pag = nav.new_page(viewport={'width': 1123, 'height': 1586}, device_scale_factor=1.4)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main>{sec}</main>{tab}')
    sem_estouro(pag, 'section, article, .lado')
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_e_Tabuleiro_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    (ATV / 'img').mkdir(exist_ok=True)
    pag.locator('main').screenshot(path=str(ATV / 'img' / 'cartas_at02.png'))
    pag.locator('article').screenshot(path=str(ATV / 'img' / 'tabuleiro_at02.png'))
    pag.close()
    print('AT02: 9 cartas e o tabuleiro')


if __name__ == '__main__':
    for f in (vetor_e_lista, mesma_ficha, apagou_o_todo, quem_faz_o_new, onde_fica_o_losango, ciclo_da_dupla, mapa):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        nav.close()
