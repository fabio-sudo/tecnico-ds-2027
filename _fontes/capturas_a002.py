# -*- coding: utf-8 -*-
"""Capturas da Aula 2 de LOG no draw.io: imagens dos fluxogramas, telas do tutorial do docente e telas novas do
Guia do draw.io (símbolos do fluxograma e copiar da legenda). Usa as funções de capturas_drawio.py.
Uso: python capturas_a002.py [diagramas] [tutorial] [guia] [variantes]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_drawio as cd

AULA = cd.LOG / 'Aula_002'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
BUILD = Path(__file__).parent / 'build' / 'a002'

DIAGRAMAS = {
    D / 'Legenda_Simbolos_Fluxograma.drawio': AULA / 'img/legenda_simbolos.png',
    D / 'Exemplo_Saldo_de_Gols.drawio': AULA / 'img/exemplo_saldo_de_gols.png',
    D / 'Exemplo_Pontuacao_Videogame.drawio': AULA / 'img/exemplo_pontuacao_videogame.png',
    D / 'AT02_Dois_Turnos_para_converter.drawio': AULA / 'img/at02_para_converter.png',
    D / 'AT04_Inspecao_com_erros.drawio': AULA / 'img/at04_inspecao_com_erros.png',
    D / 'AT07_Fechamento_embaralhado.drawio': AULA / 'img/at07_fechamento_embaralhado.png',
    G / 'AT02_Dois_Turnos_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at02_solucao.png',
    G / 'AT04_Inspecao_corrigido.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at04_corrigido.png',
    G / 'AT05_Fechamento_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at05_solucao.png',
    G / 'AT06_Fechamento_4_contas_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at06_solucao.png',
}
# Versões sem título e sem nota: slides (build) e material do aluno (img/*_diagrama.png)
VARIANTES = {
    AULA / 'img/exemplo_saldo_de_gols.png': [BUILD / 'saldo_slide.png', AULA / 'img/exemplo_saldo_de_gols_diagrama.png'],
    AULA / 'img/exemplo_pontuacao_videogame.png': [BUILD / 'pontuacao_slide.png',
                                                   AULA / 'img/exemplo_pontuacao_videogame_diagrama.png'],
    AULA / 'img/at04_inspecao_com_erros.png': [BUILD / 'at04_slide.png', AULA / 'img/at04_inspecao_com_erros_diagrama.png'],
    AULA / 'img/at02_para_converter.png': [BUILD / 'at02_slide.png', AULA / 'img/at02_para_converter_diagrama.png'],
}
TUTORIAL = {
    D / 'Exemplo_Saldo_de_Gols.drawio': 'tutorial_01_exemplo_saldo_pronto',
    D / 'AT02_Dois_Turnos_para_converter.drawio': 'tutorial_02_at02_inicio',
    G / 'AT02_Dois_Turnos_solucao.drawio': 'tutorial_03_at02_solucao',
    D / 'AT05_Fechamento_inicio.drawio': 'tutorial_04_at05_inicio',
    D / 'AT07_Fechamento_embaralhado.drawio': 'tutorial_05_at07_inicio',
    G / 'AT05_Fechamento_solucao.drawio': 'tutorial_06_at05_solucao',
}


def diagramas(nav):
    ctx = nav.new_context(viewport={'width': 900, 'height': 1500}, locale='pt-BR', device_scale_factor=2)
    pg = ctx.new_page()
    for origem, destino in DIAGRAMAS.items():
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


def tutorial(nav):
    destino_dir = AULA / 'Material_do_Docente' / 'img'
    destino_dir.mkdir(parents=True, exist_ok=True)
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    for origem, nome in TUTORIAL.items():
        pg = ctx.new_page()
        cd.abrir_editor(pg, origem)
        pg.keyboard.press('Escape')
        pg.keyboard.press('Control+Shift+H')
        pg.wait_for_timeout(1500)
        cd.fechar_aviso(pg)
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(destino_dir / f'{nome}.png'))
        print('tutorial:', nome)
        pg.close()
    ctx.close()


def guia(nav):
    ctx = nav.new_context(viewport={'width': 1280, 'height': 800}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    pg = ctx.new_page()

    def foto(nome, marcas=()):
        caminho = cd.IMG_GUIA / f'{nome}.png'
        pg.screenshot(path=str(caminho))
        if marcas:
            cd.marcar(caminho, marcas)
        print('tela:', caminho.name)

    # 13. Os três símbolos no painel Formas (seção Geral)
    cd.abrir_editor(pg)
    foto('drawio_13_simbolos_no_painel', [(198, 280, 44, 38, 1), (198, 325, 44, 38, 2), (22, 280, 44, 38, 3)])
    # 14. Paralelogramo inserido, com texto
    pg.mouse.click(220, 344)
    pg.wait_for_timeout(700)
    pg.mouse.dblclick(604, 426)
    pg.wait_for_timeout(500)
    pg.keyboard.type('Ler os gols marcados', delay=40)
    pg.wait_for_timeout(300)
    pg.mouse.click(800, 690)
    pg.wait_for_timeout(400)
    foto('drawio_14_paralelogramo_inserido', [(198, 325, 44, 38, 1), (500, 380, 210, 95, 2)])
    pg.close()
    # 15. Copiar um símbolo da legenda (selecionar, Ctrl+C, Ctrl+V)
    pg = ctx.new_page()
    cd.abrir_editor(pg, D / 'Legenda_Simbolos_Fluxograma.drawio')
    alvo = pg.get_by_text('Ler...', exact=True).first.bounding_box()
    pg.mouse.click(alvo['x'] + alvo['width'] / 2, alvo['y'] + alvo['height'] / 2)
    pg.wait_for_timeout(400)
    pg.keyboard.press('Control+c')
    pg.keyboard.press('Control+v')
    pg.wait_for_timeout(500)
    for _ in range(22):  # afasta a cópia para baixo (Shift + seta move de 10 em 10)
        pg.keyboard.press('Shift+ArrowDown')
    pg.wait_for_timeout(600)
    copia = pg.get_by_text('Ler...', exact=True).last.bounding_box()
    foto('drawio_15_copiar_da_legenda', [(alvo['x'] - 30, alvo['y'] - 20, alvo['width'] + 60, alvo['height'] + 40, 1),
                                         (copia['x'] - 30, copia['y'] - 20, copia['width'] + 60, copia['height'] + 40, 2)])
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
