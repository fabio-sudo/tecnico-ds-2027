# -*- coding: utf-8 -*-
"""Figuras da Aula 2 de Back-End: a ficha que sabe fazer, as partes do método, quem está antes do ponto, faz ou responde, o
construtor, guardar ou calcular, a ficha da máquina para completar e as cartas da AT02.

Os valores são os de codigo_be_a002.py.
Uso: python figuras_be_a002.py
"""
from PIL import Image, ImageDraw

import figuras_a013 as f13
from codigo_be_a001 import ELENCO
from codigo_be_a002 import AULA, CONSTRUTOR, MARCAR
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO, campos_de, ficha, tracejado

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
ANA, BIA, CAIO, DUDA = ELENCO
ACOES = ['MarcarGol()', 'TrocarCamisa(nova)', 'Apresentar()']


def acoes(d, x, y, w, itens, cor=VERDE, tam=30, lh=56, titulo='Sabe fazer'):
    """A segunda parte da ficha: o que ela sabe fazer. Encosta embaixo da parte dos dados."""
    h = 58 + len(itens) * lh + 14
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=VERDE_CLARO, outline=cor, width=6)
    d.text((x + 22, y + 34), titulo, font=F(tam - 4, False), fill=CINZA, anchor='lm')
    for i, a in enumerate(itens):
        d.text((x + 22, y + 58 + i * lh + lh / 2), a, font=MONO(tam), fill=ESCURO, anchor='lm')
    return h


def ficha_viva(d, x, y, titulo, campos, w=430, cor=AZUL, itens=None, tam_a=30, **k):
    h = ficha(d, x, y, titulo, campos, w=w, cor=cor, **k)
    return h + acoes(d, x, y + h - 6, w, itens or ACOES, tam=tam_a)


def seta_h(d, x0, x1, y, cor=ESCURO):
    d.line((x0, y, x1 - 30, y), fill=cor, width=9)
    d.polygon([(x1, y), (x1 - 34, y - 24), (x1 - 34, y + 24)], fill=cor)


def ficha_que_sabe_fazer():
    im = Image.new('RGB', (1500, 700), 'white')
    d = ImageDraw.Draw(im)
    d.text((275, 44), 'Aula 1: só os dados', font=F(36), fill=AZUL, anchor='mm')
    d.text((1070, 44), 'Hoje: os dados e o que ela sabe fazer', font=F(36), fill=LARANJA, anchor='mm')
    ficha(d, 60, 100, 'Jogador', campos_de(ANA))
    seta_h(d, 560, 760, 260)
    ficha_viva(d, 830, 100, 'Jogador', campos_de(ANA), w=480, cor=LARANJA)
    d.text((60, 520), 'Os dados: atributos.', font=F(34, False), fill=ESCURO, anchor='lm')
    d.text((60, 575), 'O que sabe fazer: métodos.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'ficha_que_sabe_fazer.png')


def anotado(linhas, notas, destino, larg_cod, larg, tam=46, lh=74, nota=31):
    """Um trecho de código com uma nota ao lado de algumas linhas."""
    f, x0, y0 = MONO(tam), 60, 50
    im = Image.new('RGB', (larg, y0 + len(linhas) * lh + 50), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, larg_cod, y0 + len(linhas) * lh + 20), 20, fill=CLARO)
    for i, l in enumerate(linhas):
        y = y0 + i * lh + 24
        d.text((x0, y), l, font=f, fill=ESCURO, anchor='lm')
        if i in notas:
            t, cor = notas[i]
            xf = x0 + d.textlength(l, font=f) + 18
            d.line((xf, y, larg_cod + 30, y), fill=cor, width=5)
            d.ellipse((larg_cod + 24, y - 8, larg_cod + 40, y + 8), fill=cor)
            d.text((larg_cod + 56, y), t, font=F(nota), fill=cor, anchor='lm')
    salvar(im, destino)


def partes_do_metodo():
    linhas = ['class Jogador', '{', '    public int Gols;', ''] + MARCAR.rstrip().split('\n') + ['}']
    anotado(linhas, {2: ('O dado: um atributo', AZUL), 4: ('void: faz e não responde. O nome tem um verbo', LARANJA),
                     6: ('Gols, sem ponto: é o gol DESTA ficha', VERDE)}, IMG / 'partes_do_metodo.png', 800, 1700, nota=33)


