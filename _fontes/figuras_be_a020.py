# -*- coding: utf-8 -*-
"""Figuras da Aula 20 de Back-End: uma ou algumas; o álbum de figurinhas; do endereço ao método; o Buscar e o Listar por partes; os dois
caminhos; os dois 404; a interrogação; os códigos de hoje; o revezamento da dupla. Em PDF: o kit do método (AT02), com as tiras e o tabuleiro.

Uso: python figuras_be_a020.py [figuras] [pdf]
"""
import html
import sys

from playwright.sync_api import sync_playwright

import codigo_be_a020 as c
import figuras_be_a011 as f11
import figuras_be_a013 as f13
import figuras_be_a019 as f19
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO
from figuras_be_a006 import sem_estouro

IMG, ATV = c.AULA / 'img', c.AULA / 'Atividades'
tela, salvar, bola, seta, caixa, meio = f19.tela, f19.salvar, f19.bola, f19.seta, f19.caixa, f19.meio
VERMELHO, VERM_CLARO, NEUTRO = f19.VERMELHO, f19.VERM_CLARO, '#F3F6FA'
TIMES = {'Azul': '#0B4F9C', 'Verde': '#1A7F37', 'Laranja': '#B05200', 'Roxo': '#6D28A8'}
GENTE = [('1', 'Bia', 'Azul', 'Ala', 3), ('2', 'Caio', 'Azul', 'Pivô', 5), ('3', 'Duda', 'Verde', 'Fixo', 1), ('4', 'Enzo', 'Laranja', 'Gol', 0), ('5', 'Iara', 'Roxo', 'Ala', 4), ('6', 'Léo', 'Verde', 'Ala', 2)]


def uma_ou_algumas():
    im, d = tela(1900, 960)
    lados = (('Uma', '/api/jogadores/3', 'o número, no caminho', '200 e o jogador', '404', AZUL, CLARO), ('Algumas', '/api/jogadores?time=Azul', 'o filtro, depois do ?', '200 e a lista', '200 e a lista vazia', LARANJA, LAR_CLARO))
    for i, (t, cam, onde, sim, nao, cor, claro) in enumerate(lados):
        x = 20 + i * 950
        caixa(d, x, 20, 910, 800, cor, claro, 28)
        meio(d, x + 455, 96, t, 84, cor)
        d.rounded_rectangle((x + 40, 170, x + 870, 280), 18, fill='white', outline=cor, width=5)
        d.text((x + 455, 225), cam, font=MONO(50), fill=ESCURO, anchor='mm')
        meio(d, x + 455, 322, onde, 44, ESCURO, False)
        for j, (rot, r, cr, cc) in enumerate((('Achou:', sim, VERDE, VERDE_CLARO), ('Não achou:', nao, VERMELHO if i == 0 else VERDE, VERM_CLARO if i == 0 else VERDE_CLARO))):
            y = 386 + j * 210
            d.rounded_rectangle((x + 40, y, x + 870, y + 184), 18, fill=cc, outline=cr, width=5)
            d.text((x + 76, y + 50), rot, font=F(42, False), fill=ESCURO, anchor='lm')
            meio(d, x + 455, y + 122, r, 60, cr)
    meio(d, 950, 890, 'Uma: achou ou 404. Algumas: a lista, mesmo vazia.', 58)
    salvar(im, IMG / 'uma_ou_algumas.png')


