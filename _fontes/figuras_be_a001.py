# -*- coding: utf-8 -*-
"""Figuras da Aula 1 de Back-End: os vetores soltos, a ficha em branco (classe), as fichas preenchidas (objetos), as partes da
classe, o vetor de fichas, as placas das máquinas, a planilha (saída real do Excel) e as cartas da AT02.

Os valores são os de codigo_be_a001.py.
Uso: python figuras_be_a001.py
"""
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw

import figuras_a013 as f13
from codigo_be_a001 import AULA, ELENCO, JOGADOR, PLACAS
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO

ATV, IMG, GI = AULA / 'Atividades', AULA / 'img', AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
f13.AULA = AULA
salvar = f13.salvar
VERDE_CLARO, VERMELHO = '#E3F1E8', '#C0392B'
CORES = [(AZUL, CLARO), (LARANJA, LAR_CLARO), (VERDE, VERDE_CLARO)]


def cartao_solto(d, x, y, w, h, txt, k, tam=46, errado=False):
    cor, fundo = CORES[k]
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=fundo, outline=VERMELHO if errado else cor, width=9 if errado else 5)
    d.text((x + w / 2, y + h / 2), str(txt), font=F(tam), fill=ESCURO, anchor='mm')


def ficha(d, x, y, titulo, campos, w=430, lh=78, cor=AZUL, topo=74, tam=34, vazia=False):
    """Uma ficha: a faixa com o título e uma linha por campo."""
    h = topo + len(campos) * lh + 18
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill='white', outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + topo), 18, fill=cor)
    d.rectangle((x, y + topo - 20, x + w, y + topo), fill=cor)
    d.text((x + w / 2, y + topo / 2), titulo, font=F(tam + 4), fill='white', anchor='mm')
    for i, (rot, v) in enumerate(campos):
        yy = y + topo + 10 + i * lh + lh / 2
        d.text((x + 22, yy), rot, font=F(tam - 4, False), fill=CINZA, anchor='lm')
        xv = x + w * 0.42
        d.line((xv, yy + lh / 2 - 12, x + w - 22, yy + lh / 2 - 12), fill='#B8C2CF', width=3)
        if v != '':
            d.text((xv + 8, yy), str(v), font=F(tam + 4), fill=ESCURO, anchor='lm')
    return h


def campos_de(e):
    return [('Nome', e[0]), ('Camisa', e[1]), ('Gols', e[2])]


def vetores_soltos():
    """À esquerda, os três vetores certos; à direita, só os gols foram organizados."""
    lh, topo, col = 88, 150, [(0, 200), (220, 170), (410, 150)]
    im = Image.new('RGB', (1560, topo + 4 * lh + 110), 'white')
    d = ImageDraw.Draw(im)
    gols2 = sorted((e[2] for e in ELENCO), reverse=True)
    for lado, (x0, titulo) in enumerate(((90, 'Antes: cada linha é uma pessoa'), (930, 'Depois: só os gols foram organizados'))):
        d.text((x0 - 60, 40), titulo, font=F(34), fill=ESCURO, anchor='lm')
        for k, (cx, cw) in enumerate(col):
            d.text((x0 + cx + cw / 2, topo - 34), ('nomes', 'camisas', 'gols')[k], font=MONO(32), fill=CORES[k][0], anchor='mm')
        for i, e in enumerate(ELENCO):
            y = topo + i * lh
            d.text((x0 - 40, y + 36), str(i), font=F(34), fill=CINZA, anchor='mm')
            for k, (cx, cw) in enumerate(col):
                v = gols2[i] if lado and k == 2 else e[k]
                errado = bool(lado) and k == 2 and v != e[2]
                cartao_solto(d, x0 + cx, y, cw, 74, v, k, 38, errado)
    seta_y = topo + 2 * lh - 8
    d.line((690, seta_y, 806, seta_y), fill=ESCURO, width=9)
    d.polygon([(840, seta_y), (804, seta_y - 24), (804, seta_y + 24)], fill=ESCURO)
    d.text((1540, topo + 4 * lh + 50), 'Em vermelho: o gol que foi parar na pessoa errada.', font=F(30, False), fill=VERMELHO, anchor='rm')
    salvar(im, IMG / 'vetores_soltos.png')


