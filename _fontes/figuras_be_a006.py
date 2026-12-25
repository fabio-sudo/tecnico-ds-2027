# -*- coding: utf-8 -*-
"""Figuras da Aula 6 de Back-End: as seis aulas da SA1, de quem é a bateria, os três lugares de um objeto novo, a tabela de testes,
o VAR, e, em PDF, as cartas da rubrica (AT01) e os cartões da prova (AT05).

Os códigos das cartas são os de codigo_be_a006.py: compilados e executados, os quatro mostram a mesma tela.
Uso: python figuras_be_a006.py
"""
import html
import re
import shutil

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import codigo_be_a006 as c
import figuras_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a002 import seta_h
from figuras_be_a003 import VERM_CLARO, sinal

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
f13.AULA = c.AULA
salvar = f13.salvar


def mapa():
    """As seis aulas da SA1, em degraus."""
    im = Image.new('RGB', (1900, 760), 'white')
    d = ImageDraw.Draw(im)
    passos = (('A ficha', 'cada máquina\né um objeto'), ('Sabe fazer', 'nasce completa\ne calcula'), ('Se protege', 'recusa o dado\nsem sentido'),
              ('Lista e ordem', 'o status fechado,\na ficha na ficha'), ('O desenho', 'cinco arquivos\numa página'), ('A entrega', 'testada, explicada\ne enviada'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (LARANJA, LAR_CLARO) if i == 5 else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 108, y + 18, x + 182, y + 92), fill=cor)
        d.text((x + 145, y + 55), str(i + 1), font=F(44), fill='white', anchor='mm')
        d.text((x + 145, y + 128), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(30, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'O cadastro da oficina', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), 'um passo por aula', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas.png')


def _cartao(d, x, y, w, nome, linhas, cor, fundo='white', tam=36):
    h = 74 + 62 * len(linhas) + 14
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=fundo, outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + 70), 16, fill=cor)
    d.rectangle((x, y + 40, x + w, y + 70), fill=cor)
    d.text((x + w / 2, y + 36), nome, font=F(tam), fill='white', anchor='mm')
    for i, t in enumerate(linhas):
        d.text((x + 24, y + 108 + i * 62), t, font=F(tam, False), fill=ESCURO, anchor='lm')
    return y + h


