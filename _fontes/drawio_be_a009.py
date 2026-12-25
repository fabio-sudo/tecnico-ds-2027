# -*- coding: utf-8 -*-
"""Gera os diagramas da Aula 9 de Programação Back-End: as peças da interface, os personagens que atacam (AT03), a sala do barril (AT04),
na tomada e o treino do time (exemplos) e a oficina versão 4 (AT05). As caixas e as ligações nascem do código C# (codigo_be_a009.ler e
ligacoes).

Três sinais novos: «interface» em cima do nome, o método abstrato em itálico e a linha tracejada com o triângulo vazio, da classe que
assina para a interface. Uso: python drawio_be_a009.py [imagens]      (as imagens precisam de internet)
"""
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

import capturas_be_a005 as cap
import codigo_be_a009 as c
import drawio_be_a005 as d
import drawio_be_a007 as d7
import drawio_be_a008 as d8
from drawio_a001 import EST_NOTA

ALUNO = c.AULA / 'Atividades' / 'drawio'
GAB = c.DOC / 'Gabaritos' / 'drawio'
IMG, IMG_AT = c.AULA / 'img', c.AULA / 'Atividades' / 'img'
TRACEJADA = d8.TRIANGULO + 'dashed=1;dashPattern=8 5;'
INTERFACE = d._PAI.format(topo=d.TOPO_LISTA, fundo='#d5e8d4', cor='#2E7D32')


def altura(v):
    if v['tipo'] == 'interface':
        return d.altura(v['dados'], v['metodos']) + d.TOPO_LISTA - d.TOPO
    return d8.altura(v)


def caixa(i, nome, v, x, y, w):
    """A caixa da Aula 8, com o método abstrato em itálico; a interface tem «interface» em cima do nome e a faixa verde."""
    if v['tipo'] == 'interface':
        cel = d8.caixa(i, nome, {**v, 'tipo': 'classe', 'abstrata': True}, x, y, w)
        rotulo = f'<span style="font-weight: normal; font-size: 14px;">«interface»</span><br>{nome}'
        cel[0] = (f'<mxCell id="{i}" value="{d._v(rotulo, True)}" style="{INTERFACE}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" '
                  f'height="{altura(v)}" as="geometry"/></mxCell>')
        return [t.replace('strokeColor=#0B4F9C', 'strokeColor=#2E7D32') for t in cel]
    cel = d8.caixa(i, nome, v, x, y, w)
    for k in v.get('abstratos', ()):
        t = v['metodos'][k]
        n = 1 + len(v['dados']) + 1 + k
        assert d._v(t) in cel[n], (t, cel[n])
        cel[n] = cel[n].replace(f'value="{d._v(t)}" style="', f'value="{d._v(t)}" style="fontStyle=2;')
    return cel


def contrato(i, classe='', interface='', solta=None, estilo='', pontos=()):
    """Da classe para a interface que ela assina: linha tracejada, com o triângulo vazio encostado na interface."""
    lig = '' if solta else f' source="{classe}" target="{interface}"'
    pts = (f'<mxPoint x="{solta[0]}" y="{solta[1]}" as="sourcePoint"/><mxPoint x="{solta[2]}" y="{solta[3]}" as="targetPoint"/>' if solta else '')
    if pontos:
        pts += '<Array as="points">' + ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pontos) + '</Array>'
    return [f'<mxCell id="{i}" value="" style="{TRACEJADA}{estilo}" edge="1" parent="1"{lig}><mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>']


def _larg(cx, *nomes):
    return max(d.largura(cx[n]['dados'] + cx[n]['metodos']) for n in nomes)


def grupo(projeto, topo, embaixo, so=None, vao=40, meio=90):
    """Uma caixa em cima, no centro (a base ou a interface), e as outras embaixo. O tipo de cada linha vem do código."""
    cx, tipo = c.ler(projeto), {(a, b): t for a, b, t in c.ligacoes(projeto)}
    for n, dados, met in so or ():                      # caixas resumidas: só o que interessa para a conversa
        cx[n] = {**cx[n], 'dados': [x for x in cx[n]['dados'] if any(k in x for k in dados)], 'metodos': [x for x in cx[n]['metodos'] if any(k in x for k in met)], 'abstratos': []}
    ws = [_larg(cx, n) for n in embaixo]
    wt, total = _larg(cx, topo), sum(ws) + vao * (len(ws) - 1)
    xt, x0 = 40 + max(0, (total - wt) / 2), 40 + max(0, (wt - total) / 2)
    cel, y1 = caixa(topo, topo, cx[topo], xt, 40, wt), 40 + altura(cx[topo]) + meio
    x, centro = x0, xt + wt / 2
    for n, w in zip(embaixo, ws):
        cel += caixa(n, n, cx[n], x, y1, w)
        pts = ((x + w / 2, y1 - 46), (centro, y1 - 46)) if abs(x + w / 2 - centro) > 2 else ()
        cel += (contrato(f'k{n}', n, topo, estilo=d7.SOBE, pontos=pts) if tipo[n, topo] == 'contrato' else d8.triangulo(f'h{n}', n, topo, pontos=pts))
        x += w + vao
    return cel, max(x - vao, xt + wt) + 40, y1 + max(altura(cx[n]) for n in embaixo) + 40


