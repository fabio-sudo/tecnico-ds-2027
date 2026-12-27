# -*- coding: utf-8 -*-
"""Figuras da Aula 16 de Back-End: para gente e para programa, as peças de um endereço, um endereço com quatro ações, a mesma coisa em duas
roupas, as partes de um XML, as quatro regras do XML, REST ao lado de SOAP e as seis aulas da SA3. Em PDF, o kit "monte o pedido" (AT02).

Uso: python figuras_be_a016.py [figuras] [pdf]
"""
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a016 as c
import figuras_be_a011 as f11
import figuras_be_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO
from figuras_be_a006 import sem_estouro
from figuras_be_a010 import seta

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
f11.c = c
f13.IMG = IMG
tela, salvar, bola, servidor = f13.tela, f13.salvar, f13.bola, f13.servidor
ROXO, ROXO_CLARO, CINZA_CLARO = '#6A3FA0', '#F1EBF9', '#F1F3F5'
METODOS = (('GET', 'ver', AZUL, CLARO), ('POST', 'criar', VERDE, VERDE_CLARO), ('PATCH', 'mudar um pedaço', LARANJA, LAR_CLARO), ('PUT', 'trocar tudo', ROXO, ROXO_CLARO), ('DELETE', 'apagar', VERMELHO, VERM_CLARO))


def pecas_do_endereco():
    im, d = tela(1900, 640)
    f = MONO(74)
    pecas = (('GET', 'a ação', 'é o método', LARANJA), ('/times', 'a coisa', 'no plural', AZUL), ('/2', 'qual', 'o número dela', VERDE), ('/jogadores', 'as coisas', 'de dentro dela', ROXO), ('?posicao=Gol', 'o filtro', 'só alguns', CINZA))
    x = 24
    for i, (t, a, b, cor) in enumerate(pecas):
        w = f.getlength(t)
        d.rounded_rectangle((x, 90, x + w + 40, 220), 16, fill='white', outline=cor, width=7)
        d.text((x + 20 + w / 2, 155), t, font=f, fill=cor, anchor='mm')
        d.line((x + 20 + w / 2, 226, x + 20 + w / 2, 300), fill=cor, width=6)
        d.text((x + 20 + w / 2, 346), a, font=F(42), fill=cor, anchor='mm')
        d.text((x + 20 + w / 2, 400), b, font=F(32, False), fill=ESCURO, anchor='mm')
        x += w + 40 + (80 if i == 0 else 24)
    d.rounded_rectangle((120, 480, 1780, 610), 20, fill=LAR_CLARO, outline=LARANJA, width=6)
    d.text((950, 545), 'O endereço diz a coisa. O método diz a ação.', font=F(64), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'pecas_do_endereco.png')


def um_endereco():
    im, d = tela(1900, 800)
    d.rounded_rectangle((20, 310, 700, 490), 22, fill='white', outline=ESCURO, width=8)
    d.text((360, 400), '/jogadores/5', font=MONO(78), fill=ESCURO, anchor='mm')
    d.text((360, 250), 'Um endereço só', font=F(48), fill=ESCURO, anchor='mm')
    itens = (('GET', 'Mostre a ficha 5', AZUL, CLARO), ('PATCH', 'Mude um pedaço da ficha 5', LARANJA, LAR_CLARO), ('PUT', 'Troque a ficha 5 inteira', ROXO, ROXO_CLARO), ('DELETE', 'Apague a ficha 5', VERMELHO, VERM_CLARO))
    for i, (m, t, cor, claro) in enumerate(itens):
        y = 20 + i * 195
        d.line((700, 400, 800, y + 82), fill=cor, width=8)
        d.rounded_rectangle((800, y, 1880, y + 164), 20, fill=claro, outline=cor, width=6)
        d.text((840, y + 82), m, font=MONO(62), fill=cor, anchor='lm')
        d.text((1110, y + 82), t, font=F(48), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'um_endereco_quatro_acoes.png')


