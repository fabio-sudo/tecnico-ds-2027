# -*- coding: utf-8 -*-
"""Figuras da Aula 5 de Back-End: os cinco arquivos e a página, as partes da caixa, do código para a caixa, a lista, a seta,
o diagrama e o código andando juntos, e as peças de papel da AT02.

As caixas saem de codigo_be_a005.ler, como os arquivos do draw.io.
Uso: python figuras_be_a005.py
"""
from PIL import Image, ImageDraw

import codigo_be_a005 as c
import figuras_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO, tracejado
from figuras_be_a002 import seta_h
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a004 import caixa

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
f13.AULA = c.AULA
salvar = f13.salvar
G = c.ler(c.EX_GOL)


def uml(d, x, y, w, nome, dados, metodos=None, tam=36, lista=False, lh=None):
    """A caixa do diagrama, com as cores das peças do draw.io. Devolve o y de cada linha e o y do fim."""
    lh = lh or int(tam * 1.75)
    cor, fundo = (LARANJA, LAR_CLARO) if lista else (AZUL, CLARO)
    topo = int(tam * (3.1 if lista else 2.1))
    fim = y + topo + lh * len(dados) + (int(tam * .5) + lh * len(metodos) if metodos is not None else 0) + int(tam * .3)
    d.rectangle((x, y, x + w, fim), fill='white', outline=cor, width=6)
    d.rectangle((x, y, x + w, y + topo), fill=fundo, outline=cor, width=6)
    if lista:
        d.text((x + w / 2, y + topo * .28), '«enumeration»', font=F(int(tam * .85), False), fill=ESCURO, anchor='mm')
    d.text((x + w / 2, y + topo * (.68 if lista else .5)), nome, font=F(int(tam * 1.15)), fill=ESCURO, anchor='mm')
    ys, yy = [], y + topo
    for grupo in (dados, metodos or []):
        if grupo is metodos and metodos:
            d.line((x, yy + tam * .25, x + w, yy + tam * .25), fill=cor, width=6)
            yy += int(tam * .5)
        for t in grupo:
            d.text((x + 24, yy + lh / 2 + 2), t, font=F(tam, False), fill=ESCURO, anchor='lm')
            ys.append(yy + lh / 2)
            yy += lh
    return ys, fim


def seta_aberta(d, x0, x1, y, cor=ESCURO, larg=7):
    d.line((x0, y, x1 - 4, y), fill=cor, width=larg)
    for s in (-1, 1):
        d.line((x1 - 34, y + s * 20, x1, y), fill=cor, width=larg)


def cinco_arquivos():
    """A oficina: cinco arquivos para abrir, ou uma página."""
    im = Image.new('RGB', (1800, 900), 'white')
    d = ImageDraw.Draw(im)
    linhas = {a: len(t.rstrip().split('\n')) for a, t in c.SA1.items()}
    d.text((420, 44), f'{len(linhas)} arquivos, {sum(linhas.values())} linhas', font=F(46), fill=VERMELHO, anchor='mm')
    for i, (a, n) in enumerate(linhas.items()):
        y = 100 + i * 154
        d.rounded_rectangle((40, y, 800, y + 130), 16, fill='white', outline=CINZA, width=5)
        d.text((70, y + 65), a.split('/')[-1], font=MONO(38), fill=ESCURO, anchor='lm')
        d.text((770, y + 65), f'{n} linhas', font=F(34, False), fill=CINZA, anchor='rm')
    seta_h(d, 830, 980, 470, ESCURO)
    d.text((1390, 44), '1 página', font=F(46), fill=VERDE, anchor='mm')
    d.rounded_rectangle((1000, 100, 1780, 880), 18, fill='white', outline=VERDE, width=7)
    # Só os nomes: as linhas de cada caixa são a resposta da AT05 e aparecem como barras cinza.
    def mini(x, y, w, nome, larguras, meio=None, lista=False):
        cor, fundo = (LARANJA, LAR_CLARO) if lista else (AZUL, CLARO)
        fim = y + 62 + 27 * len(larguras) + (16 if meio else 0)
        d.rectangle((x, y, x + w, fim), fill='white', outline=cor, width=4)
        d.rectangle((x, y, x + w, y + 46), fill=fundo, outline=cor, width=4)
        d.text((x + w / 2, y + 24), nome, font=F(25), fill=ESCURO, anchor='mm')
        yy = y + 68
        for i, k in enumerate(larguras):
            if meio and i == meio:
                d.line((x, yy - 2, x + w, yy - 2), fill=cor, width=4)
                yy += 16
            d.rounded_rectangle((x + 16, yy - 6, x + 16 + k * (w - 40), yy + 6), 6, fill='#CBD3DE')
            yy += 27
        return fim
    fim = mini(1030, 128, 440, 'OrdemDeServico', (.4, .5, .45, .6, .4, .95, .5, .3, .6), 5)
    mini(1030, 548, 440, 'Maquina', (.6, .4, .6, .55, .3, .5, .85, .7), 5)
    mini(1510, 128, 245, 'StatusDaOrdem', (.4, .75, .6), lista=True)
    mini(1510, 548, 245, 'StatusDaMaquina', (.5, .8), lista=True)
    d.line((1250, fim, 1250, 544), fill=ESCURO, width=6)
    for s in (-1, 1):
        d.line((1250 + s * 16, 520, 1250, 544), fill=ESCURO, width=6)
    salvar(im, IMG / 'cinco_arquivos_uma_pagina.png')


