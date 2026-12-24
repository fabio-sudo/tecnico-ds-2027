# -*- coding: utf-8 -*-
"""Figuras da Aula 13 de LOG: do arquivo ao vetor, da linha aos campos, de quem é a linha, onde fica o arquivo, e as cartelas
do bingo do CSV (AT02), com o sorteio conferido por programa.

Os valores são os dos programas de codigo_a013.py. Os nomes do bingo são fictícios.
Uso: python figuras_a013.py
"""
import json
import random

from PIL import Image, ImageDraw

from codigo_a013 import AULA, ELENCO
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO

ATV = AULA / 'Atividades'
IMG = AULA / 'img'


def salvar(im, destino, dpi=220):
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.save(destino, optimize=True, dpi=(dpi, dpi))
    print(destino.relative_to(AULA), im.size)


def seta(d, x0, x1, y, texto, cor=LARANJA):
    d.line((x0, y, x1 - 22, y), fill=cor, width=9)
    d.polygon([(x1, y), (x1 - 34, y - 22), (x1 - 34, y + 22)], fill=cor)
    d.text(((x0 + x1) / 2 - 8, y - 40), texto, font=MONO(28), fill=ESCURO, anchor='mm')


def papel(d, x, y, larg, alt, titulo):
    d.polygon([(x, y), (x + larg - 46, y), (x + larg, y + 46), (x + larg, y + alt), (x, y + alt)], fill='#FFFDF5', outline=CINZA, width=4)
    d.line((x + larg - 46, y, x + larg - 46, y + 46, x + larg, y + 46), fill=CINZA, width=4)
    d.text((x + 24, y - 34), titulo, font=F(34), fill=ESCURO, anchor='lm')


def arquivo_vira_vetor():
    linhas = ELENCO.strip().split('\n')
    lh, topo = 78, 130
    im = Image.new('RGB', (1560, topo + 5 * lh + 60), 'white')
    d = ImageDraw.Draw(im)
    papel(d, 30, topo - 20, 460, 5 * lh + 40, 'elenco.csv')
    for i, l in enumerate(linhas):
        d.text((58, topo + i * lh + lh / 2), l, font=MONO(38), fill=ESCURO, anchor='lm')
    seta(d, 530, 860, topo + 2.5 * lh, 'File.ReadAllLines')
    d.text((986, topo - 54), 'linhas', font=MONO(40), fill=ESCURO, anchor='lm')
    for i, l in enumerate(linhas):
        y = topo + i * lh
        d.text((950, y + lh / 2), str(i), font=F(44), fill=LARANJA, anchor='mm')
        d.rectangle((986, y, 1520, y + lh), fill='#ECEFF3' if i == 0 else CLARO, outline=AZUL, width=4)
        d.text((1012, y + lh / 2), l, font=MONO(36), fill=CINZA if i == 0 else ESCURO, anchor='lm')
    salvar(im, IMG / 'arquivo_vira_vetor.png')


