# -*- coding: utf-8 -*-
"""Figuras da Aula 12 de Back-End: as seis aulas da SA2, o que muda quando chega um tipo novo, a prova em quatro partes, os seis sinais do
diagrama (com o «usa»), os dois minutos da apresentação, o caminho da recuperação e o semestre em doze aulas. Em PDF, os cartões da prova.

Uso: python figuras_be_a012.py
"""
from playwright.sync_api import sync_playwright

import codigo_be_a012 as c
import figuras_be_a009 as f9
import figuras_be_a010 as f10
import figuras_be_a011 as f11
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, cadeado, sinal
from figuras_be_a006 import sem_estouro
from figuras_be_a007 import losango, seta_reta
from figuras_be_a008 import triangulo
from figuras_be_a010 import seta

IMG = c.AULA / 'img'
tela = f9.tela
f11.c = c
salvar, caixa, folha = f11.salvar, f11.caixa, f11.folha


def mapa():
    f10.IMG, f10.c = IMG, c
    f10.mapa(12)


def chegou_um_tipo_novo():
    """À esquerda, o programa cheio de if; à direita, uma classe para cada tipo. Chega o ninja."""
    im, d = tela(1800, 900)
    for x, cor, claro, tit in ((20, VERMELHO, VERM_CLARO, 'Com a fila de if'), (930, VERDE, VERDE_CLARO, 'Cada classe com a sua resposta')):
        d.rounded_rectangle((x, 90, x + 850, 800), 24, fill=claro, outline=cor, width=6)
        d.text((x + 425, 44), tit, font=F(46), fill=cor, anchor='mm')
    folha(d, 70, 130, 750, 600, ('Atacar(): if, else if, else', '', 'Defender(): if, else if, else', '', 'o próximo método...', '', 'Esqueceu um? Ninguém avisa.'), None, MONO(36), 84)
    for k in (0, 2, 4):
        d.ellipse((730, 130 + 46 + k * 84 - 26, 782, 130 + 46 + k * 84 + 26), fill=LARANJA)
        d.text((756, 130 + 46 + k * 84), '!', font=F(38), fill='white', anchor='mm')
    d.text((445, 766), 'Personagem.cs: abre e muda tudo', font=F(36), fill=ESCURO, anchor='mm')
    novo = (('Ninja.cs', 'novo', LARANJA, LAR_CLARO), ('Program.cs', '2 linhas', LARANJA, LAR_CLARO))
    for i, (n, s, cor, fundo) in enumerate(novo):
        caixa(d, 980 + i * 380, 130, 370, 200, ((n, MONO(42), ESCURO), (s, F(36), cor)), cor, fundo)
    for i, n in enumerate(('Personagem.cs', 'Guerreiro.cs', 'Mago.cs', 'Arqueiro.cs')):
        x, y = 980 + (i % 2) * 380, 380 + (i // 2) * 180
        d.rounded_rectangle((x, y, x + 370, y + 140), 18, fill='white', outline='#B6BCC4', width=5)
        cadeado(d, x + 48, y + 74, 56, CINZA)
        d.text((x + 220, y + 70), n, font=MONO(31), fill=CINZA, anchor='mm')
    d.text((1355, 766), 'O que já funcionava continua fechado', font=F(36), fill=ESCURO, anchor='mm')
    d.text((900, 858), 'Chegou o ninja: quantos arquivos você abre?', font=F(46), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'chegou_um_tipo_novo.png')


def prova_em_partes():
    im, d = tela(1800, 640)
    partes = (('A', 'O equipamento', '20 min', 'Digita: Pessoa 2', 'a classe nova', 'e dois objetos', AZUL, CLARO), ('B', 'A ordem 111', '13 min', 'Digita: Pessoa 1', 'o arquivo', 'e os testes', AZUL, CLARO),
              ('C', 'O diagrama', '14 min', 'Desenha: Pessoa 2', 'a versão 5', 'e a imagem', AZUL, CLARO), ('D', 'A explicação', '8 min', 'Cada um a sua', 'por escrito,', 'sem conversar', LARANJA, LAR_CLARO))
    for i, (l, t, m, q, a, b, cor, fundo) in enumerate(partes):
        x = 20 + i * 447
        d.rounded_rectangle((x, 60, x + 415, 560), 24, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 157, 10, x + 257, 110), fill=cor)
        d.text((x + 207, 60), l, font=F(58), fill='white', anchor='mm')
        d.text((x + 207, 170), t, font=F(46), fill=cor, anchor='mm')
        d.text((x + 207, 240), m, font=F(42), fill=ESCURO, anchor='mm')
        d.line((x + 40, 290, x + 375, 290), fill=cor, width=4)
        d.text((x + 207, 344), q, font=F(37), fill=ESCURO, anchor='mm')
        d.text((x + 207, 430), a, font=F(36, False), fill=ESCURO, anchor='mm')
        d.text((x + 207, 480), b, font=F(36, False), fill=ESCURO, anchor='mm')
        if i < 3:
            seta(d, x + 418, 310, x + 446, 310, CINZA, 8, 22)
    d.text((900, 604), 'As duas pessoas pensam o tempo todo. A que não digita lê o cartão e confere.', font=F(38), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'prova_em_partes.png')


