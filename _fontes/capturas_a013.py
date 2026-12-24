# -*- coding: utf-8 -*-
"""Capturas da Aula 13 de LOG no draw.io: imagens dos fluxogramas da leitura do arquivo. Usa as funções da Aula 10.
Uso: python capturas_a013.py [diagramas] [variantes] [so=TRECHO]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a010 as c10
import capturas_drawio as cd

AULA = cd.LOG / 'Aula_013'
G = AULA / 'Material_do_Docente' / 'Gabaritos'
BUILD = Path(__file__).parent / 'build' / 'a013_telas'
DIAGRAMAS = {
    AULA / 'Atividades/drawio/Exemplo_LerPassos.drawio': AULA / 'img/exemplo_ler_passos.png',
    G / 'drawio/AT05_LerColetor_fluxograma.drawio': G / 'img/at05_ler_coletor.png',
}
VARIANTES = {
    AULA / 'img/exemplo_ler_passos.png': [BUILD / 'ler_slide.png', AULA / 'img/exemplo_ler_passos_diagrama.png'],
}
c10.AULA = AULA      # um_diagrama mostra os caminhos a partir da pasta desta aula


def main():
    so = next((a[3:] for a in sys.argv[1:] if a.startswith('so=')), '')
    pedidos = {a for a in sys.argv[1:] if not a.startswith('so=')} or {'diagramas', 'variantes'}
    if 'diagramas' in pedidos:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            for origem, destino in DIAGRAMAS.items():
                if so in origem.name:
                    c10.um_diagrama(nav, origem, destino)
            nav.close()
    if 'variantes' in pedidos:
        for origem, destinos in VARIANTES.items():
            for destino in destinos:
                destino.parent.mkdir(parents=True, exist_ok=True)
                cd.variante_slide(origem, destino)


if __name__ == '__main__':
    main()