def split_campos():
    im = Image.new('RGB', (1560, 560), 'white')
    d = ImageDraw.Draw(im)
    d.text((40, 60), 'linhas[1]', font=MONO(38), fill=ESCURO, anchor='lm')
    d.rectangle((330, 20, 330 + 520, 104), fill=CLARO, outline=AZUL, width=4)
    x, fonte = 370, MONO(52)
    for ch in 'Ana;10;7':
        d.text((x, 62), ch, font=fonte, fill=LARANJA if ch == ';' else ESCURO, anchor='lm')
        if ch == ';':
            m = x + d.textlength(ch, font=fonte) / 2
            for k in range(6):
                d.line((m, 118 + k * 18, m, 128 + k * 18), fill=LARANJA, width=6)
        x += d.textlength(ch, font=fonte)
    d.text((920, 62), "linhas[1].Split(';')", font=MONO(36), fill=LARANJA, anchor='lm')
    d.text((40, 380), 'campos', font=MONO(38), fill=ESCURO, anchor='lm')
    for i, (v, nome) in enumerate((('Ana', 'nome'), ('10', 'camisa'), ('7', 'gols'))):
        x = 330 + i * 330
        d.text((x + 165, 288), str(i), font=F(48), fill=LARANJA, anchor='mm')
        d.rectangle((x, 324, x + 330, 436), fill=CLARO, outline=AZUL, width=4)
        d.text((x + 165, 380), v, font=F(54), fill=ESCURO, anchor='mm')
        d.text((x + 165, 474), nome, font=F(34, False), fill=CINZA, anchor='mm')
    d.text((40, 530), 'Os três pedaços são texto, mesmo o 10 e o 7.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'split_campos.png')


def de_quem():
    """A linha do arquivo acha a linha da matriz (pelo nome) e a coluna (pelo dia menos 1)."""
    im = Image.new('RGB', (1720, 700), 'white')
    d = ImageDraw.Draw(im)
    d.text((40, 60), 'linhas[5]', font=MONO(38), fill=ESCURO, anchor='lm')
    for i, (v, cor) in enumerate((('Bia', LARANJA), ('2', AZUL), ('7800', VERDE))):
        x = 300 + i * 220
        d.rectangle((x, 20, x + 220, 104), fill=CLARO, outline=cor, width=7)
        d.text((x + 110, 62), v, font=F(50), fill=cor, anchor='mm')
    lw, lh, x0, y0 = 210, 110, 640, 300
    d.text((30, y0 - 40), 'nomes', font=MONO(38), fill=ESCURO, anchor='lm')
    for i, n in enumerate(('Ana', 'Bia', 'Leo')):
        y, forte = y0 + i * lh, i == 1
        d.text((60, y + lh / 2), str(i), font=F(46), fill=LARANJA, anchor='mm')
        d.rectangle((100, y, 340, y + lh), fill=LAR_CLARO if forte else CLARO, outline=LARANJA if forte else AZUL, width=9 if forte else 4)
        d.text((220, y + lh / 2), n, font=F(48), fill=ESCURO, anchor='mm')
    seta(d, 370, x0 - 80, y0 + 1.5 * lh, 'linha 1')
    d.text((x0, y0 - 116), 'passos', font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((x0 + 300, y0 - 116), 'dia 2 fica na coluna 2 - 1 = 1', font=F(34, False), fill=AZUL, anchor='lm')
    for c in range(4):
        d.text((x0 + c * lw + lw / 2, y0 - 40), str(c), font=F(46), fill=AZUL, anchor='mm')
        for l in range(3):
            x, y = x0 + c * lw, y0 + l * lh
            d.rectangle((x, y, x + lw, y + lh), fill=LAR_CLARO if (l, c) == (1, 1) else CLARO, outline=AZUL, width=4)
    ja = {(0, 0): '6000', (1, 0): '10200', (2, 0): '3000', (0, 1): '9500'}      # as linhas 1 a 4 do arquivo já entraram
    for l in range(3):
        for c in range(4):
            forte = (l, c) == (1, 1)
            d.text((x0 + c * lw + lw / 2, y0 + l * lh + lh / 2), '7800' if forte else ja.get((l, c), '0'), font=F(46),
                   fill=VERDE if forte else (ESCURO if (l, c) in ja else CINZA), anchor='mm')
    d.rectangle((x0 + lw, y0 + lh, x0 + 2 * lw, y0 + 2 * lh), outline=LARANJA, width=9)
    d.text((40, 668), 'passos[1, 1] = 7800. Os lugares com 0 ainda esperam a sua linha.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'de_quem_e_a_linha.png')


def onde_fica():
    im = Image.new('RGB', (1640, 500), 'white')
    d = ImageDraw.Draw(im)
    for x, titulo, itens, sub, cor in ((30, 'Pasta do projeto', ['Program.cs', 'elenco.csv'], 'Aqui você escreve e guarda.', AZUL),
                                       (980, r'bin\Debug\net10.0', ['o programa pronto', 'elenco.csv'], 'Aqui o programa roda e procura.', LARANJA)):
        d.rounded_rectangle((x, 70, x + 250, 120), 14, fill=cor)
        d.rounded_rectangle((x, 100, x + 630, 400), 14, fill='white', outline=cor, width=6)
        d.text((x + 30, 146), titulo, font=F(38), fill=cor, anchor='lm')
        for i, t in enumerate(itens):
            y = 196 + i * 96
            d.rectangle((x + 30, y, x + 600, y + 78), fill=CLARO if i else '#ECEFF3', outline=CINZA, width=3)
            d.text((x + 54, y + 39), t, font=MONO(34) if '.' in t else F(34, False), fill=ESCURO, anchor='lm')
        d.text((x + 6, 450), sub, font=F(34, False), fill=ESCURO, anchor='lm')
    seta(d, 684, 962, 331, 'Copiar sempre')
    salvar(im, IMG / 'onde_fica_o_arquivo.png')


# ---------------------------------------------------------------- AT02 — o bingo do CSV
BINGO = ['nome;camisa;gols;altura', 'Ana;10;7;1.65', 'Bruno;1;0;1.88', 'Carla;4;12;1.70', 'Diego;9;21;1.79',
         'Elisa;8;15;1.62', 'Felipe;5;3;1.83', 'Gabi;11;18;1.58', 'Hugo;6;2;1.74']
CHAMADAS = [(1, 0), (4, 2), (2, 3), (7, 1), (0, 2), (5, 0), (3, 1), (9, 0), (8, 3), (6, 2), (1, 4), (2, 1), (5, 3), (7, 0), (3, 2), (8, 0)]
N_CARTELAS = 16
TRIOS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def valor(l, c):
    campos = BINGO[l].split(';') if l < len(BINGO) else []
    return campos[c] if c < len(campos) else None


def sorteio():
    """Cartelas todas diferentes, com uma só vencedora, entre as chamadas 9 e 11 (dá tempo de todo mundo praticar)."""
    todos = [v for l in BINGO[1:] for v in l.split(';')]
    assert len(set(todos)) == 32, 'valor repetido no arquivo'
    ditos = [valor(*c) for c in CHAMADAS]
    for semente in range(100000):
        r = random.Random(semente)
        cartelas = [r.sample(todos + ['gols'], 9) for _ in range(N_CARTELAS)]
        quando = []
        for c in cartelas:
            t = [max(ditos.index(c[i]) if c[i] in ditos else 99 for i in trio) for trio in TRIOS]
            quando.append(min(t) + 1)
        ordem = sorted(quando)
        if 9 <= ordem[0] <= 11 and ordem[1] > ordem[0] and ordem[3] <= len(CHAMADAS) and len({tuple(sorted(c)) for c in cartelas}) == N_CARTELAS:
            return semente, cartelas, quando
    raise SystemExit('sem sorteio')


def cartela(d, x0, y0, n, valores):
    """Meia folha A4 (1654 x 1169 a 200 dpi): o arquivo, os 9 valores e o registro das chamadas."""
    d.text((x0 + 80, y0 + 70), f'AT02 · Bingo do CSV · cartela {n:02d}', font=F(40), fill=ESCURO, anchor='lm')
    d.text((x0 + 1574, y0 + 70), 'Dupla: ______________________', font=F(30, False), fill=ESCURO, anchor='rm')
    d.text((x0 + 80, y0 + 150), 'jogadores.csv', font=F(32), fill=AZUL, anchor='lm')
    d.rectangle((x0 + 80, y0 + 180, x0 + 690, y0 + 710), fill='#FFFDF5', outline=CINZA, width=3)
    for i, l in enumerate(BINGO):
        d.text((x0 + 108, y0 + 218 + i * 56), l, font=MONO(34), fill=ESCURO, anchor='lm')
    lado, alt, gx, gy = 260, 177, x0 + 790, y0 + 180
    d.text((gx, y0 + 150), 'Marque os valores chamados', font=F(32), fill=AZUL, anchor='lm')
    for i, v in enumerate(valores):
        x, y = gx + (i % 3) * lado, gy + (i // 3) * alt
        d.rectangle((x, y, x + lado, y + alt), outline=ESCURO, width=4)
        d.text((x + lado / 2, y + alt / 2), v, font=F(54), fill=ESCURO, anchor='mm')
    d.text((x0 + 80, y0 + 760), 'Registro: escreva o valor de cada chamada. Se o lugar não existir, escreva PARE.', font=F(30, False), fill=ESCURO, anchor='lm')
    cw = 1494 / 8
    for k in range(16):
        x, y = x0 + 80 + (k % 8) * cw, y0 + 795 + (k // 8) * 150
        d.rectangle((x, y, x + cw, y + 46), fill=CLARO, outline=ESCURO, width=3)
        d.rectangle((x, y + 46, x + cw, y + 138), outline=ESCURO, width=3)
        d.text((x + cw / 2, y + 24), f'chamada {k + 1}', font=F(24), fill=ESCURO, anchor='mm')


def bingo():
    semente, cartelas, quando = sorteio()
    paginas = []
    for p in range(0, N_CARTELAS, 2):
        im = Image.new('RGB', (1654, 2339), 'white')
        d = ImageDraw.Draw(im)
        for k in (0, 1):
            cartela(d, 0, k * 1169, p + k + 1, cartelas[p + k])
        for x in range(40, 1614, 40):
            d.line((x, 1169, x + 20, 1169), fill=CINZA, width=3)
        paginas.append(im)
    ATV.mkdir(exist_ok=True)
    paginas[0].save(ATV / 'Cartelas_Bingo_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    salvar(paginas[0].crop((0, 0, 1654, 1160)), ATV / 'img' / 'cartela_bingo.png', 200)
    ditos = [(f'linhas[{l}]', f'campos[{c}]', valor(l, c)) for l, c in CHAMADAS]
    dados = {'semente': semente, 'chamadas': ditos, 'fecha_na_chamada': {i + 1: q if q <= len(CHAMADAS) else None for i, q in enumerate(quando)}}
    b = AULA.parents[2].parent / '_fontes' / 'build' / 'a013'
    b.mkdir(parents=True, exist_ok=True)
    (b / 'bingo.json').write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    print('bingo:', N_CARTELAS, 'cartelas; semente', semente, '; fecham:', dados['fecha_na_chamada'])
    for i, c in enumerate(ditos):
        print(' ', i + 1, *c)


if __name__ == '__main__':
    arquivo_vira_vetor()
    split_campos()
    de_quem()
    onde_fica()
    bingo()