def seis_sinais():
    im, d = tela(1800, 960)
    itens = (('Herança', 'O torno é um equipamento', 'tri', LARANJA, LAR_CLARO), ('Contrato', 'O quadro cumpre o contrato da inspeção', 'tracejado', VERDE, VERDE_CLARO), ('Associação', 'A ordem guarda um equipamento', 'seta', AZUL, CLARO),
             ('Agregação', 'A equipe guarda técnicos que já existiam', 'vazio', AZUL, CLARO), ('Composição', 'A ordem cria e guarda os seus serviços', 'cheio', AZUL, CLARO), ('Uso (novo, só para ler)', 'O arquivo usa a ficha da ordem', 'usa', CINZA, '#F3F6FA'))
    for i, (nome, frase, tipo, cor, fundo) in enumerate(itens):
        y = 12 + i * 158
        d.rounded_rectangle((20, y, 1780, y + 144), 20, fill=fundo, outline=cor, width=6)
        yc = y + 72
        if tipo == 'tri':
            triangulo(d, 70, yc, 340, yc, 52, 8)
        elif tipo == 'tracejado':
            f9.assina(d, 70, yc, 340, yc, 52, 8)
        elif tipo == 'usa':
            f9.tracejada(d, ((70, yc + 14), (322, yc + 14)), 8)
            for s in (-1, 1):
                d.line((338, yc + 14, 304, yc + 14 + 20 * s), fill=ESCURO, width=8)
            d.text((195, yc - 26), '«usa»', font=F(34), fill=ESCURO, anchor='mm')
        else:
            x = 70 if tipo == 'seta' else losango(d, 70, yc, tipo == 'cheio', 86, 44)
            seta_reta(d, x, yc, 340, yc, larg=8, ponta=34)
        d.text((410, yc), nome, font=F(44), fill=cor, anchor='lm')
        d.text((950, yc), frase, font=F(38, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'seis_sinais.png')


def dois_minutos():
    im, d = tela(1800, 660)
    itens = (('Mostre', '40 segundos', ('O programa aberto: o', 'equipamento novo no', 'cadastro e na inspeção.'), AZUL, CLARO), ('Prove', '40 segundos', ('Que arquivo é novo, qual', 'mudou e quais ficaram', 'como estavam.'), VERDE, VERDE_CLARO),
             ('Conte', '40 segundos', ('Uma hora em que vocês', 'discordaram e como', 'resolveram.'), LARANJA, LAR_CLARO))
    for i, (t, m, linhas, cor, fundo) in enumerate(itens):
        x = 20 + i * 600
        d.rounded_rectangle((x, 30, x + 560, 540), 26, fill=fundo, outline=cor, width=7)
        d.ellipse((x + 40, 70, x + 140, 170), fill=cor)
        d.text((x + 90, 120), str(i + 1), font=F(58), fill='white', anchor='mm')
        d.text((x + 170, 96), t, font=F(56), fill=cor, anchor='lm')
        d.text((x + 170, 150), m, font=F(36, False), fill=CINZA, anchor='lm')
        for k, l in enumerate(linhas):
            d.text((x + 44, 266 + k * 70), l, font=F(41, False), fill=ESCURO, anchor='lm')
        if i < 2:
            seta(d, x + 564, 285, x + 598, 285, CINZA, 8, 24)
    d.text((900, 606), 'As duas pessoas falam. Quem ouve anota uma coisa boa de três duplas.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'dois_minutos.png')


def caminho_da_recuperacao():
    im, d = tela(1800, 560)
    itens = (('Ache', 'o critério aberto,\nno seu roteiro', AZUL, CLARO), ('Releia', 'só a parte que\no roteiro indica', AZUL, CLARO), ('Refaça', 'em outro tema:\na loja ou o clube', AZUL, CLARO), ('Explique', 'o que mudou,\nem um minuto', VERDE, VERDE_CLARO))
    for i, (t, s, cor, fundo) in enumerate(itens):
        x = 20 + i * 450
        d.rounded_rectangle((x, 60, x + 400, 420), 24, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 150, 10, x + 250, 110), fill=cor)
        d.text((x + 200, 60), str(i + 1), font=F(56), fill='white', anchor='mm')
        d.text((x + 200, 180), t, font=F(52), fill=cor, anchor='mm')
        d.multiline_text((x + 200, 300), s, font=F(38, False), fill=ESCURO, anchor='mm', align='center', spacing=16)
        if i < 3:
            seta(d, x + 404, 240, x + 446, 240, CINZA, 8, 24)
    d.text((900, 494), 'Um critério de cada vez. Primeiro os da SA1, que são a base dos outros.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'caminho_da_recuperacao.png')


def semestre():
    im, d = tela(1900, 900)
    d.text((30, 50), 'O semestre em doze aulas', font=F(54), fill=ESCURO, anchor='lm')
    linhas = (('SA1', 'Cadastro da oficina', (('Classe', 'e objeto'), ('Método', 'e construtor'), ('Proteger', 'e recusar'), ('Lista', 'de valores'), ('Diagrama', 'de classes'), ('Entrega', 'e código limpo')), AZUL, CLARO),
              ('SA2', 'Uma oficina, muitos equipamentos', (('Listas', 'e ligações'), ('Herança', 'é um'), ('Polimorfismo', 'e contrato'), ('Perguntas', 'à lista'), ('Arquivo', 'JSON'), ('Entrega', 'e surpresa')), VERDE, VERDE_CLARO))
    for r, (sa, tit, aulas, cor, fundo) in enumerate(linhas):
        y = 120 + r * 340
        d.rounded_rectangle((30, y, 1870, y + 300), 24, fill=fundo, outline=cor, width=6)
        d.text((60, y + 44), f'{sa} · {tit}', font=F(40), fill=cor, anchor='lm')
        for i, (a, b) in enumerate(aulas):
            x = 60 + i * 299
            ult = r == 1 and i == 5
            k = LARANJA if ult else cor
            d.rounded_rectangle((x, y + 84, x + 283, y + 274), 18, fill='white', outline=k, width=5)
            d.ellipse((x + 113, y + 96, x + 169, y + 152), fill=k)
            d.text((x + 141, y + 124), str(r * 6 + i + 1), font=F(32), fill='white', anchor='mm')
            d.text((x + 141, y + 190), a, font=F(37), fill=k, anchor='mm')
            d.text((x + 141, y + 238), b, font=F(31, False), fill=ESCURO, anchor='mm')
    d.text((950, 850), 'Próximo semestre: a oficina sai da tela preta e responde pela internet.', font=F(42), fill=LARANJA, anchor='mm')
    salvar(im, IMG / 'semestre.png')


# ---------------------------------------------------------------- os cartões da prova (AT02), dois por folha A4
CARTAO = {
    'X': dict(nome='Ponte rolante', oque='Leva peças pesadas, penduradas num cabo, de um lado ao outro da oficina.', mede='a carga, em kg', faixa='A balança mede de 0 a 10000 kg. O limite de cada ponte vai de 1 a 10000 kg.', un='kg', lim='Limite de carga', hoje='Carga de hoje', ex='700 kg (até 1000)'),
    'Y': dict(nome='Serra de fita', oque='Corta barras de aço com uma lâmina que gira sem parar, como uma fita.', mede='a velocidade da lâmina, em m/min', faixa='O medidor mede de 0 a 120 m/min. O limite de cada serra vai de 1 a 120 m/min.', un='m/min', lim='Limite de velocidade', hoje='Velocidade de hoje', ex='30 m/min (até 40)'),
}


def cartoes(nav):
    sec = ''
    for t, k in CARTAO.items():
        s = c.SURPRESA[t]
        linhas = ''.join(f'<tr><td><b>{s["prefixo"]}-{n}</b></td><td>{ano}</td><td>{lim} {k["un"]}</td><td>{hoje} {k["un"]}</td></tr>' for n, lim, ano, hoje in s['maquinas'])
        serv = ' e '.join(f'“{d}”, {m}&nbsp;min' for d, m in s['servicos'])
        sec += f'''<section><header><strong>{t}</strong><span>Cartão da prova · SA2 · O equipamento surpresa</span></header>
        <div class="topo"><div class="placa"><small>CHEGOU NA OFICINA</small><big>{k['nome']}</big><p>{k['oque']}</p></div>
        <div><h2>Parte A — O equipamento</h2><ul><li>O programa registra {k['mede']}.</li><li>{k['faixa']} Fora disso, o programa recusa.</li>
        <li>Na inspeção: medida <b>acima</b> do limite, <code>ACIMA DO LIMITE</code>. <b>Igual</b> ao limite ainda é <code>Dentro do limite</code>. Depois, a medida: <code>{k['ex']}</code>.</li></ul></div></div>
        <table><tr><th>Nome</th><th>Ano</th><th>{k['lim']}</th><th>{k['hoje']}</th></tr>{linhas}</table>
        <h2>Parte B — A ordem 111</h2><p class="ordem"><b>Ordem 111</b>, da <b>{s['prefixo']}-02</b>, com {s['tecnico']}, em andamento. Serviços: {serv}.</p>
        <footer>Empresa, pessoas, limites e medidas fictícios. Não use estes números numa máquina de verdade.</footer></section>'''
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 portrait; margin: 0 }
    section { width: 210mm; height: 148mm; padding: 7mm 11mm 5mm; overflow: hidden; border-bottom: 1px dashed #8c959f } header { display: flex; align-items: center; gap: 12px; font-size: 13pt; color: #59636e }
    header strong { background: #E8771E; color: white; font-size: 22pt; border-radius: 9px; padding: 0 15px } h2 { font-size: 13.5pt; color: #0B4F9C; margin: 10px 0 5px }
    .topo { display: grid; grid-template-columns: 58mm 1fr; gap: 7mm; margin-top: 6px } .placa { border: 3px solid #1f2328; border-radius: 10px; text-align: center; background: #EDEFF2; padding: 9px 8px; align-self: center }
    .placa small { font-weight: 700; letter-spacing: .5px } .placa big { display: block; font-size: 21pt; font-weight: 800; margin: 2px 0; line-height: 1.1 } .placa p { margin: 6px 1px 1px; font-size: 11.5pt; line-height: 1.3 }
    ul { margin: 0; padding-left: 20px; font-size: 12pt; line-height: 1.38 } li { margin-bottom: 3px } table { width: 100%; border-collapse: collapse; font-size: 12pt } table { margin-top: 10px } th, td { border: 1px solid #8c959f; padding: 4px 9px; text-align: left }
    th { background: #E6EEF8 } code { font-family: Consolas, monospace; font-size: 11.5pt; white-space: nowrap } .ordem { font-size: 12.5pt; line-height: 1.4; margin: 0; background: #FDEFE2; border-radius: 8px; padding: 6px 10px } footer { margin-top: 8px; font-size: 10pt; color: #59636e }"""
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{sec}')
    sem_estouro(pag, 'section')
    pag.pdf(path=str(c.AVAL / 'Cartoes_da_Prova_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'cartoes_da_prova.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1120})
    pag.close()
    print('cartões da prova: X e Y')


if __name__ == '__main__':
    for f in (mapa, chegou_um_tipo_novo, prova_em_partes, seis_sinais, dois_minutos, caminho_da_recuperacao, semestre):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartoes(nav)
        nav.close()
