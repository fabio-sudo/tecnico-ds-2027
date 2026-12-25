# -*- coding: utf-8 -*-
"""Gera os diagramas de classes da Aula 5 de Programação Back-End (.drawio): a folha de peças, o exemplo resolvido, os arquivos de
início das atividades e os gabaritos.

As caixas dos exemplos e dos gabaritos nascem do código C# (codigo_be_a005.ler), então o diagrama e o código não divergem.
Cada dado e cada método é uma linha própria da caixa, como na forma de classe do draw.io: Ctrl+Enter copia a linha e a caixa cresce.
Uso: python drawio_be_a005.py
"""
import math
from html import escape

from PIL import ImageFont

import codigo_be_a005 as c
from drawio_a001 import EST_NOTA, EST_TITULO

ALUNO = c.AULA / 'Atividades' / 'drawio'
GAB = c.DOC / 'Gabaritos' / 'drawio'
TAM, LINHA, TOPO, TOPO_LISTA, DIVISA = 15, 28, 38, 54, 8

_PAI = ('swimlane;fontStyle=1;align=center;verticalAlign=middle;childLayout=stackLayout;horizontal=1;startSize={topo};horizontalStack=0;resizeParent=1;'
        'resizeParentMax=0;resizeLast=0;collapsible=0;marginBottom=0;html=1;whiteSpace=wrap;rounded=0;fontSize=17;strokeWidth=2;'
        'fillColor={fundo};strokeColor={cor};swimlaneFillColor=#ffffff;')
CLASSE = _PAI.format(topo=TOPO, fundo='#dae8fc', cor='#0B4F9C')
LISTA = _PAI.format(topo=TOPO_LISTA, fundo='#ffe6cc', cor='#C05A00')
ITEM = (f'text;html=1;align=left;verticalAlign=middle;spacingLeft=10;spacingRight=4;fontSize={TAM};strokeColor=none;fillColor=none;'
        'overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;')
LINHA_DIV = ('line;strokeWidth=2;strokeColor=#0B4F9C;fillColor=none;align=left;verticalAlign=middle;spacingTop=-1;spacingLeft=3;spacingRight=3;'
             'rotatable=0;labelPosition=right;points=[];portConstraint=eastwest;')
SETA = 'edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=open;endSize=14;strokeWidth=2;strokeColor=#36393d;fontSize=16;'
ROTULO = 'edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=16;fontStyle=1;labelBackgroundColor=#ffffff;'
ENUM = '«enumeration»'
_FONTE = ImageFont.truetype('arial.ttf', TAM)


def largura(textos, minimo=210):
    return max(minimo, math.ceil((max(_FONTE.getlength(t) for t in textos) + 30) / 10) * 10)


def altura(dados, metodos, lista=False):
    return (TOPO_LISTA if lista else TOPO) + LINHA * (len(dados) + len(metodos)) + (0 if lista else DIVISA)


def _v(valor, html=False):
    """Texto do rótulo: o draw.io lê HTML, e o arquivo é XML."""
    return escape(valor if html else escape(valor, quote=False))


