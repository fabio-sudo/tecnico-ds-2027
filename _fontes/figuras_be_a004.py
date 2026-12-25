# -*- coding: utf-8 -*-
"""Figuras da Aula 4 de Back-End: a lista aberta e a lista fechada, as partes da lista, o quadro e o código, a ficha dentro da ficha,
o caminho do status, as gavetas do projeto, as partes de um arquivo e as cartas da AT02.

Os valores são os de codigo_be_a004.py.
Uso: python figuras_be_a004.py
"""
import shutil

from PIL import Image, ImageDraw

import figuras_a013 as f13
import figuras_be_a002 as f2
from codigo_be_a001 import UC
from codigo_be_a004 import AT04_PRONTA, AULA, POSICAO
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO, ficha, tracejado
from figuras_be_a002 import acoes, seta_h
from figuras_be_a003 import VERM_CLARO, cadeado, sinal

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
LUGARES = [('Disponível', AZUL, CLARO), ('Em andamento', LARANJA, LAR_CLARO), ('Concluída', VERDE, VERDE_CLARO)]
MISSOES = [('Resgatar o gato', 'Lia'), ('Abrir o portão', 'Theo'), ('Achar o mapa', 'Kai'), ('Acordar o dragão', 'Lia')]


def caixa(d, x, y, w, h, t, cor, fundo='white', fonte=None, larg=6):
    d.rounded_rectangle((x, y, x + w, y + h), 18, fill=fundo, outline=cor, width=larg)
    d.text((x + w / 2, y + h / 2), t, font=fonte or F(38), fill=ESCURO, anchor='mm')


def aberta_e_fechada():
    im = Image.new('RGB', (1800, 640), 'white')
    d = ImageDraw.Draw(im)
    d.text((430, 44), 'Texto: qualquer coisa entra', font=F(40), fill=VERMELHO, anchor='mm')
    d.text((1350, 44), 'Lista fechada: só o que está nela', font=F(40), fill=VERDE, anchor='mm')
    for i, (t, ok) in enumerate((('"Gol"', True), ('"gol"', False), ('"goleiro"', False), ('"Batata"', False))):
        y = 150 + i * 112
        caixa(d, 40, y - 42, 330, 84, t, VERDE if ok else VERMELHO, VERDE_CLARO if ok else VERM_CLARO, MONO(44))
        seta_h(d, 390, 500, y, VERDE if ok else VERMELHO)
    d.rounded_rectangle((520, 108, 850, 528), 24, fill='white', outline=CINZA, width=7)
    for i, t in enumerate(('Posicao', '= texto')):
        d.text((685, 280 + i * 66), t, font=MONO(48), fill=ESCURO, anchor='mm')
    d.text((440, 590), 'O programa aceita os quatro, sem avisar.', font=F(34, False), fill=ESCURO, anchor='mm')
    d.line((910, 90, 910, 610), fill='#B8C2CF', width=4)
    d.rounded_rectangle((960, 108, 1420, 528), 24, fill='white', outline=VERDE, width=7)
    d.rounded_rectangle((960, 108, 1420, 190), 24, fill=VERDE)
    d.rectangle((960, 160, 1420, 190), fill=VERDE)
    d.text((1190, 150), 'PosicaoEmCampo', font=F(40), fill='white', anchor='mm')
    for i, t in enumerate(('Gol', 'Defesa', 'Meio', 'Ataque')):
        d.text((1010, 238 + i * 74), t, font=MONO(48), fill=ESCURO, anchor='lm')
    caixa(d, 1480, 270, 280, 84, 'Batata', VERMELHO, VERM_CLARO, MONO(44))
    sinal(d, 1620, 420, 84, False)
    d.text((1350, 590), 'Fora da lista, o programa nem começa.', font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'lista_aberta_e_fechada.png')


def partes_da_lista():
    linhas = POSICAO.rstrip().split('\n')
    f2.anotado(linhas, {0: ('A palavra enum e o nome da lista', AZUL), 2: ('Um valor por linha, com vírgula', LARANJA), 5: ('O último vai sem vírgula', VERDE)},
               IMG / 'partes_da_lista.png', 760, 1500, tam=46, nota=36)


def cartao(d, x, y, w, h, nome, heroi, cor, tam=34):
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill='white', outline=cor, width=6)
    d.text((x + w / 2, y + h * .36), nome, font=F(tam), fill=ESCURO, anchor='mm')
    d.text((x + w / 2, y + h * .74), heroi, font=F(int(tam * .85), False), fill=CINZA, anchor='mm')


