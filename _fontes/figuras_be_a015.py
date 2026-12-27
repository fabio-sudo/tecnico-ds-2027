# -*- coding: utf-8 -*-
"""Figuras da Aula 15 de Back-End: as cinco famílias de código, os erros 4xx um a um, a etiqueta e o corpo, os dois lados da etiqueta, os tipos
de mídia, a etiqueta trocada e as seis aulas da SA3. Em PDF, o kit do jogo dos códigos (AT02) e o quadro de consulta (AT06).

Uso: python figuras_be_a015.py [figuras] [pdf]
"""
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

import codigo_be_a015 as c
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
ROXO, ROXO_CLARO, CINZA_CLARO = '#6A3FA0', '#F1EBF9', '#F1F3F5'
# primeiro número, o que o servidor está dizendo, de quem é a vez, exemplos, cor
FAMILIAS = (('1', 'Continua', 'De ninguém ainda: a conversa segue', '101', CINZA, CINZA_CLARO), ('2', 'Deu certo', 'De ninguém: está pronto', '200  201  204', VERDE, VERDE_CLARO),
            ('3', 'Está em outro lugar', 'De quem pediu: vá até lá', '301', AZUL, CLARO), ('4', 'O pedido tem um problema', 'De quem pediu: mude o pedido', '400  401  404', LARANJA, LAR_CLARO),
            ('5', 'O servidor tem um problema', 'De quem cuida do servidor', '500  503', VERMELHO, VERM_CLARO))


def cinco_familias():
    im, d = tela(1900, 900)
    for x, t in ((200, 'O servidor diz'), (900, 'De quem é a vez'), (1580, 'Exemplos')):
        d.text((x, 40), t, font=F(36), fill=CINZA, anchor='lm')
    for i, (n, diz, vez, ex, cor, claro) in enumerate(FAMILIAS):
        y = 84 + i * 162
        d.rounded_rectangle((20, y, 1880, y + 144), 20, fill=claro, outline=cor, width=5)
        d.rounded_rectangle((20, y, 160, y + 144), 20, fill=cor)
        d.text((90, y + 72), n, font=F(92), fill='white', anchor='mm')
        d.text((200, y + 72), diz, font=F(44), fill=cor, anchor='lm')
        d.text((900, y + 72), vez, font=F(38, False), fill=ESCURO, anchor='lm')
        d.text((1580, y + 72), ex, font=F(38), fill=cor, anchor='lm')
    salvar(im, IMG / 'cinco_familias.png')


ERROS = (('400', 'Não entendi o pedido.', 'Falta um dado, ou veio escrito errado.', 'Corrija o corpo.'), ('401', 'Não sei quem é você.', 'O pedido veio sem crachá, ou com um desconhecido.', 'Mostre o crachá.'),
         ('403', 'Sei quem é você, e não pode.', 'O crachá é bom, mas isso é de outra pessoa.', 'Peça a quem pode.'), ('404', 'Não temos isso.', 'O endereço ou a ficha não existe.', 'Confira o endereço.'),
         ('405', 'Aqui não se faz isso.', 'O endereço existe, o método não serve para ele.', 'Troque o método.'), ('415', 'Não leio esse formato.', 'A etiqueta diz que o corpo não é JSON.', 'Troque a etiqueta.'))


def erros_do_pedido():
    im, d = tela(1900, 900)
    for i, (n, fala, por, faz) in enumerate(ERROS):
        x, y = 20 + (i % 2) * 950, 20 + (i // 2) * 293
        d.rounded_rectangle((x, y, x + 910, y + 268), 22, fill=LAR_CLARO, outline=LARANJA, width=5)
        d.text((x + 40, y + 66), n, font=F(72), fill=LARANJA, anchor='lm')
        d.text((x + 200, y + 66), f'“{fala}”', font=F(40), fill=ESCURO, anchor='lm')
        d.text((x + 40, y + 148), por, font=F(33, False), fill=ESCURO, anchor='lm')
        d.text((x + 40, y + 212), faz, font=F(38), fill=LARANJA, anchor='lm')
    salvar(im, IMG / 'erros_do_pedido.png')


def pacote(d, x, y, w, titulo, linhas, corpo, cor, claro):
    """Um pedido ou uma resposta: a primeira linha, as etiquetas e o corpo."""
    d.rounded_rectangle((x, y, x + w, y + 600), 24, fill=claro, outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + 100), 24, fill=cor)
    d.rectangle((x, y + 60, x + w, y + 100), fill=cor)
    d.text((x + 34, y + 50), titulo, font=MONO(40), fill='white', anchor='lm')
    for k, (a, b) in enumerate(linhas):
        yy = y + 128 + k * 74
        d.rounded_rectangle((x + 28, yy, x + w - 28, yy + 60), 10, fill='white', outline=cor, width=3)
        d.text((x + 46, yy + 30), a, font=F(32), fill=cor, anchor='lm')
        d.text((x + 316, yy + 30), b, font=MONO(29), fill=ESCURO, anchor='lm')
    d.rounded_rectangle((x + 28, y + 440, x + w - 28, y + 572), 10, fill='white', outline=ESCURO, width=4)
    d.text((x + w / 2, y + 506), corpo, font=MONO(34), fill=ESCURO, anchor='mm')