# cada linha do time: a cor diz qual dado é
JSON_LINHAS = (('{', ESCURO), ('  "id": 1,', AZUL), ('  "nome": "Azul",', LARANJA), ('  "pontos": 6,', VERDE), ('  "inscrito": true,', ROXO), ('  "cores": [', VERMELHO), ('    "azul",', VERMELHO), ('    "branco"', VERMELHO), ('  ]', VERMELHO), ('}', ESCURO))
XML_LINHAS = (('<?xml version="1.0" ... ?>', CINZA), ('<time id="1">', AZUL), ('  <nome>Azul</nome>', LARANJA), ('  <pontos>6</pontos>', VERDE), ('  <inscrito>true</inscrito>', ROXO), ('  <cores>', VERMELHO), ('    <cor>azul</cor>', VERMELHO), ('    <cor>branco</cor>', VERMELHO), ('  </cores>', VERMELHO), ('</time>', ESCURO))


# a loja de jogos: o exemplo das explicações, para não entregar a resposta da AT04, que é com o time
JOGO_JSON = (('{', ESCURO), ('  "id": 7,', AZUL), ('  "titulo": "Corrida Turbo",', LARANJA), ('  "preco": 50,', VERDE), ('  "disponivel": true,', ROXO), ('  "aparelhos": [', VERMELHO), ('    "PC",', VERMELHO), ('    "celular"', VERMELHO), ('  ]', VERMELHO), ('}', ESCURO))
JOGO_XML = (('<?xml version="1.0" ... ?>', CINZA), ('<jogo id="7">', AZUL), ('  <titulo>Corrida Turbo</titulo>', LARANJA), ('  <preco>50</preco>', VERDE), ('  <disponivel>true</disponivel>', ROXO), ('  <aparelhos>', VERMELHO), ('    <aparelho>PC</aparelho>', VERMELHO), ('    <aparelho>celular</aparelho>', VERMELHO), ('  </aparelhos>', VERMELHO), ('</jogo>', ESCURO))


def duas_roupas():
    # a do time responde à AT04: fica com o docente
    roupas(JSON_LINHAS, XML_LINHAS, c.DOC / 'img' / 'duas_roupas_do_time.png')
    roupas(JOGO_JSON, JOGO_XML, IMG / 'duas_roupas_do_jogo.png')


def roupas(em_json, em_xml, arquivo):
    im, d = tela(1900, 900)
    for i, (t, s, linhas, cor) in enumerate((('JSON', 'Accept: application/json', em_json, AZUL), ('XML', 'Accept: application/xml', em_xml, LARANJA))):
        x = 20 + i * 950
        d.rounded_rectangle((x, 20, x + 910, 800), 24, fill='white', outline=cor, width=7)
        d.rounded_rectangle((x, 20, x + 910, 130), 24, fill=cor)
        d.rectangle((x, 90, x + 910, 130), fill=cor)
        d.text((x + 40, 76), t, font=F(56), fill='white', anchor='lm')
        d.text((x + 870, 76), s, font=MONO(34), fill='white', anchor='rm')
        for k, (li, cl) in enumerate(linhas):
            d.text((x + 50, 178 + k * 63), li, font=MONO(46), fill=cl, anchor='lm')
    d.text((950, 852), 'O dado é o mesmo. Só muda a roupa.', font=F(52), fill=ESCURO, anchor='mm')
    salvar(im, arquivo)


