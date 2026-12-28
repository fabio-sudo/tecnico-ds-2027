# -*- coding: utf-8 -*-
"""Figuras da Aula 19 de Back-End: sem combinado e com combinado; uma linha da tabela de rotas; uma coisa, um controller; o controller por
partes; o endereço montado; do pedido ao método; o quadro do projeto; as quatro etapas da SA4; as pastas do projeto e o caminho do projeto entre
as duas pessoas. Em PDF: o kit do quadro (AT03), com os 12 cartões e os três títulos.

Uso: python figuras_be_a019.py [figuras] [pdf]
"""
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a019 as c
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
VERMELHO, VERM_CLARO = '#B42318', '#FDECEA'


def meio(d, x, y, t, tam, cor=ESCURO, forte=True, ancora='mm'):
    if '\n' in t:
        d.multiline_text((x, y), t, font=F(tam, forte), fill=cor, anchor=ancora, align='center', spacing=12)
    else:
        d.text((x, y), t, font=F(tam, forte), fill=cor, anchor=ancora)


def combinado():
    im, d = tela(1900, 800)
    lados = (('Cada um por si', 'A tela pede:', 'GET /ordens', 'A API responde em:', '/api/verOrdens', '404', 'Os dois trabalharam.\nNada funciona.', VERMELHO, VERM_CLARO),
             ('Com o combinado', 'A tela pede:', 'GET /api/ordens', 'A API responde em:', '/api/ordens', '200', 'Os dois leram\na mesma tabela.', VERDE, VERDE_CLARO))
    for i, (t, a, a2, b, b2, cod, fim, cor, claro) in enumerate(lados):
        x = 20 + i * 950
        caixa(d, x, 20, 910, 760, cor, claro, 28)
        meio(d, x + 455, 90, t, 66, cor)
        for j, (rot, cam) in enumerate(((a, a2), (b, b2))):
            y = 160 + j * 190
            d.rounded_rectangle((x + 60, y, x + 850, y + 160), 18, fill='white', outline=CINZA, width=4)
            meio(d, x + 455, y + 44, rot, 38, ESCURO, False)
            d.text((x + 455, y + 110), cam, font=MONO(50), fill=ESCURO, anchor='mm')
        meio(d, x + 230, 640, cod, 130, cor)
        meio(d, x + 610, 640, fim, 42)
    salvar(im, IMG / 'combinado.png')


def linha_da_tabela():
    im, d = tela(1900, 720)
    caixa(d, 20, 20, 1860, 130, ESCURO, 'white', 20)
    meio(d, 420, 85, 'Abrir uma ordem:', 50)
    d.text((1230, 85), 'POST /api/ordens', font=MONO(60), fill=AZUL, anchor='mm')
    partes = (('Entra', 'O equipamento e o\nproblema, no corpo', 'Diga o quê e onde:\ncaminho, filtro ou corpo', AZUL, CLARO), ('A API faz', 'Confere os dados,\ndá o número e guarda\ncomo Aberta', 'Comece com um verbo', LARANJA, LAR_CLARO),
              ('Sai', '201 e a ordem criada\n400 se falta um dado', 'Quando dá certo\ne quando dá errado', VERDE, VERDE_CLARO))
    for i, (t, s, dica, cor, claro) in enumerate(partes):
        x = 20 + i * 640
        caixa(d, x, 190, 580, 510, cor, claro, 26)
        meio(d, x + 290, 256, t, 68, cor)
        d.rounded_rectangle((x + 26, 312, x + 554, 540), 16, fill='white', outline=cor, width=4)
        meio(d, x + 290, 426, s, 42, ESCURO, False)
        meio(d, x + 290, 618, dica, 38)
        if i < 2:
            seta(d, (x + 586, 440), (x + 634, 440), ESCURO, 10)
    salvar(im, IMG / 'linha_da_tabela.png')


