# -*- coding: utf-8 -*-
"""Gera os diagramas da Aula 12 de Programação Back-End: a oficina versão 5, com o equipamento surpresa de cada cartão e as duas classes do
arquivo; as peças que a dupla recebe na prova (AT02, Parte C); e o clube da recuperação, para completar e resolvido.

Um sinal novo, só para ler: a linha tracejada com a ponta aberta e a palavra «usa». As caixas e as ligações nascem do código C#
(codigo_be_a009.ler e ligacoes). Uso: python drawio_be_a012.py [imagens]      (as imagens precisam de internet)
"""
import re
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

import capturas_be_a005 as cap
import codigo_be_a009 as c9
import codigo_be_a012 as c
import drawio_be_a005 as d
import drawio_be_a007 as d7
import drawio_be_a008 as d8
import drawio_be_a009 as d9
from drawio_a001 import EST_NOTA

ALUNO = c.AULA / 'Atividades' / 'drawio'
GAB = c.DOC / 'Gabaritos' / 'drawio'
IMG, IMG_AT = c.AULA / 'img', c.AULA / 'Atividades' / 'img'
USA = d.SETA + 'dashed=1;dashPattern=8 5;'
_so_cs = lambda p: {a: re.sub(r'(class \w+)   //.*', r'\1', t) for a, t in p.items() if a.endswith('.cs')}


def ler(projeto):
    """Como codigo_be_a009.ler, e mais o que é private na classe: o dado e os métodos, com o sinal de menos."""
    cx, junto = c9.ler(projeto), '\n'.join(projeto.values())
    for n, v in cx.items():
        corpo = re.search(rf'class {n}\b(.*?)^    \}}$', junto, re.S | re.M)
        if corpo and v['tipo'] == 'classe':
            pares = lambda t: ', '.join(f'{p.rsplit(" ", 1)[1]}: {p.rsplit(" ", 1)[0]}' for p in t.split(', ') if p)
            v['dados'] = v['dados'] + [f'- {nome}: {t}' for t, nome in re.findall(r'^ +private (\w+) (\w+) = ', corpo[1], re.M)]
            v['metodos'] = v['metodos'] + [f'- {nome}({pares(a)}): {t}' for t, nome, a in re.findall(r'^ +private (\w+) (\w+)\((.*?)\)$', corpo[1], re.M)]
    return cx


def usa(i, de='', para='', solta=None, estilo=''):
    """Quem usa, para quem é usado, com a palavra no meio."""
    lig = '' if solta else f' source="{de}" target="{para}"'
    pts = (f'<mxPoint x="{solta[0]}" y="{solta[1]}" as="sourcePoint"/><mxPoint x="{solta[2]}" y="{solta[3]}" as="targetPoint"/>' if solta else '')
    return [f'<mxCell id="{i}" value="{d._v("«usa»")}" style="{USA}{estilo}labelBackgroundColor=#ffffff;" edge="1" parent="1"{lig}><mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>']