def etiquetas():
    im, d = tela(1900, 850)
    d.text((445, 44), 'O pedido', font=F(48), fill=LARANJA, anchor='mm')
    d.text((1455, 44), 'A resposta', font=F(48), fill=VERDE, anchor='mm')
    pacote(d, 20, 90, 850, 'POST /api/jogadores', (('Host', 'localhost:5080'), ('User-Agent', 'insomnia/13.5.0'), ('Accept', '*/*'), ('Content-Type', 'application/json')), '{ "nome": "Gabi", ... }', LARANJA, LAR_CLARO)
    pacote(d, 1030, 90, 850, '201 Created', (('Content-Type', 'application/json'), ('Location', '/api/jogadores/7'), ('Server', 'Kestrel')), '{ "id": 7, "nome": "Gabi", ... }', VERDE, VERDE_CLARO)
    seta(d, 884, 390, 1016, 390, ESCURO, 12, 36)
    for y, t in ((140, '1'), (330, '2'), (596, '3')):
        bola(d, 950, y if y != 330 else 300, t, ESCURO, 32)
    d.text((950, 760), '1  a primeira linha      2  as etiquetas (cabeçalhos)      3  o corpo', font=F(40), fill=ESCURO, anchor='mm')
    d.text((950, 818), 'A etiqueta fala do pacote. Ela não é o conteúdo.', font=F(38, False), fill=CINZA, anchor='mm')
    salvar(im, IMG / 'etiquetas.png')


def dois_lados():
    im, d = tela(1900, 760)
    itens = (('Accept', 'o que eu quero receber', 'Accept: text/csv', 'Me mande como planilha.', AZUL, CLARO), ('Content-Type', 'o que está aqui dentro', 'Content-Type: application/json', 'O corpo deste pacote é JSON.', LARANJA, LAR_CLARO))
    for i, (t, s, ex, fala, cor, claro) in enumerate(itens):
        x = 20 + i * 950
        d.rounded_rectangle((x, 20, x + 910, 640), 24, fill=claro, outline=cor, width=6)
        d.text((x + 455, 100), t, font=F(64), fill=cor, anchor='mm')
        d.text((x + 455, 180), s, font=F(42, False), fill=ESCURO, anchor='mm')
        d.rounded_rectangle((x + 50, 250, x + 860, 350), 14, fill='white', outline=cor, width=4)
        d.text((x + 455, 300), ex, font=MONO(38), fill=ESCURO, anchor='mm')
        d.text((x + 455, 440), f'“{fala}”', font=F(44), fill=ESCURO, anchor='mm')
        d.text((x + 455, 550), ('Só vai no pedido.', 'Vai em todo pacote que tem corpo:\nno pedido e na resposta.')[i], font=F(36, False), fill=CINZA, anchor='mm', align='center')
    d.text((950, 704), 'Accept é um desejo. Content-Type é uma informação.', font=F(46), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'dois_lados.png')


MIDIAS = (('text', 'texto que dá para ler', 'text/plain · text/html · text/csv', AZUL, CLARO), ('image', 'imagem', 'image/png · image/jpeg · image/svg+xml', VERDE, VERDE_CLARO), ('video', 'vídeo', 'video/mp4', ROXO, ROXO_CLARO),
          ('application', 'dado ou arquivo de um programa', 'application/json · application/pdf', LARANJA, LAR_CLARO), ('application/vnd.', 'de um fabricante (vendor)', 'application/vnd.… (as planilhas do Excel)', VERMELHO, VERM_CLARO))


