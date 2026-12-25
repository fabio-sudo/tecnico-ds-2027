# -*- coding: utf-8 -*-
"""Figuras da Aula 3 de Back-End: a ficha aberta e a ficha trancada, as partes da propriedade, as partes da recusa, os dois tipos de
recusa, as duas portas com a mesma regra, a ficha da máquina para completar, o desenho da BE-NP1a e as cartas da AT02.

Os valores são os de codigo_be_a003.py.
Uso: python figuras_be_a003.py
"""
from PIL import Image, ImageDraw

import figuras_a013 as f13
import figuras_be_a002 as f2
from codigo_be_a003 import AULA, P3
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO, ficha, tracejado
from figuras_be_a002 import acoes, seta_h

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
VERM_CLARO = '#FBE6E3'


def cadeado(d, x, y, lado, cor=ESCURO, aberto=False):
    """Um cadeado com o centro do corpo em (x, y)."""
    a, e = lado * 0.62, max(5, int(lado * 0.13))
    topo = y - lado * 0.95 - (lado * 0.16 if aberto else 0)
    d.arc((x - a / 2, topo, x + a / 2, topo + a), 180, 360, fill=cor, width=e)
    d.line((x - a / 2 + e / 2, topo + a / 2, x - a / 2 + e / 2, y - lado * 0.3), fill=cor, width=e)
    d.line((x + a / 2 - e / 2, topo + a / 2, x + a / 2 - e / 2, y - lado * (0.62 if aberto else 0.3)), fill=cor, width=e)
    d.rounded_rectangle((x - lado / 2, y - lado * 0.36, x + lado / 2, y + lado * 0.44), int(lado * 0.12), fill=cor)
    d.ellipse((x - lado * 0.09, y - lado * 0.08, x + lado * 0.09, y + lado * 0.1), fill='white')


def sinal(d, x, y, lado, ok):
    """Um visto (verde) ou um X (vermelho) dentro de um círculo."""
    r = lado / 2
    d.ellipse((x - r, y - r, x + r, y + r), fill=VERDE if ok else VERMELHO)
    if ok:
        d.line((x - r * .45, y, x - r * .1, y + r * .4, x + r * .5, y - r * .4), fill='white', width=int(lado * .13), joint='curve')
    else:
        d.line((x - r * .4, y - r * .4, x + r * .4, y + r * .4), fill='white', width=int(lado * .13))
        d.line((x - r * .4, y + r * .4, x + r * .4, y - r * .4), fill='white', width=int(lado * .13))


def pedido(d, x, y, w, t, cor, tam=34, h=74):
    d.rounded_rectangle((x, y - h / 2, x + w, y + h / 2), 14, fill=CLARO, outline=cor, width=4)
    d.text((x + w / 2, y), t, font=MONO(tam), fill=ESCURO, anchor='mm')