def album():
    im, d = tela(1900, 1000)
    d.rounded_rectangle((10, 10, 1890, 990), 30, fill=NEUTRO, outline=ESCURO, width=6)
    meio(d, 950, 72, 'Meu álbum do campeonato', 62)
    for i in range(8):
        x, y = 50 + (i % 4) * 456, 130 + (i // 4) * 426
        if i < 6:
            n, nome, time, pos, gols = GENTE[i]
            cor = TIMES[time]
            d.rounded_rectangle((x, y, x + 430, y + 400), 22, fill='white', outline=cor, width=7)
            d.rounded_rectangle((x, y, x + 430, y + 96), 22, fill=cor)
            d.rectangle((x, y + 60, x + 430, y + 96), fill=cor)
            d.text((x + 28, y + 50), n, font=F(66), fill='white', anchor='lm')
            d.text((x + 404, y + 50), time, font=F(42), fill='white', anchor='rm')
            d.ellipse((x + 171, y + 118, x + 259, y + 206), fill=cor)
            d.pieslice((x + 125, y + 212, x + 305, y + 372), 180, 360, fill=cor)
            meio(d, x + 215, y + 326, nome, 54)
            meio(d, x + 215, y + 372, f'{pos} · {gols} {"gol" if gols == 1 else "gols"}', 34, ESCURO, False)
        else:
            for k in range(0, 430, 34):                     # o contorno tracejado de quem falta
                d.line((x + k, y, min(x + k + 18, x + 430), y), fill=CINZA, width=5)
                d.line((x + k, y + 400, min(x + k + 18, x + 430), y + 400), fill=CINZA, width=5)
            for k in range(0, 400, 34):
                d.line((x, y + k, x, min(y + k + 18, y + 400)), fill=CINZA, width=5)
                d.line((x + 430, y + k, x + 430, min(y + k + 18, y + 400)), fill=CINZA, width=5)
            meio(d, x + 215, y + 170, str(i + 1), 110, CINZA)
            meio(d, x + 215, y + 290, 'falta', 46, CINZA, False)
    salvar(im, IMG / 'album.png')


def do_endereco_ao_metodo():
    im, d = tela(1900, 900)
    linhas = (('O pedido', ('GET /api/jogadores/', '3', ''), 'o número vem no fim'), ('A etiqueta', ('[HttpGet("', '{id}', '")]'), 'as chaves guardam o lugar dele'), ('O método', ('Buscar(', 'int id', ')'), 'o mesmo nome recebe o 3'), ('A busca', ('jogador => jogador.Id == ', 'id', ''), 'quem tem o número 3?'))
    for i, (rot, (a, b, z), s) in enumerate(linhas):
        y = 20 + i * 196
        caixa(d, 20, y, 1860, 156, AZUL if i else CINZA, 'white', 22)
        d.text((56, y + 78), rot, font=F(46), fill=AZUL if i else CINZA, anchor='lm')
        x = 330
        for k, (t, cor) in enumerate(((a, ESCURO), (b, LARANJA), (z, ESCURO))):
            if k == 1:
                w = d.textlength(t, font=MONO(54))
                d.rounded_rectangle((x - 8, y + 36, x + w + 8, y + 122), 12, fill=LAR_CLARO, outline=LARANJA, width=4)
            d.text((x, y + 78), t, font=MONO(54), fill=cor, anchor='lm')
            x += d.textlength(t, font=MONO(54))
        d.text((1850, y + 78), s, font=F(36, False), fill=ESCURO, anchor='rm')
        if i < 3:
            seta(d, (950, y + 160), (950, y + 194), LARANJA, 12)
    meio(d, 950, 850, 'O nome entre as chaves é igual ao nome no método. Trocou um, troque o outro.', 46)
    salvar(im, IMG / 'do_endereco_ao_metodo.png')


def por_partes(nome, linhas, notas, larg=1230, passo=86):
    """Um método à esquerda e, à direita, o que cada linha faz. linhas: (texto, recuo, número da nota ou 0)."""
    im, d = tela(1900, 80 + passo * len(linhas))
    caixa(d, 20, 20, larg, 40 + passo * len(linhas), ESCURO, 'white', 16, 5)
    tam = 40
    while max(rec * 56 + d.textlength(li, font=MONO(tam)) for li, rec, _ in linhas) > larg - 90:
        tam -= 1
    for i, (li, rec, n) in enumerate(linhas):
        y = 82 + i * passo
        d.text((54 + rec * 56, y), li, font=MONO(tam), fill=ESCURO, anchor='lm')
        if n:
            t, s, cor = notas[n]
            fim = 54 + rec * 56 + d.textlength(li, font=MONO(tam)) + 14
            d.line((fim, y, larg + 44, y), fill=cor, width=5)
            bola(d, larg + 74, y, n, cor, 30)
            d.text((larg + 120, y - 20), t, font=F(40), fill=cor, anchor='lm')
            d.text((larg + 120, y + 23), s, font=F(31, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / nome)


def buscar_por_partes():
    por_partes('buscar_por_partes.png', (('[HttpGet("{id}")]', 0, 1), ('public ActionResult<Jogador> Buscar(int id)', 0, 2), ('{', 0, 0), ('Jogador? achado = jogadores.FirstOrDefault(', 1, 3), ('jogador => jogador.Id == id);', 2, 0), ('if (achado == null)', 1, 4), ('{', 1, 0), ('return NotFound();', 2, 5), ('}', 1, 0), ('return Ok(achado);', 1, 6), ('}', 0, 0)),
               {1: ('O número vem no endereço', '/api/jogadores/3', LARANJA), 2: ('Devolve um código', 'e, se achou, o jogador', AZUL), 3: ('O primeiro que combina', 'ninguém combina? null, nada', AZUL), 4: ('Não achou ninguém?', 'null quer dizer "nada"', VERMELHO),
                5: ('404', 'e o método acaba aqui', VERMELHO), 6: ('200 e o jogador', 'só chega aqui quem achou', VERDE)}, 1210)


def listar_por_partes():
    por_partes('listar_por_partes.png', (('[HttpGet]', 0, 1), ('public List<Jogador> Listar(string? time)', 0, 2), ('{', 0, 0), ('if (time == null)', 1, 3), ('{', 1, 0), ('return jogadores;', 2, 4), ('}', 1, 0), ('return jogadores.Where(', 1, 5), ('jogador => jogador.Time == time).ToList();', 2, 0), ('}', 0, 0)),
               {1: ('O endereço é o da classe', '/api/jogadores', LARANJA), 2: ('O filtro vem depois do ?', '?time=Azul enche esta caixa', AZUL), 3: ('Não veio filtro?', 'a interrogação permite isso', AZUL), 4: ('A lista inteira', 'e o método acaba aqui', VERDE), 5: ('Só os que combinam', 'pode ser nenhum: lista vazia', VERDE)}, 1210)


def dois_caminhos():
    im, d = tela(1900, 940)

    def losango(x, y, t):
        d.polygon([(x, y - 110), (x + 250, y), (x, y + 110), (x - 250, y)], fill=LAR_CLARO, outline=LARANJA, width=6)
        meio(d, x, y, t, 44)

    def fim(x, y, a, b, cor, claro, w=410):
        d.rounded_rectangle((x - w // 2, y - 90, x + w // 2, y + 90), 40, fill=claro, outline=cor, width=6)
        meio(d, x, y - 26, a, 60, cor)
        meio(d, x, y + 42, b, 38, ESCURO, False)
    lados = (('Buscar uma', 'procura pelo número', 'Achou?', ('Não', '404', 'não existe', VERMELHO, VERM_CLARO), ('Sim', '200', 'e o jogador', VERDE, VERDE_CLARO), AZUL), ('Listar algumas', 'olha o que veio depois do ?', 'Veio filtro?', ('Não', '200', 'e a lista inteira', VERDE, VERDE_CLARO), ('Sim', '200', 'e os que combinam', VERDE, VERDE_CLARO), LARANJA))
    for i, (t, s, perg, nao, sim, cor) in enumerate(lados):
        x = 475 + i * 950
        meio(d, x, 60, t, 64, cor)
        d.rounded_rectangle((x - 300, 120, x + 300, 220), 14, fill='white', outline=ESCURO, width=5)
        meio(d, x, 170, s, 42, ESCURO, False)
        seta(d, (x, 224), (x, 276), ESCURO, 10)
        losango(x, 390, perg)
        for lado, (r, a, b, cc, cl) in ((-1, nao), (1, sim)):
            xf = x + lado * 225
            seta(d, (x + lado * 160, 442), (xf, 596), ESCURO, 10)
            d.text((x + lado * 288, 510), r, font=F(46), fill=ESCURO, anchor='mm')
            fim(xf, 690, a, b, cc, cl)
    d.line((950, 40, 950, 790), fill=CINZA, width=4)
    meio(d, 950, 870, 'Um filtro que não achou ninguém continua sendo 200: a resposta certa é "nenhum".', 46)
    salvar(im, IMG / 'dois_caminhos.png')


def dois_404():
    im, d = tela(1900, 820)
    lados = (('404 sem corpo', 'GET /api/jogador/3', '(vazio)', 'Ninguém atende esse endereço.', 'Confira o endereço\ne a etiqueta do método.', CINZA, NEUTRO), ('404 com corpo', 'GET /api/jogadores/99', '"title": "Not Found"', 'O método atendeu, e não achou.', 'Foi o seu return NotFound();\nEstá funcionando.', AZUL, CLARO))
    for i, (t, cam, corpo, diz, faz, cor, claro) in enumerate(lados):
        x = 20 + i * 950
        caixa(d, x, 20, 910, 780, cor, claro, 28)
        meio(d, x + 455, 92, t, 70, cor if i else ESCURO)
        d.rounded_rectangle((x + 40, 160, x + 870, 262), 18, fill='white', outline=cor, width=5)
        d.text((x + 455, 211), cam, font=MONO(50), fill=ESCURO, anchor='mm')
        d.rounded_rectangle((x + 40, 290, x + 870, 420), 18, fill=ESCURO)
        d.text((x + 455, 355), corpo, font=MONO(48), fill='white', anchor='mm')
        meio(d, x + 455, 498, diz, 50)
        meio(d, x + 455, 650, faz, 48, ESCURO, False)
    salvar(im, IMG / 'dois_404.png')


def interrogacao():
    im, d = tela(1900, 620)
    itens = (('string? time', 'O filtro pode não vir', 'GET /api/jogadores', AZUL, CLARO), ('Jogador? achado', 'Pode não achar\nninguém', 'GET /api/jogadores/99', LARANJA, LAR_CLARO), ('string? Tecnico', 'A ordem aberta ainda\nnão tem técnico', '"tecnico": null', VERDE, VERDE_CLARO))
    for i, (cod, t, ex, cor, claro) in enumerate(itens):
        x = 20 + i * 635
        caixa(d, x, 20, 590, 440, cor, claro, 26)
        w = d.textlength(cod, font=MONO(54))
        antes, depois = cod.split('?')
        xx = x + 295 - w / 2
        for p, cr in ((antes, ESCURO), ('?', VERMELHO), (depois, ESCURO)):
            d.text((xx, 100), p, font=MONO(54), fill=cr, anchor='lm')
            xx += d.textlength(p, font=MONO(54))
        meio(d, x + 295, 240, t, 46, cor)
        d.rounded_rectangle((x + 30, 340, x + 560, 430), 14, fill='white', outline=cor, width=4)
        d.text((x + 295, 385), ex, font=MONO(36), fill=ESCURO, anchor='mm')
    meio(d, 950, 540, 'A interrogação avisa: aqui pode vir null, que quer dizer "nada".', 54)
    salvar(im, IMG / 'interrogacao.png')


def codigos_de_hoje():
    im, d = tela(1900, 700)
    itens = (('200', 'Está aqui', 'A ordem, ou a lista,\nmesmo vazia', VERDE, VERDE_CLARO), ('404', 'Não existe', 'Essa ordem não há,\nou esse endereço', LARANJA, LAR_CLARO), ('400', 'Não entendi', 'abc não é número.\nBanana não é status', LARANJA, LAR_CLARO), ('500', 'Eu tropecei', 'Erro no código\nda API', VERMELHO, VERM_CLARO))
    for i, (n, t, s, cor, claro) in enumerate(itens):
        x = 20 + i * 475
        caixa(d, x, 20, 435, 480, cor, claro, 26)
        meio(d, x + 217, 126, n, 130, cor)
        meio(d, x + 217, 250, t, 54)
        meio(d, x + 217, 380, s, 40, ESCURO, False)
    for x, w, t, cor in ((20, 435, 'Tudo certo', VERDE), (495, 910, 'A vez é de quem pediu', LARANJA), (1445, 435, 'A vez é nossa', VERMELHO)):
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
    fichas = ((0, 0, 'Digita', ('pull', 'ordens e a busca', 'push'), AZUL), (0, 1, 'Dita e confere', ('com a tabela', 'de rotas na mão', ''), CINZA), (1, 0, 'Dita e confere', ('com o código', 'do campeonato', ''), CINZA), (1, 1, 'Digita', ('pull', 'o filtro', 'push'), LARANJA), (2, 0, 'Os pedidos', ('pull', 'o arquivo .http', 'push'), AZUL), (2, 1, 'Os papéis', ('rotas e quadro', 'pull', 'push'), LARANJA))
    for col, lin, t, itens, cor in fichas:
        x, y = 300 + col * 530, 136 + lin * 350
        d.rounded_rectangle((x, y, x + 490, y + 268), 20, fill='white', outline=cor, width=6 if cor != CINZA else 4)
        meio(d, x + 245, y + 48, t, 48, cor if cor != CINZA else ESCURO)
        for k, it in enumerate(itens):
            if it in ('pull', 'push'):
                d.text((x + 245, y + 114 + k * 56), 'git ' + it, font=MONO(42), fill=cor, anchor='mm')
            else:
                meio(d, x + 245, y + 114 + k * 56, it, 42, ESCURO, False)
    meio(d, 950, 850, 'Quem vai começar a digitar faz o pull. Quem termina faz o push.', 50)
    salvar(im, IMG / 'revezamento.png')


# ---------------------------------------------------------------- PDF
TIRAS = ['return Ok(achado);', '[HttpGet("id")]', 'if (achado == null)', 'public ActionResult<Jogador> Buscar(int id)', 'return jogadores;', '[HttpGet("{id}")]', 'return NotFound();', 'Jogador? achado = jogadores.FirstOrDefault(jogador => jogador.Id == id);', 'if (achado != null)']
LETRAS = 'ABCDEFGHI'                                        # a montagem certa: F, D, H, C, G, A. Sobram B, E e I


def kit_do_metodo(nav):
    css = """@page { size: A4 landscape; margin: 0 } * { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } section { width: 297mm; height: 209.5mm; overflow: hidden; break-after: page; padding: 9mm 11mm } section:last-child { break-after: auto }
    h1 { font-size: 17pt; margin: 0 0 1.5mm; color: #0B4F9C } p { font-size: 12.5pt; margin: 0 0 3mm } .tira { border: 1.5px dashed #59636e; width: 246mm; height: 17mm; display: flex; align-items: center; gap: 5mm; padding: 0 4mm; margin-bottom: 1.8mm; background: white }
    .tira b { width: 10mm; height: 10mm; border-radius: 50%; background: #0B4F9C; color: white; display: flex; align-items: center; justify-content: center; font-size: 14pt; flex: none } code { font-family: Consolas, monospace; font-size: 15pt; white-space: pre }
    .lugar { border: 2px solid #8c959f; border-radius: 8px; height: 18mm; display: flex; align-items: center; gap: 4mm; padding: 0 4mm; color: #59636e; font-size: 13pt; margin: .8mm 0 } .lugar b { font-size: 17pt; color: #B05200 } .r1 { margin-left: 13mm } .r2 { margin-left: 26mm } .ch { font-family: Consolas, monospace; font-size: 17pt; line-height: 7mm; height: 7mm }"""
    esc = html.escape
    tiras = ''.join(f'<div class="tira"><b>{LETRAS[i]}</b><code>{esc(t)}</code></div>' for i, t in enumerate(TIRAS))
    lugar = lambda n, t, r='': f'<div class="lugar {r}"><b>{n}</b>{t}</div>'
    ch = lambda t, r='': f'<div class="ch {r}">{t}</div>'
    tab = (lugar(1, 'a etiqueta: que pedido este método atende?') + lugar(2, 'o nome do método, o que ele recebe e o que ele devolve') + ch('{') + lugar(3, 'procura o jogador que tem esse número', 'r1') + lugar(4, 'não achou ninguém?', 'r1') + ch('{', 'r1') + lugar(5, 'a resposta de quem não achou', 'r2') + ch('}', 'r1') + lugar(6, 'a resposta de quem achou', 'r1') + ch('}'))
    pag = nav.new_page(viewport={'width': 1123, 'height': 794}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><section><h1>Kit do método — as tiras (recorte nas linhas tracejadas)</h1><p>São nove tiras. Seis montam o método que busca <b>um</b> jogador. <b>Três sobram.</b></p>{tiras}</section>'
                    f'<section><h1>Kit do método — o tabuleiro</h1><p>Ponha uma tira em cada lugar, de cima para baixo. Leia em voz alta quando terminar.</p>{tab}</section>')
    sem_estouro(pag, 'section, .tira, .lugar')
    ATV.mkdir(parents=True, exist_ok=True)
    (c.DOC / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Kit_do_Metodo_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('kit_tiras', 'kit_tabuleiro')):
        pag.screenshot(path=str(c.DOC / 'img' / f'{n}.png'), full_page=True, clip={'x': 0, 'y': i * 791.8, 'width': 1123, 'height': 791})
    pag.close()
    print('kit do método: 9 tiras e o tabuleiro')


if __name__ == '__main__':
    quais = sys.argv[1:] or ('figuras', 'pdf')
    f13.IMG = IMG
    f11.c = c                                               # salvar() mostra o caminho a partir da pasta desta aula
    IMG.mkdir(parents=True, exist_ok=True)
    if 'figuras' in quais:
        for f in (uma_ou_algumas, album, do_endereco_ao_metodo, buscar_por_partes, listar_por_partes, dois_caminhos, dois_404, interrogacao, codigos_de_hoje, revezamento):
            f()
    if 'pdf' in quais:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            kit_do_metodo(nav)
            nav.close()