def partes_da_caixa():
    im = Image.new('RGB', (1800, 640), 'white')
    d = ImageDraw.Draw(im)
    ys, fim = uml(d, 40, 30, 830, 'Gol', G['Gol']['dados'], G['Gol']['metodos'], tam=42)
    for (a, b), y0, (t1, t2), cor in zip(((30, 118), (122, 336), (352, 502)), (74, 229, 427),
                                         (('1. O nome da classe', 'Igual ao do código.'), ('2. Os dados', 'Um por linha: nome: tipo'), ('3. O que ela sabe fazer', 'Sempre com parênteses.')), (AZUL, LARANJA, VERDE)):
        d.line((900, a + 10, 930, a + 10, 930, b - 10, 900, b - 10), fill=cor, width=7)
        d.line((930, y0, 985, y0), fill=cor, width=7)
        d.text((1005, y0 - 22), t1, font=F(42), fill=cor, anchor='lm')
        d.text((1005, y0 + 28), t2, font=F(36, False), fill=ESCURO, anchor='lm')
    for x, s, t, cor in ((40, '+', 'é public: as outras partes do programa enxergam', VERDE), (1010, '-', 'não é public: só a classe usa', VERMELHO)):
        d.rounded_rectangle((x, 548, x + 74, 622), 14, fill=cor)
        d.text((x + 37, 585), s, font=F(60), fill='white', anchor='mm')
        d.text((x + 94, 585), t, font=F(36, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'partes_da_caixa.png')


TRADUZ = (('public int Minuto { get; private set; }', '+ Minuto: int', 'O dado: o nome vem primeiro, e o tipo, depois.'),
          ('const int MinutoMaximo = 120;', '- MinutoMaximo: int = 120', 'Sem public na frente: o sinal é o menos.'),
          ('public void MarcarGol()', '+ MarcarGol()', 'O método que só faz: nada depois dos parênteses.'),
          ('public string Narrar()', '+ Narrar(): string', 'O método que responde: o tipo da resposta no fim.'),
          ('public Gol(int minuto, Jogador autor)', '+ Gol(minuto: int, autor: Jogador)', 'O construtor: também com nome: tipo.'))


def codigo_e_caixa():
    im = Image.new('RGB', (1900, 860), 'white')
    d = ImageDraw.Draw(im)
    d.text((480, 40), 'No código', font=F(42), fill=AZUL, anchor='mm')
    d.text((1510, 40), 'No diagrama', font=F(42), fill=VERDE, anchor='mm')
    for i, (cs, u, nota) in enumerate(TRADUZ):
        y = 90 + i * 154
        d.rounded_rectangle((20, y, 1000, y + 84), 14, fill='#EEF3FA')
        d.text((44, y + 42), cs, font=MONO(39), fill=ESCURO, anchor='lm')
        seta_h(d, 1020, 1120, y + 42, ESCURO)
        d.rounded_rectangle((1140, y, 1880, y + 84), 14, fill=VERDE_CLARO, outline=VERDE, width=4)
        d.text((1166, y + 42), u, font=F(39), fill=ESCURO, anchor='lm')
        d.text((44, y + 114), nota, font=F(33, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'codigo_e_caixa.png')


def lista_no_diagrama():
    im = Image.new('RGB', (1500, 500), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 40, 700, 460), 18, fill='#EEF3FA')
    for i, t in enumerate(c.STATUS_FASE.rstrip().split('\n')):
        d.text((56, 90 + i * 64), t, font=MONO(44), fill=ESCURO, anchor='lm')
    seta_h(d, 730, 860, 250, ESCURO)
    uml(d, 890, 70, 580, 'StatusDaFase', ['Bloqueada', 'Aberta', 'Vencida'], tam=42, lista=True)
    salvar(im, IMG / 'lista_no_diagrama.png')


def seta_guarda():
    im = Image.new('RGB', (1800, 640), 'white')
    d = ImageDraw.Draw(im)
    ys, _ = uml(d, 40, 30, 560, 'Gol', ['+ Minuto: int', '+ Autor: Jogador'], ['+ Narrar(): string'], tam=40)
    uml(d, 1160, 30, 600, 'Jogador', ['+ Nome: string', '+ Gols: int'], ['+ MarcarGol()'], tam=40)
    y = ys[1]
    d.rounded_rectangle((52, y - 34, 588, y + 34), 10, outline=LARANJA, width=6)
    seta_aberta(d, 606, 1156, y)
    d.text((660, y - 40), '0..*', font=F(48), fill=ESCURO, anchor='mm')
    d.text((1096, y - 40), '1', font=F(48), fill=ESCURO, anchor='mm')
    d.text((881, y + 44), 'guarda', font=F(40, False), fill=CINZA, anchor='mm')
    for i, (n, t, cor) in enumerate((('1', 'Cada gol guarda 1 jogador: quem marcou.', AZUL), ('0..*', 'Cada jogador pode estar em nenhum, em um ou em vários gols.', LARANJA))):
        yy = 440 + i * 100
        d.rounded_rectangle((40, yy, 190, yy + 80), 16, fill=cor)
        d.text((115, yy + 40), n, font=F(46), fill='white', anchor='mm')
        d.text((220, yy + 40), t, font=F(42, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'seta_guarda.png')


def andam_juntos():
    """O código mudou e o diagrama não: o desenho passa a mentir."""
    im = Image.new('RGB', (1800, 520), 'white')
    d = ImageDraw.Draw(im)
    for x, t, ok, u in ((30, 'Ontem', True, '+ Gols: int'), (920, 'Hoje: o código mudou', False, '+ Gols: int')):
        d.rounded_rectangle((x, 20, x + 850, 500), 24, fill=VERDE_CLARO if ok else VERM_CLARO, outline=VERDE if ok else VERMELHO, width=6)
        d.text((x + 425, 66), t, font=F(44), fill=VERDE if ok else VERMELHO, anchor='mm')
        nome = 'Gols' if ok else 'TotalDeGols'
        d.rounded_rectangle((x + 30, 120, x + 820, 206), 14, fill='white')
        d.text((x + 50, 163), f'public int {nome} {{ get; ... }}', font=MONO(38), fill=ESCURO, anchor='lm')
        caixa(d, x + 30, 260, 480, 90, u, AZUL, fonte=F(42), larg=5)
        sinal(d, x + 680, 305, 90, ok)
        d.text((x + 425, 440), 'O diagrama e o código dizem o mesmo.' if ok else 'O diagrama ficou para trás.', font=F(38, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'andam_juntos.png')


def caixa_vazia():
    im = Image.new('RGB', (1500, 1150), 'white')
    d = ImageDraw.Draw(im)
    d.rectangle((20, 20, 1480, 1130), fill='white', outline=AZUL, width=8)
    d.rectangle((20, 20, 1480, 190), fill=CLARO, outline=AZUL, width=8)
    d.line((20, 700, 1480, 700), fill=AZUL, width=8)
    for y, t in ((56, 'O nome da classe'), (226, 'Os dados: sinal, nome: tipo'), (736, 'O que ela sabe fazer: sinal, Nome(o que recebe): tipo da resposta')):
        d.text((50, y), t, font=F(34, False), fill=CINZA, anchor='lm')
    for y in (330, 440, 550, 660, 850, 960, 1070):
        d.line((60, y, 1440, y), fill='#C9D2DE', width=3)
    salvar(im, ATV / 'img' / 'caixa_vazia.png')


INTRUSAS = (('+ string: Nome', 'O nome vem primeiro, e o tipo, depois.'), ('+ Autor: string', 'O autor é uma ficha de Jogador, não um texto.'),
            ('- Narrar(): string', 'No código está public: o sinal é o mais.'), ('+ MarcarGol: int', 'Método tem parênteses, e este não responde nada.'))


def pecas_de_papel():
    """Página 1: o diagrama vazio (deitado, na folha em pé). Página 2: o código. Página 3: as tiras para recortar."""
    L, A = 1654, 2339
    im = Image.new('RGB', (A, L), 'white')
    d = ImageDraw.Draw(im)
    d.text((A / 2, 56), 'AT02 · O diagrama vazio · uma folha por grupo · não recorte', font=F(34, False), fill=CINZA, anchor='mm')
    w = 910
    for x in (50, A - 50 - w):
        d.rectangle((x, 110, x + w, L - 60), fill='white', outline=AZUL, width=10)
        d.rectangle((x, 110, x + w, 330), fill=CLARO, outline=AZUL, width=10)
        d.line((x, 940, x + w, 940), fill=AZUL, width=10)
        for y, t in ((140, 'O nome da classe'), (366, 'Os dados'), (976, 'O que ela sabe fazer')):
            d.text((x + 34, y), t, font=F(32, False), fill=CINZA, anchor='lm')
    d.rounded_rectangle((980, 520, A - 980, 780), 20, outline=CINZA, width=4)
    d.text((A / 2, 650), 'A seta\nvai aqui', font=F(40, False), fill=CINZA, anchor='mm', align='center')
    deitada = im
    paginas = [im.rotate(90, expand=True)]

    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · O código · uma folha por grupo · não recorte', font=F(32, False), fill=CINZA, anchor='mm')
    y = 120
    for codigo in (c.GOL, c.JOGADOR):
        ls = codigo.rstrip().split('\n')
        corte = []
        for k, l in enumerate(ls):    # o corpo do construtor da classe Gol e dos métodos não entra no diagrama: fica apagado
            corte.append(CINZA if l.startswith('        ') or l in ('    {', '    }') else ESCURO)
        h = 41 * len(ls) + 50
        d.rounded_rectangle((90, y, L - 90, y + h), 22, fill='#F6F8FB', outline=AZUL, width=6)
        for k, (l, cor) in enumerate(zip(ls, corte)):
            l = l.split('ArgumentException(')[0] + 'ArgumentException(...);' if 'throw' in l else l    # a mensagem inteira não cabe na folha
            d.text((124, y + 46 + k * 41), l, font=MONO(29), fill=cor, anchor='lm')
        y += h + 40
    d.text((90, y + 14), 'O que está em cinza é o miolo: ele não aparece no diagrama.', font=F(36), fill=ESCURO, anchor='lm')
    paginas.append(im)

    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · As tiras · uma folha por grupo · recorte nas linhas tracejadas', font=F(32, False), fill=CINZA, anchor='mm')
    certas = [('Gol', 1), ('Jogador', 1)] + [(t, 0) for n in ('Gol', 'Jogador') for t in G[n]['dados'] + G[n]['metodos']] + [(t, 0) for t, _ in INTRUSAS]
    ordem = [0, 9, 12, 4, 7, 1, 14, 10, 2, 13, 5, 11, 8, 3, 15, 6]
    assert sorted(ordem) == list(range(len(certas)))
    cw, ch, x0, y0 = 765, 226, 62, 110
    for i, k in enumerate(ordem):
        t, nome = certas[k]
        x, y = x0 + (i % 2) * cw, y0 + (i // 2) * ch
        d.rounded_rectangle((x + 18, y + 40, x + cw - 18, y + ch - 40), 16, fill=CLARO if nome else 'white', outline=AZUL, width=6)
        d.text((x + cw / 2, y + ch / 2), t, font=F(58 if nome else 40), fill=ESCURO, anchor='mm')
    y = y0 + 8 * ch + 180
    seta_aberta(d, x0 + 60, x0 + 420, y, larg=10)
    d.text((x0 + 104, y - 48), '0..*', font=F(56), fill=ESCURO, anchor='mm')
    d.text((x0 + 372, y - 48), '1', font=F(56), fill=ESCURO, anchor='mm')
    d.text((x0 + 540, y - 20), 'A seta também é uma peça.', font=F(38, False), fill=CINZA, anchor='lm')
    tracejado(d, [x0 + cw], [y0 + k * ch for k in range(1, 9)], (x0, y0, x0 + 2 * cw, y0 + 8 * ch))
    paginas.append(im)
    ATV.mkdir(parents=True, exist_ok=True)
    paginas[0].save(ATV / 'Pecas_Monte_o_Diagrama_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    alto = 1300
    partes = [p.resize((int(p.width * alto / p.height), alto)) for p in [deitada] + paginas[1:]]
    lado = Image.new('RGB', (sum(p.width for p in partes) + 80, alto), 'white')
    x = 0
    for p in partes:
        lado.paste(p, (x, 0))
        ImageDraw.Draw(lado).rectangle((x, 0, x + p.width - 1, alto - 1), outline='#B8C2CF', width=3)
        x += p.width + 40
    lado.thumbnail((1800, 1800))
    salvar(lado, ATV / 'img' / 'pecas_at02.png', 200)


if __name__ == '__main__':
    for f in (cinco_arquivos, partes_da_caixa, codigo_e_caixa, lista_no_diagrama, seta_guarda, andam_juntos, pecas_de_papel, caixa_vazia):
        f()