def quadro_e_codigo():
    im = Image.new('RGB', (1700, 700), 'white')
    d = ImageDraw.Draw(im)
    for i, ((lugar, cor, fundo), cod, (nome, heroi)) in enumerate(zip(LUGARES, ('Disponivel', 'EmAndamento', 'Concluida'), (MISSOES[1], MISSOES[2], MISSOES[0]))):
        x = 30 + i * 560
        d.rounded_rectangle((x, 20, x + 520, 430), 24, fill=fundo, outline=cor, width=7)
        d.text((x + 260, 70), lugar, font=F(44), fill=cor, anchor='mm')
        cartao(d, x + 60, 150, 400, 180, nome, heroi, cor, 42)
        d.line((x + 260, 440, x + 260, 520), fill=cor, width=9)
        d.polygon([(x + 260, 545), (x + 236, 511), (x + 284, 511)], fill=cor)
        caixa(d, x + 40, 560, 440, 100, cod, cor, fonte=MONO(48))
    salvar(im, IMG / 'quadro_e_codigo.png')


def ficha_dentro_da_ficha():
    im = Image.new('RGB', (1700, 610), 'white')
    d = ImageDraw.Draw(im)
    h = ficha(d, 40, 30, 'gato  (Missao)', [('Nome', 'Resgatar o gato'), ('Heroi', ''), ('Status', 'EmAndamento')], w=760, lh=90, tam=38, cor=LARANJA)
    y = 30 + 74 + 10 + 90 + 45
    d.ellipse((376, y - 18, 412, y + 18), fill=AZUL)
    d.line((394, y, 860, y), fill=AZUL, width=9)
    seta_h(d, 850, 1010, y, AZUL)
    ficha(d, 1020, 120, 'lia  (Personagem)', [('Nome', 'Lia'), ('Nivel', '5')], w=640, lh=90, tam=38)
    d.text((40, 480), 'gato.Heroi.Nome', font=MONO(56), fill=ESCURO, anchor='lm')
    d.text((40, 556), 'Da missão, vá à pessoa. Da pessoa, pegue o nome.', font=F(38, False), fill=ESCURO, anchor='lm')
    seta_h(d, 560, 700, 480, ESCURO)
    d.text((725, 480), 'Lia', font=F(56), fill=AZUL, anchor='lm')
    salvar(im, IMG / 'ficha_dentro_da_ficha.png')


def caminho_do_status():
    im = Image.new('RGB', (1800, 520), 'white')
    d = ImageDraw.Draw(im)
    for i, ((t, cor, fundo), x) in enumerate(zip((('Aberta',) + LUGARES[0][1:], LUGARES[1], LUGARES[2]), (30, 720, 1410))):
        d.rounded_rectangle((x, 60, x + 360, 190), 60, fill=fundo, outline=cor, width=8)
        d.text((x + 180, 125), t, font=F(46), fill=ESCURO, anchor='mm')
    for x0, x1, t in ((400, 710, 'Iniciar(tecnico)'), (1090, 1400, 'Concluir()')):
        seta_h(d, x0, x1, 125, ESCURO)
        d.text(((x0 + x1) / 2 - 8, 76), t, font=MONO(32), fill=ESCURO, anchor='mm')
    d.arc((210, 0, 1590, 400), 4, 176, fill=VERMELHO, width=8)
    sinal(d, 900, 396, 96, False)
    d.text((900, 494), 'Pular direto para o fim: recusado, fora de hora', font=F(36), fill=VERMELHO, anchor='mm')
    salvar(im, IMG / 'caminho_do_status.png')


