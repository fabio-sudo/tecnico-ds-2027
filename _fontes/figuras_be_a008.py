# -*- coding: utf-8 -*-
"""Figuras da Aula 8 de Back-End: o que as duas classes têm de igual, o comum que sobe para a base, o objeto que nasce em duas etapas,
o teste da frase, os quatro sinais do diagrama, a lista que cabe todos, as seis aulas da SA2 e, em PDF, as placas da AT02.

Uso: python figuras_be_a008.py
"""
import math

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import codigo_be_a008 as c
import figuras_a013 as f13
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a006 import sem_estouro
from figuras_be_a007 import losango, seta_reta

ATV, IMG = c.AULA / 'Atividades', c.AULA / 'img'
f13.AULA = c.AULA
salvar = f13.salvar
AMARELO = '#FFF0B8'


def triangulo(d, x0, y0, x1, y1, tam=44, larg=7, cor=ESCURO):
    """A ligação da herança: da filha (x0, y0) para a base (x1, y1), com o triângulo vazio encostado na base."""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - tam * math.cos(a), y1 - tam * math.sin(a)
    d.line((x0, y0, bx, by), fill=cor, width=larg)
    p = [(x1, y1), (bx - tam * .58 * math.sin(a), by + tam * .58 * math.cos(a)), (bx + tam * .58 * math.sin(a), by - tam * .58 * math.cos(a))]
    d.polygon(p, fill='white')
    d.line(p + [p[0], p[1]], fill=cor, width=larg, joint='curve')


def ficha(d, x, y, w, nome, linhas, cor, tam=36, passo=54, sub=None):
    """Caixa com nome; cada linha é (texto, comum): a linha comum fica marcada de amarelo. Devolve o y do fim."""
    topo = 100 if sub else 70
    h = topo + passo * len(linhas) + 14
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill='white', outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + topo), 16, fill=cor)
    d.rectangle((x, y + topo - 20, x + w, y + topo), fill=cor)
    d.text((x + w / 2, y + (38 if sub else topo / 2)), nome, font=F(tam + 4), fill='white', anchor='mm')
    if sub:
        d.text((x + w / 2, y + 76), sub, font=F(tam - 6, False), fill='white', anchor='mm')
    for i, (t, comum) in enumerate(linhas):
        yy = y + topo + 8 + passo * i
        if comum:
            d.rectangle((x + 10, yy + 3, x + w - 10, yy + passo - 3), fill=AMARELO)
        d.text((x + 26, yy + passo / 2), t, font=MONO(tam - 2), fill=ESCURO, anchor='lm')
    return y + h


COMUM = [('Nome', True), ('Vida', True), ('ReceberDano(pontos)', True)]


def legenda(d, x, y, marca, t, w=54):
    d.rectangle((x, y - 19, x + w, y + 19), fill=AMARELO if marca else 'white', outline=CINZA, width=3)
    d.text((x + w + 18, y), t, font=F(34, False), fill=ESCURO, anchor='lm')


def duas_classes():
    im = Image.new('RGB', (1800, 620), 'white')
    d = ImageDraw.Draw(im)
    d.text((900, 44), 'Duas classes, quase o mesmo código', font=F(46), fill=ESCURO, anchor='mm')
    ficha(d, 200, 100, 600, 'Guerreiro', COMUM + [('Escudos', False), ('UsarEscudo()', False)], AZUL)
    ficha(d, 1000, 100, 600, 'Mago', COMUM + [('Mana', False), ('LancarMagia()', False)], AZUL)
    for i in range(3):
        d.text((900, 206 + 54 * i), '=', font=F(56), fill=LARANJA, anchor='mm')
    legenda(d, 480, 560, True, 'escrito duas vezes')
    legenda(d, 980, 560, False, 'só dele')
    salvar(im, IMG / 'duas_classes.png')


def o_comum_sobe():
    im = Image.new('RGB', (1800, 830), 'white')
    d = ImageDraw.Draw(im)
    fim = ficha(d, 620, 20, 560, 'Personagem', COMUM, LARANJA, sub='a classe base')
    for x, n, ls in ((40, 'Guerreiro', ('Escudos', 'UsarEscudo()')), (640, 'Mago', ('Mana', 'LancarMagia()')), (1240, 'Arqueiro', ('Flechas', 'Atirar()'))):
        ficha(d, x, 480, 520, n, [(t, False) for t in ls], AZUL)
    y = 410
    d.line((300, 480, 300, y, 1500, y, 1500, 480), fill=ESCURO, width=7)
    triangulo(d, 900, 480, 900, fim + 4, 50)
    d.text((1230, 110), 'O que é igual\nmora num lugar só.', font=F(38), fill=LARANJA, anchor='lm', spacing=10)
    d.text((900, 730), 'As classes derivadas só escrevem o que é delas.', font=F(38), fill=AZUL, anchor='mm')
    d.text((900, 786), 'O Arqueiro chegou depois, e já nasceu sabendo receber dano.', font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'o_comum_sobe.png')


