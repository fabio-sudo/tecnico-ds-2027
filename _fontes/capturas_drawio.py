# -*- coding: utf-8 -*-
"""Captura telas reais do draw.io (app.diagrams.net) para o guia passo a passo e gera as imagens dos diagramas da Aula 1.

Usa o Microsoft Edge instalado, em modo headless, via Playwright (pip install playwright; não baixa navegador).
Precisa de internet. As telas mostram a interface do draw.io na data da captura; ela pode mudar com o tempo.
Uso: python capturas_drawio.py [guia] [diagramas]   (sem argumentos, faz os dois)
"""
import base64
import sys
import urllib.parse
import zlib
from datetime import date
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
AULA = LOG / 'Aula_001'
IMG_GUIA = LOG / 'Ferramentas' / 'img'
EDITOR = 'https://app.diagrams.net/?lang=pt-br&splash=0'
VIEWER = 'https://viewer.diagrams.net/?lightbox=1&nav=0&toolbar=0'
ESCALA = 1.5
LARANJA = (232, 119, 30)
DATA_CAPTURA = date.today()

# Diagramas a renderizar: arquivo .drawio -> PNG
DIAGRAMAS = {
    AULA / 'Atividades/drawio/Exemplo_Escovar_os_Dentes.drawio': AULA / 'img/exemplo_escovar_os_dentes.png',
    AULA / 'Atividades/drawio/Exemplo_Total_de_Dois_Turnos.drawio': AULA / 'img/exemplo_total_de_dois_turnos.png',
    AULA / 'Atividades/drawio/Exemplo_Cobrar_Penalti.drawio': AULA / 'img/exemplo_cobrar_penalti.png',
    AULA / 'Atividades/drawio/Exemplo_Comecar_Partida_Videogame.drawio': AULA / 'img/exemplo_comecar_partida_videogame.png',
    AULA / 'Atividades/drawio/AT03_Fazer_Cafe_embaralhado.drawio': AULA / 'img/at03_fazer_cafe_embaralhado.png',
    AULA / 'Atividades/drawio/AT07_Pecas_Boas_embaralhado.drawio': AULA / 'img/at07_pecas_boas_embaralhado.png',
    AULA / 'Material_do_Docente/Gabaritos/drawio/AT03_Fazer_Cafe_solucao.drawio':
        AULA / 'Material_do_Docente/Gabaritos/img/at03_fazer_cafe_solucao.png',
    AULA / 'Material_do_Docente/Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio':
        AULA / 'Material_do_Docente/Gabaritos/img/at05_pecas_boas_solucao.png',
    AULA / 'Material_do_Docente/Gabaritos/drawio/AT06_Percentual_de_Refugo_solucao.drawio':
        AULA / 'Material_do_Docente/Gabaritos/img/at06_percentual_de_refugo_solucao.png',
}


def hash_r(arquivo: Path) -> str:
    """Conteúdo do arquivo no formato #R do draw.io (deflate cru + base64)."""
    co = zlib.compressobj(9, zlib.DEFLATED, -15)
    xml = urllib.parse.quote(arquivo.read_text(encoding='utf-8'), safe="~()*!.'")
    dados = base64.b64encode(co.compress(xml.encode()) + co.flush()).decode()
    return '#R' + urllib.parse.quote(dados, safe='')


def fonte(tam):
    for nome in ('arialbd.ttf', 'Arial Bold.ttf', 'DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def marcar(caminho: Path, marcas):
    """Desenha retângulos laranja numerados. marcas: [(x, y, w, h, numero)] em pixels CSS."""
    im = Image.open(caminho).convert('RGB')
    d = ImageDraw.Draw(im)
    f = fonte(int(15 * ESCALA))
    for x, y, w, h, n in [m for m in marcas if m]:
        x, y, w, h = (v * ESCALA for v in (x, y, w, h))
        d.rounded_rectangle([x, y, x + w, y + h], radius=int(6 * ESCALA), outline=LARANJA, width=int(3 * ESCALA))
        r = 13 * ESCALA
        cx, cy = x, y
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LARANJA)
        d.text((cx, cy), str(n), fill='white', font=f, anchor='mm')
    im.save(caminho, optimize=True)