def uma_coisa_um_controller():
    im, d = tela(1900, 900)
    caixa(d, 20, 20, 820, 780, CINZA, '#F3F6FA', 24)
    meio(d, 430, 78, 'Tudo no Program.cs', 54)
    for i, li in enumerate(('app.MapGet("/api/times", ...);', 'app.MapGet("/api/times/lider"...', 'app.MapGet("/api/partidas"...', 'app.MapPost("/api/partidas"...', 'app.MapGet("/api/jogadores"...', 'app.MapPost("/api/jogadores"...', '...')):
        d.text((56, 160 + i * 74), li, font=MONO(36), fill=ESCURO, anchor='lm')
    meio(d, 430, 726, 'Com 8 rotas, ninguém acha nada', 42, VERMELHO)
    seta(d, (856, 410), (966, 410), ESCURO, 16)
    itens = (('TimesController', 'só o que é de time', AZUL, CLARO), ('PartidasController', 'só o que é de partida', LARANJA, LAR_CLARO), ('JogadoresController', 'só o que é de jogador', VERDE, VERDE_CLARO))
    for i, (t, s, cor, claro) in enumerate(itens):
        y = 20 + i * 268
        caixa(d, 990, y, 890, 244, cor, claro, 24)
        d.text((1435, y + 86), t, font=MONO(58), fill=cor, anchor='mm')
        meio(d, 1435, y + 172, s, 46, ESCURO, False)
    meio(d, 950, 852, 'Uma coisa, um controller.', 58)
    salvar(im, IMG / 'uma_coisa_um_controller.png')


def controller_por_partes():
    im, d = tela(1900, 1180)
    caixa(d, 20, 20, 1180, 1140, ESCURO, 'white', 16, 5)
    linhas = (('[ApiController]', 0, 1), ('[Route("api/times")]', 0, 2), ('public class TimesController', 0, 3), ('             : ControllerBase', 0, 0), ('{', 0, 0), ('private List<Time> times = ...;', 1, 4), ('', 0, 0), ('[HttpGet]', 1, 5),
              ('public List<Time> Listar()', 1, 0), ('{', 1, 0), ('return times;', 2, 6), ('}', 1, 0), ('}', 0, 0))
    notas = {1: ('É um controller de API', 'liga os cuidados do ASP.NET Core', AZUL), 2: ('O endereço desta coisa', 'vale para a classe inteira', LARANJA), 3: ('O nome da classe', 'a coisa, no plural, e Controller', AZUL), 4: ('Os dados', 'por enquanto, uma lista', CINZA),
             5: ('O método do pedido', 'este atende o GET', LARANJA), 6: ('A resposta', 'a lista vira JSON sozinha', VERDE)}
    for i, (li, rec, n) in enumerate(linhas):
        y = 80 + min(i, 3) * 108 + max(i - 3, 0) * 80
        d.text((56 + rec * 66, y), li, font=MONO(47), fill=ESCURO, anchor='lm')
        if n:
            t, s, cor = notas[n]
            fim = 56 + rec * 66 + d.textlength(li, font=MONO(47)) + 16
            d.line((fim, y, 1250, y), fill=cor, width=5)
            bola(d, 1280, y, n, cor, 32)
            d.text((1330, y - 20), t, font=F(44), fill=cor, anchor='lm')
            d.text((1330, y + 24), s, font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'controller_por_partes.png')


def endereco_montado():
    im, d = tela(1900, 560)
    d.rounded_rectangle((20, 20, 880, 190), 22, fill=CLARO, outline=AZUL, width=6)
    meio(d, 450, 64, 'na classe', 36, ESCURO, False)
    d.text((450, 132), '[Route("api/times")]', font=MONO(56), fill=AZUL, anchor='mm')
    meio(d, 950, 105, '+', 100)
    d.rounded_rectangle((1020, 20, 1880, 190), 22, fill=LAR_CLARO, outline=LARANJA, width=6)
    meio(d, 1450, 64, 'no método', 36, ESCURO, False)
    d.text((1450, 132), '[HttpGet("lider")]', font=MONO(56), fill=LARANJA, anchor='mm')
    seta(d, (950, 200), (950, 274), ESCURO, 14)
    larg = lambda t: d.textlength(t, font=MONO(80))
    a, b, e = '/api/times', '/lider', 'GET '
    x = 950 - (larg(e) + larg(a) + larg(b)) / 2
    d.rounded_rectangle((x - 40, 290, x + larg(e + a + b) + 40, 420), 22, fill='white', outline=ESCURO, width=6)
    for t, cor in ((e, ESCURO), (a, AZUL), (b, LARANJA)):
        d.text((x, 355), t, font=MONO(80), fill=cor, anchor='lm')
        x += larg(t)
    meio(d, 950, 490, 'O [HttpGet] sozinho, sem parênteses, atende o endereço da classe: /api/times', 44, ESCURO, False)
    salvar(im, IMG / 'endereco_montado.png')


