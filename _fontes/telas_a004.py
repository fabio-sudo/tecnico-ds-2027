# -*- coding: utf-8 -*-
"""Recorta as telas do Visual Studio capturadas para a Aula 4 (capturar_processo.ps1, 18/12/2026).

As capturas são das cópias dos projetos em L:\\LOG\\Aula04 (pasta de rascunho), abertas no Visual Studio 2026.
Os recortes começam na barra de navegação do editor (nome do projeto) e terminam depois da última linha de código:
ficam de fora a barra de título (iniciais da conta), a barra de ferramentas (projeto de inicialização da solução de
captura) e o Gerenciador de Soluções. No console, só as linhas que o programa escreveu (sem a linha do caminho).
Uso: python telas_a004.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image

from estilo import RAIZ

AULA = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_004'
FUNDO_EDITOR = (30, 30, 30)
FUNDO_CONSOLE = (12, 12, 12)


def perto(c, ref, tol):
    return all(abs(a - b) <= tol for a, b in zip(c, ref))


def recorte_codigo(im, ate_linha=None):
    """Da barra de navegação (y 118) até a última linha de código; largura até o texto mais à direita."""
    px = im.load()
    linhas, direita = [], 0
    for y in range(148, 745):
        xs = [x for x in range(190, 1560, 2) if not perto(px[x, y], FUNDO_EDITOR, 40)]
        if xs:
            linhas.append(y)
            direita = max(direita, max(xs))
    fim = (ate_linha or linhas[-1]) + 5
    return im.crop((44, 118, min(1585, max(1000, direita + 40)), fim))


def recorte_console(im):
    """Janela do console de depuração: barra da aba e as linhas do programa, até antes da linha do caminho."""
    px = im.load()
    x0, y0 = 33, 86
    caminho = next(y for y in range(y0 + 4, 780)
                   if any(not perto(px[x, y], FUNDO_CONSOLE, 40) for x in range(1000, 1480, 2)))
    return im.crop((x0, 36, 800, caminho - 10))


# (captura, destino relativo à pasta da aula, tipo)
TELAS = [
    ('c01_personagem_editor.png', 'img/exemplo_personagem_codigo.png', 'codigo'),
    ('c02_personagem_execucao.png', 'img/exemplo_personagem_execucao.png', 'console'),
    ('c03_basquete_editor.png', 'img/exemplo_basquete_codigo.png', 'codigo'),
    ('c04_corrida_editor.png', 'img/exemplo_corrida_codigo.png', 'codigo'),
    ('c07_at04_inicio_editor.png', 'Atividades/img/AT04_codigo_com_erros.png', 'codigo'),
    ('c05_at02_editor.png', 'Material_do_Docente/img/tutorial_01_at02_solucao_codigo.png', 'codigo'),
    ('c06_at03_editor.png', 'Material_do_Docente/img/tutorial_02_at03_solucao_codigo.png', 'codigo'),
    ('c07_at04_inicio_editor.png', 'Material_do_Docente/img/tutorial_03_at04_inicio_codigo.png', 'codigo'),
    ('c08_at04_corrigido_editor.png', 'Material_do_Docente/img/tutorial_04_at04_corrigido_codigo.png', 'codigo'),
    ('c09_sa1_editor_topo.png', 'Material_do_Docente/img/tutorial_05_sa1_solucao_codigo_inicio.png', 'codigo'),
    ('c10_erro_tipo_editor.png', 'img/erro_tipo_codigo.png', 'codigo_com_indicador'),
]


def main():
    origem = Path(sys.argv[1])
    for entrada, saida, tipo in TELAS:
        im = Image.open(origem / entrada).convert('RGB')
        if tipo == 'console':
            r = recorte_console(im)
        elif tipo == 'codigo_com_indicador':  # editor curto + a barra de status com o indicador de erros
            topo = recorte_codigo(im)
            barra = im.crop((44, 745, 44 + topo.width, 772))
            r = Image.new('RGB', (topo.width, topo.height + barra.height), FUNDO_EDITOR)
            r.paste(topo, (0, 0))
            r.paste(barra, (0, topo.height))
        else:
            r = recorte_codigo(im)
        destino = AULA / saida
        destino.parent.mkdir(parents=True, exist_ok=True)
        r.save(destino, optimize=True)
        print(saida, r.size)


if __name__ == '__main__':
    main()
