# -*- coding: utf-8 -*-
"""Gera os diagramas da Aula 7 de Programação Back-End: as peças com losango, o campeonato (AT04), a oficina versão 2 (AT05), as séries
(AT06) e o grupo da turma (exemplo). As caixas e o tipo de cada ligação nascem do código C# (codigo_be_a007.ler e ligacoes).

A seta é a da Aula 5. O losango fica no começo dela, do lado de quem guarda a lista: vazio na agregação, cheio na composição.
Uso: python drawio_be_a007.py [imagens]      (as imagens precisam de internet)
"""
import sys
from concurrent.futures import ThreadPoolExecutor

import capturas_be_a005 as cap
import codigo_be_a006 as c6
import codigo_be_a007 as c
import drawio_be_a005 as d
from codigo_be_a005 import ler as ler5
from drawio_a001 import EST_NOTA

ALUNO = c.AULA / 'Atividades' / 'drawio'
GAB = c.DOC / 'Gabaritos' / 'drawio'
IMG, IMG_AT, IMG_GAB = c.AULA / 'img', c.AULA / 'Atividades' / 'img', c.DOC / 'Gabaritos' / 'img'
LOSANGO = {'seta': '', 'agregacao': 'startArrow=diamondThin;startFill=0;startSize=26;', 'composicao': 'startArrow=diamondThin;startFill=1;startSize=26;'}
NUMEROS = {'seta': ('0..*', '1'), 'agregacao': ('0..*', '0..*'), 'composicao': ('1', '0..*')}


def ligacao(i, de, para, tipo, estilo='', solta=None, vertical=False, sobe=False):
    """A seta da Aula 5, com o losango e os números do tipo da ligação."""
    muitos, um = NUMEROS[tipo]
    cel = d.seta(i, de, para, solta=solta, vertical=vertical, muitos=muitos, um=um, estilo=LOSANGO[tipo] + estilo)
    if sobe:                                 # a seta que sobe: os números ficam à direita dela
        cel = [t.replace('x="26" y="-14"', 'x="26" y="-16"').replace('x="-28" y="-14"', 'x="16" y="26"') for t in cel]
    elif tipo != 'seta' and not vertical:    # o número passa do losango
        cel = [t.replace('x="26" y="-14"', 'x="46" y="-16"').replace('x="-28" y="-14"', 'x="-32" y="-16"') for t in cel]
    return cel


def lados(y1, h1, y2, h2, y):
    """Sai pela direita de uma caixa e entra pela esquerda da outra, na mesma altura y da página."""
    return f'exitX=1;exitY={(y - y1) / h1:.4f};exitDx=0;exitDy=0;entryX=0;entryY={(y - y2) / h2:.4f};entryDx=0;entryDy=0;'


SOBE = 'exitX=0.5;exitY=0;exitDx=0;exitDy=0;entryX=0.5;entryY=1;entryDx=0;entryDy=0;'
DESCE = 'exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;'


def _medidas(cx, *nomes):
    return max(d.largura(cx[n]['dados'] + cx[n]['metodos']) for n in nomes), [d.altura(cx[n]['dados'], cx[n]['metodos']) for n in nomes]


def quadrado(projeto, titulo, a, b, x, y, soltas=False, meio=150):
    """Quatro classes: a guarda b (em cima) e x guarda y (embaixo); y também guarda b, com a seta simples que sobe."""
    cx, tipo = c.ler(projeto), {(g, p): t for g, p, t in c.ligacoes(projeto)}
    (w1, (ha, hx)), (w2, (hb, hy)) = _medidas(cx, a, x), _medidas(cx, b, y)
    y0 = 80 if titulo else 40
    y1, x2 = y0 + max(ha, hb) + 90, 40 + w1 + meio
    cel = d.texto('titulo', titulo, 40, 30, 700, 30) if titulo else []
    for n, px, py, w in ((a, 40, y0, w1), (b, x2, y0, w2), (x, 40, y1, w1), (y, x2, y1, w2)):
        cel += d.caixa(n, n, cx[n]['dados'], cx[n]['metodos'], px, py, w)
    fim = max(y1 + hx, y1 + hy)
    if soltas:
        ys = fim + 110
        cel += d.texto('t2', 'Prenda as três ligações:', 40, ys - 66, 260, 30)
        cel += ligacao('s0', '', '', 'seta', solta=(360, ys, 360, ys - 90), sobe=True)
        for k, t in enumerate(('agregacao', 'composicao')):
            px = 470 + k * 250
            cel += ligacao(f's{k + 1}', '', '', t, solta=(px, ys - 50, px + 180, ys - 50))
        fim = ys + 10
    else:
        cel += ligacao('l1', a, b, tipo[a, b], lados(y0, ha, y0, hb, y0 + 60)) + ligacao('l2', x, y, tipo[x, y], lados(y1, hx, y1, hy, y1 + 60))
        cel += ligacao('l3', y, b, tipo[y, b], SOBE, sobe=True)
    return cel, x2 + w2 + 40, fim + 40