def gavetas():
    """O projeto como um armário: cada pasta é uma gaveta, cada arquivo tem uma classe ou uma lista."""
    im = Image.new('RGB', (1800, 760), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 1060, 740), 26, fill=CLARO, outline=ESCURO, width=7)
    d.text((540, 66), 'AT04_QuadroDeMissoes', font=F(42), fill=ESCURO, anchor='mm')
    for y, h, nome, arqs, cor, fundo in ((120, 230, 'Missoes', ('Missao.cs', 'StatusDaMissao.cs'), LARANJA, LAR_CLARO), (380, 170, 'Personagens', ('Personagem.cs',), VERDE, VERDE_CLARO)):
        d.rounded_rectangle((60, y, 1020, y + h), 20, fill=fundo, outline=cor, width=6)
        d.rounded_rectangle((90, y + h / 2 - 34, 370, y + h / 2 + 34), 14, fill=cor)
        d.text((230, y + h / 2), nome, font=F(38), fill='white', anchor='mm')
        for i, a in enumerate(arqs):
            caixa(d, 430, y + 26 + i * 94, 550, 78 if len(arqs) > 1 else 116, a, CINZA, fonte=MONO(40), larg=4)
    caixa(d, 60, 590, 960, 110, 'Program.cs', AZUL, fonte=MONO(44))
    d.text((1110, 90), 'Uma gaveta para cada assunto', font=F(38), fill=ESCURO, anchor='lm')
    d.text((1110, 150), 'Um arquivo para cada classe', font=F(34, False), fill=ESCURO, anchor='lm')
    d.text((1110, 200), 'e para cada lista.', font=F(34, False), fill=ESCURO, anchor='lm')
    d.text((1110, 330), 'O programa abre as gavetas', font=F(38), fill=AZUL, anchor='lm')
    d.text((1110, 390), 'com using, na primeira linha:', font=F(34, False), fill=ESCURO, anchor='lm')
    d.rounded_rectangle((1110, 440, 1780, 700), 18, fill=CLARO)
    for i, t in enumerate(('using', '  AT04_QuadroDeMissoes.Missoes;', 'using', '  AT04_QuadroDeMissoes.Personagens;')):
        d.text((1126, 480 + i * 58), t, font=MONO(33), fill=AZUL if t == 'using' else ESCURO, anchor='lm')
    salvar(im, IMG / 'gavetas_do_projeto.png')


def partes_do_arquivo():
    linhas = AT04_PRONTA['Missoes/Missao.cs'].split('\n')[:9] + ['', '        ...', '    }', '}']
    f2.anotado(linhas, {0: ('1. Abre a outra gaveta', AZUL), 2: ('2. O endereço: projeto.pasta', LARANJA), 4: ('3. public: as outras gavetas enxergam', VERDE)},
               IMG / 'partes_do_arquivo.png', 1370, 2200, tam=40, lh=62, nota=38)


PEDIDOS = [('Lia sai para resgatar o gato.', 'Comece “Resgatar o gato”.'), ('O portão já abriu!', 'Termine “Abrir o portão”.'), ('O gato está em casa.', 'Termine “Resgatar o gato”.'),
           ('O mapa está quase pronto.', 'Ponha “Achar o mapa” em “Quase pronta”.'), ('Theo pegou as chaves.', 'Comece “Abrir o portão”.'), ('O gato fugiu de novo.', 'Comece “Resgatar o gato”.'),
           ('Kai viu uma pista.', 'Comece “Achar o mapa”.'), ('Ninguém quer o dragão.', 'Ponha “Acordar o dragão” em “Cancelada”.'), ('Theo girou a chave.', 'Termine “Abrir o portão”.'),
           ('Só uma pergunta.', 'Quantas missões estão em andamento?')]


def quebra(d, t, fonte, larg):
    linhas = ['']
    for p in t.split():
        nova = (linhas[-1] + ' ' + p).strip()
        if d.textlength(nova, font=fonte) > larg and linhas[-1]:
            linhas.append(p)
        else:
            linhas[-1] = nova
    return linhas