def tipos_de_midia():
    im, d = tela(1900, 960)
    d.rounded_rectangle((420, 20, 1480, 150), 20, fill=CINZA_CLARO, outline=ESCURO, width=5)
    f = MONO(76)
    x = 950 - f.getlength('image/png') / 2
    for t, cor in (('image', VERDE), ('/', ESCURO), ('png', LARANJA)):
        d.text((x, 85), t, font=f, fill=cor, anchor='lm')
        x += f.getlength(t)
    d.text((400, 85), 'a família', font=F(40), fill=VERDE, anchor='rm')
    d.text((1500, 85), 'o formato', font=F(40), fill=LARANJA, anchor='lm')
    for i, (t, s, ex, cor, claro) in enumerate(MIDIAS):
        y = 190 + i * 154
        d.rounded_rectangle((20, y, 1880, y + 136), 18, fill=claro, outline=cor, width=5)
        d.text((50, y + 68), t, font=MONO(42), fill=cor, anchor='lm')
        d.text((500, y + 68), s, font=F(36, False), fill=ESCURO, anchor='lm')
        d.text((1060, y + 68), ex, font=MONO(30), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'tipos_de_midia.png')


def etiqueta_trocada():
    im, d = tela(1900, 720)
    escudo = Image.open(c.AULA / 'Codigo_Fonte' / c.API / 'Arquivos' / 'escudo.png').convert('RGBA').resize((222, 240), Image.LANCZOS)
    d.rounded_rectangle((20, 200, 480, 500), 22, fill=CINZA_CLARO, outline=ESCURO, width=6)
    d.text((250, 290), 'O mesmo arquivo', font=F(46), fill=ESCURO, anchor='mm')
    d.text((250, 360), 'escudo.png', font=MONO(42), fill=ESCURO, anchor='mm')
    d.text((250, 430), '16 quilobytes', font=F(36, False), fill=CINZA, anchor='mm')
    lixo = ('‰PNG  IHDR   ð', 'IDATxÚí½yx^Wy', 'ñ@ÓnÒš¾c¡ÿÈ™', '¶²ŒßÜ,K|·ûÖ¦')
    for i, (t, s, cor, claro) in enumerate((('Content-Type: image/png', 'O navegador desenha.', VERDE, VERDE_CLARO), ('Content-Type: text/plain', 'O navegador tenta ler como texto.', VERMELHO, VERM_CLARO))):
        y = 20 + i * 350
        seta(d, 500, (300, 400)[i], 640, (300, 400)[i], cor, 12, 36)
        d.rounded_rectangle((660, y, 1880, y + 330), 22, fill=claro, outline=cor, width=6)
        d.text((700, y + 110), t, font=MONO(42), fill=cor, anchor='lm')
        d.text((700, y + 200), s, font=F(38, False), fill=ESCURO, anchor='lm')
        if i:
            for k, li in enumerate(lixo):
                d.text((1500, y + 72 + k * 62), li, font=MONO(36), fill=ESCURO, anchor='lm')
        else:
            im.paste(escudo, (1560, y + 45), escudo)
    salvar(im, IMG / 'etiqueta_trocada.png')


# ---------------------------------------------------------------- PDF
COLUNAS = (('A conversa continua', 'Ainda não acabou. Siga em frente.', CINZA), ('Ninguém precisa agir', 'Deu certo. Está pronto.', VERDE), ('Quem pediu vai a outro lugar', 'O que você quer está em outro endereço.', AZUL),
           ('Quem pediu muda o pedido', 'Do jeito que veio, não dá.', LARANJA), ('Quem cuida do servidor resolve', 'O pedido estava bom.', VERMELHO))