def em_l(projeto, titulo, todo, p1, p2, meio=150):
    """O exemplo do grupo: o todo à esquerda; as duas partes à direita; p2 guarda p1, com a seta que sobe."""
    cx, tipo = c.ler(projeto), {(g, p): t for g, p, t in c.ligacoes(projeto)}
    (w1, (h0,)), (w2, (h1, h2)) = _medidas(cx, todo), _medidas(cx, p1, p2)
    y0, x2 = (80 if titulo else 40), 40 + w1 + meio
    y2 = y0 + h1 + 80
    yt = y0 + 30
    cel = (d.texto('titulo', titulo, 40, 30, 700, 30) if titulo else []) + d.caixa(todo, todo, cx[todo]['dados'], cx[todo]['metodos'], 40, yt, w1)
    cel += d.caixa(p1, p1, cx[p1]['dados'], cx[p1]['metodos'], x2, y0, w2) + d.caixa(p2, p2, cx[p2]['dados'], cx[p2]['metodos'], x2, y2, w2)
    cel += ligacao('l1', todo, p1, tipo[todo, p1], lados(yt, h0, y0, h1, y0 + 60)) + ligacao('l2', todo, p2, tipo[todo, p2], lados(yt, h0, y2, h2, min(y2 + 40, yt + h0 - 24)))
    cel += ligacao('l3', p2, p1, tipo[p2, p1], SOBE, sobe=True)
    return cel, x2 + w2 + 40, max(yt + h0, y2 + h2) + 40


def fila(projeto, titulo, *nomes, meio=140):
    cx, tipo = c.ler(projeto), {(g, p): t for g, p, t in c.ligacoes(projeto)}
    cel, x, y0, hs = d.texto('titulo', titulo, 40, 30, 700, 30), 40, 80, {}
    for n in nomes:
        w, (hs[n],) = _medidas(cx, n)
        cel += d.caixa(n, n, cx[n]['dados'], cx[n]['metodos'], x, y0, w)
        x += w + meio
    for k, (a, b) in enumerate(zip(nomes, nomes[1:])):
        cel += ligacao(f'l{k}', a, b, tipo[a, b], lados(y0, hs[a], y0, hs[b], y0 + 60))
    return cel, x - meio + 40, y0 + max(hs.values()) + 40


def oficina(inicio=False):
    """Três colunas. No início, a ordem ainda é a da versão 1, e as três caixas novas estão vazias, com as duas ligações soltas."""
    v1, v2 = ler5(c6.PROVA['X']), c.ler(c.OFICINA_7['X'])
    cx = {**v2, 'OrdemDeServico': (v1 if inicio else v2)['OrdemDeServico']}
    w1, _ = _medidas(v2, 'OrdemDeServico', 'Maquina')
    w1 = max(w1, _medidas(v1, 'OrdemDeServico')[0])
    alt = {n: d.altura(v['dados'], v['metodos'], v['tipo'] == 'lista') for n, v in v2.items()}
    vazias = {'Servico': 'NomeDaClasse', 'Equipe': 'NomeDaClasse', 'Tecnico': 'NomeDaClasse'} if inicio else {}
    w2, w3, meio = _medidas(v2, 'Servico', 'Equipe')[0], _medidas(v2, 'Tecnico')[0], 150
    x2, y0 = 40 + w1 + meio, 80
    x3 = x2 + w2 + meio
    y1 = y0 + alt['OrdemDeServico'] + 90
    ys, ye = y0 + alt['StatusDaOrdem'] + 50, y1 + alt['StatusDaMaquina'] + 60
    pos = {'OrdemDeServico': (40, y0, w1), 'Maquina': (40, y1, w1), 'StatusDaOrdem': (x2, y0, 210), 'StatusDaMaquina': (x2, y1, 210), 'Servico': (x2, ys, w2),
           'Equipe': (x2, ye, w2), 'Tecnico': (x3, ye, w3)}
    cel = d.texto('titulo', 'O cadastro da oficina · versão 2' + (' (para completar)' if inicio else ''), 40, 30, 700, 30)
    for n, (x, y, w) in pos.items():
        dados, met = d.VAZIA if n in vazias else (cx[n]['dados'], cx[n]['metodos'])
        cel += d.caixa(n, vazias.get(n, n), dados, met, x, y, w, lista=cx[n]['tipo'] == 'lista')
    h_ordem = d.altura(cx['OrdemDeServico']['dados'], cx['OrdemDeServico']['metodos'])
    cel += ligacao('l1', 'OrdemDeServico', 'Maquina', 'seta', DESCE, vertical=True)
    if inicio:
        cel += d.texto('t2', 'Ligações para prender:', x3, y0 - 6, 300, 30)
        cel += ligacao('s1', '', '', 'agregacao', solta=(x3 + 20, y0 + 70, x3 + 220, y0 + 70)) + ligacao('s2', '', '', 'composicao', solta=(x3 + 20, y0 + 140, x3 + 220, y0 + 140))
    else:
        tipo = {(g, p): t for g, p, t in c.ligacoes(c.OFICINA_7['X'])}
        cel += ligacao('l2', 'OrdemDeServico', 'Servico', tipo['OrdemDeServico', 'Servico'], lados(y0, h_ordem, ys, alt['Servico'], ys + 60))
        cel += ligacao('l3', 'Equipe', 'Tecnico', tipo['Equipe', 'Tecnico'], lados(ye, alt['Equipe'], ye, alt['Tecnico'], ye + 60))
    return cel, x3 + w3 + 40, max(y1 + alt['Maquina'], ye + alt['Equipe']) + 40


