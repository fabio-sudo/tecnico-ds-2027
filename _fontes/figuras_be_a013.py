# -*- coding: utf-8 -*-
"""Figuras da Aula 13 de Back-End: a lanchonete e a web, o caminho do pedido (completo e em branco), uma página e vários pedidos, as partes do
endereço, quem respondeu, a cópia e a verdade, os mesmos dados em dois formatos, a linha do tempo, a boa pergunta e as seis aulas da SA3.
Em PDF, o kit da lanchonete (AT03) e os cartões da linha do tempo.

Uso: python figuras_be_a013.py [figuras] [pdf]
"""
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a013 as c
import figuras_be_a009 as f9
import figuras_be_a011 as f11
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a006 import sem_estouro
from figuras_be_a010 import seta

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
tela = f9.tela
f11.c = c
salvar, caixa, folha = f11.salvar, f11.caixa, f11.folha


def volta(d, x0, y0, x1, y1, cor=ESCURO, larg=8, tam=24):
    """Seta para a esquerda."""
    d.line((x0, y0, x1 + tam, y1), fill=cor, width=larg)
    d.polygon(((x1 + tam, y1 - tam * .8), (x1 + tam, y1 + tam * .8), (x1, y1)), fill=cor)


def bola(d, x, y, n, cor=LARANJA, r=30):
    d.ellipse((x - r, y - r, x + r, y + r), fill=cor)
    d.text((x, y), str(n), font=F(int(r * 1.3)), fill='white', anchor='mm')


def navegador(d, x, y, w, h, cor=AZUL):
    """Uma janela de navegador."""
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill='white', outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + 62), 18, fill=cor)
    d.rectangle((x, y + 40, x + w, y + 62), fill=cor)
    for i in range(3):
        d.ellipse((x + 22 + i * 32, y + 21, x + 42 + i * 32, y + 41), fill='white')


def servidor(d, x, y, w, h, cor=VERDE):
    """O gabinete do servidor: três gavetas com luz."""
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=VERDE_CLARO, outline=cor, width=6)
    p = (h - 40) / 3
    for i in range(3):
        d.rounded_rectangle((x + 20, y + 20 + i * p, x + w - 20, y + 20 + (i + 1) * p - 14), 10, fill='white', outline=cor, width=4)
        d.ellipse((x + w - 66, y + 20 + i * p + p / 2 - 21, x + w - 38, y + 20 + i * p + p / 2 + 7), fill=cor)


def lanchonete():
    im, d = tela(1900, 900)
    col = (('Cliente', 'pede e recebe', 'Navegador', AZUL, CLARO), ('Garçom', 'leva o papel, traz a bandeja', 'Rede', CINZA, '#F1F3F5'), ('Cozinha', 'prepara. Ninguém entra', 'Servidor', VERDE, VERDE_CLARO))
    d.text((20, 40), 'Na lanchonete', font=F(46), fill=ESCURO, anchor='lm')
    d.text((20, 740), 'Na web', font=F(46), fill=ESCURO, anchor='lm')
    for i, (a, s, b, cor, fundo) in enumerate(col):
        x = 20 + i * 660
        caixa(d, x, 90, 540, 190, ((a, F(50), cor), (s, F(32, False), ESCURO)), cor, fundo)
        d.rounded_rectangle((x, 780, x + 540, 890), 20, fill=cor)
        d.text((x + 270, 835), b, font=F(52), fill='white', anchor='mm')
        for y in (300, 660):
            d.line((x + 270, y, x + 270, y + (40 if y == 300 else 100)), fill='#C9CFD6', width=6)
    seta(d, 300, 420, 1590, 420, LARANJA, 12, 34)
    volta(d, 1590, 590, 300, 590, VERDE, 12, 34)
    for y, t, s, cor in ((420, 'o papel do pedido', 'na web: a requisição', LARANJA), (590, 'a bandeja', 'na web: a resposta', VERDE)):
        d.rounded_rectangle((660, y - 62, 1240, y + 62), 16, fill='white', outline=cor, width=5)
        d.text((950, y - 24), t, font=F(42), fill=cor, anchor='mm')
        d.text((950, y + 26), s, font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'lanchonete.png')


