# -*- coding: utf-8 -*-
"""Figuras da Aula 14 de LOG: do vetor ao arquivo, o texto que cresce, o método por dentro, a média que mente, onde fica o
relatório, e as cartas da caixa misteriosa (AT02).

Os valores são os dos programas de codigo_a014.py; as respostas das caixas vêm das execuções (build/a014/execucoes.json).
Uso: python figuras_a014.py
"""
import json
import re

from PIL import Image, ImageDraw

import figuras_a013 as f13
from codigo_a014 import AULA, BUILD, CAIXAS, GRAVAR
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a012 import LAR_CLARO
from figuras_a013 import papel, seta

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA      # salvar mostra o caminho a partir desta aula
salvar = f13.salvar


def vetor_vira_arquivo():
    linhas = re.findall(r'sumula\[\d\] = "(.*)";', GRAVAR)
    lh, topo = 84, 130
    im = Image.new('RGB', (1760, topo + 4 * lh + 60), 'white')
    d = ImageDraw.Draw(im)
    d.text((106, topo - 54), 'sumula', font=MONO(40), fill=ESCURO, anchor='lm')
    for i, l in enumerate(linhas):
        y = topo + i * lh
        d.text((66, y + lh / 2), str(i), font=F(44), fill=LARANJA, anchor='mm')
        d.rectangle((106, y, 746, y + lh), fill=CLARO, outline=AZUL, width=4)
        d.text((130, y + lh / 2), l, font=MONO(32), fill=ESCURO, anchor='lm')
    seta(d, 776, 1110, topo + 2 * lh, 'File.WriteAllLines')
    papel(d, 1140, topo - 20, 590, 4 * lh + 40, 'sumula.txt')
    for i, l in enumerate(linhas):
        d.text((1166, topo + i * lh + lh / 2), l, font=MONO(32), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'vetor_vira_arquivo.png')


def texto_que_cresce():
    im = Image.new('RGB', (1500, 520), 'white')
    d = ImageDraw.Draw(im)
    d.text((40, 50), 'volta', font=F(34), fill=CINZA, anchor='lm')
    d.text((240, 50), 'linha', font=MONO(38), fill=ESCURO, anchor='lm')
    antes, partes = 'Time Azul:', ['', '  25', '  23', '  27']
    f = MONO(46)
    for k, p in enumerate(partes):
        y = 90 + k * 104
        d.text((40, y + 42), 'começo' if k == 0 else f'i = {k - 1}', font=F(36), fill=LARANJA, anchor='lm')
        d.rectangle((240, y, 1460, y + 84), fill=CLARO, outline=AZUL, width=4)
        d.text((264, y + 42), antes, font=f, fill=ESCURO, anchor='lm')
        if p:
            x = 264 + d.textlength(antes, font=f)
            d.rectangle((x + 4, y + 8, x + d.textlength(p, font=f) + 4, y + 76), fill=LAR_CLARO)
            d.text((x, y + 42), p, font=f, fill=LARANJA, anchor='lm')
        antes += p
    salvar(im, IMG / 'texto_que_cresce.png')


def metodo_maquina():
    im = Image.new('RGB', (1720, 600), 'white')
    d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 560, 1160, 150, 450
    d.rounded_rectangle((x0, y0, x1, y1), 34, fill=ESCURO)
    d.text(((x0 + x1) / 2, y0 + 62), 'CalcularPontos', font=F(54), fill='white', anchor='mm')
    d.text(((x0 + x1) / 2, y0 + 158), 'vitorias × 3', font=MONO(42), fill='#CFE3F5', anchor='mm')
    d.text(((x0 + x1) / 2, y0 + 222), '+ empates', font=MONO(42), fill='#CFE3F5', anchor='mm')
    for y, nome, v in ((230, 'vitorias', '5'), (370, 'empates', '2')):
        d.rectangle((60, y - 46, 176, y + 46), fill=CLARO, outline=AZUL, width=6)
        d.text((118, y), v, font=F(60), fill=AZUL, anchor='mm')
        d.line((196, y, x0 - 26, y), fill=AZUL, width=9)
        d.polygon([(x0 - 4, y), (x0 - 38, y - 22), (x0 - 38, y + 22)], fill=AZUL)
        d.text((360, y - 34), nome, font=MONO(36), fill=ESCURO, anchor='mm')
    d.line((x1 + 4, 300, 1450, 300), fill=LARANJA, width=9)
    d.polygon([(1478, 300), (1444, 278), (1444, 322)], fill=LARANJA)
    d.text((1310, 262), 'return', font=MONO(38), fill=ESCURO, anchor='mm')
    d.rectangle((1500, 238, 1660, 362), fill=LAR_CLARO, outline=LARANJA, width=7)
    d.text((1580, 300), '17', font=F(72), fill=LARANJA, anchor='mm')
    for x, t, cor in ((300, 'O que entra: os parâmetros', AZUL), ((x0 + x1) / 2, 'O nome diz o que faz', ESCURO), (1480, 'O que sai: a resposta', LARANJA)):
        d.text((x, 530), t, font=F(36), fill=cor, anchor='mm')
    d.text(((x0 + x1) / 2, 80), 'CalcularPontos(5, 2)', font=MONO(44), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'metodo_maquina.png')