CARTAS = (('404', 'Você procura a página de um time que não existe.', 'Não temos isso.'), ('200', 'Você abre a tabela do campeonato.', 'Aqui está.'), ('503', 'Você tenta entrar no jogo na noite do lançamento.', 'Estamos lotados agora. Volte daqui a pouco.'),
          ('301', 'Você abre o link antigo do clube.', 'Mudamos para sempre. Agora é neste outro endereço.'), ('401', 'Você abre a mochila do seu personagem, sem ter entrado no jogo.', 'Não sei quem é você.'),
          ('101', 'Você abre o bate-papo da partida.', 'Conversa aberta. As mensagens vão chegando.'), ('201', 'Você cria um personagem.', 'Pronto, criei. É o personagem 88.'), ('500', 'Você pede a média de gols do seu time.', 'Deu um erro aqui dentro. Não foi você.'),
          ('400', 'Você manda a inscrição do time, mas esquece o nome dele.', 'Não entendi. Falta o nome.'), ('302', 'Você clica em comprar ingresso.', 'Só hoje, a venda está neste outro endereço.'), ('204', 'Você apaga uma foto.', 'Pronto. Não tenho mais nada para mostrar.'),
          ('504', 'Você compra uma camisa para o personagem.', 'Perguntei para a loja, e ela não me respondeu a tempo.'), ('403', 'Você entra como jogador e tenta abrir a sala dos juízes.', 'Sei quem é você. Mas aqui, só juiz.'),
          ('100', 'Você vai mandar um vídeo grande e pergunta se pode.', 'Pode continuar mandando.'), ('304', 'Você abre de novo a mesma figurinha.', 'Não mudou nada. Use a cópia que você já tem.'), ('206', 'Você pula para o meio do vídeo.', 'Aqui está só o pedaço que você pediu.'))
