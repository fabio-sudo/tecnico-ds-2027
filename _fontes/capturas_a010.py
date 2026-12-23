# -*- coding: utf-8 -*-
"""Capturas da Aula 10 de LOG no draw.io: imagens dos fluxogramas com contagem e a tela do tutorial do docente.
Usa as funções das Aulas 1, 7 e 9.
Uso: python capturas_a010.py [diagramas] [tutorial] [variantes] [so=TRECHO]   (sem argumentos, faz tudo; so= limita os
     diagramas aos arquivos com esse trecho no nome, para rodar vários processos ao mesmo tempo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a007 as c7
import capturas_drawio as cd

AULA = cd.LOG / 'Aula_010'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
BUILD = Path(__file__).parent / 'build' / 'a010_telas'
DIAGRAMAS = {
    D / 'Exemplo_Aquecimento.drawio': AULA / 'img/exemplo_aquecimento.png',
    D / 'Exemplo_GolsDoCraque.drawio': AULA / 'img/exemplo_gols_do_craque.png',
    D / 'AT01_ContagemDaLargada.drawio': AULA / 'img/at01_caixas_para_ligar.png',
    G / 'AT01_ContagemDaLargada_solucao.drawio': GI / 'at01_fluxograma.png',
    G / 'AT03_Campeonato_fluxograma.drawio': GI / 'at03_fluxograma.png',
    G / 'AT05_RegistrarLeituras_fluxograma.drawio': GI / 'at05_fluxograma.png',
}
VARIANTES = {
    AULA / 'img/exemplo_aquecimento.png': [BUILD / 'aquecimento_slide.png', AULA / 'img/exemplo_aquecimento_diagrama.png'],
    AULA / 'img/exemplo_gols_do_craque.png': [BUILD / 'craque_slide.png', AULA / 'img/exemplo_gols_do_craque_diagrama.png'],
    AULA / 'img/at01_caixas_para_ligar.png': [BUILD / 'largada_caixas_slide.png'],
}


def um_diagrama(nav, origem, destino):
    """Abre o visualizador e espera o texto Fim aparecer. A rede falha às vezes: tenta até 4 vezes."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    for tentativa in range(1, 5):
        ctx = nav.new_context(viewport={'width': 1250, 'height': 1700}, locale='pt-BR', device_scale_factor=2)
        pg = ctx.new_page()
        try:
            pg.goto(cd.VIEWER + cd.hash_r(origem), wait_until='domcontentloaded', timeout=30000)
            pg.get_by_text('Fim', exact=True).first.wait_for(timeout=25000)
            pg.wait_for_timeout(2500)
            pg.screenshot(path=str(destino))
            cd.recortar(destino)
            print('diagrama:', destino.relative_to(AULA))
            return
        except Exception as e:
            print(f'tentativa {tentativa} de {origem.stem}: {str(e).splitlines()[0][:90]}')
        finally:
            ctx.close()
    raise SystemExit(f'não consegui capturar {origem.name}')


def tutorial(nav):
    pasta = AULA / 'Material_do_Docente' / 'img'
    pasta.mkdir(parents=True, exist_ok=True)
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    c7.editor(ctx, D / 'Exemplo_Aquecimento.drawio', pasta / 'tutorial_01_exemplo_aquecimento.png')
    ctx.close()


def main():
    so = next((a[3:] for a in sys.argv[1:] if a.startswith('so=')), '')
    pedidos = {a for a in sys.argv[1:] if not a.startswith('so=')} or {'diagramas', 'tutorial', 'variantes'}
    if pedidos != {'variantes'}:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            if 'diagramas' in pedidos:
                for origem, destino in DIAGRAMAS.items():
                    if so in origem.name:
                        um_diagrama(nav, origem, destino)
            if 'tutorial' in pedidos:
                tutorial(nav)
            nav.close()
    if 'variantes' in pedidos:
        for origem, destinos in VARIANTES.items():
            for destino in destinos:
                destino.parent.mkdir(parents=True, exist_ok=True)
                cd.variante_slide(origem, destino)


if __name__ == '__main__':
    main()
