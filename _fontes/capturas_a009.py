# -*- coding: utf-8 -*-
"""Capturas da Aula 9 de LOG no draw.io: imagens dos fluxogramas com repetição (a seta que volta), telas do tutorial do
docente e telas novas do Guia do draw.io (seção 14). Usa as funções de capturas_drawio.py, capturas_a006.py e
capturas_a007.py.
Uso: python capturas_a009.py [diagramas] [tutorial] [guia] [variantes]   (sem argumentos, faz tudo)
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

import capturas_a007 as c7
import capturas_drawio as cd
import capturas_a006 as c6
import drawio_a009 as d9

AULA = cd.LOG / 'Aula_009'
D = AULA / 'Atividades' / 'drawio'
G = AULA / 'Material_do_Docente' / 'Gabaritos' / 'drawio'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
BUILD = Path(__file__).parent / 'build' / 'a009'
DIAGRAMAS = {
    D / 'Exemplo_Vidas.drawio': AULA / 'img/exemplo_vidas.png',
    D / 'Exemplo_VoltasNaPista.drawio': AULA / 'img/exemplo_voltas_na_pista.png',
    D / 'AT01_SenhaDaFase.drawio': AULA / 'img/at01_caixas_para_ligar.png',
    G / 'AT01_SenhaDaFase_solucao.drawio': GI / 'at01_fluxograma.png',
    G / 'AT03_NarradorDaPartida_fluxograma.drawio': GI / 'at03_fluxograma.png',
    G / 'AT05_MenuMonitorDeTurno_fluxograma.drawio': GI / 'at05_fluxograma.png',
}
VARIANTES = {
    AULA / 'img/exemplo_vidas.png': [BUILD / 'vidas_slide.png', AULA / 'img/exemplo_vidas_diagrama.png'],
    AULA / 'img/exemplo_voltas_na_pista.png': [BUILD / 'voltas_slide.png', AULA / 'img/exemplo_voltas_na_pista_diagrama.png'],
    AULA / 'img/at01_caixas_para_ligar.png': [BUILD / 'senha_caixas_slide.png'],
    GI / 'at03_fluxograma.png': [BUILD / 'narrador_slide.png'],
    GI / 'at05_fluxograma.png': [BUILD / 'menu_slide.png'],
}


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


def centro(pg, texto):
    b = pg.get_by_text(texto, exact=True).first.bounding_box()
    return b['x'] + b['width'] / 2, b['y'] + b['height'] / 2


def escala(pg, passo, pergunta):
    """Unidades do desenho: do centro do losango (330) ao centro da coluna da direita (570 + 140)."""
    return (centro(pg, passo)[0] - centro(pg, pergunta)[0]) / 380


def tutorial(nav):
    pasta = AULA / 'Material_do_Docente' / 'img'
    pasta.mkdir(parents=True, exist_ok=True)
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)
    c7.editor(ctx, D / 'Exemplo_Vidas.drawio', pasta / 'tutorial_01_exemplo_vidas.png')
    ctx.close()


def guia(nav):
    ctx = nav.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=cd.ESCALA)

    def antes(pg):     # 1: o último passo de dentro; 2: a pergunta
        z = escala(pg, 'Ler a senha', 'senha ≠ 2027?')
        px, py = centro(pg, 'Ler a senha')
        dx, dy = centro(pg, 'senha ≠ 2027?')
        return [(px - 140 * z - 8, py - 28 * z - 8, 280 * z + 16, 56 * z + 16, 1),
                (dx - 140 * z - 8, dy - 60 * z - 8, 280 * z + 16, 120 * z + 16, 2)]

    c7.editor(ctx, D / 'AT01_SenhaDaFase.drawio', cd.IMG_GUIA / 'drawio_21_caixas_para_ligar.png', antes)
    ligar_seta_que_volta(ctx)
    ctx.close()


def ligar_seta_que_volta(ctx):
    """O gesto do aluno: do ponto da direita do último passo até a ponta de cima do losango (o exemplo das vidas, sem a
    seta que volta). A rota é a que o próprio draw.io escolhe."""
    arq = BUILD / 'guia_vidas_sem_a_volta.drawio'
    arq.parent.mkdir(parents=True, exist_ok=True)
    xml = d9.laco(*d9.VIDAS)
    ini = xml.index('<mxCell id="e50"')
    arq.write_text(xml[:ini] + xml[xml.index('</mxCell>', ini) + len('</mxCell>'):], encoding='utf-8')
    pg = ctx.new_page()
    c6.abrir(pg, arq)
    pg.keyboard.press('Escape')
    pg.keyboard.press('Control+Shift+H')
    pg.wait_for_timeout(1500)
    cd.fechar_aviso(pg)
    c6.fechar_banner(pg)
    z = escala(pg, 'Mostrar "A partida continua!"', 'vidas > 0?')
    lx, ly = centro(pg, 'Ler quantas vidas restaram')
    dx, dy = centro(pg, 'vidas > 0?')
    pg.mouse.move(lx + 60 * z, ly, steps=5)
    pg.wait_for_timeout(700)
    x0, y0 = lx + 131 * z, ly          # o ponto do meio do lado direito (o paralelogramo é inclinado)
    x1, y1 = dx, dy - 60 * z           # a ponta de cima do losango
    pg.mouse.move(x0, y0, steps=8)
    pg.wait_for_timeout(500)
    pg.mouse.down()
    pg.mouse.move(x1, y1 + 6, steps=25)
    pg.wait_for_timeout(300)
    pg.mouse.move(x1, y1, steps=4)
    pg.wait_for_timeout(500)
    f = cd.IMG_GUIA / 'drawio_22_ligando_a_seta_que_volta.png'
    pg.screenshot(path=str(f))
    cd.marcar(f, [(x0 - 14, y0 - 14, 28, 28, 1), (x1 - 14, y1 - 14, 28, 28, 2)])
    pg.mouse.up()
    pg.wait_for_timeout(700)
    # a seta sai reta, por cima das caixas: no painel Conector, o botão "Reto" abre a lista; "Ortogonal" é o 2º desenho
    botao = pg.get_by_text('Reto', exact=True).first
    marca = cd.caixa(botao, 1)
    botao.click()
    pg.wait_for_timeout(900)
    item = pg.locator('.mxPopupMenu [title="Ortogonal"]').first
    f = cd.IMG_GUIA / 'drawio_23_menu_ortogonal.png'
    pg.screenshot(path=str(f))
    cd.marcar(f, [marca, cd.caixa(item, 2)])
    print('tela:', f.name)
    item.click()
    pg.wait_for_timeout(900)
    # o draw.io passa a linha por trás das caixas: arrasta o ponto do meio do trecho em pé para a direita delas
    pontos = pg.evaluate("[...document.querySelectorAll('svg image')].map(e => {const r = e.getBoundingClientRect();"
                         " return [r.x + r.width / 2, r.y + r.height / 2, r.width]}).filter(v => v[2] < 20)")
    hx, hy, _ = min(pontos, key=lambda h: abs(h[1] - (ly + dy - 80 * z) / 2) + abs(h[0] - (dx + lx) / 2))
    f = cd.IMG_GUIA / 'drawio_24_arrastar_o_trecho.png'
    pg.screenshot(path=str(f))
    cd.marcar(f, [(hx - 13, hy - 13, 26, 26, 1), (lx + 176 * z, hy - 13, 26, 26, 2)])
    print('tela:', f.name)
    pg.mouse.move(hx, hy)
    pg.wait_for_timeout(200)
    pg.mouse.down()
    pg.mouse.move(lx + 190 * z, hy, steps=20)
    pg.wait_for_timeout(300)
    pg.mouse.up()
    pg.wait_for_timeout(600)
    pg.mouse.click(dx + 420 * z, dy + 270 * z)      # clica fora, para soltar a seleção
    pg.wait_for_timeout(500)
    f = cd.IMG_GUIA / 'drawio_25_seta_que_volta.png'
    pg.screenshot(path=str(f))
    cd.marcar(f, depois_vidas(pg))
    print('tela:', f.name)
    pg.close()


def depois_vidas(pg):   # o Guia do aluno mostra o exemplo, não a solução da AT01
    z = escala(pg, 'Mostrar "A partida continua!"', 'vidas > 0?')
    px, _ = centro(pg, 'Mostrar "A partida continua!"')
    lx, ly = centro(pg, 'Ler quantas vidas restaram')
    dx, dy = centro(pg, 'vidas > 0?')
    sx, sy = centro(pg, 'Sim')
    nx, ny = centro(pg, 'Não')
    return [(dx + 8, dy - 100 * z, (px + 200 * z) - dx, 22 * z, 1), (sx - 26, sy - 18, 52, 36, 2), (nx - 26, ny - 18, 52, 36, 3)]


def main():
    pedidos = set(sys.argv[1:]) or {'diagramas', 'tutorial', 'guia', 'variantes'}
    if pedidos != {'variantes'}:
        with sync_playwright() as p:
            nav = p.chromium.launch(channel='msedge', headless=True)
            for nome, f in (('diagramas', diagramas), ('tutorial', tutorial), ('guia', guia)):
                if nome in pedidos:
                    f(nav)
            nav.close()
    if pedidos & {'variantes', 'diagramas'}:
        for origem, destinos in VARIANTES.items():
            for destino in destinos:
                destino.parent.mkdir(parents=True, exist_ok=True)
                cd.variante_slide(origem, destino)


if __name__ == '__main__':
    main()
