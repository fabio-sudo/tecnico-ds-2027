# -*- coding: utf-8 -*-
"""Capturas da Aula 6 de LOG no draw.io: imagens dos fluxogramas com decisão, telas do tutorial do docente e telas
novas do Guia do draw.io (seção 12: o losango e as saídas Sim e Não). Usa as funções de capturas_drawio.py.

A interface do draw.io mudou desde as capturas das Aulas 1 e 2 (painel Formas com "Recentes" e "Bloco de rascunho";
aviso "Adicione o draw.io ao seu assistente de IA"). As posições abaixo são as da interface em 22/12/2026.
Uso: python capturas_a006.py [diagramas] [tutorial] [guia] [variantes]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_drawio as cd
import drawio_a006 as d6
from drawio_a006 import _arquivo

AULA = cd.LOG / 'Aula_006'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
BUILD = Path(__file__).parent / 'build' / 'a006'

DIAGRAMAS = {
    D / 'Legenda_Simbolos_com_Decisao.drawio': AULA / 'img/legenda_com_decisao.png',
    D / 'Exemplo_BarraDeEnergia.drawio': AULA / 'img/exemplo_barra_de_energia.png',
    D / 'Exemplo_PassaDeFase.drawio': AULA / 'img/exemplo_passa_de_fase.png',
    D / 'Exemplo_CartoesFutsal.drawio': AULA / 'img/exemplo_cartoes_futsal.png',
    G / 'AT03_BonusArtilheiro_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at03_solucao.png',
    G / 'AT05_P07_Critico_solucao.drawio': AULA / 'Material_do_Docente/Gabaritos/img/at05_solucao.png',
}
# Versões sem título e sem nota: slides (build) e material do aluno (img/*_diagrama.png)
VARIANTES = {
    AULA / 'img/exemplo_barra_de_energia.png': [BUILD / 'barra_slide.png', AULA / 'img/exemplo_barra_de_energia_diagrama.png'],
    AULA / 'img/exemplo_passa_de_fase.png': [BUILD / 'passa_slide.png', AULA / 'img/exemplo_passa_de_fase_diagrama.png'],
    AULA / 'img/exemplo_cartoes_futsal.png': [BUILD / 'cartoes_slide.png', AULA / 'img/exemplo_cartoes_futsal_diagrama.png'],
}
TUTORIAL = {
    D / 'Exemplo_PassaDeFase.drawio': 'tutorial_01_exemplo_passa_de_fase',
    D / 'AT03_BonusArtilheiro_inicio.drawio': 'tutorial_02_at03_inicio',
    G / 'AT03_BonusArtilheiro_solucao.drawio': 'tutorial_03_at03_solucao',
    D / 'AT05_P07_inicio.drawio': 'tutorial_04_at05_inicio',
    G / 'AT05_P07_Critico_solucao.drawio': 'tutorial_05_at05_solucao',
}
LOSANGO_NO_PAINEL = (156, 395, 40, 40)   # Formas > Geral: 2ª linha, 4º símbolo (pixels CSS)
VAZIO = (800, 690)                       # um ponto vazio da área de desenho


def fechar_banner(pg):
    """Fecha o aviso "Adicione o draw.io ao seu assistente de IA", se aparecer: o X é a imagem dentro do aviso."""
    x = pg.locator('.geBanner img')
    for _ in range(6):
        if x.count() and x.first.is_visible():
            x.first.click()
            pg.wait_for_timeout(1200)   # o aviso some com uma transição de 1 s
            return
        pg.wait_for_timeout(500)


def abrir(pg, arquivo=None):
    cd.abrir_editor(pg, arquivo)
    fechar_banner(pg)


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
        abrir(pg, origem)
        pg.keyboard.press('Escape')
        pg.keyboard.press('Control+Shift+H')   # ajustar à janela
        pg.wait_for_timeout(1500)
        cd.fechar_aviso(pg)
        fechar_banner(pg)
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(destino_dir / f'{nome}.png'))
        print('tutorial:', nome)
        pg.close()
    ctx.close()


def arquivo_seta_sem_rotulo() -> Path:
    """Losango ligado a uma caixa por uma seta ainda sem rótulo (para a tela de escrever o Sim)."""
    cel = [d6.no(0, 'D', 'gols ≥ 3?', d6.CX, 200), d6.no(1, 'E', 'Mostrar "Bônus!"', d6.LADO, 232),
           d6.lig(1, 0, 1, '', saida=(1, 0.5), entrada=(0, 0.5))]
    caminho = BUILD / 'guia_seta_sem_rotulo.drawio'
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(_arquivo('Seta sem rótulo', cel), encoding='utf-8')
    return caminho


def guia(nav):
    ctx = nav.new_context(viewport={'width': 1280, 'height': 800}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    pg = ctx.new_page()

    def foto(nome, marcas=()):
        caminho = cd.IMG_GUIA / f'{nome}.png'
        pg.screenshot(path=str(caminho))
        if marcas:
            cd.marcar(caminho, marcas)
        print('tela:', caminho.name)

    # 16. O losango no painel Formas e o losango inserido, com a pergunta
    abrir(pg)
    x, y, w, h = LOSANGO_NO_PAINEL
    pg.mouse.click(x + w / 2, y + h / 2)
    pg.wait_for_timeout(700)
    pg.keyboard.press('F2')                 # editar o texto da forma selecionada
    pg.wait_for_timeout(400)
    pg.keyboard.type('gols ≥ 3?', delay=40)
    pg.wait_for_timeout(300)
    pg.mouse.click(*VAZIO)
    pg.wait_for_timeout(500)
    # aumentar o losango (80 x 80 no início): selecionar e arrastar o canto de baixo, à direita
    t = pg.get_by_text('gols ≥ 3?', exact=True).first.bounding_box()
    cx, cy = t['x'] + t['width'] / 2, t['y'] + t['height'] / 2
    pg.mouse.click(cx, cy - 25)
    pg.wait_for_timeout(400)
    pg.mouse.move(cx + 40, cy + 40)
    pg.mouse.down()
    pg.mouse.move(cx + 80, cy + 60, steps=8)
    pg.mouse.move(cx + 110, cy + 70, steps=8)
    pg.mouse.up()
    pg.wait_for_timeout(400)
    pg.mouse.click(*VAZIO)
    pg.wait_for_timeout(500)
    l, t2 = cx - 40, cy - 40          # o canto de cima, à esquerda, não sai do lugar
    marca2 = (l - 14, t2 - 14, 150 + 28, 110 + 28, 2)
    foto('drawio_16_losango_inserido', [(x - 4, y - 4, w + 8, h + 8, 1), marca2])
    pg.close()

    # 17. Escrever "Sim" na seta: clique duplo no meio da seta, digitar, clicar fora
    pg = ctx.new_page()
    abrir(pg, arquivo_seta_sem_rotulo())
    pg.wait_for_timeout(800)
    tl = pg.get_by_text('gols ≥ 3?', exact=True).first.bounding_box()
    tb = pg.get_by_text('Mostrar "Bônus!"', exact=True).first.bounding_box()
    cl, cb = tl['x'] + tl['width'] / 2, tb['x'] + tb['width'] / 2
    zoom = (cb - cl) / (d6.LADO - d6.CX)
    meio_x = ((cl + d6.TAM['D'][0] / 2 * zoom) + (cb - d6.TAM['E'][0] / 2 * zoom)) / 2
    meio_y = tl['y'] + tl['height'] / 2
    pg.mouse.dblclick(meio_x, meio_y)
    pg.wait_for_timeout(500)
    pg.keyboard.type('Sim', delay=60)
    pg.wait_for_timeout(300)
    pg.mouse.click(*VAZIO)
    pg.wait_for_timeout(500)
    foto('drawio_17_seta_com_sim', [(meio_x - 40, meio_y - 24, 80, 48, 1)])
    pg.close()

    # 18. O exemplo pronto: as duas saídas rotuladas e os dois caminhos que se juntam
    pg = ctx.new_page()
    abrir(pg, D / 'Exemplo_PassaDeFase.drawio')
    pg.keyboard.press('Escape')
    pg.keyboard.press('Control+Shift+H')
    pg.wait_for_timeout(1500)
    fechar_banner(pg)
    marcas = []
    for n, rot in ((1, 'Sim'), (2, 'Não')):
        marcas.append(cd.caixa(pg.get_by_text(rot, exact=True), n, folga=10))
    marcas.append(cd.caixa(pg.get_by_text('Fim', exact=True), 3, folga=14))
    foto('drawio_18_saidas_e_juncao', marcas)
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
