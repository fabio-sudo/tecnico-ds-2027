# -*- coding: utf-8 -*-
"""Figuras da Aula 17 de Back-End: as quatro linhas do servidor, do pedido à resposta, quem chama quem (biblioteca e framework), um pacote que
traz outro, cria-roda-instala e as seis aulas da SA3. Em PDF, o kit "Quem cuida disso?" (AT02).

Uso: python figuras_be_a017.py [figuras] [pdf]
"""
import math
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a017 as c
import figuras_be_a011 as f11
import figuras_be_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO
from figuras_be_a006 import sem_estouro

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
f11.c = c
f13.IMG = IMG
tela, salvar, bola = f13.tela, f13.salvar, f13.bola


def seta(d, a, b, cor, larg):
    ang, tam = math.atan2(b[1] - a[1], b[0] - a[0]), larg * 3.2
    d.line((a[0], a[1], b[0] - tam * math.cos(ang), b[1] - tam * math.sin(ang)), fill=cor, width=larg)
    d.polygon([b] + [(b[0] - tam * 1.2 * math.cos(ang + s), b[1] - tam * 1.2 * math.sin(ang + s)) for s in (0.5, -0.5)], fill=cor)


def caixa(d, x, y, w, h, cor, fundo, r=20, traco=6):
    d.rounded_rectangle((x, y, x + w, y + h), r, fill=fundo, outline=cor, width=traco)


def quatro_linhas():
    im, d = tela(1900, 860)
    linhas = (('var builder = WebApplication.CreateBuilder(args);', 'Prepara', 'separa as ferramentas', AZUL, CLARO), ('var app = builder.Build();', 'Monta', 'o servidor fica pronto', AZUL, CLARO),
              ('app.MapGet("/", () => "Hello World!");', 'Combina', 'este endereço, esta resposta', LARANJA, LAR_CLARO), ('app.Run();', 'Liga', 'e fica esperando pedidos', VERDE, VERDE_CLARO))
    for i, (li, a, b, cor, claro) in enumerate(linhas):
        y = 20 + i * 176
        caixa(d, 20, y, 1330, 150, cor, 'white')
        bola(d, 74, y + 75, i + 1, cor, 34)
        d.text((126, y + 75), li, font=MONO(42), fill=ESCURO, anchor='lm')
        caixa(d, 1370, y, 510, 150, cor, claro)
        d.text((1625, y + 50), a, font=F(52), fill=cor, anchor='mm')
        d.text((1625, y + 108), b, font=F(33, False), fill=ESCURO, anchor='mm')
    d.text((950, 788), 'A linha 3 é a sua. As outras três você quase nunca muda.', font=F(56), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'quatro_linhas.png')


def do_pedido_a_resposta():
    im, d = tela(1900, 800)
    caixa(d, 20, 250, 330, 210, ESCURO, 'white')
    d.text((185, 315), 'O cliente', font=F(46), fill=ESCURO, anchor='mm')
    d.text((185, 385), 'GET /placar', font=MONO(38), fill=ESCURO, anchor='mm')
    caixa(d, 480, 30, 1400, 610, AZUL, CLARO, 30)
    d.text((1180, 84), 'O framework: ASP.NET Core', font=F(50), fill=AZUL, anchor='mm')
    passos = ((520, '1', 'Recebe', 'e lê o pedido', AZUL, 'white'), (980, '2', 'Acha a linha', 'do GET /placar', AZUL, 'white'), (1440, '4', 'Embala', '200, a etiqueta\ne o corpo', AZUL, 'white'))
    for x, n, a, b, cor, fundo in passos:
        caixa(d, x, 150, 400, 210, cor, fundo)
        bola(d, x + 50, 200, n, cor, 32)
        d.text((x + 226, 206), a, font=F(42), fill=cor, anchor='mm')
        d.multiline_text((x + 200, 292), b, font=F(36, False), fill=ESCURO, anchor='mm', align='center', spacing=8)
    seta(d, (350, 320), (512, 270), ESCURO, 9)
    seta(d, (920, 255), (972, 255), AZUL, 9)
    caixa(d, 980, 430, 400, 180, LARANJA, LAR_CLARO, 20, 8)
    bola(d, 1030, 476, '3', LARANJA, 32)
    d.text((1206, 482), 'O seu código', font=F(42), fill=LARANJA, anchor='mm')
    d.text((1180, 556), '"Azul 3 x 1 Verde"', font=MONO(34), fill=ESCURO, anchor='mm')
    seta(d, (1120, 360), (1120, 424), LARANJA, 9)
    seta(d, (1380, 520), (1560, 368), LARANJA, 9)
    d.line((1640, 360, 1640, 700, 185, 700), fill=ESCURO, width=9)
    seta(d, (185, 700), (185, 470), ESCURO, 9)
    d.text((930, 742), 'O framework cuida do pedido. Você cuida da resposta.', font=F(52), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'do_pedido_a_resposta.png')


