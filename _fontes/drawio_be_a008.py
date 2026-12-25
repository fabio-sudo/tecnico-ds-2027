# -*- coding: utf-8 -*-
"""Gera os diagramas da Aula 8 de Programação Back-End: as peças com o triângulo, os personagens (AT03), os jogos escolares (AT04), a
oficina versão 3 (AT05), a rede social (exemplo) e a estante de jogos (AT06). As caixas e as ligações nascem do código C#
(codigo_be_a008.ler e ligacoes).

O triângulo vazio fica na ponta, encostado na classe base. A herança não leva número: não é "quantos", é "é um".
A classe abstrata tem {abstract} embaixo do nome. Uso: python drawio_be_a008.py [imagens]      (as imagens precisam de internet)
"""
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

import capturas_be_a005 as cap
import codigo_be_a007 as c7
import codigo_be_a008 as c
import drawio_be_a005 as d
import drawio_be_a007 as d7
from drawio_a001 import EST_NOTA

ALUNO = c.AULA / 'Atividades' / 'drawio'
GAB = c.DOC / 'Gabaritos' / 'drawio'
IMG, IMG_AT, IMG_GAB = c.AULA / 'img', c.AULA / 'Atividades' / 'img', c.DOC / 'Gabaritos' / 'img'
TRIANGULO = 'edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=0;endSize=20;strokeWidth=2;strokeColor=#36393d;'
TOPO_ABS = d.TOPO_LISTA
ABSTRATA = d._PAI.format(topo=TOPO_ABS, fundo='#dae8fc', cor='#0B4F9C')


def altura(v):
    return d.altura(v['dados'], v['metodos'], v['tipo'] == 'lista') + (TOPO_ABS - d.TOPO if v.get('abstrata') else 0)


def caixa(i, nome, v, x, y, w):
    """A caixa da Aula 5; a classe abstrata tem {abstract} embaixo do nome e a faixa do nome mais alta."""
    cel = d.caixa(i, nome, v['dados'], v['metodos'], x, y, w, lista=v['tipo'] == 'lista')
    if not v.get('abstrata'):
        return cel
    cel = d.caixa(i, nome, v['dados'], v['metodos'], x, y, w)
    dy = TOPO_ABS - d.TOPO
    rotulo = f'{nome}<br><span style="font-weight: normal; font-size: 14px;">{{abstract}}</span>'
    cel[0] = (f'<mxCell id="{i}" value="{d._v(rotulo, True)}" style="{ABSTRATA}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" '
              f'height="{altura(v)}" as="geometry"/></mxCell>')
    y0, saida = TOPO_ABS, [cel[0]]
    for t in cel[1:]:
        antes = t[t.index('<mxGeometry y="') + 15:]
        val = int(antes[:antes.index('"')])
        saida.append(t.replace(f'<mxGeometry y="{val}"', f'<mxGeometry y="{val + dy}"'))
    return saida


def triangulo(i, filha='', base='', solta=None, pontos=()):
    """Da classe derivada para a classe base: sai do topo da filha e chega embaixo da base. solta=(x1, y1, x2, y2) é a peça desligada."""
    lig = '' if solta else f' source="{filha}" target="{base}"'
    est = TRIANGULO + ('' if solta else d7.SOBE)
    pts = (f'<mxPoint x="{solta[0]}" y="{solta[1]}" as="sourcePoint"/><mxPoint x="{solta[2]}" y="{solta[3]}" as="targetPoint"/>' if solta else '')
    if pontos:
        pts += '<Array as="points">' + ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pontos) + '</Array>'
    return [f'<mxCell id="{i}" value="" style="{est}" edge="1" parent="1"{lig}><mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>']


def _larg(cx, *nomes):
    return max(d.largura(cx[n]['dados'] + cx[n]['metodos']) for n in nomes)