def caixa(localizador, numero, folga=6):
    """Marca em volta de um elemento da página (ou nada, se ele não estiver visível)."""
    b = localizador.bounding_box() if localizador.count() else None
    if not b:
        print('  aviso: elemento não encontrado para a marca', numero)
        return None
    return (b['x'] - folga, b['y'] - folga, b['width'] + 2 * folga, b['height'] + 2 * folga, numero)


def fechar_aviso(pg):
    """Fecha o aviso 'Você está usando a nova interface', se aparecer."""
    aviso = pg.get_by_text('Usar Clássica')
    t = aviso.first.bounding_box() if aviso.count() else None
    if t:
        pg.mouse.click(t['x'] + t['width'] + 36, t['y'] + t['height'] / 2)
        pg.wait_for_timeout(400)


def abrir_editor(pg, arquivo=None):
    pg.goto(EDITOR + (hash_r(arquivo) if arquivo else ''), wait_until='networkidle', timeout=120000)
    pg.wait_for_timeout(2000)
    fechar_aviso(pg)


def guia(navegador):
    IMG_GUIA.mkdir(parents=True, exist_ok=True)
    ctx = navegador.new_context(viewport={'width': 1280, 'height': 800}, locale='pt-BR', device_scale_factor=ESCALA)
    pg = ctx.new_page()

    def foto(nome, marcas=()):
        caminho = IMG_GUIA / f'{nome}.png'
        pg.screenshot(path=str(caminho))
        if marcas:
            marcar(caminho, marcas)
        print('tela:', caminho.name)

    # 1. Tela inicial
    abrir_editor(pg)
    foto('drawio_01_tela_inicial', [(14, 12, 64, 32, 1), (12, 66, 244, 680, 2), (268, 60, 684, 680, 3),
                                     (962, 66, 308, 680, 4), (764, 750, 180, 44, 5)])
    # 2. Inserir uma caixa (retângulo arredondado da seção Geral)
    pg.mouse.click(88, 299)
    pg.wait_for_timeout(700)
    foto('drawio_02_inserir_caixa', [(66, 280, 44, 38, 1), (520, 380, 170, 92, 2)])
    # 3. Escrever o texto do passo
    pg.mouse.dblclick(604, 426)
    pg.wait_for_timeout(500)
    pg.keyboard.type('Pegar a escova', delay=40)
    pg.wait_for_timeout(300)
    foto('drawio_03_escrever_passo', [(520, 380, 170, 92, 1)])
    pg.mouse.click(800, 690)
    pg.wait_for_timeout(300)
    # 4. Seta para criar o próximo passo
    pg.mouse.click(604, 426)
    pg.wait_for_timeout(500)
    foto('drawio_04_seta_proximo_passo', [(586, 478, 36, 36, 1)])
    pg.mouse.click(604, 496)
    pg.wait_for_timeout(800)
    etapa = pg.get_by_text('Etapa', exact=True).bounding_box()
    foto('drawio_05_escolher_etapa', [(etapa['x'] - 14, etapa['y'] - 50, etapa['width'] + 28, etapa['height'] + 58, 1)])
    pg.get_by_text('Etapa', exact=True).click()
    pg.wait_for_timeout(800)
    pg.keyboard.type('Colocar pasta na escova', delay=40)
    pg.wait_for_timeout(300)
    pg.mouse.click(800, 700)
    pg.wait_for_timeout(400)
    foto('drawio_06_dois_passos_ligados', [(530, 380, 150, 240, 1)])
    # 7. Menu Arquivo
    pg.mouse.click(44, 28)
    pg.wait_for_timeout(700)
    itens = {t: pg.get_by_text(t, exact=True).first.bounding_box() for t in ('Abrir de', 'Salvar como...', 'Exportar...')}
    foto('drawio_07_menu_arquivo', [(14, b['y'] - 6, 150, b['height'] + 12, n)
                                     for n, b in enumerate(itens.values(), start=1)])
    # 8. Salvar como
    pg.get_by_text('Salvar como...', exact=True).first.click()
    pg.wait_for_timeout(1200)
    foto('drawio_08_salvar_como', [caixa(pg.locator('input[type=text]:visible').last, 1),
                                   caixa(pg.get_by_text('Dispositivo', exact=True).first, 2),
                                   caixa(pg.get_by_role('button', name='Salvar').last, 3)])
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(500)
    # 9. Exportar como imagem
    pg.mouse.click(44, 28)
    pg.wait_for_timeout(600)
    pg.get_by_text('Exportar...', exact=True).first.click()
    pg.wait_for_timeout(1200)
    foto('drawio_09_exportar', [caixa(pg.get_by_text('PNG', exact=True).first, 1),
                                caixa(pg.get_by_role('button', name='Exportar PNG').first, 2)])
    pg.keyboard.press('Escape')
    pg.wait_for_timeout(500)
    # 10. Abrir de > Dispositivo
    pg.mouse.click(44, 28)
    pg.wait_for_timeout(600)
    pg.get_by_text('Abrir de', exact=True).first.hover()
    pg.wait_for_timeout(800)
    foto('drawio_10_abrir_de', [caixa(pg.get_by_text('Abrir de', exact=True).first, 1),
                                caixa(pg.get_by_text('Dispositivo...', exact=True).first, 2)])
    pg.keyboard.press('Escape')
    # 11. Ligar caixas que já existem (arquivo da AT03), em uma página nova (só o # mudaria, sem recarregar)
    pg.close()
    pg = ctx.new_page()
    abrir_editor(pg, AULA / 'Atividades/drawio/AT03_Fazer_Cafe_embaralhado.drawio')
    pg.mouse.click(434, 524)  # seleciona Início
    pg.wait_for_timeout(500)
    pg.mouse.move(434, 593)
    pg.mouse.down()
    for k in range(1, 21):
        pg.mouse.move(434 + (764 - 434) * k / 20, 593 + (234 - 593) * k / 20)
        pg.wait_for_timeout(30)
    pg.wait_for_timeout(300)
    foto('drawio_11_ligar_caixas_arrastando', [(416, 576, 36, 36, 1), (634, 206, 262, 58, 2)])
    pg.mouse.up()
    pg.wait_for_timeout(600)
    pg.mouse.click(1000, 700)
    pg.wait_for_timeout(400)
    foto('drawio_12_caixas_ligadas', [(300, 200, 600, 360, 1)])
    ctx.close()


