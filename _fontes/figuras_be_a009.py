# -*- coding: utf-8 -*-
"""Figuras da Aula 9 de Back-End: a fila de if com o esquecimento, um pedido e quatro respostas, a promessa da base e as respostas, quem escolhe
a resposta é o objeto, família ou habilidade, o contrato assinado, os três sinais novos do diagrama, a lista da inspeção, as seis aulas da SA2
e, em PDF, as cartas da AT02 e as placas da AT04.

Uso: python figuras_be_a009.py
"""
import math

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import codigo_be_a009 as c
import figuras_a013 as f13
import figuras_be_a008 as f8
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a006 import sem_estouro

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
f13.AULA = c.AULA
salvar = f13.salvar
AMARELO = f8.AMARELO
AZ_CLARO = '#D5E8D4'


def tela(w, h):
    im = Image.new('RGB', (w, h), 'white')
    return im, ImageDraw.Draw(im)


def tracejada(d, pontos, larg=7, cor=ESCURO, traco=26, vao=16):
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        n = math.hypot(x1 - x0, y1 - y0)
        t = 0
        while t < n:
            a, b = t / n, min(t + traco, n) / n
            d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=cor, width=larg)
            t += traco + vao


def assina(d, x0, y0, x1, y1, tam=44, larg=7, cor=ESCURO):
    """A ligação do contrato: linha tracejada, com o triângulo vazio encostado na interface."""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - tam * math.cos(a), y1 - tam * math.sin(a)
    tracejada(d, ((x0, y0), (bx, by)), larg, cor)
    p = [(x1, y1), (bx - tam * .58 * math.sin(a), by + tam * .58 * math.cos(a)), (bx + tam * .58 * math.sin(a), by - tam * .58 * math.cos(a))]
    d.polygon(p, fill='white')
    d.line(p + [p[0], p[1]], fill=cor, width=larg, joint='curve')


def balao(d, x, y, w, h, texto, cor, fundo, fonte, bico=None):
    d.rounded_rectangle((x, y, x + w, y + h), 26, fill=fundo, outline=cor, width=6)
    if bico:
        bx, by, px, py = bico
        d.polygon(((bx - 22, by), (bx + 22, by), (px, py)), fill=cor)
    d.multiline_text((x + w / 2, y + h / 2), texto, font=fonte, fill=ESCURO, anchor='mm', align='center', spacing=10)