def quem_chama_quem():
    im, d = tela(1900, 820)
    for i, (t, s, em_cima, em_baixo, frase, cor, claro) in enumerate((('Biblioteca', 'a bola', 'O seu código', 'A biblioteca', 'Você chama a biblioteca.', LARANJA, LAR_CLARO), ('Framework', 'o campeonato', 'O framework', 'O seu código', 'O framework chama você.', AZUL, CLARO))):
        x = 20 + i * 950
        caixa(d, x, 20, 910, 780, cor, claro, 26)
        d.text((x + 455, 84), t, font=F(62), fill=cor, anchor='mm')
        d.text((x + 455, 150), s, font=F(42, False), fill=ESCURO, anchor='mm')
        for y, nome in ((210, em_cima), (500, em_baixo)):
            seu = nome == 'O seu código'
            caixa(d, x + 175, y, 560, 140, ESCURO if seu else cor, 'white')
            d.text((x + 455, y + 70), nome, font=F(48), fill=ESCURO if seu else cor, anchor='mm')
        seta(d, (x + 455, 350), (x + 455, 494), cor, 12)
        d.text((x + 485, 424), 'chama', font=F(40, False), fill=cor, anchor='lm')
        d.text((x + 455, 722), frase, font=F(48), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'quem_chama_quem.png')


