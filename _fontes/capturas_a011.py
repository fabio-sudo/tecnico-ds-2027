# -*- coding: utf-8 -*-
"""Capturas da Aula 11 de LOG no draw.io: imagens dos fluxogramas que percorrem um vetor. Usa as funções da Aula 10.
Uso: python capturas_a011.py [diagramas] [variantes] [so=TRECHO]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a010 as c10
import capturas_drawio as cd

AULA = cd.LOG / 'Aula_011'
G = AULA / 'Material_do_Docente' / 'Gabaritos'
BUILD = Path(__file__).parent / 'build' / 'a011_telas'
DIAGRAMAS = {
    AULA / 'Atividades/drawio/Exemplo_PercorrerVetor.drawio': AULA / 'img/exemplo_percorrer_vetor.png',
    G / 'drawio/AT04_RankingDaRodada_fluxograma.drawio': G / 'img/at04_fluxograma.png',
    G / 'drawio/AT05_ResumoDoTurno_fluxograma.drawio': G / 'img/at05_fluxograma.png',
}
VARIANTES = {
    AULA / 'img/exemplo_percorrer_vetor.png': [BUILD / 'percorrer_slide.png', AULA / 'img/exemplo_percorrer_vetor_diagrama.png'],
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