def fila_de_if():
    """Cada ação tem a sua fila; no Defender, o arqueiro foi esquecido e caiu no else."""
    im, d = tela(1800, 660)
    d.text((40, 46), 'Cada ação tem a sua fila. É fácil esquecer alguém.', font=F(46), fill=ESCURO, anchor='lm')
    col, x0, w, h, y0 = ('guerreiro', 'mago', 'arqueiro'), 420, 440, 130, 180
    for i, t in enumerate(col):
        d.text((x0 + w * i + w / 2, 134), t, font=F(42), fill=AZUL, anchor='mm')
    linhas = (('Atacar()', ('golpe de espada', 'bola de fogo', 'flecha certeira')), ('Defender()', ('levanta o escudo', 'cria uma barreira\nde magia', 'cria uma barreira\nde magia')))
    for k, (acao, cel) in enumerate(linhas):
        y = y0 + k * (h + 20)
        d.text((40, y + h / 2), acao, font=MONO(46), fill=ESCURO, anchor='lm')
        for i, t in enumerate(cel):
            ruim = k == 1 and i == 2
            x = x0 + w * i
            d.rounded_rectangle((x + 8, y, x + w - 8, y + h), 18, fill=VERM_CLARO if ruim else CLARO, outline=VERMELHO if ruim else AZUL, width=8 if ruim else 4)
            d.multiline_text((x + w / 2, y + h / 2), t, font=F(36, ruim), fill=ESCURO, anchor='mm', align='center', spacing=6)
    y = y0 + 2 * (h + 20)
    d.text((x0 + 2.5 * w, y + 26), 'esquecido no else', font=F(38), fill=VERMELHO, anchor='mm')
    d.text((40, y + 90), 'E as outras ações: correr, pular, comemorar…', font=F(38, False), fill=ESCURO, anchor='lm')
    d.text((40, y + 140), 'cada uma com a mesma fila de if.', font=F(38, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'fila_de_if.png')


def mesmo_pedido():
    im, d = tela(1800, 640)
    balao(d, 640, 20, 520, 130, 'Ataquem!', LARANJA, LAR_CLARO, F(64))
    for i, (n, t) in enumerate((('Bruna, guerreira', 'golpe de\nespada'), ('Milo, mago', 'bola de\nfogo'), ('Nina, arqueira', 'flecha\ncerteira'), ('Lia, curandeira', 'cura\no grupo'))):
        x = 30 + i * 440
        xc = x + 210
        d.line((900, 150, xc, 296), fill=LARANJA, width=7)
        d.polygon(((xc - 20, 284), (xc + 20, 284), (xc, 316)), fill=LARANJA)
        d.rounded_rectangle((x, 320, x + 420, 540), 22, fill=CLARO, outline=AZUL, width=6)
        d.text((xc, 364), n, font=F(38), fill=AZUL, anchor='mm')
        d.multiline_text((xc, 460), t, font=F(44, False), fill=ESCURO, anchor='mm', align='center', spacing=8)
    d.text((900, 596), 'O pedido é um só. A resposta é de cada um.', font=F(44), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'mesmo_pedido.png')


def promessa_e_resposta():
    im, d = tela(1800, 760)
    d.rounded_rectangle((330, 20, 1470, 250), 22, fill=LAR_CLARO, outline=LARANJA, width=7)
    d.text((900, 66), 'Personagem promete: "todo personagem ataca"', font=F(42), fill=LARANJA, anchor='mm')
    f = MONO(46)
    t = 'public abstract string Atacar();'
    x = 900 - f.getlength(t) / 2
    a = x + f.getlength('public ')
    d.rectangle((a - 6, 118, a + f.getlength('abstract') + 6, 178), fill=AMARELO)
    d.text((x, 148), t, font=f, fill=ESCURO, anchor='lm')
    d.text((900, 214), 'sem chaves: a base não sabe como', font=F(36, False), fill=ESCURO, anchor='mm')
    for i, (n, r) in enumerate((('Guerreiro', '"golpe de espada"'), ('Mago', '"bola de fogo"'), ('Arqueiro', '"flecha certeira"'))):
        x = 24 + i * 592
        d.rounded_rectangle((x, 400, x + 568, 640), 22, fill=CLARO, outline=AZUL, width=6)
        d.text((x + 284, 442), f'{n} responde', font=F(40), fill=AZUL, anchor='mm')
        g = MONO(31)
        a = x + 24 + g.getlength('public ')
        d.rectangle((a - 5, 482, a + g.getlength('override') + 5, 526), fill=AMARELO)
        d.text((x + 24, 504), 'public override string', font=g, fill=ESCURO, anchor='lm')
        d.text((x + 24, 552), 'Atacar()', font=g, fill=ESCURO, anchor='lm')
        d.text((x + 24, 600), f'  return {r};', font=g, fill=ESCURO, anchor='lm')
    d.line((308, 400, 308, 330, 1492, 330, 1492, 400), fill=ESCURO, width=7)
    f8.triangulo(d, 900, 400, 900, 254, 50)
    d.text((900, 704), 'Quem não responder não compila.', font=F(44), fill=VERMELHO, anchor='mm')
    salvar(im, IMG / 'promessa_e_resposta.png')


def quem_escolhe():
    """A variável diz o que dá para pedir; o objeto diz como fazer."""
    im, d = tela(1800, 700)
    f = MONO(52)
    d.text((900, 60), 'personagem.Atacar()', font=f, fill=ESCURO, anchor='mm')
    for x, cor, fundo, t1, t2, t3 in ((30, LARANJA, LAR_CLARO, 'A variável', 'Personagem', 'O que dá para pedir?\nNome, Vida, ReceberDano, Atacar.'),
                                      (930, VERDE, VERDE_CLARO, 'O objeto', 'Mago', 'Como fazer?\nO Atacar do Mago: bola de fogo.')):
        d.rounded_rectangle((x, 180, x + 840, 560), 26, fill=fundo, outline=cor, width=7)
        d.text((x + 420, 236), t1, font=F(46), fill=cor, anchor='mm')
        d.text((x + 420, 316), t2, font=MONO(54), fill=ESCURO, anchor='mm')
        d.multiline_text((x + 420, 450), t3, font=F(40, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
    l = f.getlength('personagem.Atacar()') / 2
    d.line((900 - l * .45, 96, 450, 176), fill=LARANJA, width=7)
    d.line((900 + l * .55, 96, 1350, 176), fill=VERDE, width=7)
    d.text((900, 632), 'Na hora de rodar, o C# olha o objeto, e não a variável.', font=F(46), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'quem_escolhe.png')


def familia_ou_habilidade():
    im, d = tela(1800, 860)
    for x, cor, fundo, t, s in ((20, LARANJA, LAR_CLARO, 'É UM', 'mesma família'), (920, VERDE, VERDE_CLARO, 'SABE', 'mesma habilidade')):
        d.rounded_rectangle((x, 20, x + 860, 840), 26, fill='white', outline=cor, width=7)
        d.rounded_rectangle((x, 20, x + 860, 130), 26, fill=cor)
        d.rectangle((x, 90, x + 860, 130), fill=cor)
        d.text((x + 430, 74), f'{t}  ·  {s}', font=F(50), fill='white', anchor='mm')
    cx = lambda x, y, w, t, cor, fundo, sub=None: (d.rounded_rectangle((x, y, x + w, y + 110), 16, fill=fundo, outline=cor, width=6),
                                                   d.text((x + w / 2, y + (38 if sub else 55)), t, font=F(38), fill=ESCURO, anchor='mm'),
                                                   sub and d.text((x + w / 2, y + 82), sub, font=F(30, False), fill=ESCURO, anchor='mm'))
    cx(260, 180, 380, 'Personagem', LARANJA, LAR_CLARO, 'classe base')
    for i, t in enumerate(('Guerreiro', 'Mago', 'Arqueiro')):
        cx(50 + 275 * i, 440, 250, t, AZUL, CLARO)
    d.line((175, 440, 175, 380, 725, 380, 725, 440), fill=ESCURO, width=7)
    f8.triangulo(d, 450, 440, 450, 294, 46)
    cx(1160, 180, 380, 'IAtingivel', VERDE, AZ_CLARO, 'interface')
    for i, t in enumerate(('Personagem', 'Barril', 'Porta')):
        cx(950 + 275 * i, 440, 250, t, AZUL, CLARO)
    tracejada(d, ((1075, 440), (1075, 380), (1625, 380), (1625, 440)))
    assina(d, 1350, 440, 1350, 294, 46)
    for x, ls in ((50, ('Todo mago é um personagem.', 'Ganha os dados e os métodos da base.', 'Só uma família para cada classe.')),
                  (950, ('O barril não é um personagem.', 'Mas também sabe receber dano.', 'Cada um escreve o seu método.'))):
        for k, t in enumerate(ls):
            d.ellipse((x, 632 + 62 * k, x + 16, 648 + 62 * k), fill=ESCURO)
            d.text((x + 34, 640 + 62 * k), t, font=F(38, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'familia_ou_habilidade.png')


def contrato():
    """A interface como folha de contrato: o que está escrito, e quem assinou."""
    im, d = tela(1800, 720)
    d.rounded_rectangle((30, 20, 960, 700), 14, fill='#FBFCFE', outline=VERDE, width=7)
    d.text((495, 80), 'CONTRATO', font=F(40), fill=VERDE, anchor='mm')
    d.text((495, 146), 'IAtingivel', font=F(60), fill=ESCURO, anchor='mm')
    d.text((80, 226), 'Quem assina garante que tem:', font=F(38, False), fill=ESCURO, anchor='lm')
    for i, (a, b) in enumerate((('string Nome { get; }', 'um nome para mostrar'), ('void ReceberDano(int pontos);', 'um jeito de receber dano'))):
        y = 300 + i * 124
        d.ellipse((80, y - 26, 132, y + 26), fill=VERDE)
        d.text((106, y), str(i + 1), font=F(34), fill='white', anchor='mm')
        d.text((154, y), a, font=MONO(42), fill=ESCURO, anchor='lm')
        d.text((154, y + 50), b, font=F(34, False), fill=CINZA, anchor='lm')
    d.line((80, 540, 910, 540), fill=CINZA, width=3)
    d.multiline_text((495, 618), 'O contrato não diz como fazer.\nO como é de quem assina.', font=F(38), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((1380, 60), 'Assinaturas', font=F(46), fill=ESCURO, anchor='mm')
    for i, (n, r) in enumerate((('Personagem', 'perde Vida'), ('Barril', 'fica "em pedaços"'), ('Porta', 'fica "arrombada"'))):
        y = 120 + i * 196
        d.rounded_rectangle((1010, y, 1770, y + 168), 20, fill=CLARO, outline=AZUL, width=6)
        sinal(d, 1082, y + 84, 66, True)
        d.text((1150, y + 56), n, font=F(42), fill=AZUL, anchor='lm')
        d.text((1150, y + 114), r, font=F(38, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'contrato.png')


def tres_sinais():
    im, d = tela(1800, 580)
    itens = (('Interface', '«interface» em cima do nome', 'interface IInspecionavel', VERDE, VERDE_CLARO), ('Assinar o contrato', 'linha tracejada, triângulo vazio na interface', 'class QuadroDeFerramentas : IInspecionavel', VERDE, VERDE_CLARO),
             ('Método abstrato', 'em itálico, na caixa da base', 'abstract string Inspecionar();', LARANJA, LAR_CLARO))
    for i, (n, s, cod, cor, fundo) in enumerate(itens):
        y = 16 + i * 188
        d.rounded_rectangle((20, y, 1780, y + 172), 22, fill=fundo, outline=cor, width=6)
        yc = y + 86
        if i == 0:
            d.rectangle((60, yc - 58, 380, yc + 58), fill=AZ_CLARO, outline=VERDE, width=6)
            d.text((220, yc - 24), '«interface»', font=F(30, False), fill=ESCURO, anchor='mm')
            d.text((220, yc + 20), 'IInspecionavel', font=F(36), fill=ESCURO, anchor='mm')
        elif i == 1:
            assina(d, 60, yc, 380, yc, 54, 8)
        else:
            from PIL import ImageFont
            d.rectangle((60, yc - 44, 400, yc + 44), fill='white', outline=AZUL, width=6)
            d.text((80, yc), '+ Inspecionar(): string', font=ImageFont.truetype('C:/Windows/Fonts/ariali.ttf', 30), fill=ESCURO, anchor='lm')
        d.text((440, yc - 30), n, font=F(46), fill=cor, anchor='lm')
        d.text((440, yc + 32), s, font=F(36, False), fill=ESCURO, anchor='lm')
        d.text((1750, yc - 30), cod, font=MONO(31), fill=CINZA, anchor='rm')
    salvar(im, IMG / 'tres_sinais_novos.png')


def lista_da_inspecao():
    """A lista de IInspecionavel guarda prensa, torno e quadro; por ela, só se vê o que está no contrato."""
    im, d = tela(1800, 640)
    d.text((40, 46), 'List<IInspecionavel> inspecoes', font=MONO(46), fill=ESCURO, anchor='lm')
    d.rounded_rectangle((20, 96, 1780, 470), 24, fill='#F3F6FA', outline=VERDE, width=6)
    for i, (n, r, cor) in enumerate((('PRENSA-02', '76 °C (até 80)', AZUL), ('TORNO-02', '1650 rpm (até 1500)', LARANJA), ('QUADRO-01', '22 de 24 ferramentas', VERDE))):
        x = 52 + i * 572
        d.rounded_rectangle((x, 130, x + 552, 440), 18, fill='white', outline=cor, width=6)
        d.text((x + 276, 174), n, font=F(44), fill=cor, anchor='mm')
        d.rectangle((x + 12, 212, x + 540, 330), fill=AMARELO)
        for k, t in enumerate(('Nome', 'Inspecionar()')):
            d.text((x + 34, 242 + k * 56), t, font=MONO(40), fill=ESCURO, anchor='lm')
        d.text((x + 276, 386), r, font=F(42, False), fill=ESCURO, anchor='mm')
    f8.legenda(d, 40, 530, True, 'O que a lista enxerga: só o que está no contrato.')
    d.text((40, 594), 'Status, Ganchos, Rotação: cada um tem os seus, e a lista não vê.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'lista_da_inspecao.png')


def mapa():
    """As seis aulas da SA2, em degraus: hoje, a terceira."""
    im, d = tela(1900, 760)
    passos = (('Juntar', 'ordem com serviços,\nequipe com técnicos'), ('O comum', 'prensa e torno são\nequipamentos'), ('Do seu jeito', 'cada um responde\nà inspeção'),
              ('Perguntar', 'o que o supervisor\nquer saber'), ('Guardar', 'as ordens ficam\nno arquivo'), ('A entrega', 'o equipamento\nsurpresa'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (VERDE, VERDE_CLARO) if i < 2 else (LARANJA, LAR_CLARO) if i == 2 else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 108, y + 18, x + 182, y + 92), fill=cor)
        d.text((x + 145, y + 55), str(i + 7), font=F(40), fill='white', anchor='mm')
        d.text((x + 145, y + 128), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'Uma oficina, muitos equipamentos', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), 'SA2, em dupla: hoje, a aula 9', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas_sa2.png')


# ---------------------------------------------------------------- AT02 — as cartas; AT04 — as placas
PAPEIS = ('Goleira', 'Guitarrista', 'Cozinheiro', 'Streamer', 'Bombeira', 'Motorista de ônibus', 'Mágico')
_CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328; -webkit-print-color-adjust: exact } @page { size: A4 landscape; margin: 0 }
main { width: 297mm; height: 209.5mm; display: grid }"""


def _pdf(nav, html, css, seletor, pdf, png):
    pag = nav.new_page(viewport={'width': 1123, 'height': 793}, device_scale_factor=1.4)
    pag.set_content(f'<meta charset="utf-8"><style>{_CSS}{css}</style>{html}')
    sem_estouro(pag, seletor)
    (ATV / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / f'{pdf}.pdf'), prefer_css_page_size=True, print_background=True)
    pag.locator('main').first.screenshot(path=str(ATV / 'img' / f'{png}.png'))
    pag.close()
    print(pdf)


def cartas(nav):
    """Uma folha A4 deitada por grupo: sete papéis e a carta em branco."""
    carta = lambda t: f'<section><small>Você é</small><h1>{t}</h1><p>Responda ao pedido em <b>uma frase</b>.<br>Não diga quem você é.</p></section>'
    branco = '<section class="b"><small>Você é</small><h1 class="l">&nbsp;</h1><p>Invente um papel e escreva na linha.<br>Depois, responda ao pedido.</p></section>'
    css = """main { grid-template: 104.75mm 104.75mm / repeat(4, 74.25mm) } section { border: 1px dashed #8c959f; padding: 10mm 5mm; text-align: center; background: #E8F1FB; overflow: hidden; display: flex; flex-direction: column }
    small { font-size: 16pt; color: #4b5563 } h1 { margin: auto 0; font-size: 29pt; line-height: 1.1; color: #0B4F9C } p { margin: 0; font-size: 14pt; line-height: 1.35 } .b { background: #FDEFE2 }
    .l { border-bottom: 3px solid #1f2328; margin: auto 3mm } """
    _pdf(nav, f'<main>{"".join(map(carta, PAPEIS))}{branco}</main>', css, 'section, main', 'Cartas_AT02', 'cartas_at02')


def placas(nav):
    """Uma folha A4 deitada por dupla, cortada ao meio: É UM (família) e SABE (habilidade)."""
    svg = lambda extra: (f'<svg width="230" height="90" viewBox="0 0 230 90"><line x1="8" y1="45" x2="150" y2="45" stroke="#1f2328" stroke-width="7" {extra}/>'
                         '<polygon points="150,10 222,45 150,80" fill="#fff" stroke="#1f2328" stroke-width="7"/></svg>')
    placa = lambda cls, t, s, e: f'<section class="{cls}"><h1>{t}</h1><p>{s}</p>{svg(e)}</section>'
    css = """main { grid-template-columns: 148.5mm 148.5mm } section { border: 1px dashed #8c959f; padding: 34mm 8mm 8mm; text-align: center; overflow: hidden; display: flex; flex-direction: column; align-items: center }
    h1 { margin: 8mm 0 4mm; font-size: 80pt; line-height: 1 } p { margin: 0 0 16mm; font-size: 22pt; line-height: 1.35 } svg { width: 84mm; height: auto }
    .um { background: #FDEFE2 } .um h1 { color: #C05A00 } .sabe { background: #E6F4EA } .sabe h1 { color: #2E7D32 }"""
    html = f'<main>{placa("um", "É UM", "são da <b>mesma família</b><br>classe base", "")}{placa("sabe", "SABE", "só têm a <b>mesma habilidade</b><br>interface", chr(115) + "troke-dasharray=" + chr(34) + "24 15" + chr(34))}</main>'
    _pdf(nav, html, css, 'section, main', 'Placas_AT04', 'placas_at04')


if __name__ == '__main__':
    for f in (fila_de_if, mesmo_pedido, promessa_e_resposta, quem_escolhe, familia_ou_habilidade, contrato, tres_sinais, lista_da_inspecao, mapa):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        placas(nav)
        nav.close()