def um_pacote_vieram_dois():
    im, d = tela(1900, 640)
    caixas = ((20, 'O seu projeto', 'MeuPrimeiroServidor', ESCURO, 'white'), (660, 'O que você pediu', 'Humanizer.Core.pt-BR', LARANJA, LAR_CLARO), (1300, 'O que ele precisa', 'Humanizer.Core', AZUL, CLARO))
    for x, a, b, cor, fundo in caixas:
        caixa(d, x, 90, 580, 240, cor, fundo)
        d.text((x + 290, 160), a, font=F(44), fill=cor, anchor='mm')
        d.text((x + 290, 240), b, font=MONO(43), fill=ESCURO, anchor='mm')
    seta(d, (600, 210), (652, 210), ESCURO, 10)
    seta(d, (1240, 210), (1292, 210), ESCURO, 10)
    d.text((950, 420), 'Você escreveu um nome. O NuGet trouxe dois.', font=F(56), fill=ESCURO, anchor='mm')
    d.text((950, 505), 'O pacote de que outro precisa se chama dependência.', font=F(46, False), fill=ESCURO, anchor='mm')
    d.text((950, 580), 'O .csproj guarda só o que você pediu, com a versão.', font=F(46, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'um_pacote_vieram_dois.png')


def cria_roda_instala():
    im, d = tela(1900, 620)
    for i, (t, s, cor, claro) in enumerate((('Cria', 'ASP.NET Core Vazio,\nsem HTTPS', AZUL, CLARO), ('Roda', 'Ctrl + F5\ne o navegador responde', VERDE, VERDE_CLARO), ('Instala', 'dotnet add package\ne o .csproj mostra', LARANJA, LAR_CLARO))):
        x = 20 + i * 640
        caixa(d, x, 20, 580, 440, cor, claro, 26)
        bola(d, x + 290, 100, i + 1, cor, 50)
        d.text((x + 290, 216), t, font=F(84), fill=cor, anchor='mm')
        d.multiline_text((x + 290, 350), s, font=F(42, False), fill=ESCURO, anchor='mm', align='center', spacing=12)
        if i < 2:
            seta(d, (x + 586, 240), (x + 634, 240), ESCURO, 10)
    d.text((950, 546), 'No fim da aula, você faz os três sem ajuda.', font=F(56), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'cria_roda_instala.png')


# ---------------------------------------------------------------- PDF: o kit da AT02, duas folhas deitadas por grupo
PRONTO = ('Ficar esperando os pedidos, sem parar', 'Separar o método e o endereço de cada pedido', 'Responder 404 quando o endereço não existe', 'Transformar uma lista do C# em JSON', 'Escrever a etiqueta Content-Type na resposta', 'Atender duas pessoas ao mesmo tempo', 'Avisar 405 quando o método está errado')
SEU = ('Escolher os endereços do site', 'Decidir quem joga no time', 'Escrever a frase de boas-vindas', 'Dizer que o jogo terminou 3 a 1', 'Decidir o que cada endereço devolve')
ORDEM = (0, 7, 2, 8, 4, 9, 1, 10, 3, 5, 11, 6)
CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } @page { size: A4 landscape; margin: 0 }
    section { width: 297mm; height: 209.5mm; overflow: hidden; break-after: page } section:last-child { break-after: auto } .p1 { padding: 10mm 11mm } h1 { font-size: 26pt; margin: 0 0 3mm; color: #0B4F9C } h1 small { font-size: 12pt; color: #59636e; font-weight: 400; margin-left: 6mm }
    ol { margin: 0 0 5mm; padding-left: 8mm; font-size: 15pt; line-height: 1.45 } .dois { display: grid; grid-template-columns: 1fr 1fr; gap: 8mm } .lado { height: 128mm; border: 4px dashed; border-radius: 14px; padding: 5mm 7mm } .lado h2 { margin: 0; font-size: 24pt } .lado p { margin: 1mm 0 0; font-size: 14pt; color: #1f2328 }
    .cs { display: grid; grid-template: repeat(3, 69.8mm) / repeat(4, 74.25mm) } .ct { border: 1px dashed #8c959f; padding: 5mm } .ct div { height: 100%; border: 4px solid #59636e; border-radius: 12px; display: grid; place-content: center; text-align: center; padding: 3mm; font-size: 18pt; font-weight: 600; line-height: 1.25 }"""


def kit(nav):
    f1 = ('<section class="p1"><h1>Quem cuida disso? <small>AT02 · um kit para cada grupo de três ou quatro</small></h1><ol><li>Recorte os 12 cartões. Cada um é um serviço que todo servidor precisa ter.</li><li>Uma pessoa lê o cartão em voz alta. O grupo decide o lado <b>e diz o porquê</b>.</li>'
          '<li>Na dúvida, pergunte: <b>&ldquo;Se eu trocar o time de futsal por uma loja de jogos, isto muda?&rdquo;</b></li></ol><div class="dois"><div class="lado" style="border-color:#0B4F9C"><h2 style="color:#0B4F9C">Já vem pronto</h2><p>O framework faz, igual para todo mundo.</p></div>'
          '<div class="lado" style="border-color:#E8771E"><h2 style="color:#B05200">É com você</h2><p>Só quem faz este site sabe a resposta.</p></div></div></section>')
    todos = PRONTO + SEU
    f2 = '<section class="cs">' + ''.join(f'<div class="ct"><div>{todos[i]}</div></div>' for i in ORDEM) + '</section>'
    pag = nav.new_page(viewport={'width': 1123, 'height': 794}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{CSS}</style>{f1}{f2}')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    sem_estouro(pag, 'section, .ct, .ct div, .lado')
    pag.pdf(path=str(ATV / 'Kit_Quem_Cuida_Disso_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_tabuleiro', 'kit_cartoes')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 791.8, 'width': 1123, 'height': 791})
    pag.close()
    print('kit quem cuida disso: 2 páginas')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    if 'figuras' in quais:
        for f in (quatro_linhas, do_pedido_a_resposta, quem_chama_quem, um_pacote_vieram_dois, cria_roda_instala):
            f()
        f13.mapa_sa3(17)
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit(nav)
            nav.close()
