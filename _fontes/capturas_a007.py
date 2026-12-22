# -*- coding: utf-8 -*-
"""Capturas da Aula 7 de LOG no draw.io: imagens dos fluxogramas em cascata (decisão encadeada), telas do tutorial do
docente e telas novas do Guia do draw.io (seção 13: losangos em cascata). Usa as funções de capturas_drawio.py e de
capturas_a006.py (a interface do draw.io de 22/12/2026, com o aviso que é fechado antes da captura).

O Guia do aluno usa só os exemplos (barra de energia): a solução da P-07 fica no material do docente.
Uso: python capturas_a007.py [diagramas] [tutorial] [guia] [variantes]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a006 as c6
import capturas_drawio as cd
import drawio_a006 as d6
import drawio_a007 as d7

AULA = cd.LOG / 'Aula_007'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
BUILD = Path(__file__).parent / 'build' / 'a007'
A6 = cd.LOG / 'Aula_006' / 'Material_do_Docente' / 'Gabaritos' / 'drawio' / 'AT05_P07_Critico_solucao.drawio'

DIAGRAMAS = {
    D / 'Exemplo_BarraCompleta.drawio': AULA / 'img/exemplo_barra_completa.png',
    D / 'Exemplo_ResultadoDaPartida.drawio': AULA / 'img/exemplo_resultado_da_partida.png',
    G / 'AT02_NivelDoJogador_fluxograma.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at02_fluxograma.png',
    G / 'AT05_P07_TresFaixas_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at05_solucao.png',
}
PASSO1 = AULA / 'Material_do_Docente/Gabaritos/img/at05_passo1_tres_faixas.png'   # p07_tres_faixas(), abaixo
VARIANTES = {   # sem título e sem nota: slides (build) e material do aluno (img/*_diagrama.png)
    AULA / 'img/exemplo_barra_completa.png': [BUILD / 'barra_slide.png', AULA / 'img/exemplo_barra_completa_diagrama.png'],
    AULA / 'img/exemplo_resultado_da_partida.png': [BUILD / 'partida_slide.png'],
    AULA / 'Material_do_Docente/Gabaritos/img/at02_fluxograma.png': [BUILD / 'nivel_slide.png'],
}


def barra_um_losango() -> Path:
    """A barra da Aula 6 com um só losango (PERIGO ou OK): o ponto de partida da tela do Guia."""
    caminho = BUILD / 'guia_barra_um_losango.drawio'
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(d7.cascata('A barra de energia: um losango (Aula 6)', [('E', 'Ler a energia')],
                                  [('energia ≤ 25?', 'Mostrar "Barra: PERIGO (vermelha)"')],
                                  'Mostrar "Barra: OK (verde)"'), encoding='utf-8')
    return caminho


def p07_tres_faixas() -> Path:
    """Passo intermediário da Parte A da AT05 (só para o gabarito): a faixa ATENÇÃO, ainda sem a recusa."""
    titulo, antes, perguntas, ultima = d7.P07
    caminho = BUILD / 'tutorial_p07_tres_faixas.drawio'
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(d7.cascata('SA2 — Prensa P-07: só as três faixas, ainda sem a recusa (AT05, Parte A, passo 1)', antes, perguntas[1:], ultima),
                       encoding='utf-8')
    return caminho


TUTORIAL = {   # (arquivo, nome da tela): no editor, só o que cabe legível; a solução vai como imagem do diagrama
    'tutorial_01_exemplo_barra_completa': lambda: D / 'Exemplo_BarraCompleta.drawio',
    'tutorial_02_p07_fim_da_aula6': lambda: A6,
}


def diagramas(nav):
    ctx = nav.new_context(viewport={'width': 1100, 'height': 1600}, locale='pt-BR', device_scale_factor=2)
    pg = ctx.new_page()
    for origem, destino in list(DIAGRAMAS.items()) + [(p07_tres_faixas(), PASSO1)]:
        destino.parent.mkdir(parents=True, exist_ok=True)
        pg.goto(cd.VIEWER + cd.hash_r(origem), wait_until='networkidle', timeout=120000)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(destino))
        cd.recortar(destino)
        print('diagrama:', destino.relative_to(AULA))
    ctx.close()


def variantes():
    for origem, destinos in VARIANTES.items():
        for destino in destinos:
            destino.parent.mkdir(parents=True, exist_ok=True)
            cd.variante_slide(origem, destino)


def editor(ctx, arquivo, destino, marcas=None):
    pg = ctx.new_page()
    c6.abrir(pg, arquivo)
    pg.keyboard.press('Escape')
    pg.keyboard.press('Control+Shift+H')   # ajustar à janela
    pg.wait_for_timeout(1500)
    cd.fechar_aviso(pg)
    c6.fechar_banner(pg)
    pg.wait_for_timeout(400)
    m = marcas(pg) if marcas else []
    pg.screenshot(path=str(destino))
    if m:
        cd.marcar(destino, m)
    print('tela:', destino.name)
    pg.close()


def tutorial(nav):
    destino_dir = AULA / 'Material_do_Docente' / 'img'
    destino_dir.mkdir(parents=True, exist_ok=True)
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    for nome, arquivo in TUTORIAL.items():
        editor(ctx, arquivo(), destino_dir / f'{nome}.png')
    ctx.close()


def guia(nav):
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)

    def centro(pg, texto):
        b = pg.get_by_text(texto, exact=True).first.bounding_box()
        return b['x'] + b['width'] / 2, b['y'] + b['height'] / 2

    def zoom(pg, pergunta, sim):
        # centro do losango (x = CX) e centro da caixa do Sim (x = 560 + 140): 370 unidades do desenho
        return (centro(pg, sim)[0] - centro(pg, pergunta)[0]) / 370

    def marcas_antes(pg):
        # 1: a seta entre a leitura e o losango, onde entra a pergunta nova (a mais grave vem primeiro)
        z = zoom(pg, 'energia ≤ 25?', 'Mostrar "Barra: PERIGO (vermelha)"')
        lx, ly = centro(pg, 'Ler a energia')
        dx, dy = centro(pg, 'energia ≤ 25?')
        y1 = ly + 28 * z   # da borda de baixo da leitura até o fim do losango: a seta e o losango do PERIGO
        return [(dx - 140 * z - 8, y1 + 2, 280 * z + 16, dy + 60 * z + 8 - (y1 + 2), 1)]

    def marcas_depois(pg):
        z = zoom(pg, 'energia ≤ 0?', 'Mostrar "FIM DE JOGO"')
        dx, dy = centro(pg, 'energia ≤ 0?')
        sx, sy = centro(pg, 'Mostrar "FIM DE JOGO"')
        return [(dx - 140 * z - 8, dy - 60 * z - 8, 280 * z + 16, 120 * z + 16, 1),
                (sx - 140 * z - 8, sy - 28 * z - 8, 280 * z + 16, 56 * z + 16, 2),
                cd.caixa(pg.get_by_text('Fim', exact=True), 3, folga=14)]

    editor(ctx, barra_um_losango(), cd.IMG_GUIA / 'drawio_19_um_losango.png', marcas_antes)
    editor(ctx, D / 'Exemplo_BarraCompleta.drawio', cd.IMG_GUIA / 'drawio_20_losangos_em_cascata.png', marcas_depois)
    ctx.close()


def main():
    pedidos = set(sys.argv[1:]) or {'diagramas', 'tutorial', 'guia', 'variantes'}
    if pedidos != {'variantes'}:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            if 'diagramas' in pedidos:
                diagramas(nav)
            if 'tutorial' in pedidos:
                tutorial(nav)
            if 'guia' in pedidos:
                guia(nav)
            nav.close()
    if 'variantes' in pedidos or 'diagramas' in pedidos:
        variantes()


if __name__ == '__main__':
    main()