def oficina(t):
    """Versão 5: a versão 4, com o equipamento surpresa embaixo, no meio, e as duas classes do arquivo à direita."""
    proj = _so_cs(c.OFICINA_12[t])
    cx, novo = ler(proj), c.SURPRESA[t]['classe']
    h = {n: d9.altura(v) for n, v in cx.items()}
    larg = lambda *n: d9._larg(cx, *n)
    wp, wo, we = larg('Prensa', 'Torno'), larg('OrdemDeServico'), larg('Equipamento')
    vao, y0 = 160, 80
    total = 2 * wp + vao
    centro = 40 + total / 2
    y1 = y0 + h['OrdemDeServico'] + 90
    y2 = y1 + max(h['Equipamento'], h['QuadroDeFerramentas']) + 100
    y3 = y2 + max(h['Prensa'], h['Torno']) + 60
    w2, w3, wn, wg, wa = larg('Servico', 'Equipe', 'IInspecionavel'), larg('Tecnico', 'QuadroDeFerramentas'), larg(novo), larg('OrdemGravada'), larg('ArquivoDeOrdens')
    x2 = 40 + total + 90
    x3 = x2 + w2 + 130
    x4 = x3 + w3 + 90
    ys = y0 + h['StatusDaOrdem'] + 50
    pos = {'OrdemDeServico': (centro - wo / 2, y0, wo), 'StatusDaMaquina': (40, y1, 210), 'Equipamento': (centro - we / 2, y1, we), 'Prensa': (40, y2, wp),
           'Torno': (40 + wp + vao, y2, wp), 'StatusDaOrdem': (x2, y0, 210), 'Servico': (x2, ys, w2), 'IInspecionavel': (x2, y1, w2),
           'QuadroDeFerramentas': (x3, y1, w3), 'Equipe': (x2, y2, w2), 'Tecnico': (x3, y2, w3), novo: (centro - wn / 2, y3, wn),
           'OrdemGravada': (x3, y0, wg), 'ArquivoDeOrdens': (x4, y1, wa)}
    assert set(pos) == set(cx), set(pos) ^ set(cx)
    cel = d.texto('titulo', 'O cadastro da oficina · versão 5', 40, 30, 700, 30)
    for n, (x, y, w) in pos.items():
        cel += d9.caixa(n, n, cx[n], x, y, w)
    tipo = {(g, p): k for g, p, k in c9.ligacoes(proj)}
    for f in ('Prensa', 'Torno'):
        x, _, w = pos[f]
        cel += d8.triangulo(f'h{f}', f, 'Equipamento', pontos=((x + w / 2, y2 - 50), (centro, y2 - 50)))
    cel += d8.triangulo('hNovo', novo, 'Equipamento')
    cel += d9.contrato('k1', 'Equipamento', 'IInspecionavel', estilo=d7.lados(y1, h['Equipamento'], y1, h['IInspecionavel'], y1 + 70))
    cel += d9.contrato('k2', 'QuadroDeFerramentas', 'IInspecionavel',
                       estilo=f'exitX=0;exitY={70 / h["QuadroDeFerramentas"]:.4f};exitDx=0;exitDy=0;entryX=1;entryY={70 / h["IInspecionavel"]:.4f};entryDx=0;entryDy=0;')
    cel += d7.ligacao('l1', 'OrdemDeServico', 'Equipamento', tipo['OrdemDeServico', 'Equipamento'], d7.DESCE, vertical=True)
    cel += d7.ligacao('l2', 'OrdemDeServico', 'Servico', tipo['OrdemDeServico', 'Servico'], d7.lados(y0, h['OrdemDeServico'], ys, h['Servico'], ys + 60))
    cel += d7.ligacao('l3', 'Equipe', 'Tecnico', tipo['Equipe', 'Tecnico'], d7.lados(y2, h['Equipe'], y2, h['Tecnico'], y2 + 60))
    ym = min(ys + 40, y0 + h['OrdemGravada'] - 20)
    assert tipo['OrdemGravada', 'Servico'] == 'agregacao'
    lado = f'exitX=0;exitY={(ym - y0) / h["OrdemGravada"]:.4f};exitDx=0;exitDy=0;entryX=1;entryY={(ym - ys) / h["Servico"]:.4f};entryDx=0;entryDy=0;'
    # aqui a linha anda para a esquerda: os números trocam de lado
    cel += [s.replace('x="46" y="-16"', 'x="-46" y="-16"').replace('x="-32" y="-16"', 'x="32" y="-16"') for s in d7.ligacao('l4', 'OrdemGravada', 'Servico', 'agregacao', lado)]
    xu = (x4 + min(x4 + wa, x3 + wg)) / 2
    cel += usa('u1', 'ArquivoDeOrdens', 'OrdemGravada', estilo=f'exitX={(xu - x4) / wa:.4f};exitY=0;exitDx=0;exitDy=0;entryX={(xu - x3) / wg:.4f};entryY=1;entryDx=0;entryDy=0;')
    return cel, max(x4 + wa, x3 + wg) + 40, y3 + h[novo] + 40


