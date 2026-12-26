# -*- coding: utf-8 -*-
"""Figuras da Aula 10 de Back-End: três foreach com o mesmo esqueleto, a pergunta feita a cada um, como ler a seta, a linha de montagem da
consulta, os montes do GroupBy, só o que interessa (Select e tipo anônimo), três lugares para uma classe, as seis aulas da SA2 e, em PDF,
as 12 cartas da AT02 e os seis cartões da AT05.

Uso: python figuras_be_a010.py
"""
from playwright.sync_api import sync_playwright

import codigo_be_a010 as c
import figuras_a013 as f13
import figuras_be_a009 as f9
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, sinal

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
AMARELO = f9.AMARELO
CORES = {'Azul': (AZUL, CLARO), 'Verde': (VERDE, VERDE_CLARO), 'Laranja': (LARANJA, LAR_CLARO)}
JOG = {n: (t, g, f) for n, t, g, f in c.JOGADORES}
tela = f9.tela


def salvar(im, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    f13.AULA = c.AULA
    f13.salvar(im, destino)


def carta(d, x, y, w, h, nome, campos=('gols',), apagada=False):
    """Uma carta de jogador: a cor é a do time."""
    time, gols, faltas = JOG[nome]
    cor, fundo = CORES[time]
    if apagada:
        cor, fundo = '#B6BCC4', '#F4F5F7'
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=fundo, outline=cor, width=6)
    tinta = '#9AA1AA' if apagada else ESCURO
    linhas = [t for k, t in (('time', time), ('gols', f'{gols} gol' + 's' * (gols != 1)), ('faltas', f'{faltas} falta' + 's' * (faltas != 1))) if k in campos]
    passo = h / (len(linhas) + 1.35)
    d.text((x + w / 2, y + passo * .75), nome, font=F(44), fill=cor, anchor='mm')
    for i, t in enumerate(linhas):
        d.text((x + w / 2, y + passo * (1.68 + i * .95)), t, font=F(34, False), fill=tinta, anchor='mm')


def seta(d, x0, y0, x1, y1, cor=ESCURO, larg=8, tam=24):
    if x0 == x1:
        d.line((x0, y0, x1, y1 - tam), fill=cor, width=larg)
        d.polygon(((x1 - tam * .8, y1 - tam), (x1 + tam * .8, y1 - tam), (x1, y1)), fill=cor)
    else:
        d.line((x0, y0, x1 - tam, y1), fill=cor, width=larg)
        d.polygon(((x1 - tam, y1 - tam * .8), (x1 - tam, y1 + tam * .8), (x1, y1)), fill=cor)


def marcado(d, x, y, partes, f):
    """Uma linha de código com pedaços em amarelo: partes = ((texto, marcado?), ...)."""
    for t, m in partes:
        w = f.getlength(t)
        if m:
            d.rectangle((x - 3, y - 28, x + w + 3, y + 28), fill=AMARELO)
        d.text((x, y), t, font=f, fill=ESCURO, anchor='lm')
        x += w


def tres_foreach():
    """Os três blocos da AT01: o esqueleto é o mesmo; em amarelo, o pouco que muda."""
    im, d = tela(1800, 640)
    f = MONO(27)
    blocos = (('Quem fez mais de 3 gols?', (('foreach (... in time)', 0),), ('{',), (('  if (', 0), ('jogador.Gols > 3', 1), (')', 0)), ('  {',), (('    ', 0), ('WriteLine(Nome)', 1)), ('  }',), ('}',)),
              ('Quantos não fizeram gol?', (('foreach (... in time)', 0),), ('{',), (('  if (', 0), ('jogador.Gols == 0', 1), (')', 0)), ('  {',), (('    ', 0), ('b = b + 1', 1)), ('  }',), ('}',)),
              ('Quantos gols, no total?', (('foreach (... in time)', 0),), ('{',), (('  ', 0), ('c = c + jogador.Gols', 1)), ('}',)))
    for i, (tit, *ls) in enumerate(blocos):
        x = 20 + i * 594
        d.rounded_rectangle((x, 20, x + 572, 520), 22, fill='#FBFCFE', outline=AZUL, width=6)
        d.text((x + 286, 70), tit, font=F(38), fill=AZUL, anchor='mm')
        for k, l in enumerate(ls):
            marcado(d, x + 34, 146 + k * 52, ((l[0], 0),) if isinstance(l[0], str) else l, f)
    d.text((900, 586), 'O esqueleto é sempre o mesmo. Só muda a pergunta, em amarelo.', font=F(44), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'tres_foreach.png')


