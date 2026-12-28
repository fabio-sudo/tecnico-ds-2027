# -*- coding: utf-8 -*-
"""Figuras da Aula 18 de Back-End: fato, fonte, por isso; as seis partes do parecer; mudou o caso, muda a escolha; completo ou enxuto; o painel;
entra, faz, sai; a prova em quatro passos e as seis aulas da SA3. Em PDF: o kit do parecer da chuteira (AT01), os cartões do painel (AT03) e os
cartões da prova (AT04).

Uso: python figuras_be_a018.py [figuras] [pdf]
"""
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a018 as c
import figuras_be_a011 as f11
import figuras_be_a013 as f13
import figuras_be_a017 as f17
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO
from figuras_be_a006 import sem_estouro

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
f11.c = c
f13.IMG = IMG
tela, salvar, bola = f13.tela, f13.salvar, f13.bola
seta, caixa = f17.seta, f17.caixa


def fato_fonte_por_isso():
    im, d = tela(1900, 640)
    partes = (('Fato', 'o que dá para conferir', '"Quatro pessoas\njogam juntas no\nGol de Rua."', AZUL, CLARO), ('Fonte', 'onde está escrito', '[1] Manual do\njogo, página 2', CINZA, '#F3F6FA'),
              ('Por isso', 'o que muda no nosso caso', '"O campeonato é de\nduplas, por isso cabem\nduas por partida."', LARANJA, LAR_CLARO))
    for i, (t, s, ex, cor, claro) in enumerate(partes):
        x = 20 + i * 640
        caixa(d, x, 20, 580, 480, cor, claro, 26)
        d.text((x + 290, 92), t, font=F(74), fill=cor, anchor='mm')
        d.text((x + 290, 164), s, font=F(38, False), fill=ESCURO, anchor='mm')
        d.line((x + 40, 210, x + 540, 210), fill=cor, width=5)
        d.multiline_text((x + 290, 354), ex, font=F(45, False), fill=ESCURO, anchor='mm', align='center', spacing=16)
        if i < 2:
            seta(d, (x + 586, 260), (x + 634, 260), ESCURO, 10)
    d.text((950, 572), 'Faltou um dos três? Ainda não é um argumento.', font=F(54), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'fato_fonte_por_isso.png')


def partes_do_parecer():
    im, d = tela(1900, 1080)
    caixa(d, 20, 20, 900, 1040, ESCURO, 'white', 14)
    d.text((470, 74), 'PARECER TÉCNICO', font=F(46), fill=ESCURO, anchor='mm')
    partes = (('A pergunta', 'O que precisa ser decidido', 104, 1, AZUL), ('O caso', 'Os fatos de quem vai usar', 130, 2, AZUL), ('A comparação', 'Todos pelos mesmos critérios, com a fonte', 244, 4, AZUL),
              ('A recomendação', 'Um nome e as razões: fato, fonte, por isso', 160, 3, LARANJA), ('Quando seria outro', 'O que teria de mudar no caso', 120, 1, LARANJA), ('As fontes', 'Quem fez, que página, em que dia', 120, 2, VERDE))
    y = 116
    for i, (t, s, h, n, cor) in enumerate(partes, 1):
        claro = {AZUL: CLARO, LARANJA: LAR_CLARO, VERDE: VERDE_CLARO}[cor]
        caixa(d, 50, y, 840, h, cor, claro, 12, 4)
        if i == 3:
            for r in range(5):
                for col in range(4):
                    d.rectangle((80 + col * 196, y + 22 + r * 42, 80 + col * 196 + 188, y + 22 + r * 42 + 34), fill=cor if r == 0 or col == 0 else 'white', outline='#B6BCC4', width=2)
        else:
            passo = h / (n + 1)
            for r in range(n):
                d.rounded_rectangle((84, y + passo * (r + 1) - 9, 84 + (760 if r < n - 1 or n == 1 else 520), y + passo * (r + 1) + 9), 8, fill='#B6BCC4')
        yc = y + h / 2
        d.line((890, yc, 968, yc), fill=cor, width=6)
        bola(d, 1004, yc, i, cor, 36)
        d.text((1066, yc - 28), t, font=F(50), fill=cor, anchor='lm')
        d.text((1066, yc + 30), s, font=F(36, False), fill=ESCURO, anchor='lm')
        y += h + 8
    salvar(im, IMG / 'partes_do_parecer.png')


