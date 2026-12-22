# -*- coding: utf-8 -*-
"""Recorta as telas do Visual Studio capturadas para o tutorial do docente da Aula 3.

Entrada: capturas feitas com capturar_processo.ps1 em 18/12/2026, com cada projeto da aula aberto
no Visual Studio (cópias na pasta de rascunho). Saída: Aula_003/Material_do_Docente/img/tutorial_*.png.

Os recortes evitam a barra de título (iniciais da conta), a janela Propriedades (caminho do arquivo)
e, no console, a linha com o caminho da pasta: só ficam o código, a Lista de Erros e as linhas
que o programa escreveu.
Uso: python telas_docente_a003.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from estilo import RAIZ

DESTINO = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_003' / 'Material_do_Docente' / 'img'
LARANJA = (232, 119, 30)
FUNDO_EDITOR = (30, 30, 30)
FUNDO_CONSOLE = (12, 12, 12)


def perto(c, ref, tol=6):
    return all(abs(a - b) <= tol for a, b in zip(c, ref))


def grupos_de_linhas(im, x0, x1, y0, y1, fundo, passo=2):
    """Faixas horizontais (y inicial, y final) que têm texto, numa área de fundo uniforme."""
    px = im.load()
    linhas = [y for y in range(y0, y1)
              if sum(1 for x in range(x0, x1, passo) if not perto(px[x, y], fundo, 40)) > 1]
    grupos = []
    for y in linhas:
        if grupos and y - grupos[-1][1] <= 3:
            grupos[-1][1] = y
        else:
            grupos.append([y, y])
    return grupos


def recorte_codigo(im):
    """Barra de ferramentas + editor, até a última linha de código (fundo do editor em x 180-1150)."""
    g = grupos_de_linhas(im, 180, 1150, 140, 740, FUNDO_EDITOR)
    fim = g[-1][1] + 34 if g else 400
    return im.crop((0, 40, 1250, fim))


def recorte_erros(im):
    """Janela Lista de Erros (título, filtros e as linhas de erro)."""
    return im.crop((30, 790, 1610, 965))


def janela_console(im):
    """Área de texto do console: a maior faixa contínua de fundo #0C0C0C nas linhas vazias e,
    a partir dela, para cima até a barra de abas."""
    px = im.load()
    melhor, y = (0, 0), 450
    for yy in range(450, 720, 15):  # linhas vazias abaixo do texto: a faixa mais larga é o console
        atual = None
        for x in range(im.width):
            if perto(px[x, yy], FUNDO_CONSOLE, 2):
                atual = (atual[0], x) if atual else (x, x)
                if atual[1] - atual[0] > melhor[1] - melhor[0]:
                    melhor, y = atual, yy
            else:
                atual = None
    x0, x1 = melhor
    y0 = y
    while y0 > 0 and perto(px[x0 + 3, y0 - 1], FUNDO_CONSOLE, 2):
        y0 -= 1
    return x0, y0, x1


def recorte_console(im):
    """Da barra de abas do console até antes da linha do caminho do programa (a primeira linha
    que ocupa quase toda a largura). Assim ficam só as linhas que o programa escreveu."""
    px = im.load()
    x0, y0, x1 = janela_console(im)
    caminho = None
    for y in range(y0 + 4, im.height):
        xs = [x for x in range(x0, x1, 2) if not perto(px[x, y], FUNDO_CONSOLE, 40)]
        if xs and max(xs) > x0 + 1000:
            caminho = y
            break
    return im.crop((max(0, x0 - 2), y0 - 40, min(x1 + 2, x0 + 780), caminho - 8))  # largura do texto do programa


def marcar(im, caixas):
    d = ImageDraw.Draw(im)
    for c in caixas:
        d.rounded_rectangle(c, radius=8, outline=LARANJA, width=5)
    return im


# arquivo de captura: (nome de saída, tipo, parâmetro)
TELAS = [
    ('doc_01_exemplo_jogo_editor.png', 'tutorial_01_exemplo_jogo_codigo.png', 'codigo', None),
    ('doc_02_exemplo_jogo_execucao.png', 'tutorial_02_exemplo_jogo_execucao.png', 'console', 7),
    ('doc_03_at03_editor.png', 'tutorial_03_at03_solucao_codigo.png', 'codigo', None),
    ('doc_04_at03_execucao.png', 'tutorial_04_at03_solucao_execucao.png', 'console', 4),
    ('doc_05_at04_erros.png', 'tutorial_05_at04_inicio_codigo.png', 'codigo', None),
    ('doc_05_at04_erros.png', 'tutorial_06_at04_inicio_lista_de_erros.png', 'erros', [(80, 52, 1580, 172)]),
    ('doc_06_at04_corrigido.png', 'tutorial_07_at04_solucao_codigo.png', 'codigo', None),
    ('doc_06_at04_corrigido.png', 'tutorial_08_at04_solucao_lista_vazia.png', 'erros', None),
    ('doc_07_at04_execucao.png', 'tutorial_09_at04_solucao_execucao.png', 'console', 4),
    ('doc_08_at05_editor.png', 'tutorial_10_at05_solucao_codigo.png', 'codigo', None),
    ('doc_09_at05_execucao.png', 'tutorial_11_at05_solucao_execucao.png', 'console', 9),
    ('doc_10_at07_lacunas.png', 'tutorial_12_at07_inicio_codigo.png', 'codigo', None),
    ('doc_10_at07_lacunas.png', 'tutorial_13_at07_inicio_lista_de_erros.png', 'erros', None),
    ('doc_11_at07_completo.png', 'tutorial_14_at07_solucao_codigo.png', 'codigo', None),
    ('doc_12_at07_execucao.png', 'tutorial_15_at07_solucao_execucao.png', 'console', 5),
    ('doc_13_at06_terminal.png', 'tutorial_16_at06_solucao_terminal.png', 'caixa', (0, 0, 1483, 320)),
]


def main():
    origem = Path(sys.argv[1])
    DESTINO.mkdir(parents=True, exist_ok=True)
    for entrada, saida, tipo, param in TELAS:
        im = Image.open(origem / entrada).convert('RGB')
        if tipo == 'codigo':
            r = recorte_codigo(im)
        elif tipo == 'erros':
            r = marcar(recorte_erros(im), param or [])
        elif tipo == 'caixa':
            r = im.crop(param)
        else:
            r = recorte_console(im)
        r.save(DESTINO / saida, optimize=True)
        print('tutorial:', saida, r.size)


if __name__ == '__main__':
    main()