def caixa(i, nome, dados, metodos, x, y, w=None, lista=False):
    w = w or largura(dados + metodos)
    y0 = TOPO_LISTA if lista else TOPO
    titulo = f'<span style="font-weight: normal; font-size: 14px;">{ENUM}</span><br>{nome}' if lista else nome
    cel = [f'<mxCell id="{i}" value="{_v(titulo, lista)}" style="{LISTA if lista else CLASSE}" vertex="1" parent="1">'
           f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{altura(dados, metodos, lista)}" as="geometry"/></mxCell>']
    filhos = [(t, ITEM, LINHA) for t in dados] + ([] if lista else [('', LINHA_DIV, DIVISA)] + [(t, ITEM, LINHA) for t in metodos])
    for k, (t, est, h) in enumerate(filhos):
        cel.append(f'<mxCell id="{i}-{k}" value="{_v(t)}" style="{est}" vertex="1" connectable="0" parent="{i}">'
                   f'<mxGeometry y="{y0}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        y0 += h
    return cel


def seta(i, de, para, solta=None, vertical=False, muitos='0..*', um='1', estilo=''):
    """de e para são os ids das caixas; solta=(x1, y1, x2, y2) é a peça ainda desligada."""
    lig = '' if solta else f' source="{de}" target="{para}"'
    pontos = (f'<mxPoint x="{solta[0]}" y="{solta[1]}" as="sourcePoint"/><mxPoint x="{solta[2]}" y="{solta[3]}" as="targetPoint"/>' if solta else '')
    desl = ((26, 16), (16, -24)) if vertical else ((26, -14), (-28, -14))
    cel = [f'<mxCell id="{i}" value="" style="{SETA}{estilo}" edge="1" parent="1"{lig}><mxGeometry relative="1" as="geometry">{pontos}</mxGeometry></mxCell>']
    for k, (t, pos, (dx, dy)) in enumerate(((muitos, -1, desl[0]), (um, 1, desl[1]))):
        cel.append(f'<mxCell id="{i}-{k}" value="{t}" style="{ROTULO}" vertex="1" connectable="0" parent="{i}"><mxGeometry x="{pos}" relative="1" as="geometry">'
                   f'<mxPoint x="{dx}" y="{dy}" as="offset"/></mxGeometry></mxCell>')
    return cel


def texto(i, t, x, y, w, h, estilo=EST_TITULO):
    return [f'<mxCell id="{i}" value="{_v(t, "<" in t)}" style="{estilo}" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>']


def arquivo(destino, pagina, celulas, w, h):
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(f'<mxfile host="drawio" type="device"><diagram id="be-a005" name="{escape(pagina)}"><mxGraphModel dx="900" dy="700" grid="1" gridSize="10" '
                       f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{w}" pageHeight="{h}" math="0" shadow="0"><root>'
                       '<mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(celulas) + '</root></mxGraphModel></diagram></mxfile>', encoding='utf-8')
    print(destino.name)


VAZIA = (['+ Dado: tipo'], ['+ Metodo(): resposta'])
VALORES = ['Valor']


def do_codigo(projeto, titulo=None, lado=130, mude=(), vertical=False, trocada=False):
    """O diagrama do projeto. Deitado: quem guarda à esquerda, quem é guardado à direita e as listas embaixo de quem as usa.
    Em pé (a oficina): quem guarda em cima, quem é guardado embaixo e as listas à direita. mude: trocas de linhas (os erros da AT04)."""
    cx = {n: {**v, 'dados': list(v['dados']), 'metodos': list(v['metodos'])} for n, v in c.ler(projeto).items()}
    for nome, parte, de, para in mude:
        i = cx[nome][parte].index(de)
        cx[nome][parte][i:i + 1] = [para] if para else []
    [(guarda, guardado)] = c.seta(projeto)
    dono = {n: next(k for k in (guarda, guardado) if any(d.endswith(': ' + n) for d in c.ler(projeto)[k]['dados'])) for n in cx if cx[n]['tipo'] == 'lista'}
    y0 = 80 if titulo else 40
    a, b = cx[guarda], cx[guardado]
    wa, wb = largura(a['dados'] + a['metodos']), largura(b['dados'] + b['metodos'])
    ha, hb = altura(a['dados'], a['metodos']), altura(b['dados'], b['metodos'])
    cel = texto('titulo', titulo, 40, 30, 640, 30) if titulo else []
    if vertical:
        wa = wb = max(wa, wb)
        pos = {guarda: (40, y0), guardado: (40, y0 + ha + 100)}
        lis = {n: (40 + wa + 60, pos[d][1]) for n, d in dono.items()}
    else:
        pos = {guarda: (40, y0), guardado: (40 + wa + lado, y0)}
        lis = {n: (pos[d][0], y0 + (ha if d == guarda else hb) + 40) for n, d in dono.items()}
    cel += caixa(guarda, guarda, a['dados'], a['metodos'], *pos[guarda], wa) + caixa(guardado, guardado, b['dados'], b['metodos'], *pos[guardado], wb)
    fim_x, fim_y = pos[guardado][0] + wb, max(pos[guardado][1] + hb, y0 + ha)
    for n, (x, y) in lis.items():
        w = largura(cx[n]['dados'] + [ENUM, n + '   '], 200)
        cel += caixa(n, n, cx[n]['dados'], [], x, y, w, lista=True)
        fim_x, fim_y = max(fim_x, x + w), max(fim_y, y + altura(cx[n]['dados'], [], True))
    if vertical:
        est = 'exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0.5;entryY=0;entryDx=0;entryDy=0;'
    else:
        ya = 60 / ha
        est = f'exitX=1;exitY={ya:.4f};exitDx=0;exitDy=0;entryX=0;entryY={60 / hb:.4f};entryDx=0;entryDy=0;'
    if trocada:
        est = f'exitX=0;exitY={60 / hb:.4f};exitDx=0;exitDy=0;entryX=1;entryY={ya:.4f};entryDx=0;entryDy=0;'
        s = seta('seta', guardado, guarda, muitos='1', um='0..*', estilo=est)
        s = [t.replace('x="26" y="-14"', 'x="-20" y="-14"').replace('x="-28" y="-14"', 'x="30" y="-14"') for t in s]
        cel += s
    else:
        cel += seta('seta', guarda, guardado, vertical=vertical, estilo=est)
    return cel, fim_x + 40, fim_y + 40


# Os seis erros da AT04, um para cada item D1 a D6 da lista de verificação
ERROS_4 = (('StatusDaFase', 'dados', 'Bloqueada', 'Fechada'), ('Chefe', 'dados', '+ Vida: int', '+ Vida: string'), ('Chefe', 'dados', '- VidaMaxima: int = 100', '+ VidaMaxima: int = 100'),
           ('Fase', 'metodos', '+ Vencer()', None))    # D5, D2, D4 e D3; o do D1 (nome da lista) e o do D6 (seta) ficam em main()


def pecas():
    cel = texto('t', 'Peças do diagrama de classes: clique na peça, Ctrl+C, vá ao seu diagrama, Ctrl+V', 40, 30, 760, 30)
    cel += caixa('classe', 'NomeDaClasse', *VAZIA, 40, 90, 300)
    cel += caixa('lista', 'NomeDaLista', VALORES, [], 400, 90, 220, lista=True)
    cel += seta('seta', '', '', solta=(40, 290, 200, 290))
    cel += seta('setape', '', '', solta=(280, 250, 280, 370), vertical=True)
    nota = ('<b>Como ler</b><br>+ é public: as outras partes do programa enxergam.<br>- não é public: só a classe usa.<br>nome: tipo<br>'
            'Metodo(nome: tipo): tipo da resposta<br>A seta sai de quem guarda e aponta para quem é guardado.')
    cel += texto('nota', nota, 400, 250, 400, 140, EST_NOTA)
    arquivo(ALUNO / 'Pecas_Diagrama_de_Classes.drawio', 'Peças', cel, 850, 480)


def inicios():
    cel = texto('t', 'AT03 · O quadro de missões', 40, 30, 640, 30)
    cel += caixa('c1', 'NomeDaClasse', *VAZIA, 40, 80, 330) + caixa('c2', 'NomeDaClasse', *VAZIA, 510, 80, 330)
    cel += caixa('l1', 'NomeDaLista', VALORES, [], 40, 400, 220, lista=True) + seta('s', '', '', solta=(520, 330, 680, 330))
    arquivo(ALUNO / 'AT03_QuadroDeMissoes.drawio', 'Diagrama', cel, 900, 560)
    w = largura(c.ler(c.SA1)['OrdemDeServico']['metodos'])
    cel = texto('t', 'AT05 · O cadastro da oficina · versão 1', 40, 30, 640, 30)
    cel += caixa('c1', 'NomeDaClasse', *VAZIA, 40, 80, w) + caixa('c2', 'NomeDaClasse', *VAZIA, 40, 500, w)
    x = 40 + w + 60
    cel += caixa('l1', 'NomeDaLista', VALORES, [], x, 80, 220, lista=True) + caixa('l2', 'NomeDaLista', VALORES, [], x, 500, 220, lista=True)
    cel += seta('s', '', '', solta=(x + 100, 300, x + 100, 420), vertical=True)
    arquivo(ALUNO / 'AT05_Oficina.drawio', 'Diagrama', cel, x + 260, 960)


def apoio():
    """AT07: as caixas da oficina com os nomes prontos e as lacunas."""
    lac = '________'
    cx = c.ler(c.SA1)
    w = largura(cx['OrdemDeServico']['metodos'])
    ordem = (['+ Numero: int', f'+ Maquina: {lac}', f'+ {lac}: string', f'+ Status: {lac}', f'+ {lac}: {lac}'],
             ['+ OrdemDeServico(numero: int, maquina: Maquina, servico: string)', f'+ Iniciar({lac}: string)', f'+ {lac}()', f'+ DescreverStatus(): {lac}'])
    maq = ([f'{lac} TemperaturaMaxima: int = 150', f'+ Nome: {lac}', f'+ {lac}: int', '+ Status: StatusDaMaquina', f'+ Ano: {lac}', f'+ {lac}: int'],
           [f'+ Maquina(nome: string, limite: {lac}, ano: int)', f'+ RegistrarLeitura({lac}: int)', f'+ CalcularSituacao(): {lac}', f'+ {lac}()', '+ VoltarAOperar()', f'+ {lac}(): string'])
    y2 = 80 + altura(*ordem) + 100
    x = 40 + w + 60
    cel = texto('t', 'AT07 · Apoio: o cadastro da oficina, para completar', 40, 30, 640, 30)
    cel += caixa('OrdemDeServico', 'OrdemDeServico', *ordem, 40, 80, w) + caixa('Maquina', 'Maquina', *maq, 40, y2, w)
    cel += caixa('l1', 'StatusDaOrdem', ['Aberta', lac, lac], [], x, 80, 220, lista=True) + caixa('l2', lac, ['Operando', lac], [], x, y2, 220, lista=True)
    cel += seta('s', '', '', solta=(x + 100, 260, x + 100, 380), vertical=True)
    arquivo(ALUNO / 'AT07_Oficina_apoio.drawio', 'Diagrama', cel, x + 260, y2 + altura(*maq) + 40)


def main():
    pecas()
    inicios()
    apoio()
    for destino, projeto, titulo, extra in (
            (ALUNO / 'AT01_Festival.drawio', c.AT01, 'O festival', {}),
            (ALUNO / 'AT04_FaseDoChefe_para_conferir.drawio', c.AT04, 'AT04 · A fase e o chefe (tem 6 erros)', {'mude': ERROS_4, 'trocada': True}),
            (ALUNO / 'AT06_ReservaDaQuadra.drawio', c.AT06, 'AT06 · A reserva da quadra', {}),
            (GAB / 'AT02_GolEJogador_solucao.drawio', c.EX_GOL, None, {}),
            (GAB / 'AT03_QuadroDeMissoes_solucao.drawio', c.AT03, 'AT03 · O quadro de missões', {}),
            (GAB / 'AT04_FaseDoChefe_solucao.drawio', c.AT04, 'AT04 · A fase e o chefe', {}),
            (GAB / 'AT05_Oficina_solucao.drawio', c.SA1, 'O cadastro da oficina · versão 1', {'vertical': True}),
            (c.BUILD.parent / 'biblioteca_a005.drawio', c.BIBLIOTECA, None, {})):
        cel, w, h = do_codigo(projeto, titulo, **extra)
        if projeto is c.AT04 and extra:    # o erro do item D1: a lista com outro nome
            cel = [x.replace('<br>StatusDaFase'.replace('<', '&lt;').replace('>', '&gt;'), '&lt;br&gt;StatusFase') for x in cel]
        arquivo(destino, 'Diagrama', cel, w, h)


if __name__ == '__main__':
    main()