def oficina(inicio=False):
    """Versão 4. À esquerda, como na versão 3: a ordem, o Equipamento e as duas derivadas, já com as duas medidas. À direita do Equipamento, a
    interface e o quadro de ferramentas. No início, falta o Inspecionar no Equipamento, a interface e o quadro estão vazios, e as duas linhas
    tracejadas, soltas."""
    v4 = c.ler(c.OFICINA_9['X'])
    cx, nome = dict(v4), {}
    if inicio:
        vazia = {'dados': d.VAZIA[0], 'metodos': d.VAZIA[1], 'abstrata': False, 'abstratos': []}
        eq = v4['Equipamento']
        cx |= {'IInspecionavel': {**vazia, 'tipo': 'interface'}, 'QuadroDeFerramentas': {**vazia, 'tipo': 'classe', 'dados': d.VAZIA[0] * 3, 'metodos': d.VAZIA[1] * 3},
               'Equipamento': {**eq, 'metodos': [m for k, m in enumerate(eq['metodos']) if k not in eq['abstratos']], 'abstratos': []}}
        nome = {'IInspecionavel': 'NomeDaInterface', 'QuadroDeFerramentas': 'NomeDaClasse'}
    wp, wo, we = _larg(v4, 'Prensa', 'Torno'), _larg(v4, 'OrdemDeServico'), _larg(v4, 'Equipamento')
    vao, y0 = 160, 80      # o vão entre as derivadas deixa o Status ao lado do Equipamento
    total = 2 * wp + vao
    centro = 40 + total / 2
    y1 = y0 + altura(v4['OrdemDeServico']) + 90
    y2 = y1 + max(altura(v4['Equipamento']), altura(v4['QuadroDeFerramentas'])) + 100
    w2, w3 = _larg(v4, 'Servico', 'Equipe', 'IInspecionavel'), _larg(v4, 'Tecnico', 'QuadroDeFerramentas')
    x2 = 40 + total + 90
    x3 = x2 + w2 + 130
    ys = y0 + altura(v4['StatusDaOrdem']) + 50
    pos = {'OrdemDeServico': (centro - wo / 2, y0, wo), 'StatusDaMaquina': (40, y1, 210), 'Equipamento': (centro - we / 2, y1, we), 'Prensa': (40, y2, wp),
           'Torno': (40 + wp + vao, y2, wp), 'StatusDaOrdem': (x2, y0, 210), 'Servico': (x2, ys, w2), 'IInspecionavel': (x2, y1, w2),
           'QuadroDeFerramentas': (x3, y1, w3), 'Equipe': (x2, y2, w2), 'Tecnico': (x3, y2, w3)}
    cel = d.texto('titulo', 'O cadastro da oficina · versão 4' + (' (para completar)' if inicio else ''), 40, 30, 700, 30)
    for n, (x, y, w) in pos.items():
        cel += caixa(n, nome.get(n, n), cx[n], x, y, w)
    tipo = {(g, p): t for g, p, t in c.ligacoes(c.OFICINA_9['X'])}
    for f in ('Prensa', 'Torno'):
        x, _, w = pos[f]
        cel += d8.triangulo(f'h{f}', f, 'Equipamento', pontos=((x + w / 2, y2 - 50), (centro, y2 - 50)))
    h = {n: altura(cx[n]) for n in pos}
    if inicio:
        cel += d.texto('t2', 'Ligações para prender:', x3, y0 + 10, 300, 30)
        for k in range(2):
            cel += contrato(f's{k}', solta=(x3 + 20, y0 + 90 + 60 * k, x3 + 200, y0 + 90 + 60 * k))
    else:
        assert tipo['Equipamento', 'IInspecionavel'] == tipo['QuadroDeFerramentas', 'IInspecionavel'] == 'contrato'
        cel += contrato('k1', 'Equipamento', 'IInspecionavel', estilo=d7.lados(y1, h['Equipamento'], y1, h['IInspecionavel'], y1 + 70))
        cel += contrato('k2', 'QuadroDeFerramentas', 'IInspecionavel',
                        estilo=f'exitX=0;exitY={70 / h["QuadroDeFerramentas"]:.4f};exitDx=0;exitDy=0;entryX=1;entryY={70 / h["IInspecionavel"]:.4f};entryDx=0;entryDy=0;')
    cel += d7.ligacao('l1', 'OrdemDeServico', 'Equipamento', tipo['OrdemDeServico', 'Equipamento'], d7.DESCE, vertical=True)
    cel += d7.ligacao('l2', 'OrdemDeServico', 'Servico', tipo['OrdemDeServico', 'Servico'], d7.lados(y0, h['OrdemDeServico'], ys, h['Servico'], ys + 60))
    cel += d7.ligacao('l3', 'Equipe', 'Tecnico', tipo['Equipe', 'Tecnico'], d7.lados(y2, h['Equipe'], y2, h['Tecnico'], y2 + 60))
    return cel, x3 + w3 + 40, y2 + max(h['Prensa'], h['Torno'], h['Equipe']) + 40