def nasce_em_duas_etapas():
    im = Image.new('RGB', (1800, 700), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 24, 1130, 330), 18, fill='white', outline='#C6CFDA', width=4)
    ls = ('public Guerreiro(string nome) : base(nome)', '{', '    Escudos = 3;', '}')
    lx = MONO(38).getlength
    a = 64 + lx('public Guerreiro(string nome) ')
    d.rectangle((a - 6, 46, a + lx(': base(nome)') + 8, 102), fill=AMARELO)
    d.rectangle((64 + lx('    ') - 8, 46 + 124, 64 + lx('    Escudos = 3;') + 8, 102 + 124), fill=VERDE_CLARO)
    for i, l in enumerate(ls):
        d.text((64, 74 + 62 * i), l, font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((30, 400), 'new Guerreiro("Bruna")', font=MONO(44), fill=ESCURO, anchor='lm')
    for i, (cor, t1, t2) in enumerate(((LARANJA, 'Primeiro, a parte da base.', 'O construtor de Personagem preenche Nome e Vida.'), (VERDE, 'Depois, a parte da derivada.', 'O construtor de Guerreiro preenche Escudos.'))):
        y = 490 + i * 116
        d.ellipse((30, y - 34, 98, y + 34), fill=cor)
        d.text((64, y), str(i + 1), font=F(42), fill='white', anchor='mm')
        d.text((124, y - 22), t1, font=F(38), fill=cor, anchor='lm')
        d.text((124, y + 26), t2, font=F(32, False), fill=ESCURO, anchor='lm')
    d.rounded_rectangle((1210, 24, 1770, 676), 26, fill=VERDE_CLARO, outline=VERDE, width=7)
    d.text((1490, 78), 'Bruna, um Guerreiro', font=F(42), fill=VERDE, anchor='mm')
    d.rounded_rectangle((1250, 130, 1730, 420), 20, fill=LAR_CLARO, outline=LARANJA, width=6)
    d.text((1490, 180), 'parte Personagem', font=F(36), fill=LARANJA, anchor='mm')
    for i, t in enumerate(('Nome: "Bruna"', 'Vida: 100')):
        d.text((1290, 260 + 72 * i), t, font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((1290, 510), 'Escudos: 3', font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((1490, 610), 'É um objeto só.', font=F(38), fill=VERDE, anchor='mm')
    for x, y, n, cor in ((1250, 130, 1, LARANJA), (1210, 510, 2, VERDE)):
        d.ellipse((x - 32, y - 32, x + 32, y + 32), fill=cor)
        d.text((x, y), str(n), font=F(38), fill='white', anchor='mm')
    salvar(im, IMG / 'nasce_em_duas_etapas.png')


def teste_da_frase():
    im = Image.new('RGB', (1800, 560), 'white')
    d = ImageDraw.Draw(im)
    for i, (ok, a, meio, b, nota) in enumerate(((True, 'Todo goleiro', 'é um', 'jogador.', 'Pode herdar.'), (False, 'Todo jogador', 'é um', 'goleiro.', 'Ao contrário não vale.'),
                                                (False, 'Todo time', 'é um', 'jogador.', 'O time TEM jogadores: é uma lista.'))):
        y = 20 + i * 180
        cor, fundo = (VERDE, VERDE_CLARO) if ok else (VERMELHO, VERM_CLARO)
        d.rounded_rectangle((20, y, 1780, y + 160), 22, fill=fundo, outline=cor, width=6)
        sinal(d, 100, y + 80, 76, ok)
        x = 180
        for t, f, k in ((a, F(50), ESCURO), (meio, F(50), LARANJA), (b, F(50), ESCURO)):
            d.text((x, y + 80), t, font=f, fill=k, anchor='lm')
            x += f.getlength(t + ' ') + 6
        d.text((1010, y + 80), nota, font=F(40, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'teste_da_frase.png')


def quatro_sinais():
    im = Image.new('RGB', (1800, 760), 'white')
    d = ImageDraw.Draw(im)
    itens = (('Herança', 'é um', 'O torno é um equipamento.', ': Equipamento', LARANJA, LAR_CLARO, 'tri'),
             ('Associação', 'guarda um', 'A ordem guarda um equipamento.', 'Equipamento Equipamento', AZUL, CLARO, 'seta'),
             ('Agregação', 'guarda vários que já existiam', 'A equipe guarda técnicos.', 'List<Tecnico>', AZUL, CLARO, 'vazio'),
             ('Composição', 'guarda vários e cria cada um', 'A ordem guarda serviços.', 'List<Servico> + new', AZUL, CLARO, 'cheio'))
    for i, (nome, sig, frase, cod, cor, fundo, tipo) in enumerate(itens):
        y = 16 + i * 186
        d.rounded_rectangle((20, y, 1780, y + 170), 22, fill=fundo, outline=cor, width=6)
        yc = y + 85
        if tipo == 'tri':
            triangulo(d, 70, yc, 330, yc, 54, 8)
        elif tipo == 'seta':
            seta_reta(d, 70, yc, 330, yc, larg=8, ponta=36)
        else:
            x = losango(d, 70, yc, tipo == 'cheio', 88, 44)
            seta_reta(d, x, yc, 330, yc, larg=8, ponta=36)
        d.text((390, yc - 28), nome, font=F(46), fill=cor, anchor='lm')
        d.text((390, yc + 30), sig, font=F(34), fill=ESCURO, anchor='lm')
        d.text((960, yc - 28), frase, font=F(38, False), fill=ESCURO, anchor='lm')
        d.text((960, yc + 30), cod, font=MONO(34), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'quatro_sinais.png')


def lista_cabe_todos():
    """A lista de Equipamento guarda prensas e tornos; por ela, só se vê o que todos têm."""
    im = Image.new('RGB', (1800, 700), 'white')
    d = ImageDraw.Draw(im)
    d.text((40, 46), 'List<Equipamento> equipamentos', font=MONO(46), fill=ESCURO, anchor='lm')
    d.rounded_rectangle((20, 96, 1780, 470), 24, fill='#F3F6FA', outline=ESCURO, width=6)
    for i, (n, extra, cor) in enumerate((('PRENSA-02', 'Temperatura', AZUL), ('PRENSA-05', 'Temperatura', AZUL), ('TORNO-01', 'Rotação', VERDE), ('TORNO-02', 'Rotação', VERDE))):
        x = 56 + i * 428
        d.rounded_rectangle((x, 130, x + 404, 440), 18, fill='white', outline=cor, width=6)
        d.text((x + 202, 172), n, font=F(40), fill=cor, anchor='mm')
        d.rectangle((x + 12, 208, x + 392, 372), fill=AMARELO)
        for k, t in enumerate(('Nome', 'Ano', 'Status')):
            d.text((x + 34, 236 + k * 53), t, font=MONO(38), fill=ESCURO, anchor='lm')
        d.text((x + 34, 406), extra, font=MONO(38), fill='#A9B3C0', anchor='lm')
    legenda(d, 40, 540, True, 'O que a lista enxerga: o que todo equipamento tem.')
    d.rectangle((40, 601, 94, 639), fill='white', outline=CINZA, width=3)
    d.text((67, 620), 'x', font=F(30), fill='#A9B3C0', anchor='mm')
    d.text((112, 620), 'O que é só de um tipo: use a lista daquele tipo, prensas ou tornos.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'lista_cabe_todos.png')


def mapa():
    """As seis aulas da SA2, em degraus: hoje, a segunda."""
    im = Image.new('RGB', (1900, 760), 'white')
    d = ImageDraw.Draw(im)
    passos = (('Juntar', 'ordem com serviços,\nequipe com técnicos'), ('O comum', 'prensa e torno são\nequipamentos'), ('Do seu jeito', 'cada um responde\nà inspeção'),
              ('Perguntar', 'o que o supervisor\nquer saber'), ('Guardar', 'as ordens ficam\nno arquivo'), ('A entrega', 'o equipamento\nsurpresa'))
    for i, (t, s) in enumerate(passos):
        x, y = 30 + i * 310, 440 - i * 78
        cor, fundo = (VERDE, VERDE_CLARO) if i == 0 else (LARANJA, LAR_CLARO) if i == 1 else (AZUL, CLARO)
        d.rounded_rectangle((x, y, x + 290, 730), 20, fill=fundo, outline=cor, width=6)
        d.ellipse((x + 108, y + 18, x + 182, y + 92), fill=cor)
        d.text((x + 145, y + 55), str(i + 7), font=F(40), fill='white', anchor='mm')
        d.text((x + 145, y + 128), t, font=F(38), fill=cor, anchor='mm')
        d.multiline_text((x + 145, y + 204), s, font=F(27, False), fill=ESCURO, anchor='mm', align='center', spacing=10)
    d.text((40, 60), 'Uma oficina, muitos equipamentos', font=F(54), fill=ESCURO, anchor='lm')
    d.text((40, 122), 'SA2, em dupla: hoje, a aula 8', font=F(38, False), fill=CINZA, anchor='lm')
    salvar(im, IMG / 'seis_aulas_sa2.png')


# ---------------------------------------------------------------- AT02 — as placas
_TRI = '<svg width="230" height="90" viewBox="0 0 230 90"><line x1="8" y1="45" x2="150" y2="45" stroke="#1f2328" stroke-width="7"/><polygon points="150,10 222,45 150,80" fill="#fff" stroke="#1f2328" stroke-width="7"/></svg>'
_LOS = '<svg width="230" height="90" viewBox="0 0 230 90"><polygon points="8,45 56,18 104,45 56,72" fill="#fff" stroke="#1f2328" stroke-width="7"/><line x1="104" y1="45" x2="220" y2="45" stroke="#1f2328" stroke-width="7"/><polyline points="190,22 220,45 190,68" fill="none" stroke="#1f2328" stroke-width="7"/></svg>'
_X = '<svg width="110" height="90" viewBox="0 0 110 90"><path d="M20 10 L90 80 M90 10 L20 80" stroke="#1f2328" stroke-width="10"/></svg>'


def placas(nav):
    """Por equipe, duas folhas A4 deitadas, cortadas ao meio: três placas e o cartão com as regras."""
    placa = lambda cls, t, s, svg: f'<section class="{cls}"><h1>{t}</h1><p>{s}</p>{svg}</section>'
    regras = '''<section class="regras"><h2>As regras</h2><ol><li>O docente lê a frase com uma lacuna.</li><li>A equipe tem <b>20 segundos</b>. Todos falam.</li>
    <li>No “já”, <b>uma</b> pessoa levanta a placa. Cada frase, uma pessoa diferente.</li><li>Quem for chamado diz o motivo.</li></ol>
    <p class="dica"><b>O teste:</b> “todo ___ é um ___”. Leia nessa ordem. Ficou verdade? É UM.</p></section>'''
    html = (f'<main>{placa("um", "É UM", "todo goleiro <b>é um</b> jogador", _TRI)}{placa("tem", "TEM", "o time <b>tem</b> jogadores", _LOS)}</main>'
            f'<main>{placa("nada", "NENHUM", "nem “é um”, nem “tem”", _X)}{regras}</main>')
    css = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328; -webkit-print-color-adjust: exact } @page { size: A4 landscape; margin: 0 }
    main { width: 297mm; height: 209.5mm; display: grid; grid-template-columns: 148.5mm 148.5mm; break-after: page } main:last-child { break-after: auto }
    section { border: 1px dashed #8c959f; padding: 30mm 8mm 8mm; text-align: center; overflow: hidden; display: flex; flex-direction: column; align-items: center; justify-content: flex-start }
    h1 { margin: 14mm 0 4mm; font-size: 76pt; line-height: 1 } section p { margin: 0 0 14mm; font-size: 20pt } svg { width: 80mm; height: auto } .nada svg { width: 40mm } .nada h1 { font-size: 62pt; margin-top: 18mm }
    .um { background: #FDEFE2 } .um h1 { color: #C05A00 } .tem { background: #E8F1FB } .tem h1 { color: #0B4F9C } .nada { background: #F1F3F6 }
    .regras { text-align: left; align-items: stretch; padding: 22mm 12mm } h2 { font-size: 30pt; margin: 0 0 6mm; color: #0B4F9C } ol { margin: 0; padding-left: 9mm; font-size: 18pt; line-height: 1.35 } li { margin-bottom: 4mm }
    section .dica { margin: 8mm 0 0; padding: 5mm; border: 2px solid #E8771E; border-radius: 10px; font-size: 17pt }"""
    pag = nav.new_page(viewport={'width': 1123, 'height': 1586}, device_scale_factor=1.4)
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{html}')
    sem_estouro(pag, 'section, main')
    (ATV / 'img').mkdir(parents=True, exist_ok=True)
    pag.pdf(path=str(ATV / 'Placas_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    for i, n in enumerate(('placas_at02', 'regras_at02')):
        pag.locator('main').nth(i).screenshot(path=str(ATV / 'img' / f'{n}.png'))
    pag.close()
    print('AT02: 3 placas e o cartão das regras')


if __name__ == '__main__':
    for f in (duas_classes, o_comum_sobe, nasce_em_duas_etapas, teste_da_frase, quatro_sinais, lista_cabe_todos, mapa):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        placas(nav)
        nav.close()