def partes_do_metodo():
    im = Image.new('RGB', (1720, 560), 'white')
    d = ImageDraw.Draw(im)
    f, x, y = MONO(50), 60, 210
    centros = {}
    for chave, t, cor in (('tipo', 'int', LARANJA), (None, ' ', ESCURO), ('nome', 'CalcularPontos', ESCURO), (None, '(', CINZA),
                          ('p1', 'int vitorias', AZUL), (None, ', ', CINZA), ('p2', 'int empates', AZUL), (None, ')', CINZA)):
        w = d.textlength(t, font=f)
        d.text((x, y), t, font=f, fill=cor, anchor='lm')
        if chave:
            d.line((x, y + 42, x + w, y + 42), fill=cor, width=7)
            centros[chave] = x + w / 2
        x += w
    for i, t in enumerate(('{', '    int pontos = vitorias * PontosPorVitoria + empates;', '    return pontos;', '}')):
        yy = 300 + i * 62
        d.text((60, yy), t, font=MONO(44), fill=ESCURO, anchor='lm')
        if 'return' in t:
            xr = 60 + d.textlength('    return pontos;', font=MONO(44))
            d.text((xr + 40, yy), 'devolve a resposta e termina o método', font=F(34), fill=LARANJA, anchor='lm')
    for chave, x, t, cor in (('tipo', 60, 'O tipo da resposta', LARANJA), ('nome', None, 'O nome, com verbo', ESCURO), ('p2', None, 'O que ele precisa receber', AZUL)):
        xc = centros[chave] if chave != 'p2' else (centros['p1'] + centros['p2']) / 2
        yt = 36 if chave == 'tipo' else 100     # em duas alturas, para um rótulo não cobrir o outro
        d.line((xc, yt + 30, xc, 172), fill=cor, width=6)
        d.text((x if x else xc, yt), t, font=F(34), fill=cor, anchor='lm' if x else 'mm')
    salvar(im, IMG / 'partes_do_metodo.png')


def media_que_mente():
    im = Image.new('RGB', (1640, 640), 'white')
    d = ImageDraw.Draw(im)
    dados = [('Dia 1', 3000), ('Dia 2', 5000), ('Dia 3', None), ('Dia 4', 3900)]
    base, esc = 500, 0.074
    for i, (n, v) in enumerate(dados):
        x = 90 + i * 190
        if v:
            d.rectangle((x, base - v * esc, x + 130, base), fill=AZUL)
            d.text((x + 65, base - v * esc - 30), str(v), font=F(42), fill=ESCURO, anchor='mm')
        else:
            d.rectangle((x, base - 60, x + 130, base), outline=CINZA, width=5)
            d.text((x + 65, base - 92), 'sem bateria', font=F(28), fill=CINZA, anchor='mm')
        d.text((x + 65, base + 36), n, font=F(38), fill=ESCURO, anchor='mm')
    d.line((60, base, 860, base), fill=ESCURO, width=5)
    for y, t, v, conta, cor in ((150, 'Dividindo por 4', '2975', '11900 / 4', LARANJA), (380, 'Dividindo por 3', '3967', '11900 / 3', VERDE)):
        d.rounded_rectangle((930, y - 96, 1600, y + 96), 26, fill='white', outline=cor, width=7)
        d.text((964, y - 48), t, font=F(38), fill=ESCURO, anchor='lm')
        d.text((964, y + 34), conta, font=MONO(40), fill=CINZA, anchor='lm')
        d.text((1570, y + 6), v, font=F(76), fill=cor, anchor='rm')
    d.text((60, 600), 'Média de 2975? O pior dia do Leo teve 3000. A conta incluiu o dia que não tem registro.', font=F(34, False), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'media_que_mente.png')


def onde_fica():
    im = Image.new('RGB', (1640, 640), 'white')
    d = ImageDraw.Draw(im)
    itens = [(0, 'SA3_MonitorDeTurno', 'a pasta do projeto', False), (1, 'bin', '', False), (2, 'Debug', '', False), (3, 'net10.0', 'onde o programa roda', False),
             (4, 'leituras_turno.csv', 'copiado do projeto: o programa lê', False), (4, 'relatorio_turno.txt', 'gravado pelo programa', True),
             (1, 'leituras_turno.csv', 'o arquivo que você colocou', False), (1, 'Program.cs', 'o código', False)]
    for i, (n, nome, obs, forte) in enumerate(itens):
        x, y = 50 + n * 70, 50 + i * 76
        if n:
            d.line((x - 40, y - (76 if i and itens[i - 1][0] == n else 46), x - 40, y, x - 8, y), fill=CINZA, width=4)
        cor = LARANJA if forte else AZUL
        if '.' in nome and nome != 'net10.0':
            d.polygon([(x, y - 26), (x + 30, y - 26), (x + 44, y - 12), (x + 44, y + 26), (x, y + 26)], fill='white', outline=cor, width=5)
        else:
            d.rounded_rectangle((x, y - 26, x + 24, y - 6), 5, fill=cor)
            d.rounded_rectangle((x, y - 18, x + 52, y + 26), 6, fill=cor)
        d.text((x + 70, y), nome, font=MONO(38), fill=cor if forte else ESCURO, anchor='lm')
        if obs:
            d.text((900, y), obs, font=F(34, forte), fill=cor if forte else CINZA, anchor='lm')
    d.line((80, 126, 80, 582), fill=CINZA, width=4)
    salvar(im, IMG / 'onde_fica_o_relatorio.png')