def pecas():
    cel = d.texto('t', 'Peças da interface: clique na peça, Ctrl+C, vá ao seu diagrama, Ctrl+V', 40, 30, 760, 30)
    cel += caixa('int', 'NomeDaInterface', {'tipo': 'interface', 'dados': d.VAZIA[0], 'metodos': d.VAZIA[1]}, 40, 90, 300)
    cel += contrato('p0', solta=(440, 230, 440, 100))
    cel += d.texto('n0', '<b>Assina o contrato</b><br>sai da classe; o triângulo encosta na interface<br>leia: "sabe fazer"', 490, 105, 350, 80, EST_NOTA)
    cel += d.texto('n1', '<i>Método em itálico</i>: abstrato. A base promete, e cada derivada responde. Clique na linha e tecle <b>Ctrl+I</b>.', 40, 270, 760, 40, EST_NOTA)
    d.arquivo(ALUNO / 'Pecas_Interface.drawio', 'Peças', cel, 880, 350)


def desenhos():
    ex = lambda n: c.ALUNO / n / 'Diagramas' / 'Diagrama_de_Classes.drawio'
    return ((GAB / 'AT03_TodosAtacam.drawio', IMG / 'diagrama_atacam.png', grupo(c.AT03_SOL, 'Personagem', ('Guerreiro', 'Mago', 'Arqueiro', 'Curandeiro'))),
            (GAB / 'AT04_SalaDoBarril.drawio', IMG / 'diagrama_sala.png', grupo(c.AT04_SOL, 'IAtingivel', ('Personagem', 'Barril', 'Porta'))),
            (ex('Exemplo_NaTomada'), IMG / 'diagrama_tomada.png', grupo(c.EXEMPLO_TOMADA, 'IRecarregavel', ('Celular', 'Patinete', 'Controle'))),
            (ex('Exemplo_TreinoDoTime'), IMG / 'diagrama_treino.png', grupo(c.EXEMPLO_TREINO, 'Jogador', ('Goleiro', 'Zagueiro', 'Atacante'))),
            (GAB / 'AT06_PlaylistMisturada_solucao.drawio', c.DOC / 'Gabaritos' / 'img' / 'at06_solucao.png', grupo(c.AT06_SOL, 'Faixa', ('Musica', 'Podcast', 'Audio'))),
            (ALUNO / 'AT05_Oficina_v4.drawio', IMG_AT / 'at05_inicio.png', oficina(inicio=True)),
            (GAB / 'AT05_Oficina_v4_solucao.drawio', GAB / 'AT05_Oficina_v4_solucao.png', oficina()))


def main(imagens):
    pecas()
    pares = [(ALUNO / 'Pecas_Interface.drawio', IMG / 'pecas_interface.png')]
    for arq, img, (cel, w, h) in desenhos():
        d.arquivo(arq, 'Diagrama', cel, w, h)
        pares.append((arq, img))
    if imagens:
        with ThreadPoolExecutor(5) as ex:
            for f in ex.map(cap.um_diagrama, pares):
                print(f.relative_to(c.AULA), flush=True)
        for img, projeto in (('diagrama_tomada', 'Exemplo_NaTomada'), ('diagrama_treino', 'Exemplo_TreinoDoTime')):
            shutil.copyfile(IMG / f'{img}.png', c.ALUNO / projeto / 'Diagramas' / 'Diagrama_de_Classes.png')


if __name__ == '__main__':
    main('imagens' in sys.argv)