def bateria():
    """Lia e Caio jogam uma partida cada, com o mesmo controle. Os números são das execuções AT01_A e AT01_B com dois jogadores."""
    im = Image.new('RGB', (1800, 700), 'white')
    d = ImageDraw.Draw(im)
    d.text((900, 40), 'A Lia joga uma partida e empresta o controle. O Caio joga mais uma.', font=F(40), fill=ESCURO, anchor='mm')
    for x, ok, t in ((30, False, 'A bateria está no jogador'), (920, True, 'A bateria está no controle')):
        cor = VERDE if ok else VERMELHO
        d.rounded_rectangle((x, 96, x + 850, 680), 24, fill=VERDE_CLARO if ok else VERM_CLARO, outline=cor, width=6)
        d.text((x + 380, 146), t, font=F(42), fill=cor, anchor='mm')
        sinal(d, x + 780, 146, 66, ok)
    _cartao(d, 70, 210, 350, 'Lia', ['Bateria: 85%'], AZUL)
    _cartao(d, 480, 210, 350, 'Caio', ['Bateria: 85%'], AZUL)
    d.multiline_text((455, 540), 'Um controle só, com duas baterias.\nAs duas estão erradas.', font=F(38, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
    _cartao(d, 950, 210, 250, 'Lia', ['usa o azul'], AZUL)
    _cartao(d, 950, 400, 250, 'Caio', ['usa o azul'], AZUL)
    _cartao(d, 1390, 300, 350, 'Controle azul', ['Bateria: 70%'], VERDE)
    for y in (284, 474):
        d.line((1210, y, 1372, 380), fill=ESCURO, width=7)
    d.polygon([(1388, 380), (1354, 362), (1354, 398)], fill=ESCURO)
    d.text((1345, 612), 'Uma bateria só, com duas partidas a menos.', font=F(38, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'de_quem_e_a_bateria.png')


def tres_lugares():
    im = Image.new('RGB', (1800, 800), 'white')
    d = ImageDraw.Draw(im)
    blocos = (('1. Criar', 'o objeto nasce completo', ('Controle verde = new Controle(60);', 'Jogador nina = new Jogador("Nina", verde);'), AZUL),
              ('2. Usar', 'chame os métodos', ('nina.Controle.Jogar();',), VERDE),
              ('3. Pôr no vetor', 'senão, ele não aparece na tela', ('Jogador[] jogadores = { lia, caio, nina };',), LARANJA))
    y = 20
    for t, s, ls, cor in blocos:
        h = 110 + 64 * len(ls)
        d.rounded_rectangle((20, y, 1780, y + h), 20, fill='white', outline=cor, width=6)
        d.text((50, y + h / 2 - 24), t, font=F(46), fill=cor, anchor='lm')
        d.text((50, y + h / 2 + 32), s, font=F(31, False), fill=CINZA, anchor='lm')
        d.rounded_rectangle((550, y + 24, 1756, y + h - 24), 14, fill='#EEF3FA')
        for i, l in enumerate(ls):
            d.text((580, y + 88 + i * 64 - (0 if len(ls) > 1 else 1)), l, font=MONO(40), fill=ESCURO, anchor='lm')
        y += h + 22
    d.rounded_rectangle((20, y, 1780, y + 96), 20, fill=CLARO)
    d.text((900, y + 48), 'As classes e o laço não mudam.', font=F(44), fill=AZUL, anchor='mm')
    salvar(im.crop((0, 0, 1800, y + 116)), IMG / 'tres_lugares.png')


def ciclo():
    im = Image.new('RGB', (1840, 420), 'white')
    d = ImageDraw.Draw(im)
    passos = (('Escreva', 'o que você\nespera'), ('Digite', 'uma linha\nde teste'), ('Execute', 'e leia a\nmensagem'), ('Compare', 'é o que você\nescreveu?'), ('Apague', 'a linha, e\nsó então siga'))
    for i, (t, s) in enumerate(passos):
        x, cor = 20 + i * 366, LARANJA if i == 0 else AZUL
        d.rounded_rectangle((x, 60, x + 300, 380), 22, fill=LAR_CLARO if i == 0 else CLARO, outline=cor, width=6)
        d.ellipse((x + 113, 22, x + 187, 96), fill=cor)
        d.text((x + 150, 59), str(i + 1), font=F(44), fill='white', anchor='mm')
        d.text((x + 150, 152), t, font=F(46), fill=cor, anchor='mm')
        d.multiline_text((x + 150, 264), s, font=F(36, False), fill=ESCURO, anchor='mm', align='center', spacing=12)
        if i < 4:
            seta_h(d, x + 306, x + 362, 220, CINZA)
    salvar(im, IMG / 'ciclo_do_teste.png')


def var():
    im = Image.new('RGB', (1800, 560), 'white')
    d = ImageDraw.Draw(im)
    for x, w, t, cor, fundo, ls in ((20, 760, 'Quem está no VAR', AZUL, CLARO, ('Escolhe 4 casos da tabela.', 'Compara o código com o desenho.', 'Escreve só o que viu.', 'Não conserta nada.')),
                                 (1130, 650, 'Quem fez o programa', VERDE, VERDE_CLARO, ('Olha o lance.', 'Descobre a causa.', 'Decide e corrige.', 'Grava e envia.'))):
        d.rounded_rectangle((x, 20, x + w, 540), 26, fill=fundo, outline=cor, width=7)
        d.text((x + w / 2, 80), t, font=F(48), fill=cor, anchor='mm')
        for i, l in enumerate(ls):
            y = 180 + i * 90
            d.ellipse((x + 40, y - 14, x + 68, y + 14), fill=cor)
            d.text((x + 90, y), l, font=F(39, False), fill=ESCURO, anchor='lm')
    seta_h(d, 806, 1104, 250, ESCURO)
    d.text((955, 200), '“Olha esse', font=F(38), fill=ESCURO, anchor='mm')
    d.text((955, 310), 'lance.”', font=F(38), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'var.png')


# ---------------------------------------------------------------- AT01 — as cartas, e AT05 — os cartões da prova
def colorir(codigo):
    """Só três cores, para a carta impressa em preto e branco continuar clara."""
    t = html.escape(codigo.strip(), quote=False)
    t = re.sub(r'(//[^\n]*)', r'<i>\1</i>', t)
    return re.sub(r'\b(public|private|class|const|int|string|void|if|throw|new|get|set)\b', r'<b>\1</b>', t)


CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 }
.aba { display: flex; align-items: center; gap: 12px; margin-bottom: 7px; color: #59636e; font-size: 11pt } .aba strong { background: #E8771E; color: white; font-size: 20pt; border-radius: 9px; padding: 0 13px }
pre { margin: 0; border: 1px solid #8c959f; border-radius: 8px; padding: 8px 10px; font-family: Consolas, monospace; font-size: 8.8pt; line-height: 1.27; background: #fafbfc } b { color: #0B4F9C } i { color: #2E7D32; font-style: normal }"""


def sem_estouro(pag, seletor):
    e = pag.evaluate("s => [...document.querySelectorAll(s)].map(e => [e.scrollHeight - e.clientHeight, e.scrollWidth - e.clientWidth])", seletor)
    assert max(max(v) for v in e) <= 0, e


def cartas(nav):
    """Quatro cartas, duas por página A4 deitada: um jogo por equipe de quatro."""
    sec = {n: f'<section><div class="aba"><strong>{n}</strong><span>O controle sem fio</span></div><pre>{colorir(t)}</pre></section>' for n, (t, _) in c.CARTAS.items()}
    css = CSS + """@page { size: A4 landscape; margin: 0 } main { width: 297mm; display: grid; grid-template-columns: 148.5mm 148.5mm }
    section { height: 209.5mm; padding: 5mm 6mm; break-inside: avoid; border-right: 1px dashed #8c959f; overflow: hidden }"""
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main>{"".join(sec.values())}</main>')
    sem_estouro(pag, 'section, pre')
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_da_Rubrica_AT01.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    pag = nav.new_page(viewport={'width': 2232, 'height': 1000}, device_scale_factor=1)
    pag.set_content(f'<meta charset="utf-8"><style>{CSS} main {{ display: grid; grid-template-columns: repeat(4, 545px); gap: 12px; padding: 8px }} </style><main>{"".join(sec.values())}</main>')
    (ATV / 'img').mkdir(exist_ok=True)
    pag.locator('main').screenshot(path=str(ATV / 'img' / 'cartas_da_rubrica.png'))
    pag.close()
    print('cartas: 4, em 2 páginas')


NOTICIAS = {'X': ('A leitura da PRENSA-11 hoje foi de <b>85 °C</b>.', 'A PRENSA-02 foi para a manutenção.', 'Chegou a <b>ordem 104</b>, da PRENSA-11: “Instalar a grade de proteção”. Carla Dias já começou.', 'Davi Reis terminou a ordem 102.'),
            'Y': ('A leitura da PRENSA-12 hoje foi de <b>75 °C</b>.', 'A PRENSA-05 foi para a manutenção.', 'Chegou a <b>ordem 104</b>, da PRENSA-12: “Trocar a mangueira de óleo”. Davi Reis já começou.', 'Carla Dias começou a ordem 103.')}


def cartoes(nav):
    """Dois cartões por folha A4 em pé: X em cima, Y embaixo."""
    sec = ''
    for t, dados in c.TURNOS.items():
        nome, limite, ano = dados['placa']
        casos = ''.join(f'<tr><td>P{i + 1}</td><td><code>{html.escape(l, quote=False)}</code></td><td>{"ordens" if "ordem1" in l else "maquinas"}</td></tr>' for i, l in enumerate(dados['casos']))
        sec += f'''<section><header><strong>{t}</strong><span>Cartão da prova · SA1 · Cadastro da oficina</span></header>
        <div class="topo"><div class="placa"><small>METALÚRGICA HORIZONTE</small><big>{nome}</big><p>LIMITE: {limite} °C</p><p>ANO: {ano}</p></div>
        <div><h2>Parte A — As notícias do turno</h2><ol>{''.join(f'<li>{n}</li>' for n in NOTICIAS[t])}</ol></div></div>
        <h2>Parte B — As linhas de teste</h2><table><tr><th>Teste</th><th>A linha</th><th>Antes do vetor</th></tr>{casos}</table>
        <footer>Uma linha de cada vez. Escreva o que espera, execute, compare e apague a linha. Empresa, pessoas e dados fictícios.</footer></section>'''
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 portrait; margin: 0 }
    section { width: 210mm; height: 148mm; padding: 7mm 11mm 5mm; overflow: hidden; border-bottom: 1px dashed #8c959f } header { display: flex; align-items: center; gap: 12px; font-size: 13pt; color: #59636e }
    header strong { background: #E8771E; color: white; font-size: 22pt; border-radius: 9px; padding: 0 15px } h2 { font-size: 13pt; color: #0B4F9C; margin: 9px 0 5px }
    .topo { display: grid; grid-template-columns: 58mm 1fr; gap: 7mm; margin-top: 6px } .placa { border: 3px solid #1f2328; border-radius: 10px; text-align: center; background: #EDEFF2; padding: 9px 4px; align-self: center }
    .placa small { font-weight: 700; letter-spacing: .5px } .placa big { display: block; font-size: 23pt; font-weight: 800; margin: 2px 0 } .placa p { margin: 1px; font-size: 13pt; font-weight: 600 }
    ol { margin: 0; padding-left: 20px; font-size: 12pt; line-height: 1.42 } table { width: 100%; border-collapse: collapse; font-size: 11.5pt } th, td { border: 1px solid #8c959f; padding: 3.5px 8px; text-align: left }
    th { background: #E6EEF8 } code { font-family: Consolas, monospace; font-size: 11.5pt } footer { margin-top: 7px; font-size: 10pt; color: #59636e }"""
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{sec}')
    sem_estouro(pag, 'section')
    pag.pdf(path=str(c.AVAL / 'Cartoes_da_Prova_AT05.pdf'), prefer_css_page_size=True, print_background=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'cartoes_da_prova.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1120})
    pag.close()
    print('cartões da prova: X e Y')


def telas_do_visual_studio():
    """As duas telas reais da Aula 3: a recusa durante a execução e a linha que não compila."""
    for nome in ('vs_porteiro_recusou.png', 'vs_porta_nao_existe.png'):
        shutil.copyfile(c.UC / 'Aula_003' / 'img' / nome, IMG / nome)


if __name__ == '__main__':
    for f in (mapa, bateria, tres_lugares, ciclo, var, telas_do_visual_studio):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        cartoes(nav)
        nav.close()