def recortar(caminho: Path, margem=24):
    im = Image.open(caminho).convert('RGB')
    fundo = Image.new('RGB', im.size, (255, 255, 255))
    caixa = ImageChops.difference(im, fundo).getbbox()
    if caixa:
        x0, y0, x1, y1 = caixa
        im = im.crop((max(0, x0 - margem), max(0, y0 - margem), min(im.width, x1 + margem), min(im.height, y1 + margem)))
    im.save(caminho, optimize=True)


def variante_slide(origem: Path, destino: Path, margem=20):
    """Versão do diagrama para slide: sem o título e sem a nota amarela (só Início, caixas, setas e Fim)."""
    im = Image.open(origem).convert('RGB')
    px = im.load()
    verde, nota = (213, 232, 212), (255, 244, 214)
    linhas_verdes = [y for y in range(im.height) if any(px[x, y] == verde for x in range(0, im.width, 2))]
    linhas_nota = [y for y in range(im.height) if any(px[x, y] == nota for x in range(0, im.width, 2))]
    topo = max(0, linhas_verdes[0] - margem)
    base = (linhas_nota[0] - margem) if linhas_nota else im.height
    faixa = im.crop((0, topo, im.width, base))
    caixa = ImageChops.difference(faixa, Image.new('RGB', faixa.size, (255, 255, 255))).getbbox()
    x0, _, x1, _ = caixa
    faixa.crop((max(0, x0 - margem), 0, min(faixa.width, x1 + margem), faixa.height)).save(destino, optimize=True)
    print('variante para slide:', destino.name)