def do_pedido_ao_metodo():
    im, d = tela(1900, 620)
    itens = (('O pedido', 'GET\n/api/times/lider', 'a porta 5080', CINZA, '#F3F6FA'), ('Program.cs', 'app.Map\nControllers();', 'procura quem atende', AZUL, CLARO), ('A classe', 'Times\nController', 'dona de /api/times', LARANJA, LAR_CLARO), ('O método', 'Lider()', 'procura o time', LARANJA, LAR_CLARO), ('A resposta', '200\n{ "id": 3, ...', 'em JSON', VERDE, VERDE_CLARO))
    for i, (t, m, s, cor, claro) in enumerate(itens):
        x = 20 + i * 382
        caixa(d, x, 60, 332, 400, cor, claro, 22)
        bola(d, x + 166, 60, i + 1, cor, 42)
        meio(d, x + 166, 146, t, 42, cor)
        d.multiline_text((x + 166, 266), m, font=MONO(32), fill=ESCURO, anchor='mm', align='center', spacing=14)
        meio(d, x + 166, 400, s, 32, ESCURO, False)
        if i < 4:
            seta(d, (x + 336, 260), (x + 378, 260), ESCURO, 9)
    meio(d, 950, 550, 'Ninguém atende esse endereço? O servidor responde 404.', 50)
    salvar(im, IMG / 'do_pedido_ao_metodo.png')


def quadro():
    im, d = tela(1900, 960)
    cols = (('A FAZER', 'na ordem em que vão', ('GET /api/ordens', 'GET /api/ordens/12', 'POST /api/ordens', '...'), CINZA, '#F3F6FA'), ('FAZENDO', 'um cartão por pessoa', ('GET /api/equipamentos\nAna', 'O projeto no GitHub\nRui'), LARANJA, LAR_CLARO), ('FEITO', 'a outra pessoa conferiu', ('(vazio, no começo)',), VERDE, VERDE_CLARO))
    for i, (t, s, cts, cor, claro) in enumerate(cols):
        x = 20 + i * 635
        caixa(d, x, 20, 590, 800, cor, claro, 24)
        meio(d, x + 295, 82, t, 62, cor)
        meio(d, x + 295, 142, s, 38, ESCURO, False)
        for j, ct in enumerate(cts):
            y = 190 + j * 152
            if ct.startswith('('):
                meio(d, x + 295, y + 60, ct, 38, CINZA, False)
                continue
            d.rounded_rectangle((x + 34, y, x + 556, y + 126), 14, fill='white', outline=cor, width=4)
            nome, _, quem = ct.partition('\n')
            (d.text((x + 295, y + (44 if quem else 63)), nome, font=MONO(36) if '/' in nome else F(38), fill=ESCURO, anchor='mm'))
            if quem:
                meio(d, x + 295, y + 94, quem, 34, cor)
        if i < 2:
            seta(d, (x + 594, 420), (x + 632, 420), ESCURO, 9)
    meio(d, 950, 890, 'O cartão anda quando o "Pronto quando..." acontece de verdade.', 50)
    salvar(im, IMG / 'quadro.png')


