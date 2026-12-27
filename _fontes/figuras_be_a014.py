# -*- coding: utf-8 -*-
"""Figuras da Aula 14 de Back-End: os seis métodos, trocar um pedaço e trocar tudo, onde vai o dado, entrada-processamento-saída, três clientes e
uma API, mandar duas vezes e as seis aulas da SA3. Em PDF, o kit da secretaria do campeonato (AT02), com fichas e cartões de pedido.

Uso: python figuras_be_a014.py [figuras] [pdf]
"""
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a014 as c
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
tela, salvar, folha, volta, bola, navegador, servidor = f13.tela, f13.salvar, f13.folha, f13.volta, f13.bola, f13.navegador, f13.servidor
ROXO, ROXO_CLARO, MARROM = '#6A3FA0', '#F1EBF9', '#8A5A00'
# método, o que ele diz em português, exemplo de endereço, leva corpo?, o que a API fez, código, cor
VERBOS = (('GET', 'ver', '/api/jogadores', 'não', 'mostrou as fichas', '200', AZUL), ('POST', 'criar', '/api/jogadores', 'a ficha nova', 'criou a ficha 7', '201', VERDE),
          ('PATCH', 'trocar um pedaço', '/api/jogadores/1', 'só o que muda', 'trocou só os gols', '200', ROXO), ('PUT', 'trocar tudo', '/api/jogadores/5', 'a ficha inteira', 'trocou a ficha inteira', '200', LARANJA),
          ('DELETE', 'apagar', '/api/jogadores/6', 'não', 'apagou a ficha 6', '204', VERMELHO), ('OPTIONS', 'perguntar o que pode', '/api/jogadores', 'não', 'disse o que aceita', '204', CINZA))