VARIANTES = {AULA / f'img/{n}.png': Path(__file__).parent / f'build/a001/{n}_slide.png'
             for n in ('exemplo_total_de_dois_turnos', 'exemplo_cobrar_penalti', 'exemplo_comecar_partida_videogame',
                       'exemplo_escovar_os_dentes')}

# Telas do editor para o tutorial do docente: arquivo aberto no draw.io -> imagem (pasta do docente)
TUTORIAL = {
    AULA / 'Atividades/drawio/Exemplo_Escovar_os_Dentes.drawio': 'tutorial_01_exemplo_escovar_pronto',
    AULA / 'Atividades/drawio/AT03_Fazer_Cafe_embaralhado.drawio': 'tutorial_02_at03_inicio',
    AULA / 'Material_do_Docente/Gabaritos/drawio/AT03_Fazer_Cafe_solucao.drawio': 'tutorial_03_at03_solucao',
    AULA / 'Atividades/drawio/AT05_Pecas_Boas_inicio.drawio': 'tutorial_04_at05_inicio',
    AULA / 'Atividades/drawio/AT07_Pecas_Boas_embaralhado.drawio': 'tutorial_05_at07_inicio',
    AULA / 'Material_do_Docente/Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio': 'tutorial_06_at05_solucao',
}


def diagramas(navegador):
    ctx = navegador.new_context(viewport={'width': 900, 'height': 1300}, locale='pt-BR', device_scale_factor=2)
    pg = ctx.new_page()
    for origem, destino in DIAGRAMAS.items():
        destino.parent.mkdir(parents=True, exist_ok=True)
        pg.goto(VIEWER + hash_r(origem), wait_until='networkidle', timeout=120000)
        pg.wait_for_timeout(1500)
        pg.screenshot(path=str(destino))
        recortar(destino)
        print('diagrama:', destino.relative_to(AULA))
    ctx.close()
    variantes()


# Versões sem título e sem nota que também vão para o material do aluno (lado a lado no Material Teórico)
VARIANTES_ALUNO = {AULA / f'img/{n}.png': AULA / f'img/{n}_diagrama.png'
                   for n in ('exemplo_cobrar_penalti', 'exemplo_comecar_partida_videogame')}


def variantes():
    for origem, destino in list(VARIANTES.items()) + list(VARIANTES_ALUNO.items()):
        destino.parent.mkdir(parents=True, exist_ok=True)
        variante_slide(origem, destino)


def tutorial(navegador):
    """Abre cada arquivo no editor do draw.io, ajusta o zoom para caber na tela e captura a tela inteira."""
    destino_dir = AULA / 'Material_do_Docente' / 'img'
    destino_dir.mkdir(parents=True, exist_ok=True)
    ctx = navegador.new_context(viewport={'width': 1280, 'height': 900}, locale='pt-BR', device_scale_factor=ESCALA)
    for origem, nome in TUTORIAL.items():
        pg = ctx.new_page()
        abrir_editor(pg, origem)
        pg.keyboard.press('Escape')  # nada selecionado: o ajuste vale para o diagrama inteiro
        pg.keyboard.press('Control+Shift+H')  # Ajustar à janela
        pg.wait_for_timeout(1500)
        fechar_aviso(pg)  # o aviso da nova interface pode reaparecer depois de alguns segundos
        pg.wait_for_timeout(400)
        caminho = destino_dir / f'{nome}.png'
        pg.screenshot(path=str(caminho))
        print('tutorial:', caminho.name)
        pg.close()
    ctx.close()


def main():
    pedidos = set(sys.argv[1:]) or {'guia', 'diagramas'}
    if pedidos == {'variantes'}:  # só recorta as imagens já capturadas, sem internet
        variantes()
        return
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        if 'diagramas' in pedidos:
            diagramas(nav)
        if 'tutorial' in pedidos:
            tutorial(nav)
        if 'guia' in pedidos:
            guia(nav)
        nav.close()
    print(f'Capturas de {DATA_CAPTURA:%d/%m/%Y}.')


if __name__ == '__main__':
    main()