def aberta_e_trancada():
    im = Image.new('RGB', (1800, 680), 'white')
    d = ImageDraw.Draw(im)
    d.text((430, 40), 'Aula 2: todo mundo grava', font=F(38), fill=VERMELHO, anchor='mm')
    d.text((1330, 40), 'Hoje: só a própria ficha grava', font=F(38), fill=VERDE, anchor='mm')
    pedido(d, 20, 340, 320, 'ana.Gols = -5;', VERMELHO, 34)
    seta_h(d, 350, 440, 340, VERMELHO)
    ficha(d, 460, 100, 'ana', [('Nome', 'Ana'), ('Camisa', '10'), ('Gols', '-5')], w=370, cor=VERMELHO)
    cadeado(d, 645, 520, 90, CINZA, aberto=True)
    d.text((645, 610), 'Entrou.', font=F(36), fill=VERMELHO, anchor='mm')
    d.line((870, 80, 870, 640), fill='#B8C2CF', width=4)
    pedido(d, 900, 200, 350, 'ana.Gols = -5;', VERMELHO, 34)
    sinal(d, 1320, 200, 76, False)
    pedido(d, 900, 500, 350, 'ana.MarcarGol();', VERDE, 34)
    seta_h(d, 1262, 1390, 500, VERDE)
    h = ficha(d, 1400, 100, 'ana', [('Nome', 'Ana'), ('Camisa', '10'), ('Gols', '8')], w=370, cor=VERDE)
    cadeado(d, 1725, 146, 36, 'white')
    acoes(d, 1400, 100 + h - 6, 370, ['MarcarGol()'], tam=34, lh=64)
    d.text((1075, 270), 'Não existe essa porta.', font=F(32, False), fill=ESCURO, anchor='mm')
    d.text((1075, 570), 'A porta é o método.', font=F(32, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'ficha_aberta_e_trancada.png')


def partes_da_propriedade():
    im = Image.new('RGB', (1700, 520), 'white')
    d = ImageDraw.Draw(im)
    f = MONO(62)
    d.rounded_rectangle((30, 180, 1670, 300), 20, fill=CLARO)
    x, pos = 70, {}
    for t, cor in (('public ', AZUL), ('int ', ESCURO), ('Gols ', ESCURO), ('{ ', ESCURO), ('get; ', VERDE), ('private set; ', LARANJA), ('}', ESCURO)):
        w = d.textlength(t, font=f)
        d.text((x, 240), t, font=f, fill=cor, anchor='lm')
        pos[t.strip()] = (x + d.textlength(t.rstrip(), font=f) / 2, cor)
        x += w
    for k, y, linhas in (('public', 70, ['A linha é pública:', 'todo mundo enxerga']), ('get;', 70, ['Ler: todo mundo pode'])):
        cx, cor = pos[k]
        for i, l in enumerate(linhas):
            d.text((max(cx, 230), y - 20 + i * 44), l, font=F(36), fill=cor, anchor='mm')
        d.line((cx, y + (50 if len(linhas) > 1 else 14), cx, 196), fill=cor, width=6)
    cx, cor = pos['private set;']
    d.line((cx, 284, cx, 360), fill=cor, width=6)
    d.text((cx, 395), 'Gravar: só a própria ficha', font=F(36), fill=cor, anchor='mm')
    d.text((60, 460), 'Sem ponto e vírgula depois de Gols e sem ponto e vírgula depois da última chave.', font=F(32, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'partes_da_propriedade.png')


def partes_da_recusa():
    linhas = P3[P3.index('    public void TrocarCamisa'):P3.index('    public string Apresentar')].rstrip().split('\n')
    linhas = [l[4:] for l in linhas]
    f2.anotado(linhas, {2: ('1. Confere o que chegou', AZUL), 4: ('2. Recusa, diz o motivo e para aqui', VERMELHO), 7: ('3. Só guarda o que passou', VERDE)},
               IMG / 'partes_da_recusa.png', 1640, 2440, tam=44, nota=40)


def dois_nao():
    im = Image.new('RGB', (1700, 600), 'white')
    d = ImageDraw.Draw(im)
    for x, cor, fundo, tit, cod, l1, l2, l3 in (
            (30, AZUL, CLARO, 'A porta não existe', 'bia.Gols = 900;', 'O Visual Studio não deixa executar.', 'Aparece na Lista de Erros,', 'antes de o programa começar.'),
            (880, LARANJA, LAR_CLARO, 'O porteiro recusou', 'bia.TrocarCamisa(0);', 'O programa executa e para ali.', 'Aparece o motivo:', '“A camisa vai de 1 a 99.”')):
        d.rounded_rectangle((x, 20, x + 790, 570), 26, fill='white', outline=cor, width=7)
        d.rounded_rectangle((x, 20, x + 790, 110), 26, fill=cor)
        d.rectangle((x, 84, x + 790, 110), fill=cor)
        d.text((x + 395, 66), tit, font=F(46), fill='white', anchor='mm')
        d.rounded_rectangle((x + 60, 150, x + 730, 260), 18, fill=fundo)
        d.text((x + 395, 205), cod, font=MONO(50), fill=ESCURO, anchor='mm')
        if x == 30:
            cadeado(d, x + 110, 420, 110, cor)
        else:
            d.ellipse((x + 82, 330, x + 138, 386), fill=cor)
            d.rounded_rectangle((x + 60, 396, x + 160, 490), 24, fill=cor)
        for i, l in enumerate((l1, l2, l3)):
            d.text((x + 215, 340 + i * 72), l, font=F(33, x != 30 and i == 2), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'dois_jeitos_de_dizer_nao.png')


def duas_portas():
    im = Image.new('RGB', (1800, 600), 'white')
    d = ImageDraw.Draw(im)
    for y, t, rot in ((170, 'new Jogador("Bia", 0, 3)', 'A porta do nascimento: o construtor'), (440, 'bia.TrocarCamisa(0);', 'A porta do dia a dia: o método')):
        d.text((30, y - 80), rot, font=F(36), fill=ESCURO, anchor='lm')
        pedido(d, 30, y, 660, t, LARANJA, 42, 90)
        d.line((700, y, 830, y), fill=LARANJA, width=8)
        d.line((830, y, 830, 305), fill=LARANJA, width=8)
    seta_h(d, 826, 930, 305, LARANJA)
    d.rounded_rectangle((950, 200, 1290, 410), 24, fill=LAR_CLARO, outline=LARANJA, width=7)
    d.text((1120, 262), 'A regra', font=F(42), fill=LARANJA, anchor='mm')
    d.text((1120, 340), 'de 1 a 99', font=F(46), fill=ESCURO, anchor='mm')
    sinal(d, 1370, 305, 84, False)
    h = ficha(d, 1440, 120, 'bia', [('Camisa', '4'), ('Gols', '3')], w=330, lh=100, cor=VERDE)
    cadeado(d, 1605, 120 + h + 85, 80, VERDE)
    d.text((30, 560), 'Duas portas, uma regra só: o construtor chama o próprio método.', font=F(38), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'duas_portas_uma_regra.png')


def ficha_da_maquina():
    """AT05, Parte A: os dados da máquina trancados e as portas."""
    im = Image.new('RGB', (1640, 560), 'white')
    d = ImageDraw.Draw(im)
    ficha(d, 30, 30, 'Maquina', [('Nome', 'PRENSA-02'), ('Limite', '80 °C'), ('Ano', '2015'), ('Status', 'Operando'), ('Última leitura', '76 °C')], w=700, lh=78)
    cadeado(d, 684, 77, 36, 'white')
    d.text((1235, 60), 'Quem deixa cada dado mudar?', font=F(36), fill=ESCURO, anchor='mm')
    for i, (t, cor) in enumerate((('new Maquina(nome, limite, ano)', AZUL), ('RegistrarLeitura(temperatura)', LARANJA), ('EnviarParaManutencao()', VERDE), ('VoltarAOperar()', VERDE))):
        y = 150 + i * 100
        d.rounded_rectangle((860, y - 38, 1610, y + 38), 16, fill='white', outline=cor, width=6)
        d.text((890, y), t, font=MONO(38), fill=ESCURO, anchor='lm')
    d.text((1235, 535), 'O sensor mede de 0 a 150 °C.', font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, ATV / 'img' / 'ficha_da_maquina.png')


def desenho_np1a():
    """BE-NP1a: as duas classes do exemplo, no formato da ficha."""
    im = Image.new('RGB', (1500, 640), 'white')
    d = ImageDraw.Draw(im)
    h = ficha(d, 40, 30, 'Filme', [('Titulo', 'texto'), ('Minutos', '1 ou mais'), ('Nota', 'de 0 a 10')], w=640, lh=78)
    acoes(d, 40, 30 + h - 6, 640, ['Avaliar(nota)', 'Apresentar()'], tam=36, lh=70)
    h2 = ficha(d, 760, 30, 'Amigo', [('Nome', 'texto'), ('FilmesEmprestados', '0 ou mais')], w=700, lh=78, tam=31)
    acoes(d, 760, 30 + h2 - 6, 700, ['Emprestar()', 'Devolver()', 'Apresentar()'], tam=36, lh=70)
    cadeado(d, 636, 77, 36, 'white')
    cadeado(d, 1416, 77, 36, 'white')
    salvar(im, ATV / 'img' / 'desenho_np1a.png')


PEDIDOS = ['bia.MarcarGol();', 'bia.Gols = 900;', 'Console.WriteLine(bia.Gols);', 'bia.TrocarCamisa(7);', 'bia.TrocarCamisa(0);', 'bia.Camisa = 10;',
           'bia.TrocarCamisa(99);', 'bia.TrocarCamisa(100);', 'bia.Nome = "";', 'Console.WriteLine(bia.Apresentar());']


def cartas():
    """Página 1: a ficha trancada e o cartão do porteiro. Página 2: os dez pedidos, numerados. Uma folha de cada por grupo."""
    L, A = 1654, 2339
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · A ficha e o porteiro · uma folha por grupo · recorte na linha tracejada', font=F(32, False), fill=CINZA, anchor='mm')
    x, w = 150, L - 300
    h = ficha(d, x, 130, 'bia', [('Nome', 'Bia'), ('Camisa', '4'), ('Gols', '3')], w=w, lh=170, topo=150, tam=64, cor=LARANJA)
    cadeado(d, x + w - 80, 222, 70, 'white')
    for k in (1, 2):    # espaço para riscar e escrever o valor novo
        yy = 130 + 150 + 10 + k * 170 + 85
        for q in range(2 if k == 1 else 1):
            xs = x + 740 + q * 290
            seta_h(d, xs, xs + 90, yy, CINZA)
            d.rounded_rectangle((xs + 110, yy - 60, xs + 270, yy + 60), 14, fill='white', outline=CINZA, width=4)
    acoes(d, x, 130 + h - 6, w, ['MarcarGol()', 'TrocarCamisa(nova)', 'Apresentar()'], tam=56, lh=100, cor=LARANJA)
    d.text((L / 2, 1240), 'Só escreva quando o porteiro deixar.', font=F(36, False), fill=CINZA, anchor='mm')
    tracejado(d, [], [1300], (62, 100, L - 62, A - 60))
    d.rounded_rectangle((x, 1370, x + w, 2230), 30, fill='white', outline=AZUL, width=10)
    d.rounded_rectangle((x, 1370, x + w, 1510), 30, fill=AZUL)
    d.rectangle((x, 1470, x + w, 1510), fill=AZUL)
    d.text((L / 2, 1440), 'As regras do porteiro', font=F(64), fill='white', anchor='mm')
    for i, (t1, t2) in enumerate((('Ler', 'Todo mundo pode ler.'), ('Gravar direto', 'Ninguém. Essa porta não existe.'), ('MarcarGol()', 'Pode. Soma 1 e mais nada.'),
                                  ('TrocarCamisa(nova)', 'Confira o número: só de 1 a 99.'), ('Se recusar', 'Diga o motivo em voz alta.'))):
        y = 1595 + i * 130
        d.text((x + 50, y), t1, font=F(44), fill=AZUL, anchor='lm')
        d.text((x + 560, y), t2, font=F(44, False), fill=ESCURO, anchor='lm')
        if i < 4:
            d.line((x + 50, y + 65, x + w - 50, y + 65), fill='#B8C2CF', width=3)
    paginas = [im]
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · Os pedidos · uma folha por grupo · empilhe na ordem, com o 1 em cima', font=F(32, False), fill=CINZA, anchor='mm')
    cw, ch, topo = 765, 430, 110
    for i, c in enumerate(PEDIDOS):
        x, y = 62 + (i % 2) * cw, topo + (i // 2) * ch
        d.rounded_rectangle((x + 24, y + 24, x + cw - 24, y + ch - 24), 30, fill=CLARO, outline=AZUL, width=8)
        d.ellipse((x + 50, y + 50, x + 142, y + 142), fill=AZUL)
        d.text((x + 96, y + 96), str(i + 1), font=F(50), fill='white', anchor='mm')
        if len(c) > 24:
            a, b = 'Console.WriteLine(', c[len('Console.WriteLine('):]
            d.text((x + cw / 2, y + ch / 2 + 10), a, font=MONO(50), fill=ESCURO, anchor='mm')
            d.text((x + cw / 2, y + ch / 2 + 74), b, font=MONO(50), fill=ESCURO, anchor='mm')
        else:
            d.text((x + cw / 2, y + ch / 2 + 30), c, font=MONO(54 if len(c) < 22 else 44), fill=ESCURO, anchor='mm')
    tracejado(d, [62 + cw], [topo + k * ch for k in range(1, 5)], (62, topo, 62 + 2 * cw, topo + 5 * ch))
    paginas.append(im)
    ATV.mkdir(parents=True, exist_ok=True)
    paginas[0].save(ATV / 'Cartas_O_Porteiro_da_Ficha_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    lado = Image.new('RGB', (2 * L + 60, A), 'white')
    lado.paste(paginas[0], (0, 0))
    lado.paste(paginas[1], (L + 60, 0))
    lado.thumbnail((1500, 1500))
    ImageDraw.Draw(lado).line((lado.width / 2, 0, lado.width / 2, lado.height), fill='#B8C2CF', width=3)
    salvar(lado, ATV / 'img' / 'cartas_at02.png', 200)


if __name__ == '__main__':
    for f in (aberta_e_trancada, partes_da_propriedade, partes_da_recusa, dois_nao, duas_portas, ficha_da_maquina, desenho_np1a, cartas):
        f()