def seis_metodos():
    im, d = tela(1900, 900)
    col = (20, 360, 800, 1240, 1560)
    for x, t in zip(col, ('Método', 'Em português', 'Com quem', 'Leva corpo?', 'Voltou')):
        d.text((x + 10, 44), t, font=F(36), fill=CINZA, anchor='lm')
    for i, (m, p, e, corpo, fez, cod, cor) in enumerate(VERBOS):
        y = 90 + i * 134
        d.rounded_rectangle((20, y, 1880, y + 118), 18, fill='#F6F8FA', outline=cor, width=5)
        d.rounded_rectangle((20, y, 330, y + 118), 18, fill=cor)
        d.text((175, y + 59), m, font=F(48), fill='white', anchor='mm')
        d.text((col[1] + 10, y + 59), p, font=F(38), fill=ESCURO, anchor='lm')
        d.text((col[2] + 10, y + 59), e, font=MONO(36), fill=ESCURO, anchor='lm')
        d.text((col[3] + 10, y + 59), corpo, font=F(37, corpo != 'não'), fill=CINZA if corpo == 'não' else cor, anchor='lm')
        d.text((col[4] + 10, y + 36), cod, font=F(44), fill=cor, anchor='lm')
        d.text((col[4] + 10, y + 84), fez, font=F(30, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'seis_metodos.png')


def pedaco_ou_tudo():
    im, d = tela(1900, 960)
    ficha = lambda n, t, p, g: (f'nome: {n}', f'time: {t}', f'posição: {p}', f'gols: {g}')
    for i, (m, tit, cor, claro, corpo, depois, nota) in enumerate((
            ('PATCH', 'troca só o que veio', ROXO, ROXO_CLARO, ('{', '  "gols": 5', '}'), ficha('Iara', 'Roxo', 'Ala', '5'), 'O resto ficou como estava.'),
            ('PUT', 'troca a ficha inteira', LARANJA, LAR_CLARO, ('{', '  "nome": "Iara",', '  "gols": 5', '}'), ficha('Iara', '', '', '5'), 'O que não veio ficou vazio.'))):
        x = 20 + i * 950
        d.rounded_rectangle((x, 110, x + 910, 940), 24, fill=claro, outline=cor, width=6)
        d.text((x + 455, 50), f'{m}: {tit}', font=F(46), fill=cor, anchor='mm')
        d.text((x + 40, 160), 'A ficha 5, antes', font=F(34, False), fill=CINZA, anchor='lm')
        folha(d, x + 40, 190, 370, 260, ficha('Iara', 'Roxo', 'Ala', '4'), None, F(38, False), 58)
        d.text((x + 500, 160), 'O corpo do pedido', font=F(34, False), fill=CINZA, anchor='lm')
        d.rounded_rectangle((x + 500, 190, x + 870, 450), 14, fill='white', outline=cor, width=5)
        for k, t in enumerate(corpo):
            d.text((x + 520, 232 + k * 58), t, font=MONO(34), fill=ESCURO, anchor='lm')
        d.line((x + 455, 480, x + 455, 560), fill=cor, width=12)
        d.polygon(((x + 425, 556), (x + 485, 556), (x + 455, 596)), fill=cor)
        d.text((x + 510, 536), f'{m} /api/jogadores/5', font=MONO(30), fill=cor, anchor='lm')
        folha(d, x + 270, 610, 370, 260, depois, None, F(38, False), 58)
        if i:
            for k in (1, 2):
                d.rounded_rectangle((x + (446 if k == 2 else 384), 652 + k * 58 - 24, x + 620, 652 + k * 58 + 24), 8, outline=VERMELHO, width=5)
        d.text((x + 455, 904), nota, font=F(40), fill=VERMELHO if i else cor, anchor='mm')
    salvar(im, IMG / 'pedaco_ou_tudo.png')


def onde_vai_o_dado():
    im, d = tela(1900, 860)
    itens = (('No caminho', 'diz com quem', (('GET /api/jogadores', ESCURO), ('/2', AZUL)), 'A ficha 2, e só ela.', AZUL, CLARO),
             ('Na query', 'filtra', (('GET /api/jogadores', ESCURO), ('?time=Azul', LARANJA)), 'As fichas do time Azul. Vem depois da interrogação.', LARANJA, LAR_CLARO),
             ('No corpo', 'carrega', (('POST /api/jogadores', ESCURO), ('  +  { "nome": "Nina", ... }', VERDE)), 'Os dados da ficha nova. Não aparecem no endereço.', VERDE, VERDE_CLARO))
    for i, (t, s, partes, nota, cor, claro) in enumerate(itens):
        y = 20 + i * 255
        d.rounded_rectangle((20, y, 1880, y + 230), 22, fill=claro, outline=cor, width=6)
        d.text((60, y + 78), t, font=F(52), fill=cor, anchor='lm')
        d.text((60, y + 150), s, font=F(42, False), fill=ESCURO, anchor='lm')
        x, f = 520, MONO(44)
        for p, k in partes:
            d.text((x, y + 82), p, font=f, fill=k, anchor='lm')
            x += f.getlength(p)
        d.text((520, y + 160), nota, font=F(38, False), fill=ESCURO, anchor='lm')
    d.text((950, 820), 'Query filtra. Corpo carrega.', font=F(48), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'onde_vai_o_dado.png')


def entrada_saida():
    im, d = tela(1900, 700)
    col = (('Entrada', 'o que o pedido leva', ('método: PATCH', 'endereço: /api/jogadores/2', 'corpo: { "gols": 6 }'), LARANJA, LAR_CLARO, 560),
           ('Processamento', 'o que o servidor faz', ('1. acha a ficha 2', '2. confere: 6 é um número', '3. troca só os gols'), VERDE, VERDE_CLARO, 530),
           ('Saída', 'o que volta', ('código: 200', 'corpo: a ficha 2,', 'já com 6 gols'), AZUL, CLARO, 470))
    x = 20
    for i, (t, s, linhas, cor, claro, w) in enumerate(col):
        d.rounded_rectangle((x, 110, x + w, 600), 24, fill=claro, outline=cor, width=6)
        d.rounded_rectangle((x, 110, x + w, 230), 24, fill=cor)
        d.rectangle((x, 190, x + w, 230), fill=cor)
        d.text((x + w / 2, 170), t, font=F(54), fill='white', anchor='mm')
        d.text((x + w / 2, 284), s, font=F(38, False), fill=cor, anchor='mm')
        for k, li in enumerate(linhas):
            d.text((x + 30, 376 + k * 78), li, font=F(37), fill=ESCURO, anchor='lm')
        if i < 2:
            seta(d, x + w + 14, 355, x + w + 140, 355, ESCURO, 12, 36)
        x += w + 150
    d.text((950, 48), 'A ficha 2 marcou mais um gol', font=F(48), fill=ESCURO, anchor='mm')
    d.text((950, 656), 'Todo pedido tem as três partes. Até o que dá errado: a saída é o código e a explicação.', font=F(38, False), fill=CINZA, anchor='mm')
    salvar(im, IMG / 'entrada_processamento_saida.png')


def tres_clientes():
    im, d = tela(1900, 820)
    itens = (('Navegador', 'digitar um endereço só faz GET', AZUL, CLARO), ('Postman', 'faz qualquer pedido, com botões', LARANJA, LAR_CLARO), ('Pedidos.http', 'faz e guarda, num arquivo de texto', ROXO, ROXO_CLARO))
    for i, (t, s, cor, claro) in enumerate(itens):
        y = 90 + i * 245
        d.rounded_rectangle((20, y, 860, y + 200), 22, fill=claro, outline=cor, width=6)
        d.text((60, y + 70), t, font=F(52), fill=cor, anchor='lm')
        d.text((60, y + 140), s, font=F(38, False), fill=ESCURO, anchor='lm')
        alvo = (330, 435, 540)[i]
        seta(d, 880, y + 75, 1290, alvo - 20, cor, 10, 30)
    servidor(d, 1320, 220, 520, 430)
    d.rounded_rectangle((1350, 350, 1810, 520), 14, fill='white', outline=VERDE, width=5)
    d.text((1580, 400), 'API do campeonato', font=F(44), fill=VERDE, anchor='mm')
    d.text((1580, 468), 'localhost:5080', font=MONO(38), fill=ESCURO, anchor='mm')
    d.text((440, 40), 'Quem pede: os clientes', font=F(42), fill=ESCURO, anchor='mm')
    d.text((1580, 150), 'Quem responde', font=F(42), fill=ESCURO, anchor='mm')
    d.text((1580, 712), 'O servidor não sabe quem pediu.', font=F(38), fill=ESCURO, anchor='mm')
    d.text((1580, 766), 'Ele só lê o pedido.', font=F(38), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'tres_clientes.png')


def duas_vezes():
    im, d = tela(1900, 720)
    itens = (('POST', 'criar a Nina', ('criou a ficha 7', 'criou a ficha 8'), 'duas Ninas', VERMELHO, VERM_CLARO), ('PATCH', 'gols: 6, na ficha 2', ('ficou com 6', 'continua com 6'), 'nada de novo', VERDE, VERDE_CLARO),
             ('PUT', 'a ficha 3 inteira', ('ficou certa', 'continua certa'), 'nada de novo', VERDE, VERDE_CLARO), ('DELETE', 'a ficha 4', ('apagou (204)', 'não temos (404)'), 'só uma foi apagada', VERDE, VERDE_CLARO))
    for x, t in ((560, '1ª vez'), (960, '2ª vez'), (1380, 'No fim')):
        d.text((x, 44), t, font=F(42), fill=CINZA, anchor='lm')
    for i, (m, s, vezes, fim, cor, claro) in enumerate(itens):
        y = 90 + i * 155
        d.rounded_rectangle((20, y, 1880, y + 136), 20, fill=claro, outline=cor, width=5)
        d.text((50, y + 46), m, font=F(46), fill=ESCURO, anchor='lm')
        d.text((50, y + 100), s, font=F(32, False), fill=ESCURO, anchor='lm')
        for x, t in zip((560, 960), vezes):
            d.text((x, y + 68), t, font=F(38, False), fill=ESCURO, anchor='lm')
        d.text((1380, y + 68), fim, font=F(44), fill=cor, anchor='lm')
    salvar(im, IMG / 'duas_vezes.png')


# ---------------------------------------------------------------- PDF
PAPEIS = (('Cliente', 'Lê o cartão em voz alta e entrega. <b>Não toca nas fichas.</b>'), ('Secretaria', 'Faz <b>só</b> o que o cartão pede e responde com uma das frases abaixo.'),
          ('Conferência', 'Confere pelas regras e anota na tabela do caderno.'))
REGRAS = (('VER', 'Mostre a ficha. Ela volta para o arquivo, igual.'), ('CRIAR', 'Pegue uma ficha em branco e copie os dados do cartão. O número é o próximo: quem dá é a secretaria.'),
          ('TROCAR UM PEDAÇO', 'Risque só o que o cartão diz e escreva o novo. O resto fica.'),
          ('TROCAR TUDO', 'Pegue uma ficha em branco, com o mesmo número. Copie <b>só o que está no cartão</b>. O que não veio fica vazio. A velha vai para o lixo.'),
          ('APAGAR', 'A ficha vai para o lixo. O número dela não é usado de novo.'), ('PERGUNTAR', 'Não mexa em nada. Diga o que dá para fazer naquele lugar.'))
CARTOES = (('VER', 'o arquivo de fichas', ''), ('VER', 'o arquivo de fichas,<br>só do time Azul', ''), ('CRIAR', 'no arquivo de fichas', 'nome: Nina<br>time: Roxo<br>posição: Ala<br>gols: 0'), ('TROCAR UM PEDAÇO', 'na ficha 2', 'gols: 6'),
           ('TROCAR TUDO', 'na ficha 3', 'nome: Duda<br>time: Laranja<br>gols: 2'), ('APAGAR', 'a ficha 4', ''), ('APAGAR', 'a ficha 4', ''), ('PERGUNTAR O QUE PODE', 'no arquivo de fichas', ''))


def kit(nav):
    """Três folhas A4 por grupo: papéis e regras; oito fichas (quatro preenchidas); oito cartões de pedido."""
    f1 = ('<section class="p1"><h1>Secretaria do Campeonato <small>AT02 · um kit para cada grupo de três ou quatro</small></h1><div class="pes">' + ''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a, b in PAPEIS)
          + '</div><h2 class="r">As regras da secretaria</h2><table>' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in REGRAS)
          + '</table><div class="dois"><div class="card"><h2>O que dá para fazer</h2><p><b>No arquivo de fichas:</b> ver e criar.</p><p><b>Em uma ficha:</b> ver, trocar um pedaço, trocar tudo e apagar.</p></div>'
          '<div class="card coz"><h2>As frases da resposta</h2><p>“Aqui está.”</p><p>“Pronto: criei a ficha ___.”</p><p>“Pronto, e não tenho nada para mostrar.”</p><p>“Não temos essa ficha.”</p></div></div>'
          '<p class="m"><b>A cada dois cartões, troquem os papéis.</b> Em grupo de quatro, duas pessoas cuidam da secretaria.</p></section>')
    ficha = lambda n, *v: f'<div class="fi"><h3>FICHA Nº <u class="n">{n}</u></h3>' + ''.join(f'<p>{k}: <u>{x}</u></p>' for k, x in zip(('nome', 'time', 'posição', 'gols'), v)) + '</div>'
    fichas = ''.join(ficha(n, *v) for n, *v in c.JOGADORES[:4]) + ficha('', '', '', '', '') * 4
    cartao = lambda i, a, o, b: (f'<div class="ped"><h3><span>pedido {i}</span>{a}</h3><p class="onde">{o}</p>' + (f'<div class="env"><b>Dados que vão junto</b><br>{b}</div>' if b else '<p class="nada">Não leva dados.</p>') + '</div>')
    html = f1 + f'<section class="g">{fichas}</section><section class="g">' + ''.join(cartao(i, *x) for i, x in enumerate(CARTOES, 1)) + '</section>'
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 portrait; margin: 0 }
    section { width: 210mm; height: 297mm; overflow: hidden; break-after: page } .p1 { padding: 13mm 14mm } h1 { font-size: 24pt; margin: 0 0 5mm; color: #0B4F9C } h1 small { font-size: 11pt; color: #59636e; font-weight: 400; display: block }
    .pes { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4mm } .pes div, .card { border: 2px solid #0B4F9C; border-radius: 10px; padding: 4mm; background: #F7FAFE } h2 { margin: 0 0 2mm; font-size: 17pt; color: #0B4F9C } .pes p, .card p { margin: 0 0 1.5mm; font-size: 12.5pt; line-height: 1.35 }
    .r { margin: 7mm 0 2mm } table { width: 100%; border-collapse: collapse; font-size: 13pt; line-height: 1.35 } th { width: 48mm; text-align: left; color: #B05200; vertical-align: top } th, td { border-bottom: 1px solid #c9cfd6; padding: 2.2mm 2mm }
    .dois { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; margin: 7mm 0 5mm } .coz { border-color: #2E7D32; background: #E6F4EA } .coz h2 { color: #2E7D32 } .m { font-size: 13pt; margin: 0 }
    .g { display: grid; grid-template: repeat(4, 74.25mm) / repeat(2, 105mm) } .fi, .ped { border: 1px dashed #8c959f; padding: 6mm 9mm } h3 { margin: 0 0 3mm; font-size: 17pt; color: #0B4F9C }
    .fi p { margin: 0 0 2.6mm; font-size: 16pt } .fi u { display: inline-block; min-width: 52mm; height: 8.5mm; border-bottom: 2px solid #59636e; text-decoration: none; font-weight: 700; padding-left: 2mm } .fi u.n { min-width: 18mm; color: #1f2328 }
    .ped { background: #FDEFE2 } .ped h3 { color: #B05200; font-size: 19pt; line-height: 1.15 } .ped h3 span { display: block; font-size: 11pt; font-weight: 400; color: #59636e } .onde { font-size: 16pt; margin: 0 0 3mm }
    .env { border: 2px solid #B05200; border-radius: 8px; background: white; padding: 2mm 4mm; font-size: 13.5pt; line-height: 1.35 } .nada { font-size: 12pt; color: #59636e; margin: 0 }"""
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{html}')
    sem_estouro(pag, 'section, .ped, .card, .pes div, .fi, .env')
    ATV.mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_da_Secretaria_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'kit_da_secretaria.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123})
    pag.screenshot(path=str(c.DOC / 'img' / 'kit_cartoes.png'), full_page=True, clip={'x': 0, 'y': 2246, 'width': 794, 'height': 1123})
    pag.close()
    print('kit da secretaria: 3 páginas')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    if 'figuras' in quais:
        for f in (seis_metodos, pedaco_ou_tudo, onde_vai_o_dado, entrada_saida, tres_clientes, duas_vezes):
            f()
        f13.mapa_sa3(14)
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit(nav)
            nav.close()