def pecas():
    cel = d.texto('t', 'Peças das ligações: clique na peça, Ctrl+C, vá ao seu diagrama, Ctrl+V', 40, 30, 760, 30)
    for k, (tipo, nome, frase) in enumerate((('seta', 'Associação', 'guarda <b>um</b> objeto'), ('agregacao', 'Agregação', 'guarda uma <b>lista</b>; as partes já existiam'),
                                             ('composicao', 'Composição', 'guarda uma <b>lista</b>; as partes nascem dentro'))):
        y = 120 + k * 90
        cel += ligacao(f'p{k}', '', '', tipo, solta=(40, y, 240, y))
        cel += d.texto(f'n{k}', f'<b>{nome}</b><br>{frase}', 290, y - 30, 390, 60, EST_NOTA)
    d.arquivo(ALUNO / 'Pecas_Ligacoes.drawio', 'Peças', cel, 720, 380)


def desenhos():
    return ((ALUNO / 'AT04_Campeonato.drawio', IMG_AT / 'at04_inicio.png', quadrado(c.AT04_SOL, 'AT04 · O campeonato', 'Time', 'Jogador', 'Partida', 'Gol', soltas=True)),
            (GAB / 'AT04_Campeonato_solucao.drawio', IMG_GAB / 'at04_solucao.png', quadrado(c.AT04_SOL, 'AT04 · O campeonato', 'Time', 'Jogador', 'Partida', 'Gol')),
            (ALUNO / 'AT05_Oficina_v2.drawio', IMG_AT / 'at05_inicio.png', oficina(inicio=True)),
            (GAB / 'AT05_Oficina_v2_solucao.drawio', GAB / 'AT05_Oficina_v2_solucao.png', oficina()),
            (ALUNO / 'AT06_SeriesParaAssistir.drawio', IMG_AT / 'at06_series.png', fila(c.AT06_SOL, 'AT06 · As séries para assistir', 'ListaParaAssistir', 'Serie', 'Episodio')),
            (c.ALUNO / 'Exemplo_GrupoDaTurma' / 'Diagramas' / 'Diagrama_de_Classes.drawio', IMG / 'diagrama_grupo.png', em_l(c.EXEMPLO, '', 'Grupo', 'Pessoa', 'Mensagem')))


def main(imagens):
    pecas()
    pares = [(ALUNO / 'Pecas_Ligacoes.drawio', IMG / 'pecas_ligacoes.png')]
    for arq, img, (cel, w, h) in desenhos():
        d.arquivo(arq, 'Diagrama', cel, w, h)
        pares.append((arq, img))
    if imagens:
        with ThreadPoolExecutor(5) as ex:
            for f in ex.map(cap.um_diagrama, pares):
                print(f.relative_to(c.AULA), flush=True)
        import shutil
        shutil.copyfile(IMG / 'diagrama_grupo.png', c.ALUNO / 'Exemplo_GrupoDaTurma' / 'Diagramas' / 'Diagrama_de_Classes.png')


if __name__ == '__main__':
    main('imagens' in sys.argv)