def pecas():
    """O que a dupla recebe na Parte C: as duas caixas do arquivo, prontas, uma caixa para preencher e as ligações soltas."""
    cx = ler(_so_cs(c.OFICINA_12['X']))
    wa, wg = d9._larg(cx, 'ArquivoDeOrdens'), d9._larg(cx, 'OrdemGravada')
    hg = d9.altura(cx['OrdemGravada'])
    cel = d.texto('t', 'Peças da versão 5: selecione, Ctrl+C, vá ao diagrama de vocês, Ctrl+V', 40, 30, 760, 30)
    cel += d.texto('t1', '1. Já estão prontas: as classes da Aula 11', 40, 80, 600, 30)
    cel += d9.caixa('OrdemGravada', 'OrdemGravada', cx['OrdemGravada'], 40, 120, wg)
    cel += d9.caixa('ArquivoDeOrdens', 'ArquivoDeOrdens', cx['ArquivoDeOrdens'], 40, 120 + hg + 90, wa)
    x = min(wa, wg) / 2
    cel += usa('u1', 'ArquivoDeOrdens', 'OrdemGravada', estilo=f'exitX={x / wa:.4f};exitY=0;exitDx=0;exitDy=0;entryX={x / wg:.4f};entryY=1;entryDx=0;entryDy=0;')
    x2 = 40 + max(wa, wg) + 90
    cel += d.texto('t2', '2. O equipamento novo', x2, 80, 340, 30)
    vazia = {'tipo': 'classe', 'abstrata': False, 'abstratos': [], 'dados': d.VAZIA[0] * 3, 'metodos': d.VAZIA[1] * 3}
    cel += d9.caixa('nova', 'NomeDaClasse', vazia, x2, 120, 300)
    x3 = x2 + 390
    cel += d.texto('t3', '3. As ligações: qual serve?', x3, 80, 340, 30)
    cel += d8.triangulo('p1', solta=(x3 + 20, 230, x3 + 20, 130)) + d.texto('n1', '<b>Herança</b><br>"é um"', x3 + 70, 150, 230, 60, EST_NOTA)
    for k, (tipo, nome, frase) in enumerate((('composicao', 'Composição', 'cria aqui dentro'), ('agregacao', 'Agregação', 'recebe pronto'))):
        y = 290 + 110 * k
        cel += d7.ligacao(f'p{k + 2}', '', '', tipo, solta=(x3 + 20, y, x3 + 220, y)) + d.texto(f'n{k + 2}', f'<b>{nome}</b><br>{frase}', x3 + 250, y - 30, 190, 60, EST_NOTA)
    return cel, x3 + 480, 120 + hg + 90 + d9.altura(cx['ArquivoDeOrdens']) + 40