def familia(projeto, titulo, base, filhas, guarda=None, soltas=False, vao=40, meio=90):
    """A classe base em cima, no centro; as derivadas embaixo. guarda: quem tem a lista da base, à esquerda dela."""
    cx, tipo = c.ler(projeto), {(g, p): t for g, p, t in c.ligacoes(projeto)}
    y0 = 80 if titulo else 40
    wf = [_larg(cx, f) for f in filhas]
    wb, total = _larg(cx, base), sum(wf) + vao * (len(filhas) - 1)
    xb = 40 + max(0, (total - wb) / 2)
    x0 = 40
    cel = d.texto('titulo', titulo, 40, 30, 700, 30) if titulo else []
    if guarda:                              # à esquerda, com espaço para a ligação
        wg = _larg(cx, guarda)
        falta = 40 + wg + 150 - xb
        xb, x0 = xb + max(0, falta), x0 + max(0, falta)
        cel += caixa(guarda, guarda, cx[guarda], 40, y0, wg)
    cel += caixa(base, base, cx[base], xb, y0, wb)
    y1 = y0 + max(altura(cx[base]), altura(cx[guarda]) if guarda else 0) + meio
    x, yj = x0, y1 - 46
    for f, w in zip(filhas, wf):
        cel += caixa(f, f, cx[f], x, y1, w)
        if not soltas:
            cel += triangulo(f'h{f}', f, base, pontos=((x + w / 2, yj), (xb + wb / 2, yj)) if abs(x + w / 2 - xb - wb / 2) > 2 else ())
        x += w + vao
    fim_x, fim_y = max(x - vao, xb + wb), y1 + max(altura(cx[f]) for f in filhas)
    if soltas:
        ys = fim_y + 110
        cel += d.texto('t2', 'Prenda as três ligações:' if guarda else 'Prenda as ligações:', 40, ys - 66, 260, 30)
        px = 320
        for k in range(len(filhas)):
            cel += triangulo(f's{k}', solta=(px, ys, px, ys - 90))
            px += 90
        if guarda:
            cel += d7.ligacao('sg', '', '', tipo[guarda, base], solta=(px + 10, ys - 50, px + 190, ys - 50))
        fim_y = ys + 10
    elif guarda:
        cel += d7.ligacao('lg', guarda, base, tipo[guarda, base], d7.lados(y0, altura(cx[guarda]), y0, altura(cx[base]), y0 + 70))
    return cel, fim_x + 40, fim_y + 40


def oficina(inicio=False):
    """Versão 3. À esquerda: a ordem, o Equipamento e, embaixo, as duas filhas. No início, a Maquina está inteira nos dois lugares, em cima
    (NomeDaBase) e embaixo: a dupla apaga de cada caixa o que não é dela. A terceira caixa está vazia, e os dois triângulos, soltos."""
    v2 = {n: {**v, 'base': None, 'abstrata': False} for n, v in c7.ler(c7.OFICINA_7['X']).items()}
    v3 = c.ler(c.OFICINA_8['X'])
    cx = dict(v3)
    vazia = {'tipo': 'classe', 'dados': d.VAZIA[0] * 3, 'metodos': d.VAZIA[1] * 3, 'abstrata': False}
    nome = {}
    if inicio:
        cx |= {'OrdemDeServico': v2['OrdemDeServico'], 'Prensa': v2['Maquina'], 'Equipamento': {**v2['Maquina'], 'abstrata': True}, 'Torno': vazia}
        nome = {'Prensa': 'Maquina', 'Equipamento': 'NomeDaBase', 'Torno': 'NomeDaClasse'}
    wp = max(_larg(v3, 'Prensa', 'Torno'), _larg(v2, 'Maquina'))
    wo, we = max(_larg(v3, 'OrdemDeServico'), _larg(v2, 'OrdemDeServico')), wp if inicio else _larg(v3, 'Equipamento')
    vao, y0 = 60, 80
    total = 2 * wp + vao                                   # as duas filhas mandam na largura da esquerda
    centro = 40 + total / 2
    xo, xe = centro - wo / 2, centro - we / 2
    y1 = y0 + altura(v3['OrdemDeServico']) + 90
    y2 = y1 + altura(cx['Equipamento']) + 90
    w2, w3 = _larg(v3, 'Servico', 'Equipe'), _larg(v3, 'Tecnico')
    x2 = 40 + total + 110
    x3 = x2 + w2 + 150
    ys = y0 + altura(v3['StatusDaOrdem']) + 50
    pos = {'OrdemDeServico': (xo, y0, wo), 'Equipamento': (xe, y1, we), 'Prensa': (40, y2, wp), 'Torno': (40 + wp + vao, y2, wp),
           'StatusDaOrdem': (x2, y0, 210), 'Servico': (x2, ys, w2), 'StatusDaMaquina': (x2, y1, 210), 'Equipe': (x2, y2, w2), 'Tecnico': (x3, y2, w3)}
    cel = d.texto('titulo', 'O cadastro da oficina · versão 3' + (' (para completar)' if inicio else ''), 40, 30, 700, 30)
    for n, (x, y, w) in pos.items():
        cel += caixa(n, nome.get(n, n), cx[n], x, y, w)
    tipo = {(g, p): t for g, p, t in c.ligacoes(c.OFICINA_8['X'])}
    if inicio:
        cel += d.texto('t2', 'Ligações para prender:', x3, y1 - 6, 300, 30)
        for k in range(2):
            cel += triangulo(f's{k}', solta=(x3 + 60 + 90 * k, y1 + 200, x3 + 60 + 90 * k, y1 + 60))
    else:
        for f in ('Prensa', 'Torno'):
            x, _, w = pos[f]
            cel += triangulo(f'h{f}', f, 'Equipamento', pontos=((x + w / 2, y2 - 46), (centro, y2 - 46)))
    cel += d7.ligacao('l1', 'OrdemDeServico', 'Equipamento', 'seta', d7.DESCE, vertical=True)
    cel += d7.ligacao('l2', 'OrdemDeServico', 'Servico', tipo['OrdemDeServico', 'Servico'], d7.lados(y0, altura(cx['OrdemDeServico']), ys, altura(cx['Servico']), ys + 60))
    cel += d7.ligacao('l3', 'Equipe', 'Tecnico', tipo['Equipe', 'Tecnico'], d7.lados(y2, altura(cx['Equipe']), y2, altura(cx['Tecnico']), y2 + 60))
    return cel, x3 + w3 + 40, y2 + max(altura(cx['Prensa']), altura(v3['Torno']), altura(cx['Equipe'])) + 40