def mudou_o_caso():
    im, d = tela(1900, 660)
    casos = (('16 duplas, numa tarde', 'Quatro jogam juntas,\nem 6 minutos', 'Gol de Rua', LARANJA, LAR_CLARO), ('8 pessoas, duas a duas', 'Duas jogam juntas,\nem 5 minutos', 'Pista Zero', AZUL, CLARO), ('Uma pessoa, nas férias', 'Uma joga sozinha,\nem 40 minutos', 'Caverna de Cristal', VERDE, VERDE_CLARO))
    for i, (caso, fato, nome, cor, claro) in enumerate(casos):
        x = 20 + i * 640
        caixa(d, x, 20, 580, 110, ESCURO, 'white')
        d.text((x + 290, 75), caso, font=F(44), fill=ESCURO, anchor='mm')
        seta(d, (x + 290, 134), (x + 290, 186), ESCURO, 10)
        caixa(d, x, 190, 580, 300, cor, claro, 26)
        d.text((x + 290, 266), nome, font=F(58), fill=cor, anchor='mm')
        d.multiline_text((x + 290, 390), fato, font=F(42, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
    d.text((950, 580), 'Os jogos são os mesmos. Mudou o caso, mudou a escolha.', font=F(56), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'mudou_o_caso.png')


def completo_ou_enxuto():
    im, d = tela(1900, 720)
    for x, t, s, cor, claro in ((20, 'Enxuto', 'A quadra aberta:\nvocê leva a rede e a bola.', AZUL, CLARO), (1270, 'Completo', 'O clube: rede, bola e juiz\njá vêm, com as regras da casa.', LARANJA, LAR_CLARO)):
        caixa(d, x, 20, 610, 270, cor, claro, 26)
        d.text((x + 305, 84), t, font=F(64), fill=cor, anchor='mm')
        d.multiline_text((x + 305, 200), s, font=F(40, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
    seta(d, (650, 155), (1250, 155), CINZA, 12)
    d.text((950, 105), 'traz mais coisa pronta', font=F(38, False), fill=ESCURO, anchor='mm')
    d.line((100, 400, 1800, 400), fill=ESCURO, width=10)
    for x, w, n, cor, claro in ((400, 640, 'ASP.NET Core e Spring Boot', AZUL, CLARO), (1140, 640, 'Django, Laravel e Rails', LARANJA, LAR_CLARO)):
        caixa(d, x, 350, w, 100, cor, claro, 50)
        d.text((x + w / 2, 400), n, font=F(42), fill=cor, anchor='mm')
    d.multiline_text((720, 530), 'Dá para começar pequeno\ne ir somando peças', font=F(38, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.multiline_text((1460, 530), 'Trazem quase tudo e um jeito\nrecomendado de fazer', font=F(38, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((950, 664), 'Nenhum lado é melhor. O caso é que decide.', font=F(52), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'completo_ou_enxuto.png')


def painel():
    im, d = tela(1900, 700)
    temas = (('Linguagem', 'A equipe\nprograma em C#'), ('Suporte', 'O sistema dura\nvários anos'), ('Windows', 'Os servidores\nsão Windows'), ('API', 'Outras telas usam\nos mesmos dados'))
    d.text((950, 48), 'Quatro mesas, quatro critérios', font=F(56), fill=ESCURO, anchor='mm')
    for i, (t, s) in enumerate(temas):
        x = 20 + i * 475
        caixa(d, x, 100, 435, 260, AZUL, CLARO, 26)
        d.text((x + 217, 166), t, font=F(56), fill=AZUL, anchor='mm')
        d.multiline_text((x + 217, 274), s, font=F(39, False), fill=ESCURO, anchor='mm', align='center', spacing=12)
    passos = (('1 minuto', 'por dupla, com a fonte'), ('Perguntas', 'para quem ainda não falou'), ('E se...?', 'mudou o caso: e agora?'), ('Resumo', 'o que a turma concluiu'))
    for i, (t, s) in enumerate(passos):
        x = 20 + i * 475
        caixa(d, x, 420, 435, 200, LARANJA, LAR_CLARO, 26)
        bola(d, x + 50, 474, i + 1, LARANJA, 32)
        d.text((x + 96, 474), t, font=F(46), fill=LARANJA, anchor='lm')
        d.text((x + 217, 562), s, font=F(35, False), fill=ESCURO, anchor='mm')
        if i < 3:
            seta(d, (x + 439, 520), (x + 471, 520), ESCURO, 9)
    d.text((950, 664), 'O docente é o moderador: dá a palavra e marca o tempo.', font=F(40, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'painel.png')


def entra_faz_sai():
    im, d = tela(1900, 700)
    partes = (('Entra', 'o que você mandou', 'POST /api/jogadores\n\n{ "nome": "Gabi",\n  "time": "Verde", ... }', 'Método, endereço e corpo', AZUL, CLARO), ('Faz', 'o que a API fez com isso', 'Conferiu o nome.\nDeu o número 7.\nGuardou na lista.', 'Procurou? Criou? Mudou? Apagou?', LARANJA, LAR_CLARO),
              ('Sai', 'o que voltou', '201 Created\n\n{ "id": 7,\n  "nome": "Gabi", ... }', 'O código e o que veio no corpo', VERDE, VERDE_CLARO))
    for i, (t, s, ex, dica, cor, claro) in enumerate(partes):
        x = 20 + i * 640
        caixa(d, x, 20, 580, 540, cor, claro, 26)
        d.text((x + 290, 88), t, font=F(74), fill=cor, anchor='mm')
        d.text((x + 290, 156), s, font=F(38, False), fill=ESCURO, anchor='mm')
        d.rounded_rectangle((x + 30, 196, x + 550, 466), 16, fill='white', outline=cor, width=4)
        d.multiline_text((x + 56, 331), ex, font=F(42, False) if i == 1 else MONO(36), fill=ESCURO, anchor='lm', spacing=14)
        d.text((x + 290, 514), dica, font=F(33, False), fill=ESCURO, anchor='mm')
        if i < 2:
            seta(d, (x + 586, 290), (x + 634, 290), ESCURO, 10)
    d.text((950, 632), 'Na API do campeonato: "Cadastre a Gabi no time Verde."', font=F(50), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'entra_faz_sai.png')


def prova_em_passos():
    im, d = tela(1900, 560)
    itens = (('Entre', 'localhost:5080,\nno navegador:\nnome e cartão', AZUL, CLARO), ('Peça', 'uma missão\npor vez, na\nsua ferramenta', LARANJA, LAR_CLARO), ('Escreva', 'entra, faz, sai:\numa linha da folha\npor missão', LARANJA, LAR_CLARO), ('Confira', 'F5 na lista:\naconteceu mesmo\no que você queria?', VERDE, VERDE_CLARO))
    for i, (t, s, cor, claro) in enumerate(itens):
        x = 20 + i * 475
        caixa(d, x, 60, 435, 380, cor, claro, 26)
        bola(d, x + 217, 60, i + 1, cor, 48)
        d.text((x + 217, 168), t, font=F(64), fill=cor, anchor='mm')
        d.multiline_text((x + 217, 310), s, font=F(41, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
        if i < 3:
            seta(d, (x + 439, 250), (x + 471, 250), ESCURO, 9)
    d.text((950, 502), 'Repita os passos 2, 3 e 4 em cada missão. São 40 minutos.', font=F(48), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'prova_em_passos.png')


# ---------------------------------------------------------------- PDF
BASE = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } table { border-collapse: collapse; width: 100% } th, td { border: 1px solid #8c959f; padding: 5px 9px; text-align: left; vertical-align: top } th { background: #E6EEF8 }
    code { font-family: Consolas, monospace } footer { font-size: 9.5pt; color: #59636e }"""


def abrir(nav, css, html, larg, alt):
    pag = nav.new_page(viewport={'width': larg, 'height': alt}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{BASE}{css}</style>{html}')
    return pag


def kit_da_chuteira(nav):
    """AT01: o catálogo de verdade (fictício) e o parecer com três defeitos."""
    css = """@page { size: A4 portrait; margin: 0 } section { width: 210mm; height: 296.5mm; overflow: hidden; padding: 11mm 13mm; break-after: page; display: flex; flex-direction: column } section:last-child { break-after: auto }
    .capa { background: #0B4F9C; color: white; border-radius: 12px; padding: 6mm 8mm; display: flex; justify-content: space-between; align-items: center } .capa big { font-size: 27pt; font-weight: 800 } .capa span { font-size: 12pt }
    .pg { border: 2px solid #59636e; border-radius: 10px; padding: 5mm 7mm 4mm; margin-top: 6mm } .pg h2 { margin: 0 0 3mm; font-size: 17pt; color: #0B4F9C } .pg p { margin: 2mm 0 0; font-size: 11pt; color: #59636e; text-align: right } .pg table { font-size: 13pt }
    .par { border: 2px solid #1f2328; padding: 6mm 9mm; flex: 1; font-size: 12.3pt; line-height: 1.42 } .par h1 { font-size: 18pt; margin: 0 0 1mm; text-align: center } .par h2 { font-size: 13pt; color: #0B4F9C; margin: 4mm 0 1mm } .par p, .par ol { margin: 0 } .par ol { padding-left: 7mm } .par li { margin-bottom: 1.4mm }
    .ord { margin: 0 0 4mm; font-size: 12.5pt } footer { margin-top: 4mm }"""
    cat = '''<section><div class="capa"><big>Passe Certo 2027</big><span>Catálogo de chuteiras</span></div>
      <div class="pg"><h2>Onde usar</h2><table><tr><th>Modelo</th><th>Solado</th><th>Feita para</th></tr><tr><td><b>Campo Pro</b></td><td>Travas altas</td><td>Grama natural</td></tr><tr><td><b>Society Flex</b></td><td>Travas baixas, muitas</td><td>Grama sintética</td></tr><tr><td><b>Quadra Max</b></td><td>Borracha lisa, sem travas</td><td>Quadra de piso liso</td></tr></table><p>página 4</p></div>
      <div class="pg"><h2>Preços, por par</h2><table><tr><th>Modelo</th><th>Preço</th></tr><tr><td><b>Campo Pro</b></td><td>R$ 210</td></tr><tr><td><b>Society Flex</b></td><td>R$ 160</td></tr><tr><td><b>Quadra Max</b></td><td>R$ 170</td></tr></table><p>página 7</p></div>
      <div class="pg"><h2>Garantia</h2><table><tr><th>Modelo</th><th>Prazo</th></tr><tr><td><b>Campo Pro</b></td><td>3 meses</td></tr><tr><td><b>Society Flex</b></td><td>6 meses</td></tr><tr><td><b>Quadra Max</b></td><td>6 meses</td></tr></table><p>página 9</p></div>
      <footer style="margin-top:auto">AT01 · Marca, modelos, preços e prazos <b>fictícios</b>, feitos para a aula. Escola SENAI · Programação Back-End · Aula 18</footer></section>'''
    par = '''<section><p class="ord"><b>AT01.</b> Este parecer tem <b>três defeitos</b>. Confira cada número no catálogo e cada razão com a frase: <b>fato, fonte, por isso</b>.</p>
      <div class="par"><h1>Parecer: a chuteira do time de futsal</h1>
      <h2>1. A pergunta</h2><p>Entre três modelos, qual chuteira o time de futsal da escola deve comprar?</p>
      <h2>2. O caso</h2><p>O time treina três vezes por semana, numa quadra coberta de piso liso. Pode gastar até R$ 180 por par. A chuteira precisa durar o ano todo.</p>
      <h2>3. A comparação</h2><table><tr><th>Critério</th><th>Campo Pro</th><th>Society Flex</th><th>Quadra Max</th></tr><tr><td><b>Onde usar</b> [1]</td><td>Grama natural</td><td>Grama sintética</td><td>Quadra de piso liso</td></tr><tr><td><b>Preço</b> [2]</td><td>R$ 210</td><td>R$ 160</td><td>R$ 150</td></tr><tr><td><b>Garantia</b> [3]</td><td>3 meses</td><td>6 meses</td><td>6 meses</td></tr></table>
      <h2>4. A recomendação</h2><p>Recomendamos a <b>Quadra Max</b>. As nossas razões:</p><ol><li>Ela é feita para quadra de piso liso [1]. O time só treina em quadra, por isso o solado combina com o piso.</li><li>É a melhor chuteira que existe. Todo mundo está usando.</li><li>Ela tem garantia de 6 meses [3].</li></ol>
      <h2>5. Quando seria outra</h2><p>Se o time treinasse em grama sintética, a escolha seria a Society Flex, que é feita para esse piso [1].</p>
      <h2>6. As fontes</h2><p>[1] Passe Certo. <i>Catálogo de chuteiras 2027</i>, p. 4.<br>[2] Passe Certo. <i>Catálogo de chuteiras 2027</i>, p. 7.<br>[3] Passe Certo. <i>Catálogo de chuteiras 2027</i>, p. 9.</p></div>
      <footer>Tudo aqui é <b>fictício</b>. Os defeitos foram postos de propósito.</footer></section>'''
    pag = abrir(nav, css, cat + par, 794, 1123)
    sem_estouro(pag, 'section, .par')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_do_Parecer_da_Chuteira_AT01.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_catalogo', 'kit_parecer')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 1120.6, 'width': 794, 'height': 1120})
    pag.close()
    print('kit da chuteira: 2 páginas')


TEMAS = (('Linguagem e equipe', 'Quem vai cuidar do sistema já sabe usar?', 'A equipe da Horizonte programa em C#.'), ('Suporte', 'Até quando quem faz o framework corrige os defeitos?', 'O sistema precisa durar vários anos.'),
         ('Windows', 'Funciona nos servidores que a empresa tem?', 'Os servidores da Horizonte são Windows.'), ('API em JSON', 'Outras telas conseguem usar os mesmos dados?', 'O Front-End e a sala do supervisor vão consumir os dados.'))
E_SE = (('a equipe da Horizonte programasse em Python?', 'Linguagem'), ('os servidores fossem Linux, e não Windows?', 'Windows'), ('o sistema fosse usado só por seis meses?', 'Suporte'), ('a empresa já tivesse outro sistema web, em Java?', 'Linguagem'),
        ('ninguém mais fosse usar os dados, só uma tela?', 'API em JSON'), ('fosse só uma página, com o telefone e o endereço da oficina?', 'todos'))


def cartoes_do_painel(nav):
    css = """@page { size: A4 landscape; margin: 0 } section { width: 297mm; height: 209.5mm; overflow: hidden; break-after: page; display: grid } section:last-child { break-after: auto } .q { grid-template: 1fr 1fr / 1fr 1fr } .s { grid-template: repeat(2, 1fr) / repeat(3, 1fr) } .ct { border: 1px dashed #8c959f; padding: 6mm }
    .in { height: 100%; border: 5px solid #0B4F9C; border-radius: 14px; padding: 5mm 7mm; display: flex; flex-direction: column } .in h2 { margin: 0 0 2mm; font-size: 26pt; color: #0B4F9C } .in p { margin: 0 0 2.5mm; font-size: 14.5pt; line-height: 1.3 } .in ul { margin: 0; padding-left: 6mm; font-size: 14pt; line-height: 1.4 } .in small { margin-top: auto; font-size: 11pt; color: #59636e }
    .s .in { border-color: #E8771E; justify-content: center } .s .in h2 { color: #B05200; font-size: 34pt } .s .in p { font-size: 21pt; font-weight: 600 } .s .in small { margin-top: 5mm }"""
    f1 = '<section class="q">' + ''.join(f'<div class="ct"><div class="in"><h2>{i}. {t}</h2><p>{p}</p><p>O fato do caso: <b>{f}</b></p><ul><li>1 minuto por dupla, e as <b>duas pessoas</b> falam.</li><li>Uma diz o <b>fato</b> e a <b>fonte</b>. A outra diz o <b>por isso</b>.</li><li>Depois, digam o nome que recomendam.</li></ul><small>Painel temático · AT03 · Aula 18</small></div></div>' for i, (t, p, f) in enumerate(TEMAS, 1)) + '</section>'
    f2 = '<section class="s">' + ''.join(f'<div class="ct"><div class="in"><h2>E se...</h2><p>...{p}</p><small>Tema: {t}</small></div></div>' for p, t in E_SE) + '</section>'
    pag = abrir(nav, css, f1 + f2, 1123, 794)
    sem_estouro(pag, 'section, .ct, .in')
    pag.pdf(path=str(c.DOC / 'Cartoes_do_Painel_AT03.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('painel_temas', 'painel_e_se')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 791.8, 'width': 1123, 'height': 791})
    pag.close()
    print('cartões do painel: 4 temas e 6 "E se..."')


EQUIPE = {'Futsal': 'futsal', 'Xadrez': 'xadrez', 'Handebol': 'handebol', 'Basquete': 'basquete'}


def missoes(k):
    x = c.CARTOES[k]
    n, e, a, q = x['novo']
    nomes = {m[0]: m[1] for m in c.MATERIAIS}
    return (f'A equipe de {EQUIPE[x["filtro"]]} quer ver <b>só os materiais dela</b> (esporte: {x["filtro"]}), e não a lista inteira.', f'Chegou material novo. Ponha na lista: nome <b>{n}</b>, esporte <b>{e}</b>, armário <b>{a}</b>, quantidade <b>{q}</b>.',
            f'{x["muda"][2]} Na ficha <b>{x["muda"][0]}</b> ({nomes[x["muda"][0]]}), a quantidade agora é <b>{x["muda"][1]}</b>. O resto continua igual.', f'{x["sai"][1]} Tire a ficha <b>{x["sai"][0]}</b> ({nomes[x["sai"][0]]}) da lista.',
            f'Peça a ficha <b>{x["falta"]}</b>. Ela não existe, e é de propósito: olhe o que volta.')


def cartoes_da_prova(nav):
    css = """@page { size: A4 portrait; margin: 0 } section { width: 210mm; height: 148mm; padding: 7mm 11mm 5mm; overflow: hidden; border-bottom: 1px dashed #8c959f; display: flex; flex-direction: column } header { display: flex; align-items: center; gap: 12px; font-size: 13pt; color: #59636e }
    header strong { background: #E8771E; color: white; font-size: 24pt; border-radius: 9px; padding: 0 16px } .end { background: #E6EEF8; border-radius: 9px; padding: 7px 12px; margin: 9px 0 6px; font-size: 12.5pt; line-height: 1.45 } .end code { font-size: 14pt; font-weight: 700 }
    ol { margin: 0; padding: 0; list-style: none; counter-reset: m } li { counter-increment: m; display: grid; grid-template-columns: 12mm 1fr; align-items: center; font-size: 13.4pt; line-height: 1.33; padding: 6.5px 0; border-bottom: 1px solid #d5dbe1 } li::before { content: counter(m); width: 9mm; height: 9mm; border-radius: 50%; background: #0B4F9C; color: white; font-weight: 700; display: grid; place-content: center }
    .fim { margin: 7px 0 0; font-size: 12pt; line-height: 1.4 } footer { margin-top: auto }"""
    sec = ''.join(f'''<section><header><strong>{k}</strong><span>Prova prática de HTTP · SA3 · A sala de esportes da escola{" · Recuperação" if k in "EF" else ""}</span></header>
        <div class="end">A API: <code>http://localhost:5080/api/materiais</code><br>Os campos de uma ficha: <code style="font-size:12.5pt">nome</code>, <code style="font-size:12.5pt">esporte</code>, <code style="font-size:12.5pt">armario</code> e <code style="font-size:12.5pt">quantidade</code>, sem acento.</div>
        <ol>{"".join(f"<li><span>{m}</span></li>" for m in missoes(k))}</ol><p class="fim">Em cada missão, escreva na folha: <b>o que entrou, o que a API fez e o que saiu</b>. Uma linha por missão.</p>
        <footer>Escola e materiais fictícios. Consulte o seu caderno e os seus materiais. Sem colega, sem internet e sem assistente de IA.</footer></section>''' for k in c.CARTOES)
    pag = abrir(nav, css, sec, 794, 1123)
    sem_estouro(pag, 'section')
    c.AVAL.mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(c.AVAL / 'Cartoes_da_Prova_AT04.pdf'), prefer_css_page_size=True, print_background=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'cartoes_da_prova.png'), full_page=True, clip={'x': 0, 'y': 0, 'width': 794, 'height': 1120})
    pag.close()
    print('cartões da prova: A a F')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    IMG.mkdir(parents=True, exist_ok=True)
    if 'figuras' in quais:
        for f in (fato_fonte_por_isso, partes_do_parecer, mudou_o_caso, completo_ou_enxuto, painel, entra_faz_sai, prova_em_passos):
            f()
        f13.mapa_sa3(18)
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            for f in (kit_da_chuteira, cartoes_do_painel, cartoes_da_prova):
                f(nav)
            nav.close()
