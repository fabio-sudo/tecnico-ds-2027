# -*- coding: utf-8 -*-
"""Capturas da Aula 8 de LOG no draw.io: imagens dos fluxogramas (exemplo da revisão, solução da AT01 e da recuperação) e a
tela do tutorial do docente. Usa as funções de capturas_drawio.py e de capturas_a007.py.
Uso: python capturas_a008.py [diagramas] [tutorial] [variantes]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a007 as c7
import capturas_drawio as cd

AULA = cd.LOG / 'Aula_008'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
BUILD = Path(__file__).parent / 'build' / 'a008'
DIAGRAMAS = {
    D / 'Exemplo_ControleDoVideogame.drawio': AULA / 'img/exemplo_controle_do_videogame.png',
    G / 'AT01_ParadaNosBoxes_fluxograma.drawio': GI / 'at01_fluxograma.png',
    G / 'Recuperacao_Compressor_solucao.drawio': GI / 'recuperacao_compressor.png',
}
VARIANTES = {AULA / 'img/exemplo_controle_do_videogame.png': [BUILD / 'controle_slide.png', AULA / 'img/exemplo_controle_do_videogame_diagrama.png']}


def diagramas(nav):
    ctx = nav.new_context(viewport={'width': 1250, 'height': 1600}, locale='pt-BR', device_scale_factor=2)
    pg = ctx.new_page()
    for origem, destino in DIAGRAMAS.items():
        destino.parent.mkdir(parents=True, exist_ok=True)
        pg.goto(cd.VIEWER + cd.hash_r(origem), wait_until='networkidle', timeout=120000)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(destino))
        cd.recortar(destino)
        print('diagrama:', destino.relative_to(AULA))
    ctx.close()


def tutorial(nav):
    destino = AULA / 'Material_do_Docente' / 'img' / 'tutorial_01_exemplo_controle.png'
    destino.parent.mkdir(parents=True, exist_ok=True)
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    c7.editor(ctx, D / 'Exemplo_ControleDoVideogame.drawio', destino)
    ctx.close()


def main():
    pedidos = set(sys.argv[1:]) or {'diagramas', 'tutorial', 'variantes'}
    if pedidos != {'variantes'}:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            if 'diagramas' in pedidos:
                diagramas(nav)
            if 'tutorial' in pedidos:
                tutorial(nav)
            nav.close()
    if 'variantes' in pedidos or 'diagramas' in pedidos:
        for origem, destinos in VARIANTES.items():
            for destino in destinos:
                destino.parent.mkdir(parents=True, exist_ok=True)
                cd.variante_slide(origem, destino)


if __name__ == '__main__':
    main()