# ---------------------------------------------------------------- AT02 — a caixa misteriosa
CONJUNTOS = {'Dupla 1': 'ACEG', 'Dupla 2': 'BDFH'}
ENTRA = {'A': 'um número inteiro', 'B': 'dois números inteiros', 'C': 'dois números inteiros', 'D': 'três números inteiros', 'E': 'dois números inteiros',
         'F': 'dois números inteiros', 'G': 'um número inteiro', 'H': 'um texto'}


def carta(d, x0, y0, c, chamada, resposta):
    """Um quarto de folha A4 (a 200 dpi): o código secreto e, embaixo, o que se pode contar para a outra dupla."""
    codigo, w, h = CAIXAS[c][0], 827, 1169
    d.rounded_rectangle((x0 + 30, y0 + 30, x0 + w - 30, y0 + h - 30), 34, outline=ESCURO, width=6)
    d.rounded_rectangle((x0 + 60, y0 + 60, x0 + 200, y0 + 200), 24, fill=LARANJA)
    d.text((x0 + 130, y0 + 128), c, font=F(104), fill='white', anchor='mm')
    d.text((x0 + 230, y0 + 98), 'Caixa misteriosa', font=F(48), fill=ESCURO, anchor='lm')
    d.text((x0 + 230, y0 + 160), 'Não mostre esta carta', font=F(34), fill=LARANJA, anchor='lm')
    linhas = codigo.split('\n')
    tam = min(44, int(670 / max(len(l) for l in linhas) / 0.6), int(520 / len(linhas)) - 14)
    alt = 236 + len(linhas) * (tam + 14)
    d.rounded_rectangle((x0 + 60, y0 + 226, x0 + w - 60, y0 + alt + 20), 14, fill=CLARO)
    for i, l in enumerate(linhas):
        d.text((x0 + 80, y0 + 256 + i * (tam + 14)), l, font=MONO(tam), fill=ESCURO, anchor='lm')
    y = y0 + 830
    d.line((x0 + 60, y - 30, x0 + w - 60, y - 30), fill=CINZA, width=3)
    for i, (t, neg) in enumerate((('Pode contar para a outra dupla:', True), (f'entra {ENTRA[c]};', False), ('sai um texto.' if c == 'H' else 'sai um número inteiro.', False),
                                  ('Para você conferir se entendeu:', True), (f'{chamada} responde {resposta}', False))):
        d.text((x0 + 60, y + 8 + i * 54), t, font=F(33, neg), fill=ESCURO, anchor='lm')


def cartas():
    """Página 1: a Dupla 1 (A, C, E, G). Página 2: a Dupla 2 (B, D, F, H). Recortar nas linhas."""
    ex = json.loads((BUILD / 'execucoes.json').read_text(encoding='utf-8'))['programas']
    respostas = {c: list(zip(CAIXAS[c][2], ex[f'AT02_caixa_{c}']['execucoes'][0]['tela'].strip().split('\n'))) for c in CAIXAS}
    paginas = []
    for letras in CONJUNTOS.values():
        im = Image.new('RGB', (1654, 2339), 'white')
        d = ImageDraw.Draw(im)
        for k, c in enumerate(letras):
            carta(d, (k % 2) * 827, (k // 2) * 1169, c, *respostas[c][0])
        for x in range(20, 1634, 40):
            d.line((x, 1169, x + 20, 1169), fill=CINZA, width=3)
        for y in range(20, 2319, 40):
            d.line((827, y, 827, y + 20), fill=CINZA, width=3)
        paginas.append(im)
    ATV.mkdir(exist_ok=True)
    paginas[0].save(ATV / 'Cartas_Caixa_Misteriosa_AT02.pdf', resolution=200, save_all=True, append_images=paginas[1:])
    salvar(paginas[0].crop((0, 0, 1654, 1165)), ATV / 'img' / 'cartas_caixa.png', 200)
    for c in CAIXAS:      # as respostas de exemplo do gabarito vêm da execução
        print(' ', c, CAIXAS[c][1], respostas[c])


if __name__ == '__main__':
    vetor_vira_arquivo()
    texto_que_cresce()
    metodo_maquina()
    partes_do_metodo()
    media_que_mente()
    onde_fica()
    cartas()