def partes_do_xml():
    im, d = tela(1900, 900)
    d.rounded_rectangle((20, 40, 1180, 860), 24, fill='#F6F8FA', outline=ESCURO, width=6)
    f = MONO(52)
    linhas = (('<?xml version="1.0" ... ?>', CINZA), ('<jogo id="7">', AZUL), ('  <titulo>Corrida Turbo</titulo>', LARANJA), ('  <preco>50</preco>', ESCURO), ('  <estoque>12</estoque>', ESCURO), ('</jogo>', AZUL))
    ys = [100, 230, 440, 560, 680, 800]
    for (li, cor), y in zip(linhas, ys):
        d.text((60, y), li, font=f, fill=cor, anchor='lm')
    notas = ((ys[0], '1', 'A primeira linha', 'diz que é XML. Pode faltar.', CINZA), (ys[1], '2', 'A tag de fora', 'abraça tudo. Só existe uma.', AZUL), (ys[2], '4', 'Uma tag e o seu valor', 'abre, valor, fecha com a barra.', LARANJA), (ys[5], '2', 'A tag de fora fecha', 'na última linha.', AZUL))
    for y, n, a, b, cor in notas:
        d.line((60 + f.getlength(next(li for (li, _), yy in zip(linhas, ys) if yy == y)) + 24, y, 1230, y), fill=cor, width=6)
        bola(d, 1260, y, n, cor, 34)
        d.text((1316, y - 26), a, font=F(42), fill=cor, anchor='lm')
        d.text((1316, y + 26), b, font=F(32, False), fill=ESCURO, anchor='lm')
    x0 = 60 + f.getlength('<jogo ')
    d.rounded_rectangle((x0 - 8, ys[1] - 40, x0 + f.getlength('id="7"') + 8, ys[1] + 40), 10, outline=VERDE, width=6)
    d.line((x0 + 90, ys[1] + 40, x0 + 90, ys[1] + 108), fill=VERDE, width=6)
    d.line((x0 + 87, ys[1] + 108, 1230, ys[1] + 108), fill=VERDE, width=6)
    bola(d, 1260, ys[1] + 108, '3', VERDE, 34)
    d.text((1316, ys[1] + 82), 'Um atributo', font=F(42), fill=VERDE, anchor='lm')
    d.text((1316, ys[1] + 134), 'um dado dentro da própria tag.', font=F(32, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'partes_do_xml.png')


REGRAS = (('Uma tag de fora abraça tudo.', ('<jogo>...</jogo>', '<jogo>...</jogo>'), ('<jogos>', '  <jogo>...</jogo> ...', '</jogos>')), ('Tag que abre, fecha.', ('<preco>50',), ('<preco>50</preco>',)),
          ('Maiúscula e minúscula são diferentes.', ('<estilo>Luta</Estilo>',), ('<estilo>Luta</estilo>',)), ('Os sinais & e < têm escrita própria.', ('<titulo>Luta & Magia</titulo>',), ('<titulo>Luta &amp; Magia</titulo>',)))


def quatro_regras():
    im, d = tela(1900, 1040)
    for x, t, cor in ((560 + 335, 'Não vale', VERMELHO), (1235 + 322, 'Vale', VERDE)):
        d.text((x, 36), t, font=F(44), fill=cor, anchor='mm')
    for i, (r, errado, certo) in enumerate(REGRAS):
        y = 76 + i * 240
        d.rounded_rectangle((20, y, 540, y + 220), 18, fill=CLARO, outline=AZUL, width=5)
        bola(d, 74, y + 110, i + 1, AZUL, 36)
        d.multiline_text((130, y + 110), '\n'.join(f13.f11_quebra(r, F(40), 390)), font=F(40), fill=ESCURO, anchor='lm', spacing=10)
        for x, w, linhas, cor, claro in ((560, 650, errado, VERMELHO, VERM_CLARO), (1230, 650, certo, VERDE, VERDE_CLARO)):
            d.rounded_rectangle((x, y, x + w, y + 220), 18, fill=claro, outline=cor, width=5)
            for k, li in enumerate(linhas):
                tam = min(36, int(36 * (w - 40) / max(1, MONO(36).getlength(li))))
                d.text((x + 22, y + 110 + (k - (len(linhas) - 1) / 2) * 56), li, font=MONO(tam), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'quatro_regras.png')


def rest_e_soap():
    im, d = tela(1900, 900)
    for i, (t, s, cor, claro) in enumerate((('REST', 'cada coisa tem o seu endereço', AZUL, CLARO), ('SOAP', 'um endereço só, e uma carta', LARANJA, LAR_CLARO))):
        x = 20 + i * 950
        d.rounded_rectangle((x, 20, x + 910, 880), 24, fill=claro, outline=cor, width=6)
        d.text((x + 455, 84), t, font=F(64), fill=cor, anchor='mm')
        d.text((x + 455, 150), s, font=F(40, False), fill=ESCURO, anchor='mm')
    for k, (li, cor) in enumerate((('GET    /api/times', AZUL), ('GET    /api/times/1', AZUL), ('DELETE /api/jogadores/4', VERMELHO))):
        y = 230 + k * 130
        d.rounded_rectangle((60, y, 890, y + 100), 14, fill='white', outline=cor, width=5)
        d.text((90, y + 50), li, font=MONO(46), fill=cor, anchor='lm')
    d.text((475, 700), 'A ação está no método.', font=F(44), fill=ESCURO, anchor='mm')
    d.text((475, 770), 'O corpo só vai quando precisa.', font=F(38, False), fill=ESCURO, anchor='mm')
    d.rounded_rectangle((1010, 230, 1840, 330), 14, fill='white', outline=LARANJA, width=5)
    d.text((1040, 280), 'POST   /servico', font=MONO(46), fill=LARANJA, anchor='lm')
    d.rounded_rectangle((1010, 360, 1840, 640), 10, fill='white', outline=ESCURO, width=5)
    d.line((1010, 360, 1425, 430, 1840, 360), fill='#B8C0C9', width=5)
    for k, (li, cor) in enumerate((('<Envelope>', CINZA), ('  <BuscarTime>', LARANJA), ('    <numero>1</numero>', ESCURO))):
        d.text((1050, 470 + k * 58), li, font=MONO(40), fill=cor, anchor='lm')
    d.text((1425, 700), 'A ação está dentro da carta.', font=F(44), fill=ESCURO, anchor='mm')
    d.text((1425, 770), 'Todo pedido leva um envelope em XML.', font=F(38, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'rest_e_soap.png')


# ---------------------------------------------------------------- PDF: o kit da AT02, três folhas deitadas por grupo
MISSOES = ('Mostre todos os times.', 'Mostre só o time&nbsp;2.', 'Mostre os jogadores do time&nbsp;2.', 'Mostre só quem joga no gol, em todo o campeonato.', 'Inscreva um jogador novo.', 'O jogador 5 mudou de posição. Mude só isso.', 'A ficha do jogador 5 veio errada. Troque a ficha inteira.', 'O jogador 5 saiu do campeonato.')
CASAS = (('A ação', 'o método', LARANJA), ('A coisa', 'no plural', AZUL), ('Qual', 'o número', VERDE), ('De dentro dela', 'se precisar', ROXO), ('O filtro', 'se precisar', CINZA))
CARTOES = [(m, LARANJA, 'a ação') for m in ('GET', 'GET', 'GET', 'POST', 'PATCH', 'PUT', 'DELETE')] + [(t, cor, r) for t, cor, r in (('/times', AZUL, 'a coisa'), ('/jogadores', AZUL, 'a coisa'), ('/jogadores', ROXO, 'de dentro dela'), ('/2', VERDE, 'qual'), ('/5', VERDE, 'qual'),
           ('?posicao=Gol', CINZA, 'o filtro'), ('?time=Azul', CINZA, 'o filtro'))] + [(t, ESCURO, 'onde usar?') for t in ('/listar', '/apagar', '/novo', '/mudar', '/goleiros', '/time2', '', '', '', '')]
CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 landscape; margin: 0 }
    section { width: 297mm; height: 209.5mm; overflow: hidden; break-after: page } section:last-child { break-after: auto } .p1 { padding: 10mm 9mm } h1 { font-size: 26pt; margin: 0 0 3mm; color: #0B4F9C } h1 small { font-size: 12pt; color: #59636e; font-weight: 400; margin-left: 6mm }
    ol { margin: 0 0 6mm; padding-left: 8mm; font-size: 16pt; line-height: 1.5 } .tab { display: grid; grid-template-columns: 1fr 18mm repeat(4, 1fr); gap: 2mm; align-items: end } .api { font: 700 20pt Consolas, monospace; padding-bottom: 22mm; text-align: center }
    .casa h3 { margin: 0; font-size: 15pt } .casa p { margin: 0 0 1.5mm; font-size: 11.5pt; color: #59636e } .vaga { height: 54mm; border: 3px dashed; border-radius: 10px } .corpo { margin-top: 6mm; border: 3px dashed #59636e; border-radius: 10px; padding: 4mm 6mm; font-size: 15pt } .corpo b { margin-right: 8mm }
    .cs { display: grid; grid-template: repeat(4, 52.3mm) / repeat(6, 49.5mm) } .ct { border: 1px dashed #8c959f; padding: 2.5mm } .ct div { height: 100%; border: 4px solid; border-radius: 10px; display: grid; place-content: center; text-align: center } .ct b { font: 700 17pt Consolas, monospace; white-space: nowrap } .ct small { font-size: 10.5pt; color: #59636e }
    .ms { display: grid; grid-template: repeat(2, 104.75mm) / repeat(4, 74.25mm) } .mi { border: 1px dashed #8c959f; padding: 8mm 7mm; font-size: 20pt; line-height: 1.25 } .mi b { display: block; width: 14mm; height: 14mm; line-height: 14mm; border-radius: 50%; background: #E8771E; color: white; text-align: center; margin-bottom: 6mm }"""


def kit(nav):
    f1 = ('<section class="p1"><h1>Monte o Pedido <small>AT02 · um kit para cada grupo de três ou quatro</small></h1><ol><li>Recorte os cartões e as oito missões. O tabuleiro fica inteiro.</li><li>Uma pessoa tira uma missão e lê em voz alta. O grupo monta o pedido nas casas. <b>Nem toda casa é usada.</b></li>'
          '<li>Montou? Leia o pedido em voz alta e copie no caderno. Desmonte e tire outra missão.</li><li>No fim, separe os cartões pretos que ninguém usou. <b>O que eles têm em comum?</b></li></ol><div class="tab">'
          + ''.join(f'<div class="casa"><h3 style="color:{cor}">{t}</h3><p>{s}</p><div class="vaga" style="border-color:{cor}"></div></div>' + ('<div class="api">/api</div>' if t == 'A ação' else '') for t, s, cor in CASAS) + '</div>'
          '<div class="corpo"><b>Leva dados no corpo?</b> ( ) não &nbsp;&nbsp;&nbsp; ( ) sim, quais: ________________________________________________</div></section>')
    f2 = '<section class="cs">' + ''.join(f'<div class="ct"><div style="border-color:{cor}"><b style="color:{cor}">{t}</b><small>{r if t else "em branco: escreva"}</small></div></div>' for t, cor, r in CARTOES) + '</section>'
    f3 = '<section class="ms">' + ''.join(f'<div class="mi"><b>{i}</b>{t}</div>' for i, t in enumerate(MISSOES, 1)) + '</section>'
    pag = nav.new_page(viewport={'width': 1123, 'height': 794}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{CSS}</style>{f1}{f2}{f3}')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    sem_estouro(pag, 'section, .ct, .mi')
    pag.pdf(path=str(ATV / 'Kit_Monte_o_Pedido_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_tabuleiro', 'kit_cartoes', 'kit_missoes')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 791.8, 'width': 1123, 'height': 791})
    pag.close()
    print('kit monte o pedido: 3 páginas')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    if 'figuras' in quais:
        for f in (f13.dois_formatos, pecas_do_endereco, um_endereco, duas_roupas, partes_do_xml, quatro_regras, rest_e_soap):
            f()
        f13.mapa_sa3(16)
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit(nav)
            nav.close()