def etapas_da_sa4():
    im, d = tela(1900, 620)
    et = (('Etapa 1', 'Aulas 19 a 25', 'A API responde\na tabela de rotas', AZUL, CLARO), ('Etapa 2', 'Aulas 26 a 29', 'As regras têm teste\nautomático', LARANJA, LAR_CLARO), ('Etapa 3', 'Aulas 30 a 33', 'As ordens ficam num\nbanco de dados', VERDE, VERDE_CLARO), ('Etapa 4', 'Aula 34', 'A dupla apresenta e\nentrega a API', ESCURO, '#F3F6FA'))
    for i, (t, a, s, cor, claro) in enumerate(et):
        x = 20 + i * 475
        caixa(d, x, 90, 435, 370, cor, claro, 26)
        bola(d, x + 217, 90, i + 1, cor, 50)
        meio(d, x + 217, 196, t, 62, cor)
        meio(d, x + 217, 268, a, 42)
        meio(d, x + 217, 374, s, 40, ESCURO, False)
        if i < 3:
            seta(d, (x + 439, 275), (x + 471, 275), ESCURO, 9)
    d.rounded_rectangle((20, 500, 455, 596), 18, fill=AZUL)
    meio(d, 237, 548, 'Hoje: a primeira', 44, 'white')
    meio(d, 1170, 548, 'A mesma API, do primeiro dia até a entrega.', 48)
    salvar(im, IMG / 'etapas_da_sa4.png')


def pastas():
    im, d = tela(1900, 900)
    caixa(d, 20, 20, 860, 860, ESCURO, 'white', 16, 5)
    itens = (('ApiDaOficina', 0, 'O projeto', 'uma pasta só, que vai para o GitHub', ESCURO), ('Controllers', 1, 'Quem atende os pedidos', 'uma classe para cada coisa', LARANJA), ('EquipamentosController.cs', 2, None, None, LARANJA), ('Modelos', 1, 'O que a API guarda', 'as classes que você já sabe fazer', AZUL), ('Equipamento.cs', 2, None, None, AZUL),
             ('Properties', 1, 'A porta do servidor', 'no launchSettings.json', CINZA), ('Program.cs', 1, 'Liga o servidor', 'e procura os controllers', VERDE), ('ApiDaOficina.http', 1, 'Os pedidos guardados', 'servem para conferir de novo', CINZA), ('README, ROTAS, QUADRO', 1, 'Os papéis do projeto', 'ficam junto do código', VERDE))
    for i, (t, rec, a, b, cor) in enumerate(itens):
        y = 74 + i * 94
        pasta = '.' not in t and ',' not in t
        x = 56 + rec * 64
        if pasta:
            d.polygon([(x, y - 20), (x + 20, y - 20), (x + 28, y - 11), (x + 50, y - 11), (x + 50, y + 20), (x, y + 20)], fill=LARANJA)
        else:
            d.rectangle((x + 6, y - 22, x + 40, y + 22), fill='white', outline=ESCURO, width=4)
        d.text((x + 68, y), t, font=F(42, pasta), fill=ESCURO, anchor='lm')
        if a:
            d.line((x + 84 + d.textlength(t, font=F(42, pasta)), y, 930, y), fill=cor, width=5)
            d.text((950, y - 18), a, font=F(44), fill=cor, anchor='lm')
            d.text((950, y + 26), b, font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'pastas.png')


def projeto_da_dupla():
    im, d = tela(1900, 700)
    caixa(d, 700, 120, 500, 430, ESCURO, '#F3F6FA', 30)
    meio(d, 950, 210, 'GitHub', 72)
    meio(d, 950, 330, 'api-da-oficina\n(privado)', 44, ESCURO, False)
    meio(d, 950, 470, 'as duas pessoas entram', 36, CINZA)
    for x, t, s, cor, claro in ((20, 'Pessoa 1', 'cria o projeto', AZUL, CLARO), (1460, 'Pessoa 2', 'clona e executa', LARANJA, LAR_CLARO)):
        caixa(d, x, 120, 420, 430, cor, claro, 30)
        meio(d, x + 210, 280, t, 64, cor)
        meio(d, x + 210, 370, s, 42, ESCURO, False)
    for (a, b, n, t, cor, ty) in (((446, 210), (692, 210), 1, 'push', AZUL, 160), ((1206, 210), (1452, 210), 2, 'clone', LARANJA, 160), ((1452, 460), (1206, 460), 3, 'push', LARANJA, 516), ((692, 460), (446, 460), 4, 'pull', AZUL, 516)):
        seta(d, a, b, cor, 12)
        xm = (a[0] + b[0]) / 2
        bola(d, xm - 74, ty, n, cor, 28)
        d.text((xm - 34, ty), t, font=MONO(44), fill=cor, anchor='lm')
    meio(d, 950, 630, 'No fim, as duas pessoas têm o mesmo projeto, e ele funciona nos dois computadores.', 43)
    salvar(im, IMG / 'projeto_da_dupla.png')