def pecas():
    cel = d.texto('t', 'Peças da herança: clique na peça, Ctrl+C, vá ao seu diagrama, Ctrl+V', 40, 30, 760, 30)
    cel += caixa('abs', 'NomeDaBase', {'tipo': 'classe', 'dados': d.VAZIA[0], 'metodos': d.VAZIA[1], 'abstrata': True}, 40, 90, 300)
    cel += triangulo('p0', solta=(440, 230, 440, 100))
    cel += d.texto('n0', '<b>Herança</b><br>sai da filha; o triângulo encosta na base<br>leia: "é um"', 490, 105, 330, 80, EST_NOTA)
    cel += d.texto('n1', '<b>{abstract}</b>, embaixo do nome: ninguém faz <b>new</b> dessa classe', 40, 270, 460, 40, EST_NOTA)
    d.arquivo(ALUNO / 'Pecas_Heranca.drawio', 'Peças', cel, 860, 350)


def desenhos():
    return ((GAB / 'AT03_OsPersonagens.drawio', IMG / 'diagrama_personagens.png', familia(c.AT03_SOL, '', 'Personagem', ('Guerreiro', 'Mago', 'Arqueiro'))),
            (ALUNO / 'AT04_JogosEscolares.drawio', IMG_AT / 'at04_inicio.png', familia(c.AT04_SOL, 'AT04 · Os jogos escolares', 'Atleta', ('Corredor', 'Nadador'), 'Delegacao', soltas=True)),
            (GAB / 'AT04_JogosEscolares_solucao.drawio', IMG_GAB / 'at04_solucao.png', familia(c.AT04_SOL, 'AT04 · Os jogos escolares', 'Atleta', ('Corredor', 'Nadador'), 'Delegacao')),
            (ALUNO / 'AT05_Oficina_v3.drawio', IMG_AT / 'at05_inicio.png', oficina(inicio=True)),
            (GAB / 'AT05_Oficina_v3_solucao.drawio', GAB / 'AT05_Oficina_v3_solucao.png', oficina()),
            (GAB / 'AT06_EstanteDeJogos_solucao.drawio', IMG_GAB / 'at06_solucao.png', familia(c.AT06_SOL, 'AT06 · A estante de jogos', 'Jogo', ('JogoDigital', 'JogoFisico'))),
            (c.ALUNO / 'Exemplo_RedeSocial' / 'Diagramas' / 'Diagrama_de_Classes.drawio', IMG / 'diagrama_rede.png', familia(c.EXEMPLO, '', 'Publicacao', ('Foto', 'Video'))))


def main(imagens):
    pecas()
    pares = [(ALUNO / 'Pecas_Heranca.drawio', IMG / 'pecas_heranca.png')]
    for arq, img, (cel, w, h) in desenhos():
        d.arquivo(arq, 'Diagrama', cel, w, h)
        pares.append((arq, img))
    if imagens:
        with ThreadPoolExecutor(5) as ex:
            for f in ex.map(cap.um_diagrama, pares):
                print(f.relative_to(c.AULA), flush=True)
        shutil.copyfile(IMG / 'diagrama_rede.png', c.ALUNO / 'Exemplo_RedeSocial' / 'Diagramas' / 'Diagrama_de_Classes.png')


if __name__ == '__main__':
    main('imagens' in sys.argv)
