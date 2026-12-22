# -*- coding: utf-8 -*-
"""Figuras A e B da dinâmica AT02 (Aula 1 de LOG). Uso: python figuras_at02.py <pasta>"""
import sys
from pathlib import Path
import diagramas_a001 as d

CM = 40
TRACO = "fill='none' stroke='#1B2430' stroke-width='3'"


def figura_a():
    x0, y0 = 80, 50
    c = f"<rect x='{x0}' y='{y0}' width='{8 * CM}' height='{4 * CM}' {TRACO}/>"
    for cx in (x0 + 1 * CM, x0 + 7 * CM):
        c += f"<circle cx='{cx}' cy='{y0 + 2 * CM}' r='{0.5 * CM}' {TRACO}/>"
    c += f"<rect x='{x0 + 3.25 * CM}' y='{y0 + 1.25 * CM}' width='{1.5 * CM}' height='{1.5 * CM}' {TRACO}/>"
    c += d.texto(240, y0 + 4 * CM + 40, 'FIGURA A — Chapa com dois furos (aprox. 8 cm × 4 cm)', 14, '#5B6B7F')
    return d.svg(480, 290, c, 'Figura A da dinâmica: chapa com dois furos')


def figura_b():
    x0, y0 = 120, 40
    p = ' '.join(f'{x0 + x * CM},{y0 + y * CM}' for x, y in [(0, 0), (2, 0), (2, 4), (6, 4), (6, 6), (0, 6)])
    c = f"<polygon points='{p}' {TRACO}/>"
    c += f"<circle cx='{x0 + 1 * CM}' cy='{y0 + 1 * CM}' r='{0.5 * CM}' {TRACO}/>"
    c += f"<circle cx='{x0 + 5 * CM}' cy='{y0 + 5 * CM}' r='{0.5 * CM}' {TRACO}/>"
    c += (f"<line x1='{x0}' y1='{y0 + 6 * CM}' x2='{x0 + 2 * CM}' y2='{y0 + 4 * CM}' stroke='#1B2430' "
          "stroke-width='2.5' stroke-dasharray='8 6'/>")
    c += d.texto(240, y0 + 6 * CM + 40, 'FIGURA B — Suporte em L (aprox. 6 cm × 6 cm)', 14, '#5B6B7F')
    return d.svg(480, 340, c, 'Figura B da dinâmica: suporte em L')


if __name__ == '__main__':
    pasta = Path(sys.argv[1])
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / 'figura_A.svg').write_text(figura_a(), encoding='utf-8')
    (pasta / 'figura_B.svg').write_text(figura_b(), encoding='utf-8')
    print('Figuras geradas em', pasta)
