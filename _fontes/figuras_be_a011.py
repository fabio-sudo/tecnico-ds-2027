# -*- coding: utf-8 -*-
"""Figuras da Aula 11 de Back-End: o jogo que esquece e o que lembra, as partes de um JSON, a ida e a volta do arquivo, as três pastas
acima, o que volta do arquivo, a ordem que vira ficha, o arquivo com erro e as seis aulas da SA2.

Uso: python figuras_be_a011.py
"""
import codigo_be_a011 as c
import figuras_a013 as f13
import figuras_be_a009 as f9
import figuras_be_a010 as f10
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_be_a001 import VERDE_CLARO, VERMELHO
from figuras_be_a003 import VERM_CLARO, sinal
from figuras_be_a010 import seta

IMG = c.AULA / 'img'
tela = f9.tela
PAPEL = '#FFFDF3'


def salvar(im, destino):
    destino.parent.mkdir(parents=True, exist_ok=True)
    f13.AULA = c.AULA
    f13.salvar(im, destino)


def caixa(d, x, y, w, h, linhas, cor=AZUL, fundo=CLARO, raio=20):
    """Linhas = ((texto, fonte, cor), ...), centralizadas na caixa."""
    d.rounded_rectangle((x, y, x + w, y + h), raio, fill=fundo, outline=cor, width=6)
    passo = h / (len(linhas) + .6)
    for i, (t, f, tinta) in enumerate(linhas):
        d.text((x + w / 2, y + passo * (i + .8)), t, font=f, fill=tinta, anchor='mm')


def folha(d, x, y, w, h, linhas, nome=None, f=None, passo=46):
    """Um arquivo: papel com o canto dobrado e o texto dentro."""
    k = 44
    d.polygon(((x, y), (x + w - k, y), (x + w, y + k), (x + w, y + h), (x, y + h)), fill=PAPEL, outline=ESCURO, width=5)
    d.polygon(((x + w - k, y), (x + w - k, y + k), (x + w, y + k)), fill='#E9E4CC', outline=ESCURO, width=5)
    for i, l in enumerate(linhas):
        d.text((x + 26, y + 46 + i * passo), l, font=f or MONO(32), fill=ESCURO, anchor='lm')
    if nome:
        d.text((x + w / 2, y + h + 34), nome, font=F(36), fill=ESCURO, anchor='mm')


def esquece_e_lembra():
    im, d = tela(1800, 860)
    pretas = lambda a, b: ((a, F(40), ESCURO), (b, F(35, False), ESCURO))
    for y, tit, cor, claro in ((90, 'Sem arquivo: o programa esquece', VERMELHO, VERM_CLARO), (520, 'Com arquivo: o programa lembra', VERDE, VERDE_CLARO)):
        d.text((20, y - 46), tit, font=F(46), fill=cor, anchor='lm')
        caixa(d, 20, y, 430, 210, pretas('Hoje', 'Bia passa para a fase 4'), cor, claro)
        d.text((900, y + 250), 'o programa fecha', font=F(34, False), fill=CINZA, anchor='mm')
        caixa(d, 1350, y, 430, 210, pretas('Amanhã', 'Bia está na fase 3' if cor == VERMELHO else 'Bia está na fase 4'), cor, claro)
        seta(d, 470, y + 105, 690, y + 105, cor, 10, 32)
        seta(d, 1110, y + 105, 1330, y + 105, cor, 10, 32)
    d.rounded_rectangle((710, 90, 1090, 300), 20, fill='white', outline='#B6BCC4', width=5)
    d.text((900, 172), 'memória', font=F(40), fill='#9AA1AA', anchor='mm')
    d.text((900, 226), 'some tudo', font=F(38, False), fill='#9AA1AA', anchor='mm')
    folha(d, 710, 510, 380, 230, ('saves.json', '"Jogador": "Bia"', '"Fase": 4'), f=MONO(34), passo=66)
    d.text((580, 590), 'grava', font=F(36), fill=VERDE, anchor='mm')
    d.text((1220, 590), 'carrega', font=F(36), fill=VERDE, anchor='mm')
    salvar(im, IMG / 'esquece_e_lembra.png')