def cartas():
    """Página 1: o quadro (paisagem, na folha em pé). Página 2: os quatro cartões e as regras. Página 3: os dez pedidos."""
    L, A = 1654, 2339
    im = Image.new('RGB', (A, L), 'white')
    d = ImageDraw.Draw(im)
    d.text((A / 2, 60), 'AT02 · O quadro de missões · uma folha por grupo · não recorte', font=F(34, False), fill=CINZA, anchor='mm')
    for i, (t, cor, fundo) in enumerate(LUGARES):
        x = 62 + i * 745
        d.rounded_rectangle((x, 110, x + 725, L - 70), 34, fill='white', outline=cor, width=10)
        d.rounded_rectangle((x, 110, x + 725, 250), 34, fill=cor)
        d.rectangle((x, 210, x + 725, 250), fill=cor)
        d.text((x + 362, 182), t, font=F(70), fill='white', anchor='mm')
    paginas = [im.rotate(90, expand=True)]
    quadro = im
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · Os cartões e as regras · uma folha por grupo · recorte na linha tracejada', font=F(32, False), fill=CINZA, anchor='mm')
    cw, ch, topo = 765, 420, 110
    for i, (nome, heroi) in enumerate(MISSOES):
        x, y = 62 + (i % 2) * cw, topo + (i // 2) * ch
        cartao(d, x + 40, y + 40, cw - 80, ch - 80, nome, 'Quem faz: ' + heroi, LARANJA, 62)
    tracejado(d, [62 + cw], [topo + ch], (62, topo, 62 + 2 * cw, topo + 2 * ch))
    tracejado(d, [], [topo + 2 * ch], (62, topo, L - 62, A))
    x, w, y0 = 100, L - 200, 1030
    d.rounded_rectangle((x, y0, x + w, 2230), 30, fill='white', outline=AZUL, width=10)
    d.rounded_rectangle((x, y0, x + w, y0 + 140), 30, fill=AZUL)
    d.rectangle((x, y0 + 100, x + w, y0 + 140), fill=AZUL)
    d.text((L / 2, y0 + 70), 'As regras do quadro', font=F(64), fill='white', anchor='mm')
    for i, (t1, t2) in enumerate((('Os lugares', 'São três. Ninguém inventa outro.'), ('Começar', 'Só um cartão Disponível.'), ('Terminar', 'Só um cartão Em andamento.'),
                                  ('Voltar', 'Não volta. O caminho é para a frente.'), ('Lugar errado', 'Recuse e diga: “Esse lugar não existe.”'), ('Hora errada', 'Recuse e diga onde o cartão está.'))):
        y = y0 + 225 + i * 168
        d.text((x + 50, y), t1, font=F(50), fill=AZUL, anchor='lm')
        d.text((x + 440, y), t2, font=F(46, False), fill=ESCURO, anchor='lm')
        if i < 5:
            d.line((x + 50, y + 84, x + w - 50, y + 84), fill='#B8C2CF', width=3)
    paginas.append(im)
    im = Image.new('RGB', (L, A), 'white')
    d = ImageDraw.Draw(im)
    d.text((L / 2, 54), 'AT02 · Os pedidos · uma folha por grupo · recorte e empilhe na ordem, com o 1 em cima', font=F(32, False), fill=CINZA, anchor='mm')
    ch = 430
    for i, (fala, pede) in enumerate(PEDIDOS):
        x, y = 62 + (i % 2) * cw, topo + (i // 2) * ch
        d.rounded_rectangle((x + 24, y + 24, x + cw - 24, y + ch - 24), 30, fill=CLARO, outline=AZUL, width=8)
        d.ellipse((x + 50, y + 50, x + 142, y + 142), fill=AZUL)
        d.text((x + 96, y + 96), str(i + 1), font=F(50), fill='white', anchor='mm')
        d.text((x + 168, y + 96), fala, font=F(38, False), fill=CINZA, anchor='lm')
        ls = quebra(d, pede, F(50), cw - 130)
        for k, l in enumerate(ls):
            d.text((x + cw / 2, y + 255 + (k - (len(ls) - 1) / 2) * 66), l, font=F(50), fill=ESCURO, anchor='mm')
    tracejado(d, [62 + cw], [topo + k * ch for k in range(1, 5)], (62, topo, 62 + 2 * cw, topo + 5 * ch))
    paginas.append(im)
    ATV.mkdir(parents=True, exist_ok=True)
    paginas[0].save(ATV / 'Cartas_O_Quadro_de_Missoes_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    q = quadro.resize((int(A * 2339 / 1654 * .62), int(L * 2339 / 1654 * .62)))
    alto = max(q.height, 0)
    partes = [q] + [p.resize((int(L * alto / A), alto)) for p in paginas[1:]]
    lado = Image.new('RGB', (sum(p.width for p in partes) + 80, alto), 'white')
    x = 0
    for p in partes:
        lado.paste(p, (x, 0))
        x += p.width + 40
    lado.thumbnail((1700, 1700))
    salvar(lado, ATV / 'img' / 'cartas_at02.png', 200)


def planilha():
    """A aba Ordens, igual à da Aula 1."""
    destino = ATV / 'img' / 'planilha_ordens.png'
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(UC / 'Aula_001' / 'Atividades' / 'img' / 'planilha_ordens.png', destino)
    print(destino.relative_to(AULA))


if __name__ == '__main__':
    for f in (aberta_e_fechada, partes_da_lista, quadro_e_codigo, ficha_dentro_da_ficha, caminho_do_status, gavetas, partes_do_arquivo, cartas, planilha):
        f()
