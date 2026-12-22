# -*- coding: utf-8 -*-
"""Trata as telas do Visual Studio capturadas para a Aula 3 (capturar_processo.ps1) e grava em Ferramentas/img/.

- cobre o avatar da conta (iniciais do usuário) na barra de título;
- apaga a lista de projetos recentes da janela inicial (projetos pessoais do computador da captura);
- cobre o caminho da pasta de rascunho que aparece no console;
- acrescenta marcações laranja numeradas, como no Guia do draw.io.
As capturas originais ficam na pasta de rascunho da sessão; este script só lê de lá.
Uso: python telas_vs_a003.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from estilo import RAIZ

DESTINO = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Ferramentas' / 'img'
LARANJA = (232, 119, 30)


def fonte(tam, negrito=True):
    for nome in (('arialbd.ttf' if negrito else 'arial.ttf'), 'DejaVuSans.ttf'):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def cobrir(im, caixa, cor_ref=None, texto=None):
    d = ImageDraw.Draw(im)
    cor = im.getpixel(cor_ref) if cor_ref else (31, 31, 31)
    d.rectangle(caixa, fill=cor)
    if texto:
        x0, y0, x1, y1 = caixa
        d.text((x0 + 12, (y0 + y1) / 2), texto, fill=(150, 150, 150), font=fonte(18, False), anchor='lm')


def marcar(im, marcas):
    d = ImageDraw.Draw(im)
    r = 26
    f = fonte(30)
    for x0, y0, x1, y1, n, *centro in marcas:
        # o número fica no canto superior esquerdo, ou no centro indicado para não cobrir o que importa
        cx, cy = centro[0] if centro else (x0, y0)
        d.rounded_rectangle([x0, y0, x1, y1], radius=10, outline=LARANJA, width=6)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=LARANJA)
        d.text((cx, cy), str(n), fill='white', font=f, anchor='mm')


AVATAR = ((1700, 2, 1752, 36), (1680, 18), None)          # iniciais da conta, na barra de título
CAMINHO_PROP = ((1728, 768, 1880, 790), (1850, 860), None)  # "Caminho Completo" do arquivo, na janela Propriedades
CAMINHO_CONSOLE = '[caminho do programa na pasta do projeto]'
PROXIMO = (1755, 981, 1905, 1011)

# nome: máscaras [(caixa, ponto de referência da cor, texto)], marcas [(x0, y0, x1, y1, n)], recorte para o guia
TELAS = {
    'vs_00_janela_inicial.png': (
        [((8, 52, 1612, 975), (700, 1012), '(aqui aparecem os projetos abertos recentemente)')],
        [(1636, 58, 1850, 98, 1)], (900, 0, 1926, 420)),
    'vs_01_menu_novo_projeto.png': (
        [AVATAR], [(40, 5, 102, 32, 1, (16, 18)), (41, 44, 411, 69, 2, (16, 72)), (418, 48, 823, 75, 3)], (0, 0, 900, 540)),
    'vs_02_criar_projeto_console.png': (
        [], [(890, 96, 1073, 121, 1, (1103, 108)), (495, 144, 1721, 248, 2, (465, 196)), PROXIMO + (3,)], (0, 0, 1760, 330)),
    'vs_03_configurar_projeto.png': (
        [], [(21, 179, 711, 209, 1, (741, 194)), (21, 254, 711, 285, 2, (741, 270)), PROXIMO + (3,)], (0, 0, 1000, 470)),
    'vs_04_informacoes_adicionais.png': (
        [], [(21, 180, 711, 209, 1, (741, 195)), (12, 398, 316, 428, 2, (346, 413)), PROXIMO + (3,)], (0, 0, 1000, 470)),
    'vs_05_editor_hello_world.png': (
        [AVATAR, CAMINHO_PROP],
        [(55, 144, 823, 192, 1), (1588, 85, 1879, 288, 2), (676, 44, 802, 71, 3, (739, 100)), (140, 742, 453, 776, 4),
         (45, 789, 1577, 980, 5, (20, 860))], None),
    'vs_06_execucao_hello.png': (
        [AVATAR, CAMINHO_PROP, ((132, 234, 1605, 258), (900, 600), CAMINHO_CONSOLE)],
        [(100, 186, 300, 212, 1), (100, 324, 756, 354, 2)], (60, 110, 1000, 380)),
    'vs_07_editor_mensagem.png': (
        [AVATAR, CAMINHO_PROP], [(150, 144, 802, 208, 1), (676, 44, 802, 71, 2, (739, 100))], (0, 0, 1150, 230)),
    'vs_08_execucao_mensagem.png': (
        [AVATAR, CAMINHO_PROP, ((96, 224, 1576, 250), (900, 600), CAMINHO_CONSOLE)],
        [(70, 154, 616, 207, 1), (70, 315, 724, 345, 2)], (40, 100, 980, 370)),
    'term_01_dotnet_new_run.png': ([], [], None),  # terminal (PowerShell no Windows Terminal), unidade L: de teste
    'vs_09_lista_de_erros.png': (
        [AVATAR, CAMINHO_PROP],
        [(150, 164, 830, 191, 1), (140, 742, 268, 776, 2), (75, 880, 1371, 906, 3)], None),
}


def main():
    origem = Path(sys.argv[1])
    DESTINO.mkdir(parents=True, exist_ok=True)
    for nome, (mascaras, marcas, recorte) in TELAS.items():
        im = Image.open(origem / nome).convert('RGB')
        for caixa, ref, texto in mascaras:
            cobrir(im, caixa, ref, texto)
        marcar(im, marcas)
        if nome.startswith('term_'):
            im = im.crop((0, 0, im.width, 410))
            nome = 'vs_10_terminal_dotnet.png'
        im.save(DESTINO / nome, optimize=True)
        if recorte:
            im.crop(recorte).save(DESTINO / nome.replace('.png', '_recorte.png'), optimize=True)
        print('tela:', nome, im.size, 'recorte' if recorte else '')


if __name__ == '__main__':
    main()