def modelo_e_fichas():
    im = Image.new('RGB', (1640, 600), 'white')
    d = ImageDraw.Draw(im)
    d.text((275, 46), 'A classe: o modelo em branco', font=F(34), fill=AZUL, anchor='mm')
    d.text((1160, 46), 'Os objetos: as fichas preenchidas', font=F(34), fill=LARANJA, anchor='mm')
    ficha(d, 60, 110, 'Jogador', [('Nome', ''), ('Camisa', ''), ('Gols', '')])
    for k, e in enumerate(ELENCO[:2]):
        x = 700 + k * 480
        ficha(d, x, 110, 'Jogador', campos_de(e), cor=LARANJA)
        d.text((x + 215, 480), e[0].lower(), font=MONO(44), fill=ESCURO, anchor='mm')
    d.text((275, 480), 'class Jogador', font=MONO(38), fill=ESCURO, anchor='mm')
    y = 250
    d.line((520, y, 646, y), fill=ESCURO, width=9)
    d.polygon([(680, y), (644, y - 24), (644, y + 24)], fill=ESCURO)
    d.text((596, y - 44), 'new', font=MONO(40), fill=ESCURO, anchor='mm')
    d.text((60, 560), 'Um modelo só. Quantas fichas você quiser.', font=F(32, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'modelo_e_fichas.png')


def partes_da_classe():
    linhas = JOGADOR.rstrip().split('\n')
    f, lh, x0, y0 = MONO(48), 78, 60, 60
    im = Image.new('RGB', (1720, y0 + len(linhas) * lh + 50), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 860, y0 + len(linhas) * lh + 20), 20, fill=CLARO)
    notas = {0: ('O nome da classe: no singular, com maiúscula', AZUL), 2: ('Atributo de texto. Começa vazio: ""', LARANJA),
             3: ('Atributo de número inteiro. Começa com 0', LARANJA), 4: ('Mais um atributo, e o ponto e vírgula no fim', LARANJA)}
    for i, l in enumerate(linhas):
        y = y0 + i * lh + 20
        d.text((x0, y), l, font=f, fill=ESCURO, anchor='lm')
        if i in notas:
            t, cor = notas[i]
            xf = x0 + d.textlength(l, font=f) + 20
            d.line((xf, y, 890, y), fill=cor, width=5)
            d.ellipse((884, y - 8, 900, y + 8), fill=cor)
            d.text((916, y), t, font=F(30), fill=cor, anchor='lm')
    salvar(im, IMG / 'partes_da_classe.png')