def pergunta_a_cada_um():
    """O Where: a mesma pergunta para cada carta; quem responde sim vai para a lista nova."""
    im, d = tela(1800, 780)
    d.text((900, 48), 'Where: a mesma pergunta para cada um', font=F(48), fill=ESCURO, anchor='mm')
    nomes = ('Bia', 'Caio', 'Duda', 'Rafa', 'Iara', 'Téo')
    w = 260
    sim = [n for n in nomes if JOG[n][1] > 3]
    for i, n in enumerate(nomes):
        x = 40 + i * 292
        ok = n in sim
        carta(d, x, 110, w, 160, n, apagada=not ok)
        d.text((x + w / 2, 316), 'Gols > 3?', font=MONO(32), fill=ESCURO, anchor='mm')
        sinal(d, x + w / 2, 384, 60, ok)
        if ok:
            seta(d, x + w / 2, 430, x + w / 2, 500, VERDE)
    d.rounded_rectangle((20, 516, 1780, 712), 22, fill='#F3F6FA', outline=VERDE, width=6)
    for n in sim:
        carta(d, 40 + nomes.index(n) * 292, 534, w, 160, n)
    d.text((478, 614), 'a lista nova', font=F(42), fill=VERDE, anchor='mm')
    d.text((900, 748), 'A lista de cima continua com todos.', font=F(36, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'pergunta_a_cada_um.png')


def ler_a_seta():
    im, d = tela(1800, 560)
    f = MONO(62)
    partes = (('jogador', AZUL, CLARO, 'para cada\njogador'), (' => ', None, None, ''), ('jogador.Gols > 3', LARANJA, LAR_CLARO, 'eu pergunto:\nfez mais de 3 gols?'))
    total = sum(f.getlength(t) for t, *_ in partes)
    x = 900 - total / 2
    for t, cor, fundo, ex in partes:
        w = f.getlength(t)
        if cor:
            d.rounded_rectangle((x - 16, 66, x + w + 16, 170), 16, fill=fundo, outline=cor, width=6)
            d.multiline_text((x + w / 2, 330), ex, font=F(46), fill=cor, anchor='mm', align='center', spacing=12)
            seta(d, x + w / 2, 178, x + w / 2, 254, cor)
        d.text((x, 118), t, font=f, fill=ESCURO, anchor='lm')
        x += w
    d.text((900, 500), 'O nome antes da seta é você quem dá. Use o mesmo do foreach.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'ler_a_seta.png')


def linha_de_montagem():
    """Where, OrderByDescending e Select, um embaixo do outro, com o que sai de cada um."""
    im, d = tela(1800, 1050)
    d.text((40, 48), 'Cada linha recebe o que a de cima entregou', font=F(48), fill=ESCURO, anchor='lm')
    fila = ('Bia', 'Rafa', 'Iara', 'Nina')
    passos = (('campeonato', '12 cartas', None), ('.Where(... > 3)', 'separa', fila), ('.OrderByDescending(...)', 'põe em fila', sorted(fila, key=lambda n: -JOG[n][1])),
              ('.Select(new { ... })', 'copia só o que interessa', 'select'), ('.ToList()', 'fecha a lista', None))
    y = 96
    for k, (cod, txt, saida) in enumerate(passos):
        h = 150 if saida is None else 200
        cor, fundo = (CINZA, '#F3F6FA') if saida is None else (AZUL, CLARO)
        d.rounded_rectangle((20, y, 860, y + h - 24), 18, fill=fundo, outline=cor, width=5)
        d.text((48, y + (h - 24) / 2 - 22), cod, font=MONO(40), fill=ESCURO, anchor='lm')
        d.text((48, y + (h - 24) / 2 + 28), txt, font=F(34, False), fill=cor, anchor='lm')
        ordem = passos[2][2] if saida == 'select' else saida
        if saida is None and k == 0:
            for i, (n, t, g, fl) in enumerate(c.JOGADORES):
                cc, ff = CORES[t]
                d.rounded_rectangle((910 + i * 72, y + 22, 910 + i * 72 + 62, y + 104), 10, fill=ff, outline=cc, width=4)
        elif ordem:
            for i, n in enumerate(ordem):
                x = 910 + i * 220
                if saida == 'select':
                    d.rounded_rectangle((x, y + 24, x + 206, y + 152), 12, fill='#FFFDF3', outline=ESCURO, width=4)
                    d.text((x + 103, y + 64), n, font=F(40), fill=ESCURO, anchor='mm')
                    d.text((x + 103, y + 116), str(JOG[n][1]), font=F(40, False), fill=ESCURO, anchor='mm')
                else:
                    carta(d, x, y, 206, 176, n, ('time', 'gols', 'faltas'))
        elif k == 4:
            d.text((910, y + 63), 'a lista pronta, com 4 linhas', font=F(38, False), fill=ESCURO, anchor='lm')
        y += h
    salvar(im, IMG / 'linha_de_montagem.png')


def montes():
    im, d = tela(1800, 760)
    d.text((900, 48), 'GroupBy: um monte para cada time', font=F(48), fill=ESCURO, anchor='mm')
    for i, (time, (cor, fundo)) in enumerate(CORES.items()):
        x = 30 + i * 592
        nomes = [n for n in JOG if JOG[n][0] == time]
        d.rounded_rectangle((x, 100, x + 560, 720), 24, fill='#FBFCFE', outline=cor, width=6)
        d.rounded_rectangle((x, 100, x + 560, 190), 24, fill=cor)
        d.rectangle((x, 160, x + 560, 190), fill=cor)
        d.text((x + 280, 146), f'Key: {time}', font=MONO(42), fill='white', anchor='mm')
        for k, n in enumerate(nomes):
            carta(d, x + 24 + (k % 2) * 264, 216 + (k // 2) * 160, 248, 146, n)
        gols = sum(JOG[n][1] for n in nomes)
        d.text((x + 280, 572), f'Sum: {gols} gols', font=F(46), fill=ESCURO, anchor='mm')
        d.text((x + 280, 646), f'Count: {len(nomes)} cartas', font=F(40, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'montes.png')


def so_o_que_interessa():
    """O Select: da carta inteira para uma ficha com dois dados, que não tem nome de classe."""
    im, d = tela(1800, 640)
    d.rounded_rectangle((30, 90, 560, 560), 24, fill=CLARO, outline=AZUL, width=7)
    d.text((295, 142), 'Jogador', font=F(46), fill=AZUL, anchor='mm')
    for k, (a, b, m) in enumerate((('Nome', 'Bia', 1), ('Time', 'Azul', 0), ('Gols', '7', 1), ('Faltas', '1', 0))):
        y = 226 + k * 82
        if m:
            d.rectangle((56, y - 34, 534, y + 34), fill=AMARELO)
        d.text((80, y), a, font=F(40, False), fill=ESCURO, anchor='lm')
        d.text((510, y), b, font=F(40), fill=ESCURO, anchor='rm')
    seta(d, 590, 325, 1200, 325, LARANJA, 10, 34)
    f = MONO(31)
    d.text((888, 226), 'new', font=MONO(44), fill=ESCURO, anchor='mm')
    d.text((888, 278), '{ jogador.Nome, jogador.Gols }', font=f, fill=ESCURO, anchor='mm')
    d.multiline_text((888, 410), 'depois do new,\nnão tem nome de classe', font=F(38, False), fill=LARANJA, anchor='mm', align='center', spacing=10)
    d.rounded_rectangle((1240, 180, 1770, 470), 24, fill='#FFFDF3', outline=ESCURO, width=7)
    d.text((1505, 232), 'sem nome', font=F(40), fill=CINZA, anchor='mm')
    for k, (a, b) in enumerate((('Nome', 'Bia'), ('Gols', '7'))):
        y = 316 + k * 82
        d.text((1290, y), a, font=F(40, False), fill=ESCURO, anchor='lm')
        d.text((1720, y), b, font=F(40), fill=ESCURO, anchor='rm')
    d.text((295, 40), 'a carta inteira', font=F(42), fill=ESCURO, anchor='mm')
    d.text((1505, 130), 'só o que interessa', font=F(42), fill=ESCURO, anchor='mm')
    d.text((1505, 540), 'tipo anônimo', font=F(46), fill=LARANJA, anchor='mm')
    salvar(im, IMG / 'so_o_que_interessa.png')


def tres_lugares():
    im, d = tela(1800, 760)
    col = (('Com nome', 'num arquivo só dela', AZUL, CLARO, ('class Jogador', '{ ... }'), 'O programa inteiro usa', 'Jogador, Prensa, OrdemDeServico'),
           ('De dentro', 'classe aninhada', VERDE, VERDE_CLARO, ('class Partida', '{', '  private class Gol', '  { ... }', '}'), 'Só a classe de fora usa', 'Gol, dentro de Partida'),
           ('Sem nome', 'tipo anônimo', LARANJA, LAR_CLARO, ('new { jogador.Nome,', '      jogador.Gols }'), 'Só esta consulta usa', 'a linha do mural'))
    for i, (t, s, cor, fundo, cod, quem, ex) in enumerate(col):
        x = 20 + i * 594
        d.rounded_rectangle((x, 20, x + 572, 740), 24, fill='white', outline=cor, width=7)
        d.rounded_rectangle((x, 20, x + 572, 170), 24, fill=cor)
        d.rectangle((x, 130, x + 572, 170), fill=cor)
        d.text((x + 286, 72), t, font=F(50), fill='white', anchor='mm')
        d.text((x + 286, 130), s, font=F(36, False), fill='white', anchor='mm')
        d.rounded_rectangle((x + 24, 200, x + 548, 480), 14, fill=fundo)
        for k, l in enumerate(cod):
            d.text((x + 48, 340 - (len(cod) - 1) * 25 + k * 50), l, font=MONO(36), fill=ESCURO, anchor='lm')
        d.text((x + 286, 548), 'Quem usa?', font=F(36, False), fill=CINZA, anchor='mm')
        d.text((x + 286, 604), quem, font=F(41), fill=ESCURO, anchor='mm')
        d.text((x + 286, 678), ex, font=F(31, False), fill=cor, anchor='mm')
    salvar(im, IMG / 'tres_lugares.png')


def mapa(hoje=10):
    """As seis aulas da SA2, em degraus: hoje, a quarta."""
    im, d = tela(1900, 760)
    passos = (('Juntar', 'ordem com serviços,\nequipe com técnicos'), ('O comum', 'prensa e torno são\nequipamentos'), ('Do seu jeito', 'cada um responde\nà inspeção'),
              ('Perguntar', 'o que o supervisor\nquer saber'), ('Guardar', 'as ordens ficam\nno arquivo'), ('A entrega', 'o equipamento\nsurpresa'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (VERDE, VERDE_CLARO) if i + 7 < hoje else (LARANJA, LAR_CLARO) if i + 7 == hoje else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 108, y + 18, x + 182, y + 92), fill=cor)
        d.text((x + 145, y + 55), str(i + 7), font=F(40), fill='white', anchor='mm')
        d.text((x + 145, y + 128), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'Uma oficina, muitos equipamentos', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), f'SA2, em dupla: hoje, a aula {hoje}', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas_sa2.png')


# ---------------------------------------------------------------- AT02 — as 12 cartas; AT05 — os seis cartões
PERGUNTAS = (('O que ainda não foi concluído?', 'Quero ver o número, a máquina e o status.'),
             ('Dessas, qual é a mais demorada?', 'Quero a lista em fila, da mais demorada para a mais rápida.'),
             ('Quanto trabalho falta?', 'Os minutos de tudo o que não foi concluído. E quantas ordens ninguém pegou.'),
             ('Quanto cada técnico já pegou?', 'Quantas ordens e quantos minutos de cada um.'),
             ('Um mural para a porta da oficina', 'Das ordens que ninguém pegou, só o número, a máquina e os minutos. Mais nada.'))


def cartas(nav):
    """Uma folha A4 deitada por grupo de quatro: as 12 cartas do campeonato."""
    um = lambda i, n, t, g, f: (f'<section class="{t}"><small>{i}</small><h1>{n}</h1><h2>time {t}</h2><p><b>{g}</b> gol{"" if g == 1 else "s"} <i>·</i> '
                                f'<b>{f}</b> falta{"" if f == 1 else "s"}</p></section>')
    css = """main { grid-template: repeat(3, 69.8mm) / repeat(4, 74.25mm) } section { border: 1px dashed #8c959f; padding: 5mm; text-align: center; overflow: hidden; display: flex; flex-direction: column; position: relative }
    small { position: absolute; left: 4mm; top: 3mm; font-size: 15pt; color: #4b5563 } h1 { margin: 4mm 0 1mm; font-size: 34pt; line-height: 1.1 } h2 { margin: 0; font-size: 18pt; font-weight: 600 }
    p { margin: auto 0 1mm; font-size: 17pt } b { font-size: 30pt } i { font-style: normal; color: #8c959f; padding: 0 1mm }
    .Azul { background: #E8F1FB } .Azul h1, .Azul h2 { color: #0B4F9C } .Verde { background: #E6F4EA } .Verde h1, .Verde h2 { color: #2E7D32 } .Laranja { background: #FDEFE2 } .Laranja h1, .Laranja h2 { color: #B05200 }"""
    _pdf(nav, f'<main>{"".join(um(i, *j) for i, j in enumerate(c.JOGADORES, 1))}</main>', css, 'Cartas_AT02', 'cartas_at02')


def cartoes(nav):
    """Uma folha A4 deitada por dupla: as cinco perguntas do supervisor e o cartão em branco, para a outra dupla."""
    um = lambda i, t, s: f'<section><header><b>{i}</b> O supervisor pergunta</header><h1>{t}</h1><p>{s}</p><footer>Resposta:<span></span><span></span></footer></section>'
    branco = '<section class="b"><header><b>?</b> A nossa dupla pergunta</header><div></div><div></div><div></div><footer>De: <u></u> &nbsp;Para: <u></u></footer></section>'
    css = """main { grid-template: repeat(2, 104.75mm) / repeat(3, 99mm) } section { border: 1px dashed #8c959f; padding: 6mm; overflow: hidden; display: flex; flex-direction: column; background: #F7FAFE }
    header { font-size: 14pt; color: #0B4F9C; font-weight: 600 } header b { display: inline-block; width: 11mm; height: 11mm; line-height: 11mm; border-radius: 50%; background: #0B4F9C; color: #fff; text-align: center; margin-right: 2mm; font-size: 17pt }
    h1 { margin: 5mm 0 3mm; font-size: 22pt; line-height: 1.15 } p { margin: 0; font-size: 15pt; line-height: 1.35 } footer { margin-top: auto; font-size: 13pt; color: #4b5563 }
    footer span { display: block; border-bottom: 2px solid #8c959f; height: 9mm } .b { background: #FDEFE2 } .b header { color: #B05200 } .b header b { background: #B05200 } .b div { border-bottom: 2px solid #8c959f; height: 15mm }
    footer u { display: inline-block; width: 28mm; border-bottom: 2px solid #8c959f; text-decoration: none; height: 6mm }"""
    _pdf(nav, f'<main>{"".join(um(i, *p) for i, p in enumerate(PERGUNTAS, 1))}{branco}</main>', css, 'Cartoes_AT05', 'cartoes_at05')


def _pdf(nav, html, css, pdf, png):
    f9.ATV = ATV
    f9._pdf(nav, html, css, 'section, main', pdf, png)


if __name__ == '__main__':
    for f in (tres_foreach, pergunta_a_cada_um, ler_a_seta, linha_de_montagem, montes, so_o_que_interessa, tres_lugares, mapa):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        cartoes(nav)
        nav.close()