# ---------------------------------------------------------------- PDF
def kit_do_quadro(nav):
    css = """@page { size: A4 landscape; margin: 0 } * { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } section { width: 297mm; height: 209.5mm; overflow: hidden; break-after: page } section:last-child { break-after: auto }
    .c { display: grid; grid-template: repeat(4, 1fr) / repeat(3, 1fr) } .ct { border: 1px dashed #8c959f; padding: 3.5mm 4mm } .in { height: 100%; border: 4px solid #0B4F9C; border-radius: 12px; padding: 2.5mm 4mm; display: flex; flex-direction: column } .in b { font-size: 15.5pt; color: #0B4F9C; line-height: 1.15 } .in b.m { font-family: Consolas, monospace; font-size: 14pt }
    .in p { margin: 1.5mm 0 0; font-size: 12pt; line-height: 1.25 } .in div { margin-top: auto; display: flex; justify-content: space-between; font-size: 11pt; color: #59636e }
    .t { display: grid; grid-template-columns: repeat(3, 1fr) } .t > div { border: 1px dashed #8c959f; padding: 8mm 7mm } .f { border-radius: 14px; color: white; text-align: center; padding: 9mm 2mm } .f strong { display: block; font-size: 33pt; line-height: 1.1 } .f span { font-size: 15pt }
    .t h3 { font-size: 16pt; margin: 8mm 0 2mm } .t ul { margin: 0; padding-left: 6mm; font-size: 14pt; line-height: 1.42 } .t li { margin-bottom: 2mm }"""
    linha = '<br><span style="display:block;border-bottom:1px solid #59636e;height:6mm"></span><span style="display:block;border-bottom:1px solid #59636e;height:7mm"></span>'
    def cartao(i):                                          # fora de ordem na folha: arrumar é tarefa da dupla
        n, p, _ = c.CARTOES[i]
        return f'<div class="ct"><div class="in"><b class="{"m" if "/api" in n else ""}">{n}</b><p><strong>Pronto quando</strong> {linha if i in c.A_COMPLETAR else p + "."}</p><div><span>Quem: _______________</span><span>Aula: _____</span></div></div></div>'
    ct = ''.join(cartao(i) for i in (5, 9, 1, 7, 3, 10, 0, 6, 11, 4, 8, 2))
    cols = (('A FAZER', 'na ordem em que vão', '#59636e', 'Como arrumar', ('Ponha em cima o que vem primeiro.', 'Pergunte: este cartão precisa de outro pronto? Então ele vai depois.', 'Os dois de cima são os de hoje. A aula dos outros está no slide do calendário do projeto.')),
            ('FAZENDO', 'um cartão por pessoa', '#B05200', 'Como usar', ('Escreva o nome no cartão antes de ele vir para cá.', 'Terminou? Só então pegue outro.', 'Travou? Deixe aqui e peça ajuda à dupla, depois ao docente.')),
            ('FEITO', 'a outra pessoa conferiu', '#1A7F37', 'Quando vem para cá', ('Leia o "Pronto quando" do cartão.', 'Quem confere não é quem fez.', 'Não aconteceu? O cartão volta para FAZENDO, sem problema.')))
    tt = ''.join(f'<div><div class="f" style="background:{cor}"><strong>{t}</strong><span>{s}</span></div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for t, s, cor, h, li in cols)
    pag = nav.new_page(viewport={'width': 1123, 'height': 794}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><section class="c">{ct}</section><section class="t">{tt}</section>')
    sem_estouro(pag, 'section, .ct, .in, .t > div')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_do_Quadro_AT03.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_cartoes', 'kit_titulos')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 791.8, 'width': 1123, 'height': 791})
    pag.close()
    print('kit do quadro: 12 cartões e 3 títulos')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    IMG.mkdir(parents=True, exist_ok=True)
    if 'figuras' in quais:
        for f in (combinado, linha_da_tabela, uma_coisa_um_controller, controller_por_partes, endereco_montado, do_pedido_ao_metodo, quadro, etapas_da_sa4, pastas, projeto_da_dupla):
            f()
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit_do_quadro(nav)
            nav.close()