def codigo_preenche():
    e = ELENCO[0]
    im = Image.new('RGB', (1640, 540), 'white')
    d = ImageDraw.Draw(im)
    linhas = ['Jogador ana = new Jogador();', f'ana.Nome = "{e[0]}";', f'ana.Camisa = {e[1]};', f'ana.Gols = {e[2]};']
    ficha(d, 1120, 100, 'Jogador', campos_de(e), cor=LARANJA)
    d.text((1335, 50), 'ana', font=MONO(44), fill=ESCURO, anchor='mm')
    ys = [137, 223, 301, 379]
    for i, (l, y) in enumerate(zip(linhas, ys)):
        d.rounded_rectangle((30, y - 32, 850, y + 32), 12, fill=CLARO)
        d.text((52, y), l, font=MONO(42), fill=ESCURO, anchor='lm')
        cor = AZUL if i == 0 else LARANJA
        d.line((862, y, 1074, y), fill=cor, width=6)
        d.polygon([(1108, y), (1074, y - 18), (1074, y + 18)], fill=cor)
        if i == 0:
            d.text((970, y - 30), 'cria', font=F(30), fill=cor, anchor='mm')
    d.text((30, 490), 'O ponto escolhe o campo: “da ficha ana, o Nome”.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'codigo_preenche_a_ficha.png')


def vetor_de_fichas():
    im = Image.new('RGB', (1840, 560), 'white')
    d = ImageDraw.Draw(im)
    d.text((30, 60), 'posição', font=F(34), fill=AZUL, anchor='lm')
    d.text((30, 280), 'time', font=MONO(48), fill=ESCURO, anchor='lm')
    for i, e in enumerate(ELENCO):
        x = 200 + i * 405
        d.text((x + 185, 60), str(i), font=F(50), fill=AZUL, anchor='mm')
        d.rounded_rectangle((x, 100, x + 380, 470), 18, fill=CLARO, outline=AZUL, width=5)
        ficha(d, x + 25, 130, 'Jogador', campos_de(e), w=330, cor=LARANJA, tam=30, lh=70)
    d.text((200, 520), 'time[2].Gols: na posição 2, o campo Gols. Vale 5.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'vetor_de_fichas.png')


def troca_de_lugar():
    a, b = ELENCO[0], ELENCO[3]
    im = Image.new('RGB', (1700, 550), 'white')
    d = ImageDraw.Draw(im)
    for lado, (x0, par, t) in enumerate(((40, (a, b), 'Antes'), (930, (b, a), 'Depois da troca'))):
        d.text((x0, 40), t, font=F(36), fill=ESCURO, anchor='lm')
        for i, e in enumerate(par):
            x = x0 + i * 375
            d.text((x + 175, 100), str(i), font=F(44), fill=AZUL, anchor='mm')
            ficha(d, x, 140, 'Jogador', campos_de(e), w=350, cor=LARANJA if e is a else VERDE, tam=32, lh=72)
    d.line((800, 270, 866, 270), fill=ESCURO, width=9)
    d.polygon([(900, 270), (864, 246), (864, 294)], fill=ESCURO)
    d.text((40, 510), 'A ficha muda de lugar inteira. O nome, a camisa e os gols vão juntos.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'troca_de_lugar.png')


def duas_variaveis():
    """Gabarito da AT06: duas variáveis e uma ficha; depois, duas fichas."""
    im = Image.new('RGB', (1700, 580), 'white')
    d = ImageDraw.Draw(im)
    for x0, titulo, fichas in ((40, 'Jogador reserva = ana;', [('Eva', 0)]), (900, 'Jogador reserva = new Jogador();', [('Ana', 7), ('Eva', 0)])):
        d.text((x0, 44), titulo, font=MONO(36), fill=ESCURO, anchor='lm')
        ys = [120, 330]
        for k, (nome, gols) in enumerate(fichas):
            y = ys[k] if len(fichas) == 2 else 225
            ficha(d, x0 + 400, y, 'Jogador', [('Nome', nome), ('Gols', gols)], w=330, cor=LARANJA if k == 0 else VERDE, lh=58, topo=56, tam=26)
        for k, v in enumerate(('ana', 'reserva')):
            y = ys[k] + 85
            d.rounded_rectangle((x0, y - 34, x0 + 200, y + 34), 12, fill=CLARO, outline=AZUL, width=4)
            d.text((x0 + 100, y), v, font=MONO(36), fill=ESCURO, anchor='mm')
            yf = y if len(fichas) == 2 else 310 + (k * 2 - 1) * 14
            d.line((x0 + 206, y, x0 + 372, yf), fill=AZUL, width=6)
            d.ellipse((x0 + 366, yf - 10, x0 + 386, yf + 10), fill=AZUL)
    salvar(im, GI / 'at06_duas_variaveis.png')


def placas():
    """As placas presas nas máquinas: a fonte certa do limite e do ano."""
    im = Image.new('RGB', (1720, 470), 'white')
    d = ImageDraw.Draw(im)
    for i, (nome, lim, ano, _) in enumerate(PLACAS):
        x, y, w, h = 30 + i * 565, 30, 530, 410
        d.rounded_rectangle((x, y, x + w, y + h), 26, fill='#D9DEE5', outline='#7C8896', width=7)
        for px, py in ((x + 30, y + 30), (x + w - 30, y + 30), (x + 30, y + h - 30), (x + w - 30, y + h - 30)):
            d.ellipse((px - 12, py - 12, px + 12, py + 12), fill='#8894A3', outline='#5B6B7F', width=3)
        d.text((x + w / 2, y + 40), 'METALÚRGICA HORIZONTE', font=F(24), fill=CINZA, anchor='mm')
        d.text((x + w / 2, y + 110), nome, font=F(64), fill=ESCURO, anchor='mm')
        d.line((x + 40, y + 165, x + w - 40, y + 165), fill='#7C8896', width=4)
        d.text((x + 40, y + 220), 'Limite de temperatura', font=F(28, False), fill=ESCURO, anchor='lm')
        d.text((x + w - 40, y + 220), f'{lim} °C', font=F(46), fill=ESCURO, anchor='rm')
        d.text((x + 40, y + 310), 'Ano de fabricação', font=F(28, False), fill=ESCURO, anchor='lm')
        d.text((x + w - 40, y + 310), str(ano), font=F(46), fill=ESCURO, anchor='rm')
        d.text((x + w / 2, y + 376), 'Placa fictícia', font=F(20, False), fill=CINZA, anchor='mm')
    salvar(im, ATV / 'img' / 'placas_das_maquinas.png')


def planilha():
    """As duas abas, na impressão do Excel (com as letras das colunas e os números das linhas)."""
    pdf = pymupdf.open(Path(__file__).parent / 'build' / 'be_a001_planilha.pdf')
    for pg, nome in zip(pdf, ('maquinas', 'ordens')):
        pix = pg.get_pixmap(dpi=220)
        im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
        fundo = Image.new('RGB', im.size, 'white')
        from PIL import ImageChops
        x0, y0, x1, y1 = ImageChops.difference(im, fundo).getbbox()
        salvar(im.crop((x0 - 6, y0 - 6, x1 + 6, y1 + 6)), ATV / 'img' / f'planilha_{nome}.png')


def cartas():
    """Página 1: o envelope A, com 12 cartas soltas. Página 2: o envelope B, com 4 fichas e 2 em branco. Uma folha de cada por grupo."""
    L, A = 1654, 2339
    paginas = []
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · Envelope A: soltos · uma folha por grupo · recorte nas linhas tracejadas', font=F(32, False), fill=CINZA, anchor='mm')
    cw, ch, topo = 510, 540, 110
    for i, e in enumerate(ELENCO):
        for k in range(3):
            x, y = 62 + k * cw, topo + i * ch
            cor, fundo = CORES[k]
            d.rounded_rectangle((x + 22, y + 22, x + cw - 22, y + ch - 22), 34, fill=fundo, outline=cor, width=9)
            d.text((x + cw / 2, y + 86), ('nome', 'camisa', 'gols')[k], font=F(42), fill=cor, anchor='mm')
            d.text((x + cw / 2, y + ch / 2 + 26), str(e[k]), font=F(130 if k == 0 else 190), fill=ESCURO, anchor='mm')
    tracejado(d, [62 + cw, 62 + 2 * cw], [topo + i * ch for i in range(1, 4)], (62, topo, 62 + 3 * cw, topo + 4 * ch))
    paginas.append(im)
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · Envelope B: em ficha · uma folha por grupo · recorte nas linhas tracejadas', font=F(32, False), fill=CINZA, anchor='mm')
    cw, ch = 765, 720
    todas = [campos_de(e) for e in ELENCO] + [[('Nome', ''), ('Camisa', ''), ('Gols', '')]] * 2
    for i, c in enumerate(todas):
        x, y = 62 + (i % 2) * cw, topo + (i // 2) * ch
        ficha(d, x + 40, y + 40, 'Jogador', c, w=cw - 80, lh=160, topo=130, tam=58, cor=LARANJA if i < 4 else AZUL)
    tracejado(d, [62 + cw], [topo + ch, topo + 2 * ch], (62, topo, 62 + 2 * cw, topo + 3 * ch))
    paginas.append(im)
    ATV.mkdir(parents=True, exist_ok=True)
    paginas[0].save(ATV / 'Cartas_Soltos_ou_em_Ficha_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    lado = Image.new('RGB', (2 * L + 60, A), 'white')
    lado.paste(paginas[0], (0, 0))
    lado.paste(paginas[1], (L + 60, 0))
    lado.thumbnail((1500, 1500))
    ImageDraw.Draw(lado).line((lado.width / 2, 0, lado.width / 2, lado.height), fill='#B8C2CF', width=3)
    salvar(lado, ATV / 'img' / 'cartas_at02.png', 200)


def tracejado(d, xs, ys, quadro):
    x0, y0, x1, y1 = quadro
    for x in xs:
        for y in range(int(y0), int(y1), 40):
            d.line((x, y, x, min(y + 20, y1)), fill=CINZA, width=3)
    for y in ys:
        for x in range(int(x0), int(x1), 40):
            d.line((x, y, min(x + 20, x1), y), fill=CINZA, width=3)


if __name__ == '__main__':
    for f in (vetores_soltos, modelo_e_fichas, partes_da_classe, codigo_preenche, vetor_de_fichas, troca_de_lugar, duas_variaveis, placas, planilha, cartas):
        f()