PASSOS = (('Você digita o', 'endereço'), ('O navegador', 'faz o pedido'), ('A rede leva', 'até o servidor'), ('O programa lê os', 'dados e monta'), ('A resposta volta:', 'código e conteúdo'), ('O navegador', 'desenha a página'))


def caminho(branco=False, destino=None):
    """O caminho de um pedido, em seis passos. Em branco, é a folha da AT01, Parte B."""
    im, d = tela(1900, 1010)
    navegador(d, 60, 250, 430, 330)
    d.text((275, 420), '' if branco else 'Navegador', font=F(50), fill=AZUL, anchor='mm')
    d.text((275, 486), '' if branco else 'o cliente', font=F(38, False), fill=ESCURO, anchor='mm')
    servidor(d, 1230, 250, 330, 330)
    if not branco:
        d.rounded_rectangle((1250, 356, 1540, 474), 12, fill='white', outline=VERDE, width=4)
        d.text((1395, 392), 'Servidor', font=F(48), fill=VERDE, anchor='mm')
        d.text((1395, 442), 'o programa', font=F(34, False), fill=ESCURO, anchor='mm')
    folha(d, 1650, 300, 220, 230, () if branco else ('os', 'dados'), None, F(40), 62)
    seta(d, 1575, 390, 1640, 390, VERDE, 8, 24)
    volta(d, 1640, 450, 1575, 450, VERDE, 8, 24)
    seta(d, 510, 330, 1210, 330, LARANJA, 12, 36)
    volta(d, 1210, 510, 510, 510, VERDE, 12, 36)
    if branco:
        for y, cor in ((272, LARANJA), (568, VERDE)):
            d.rounded_rectangle((640, y - 42, 1080, y + 42), 12, fill='white', outline=cor, width=4)
        for x, y, w in ((110, 420, 330), (1262, 417, 266)):
            d.rounded_rectangle((x, y - 42, x + w, y + 42), 12, fill='white', outline='#9AA1AA', width=4)
        d.rounded_rectangle((1666, 366, 1854, 450), 12, fill='white', outline='#9AA1AA', width=4)
    else:
        d.text((860, 284), 'GET /', font=MONO(48), fill=LARANJA, anchor='mm')
        d.text((860, 556), '200 + a página', font=MONO(44), fill=VERDE, anchor='mm')
        d.text((860, 420), 'HTTP: as regras da conversa', font=F(38, False), fill=CINZA, anchor='mm')
    for x, y, n in ((90, 180, 1), (560, 272, 2), (1150, 272, 3), (1395, 200, 4), (1150, 568, 5), (90, 640, 6)):
        bola(d, x, y, n)
    d.rounded_rectangle((140, 145, 490, 215), 12, fill='white', outline='#9AA1AA', width=4)
    if not branco:
        d.text((160, 180), 'localhost:5080', font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((140, 640), 'Falta estilo e imagem? O navegador volta ao passo 2, sozinho.' if not branco else 'Falta alguma coisa? O navegador volta ao passo ____ .', font=F(38, False), fill=ESCURO, anchor='lm')
    for i, (a, b) in enumerate(PASSOS):
        x = 20 + i * 313
        d.rounded_rectangle((x, 710, x + 300, 990), 18, fill='#F6F8FA', outline='#C9CFD6', width=4)
        bola(d, x + 150, 760, i + 1)
        if branco:
            for k in range(3):
                d.line((x + 20, 850 + k * 52, x + 280, 850 + k * 52), fill='#9AA1AA', width=3)
        else:
            d.text((x + 150, 850), a, font=F(32), fill=ESCURO, anchor='mm')
            d.text((x + 150, 900), b, font=F(32), fill=ESCURO, anchor='mm')
    im = im.crop((0, 120, 1900, 1010))
    salvar(im, destino or IMG / ('mapa_em_branco.png' if branco else 'caminho_do_pedido.png'))


def varios_pedidos():
    im, d = tela(1900, 800)
    navegador(d, 20, 60, 560, 640)
    d.rounded_rectangle((60, 160, 540, 240), 12, fill=AZUL)
    d.text((300, 200), 'Campeonato do Bairro', font=F(38), fill='white', anchor='mm')
    cores = {'A': AZUL, 'V': '#2E8B57', 'L': '#E87722', 'R': '#6A3FA0'}
    for i, (a, p, b) in enumerate((('A', '2 x 1', 'V'), ('L', '3 x 3', 'R'))):
        y = 290 + i * 190
        d.rounded_rectangle((60, y, 540, y + 150), 14, outline='#D5DBE1', width=4)
        for x, k in ((90, a), (410, b)):
            d.polygon(((x + 50, y + 25), (x + 100, y + 40), (x + 96, y + 92), (x + 50, y + 128), (x + 4, y + 92), (x, y + 40)), fill=cores[k])
            d.text((x + 50, y + 74), k, font=F(44), fill='white', anchor='mm')
        d.text((300, y + 75), p, font=F(46), fill=ESCURO, anchor='mm')
    itens = (('GET /', 'a página: textos e placares', ESCURO), ('GET /estilo.css', 'as cores e os tamanhos', ESCURO), ('GET /escudos/azul.svg', 'uma imagem', cores['A']),
             ('GET /escudos/verde.svg', 'uma imagem', cores['V']), ('GET /escudos/laranja.svg', 'uma imagem', cores['L']), ('GET /escudos/roxo.svg', 'uma imagem', cores['R']))
    for i, (g, t, cor) in enumerate(itens):
        y = 60 + i * 108
        d.rounded_rectangle((760, y, 1880, y + 88), 14, fill=LAR_CLARO if i == 0 else '#F6F8FA', outline=LARANJA if i == 0 else '#C9CFD6', width=5)
        bola(d, 815, y + 44, i + 1, LARANJA if i == 0 else CINZA, 28)
        d.text((865, y + 44), g, font=MONO(38), fill=ESCURO, anchor='lm')
        d.text((1850, y + 44), t, font=F(34, False), fill=cor, anchor='rm')
        seta(d, 600, y + 44, 745, y + 44, LARANJA if i == 0 else '#9AA1AA', 7, 22)
    d.text((950, 760), 'O primeiro pedido traz a página. Ela diz o que falta, e o navegador pede o resto.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'varios_pedidos.png')


def partes_do_endereco():
    im, d = tela(1900, 560)
    f = MONO(88)
    partes = (('http://', 'as regras', 'da conversa', CINZA), ('localhost', 'qual', 'computador', AZUL), (':5080', 'qual programa', 'nele', LARANJA), ('/api/jogos', 'o que', 'eu quero', VERDE))
    x = (1900 - f.getlength(''.join(p[0] for p in partes)) - 3 * 40) / 2
    for t, a, b, cor in partes:
        w = f.getlength(t)
        d.rounded_rectangle((x - 14, 70, x + w + 14, 200), 12, fill='white', outline=cor, width=6)
        d.text((x + w / 2, 135), t, font=f, fill=cor, anchor='mm')
        d.line((x + w / 2, 206, x + w / 2, 270), fill=cor, width=6)
        d.text((x + w / 2, 310), a, font=F(44), fill=cor, anchor='mm')
        d.text((x + w / 2, 364), b, font=F(44), fill=cor, anchor='mm')
        x += w + 40
    d.text((950, 490), 'localhost é o próprio computador: hoje, navegador e servidor moram juntos.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'partes_do_endereco.png')


def quem_respondeu():
    im, d = tela(1900, 860)
    for i, (tit, cor, claro) in enumerate((('O servidor respondeu: "não temos"', LARANJA, LAR_CLARO), ('Ninguém respondeu', VERMELHO, VERM_CLARO))):
        x = 20 + i * 950
        d.rounded_rectangle((x, 90, x + 910, 840), 24, fill=claro, outline=cor, width=6)
        d.text((x + 455, 44), tit, font=F(46), fill=cor, anchor='mm')
        navegador(d, x + 40, 150, 330, 250)
        d.text((x + 205, 300), 'Navegador', font=F(40), fill=AZUL, anchor='mm')
        if i == 0:
            servidor(d, x + 620, 150, 250, 250)
            d.rounded_rectangle((x + 646, 244, x + 844, 306), 10, fill='white')
            d.text((x + 745, 275), 'ligado', font=F(40), fill=VERDE, anchor='mm')
            volta(d, x + 606, 340, x + 384, 340, VERDE, 10, 30)
            d.text((x + 495, 374), '404', font=MONO(40), fill=VERDE, anchor='mm')
        else:
            servidor(d, x + 620, 150, 250, 250, '#B6BCC4')
            d.rounded_rectangle((x + 646, 244, x + 844, 306), 10, fill='white')
            d.text((x + 745, 275), 'desligado', font=F(36), fill=CINZA, anchor='mm')
            sinal(d, x + 460, 305, 70, False)
        seta(d, x + 384, 220, x + 606, 220, LARANJA, 10, 30)
        linhas = (('Pedi /ranking', 'A lista do servidor mostra o pedido.', 'O F12 mostra o código 404.', 'Quem escreveu a página: o servidor.'),
                  ('Desliguei e apertei F5', 'Não há lista: o programa fechou.', 'O F12 não mostra código nenhum.', 'Quem escreveu a página: o navegador.'))[i]
        for k, t in enumerate(linhas):
            d.text((x + 60, 480 + k * 88), t, font=F(42 if k == 0 else 40, k == 0), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'quem_respondeu.png')


def copia_e_verdade():
    im, d = tela(1900, 900)
    for i, (tit, cor, claro) in enumerate((('Mudei no navegador: só a minha cópia', LARANJA, LAR_CLARO), ('Mudei no servidor: vale para todos', VERDE, VERDE_CLARO))):
        x = 20 + i * 950
        d.rounded_rectangle((x, 90, x + 910, 880), 24, fill=claro, outline=cor, width=6)
        d.text((x + 455, 44), tit, font=F(44), fill=cor, anchor='mm')
        folha(d, x + 265, 130, 380, 200, ('{', '  "GolsCasa": 2,' if i == 0 else '  "GolsCasa": 5,', '  ...'), 'jogos.json, no servidor', MONO(34), 56)
        for k, (nome, p) in enumerate((('meu', '9 x 1' if i == 0 else '5 x 1'), ('do colega', '2 x 1' if i == 0 else '5 x 1'))):
            xx = x + 60 + k * 430
            seta(d, xx + 180, 412, xx + 180, 480, CINZA, 8, 26)
            navegador(d, xx, 490, 360, 260)
            certo = p != '9 x 1'
            d.text((xx + 180, 640), p, font=F(76), fill=ESCURO if certo else VERMELHO, anchor='mm')
            d.text((xx + 180, 786), f'navegador {nome}', font=F(36), fill=ESCURO, anchor='mm')
        d.text((x + 455, 844), 'Aperte F5: volta a 2 x 1.' if i == 0 else 'Aperte F5: os dois mudam.', font=F(38, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'copia_e_verdade.png')


def dois_formatos():
    im, d = tela(1900, 760)
    servidor(d, 780, 200, 340, 330)
    d.rounded_rectangle((812, 322, 1088, 412), 12, fill='white')
    d.text((950, 367), 'Servidor', font=F(48), fill=VERDE, anchor='mm')
    volta(d, 765, 365, 600, 365, AZUL, 12, 34)
    seta(d, 1135, 365, 1300, 365, LARANJA, 12, 34)
    navegador(d, 30, 170, 550, 390)
    d.text((305, 290), 'Azul  2 x 1  Verde', font=F(44), fill=ESCURO, anchor='mm')
    d.line((70, 340, 540, 340), fill='#D5DBE1', width=4)
    d.text((305, 390), 'Laranja  3 x 3  Roxo', font=F(44), fill=ESCURO, anchor='mm')
    folha(d, 1320, 170, 550, 390, ('[', '  {', '    "Casa": "Azul",', '    "GolsCasa": 2,', '    ...', '  }'), None, MONO(36), 58)
    for x, t, s, cor in ((305, 'HTML', 'para uma pessoa ver', AZUL), (1595, 'JSON', 'para outro programa usar', LARANJA)):
        d.text((x, 616), t, font=F(56), fill=cor, anchor='mm')
        d.text((x, 676), s, font=F(38, False), fill=ESCURO, anchor='mm')
    for x, t, cor in ((305, 'GET /', AZUL), (1595, 'GET /api/jogos', LARANJA)):
        d.text((x, 120), t, font=MONO(42), fill=cor, anchor='mm')
    salvar(im.crop((0, 80, 1900, 720)), IMG / 'dois_formatos.png')


MARCOS = (('1990', 'Nasce a web', 'No CERN, um laboratório de física na Europa, começam a funcionar o primeiro servidor e o primeiro navegador. A ideia: cientistas de vários países lendo os mesmos textos.', 'páginas prontas'),
          ('1993', 'Livre para todos', 'O CERN libera o código da web, sem cobrar nada. Qualquer pessoa pode ter um servidor.', 'páginas prontas, no mundo todo'),
          ('1995', 'A página montada na hora', 'O código do PHP é aberto ao público. Ele nasceu para contar as visitas de um currículo na internet: agora um programa responde aos pedidos.', 'um programa monta a página'),
          ('1997', 'As regras por escrito', 'Sai a primeira versão padronizada do HTTP, a 1.1. Qualquer navegador conversa com qualquer servidor.', 'todos seguem a mesma regra'),
          ('2005', 'O que se repete já vem pronto', 'O Django, em Python, abre o seu código. É um framework: traz pronto o que quase todo site precisa.', 'o framework poupa trabalho'),
          ('2016', 'O nosso candidato', 'A Microsoft lança o ASP.NET Core 1.0, de código aberto. Ele roda no Windows, no Linux e no macOS.', 'C# responde a sites, aplicativos e jogos'))


def linha_do_tempo():
    im, d = tela(1900, 620)
    d.line((60, 230, 1840, 230), fill=CINZA, width=12)
    for i, (ano, tit, _, hoje) in enumerate(MARCOS):
        x = 160 + i * 316
        cor = (AZUL, AZUL, VERDE, VERDE, LARANJA, LARANJA)[i]
        d.ellipse((x - 30, 200, x + 30, 260), fill=cor, outline='white', width=6)
        d.text((x, 140), ano, font=F(56), fill=cor, anchor='mm')
        d.rounded_rectangle((x - 148, 300, x + 148, 590), 18, fill='#F6F8FA', outline=cor, width=5)
        partes = f11_quebra(tit, F(35), 270)
        d.multiline_text((x, 385), '\n'.join(partes), font=F(35), fill=cor, anchor='mm', align='center', spacing=8)
        d.multiline_text((x, 510), '\n'.join(f11_quebra(hoje, F(29, False), 272)), font=F(29, False), fill=ESCURO, anchor='mm', align='center', spacing=8)
    salvar(im.crop((0, 90, 1900, 620)), IMG / 'linha_do_tempo.png')


def f11_quebra(texto, fonte, largura):
    linhas, atual = [], ''
    for p in texto.split():
        t = f'{atual} {p}'.strip()
        if fonte.getlength(t) <= largura:
            atual = t
        else:
            linhas.append(atual)
            atual = p
    return linhas + [atual]


def boa_pergunta():
    im, d = tela(1900, 720)
    partes = (('Entre', 'chuteira de campo, de society e de futsal,', 'AS OPÇÕES', AZUL, CLARO), ('qual é a melhor para', 'o time da escola, que treina na quadra,', 'PARA QUEM E ONDE', VERDE, VERDE_CLARO),
              ('considerando', 'preço, aderência e durabilidade?', 'OS CRITÉRIOS', LARANJA, LAR_CLARO))
    for i, (a, b, r, cor, fundo) in enumerate(partes):
        y = 90 + i * 190
        d.rounded_rectangle((20, y, 1880, y + 165), 20, fill=fundo, outline=cor, width=6)
        d.text((60, y + 48), a, font=F(38, False), fill=ESCURO, anchor='lm')
        d.text((60, y + 112), b, font=F(50), fill=ESCURO, anchor='lm')
        d.text((1840, y + 82), r, font=F(38), fill=cor, anchor='rm')
    d.text((20, 44), 'Uma boa pergunta de pesquisa tem três partes', font=F(50), fill=ESCURO, anchor='lm')
    d.text((950, 690), 'Sem "para quem", a resposta é gosto. Sem critério, é torcida.', font=F(40, False), fill=CINZA, anchor='mm')
    salvar(im, IMG / 'boa_pergunta.png')


def mapa_sa3(hoje=13):
    im, d = tela(1900, 760)
    passos = (('O caminho', 'o pedido e\na resposta'), ('A conversa', 'pedir, criar, trocar\ne apagar'), ('Os códigos', 'o que cada\nresposta diz'), ('Os formatos', 'REST, JSON\ne XML'),
              ('O framework', 'o primeiro projeto\nweb em C#'), ('O parecer', 'a recomendação\npara a Horizonte'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (VERDE, VERDE_CLARO) if i + 13 < hoje else (LARANJA, LAR_CLARO) if i + 13 == hoje else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        bola(d, x + 145, y + 55, i + 13, cor, 37)
        d.text((x + 145, y + 128), t, font=F(36), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'Qual framework a Horizonte deve adotar?', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), f'SA3: hoje, a aula {hoje}', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas_sa3.png')


# ---------------------------------------------------------------- PDF
RODADAS = (('1', 'O pedido certo', 'Peça <b>um X-salada</b>.'), ('2', 'O combo', 'Peça <b>X-salada, batata e suco</b>. Um papel para cada coisa.'), ('3', 'Fora do cardápio', 'Peça <b>uma pizza</b>.'),
           ('4', 'A cozinha fechou', 'Peça uma batata. A cozinha vira de costas e <b>não responde nada</b>.'), ('5', 'O preço riscado', 'Risque o <b>seu</b> cardápio: X-salada por R$ 2. Peça a conta do X-salada.'))


def kit(nav):
    """Três folhas A4 por grupo de quatro: papéis das pessoas e cardápio; os papéis de pedido; as bandejas."""
    pessoas = (('Cliente', 'Escreve o papel do pedido. Recebe a bandeja. <b>Nunca entra na cozinha.</b>'), ('Garçom', 'Leva o papel e traz a bandeja. <b>Não muda nada</b> no caminho.'),
               ('Cozinha', 'Lê o papel, olha a lista da cozinha e responde. <b>Só trabalha quando chega um pedido.</b>'), ('Observador', 'Lê a rodada em voz alta e anota na tabela do caderno.'))
    menu = '<table class="menu"><tr><td>X-salada</td><td>R$ 20</td></tr><tr><td>Batata</td><td>R$ 12</td></tr><tr><td>Suco</td><td>R$ 8</td></tr></table>'
    f1 = ('<section class="p1"><h1>Lanchonete do Bairro <small>AT03 · um kit para cada grupo de quatro</small></h1><div class="pes">' + ''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a, b in pessoas)
          + f'</div><div class="dois"><div class="card"><h2>Cardápio do cliente</h2>{menu}</div><div class="card coz"><h2>Lista da cozinha</h2>{menu}<p>O cliente não vê esta lista.</p></div></div>'
          + '<h2 class="r">As cinco rodadas</h2><ol>' + ''.join(f'<li><b>{t}.</b> {x}</li>' for _, t, x in RODADAS) + '</ol></section>')
    pedido = '<div class="ped"><h3>PEDIDO <span>nº ____</span></h3><p>Para: <b>Lanchonete do Bairro</b></p><p>Ação: <b>QUERO</b></p><p>O quê: <u></u></p></div>'
    bandeja = '<div class="ped ban"><h3>RESPOSTA <span>ao pedido nº ____</span></h3><p>☐ Aqui está</p><p>☐ Não temos isso</p><p>☐ Deu problema na cozinha</p><p>Na bandeja: <u></u></p></div>'
    html = f1 + f'<section class="g">{pedido * 8}</section><section class="g">{bandeja * 8}</section>'
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 portrait; margin: 0 }
    section { width: 210mm; height: 297mm; overflow: hidden; break-after: page } .p1 { padding: 13mm 14mm } h1 { font-size: 24pt; margin: 0 0 5mm; color: #0B4F9C } h1 small { font-size: 11pt; color: #59636e; font-weight: 400; display: block }
    .pes { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm } .pes div, .card { border: 2px solid #0B4F9C; border-radius: 10px; padding: 4mm 5mm; background: #F7FAFE } h2 { margin: 0 0 2mm; font-size: 17pt; color: #0B4F9C } .pes p { margin: 0; font-size: 12.5pt; line-height: 1.35 }
    .dois { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; margin: 6mm 0 } .card { border-style: dashed } .coz { border-color: #2E7D32; background: #E6F4EA } .coz h2 { color: #2E7D32 } .card p { margin: 2mm 0 0; font-size: 11pt }
    .menu { width: 100%; font-size: 17pt; border-collapse: collapse } .menu td { border-bottom: 1px solid #8c959f; padding: 2.2mm 1mm } .menu td + td { text-align: right; font-weight: 700 } .r { margin-top: 2mm } ol { margin: 0; padding-left: 8mm; font-size: 13.5pt; line-height: 1.4 } li { margin-bottom: 2mm }
    .g { display: grid; grid-template: repeat(4, 74.25mm) / repeat(2, 105mm) } .ped { border: 1px dashed #8c959f; padding: 6mm 8mm; background: #FDEFE2 } .ban { background: #E6F4EA } h3 { margin: 0 0 3mm; font-size: 17pt; color: #B05200 } .ban h3 { color: #2E7D32 } h3 span { font-size: 12pt; font-weight: 400; color: #59636e }
    .ped p { margin: 0 0 3.2mm; font-size: 14pt } .ban p { margin-bottom: 2mm } u { display: inline-block; width: 52mm; height: 6mm; border-bottom: 2px solid #59636e; text-decoration: none } .ped:not(.ban) u { width: 62mm }"""
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{html}')
    sem_estouro(pag, 'section, .ped, .card, .pes div')
    ATV.mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_da_Lanchonete_AT03.pdf'), prefer_css_page_size=True, print_background=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'kit_da_lanchonete.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123})
    pag.close()
    print('kit da lanchonete: 3 páginas')


def cartoes_da_linha(nav):
    """Seis folhas A4 deitadas, sem o ano, e uma folha com os seis anos para recortar."""
    ordem = (4, 1, 5, 0, 3, 2)      # embaralhados: a turma põe em ordem
    html = ''.join(f'<section class="k"><h1>{MARCOS[i][1]}</h1><p>{MARCOS[i][2]}</p></section>' for i in ordem)
    html += '<section class="anos">' + ''.join(f'<div>{m[0]}</div>' for m in MARCOS) + '</section>'
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 landscape; margin: 0 } section { width: 297mm; height: 210mm; overflow: hidden; break-after: page }
    .k { padding: 18mm 22mm; border: 5mm solid #0B4F9C; display: flex; flex-direction: column; justify-content: center } h1 { font-size: 50pt; line-height: 1.1; margin: 0 0 10mm; color: #0B4F9C } p { font-size: 29pt; line-height: 1.35; margin: 0 }
    .anos { display: grid; grid-template: repeat(2, 105mm) / repeat(3, 99mm) } .anos div { border: 1px dashed #8c959f; display: grid; place-items: center; font-size: 72pt; font-weight: 800; color: #B05200; background: #FDEFE2 }"""
    pag = nav.new_page(viewport={'width': 1123, 'height': 794}, device_scale_factor=1)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{html}')
    sem_estouro(pag, 'section')
    pag.pdf(path=str(c.DOC / 'Cartoes_da_Linha_do_Tempo.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    print('cartões da linha do tempo: 7 páginas')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    if 'figuras' in quais:
        lanchonete()
        caminho()
        caminho(True, ATV / 'img' / 'mapa_em_branco.png')
        for f in (varios_pedidos, partes_do_endereco, quem_respondeu, copia_e_verdade, dois_formatos, linha_do_tempo, boa_pergunta, mapa_sa3):
            f()
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit(nav)
            cartoes_da_linha(nav)
            nav.close()
