# -*- coding: utf-8 -*-
"""Figuras da Aula 21 de Back-End: a tela do personagem; do formulário à ficha; o caderno do balcão; o Inscrever e a NovoJogador por partes; os
dois caminhos; a resposta 201; os códigos de hoje; o revezamento da dupla. Em PDF: o kit do balcão (AT02), com os cartões, a folha de
conferência e o caderno.

Uso: python figuras_be_a021.py [figuras] [pdf]
"""
import html
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a021 as c
import figuras_be_a011 as f11
import figuras_be_a013 as f13
import figuras_be_a019 as f19
import figuras_be_a020 as f20
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO
from figuras_be_a006 import sem_estouro

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
tela, salvar, seta, caixa, meio = f19.tela, f19.salvar, f19.seta, f19.caixa, f19.meio
VERMELHO, VERM_CLARO, NEUTRO, GENTE = f19.VERMELHO, f19.VERM_CLARO, f20.NEUTRO, f20.GENTE


def personagem():
    """A tela do jogo, sem dizer quem preenche cada campo: é a pergunta da AT01."""
    im, d = tela(1900, 860)
    d.rounded_rectangle((10, 10, 1890, 850), 30, fill=NEUTRO, outline=ESCURO, width=6)
    meio(d, 950, 78, 'Reino de Aço: o seu personagem', 62)
    d.rounded_rectangle((60, 150, 560, 800), 26, fill=CLARO, outline=AZUL, width=6)
    d.ellipse((210, 210, 410, 410), fill=AZUL)                 # a cabeça, o elmo e o corpo
    d.pieslice((190, 190, 430, 430), 180, 360, fill=ESCURO)
    d.rectangle((190, 300, 430, 330), fill=ESCURO)
    d.pieslice((120, 440, 500, 860), 180, 360, fill=AZUL)
    d.polygon([(310, 480), (400, 520), (385, 620), (310, 670), (235, 620), (220, 520)], fill='white', outline=ESCURO, width=6)
    meio(d, 310, 575, 'L', 84, AZUL)
    meio(d, 310, 740, 'Luna', 60, AZUL)
    itens = (('Nome', 'Luna'), ('Classe', 'Arqueira'), ('Número do personagem', '48213'), ('Nível', '1'), ('Moedas', '100'), ('Criado em', '30/08/2027'))
    for i, (a, b) in enumerate(itens):
        x, y = 620 + (i % 2) * 620, 160 + (i // 2) * 216
        d.rounded_rectangle((x, y, x + 590, y + 186), 20, fill='white', outline=CINZA, width=5)
        d.text((x + 30, y + 52), a, font=F(42, False), fill=ESCURO, anchor='lm')
        d.text((x + 30, y + 126), b, font=F(68), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'personagem.png')


def formulario_e_ficha():
    im, d = tela(1900, 900)
    meio(d, 330, 60, 'O que a pessoa manda', 52, AZUL)
    meio(d, 1530, 60, 'O que a API guarda', 52, VERDE)
    caixa(d, 20, 110, 620, 580, AZUL, CLARO, 26)
    meio(d, 330, 170, 'NovoJogador', 56, AZUL)
    for i, (a, b) in enumerate((('nome', 'Nina'), ('time', 'Roxo'), ('posicao', 'Ala'))):
        y = 226 + i * 146
        d.rounded_rectangle((56, y, 604, y + 124), 16, fill='white', outline=AZUL, width=4)
        d.text((84, y + 62), a, font=MONO(44), fill=ESCURO, anchor='lm')
        d.text((576, y + 62), b, font=F(54), fill=AZUL, anchor='rm')
    caixa(d, 1180, 110, 700, 580, VERDE, VERDE_CLARO, 26)
    meio(d, 1530, 170, 'Jogador', 56, VERDE)
    for i, (a, b, da) in enumerate((('id', '7', 1), ('nome', 'Nina', 0), ('time', 'Roxo', 0), ('posicao', 'Ala', 0), ('gols', '0', 1))):
        y = 220 + i * 92
        d.rounded_rectangle((1216, y, 1844, y + 80), 14, fill=LAR_CLARO if da else 'white', outline=LARANJA if da else AZUL, width=5 if da else 4)
        d.text((1244, y + 40), a, font=MONO(40), fill=ESCURO, anchor='lm')
        d.text((1816, y + 40), b, font=F(48), fill=LARANJA if da else AZUL, anchor='rm')
    d.rounded_rectangle((740, 250, 1080, 550), 26, fill=LARANJA)
    meio(d, 910, 325, 'A API', 62, 'white')
    meio(d, 910, 445, 'dá o número\ne põe\n0 gols', 42, 'white', False)
    seta(d, (648, 400), (730, 400), ESCURO, 14)
    seta(d, (1088, 400), (1170, 400), ESCURO, 14)
    meio(d, 950, 780, 'Peça só o que a pessoa sabe. O resto é com a API.', 62)
    meio(d, 950, 850, 'Id e gols não estão no formulário: ninguém consegue mandar.', 44, ESCURO, False)
    salvar(im, IMG / 'formulario_e_ficha.png')


def dois_cadernos():
    im, d = tela(1900, 1010)
    lados = (('Sem static', 'Cada atendente traz o próprio caderno.', (('POST  Nina', '7  Nina', 'vai embora com ele'), ('POST  Otto', '7  Otto', 'vai embora com ele'), ('GET  todos', 'só os 6 do começo', 'onde estão Nina e Otto?')), VERMELHO, VERM_CLARO),
             ('Com static', 'O caderno é um só e fica no balcão.', (('POST  Nina', '7  Nina', 'escreve e deixa ali'), ('POST  Otto', '8  Otto', 'escreve e deixa ali'), ('GET  todos', 'os 8 jogadores', 'estão todos aqui')), VERDE, VERDE_CLARO))
    for i, (t, s, pedidos, cor, claro) in enumerate(lados):
        x = 20 + i * 950
        caixa(d, x, 20, 910, 870, cor, claro, 28)
        d.text((x + 455, 92), t, font=F(76), fill=cor, anchor='mm')
        meio(d, x + 455, 166, s, 42, ESCURO, False)
        for j, (ped, cad, diz) in enumerate(pedidos):
            y = 216 + j * 222
            d.text((x + 36, y + 40), ped, font=MONO(42), fill=ESCURO, anchor='lm')
            d.ellipse((x + 66, y + 74, x + 124, y + 132), fill=ESCURO)                          # o atendente
            d.pieslice((x + 40, y + 136, x + 150, y + 250), 180, 360, fill=ESCURO)
            d.text((x + 180, y + 140), ('1º', '2º', '3º')[j] + ' atendente', font=F(34, False), fill=ESCURO, anchor='lm')
            if i == 0:
                d.rounded_rectangle((x + 440, y + 14, x + 880, y + 194), 14, fill='white', outline=cor, width=5)
                d.rectangle((x + 440, y + 34, x + 462, y + 174), fill=cor)
                meio(d, x + 672, y + 72, cad, 46 if j < 2 else 40, cor)
                meio(d, x + 672, y + 140, diz, 32, ESCURO, False)
            else:
                seta(d, (x + 400, y + 100), (x + 470, y + 100), ESCURO, 10)
                meio(d, x + 690, y + 76, cad, 46, cor)
                meio(d, x + 690, y + 134, diz, 32, ESCURO, False)
        if i:
            d.rounded_rectangle((x + 484, 226, x + 886, 850), 18, outline=cor, width=8)
            d.rectangle((x + 484, 256, x + 508, 820), fill=cor)
    meio(d, 950, 950, 'A cada pedido, a API cria um controller novo. O static deixa a lista fora dele.', 48)
    salvar(im, IMG / 'dois_cadernos.png')


def inscrever_por_partes():
    f20.por_partes('inscrever_por_partes.png', (('[HttpPost]', 0, 1), ('public ActionResult<Jogador> Inscrever(NovoJogador novo)', 0, 2), ('{', 0, 0), ('Jogador jogador = new Jogador(proximoId,', 1, 3), ('novo.Nome, novo.Time, novo.Posicao, 0);', 2, 0), ('jogadores.Add(jogador);', 1, 4), ('proximoId++;', 1, 5),
                                                ('return Created($"/api/jogadores/{jogador.Id}", jogador);', 1, 6), ('}', 0, 0)),
                   {1: ('Este método cria', 'POST /api/jogadores', LARANJA), 2: ('O corpo vira o formulário', 'o .NET lê o JSON e enche o novo', AZUL), 3: ('Nasce o jogador', 'o número e os gols são da API', AZUL), 4: ('Guarda na lista', 'esqueceu? Dá 201 e não guarda', AZUL), 5: ('A senha anda', 'o próximo será o 8', AZUL),
                    6: ('201: criei', 'o endereço dele e o jogador', VERDE)}, 1240, 104)


def regra_por_partes():
    im, d = tela(1900, 900)
    caixa(d, 20, 20, 1860, 270, ESCURO, 'white', 20, 5)
    x = 60
    for t, cor in (('[', ESCURO), ('Required', LARANJA), ('(ErrorMessage = ', ESCURO), ('"Escreva o nome do jogador."', AZUL), (')]', ESCURO)):
        d.text((x, 104), t, font=MONO(54), fill=cor, anchor='lm')
        x += d.textlength(t, font=MONO(54))
    d.text((60, 206), 'public string Nome { get; set; } = "";', font=MONO(54), fill=ESCURO, anchor='lm')
    itens = (('Required', 'Obrigatório', 'Sem o nome, vazio ou\nsó com espaços: não passa', LARANJA, LAR_CLARO), ('ErrorMessage', 'O aviso', 'O que a pessoa vai ler.\nDiga o que fazer', AZUL, CLARO), ('get; set;', 'Pode ler e encher', 'O .NET precisa do set para\npôr o que veio no corpo', VERDE, VERDE_CLARO))
    for i, (cod, t, s, cor, claro) in enumerate(itens):
        x = 20 + i * 635
        caixa(d, x, 330, 590, 330, cor, claro, 26)
        d.text((x + 295, 390), cod, font=MONO(50), fill=cor, anchor='mm')
        meio(d, x + 295, 474, t, 54)
        meio(d, x + 295, 576, s, 40, ESCURO, False)
    d.rounded_rectangle((20, 700, 1880, 800), 18, fill=ESCURO)
    d.text((950, 750), '400   "Nome": ["Escreva o nome do jogador."]', font=MONO(50), fill='white', anchor='mm')
    meio(d, 950, 852, 'A regra fica em cima do dado. O método nem chega a começar.', 48)
    salvar(im, IMG / 'regra_por_partes.png')


def certo_ou_errado():
    im, d = tela(1900, 900)
    d.rounded_rectangle((640, 20, 1260, 130), 18, fill='white', outline=ESCURO, width=6)
    d.text((950, 75), 'POST /api/jogadores', font=MONO(48), fill=ESCURO, anchor='mm')
    seta(d, (950, 136), (950, 186), ESCURO, 12)
    d.polygon([(950, 190), (1290, 320), (950, 450), (610, 320)], fill=LAR_CLARO, outline=LARANJA, width=7)
    meio(d, 950, 320, 'Os dados estão\ncertos?', 50)
    lados = ((-1, 'Não', '400', 'volta a mensagem', 'Nada mudou na lista', VERMELHO, VERM_CLARO), (1, 'Sim', '201', 'volta o jogador criado', 'Tem um a mais na lista', VERDE, VERDE_CLARO))
    for lado, r, cod, s, lista, cor, claro in lados:
        x = 950 + lado * 500
        seta(d, (950 + lado * 300, 350), (x, 480), ESCURO, 12)
        d.text((950 + lado * 430, 350), r, font=F(56), fill=ESCURO, anchor='mm')
        d.rounded_rectangle((x - 400, 490, x + 400, 790), 30, fill=claro, outline=cor, width=7)
        meio(d, x, 562, cod, 104, cor)
        meio(d, x, 654, s, 46, ESCURO, False)
        meio(d, x, 730, lista, 54, cor)
    meio(d, 950, 848, 'Certo: 201 e guardou. Errado: 400 e nada mudou.', 58)
    salvar(im, IMG / 'certo_ou_errado.png')


def resposta_201():
    im, d = tela(1900, 880)
    caixa(d, 20, 20, 1130, 840, ESCURO, 'white', 20, 5)
    linhas = (('201 Created', VERDE, 0), ('Location: /api/jogadores/7', LARANJA, 0), ('Content-Type: application/json', CINZA, 0), ('{', ESCURO, 0), ('"id": 7,', AZUL, 1), ('"nome": "Nina",', AZUL, 1), ('"time": "Roxo",', AZUL, 1), ('"posicao": "Ala",', AZUL, 1), ('"gols": 0', AZUL, 1), ('}', ESCURO, 0))
    ys = [90, 236, 312, 424, 486, 548, 610, 672, 734, 796]
    for (t, cor, rec), y in zip(linhas, ys):
        d.text((60 + rec * 70, y), t, font=MONO(52 if y < 400 else 46), fill=cor, anchor='lm')
    d.line((40, 372, 1130, 372), fill=CINZA, width=3)
    for (y0, y1, t, s, cor) in ((40, 146, 'O código', 'Deu certo, e nasceu uma coisa nova', VERDE), (196, 350, 'As etiquetas', 'Location: onde mora o que nasceu.\nContent-Type: o corpo está em JSON', LARANJA), (400, 820, 'O corpo', 'O jogador inteiro, já com\no número que a API deu.\nQuem pediu não sabia que\nseria o 7', AZUL)):
        d.line((1172, y0, 1172, y1), fill=cor, width=12)
        cy = (y0 + y1) / 2
        n = s.count('\n') + 1
        topo = cy - (56 + n * 46) / 2
        d.text((1204, topo + 26), t, font=F(50), fill=cor, anchor='lm')
        for k, li in enumerate(s.split('\n')):
            d.text((1204, topo + 80 + k * 46), li, font=F(37, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'resposta_201.png')


def codigos_de_hoje():
    im, d = tela(1900, 700)
    itens = (('201', 'Criei', 'O número novo e a\netiqueta Location', VERDE, VERDE_CLARO), ('400', 'Dado errado', 'Falta algo, ou o JSON\nestá quebrado', LARANJA, LAR_CLARO), ('415', 'Formato errado', 'Não veio como\napplication/json', LARANJA, LAR_CLARO), ('405', 'Aqui não', 'O endereço existe,\nmas não aceita POST', LARANJA, LAR_CLARO))
    for i, (n, t, s, cor, claro) in enumerate(itens):
        x = 20 + i * 475
        caixa(d, x, 20, 435, 480, cor, claro, 26)
        meio(d, x + 217, 126, n, 130, cor)
        meio(d, x + 217, 250, t, 46)
        meio(d, x + 217, 380, s, 38, ESCURO, False)
    for x, w, t, cor in ((20, 435, 'Guardou', VERDE), (495, 1385, 'Não guardou nada', LARANJA)):
        d.rounded_rectangle((x, 540, x + w, 660), 20, fill=cor)
        meio(d, x + w / 2, 600, t, 50, 'white')
    salvar(im, IMG / 'codigos_de_hoje.png')


def revezamento():
    im, d = tela(1900, 900)
    for i, (t, cor, claro) in enumerate((('Pessoa 1', AZUL, CLARO), ('Pessoa 2', LARANJA, LAR_CLARO))):
        y = 110 + i * 350
        d.rounded_rectangle((20, y, 1880, y + 320), 26, fill=claro, outline=cor, width=5)
        meio(d, 150, y + 160, t, 52, cor)
    for i, t in enumerate(('Parte A', 'Parte B', 'Parte C')):
        meio(d, 540 + i * 530, 54, t, 56)
    fichas = ((0, 0, 'Digita', ('pull', 'formulário e POST', 'push'), AZUL), (0, 1, 'Dita e confere', ('com a tabela', 'de rotas na mão', ''), CINZA), (1, 0, 'Dita e confere', ('com o código', 'do campeonato', ''), CINZA), (1, 1, 'Digita', ('pull', 'as regras', 'push'), LARANJA), (2, 0, 'Os pedidos', ('pull', 'o arquivo .http', 'push'), AZUL), (2, 1, 'Os papéis', ('rotas e quadro', 'pull', 'push'), LARANJA))
    for col, lin, t, itens, cor in fichas:
        x, y = 300 + col * 530, 136 + lin * 350
        d.rounded_rectangle((x, y, x + 490, y + 268), 20, fill='white', outline=cor, width=6 if cor != CINZA else 4)
        meio(d, x + 245, y + 48, t, 48, cor if cor != CINZA else ESCURO)
        for k, it in enumerate(itens):
            if it in ('pull', 'push'):
                d.text((x + 245, y + 114 + k * 56), 'git ' + it, font=MONO(42), fill=cor, anchor='mm')
            else:
                meio(d, x + 245, y + 114 + k * 56, it, 42, ESCURO, False)
    meio(d, 950, 850, 'Quem foi a Pessoa 1 na Aula 20 é a Pessoa 2 hoje.', 50)
    salvar(im, IMG / 'revezamento.png')


# ---------------------------------------------------------------- PDF
def kit_do_balcao(nav):
    css = """@page { size: A4; margin: 0 } * { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } section { width: 210mm; height: 296.5mm; overflow: hidden; break-after: page; padding: 9mm 10mm } section:last-child { break-after: auto }
    h1 { font-size: 17pt; margin: 0 0 1.5mm; color: #0B4F9C } p { font-size: 11.5pt; margin: 0 0 2.5mm } .grade { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm }
    .cartao { border: 1.5px dashed #59636e; height: 61.5mm; padding: 2mm 4mm; display: flex; flex-direction: column } .topo { display: flex; justify-content: space-between; align-items: center; font-size: 10.5pt; margin-bottom: .5mm } .topo b { width: 8mm; height: 8mm; border-radius: 50%; background: #0B4F9C; color: white; display: flex; align-items: center; justify-content: center; font-size: 13pt }
    code { font-family: Consolas, monospace; font-size: 10.5pt } pre { font-family: Consolas, monospace; font-size: 11pt; line-height: 1.08; margin: .8mm 0; padding: .6mm 2.5mm; background: #F3F6FA; flex: 1; white-space: pre-wrap } .resp { font-size: 11pt; border-top: 1.5px solid #8c959f; padding-top: 1mm }
    .passo { display: flex; gap: 4mm; align-items: center; border: 2px solid #8c959f; border-radius: 8px; padding: 2.5mm 4mm; margin-bottom: 2.2mm; font-size: 13pt; height: 19mm } .passo b.n { font-size: 20pt; color: #B05200; width: 8mm } .passo .nao { margin-left: auto; text-align: right; font-size: 12pt; color: #B42318; white-space: nowrap }
    .fim { background: #E6F4EA; border-color: #1A7F37; height: 40mm; align-items: flex-start } .fim ol { margin: 0; padding-left: 6mm } .fim li { margin-bottom: 1mm }
    table { border-collapse: collapse; width: 100%; font-size: 13pt } th, td { border: 1.5px solid #59636e; padding: 0 3mm; height: 9.5mm; text-align: left } th { background: #0B4F9C; color: white } .senha { font-size: 13pt; margin: 4mm 0 2mm } .caixinha { display: inline-block; width: 13mm; height: 11mm; border: 2px solid #B05200; vertical-align: middle; margin-right: 2mm; text-align: center; font-weight: bold; font-size: 15pt; line-height: 10mm } .mini { margin-bottom: 4mm; border: 1.5px dashed #59636e; padding: 3mm 4mm }"""
    esc = html.escape
    caixinha = '&#9633;'
    tipo_ = lambda t: t[0] if t else 'application/json'
    cartoes = ''.join(f'<div class="cartao"><div class="topo"><code>POST /api/jogadores</code><b>{n}</b></div><div style="font-size:10.5pt">Content-Type: <code>{tipo_(t)}</code></div><pre>{esc(corpo)}</pre>'
                      f'<div class="resp">Resposta: {caixinha} 201, número ____ &nbsp; {caixinha} 400 &nbsp; {caixinha} 415<br>Aviso: ______________________________</div></div>' for n, _, corpo, *t in c.BALCAO)
    linhas = ''.join(f'<tr><td>{n}</td><td>{nome}</td><td>{time}</td><td>{pos}</td><td>{g}</td></tr>' for n, nome, time, pos, g in GENTE)
    cab = '<tr><th style="width:18mm">Nº</th><th>Nome</th><th style="width:36mm">Time</th><th style="width:36mm">Posição</th><th style="width:20mm">Gols</th></tr>'
    mini = lambda q: f'<div class="mini"><p><b>Folha do {q} atendente — só na rodada 1.</b> A lista vai até o 6. A sua próxima senha é a <b>7</b>.</p><table>{cab}{"<tr>" + "<td></td>" * 5 + "</tr>"}</table><p style="margin:2mm 0 0">Atendeu? Dobre a folha, guarde no bolso e vá embora. Outra pessoa assume o balcão.</p></div>'
    passo = lambda n, t, nao: f'<div class="passo"><b class="n">{n}</b><span>{t}</span><span class="nao">Não? <b>{nao}</b></span></div>'
    conf = (passo(1, 'O <b>Content-Type</b> diz <code>application/json</code>?', '415') + passo(2, 'Dá para ler o JSON? Olhe as aspas e as vírgulas.', '400, "não entendi"') + passo(3, 'Tem <b>nome</b>? Vazio é o mesmo que não ter.', '400, "Escreva o nome do jogador."')
            + passo(4, 'Tem <b>time</b>?', '400, "Escreva o time."') + passo(5, 'Tem <b>posição</b>?', '400, "Escreva a posição."')
            + '<div class="passo fim"><span><b>Passou em tudo:</b><ol><li>Escreva na lista: a senha da vez, os três dados e <b>0</b> gols. O que veio a mais, ignore.</li><li>Aumente a senha.</li><li>Responda <b>201</b>, com o número.</li></ol></span></div>')
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><section><h1>Kit do balcão — os cartões (recorte nas linhas tracejadas)</h1><p>São oito pedidos. Quem é cliente entrega um de cada vez, na ordem.</p><div class="grade">{cartoes}</div></section>'
                    f'<section><h1>Kit do balcão — a conferência de quem atende</h1><p>Siga de cima para baixo. Deu "não" no 1 ou no 2? Pare ali e responda. Nos passos 3, 4 e 5, junte todos os avisos. Com um "não" que seja, <b>não escreva nada na lista</b>.</p>{conf}'
                    f'<h1 style="margin-top:6mm">As folhas da rodada 1 (recorte)</h1>{mini("1º")}{mini("2º")}</section>'
                    f'<section><h1>Kit do balcão — o caderno do balcão (rodada 2)</h1><p>Este caderno é um só. Ele <b>não sai do balcão</b> quando troca quem atende.</p><p class="senha">A senha da vez (risque e escreva a próxima): <span class="caixinha">7</span>' + '<span class="caixinha"></span>' * 5 + f'</p><table>{cab}{linhas}{("<tr>" + "<td></td>" * 5 + "</tr>") * 8}</table></section>')
    sem_estouro(pag, 'section, .cartao, .passo, .mini')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_do_Balcao_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_cartoes', 'kit_conferencia')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 1120.6, 'width': 794, 'height': 1120})
    pag.close()
    print('kit do balcão: 8 cartões, a conferência, as folhas da rodada 1 e o caderno')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    f13.IMG = f20.IMG = IMG
    f11.c = c                                               # salvar() mostra o caminho a partir da pasta desta aula
    IMG.mkdir(parents=True, exist_ok=True)
    if 'figuras' in quais:
        for f in (personagem, formulario_e_ficha, dois_cadernos, inscrever_por_partes, regra_por_partes, certo_ou_errado, resposta_201, codigos_de_hoje, revezamento):
            f()
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit_do_balcao(nav)
            nav.close()