QUADRO = ('101', '200', '201', '204', '301', '400', '401', '404', '405', '415', '500')
ETIQ = (('Host', ''), ('User-Agent', ''), ('Accept', ''), ('Accept-Language', ''), ('Content-Type', ''), ('Authorization', ''))
CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 portrait; margin: 0 }
    section { width: 210mm; height: 297mm; overflow: hidden; break-after: page } .p1 { padding: 12mm 14mm } h1 { font-size: 24pt; margin: 0 0 4mm; color: #0B4F9C } h1 small { font-size: 11pt; color: #59636e; font-weight: 400; display: block }
    h2 { margin: 5mm 0 2mm; font-size: 15pt; color: #0B4F9C } ol { margin: 0; padding-left: 7mm; font-size: 13pt; line-height: 1.4 } .m { font-size: 11.5pt; color: #59636e; margin: 0 0 2mm }"""


def pagina(nav, html, css):
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{CSS + css}</style>{html}')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    return pag


def kit(nav):
    """Três folhas A4 por grupo: as regras com as cinco placas e as dezesseis cartas."""
    placas = ''.join(f'<div class="pl" style="border-color:{cor}"><div class="n" style="color:{cor}"><small>começa com</small><u></u></div><div><h3 style="color:{cor}">{t}</h3><p>{s}</p></div></div>' for t, s, cor in COLUNAS)
    f1 = ('<section class="p1"><h1>Jogo dos Códigos <small>AT02 · um kit para cada grupo de três ou quatro</small></h1><ol><li>Recorte as cinco placas e ponha na mesa, uma ao lado da outra.</li>'
          '<li>Embaralhe as dezesseis cartas. Cada pessoa tira uma e <b>lê em voz alta</b>.</li><li>O grupo decide: <b>quem precisa agir agora?</b> A carta vai para baixo da placa.</li>'
          '<li>Não olhem o número ainda. Decidam pela conversa.</li><li>Cartas postas? <b>Agora olhem os números</b> de cada coluna e completem as placas.</li></ol>'
          f'<h2>As cinco placas</h2><div class="pls">{placas}</div></section>')
    carta = lambda n, voce, serv: f'<div class="ca"><span>{n}</span><p class="v"><b>A situação</b>{voce}</p><p class="s"><b>O servidor responde</b>“{serv}”</p></div>'
    pag = pagina(nav, f1 + ''.join(f'<section class="g">{"".join(carta(*x) for x in CARTAS[i:i + 8])}</section>' for i in (0, 8)), """
    .pls { display: grid; gap: 4mm } .pl { border: 2.5px solid; border-radius: 10px; height: 34mm; display: grid; grid-template-columns: 38mm 1fr; align-items: center; padding: 3mm 5mm } .pl h3 { margin: 0 0 1mm; font-size: 21pt } .pl p { margin: 0; font-size: 13pt }
    .n small { display: block; font-size: 10.5pt } .n u { display: block; width: 24mm; height: 15mm; border: 2px solid; border-radius: 6px; text-decoration: none; margin-top: 1mm }
    .g { display: grid; grid-template: repeat(4, 74.25mm) / repeat(2, 105mm) } .ca { border: 1px dashed #8c959f; padding: 7mm 9mm; position: relative } .ca span { position: absolute; right: 8mm; bottom: 5mm; font-size: 15pt; font-weight: 700; color: #59636e }
    .ca p { margin: 0 0 4mm; font-size: 15pt; line-height: 1.3 } .ca b { display: block; font-size: 10.5pt; color: #0B4F9C; font-weight: 600 } .ca .s { background: #E6F4EA; border-radius: 8px; padding: 2.5mm 4mm; font-size: 15pt } .ca .s b { color: #2E7D32 }""")
    sem_estouro(pag, 'section, .pl, .ca')
    pag.pdf(path=str(ATV / 'Kit_do_Jogo_dos_Codigos_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    pag.screenshot(path=str(c.DOC / 'img' / 'kit_placas.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123})
    pag.screenshot(path=str(c.DOC / 'img' / 'kit_cartas.png'), full_page=True, clip={'x': 0, 'y': 1123, 'width': 794, 'height': 1123})
    pag.close()
    print('kit do jogo: 3 páginas')


def quadro(nav):
    """Uma folha A4 por pessoa: é a evidência da aula e a única consulta permitida na final do jogo."""
    fam = ''.join(f'<tr><th style="color:{cor}">{n}</th><td></td><td></td></tr>' for n, *_, cor, _ in FAMILIAS)
    html = ('<section class="p1"><h1>Meu Quadro de Consulta <small>AT06 · uma folha por pessoa · Nome: ______________________________________ Data: ____/____/______</small></h1>'
            '<h2>1. As cinco famílias</h2><table class="f"><tr><td class="c">Começa com</td><td class="c">O servidor está dizendo…</td><td class="c">Quem precisa agir</td></tr>' + fam + '</table>'
            '<h2>2. Os códigos que eu provoquei</h2><table class="k"><tr><td class="c">Código</td><td class="c">O que significa, com as minhas palavras</td><td class="c">Quem age, e o que faz</td></tr>' + ''.join(f'<tr><th>{n}</th><td></td><td></td></tr>' for n in QUADRO + ('', '')) + '</table>'
            '<h2>3. As etiquetas</h2><table class="e">' + ''.join('<tr>' + ''.join(f'<th>{a}</th><td></td>' for a, _ in ETIQ[i:i + 2]) + '</tr>' for i in (0, 2, 4)) + '</table>'
            '<h2>4. Os tipos de mídia: um exemplo de cada</h2><table class="t"><tr>' + ''.join(f'<th>{t}</th>' for t in ('text', 'image', 'video', 'application', 'vnd')) + '</tr><tr>' + '<td></td>' * 5 + '</tr></table></section>')
    pag = pagina(nav, html, """ .p1 { padding: 9mm 13mm } h1 { margin-bottom: 2mm } h1 small { margin-top: 2mm; color: #1f2328 } h2 { margin: 3.2mm 0 1.2mm; font-size: 13pt } table { width: 100%; border-collapse: collapse; table-layout: fixed } td, th { border: 1px solid #59636e; height: 8.4mm; padding: 0 2mm; font-size: 12pt; text-align: left }
    .c { height: 6mm; background: #EAF1FA; font-size: 10pt; font-weight: 600; color: #0B4F9C } .f th { font-size: 17pt; text-align: center } .f td:first-child, .f th { width: 26mm } .k td:first-child, .k th { width: 22mm; text-align: center } .f td:last-child, .k td:last-child { width: 72mm }
    .e th { width: 39mm; background: #F6F8FA } .e td { height: 11mm } .t th { text-align: center; background: #F6F8FA; height: 7mm } .t td { height: 11mm }""")
    sem_estouro(pag, 'section')
    pag.pdf(path=str(ATV / 'Quadro_de_Consulta_AT06.pdf'), prefer_css_page_size=True, print_background=True)
    pag.screenshot(path=str(IMG / 'quadro_de_consulta.png'), clip={'x': 0, 'y': 0, 'width': 794, 'height': 1123})
    pag.close()
    print('quadro de consulta: 1 página')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    if 'figuras' in quais:
        for f in (cinco_familias, erros_do_pedido, etiquetas, dois_lados, tipos_de_midia, etiqueta_trocada):
            f()
        f13.mapa_sa3(15)
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit(nav)
            quadro(nav)
            nav.close()