def partes_do_construtor():
    linhas = ['class Jogador', '{', '    ...'] + CONSTRUTOR.rstrip().split('\n') + ['}']
    anotado(linhas, {3: ('Mesmo nome da classe. Sem void e sem tipo', LARANJA), 5: ('Nome, com maiúscula: o campo da ficha', AZUL),
                     6: ('camisa, com minúscula: o que chegou', VERDE)}, IMG / 'partes_do_construtor.png', 1500, 2470, tam=44, nota=41)


def antes_do_ponto():
    im = Image.new('RGB', (1700, 640), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 210, 560, 300), 14, fill=CLARO)
    t, resto = 'bia', '.MarcarGol();'
    f = MONO(52)
    d.text((56, 255), t, font=f, fill=LARANJA, anchor='lm')
    d.text((56 + d.textlength(t, font=f), 255), resto, font=f, fill=ESCURO, anchor='lm')
    d.text((30, 370), 'Quem está antes do ponto', font=F(36), fill=LARANJA, anchor='lm')
    d.text((30, 420), 'é quem trabalha.', font=F(36), fill=LARANJA, anchor='lm')
    seta_h(d, 590, 700, 255, LARANJA)
    ficha(d, 740, 90, 'bia', [('Nome', 'Bia'), ('Camisa', 4), ('Gols', '')], cor=LARANJA)
    y = 90 + 74 + 10 + 2 * 78 + 39
    d.text((930, y), '3', font=F(38), fill=CINZA, anchor='lm')
    d.line((922, y, 960, y), fill=VERMELHO, width=6)
    d.text((984, y), '4', font=F(44), fill=VERDE, anchor='lm')
    ficha(d, 1230, 90, 'ana', campos_de(ANA), cor=CINZA)
    d.text((955, 470), 'mudou', font=F(38), fill=LARANJA, anchor='mm')
    d.text((1445, 470), 'nem percebeu', font=F(38), fill=CINZA, anchor='mm')
    d.text((30, 580), 'O método foi escrito uma vez, no modelo. Cada ficha usa o método com os próprios dados.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'quem_esta_antes_do_ponto.png')


def faz_ou_responde():
    im = Image.new('RGB', (1700, 560), 'white')
    d = ImageDraw.Draw(im)
    for x, cor, fundo, tit, cod, l1, l2, sai in (
            (30, LARANJA, LAR_CLARO, 'FAZ', 'ana.MarcarGol();', 'Muda alguma coisa na ficha.', 'Não devolve nada: void.', ('Gols', '7', '8')),
            (880, VERDE, VERDE_CLARO, 'RESPONDE', 'ana.Apresentar()', 'Não muda a ficha.', 'Devolve uma resposta: string, int...', None)):
        d.rounded_rectangle((x, 20, x + 790, 530), 26, fill='white', outline=cor, width=7)
        d.rounded_rectangle((x, 20, x + 790, 110), 26, fill=cor)
        d.rectangle((x, 84, x + 790, 110), fill=cor)
        d.text((x + 395, 66), tit, font=F(48), fill='white', anchor='mm')
        d.text((x + 395, 170), cod, font=MONO(52), fill=ESCURO, anchor='mm')
        d.rounded_rectangle((x + 60, 220, x + 730, 340), 18, fill=fundo)
        if sai:
            d.text((x + 150, 280), sai[0], font=F(44, False), fill=CINZA, anchor='lm')
            d.text((x + 330, 280), sai[1], font=F(58), fill=CINZA, anchor='lm')
            seta_h(d, x + 400, x + 510, 280, cor)
            d.text((x + 540, 280), sai[2], font=F(64), fill=ESCURO, anchor='lm')
        else:
            d.text((x + 395, 280), '“10 - Ana: 8 gols”', font=F(50), fill=ESCURO, anchor='mm')
        d.text((x + 395, 400), l1, font=F(38, False), fill=ESCURO, anchor='mm')
        d.text((x + 395, 465), l2, font=F(38, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'faz_ou_responde.png')


def construtor_preenche():
    im = Image.new('RGB', (1700, 620), 'white')
    d = ImageDraw.Draw(im)
    f = MONO(46)
    partes = [('new Jogador(', ESCURO), ('"Ana"', AZUL), (', ', ESCURO), ('10', LARANJA), (', ', ESCURO), ('7', VERDE), (')', ESCURO)]
    x, centros = 50, []
    d.rounded_rectangle((30, 40, 760, 120), 14, fill=CLARO)
    for t, cor in partes:
        w = d.textlength(t, font=f)
        d.text((x, 80), t, font=f, fill=cor, anchor='lm')
        if cor != ESCURO:
            centros.append((x + w / 2, cor))
        x += w
    d.text((30, 180), 'O construtor recebe, na ordem:', font=F(32, False), fill=CINZA, anchor='lm')
    ys = [250, 340, 430]
    for (cx, cor), y, t in zip(centros, ys, ('string nome', 'int camisa', 'int gols')):
        d.rounded_rectangle((30, y - 34, 400, y + 34), 14, fill='white', outline=cor, width=5)
        d.text((56, y), t, font=MONO(38), fill=cor, anchor='lm')
    d.text((1395, 70), 'A ficha já nasce assim', font=F(38), fill=ESCURO, anchor='mm')
    ficha(d, 1150, 110, 'Jogador', campos_de(ANA), w=490, cor=LARANJA, lh=90)
    for k, ((_, cor), y) in enumerate(zip(centros, ys)):
        yf = 110 + 74 + 10 + k * 90 + 45
        d.text((440, y), ('Nome = nome;', 'Camisa = camisa;', 'Gols = gols;')[k], font=MONO(36), fill=cor, anchor='lm')
        x0 = 440 + d.textlength(('Nome = nome;', 'Camisa = camisa;', 'Gols = gols;')[k], font=MONO(36)) + 20
        d.line((x0, y, 1040, y), fill=cor, width=6)
        d.line((1040, y, 1112, yf), fill=cor, width=6)
        d.polygon([(1142, yf), (1106, yf - 20), (1106, yf + 20)], fill=cor)
    d.text((30, 560), 'Faltou um valor? O Visual Studio não deixa executar.', font=F(38), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'construtor_preenche.png')


def guardar_ou_calcular():
    im = Image.new('RGB', (1700, 560), 'white')
    d = ImageDraw.Draw(im)
    d.text((400, 40), 'O aviso foi guardado', font=F(38), fill=VERMELHO, anchor='mm')
    d.text((1290, 40), 'O aviso é calculado', font=F(38), fill=VERDE, anchor='mm')
    h = ficha(d, 90, 90, 'Mochila', [('PesoMaximo', '20 kg'), ('Peso', '27 kg'), ('Aviso', 'tudo certo')], w=620, cor=VERMELHO)
    d.text((400, 90 + h + 45), 'O peso mudou. O aviso ficou velho.', font=F(34, False), fill=ESCURO, anchor='mm')
    h = ficha(d, 980, 90, 'Mochila', [('PesoMaximo', '20 kg'), ('Peso', '27 kg')], w=620, cor=VERDE)
    acoes(d, 980, 90 + h - 6, 620, ['CalcularAviso()'], tam=36, lh=60)
    d.text((1290, 515), '27 é mais que 20: “pesada demais”', font=F(34, False), fill=ESCURO, anchor='mm')
    d.line((850, 70, 850, 520), fill='#B8C2CF', width=4)
    salvar(im, IMG / 'guardar_ou_calcular.png')


def ficha_da_maquina():
    """AT05, Parte A: a ficha nova da máquina, com os quatro pedidos do supervisor."""
    im = Image.new('RGB', (1640, 560), 'white')
    d = ImageDraw.Draw(im)
    h = ficha(d, 30, 30, 'Maquina', [('Nome', 'PRENSA-08'), ('Limite', '70 °C'), ('Ano', '2012'), ('Status', 'Operando'), ('Última leitura', '90 °C')], w=700, lh=78)
    acoes(d, 860, 30, 750, ['RegistrarLeitura(temperatura)', 'CalcularSituacao()', 'EnviarParaManutencao()', '______________________'], tam=36, lh=78)
    d.text((1235, 470), 'O último nome é você que escolhe.', font=F(34, False), fill=ESCURO, anchor='mm')
    d.line((730, 220, 860, 220), fill=CINZA, width=6)
    salvar(im, ATV / 'img' / 'ficha_da_maquina.png')


CHAMADAS = ['bia.MarcarGol();', 'ana.Apresentar();', 'duda.MarcarGol();', 'caio.TrocarCamisa(9);', 'ana.MarcarGol();', 'MarcarGol();',
            'bia.Apresentar();', 'Jogador.MarcarGol();', 'caio.Apresentar();', 'duda.TrocarCamisa();']


def cartas():
    """Página 1: as quatro fichas que sabem fazer. Página 2: as dez chamadas, numeradas. Uma folha de cada por grupo."""
    L, A = 1654, 2339
    paginas = []
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · As fichas · uma folha por grupo · recorte nas linhas tracejadas', font=F(32, False), fill=CINZA, anchor='mm')
    cw, ch, topo = 765, 1080, 110
    for i, e in enumerate(ELENCO):
        x, y = 62 + (i % 2) * cw + 34, topo + (i // 2) * ch + 34
        w = cw - 68
        h = ficha(d, x, y, e[0].lower(), [('Nome', e[0]), ('Camisa', e[1]), ('Gols', e[2])], w=w, lh=140, topo=120, tam=50, cor=LARANJA)
        for k in (1, 2):    # espaço para riscar e escrever o valor novo
            yy = y + 120 + 10 + k * 140 + 70
            seta_h(d, x + 440, x + 510, yy, CINZA)
            d.rounded_rectangle((x + 530, yy - 46, x + 662, yy + 46), 12, fill='white', outline=CINZA, width=4)
        acoes(d, x, y + h - 6, w, ['MarcarGol()', 'TrocarCamisa(nova)', 'Apresentar()'], tam=48, lh=100)
        d.text((x + w / 2, y + ch - 100), 'Só responda quando chamarem o seu nome.', font=F(29, False), fill=CINZA, anchor='mm')
    tracejado(d, [62 + cw], [topo + ch], (62, topo, 62 + 2 * cw, topo + 2 * ch))
    paginas.append(im)
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · As chamadas · uma folha por grupo · empilhe na ordem, com a 1 em cima', font=F(32, False), fill=CINZA, anchor='mm')
    ch = 430
    for i, c in enumerate(CHAMADAS):
        x, y = 62 + (i % 2) * cw, topo + (i // 2) * ch
        d.rounded_rectangle((x + 24, y + 24, x + cw - 24, y + ch - 24), 30, fill=CLARO, outline=AZUL, width=8)
        d.ellipse((x + 50, y + 50, x + 142, y + 142), fill=AZUL)
        d.text((x + 96, y + 96), str(i + 1), font=F(50), fill='white', anchor='mm')
        d.text((x + cw / 2, y + ch / 2 + 30), c, font=MONO(56 if len(c) < 18 else 50), fill=ESCURO, anchor='mm')
    tracejado(d, [62 + cw], [topo + k * ch for k in range(1, 5)], (62, topo, 62 + 2 * cw, topo + 5 * ch))
    paginas.append(im)
    ATV.mkdir(parents=True, exist_ok=True)
    paginas[0].save(ATV / 'Cartas_A_Ficha_que_Responde_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    lado = Image.new('RGB', (2 * L + 60, A), 'white')
    lado.paste(paginas[0], (0, 0))
    lado.paste(paginas[1], (L + 60, 0))
    lado.thumbnail((1500, 1500))
    ImageDraw.Draw(lado).line((lado.width / 2, 0, lado.width / 2, lado.height), fill='#B8C2CF', width=3)
    salvar(lado, ATV / 'img' / 'cartas_at02.png', 200)


if __name__ == '__main__':
    for f in (ficha_que_sabe_fazer, partes_do_metodo, partes_do_construtor, antes_do_ponto, faz_ou_responde, construtor_preenche, guardar_ou_calcular, ficha_da_maquina, cartas):
        f()
