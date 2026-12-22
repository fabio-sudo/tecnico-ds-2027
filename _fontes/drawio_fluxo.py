# -*- coding: utf-8 -*-
"""Gera o fluxograma da SA1 (LOG) em XML do draw.io, o arquivo .drawio e o link #R para abrir no editor."""
import zlib, base64, urllib.parse, os, sys
E = "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeWidth=2;fontSize=14;"
def v(i, val, st, x, y, w, h):
    return f'<mxCell id="{i}" value="{val}" style="{st}whiteSpace=wrap;html=1;fontSize=15;" vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>'
def e(i, s, t, val="", extra="", pts=()):
    pp = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts)
    geo = f'<mxGeometry relative="1" as="geometry"><Array as="points">{pp}</Array></mxGeometry>' if pts else '<mxGeometry relative="1" as="geometry"/>'
    return f'<mxCell id="{i}" value="{val}" style="{E}{extra}" edge="1" parent="1" source="{s}" target="{t}">{geo}</mxCell>'
TERM = "ellipse;fillColor=#dae8fc;strokeColor=#6c8ebf;"
IO = "shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;fillColor=#fff2cc;strokeColor=#d6b656;"
DEC = "rhombus;fillColor=#f8cecc;strokeColor=#b85450;"
PROC = "rounded=0;fillColor=#ffffff;strokeColor=#36393d;"
cells = [
 v("ini", "Início", TERM, 300, 20, 120, 50),
 v("ler", "Ler temperatura&lt;br&gt;e vibração", IO, 265, 110, 190, 60),
 v("d1", "temperatura ≥ 85&lt;br&gt;ou vibração ≥ 11?", DEC, 250, 210, 220, 120),
 v("crit", "alerta = CRÍTICO", PROC + "fillColor=#f8cecc;", 540, 240, 170, 60),
 v("d2", "temperatura ≥ 70&lt;br&gt;ou vibração ≥ 7?", DEC, 250, 370, 220, 120),
 v("aten", "alerta = ATENÇÃO", PROC + "fillColor=#ffe6cc;", 540, 400, 170, 60),
 v("norm", "alerta = NORMAL", PROC + "fillColor=#d5e8d4;", 275, 530, 170, 60),
 v("most", "Mostrar alerta", IO, 265, 630, 190, 60),
 v("fim", "Fim", TERM, 300, 730, 120, 50),
 e("e1", "ini", "ler"), e("e2", "ler", "d1"), e("e3", "d1", "crit", "sim"), e("e4", "d1", "d2", "não"),
 e("e5", "d2", "aten", "sim"), e("e6", "d2", "norm", "não"), e("e7", "norm", "most"),
 e("e8", "crit", "most", "", "exitX=1;exitY=0.5;entryX=1;entryY=0.5;", [(760, 270), (760, 660)]),
 e("e9", "aten", "most", "", "exitX=0.5;exitY=1;entryX=1;entryY=0.5;", [(625, 660)]),
 e("e10", "most", "fim"),
]
xml = ('<mxGraphModel dx="1100" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" '
       'pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
       + "".join(cells) + "</root></mxGraphModel>")
arquivo = f'<mxfile host="app.diagrams.net"><diagram name="Fluxograma SA1" id="sa1">{xml}</diagram></mxfile>'
saida = sys.argv[1]
open(os.path.join(saida, "fluxograma-alerta-sa1.drawio"), "w", encoding="utf-8").write(arquivo)
c = zlib.compressobj(9, zlib.DEFLATED, -15)
raw = c.compress(urllib.parse.quote(arquivo, safe="~()*!.'").encode()) + c.flush()
print("https://app.diagrams.net/?splash=0&lang=pt-br&ui=kennedy&dark=0&libs=general;flowchart#R" + urllib.parse.quote(base64.b64encode(raw).decode(), safe=""))