def partes_do_json():
    im, d = tela(1800, 860)
    f = MONO(44)
    linhas = (('[', 0), ('  {', 0), ('    "Jogador": "Bia",', 1), ('    "Fase": 3,', 2), ('    "Zerado": false', 3), ('  },', 0), ('  { ... }', 0), (']', 0))
    d.rounded_rectangle((20, 30, 800, 740), 20, fill=PAPEL, outline=ESCURO, width=5)
    y0, passo = 90, 84
    for i, (t, k) in enumerate(linhas):
        y = y0 + i * passo
        if k:
            nome, valor = t.split(': ')
            w = f.getlength(nome + ': ')
            cor = (None, AZUL, LARANJA, VERDE)[k]
            d.text((60, y), nome + ':', font=f, fill=ESCURO, anchor='lm')
            d.text((60 + w, y), valor.rstrip(','), font=f, fill=cor, anchor='lm')
            if valor.endswith(','):
                d.text((60 + w + f.getlength(valor.rstrip(',')), y), ',', font=f, fill=VERMELHO, anchor='lm')
        else:
            virg = t.endswith(',')
            d.text((60, y), t.rstrip(','), font=f, fill=ESCURO, anchor='lm')
            if virg:
                d.text((60 + f.getlength(t[:-1]), y), ',', font=f, fill=VERMELHO, anchor='lm')
    notas = ((0, 'Colchetes: uma lista', ESCURO), (1, 'Chaves: um objeto', ESCURO), (2, 'Texto, sempre entre aspas duplas', AZUL), (3, 'Número, sem aspas', LARANJA),
             (4, 'true ou false. No último, sem vírgula', VERDE), (5, 'Vírgula: vem outro depois', VERMELHO))
    for i, t, cor in notas:
        y = y0 + i * passo
        d.line((60 + f.getlength(linhas[i][0]) + 24, y, 850, y), fill=cor, width=5)
        d.ellipse((842, y - 10, 862, y + 10), fill=cor)
        d.text((890, y), t, font=F(44), fill=cor, anchor='lm')
    d.text((900, 806), 'O nome do dado também vai entre aspas duplas, com dois-pontos depois.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'partes_do_json.png')


def ida_e_volta():
    im, d = tela(1800, 760)
    obj = (('lista de objetos', F(40), AZUL), ('saves', MONO(40), ESCURO))
    txt = (('um texto', F(40), LARANJA), ('[{"Jogador":...', MONO(32), ESCURO))
    for y, tit, cor in ((90, 'Gravar: do programa para o arquivo', AZUL), (460, 'Carregar: do arquivo para o programa', VERDE)):
        ida = y == 90
        d.text((20, y - 44), tit, font=F(44), fill=cor, anchor='lm')
        a, b = (obj, None) if ida else (None, obj)
        for x, quem in ((20, a), (1380, b)):
            if quem:
                caixa(d, x, y, 400, 220, quem, AZUL, CLARO)
            else:
                folha(d, x, y, 400, 220, ('saves.json', '[', '  { ... }', ']'), f=MONO(34), passo=48)
        caixa(d, 700, y, 400, 220, txt, LARANJA, LAR_CLARO)
        seta(d, 436, y + 130, 684, y + 130, cor, 10, 32)
        seta(d, 1116, y + 130, 1364, y + 130, cor, 10, 32)
        for x, t in ((560, 'Serialize' if ida else 'ReadAllText'), (1240, 'WriteAllText' if ida else 'Deserialize')):
            d.text((x, y + 78), t, font=MONO(33), fill=cor, anchor='mm')
    d.text((900, 728), 'JsonSerializer cuida do texto. File cuida do arquivo.', font=F(40), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'ida_e_volta.png')


def tres_pastas():
    im, d = tela(1800, 640)
    itens = ((0, 'AT03_JogoSalvo', 'a pasta do projeto', AZUL, CLARO), (1, 'bin', None, CINZA, '#F3F6FA'), (2, 'Debug', None, CINZA, '#F3F6FA'), (3, 'net10.0', 'o programa executa aqui', LARANJA, LAR_CLARO))
    for i, (n, nome, nota, cor, fundo) in enumerate(itens):
        x, y = 30 + n * 130, 40 + i * 140
        d.rounded_rectangle((x, y, x + 420, y + 100), 16, fill=fundo, outline=cor, width=6)
        d.text((x + 210, y + 50), nome, font=MONO(40), fill=ESCURO, anchor='mm')
        if nota:
            d.text((x + 450, y + 50), nota, font=F(40), fill=cor, anchor='lm')
        if i:
            d.line((x - 66, y - 40, x - 66, y + 50, x, y + 50), fill=CINZA, width=5)
    for k in range(3):   # do net10.0 para cima
        x, y = 1460, 500 - k * 140
        d.line((x, y, x, y - 112), fill=VERDE, width=10)
        d.polygon(((x - 24, y - 104), (x + 24, y - 104), (x, y - 140)), fill=VERDE)
        d.text((x + 50, y - 66), '../', font=MONO(48), fill=VERDE, anchor='lm')
    d.text((900, 604), '"../../../saves.json": suba três pastas e procure o saves.json', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'tres_pastas.png')


def o_que_volta():
    im, d = tela(1800, 760)
    folha(d, 20, 100, 480, 470, ('{', '  "Jogador": "Bia",', '  "Fase": 5,', '  "Zerado": false,', '  "Moedas": 10', '}'), 'saves.json', MONO(33), 74)
    d.rounded_rectangle((640, 60, 1180, 620), 24, fill=CLARO, outline=AZUL, width=7)
    d.text((910, 96), 'o construtor', font=F(44), fill=AZUL, anchor='mm')
    d.text((910, 152), 'public JogoSalvo(', font=MONO(36), fill=ESCURO, anchor='mm')
    portas = ((220, 'string jogador', True), (294, 'int fase', True), (368, 'bool zerado', True), (442, '', False))
    for y, t, ok in portas:
        if ok:
            d.rounded_rectangle((680, y - 32, 1140, y + 32), 12, fill='white', outline=VERDE, width=5)
            d.text((910, y), t, font=MONO(36), fill=ESCURO, anchor='mm')
            seta(d, 512, y, 672, y, VERDE, 8, 26)
            seta(d, 1148, y, 1330, y, VERDE, 8, 26)
        else:
            d.rounded_rectangle((680, y - 32, 1140, y + 32), 12, fill=VERM_CLARO, outline=VERMELHO, width=5)
            d.text((910, y), 'sem lugar para as moedas', font=F(34), fill=VERMELHO, anchor='mm')
            seta(d, 512, y, 672, y, VERMELHO, 8, 26)
    d.text((910, 540), ')', font=MONO(40), fill=ESCURO, anchor='mm')
    caixa(d, 1340, 100, 440, 470, (('save', F(44), AZUL), ('Bia', MONO(40), ESCURO), ('fase 5', MONO(40), ESCURO), ('False', MONO(40), ESCURO), ('0 moedas', MONO(40), VERMELHO)))
    d.text((900, 706), 'Volta do arquivo o que o construtor recebe.', font=F(48), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'o_que_volta.png')


def ordem_vira_ficha():
    im, d = tela(1800, 960)
    d.rounded_rectangle((20, 80, 600, 560), 24, fill=CLARO, outline=AZUL, width=7)
    d.text((310, 130), 'OrdemDeServico', font=F(44), fill=AZUL, anchor='mm')
    for k, (a, b) in enumerate((('Numero', '107'), ('Equipamento', 'objeto PRENSA-08'), ('Tecnico', 'Carla Dias'), ('Status', 'Em andamento'), ('Servicos', '2 serviços'))):
        d.text((50, 206 + k * 62), a, font=F(33, False), fill=CINZA, anchor='lm')
        d.text((570, 206 + k * 62), b, font=F(34), fill=ESCURO, anchor='rm')
    d.text((310, 520), 'tem regras: Iniciar, Concluir', font=F(32), fill=AZUL, anchor='mm')
    d.rounded_rectangle((760, 80, 1200, 560), 24, fill=PAPEL, outline=LARANJA, width=7)
    d.text((980, 130), 'OrdemGravada', font=F(44), fill=LARANJA, anchor='mm')
    for k, b in enumerate(('107', '"PRENSA-08"', '"Carla Dias"', 'EmAndamento', '2 serviços')):
        d.text((980, 206 + k * 62), b, font=MONO(36), fill=ESCURO, anchor='mm')
    d.text((980, 520), 'só dados', font=F(34), fill=LARANJA, anchor='mm')
    folha(d, 1370, 110, 410, 400, ('{', ' "Numero": 107,', ' "Equipamento":', '   "PRENSA-08",', ' ...', '}'), 'ordens.json', MONO(33), 60)
    d.text((680, 246), 'FazerFicha', font=F(28), fill=AZUL, anchor='mm')
    seta(d, 612, 290, 750, 290, AZUL, 9, 28)
    seta(d, 1210, 290, 1360, 290, LARANJA, 9, 28)
    d.text((20, 660), 'Na volta, a ordem é refeita com os próprios métodos:', font=F(44), fill=VERDE, anchor='lm')
    passos = (('nasce', 'new OrdemDeServico'), ('recebe os serviços', 'AdicionarServico'), ('se não está Aberta', 'Iniciar'), ('se está Concluída', 'Concluir'))
    for i, (a, b) in enumerate(passos):
        x = 20 + i * 450
        caixa(d, x, 710, 410, 170, ((a, F(38), VERDE), (b, MONO(32), ESCURO)), VERDE, VERDE_CLARO)
        if i < 3:
            seta(d, x + 414, 795, x + 448, 795, VERDE, 8, 24)
    d.text((900, 926), 'Assim, nenhuma regra da ordem é pulada.', font=F(40), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'ordem_vira_ficha.png')


def arquivo_com_erro():
    im, d = tela(1800, 640)
    folha(d, 20, 170, 300, 260, ('{', ' "Numero": 104', ' ...'), 'ordens.json', MONO(30), 60)
    caixa(d, 460, 190, 340, 200, (('try', MONO(48), AZUL), ('tente carregar', F(36, False), ESCURO)))
    seta(d, 334, 290, 450, 290, ESCURO, 9, 28)
    for y, ok, cor, claro, a, b in ((40, True, VERDE, VERDE_CLARO, 'Leu tudo', 'as dez ordens na tela'), (330, False, VERMELHO, VERM_CLARO, 'catch', 'a linha do erro, uma cópia e a vida segue')):
        sinal(d, 920, y + 110, 70, ok)
        d.line((800, 290, 860, y + 110), fill=cor, width=9)
        caixa(d, 1000, y, 780, 220, ((a, F(46) if ok else MONO(48), cor), (b, F(38, False), ESCURO)), cor, claro)
    d.text((900, 600), 'O programa não cai, e ninguém perde o que estava no arquivo.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'arquivo_com_erro.png')


def mapa():
    f10.IMG, f10.c = IMG, c
    f10.mapa(11)


if __name__ == '__main__':
    for f in (esquece_e_lembra, partes_do_json, ida_e_volta, tres_pastas, o_que_volta, ordem_vira_ficha, arquivo_com_erro, mapa):
        f()