def clube(inicio):
    """O clube da recuperação (Parte 3). No início: a Piscina está vazia, há dois erros nas outras caixas e as quatro ligações estão soltas."""
    certo = ler(c.CLUBE_3)
    cx = dict(certo)
    if inicio:
        cx['Piscina'] = {**cx['Piscina'], 'dados': d.VAZIA[0] * 2, 'metodos': d.VAZIA[1] * 3, 'abstratos': []}
        cx['Horario'] = {**cx['Horario'], 'dados': [t.replace('Livre: bool', 'Livre: string') for t in cx['Horario']['dados']]}
        cx['Time'] = {**cx['Time'], 'metodos': [m for m in cx['Time']['metodos'] if 'Incluir' not in m]}
        assert all(cx[n] != certo[n] for n in ('Piscina', 'Horario', 'Time'))
    h = {n: d9.altura(v) for n, v in cx.items()}
    w = {n: d9._larg(certo, n) for n in cx}
    y0, vao = 80, 60
    wd = max(w['Quadra'], w['Piscina'])
    centro = 40 + wd + vao / 2
    y1 = y0 + d9.altura(certo['Espaco']) + 110
    x2 = 40 + 2 * wd + vao + 120
    x3 = x2 + max(w['Time'], w['Horario']) + 140
    pos = {'Espaco': (centro - w['Espaco'] / 2, y0), 'Quadra': (40, y1), 'Piscina': (40 + wd + vao, y1), 'Horario': (x2, y0), 'Time': (x2, y1), 'Jogador': (x3, y1)}
    assert set(pos) == set(cx)
    cel = d.texto('titulo', 'O clube do bairro' + (' (para completar)' if inicio else ''), 40, 30, 700, 30)
    for n, (x, y) in pos.items():
        cel += d9.caixa(n, n, cx[n], x, y, wd if n in ('Quadra', 'Piscina') else w[n])
    if inicio:
        cel += d.texto('t2', 'Ligações para prender:', x3, y0, 300, 30)
        cel += d8.triangulo('s1', solta=(x3 + 20, y0 + 130, x3 + 20, y0 + 40)) + d8.triangulo('s2', solta=(x3 + 80, y0 + 130, x3 + 80, y0 + 40))
        cel += d7.ligacao('s3', '', '', 'composicao', solta=(x3 + 20, y0 + 185, x3 + 220, y0 + 185)) + d7.ligacao('s4', '', '', 'agregacao', solta=(x3 + 20, y0 + 250, x3 + 220, y0 + 250))
    else:
        tipo = {(g, p): k for g, p, k in c9.ligacoes(c.CLUBE_3)}
        for f in ('Quadra', 'Piscina'):
            xf = pos[f][0] + wd / 2
            cel += d8.triangulo(f'h{f}', f, 'Espaco', pontos=((xf, y1 - 50), (centro, y1 - 50)))
        cel += d7.ligacao('l1', 'Espaco', 'Horario', tipo['Espaco', 'Horario'], d7.lados(y0, h['Espaco'], y0, h['Horario'], y0 + 90))
        cel += d7.ligacao('l2', 'Time', 'Jogador', tipo['Time', 'Jogador'], d7.lados(y1, h['Time'], y1, h['Jogador'], y1 + 70))
    return cel, x3 + max(w['Jogador'], 330) + 40, y1 + max(h.values()) + 40


def grave_oficina(pasta, t):
    """O diagrama do turno na pasta Diagramas de um projeto, com a imagem, se ela já foi feita."""
    pasta.mkdir(parents=True, exist_ok=True)
    cel, w, h = oficina(t)
    d.arquivo(pasta / 'Diagrama_de_Classes.drawio', 'Diagrama', cel, w, h)
    png = GAB / f'AT02_Oficina_v5_{t}.png'
    if png.exists():
        shutil.copyfile(png, pasta / 'Diagrama_de_Classes.png')


def desenhos():
    return ((ALUNO / 'AT02_Pecas_v5.drawio', IMG_AT / 'at02_pecas.png', pecas()),
            (GAB / 'AT02_Oficina_v5_X.drawio', GAB / 'AT02_Oficina_v5_X.png', oficina('X')),
            (GAB / 'AT02_Oficina_v5_Y.drawio', GAB / 'AT02_Oficina_v5_Y.png', oficina('Y')),
            (c.RECUP / 'Clube_Diagrama_inicio.drawio', c.AVAL / 'img' / 'clube_inicio.png', clube(True)),
            (GAB / 'Clube_Diagrama_solucao.drawio', GAB / 'Clube_Diagrama_solucao.png', clube(False)))


def main(imagens):
    pares = []
    for arq, img, (cel, w, h) in desenhos():
        arq.parent.mkdir(parents=True, exist_ok=True)
        d.arquivo(arq, 'Diagrama', cel, w, h)
        pares.append((arq, img))
    if imagens:
        with ThreadPoolExecutor(5) as ex:
            for f in ex.map(cap.um_diagrama, pares):
                print(f.relative_to(c.AULA), flush=True)


if __name__ == '__main__':
    main('imagens' in sys.argv)
