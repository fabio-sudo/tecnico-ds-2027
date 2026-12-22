# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 7 de LOG (Terminal e Visual Studio com o depurador, 22/12/2026).

Terminal: uma janela do PowerShell no Terminal do Windows executou os comandos da AT05 (Partes A e C) numa cópia do
repositório da SA1 do fim da Aula 6 (5 commits), com a pasta LOG mapeada na unidade L: e a aluna fictícia (Ana Souza)
na configuração local do Git. Fica de fora a barra de abas da janela (mesmo recorte da Aula 6).
Visual Studio 2026 (janela de 1920 x 1020): cópias de Treino_EstrelasDaFase e SA2_VersaoAntiga_P07 em L:/LOG/Aula07,
com o ponto de interrupção marcado pelo menu Depurar > Alternar Ponto de Interrupção e a depuração iniciada pelo botão
verde; as entradas (950; 72,0 e 11,0) foram digitadas no console. Ficam de fora a barra de título (iniciais da conta),
o painel Ferramentas de Diagnóstico e o Gerenciador de Soluções. As telas da P-07 mostram o defeito: vão para o gabarito.
Uso: python telas_a007.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import telas_a006
from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA = LOG / 'Aula_007'
GAB_IMG = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
VERMELHO = (230, 57, 70)
FUNDO = (31, 31, 31)

TERMINAL = {
    't01': FERR / 'git_17_sa2_antes_da_aula7.png',
    't02': FERR / 'git_18_commit_tres_faixas.png',
    't03': FERR / 'git_19_commit_recusa.png',
    't04': FERR / 'git_20_commit_fluxograma_e_historico.png',
}


def fonte(tam):
    for nome in ('segoeuib.ttf', 'arialbd.ttf'):
        try:
            return ImageFont.truetype(nome, tam)
        except OSError:
            pass
    return ImageFont.load_default()


def marcar(im, marcas):
    """Retângulo vermelho e um círculo numerado por fora, à esquerda (ou à direita, sem espaço; ou embaixo, se pedido):
    [(x1, y1, x2, y2, n)] ou [(x1, y1, x2, y2, n, 'baixo')]."""
    d = ImageDraw.Draw(im)
    f = fonte(20)
    for x1, y1, x2, y2, n, *pos in marcas:
        d.rectangle([x1, y1, x2, y2], outline=VERMELHO, width=3)
        r = 14
        cx, cy = max(r + 1, x1 - r - 2), max(r + 1, y1 + r)
        if pos == ['baixo']:
            cx, cy = (x1 + x2) // 2, y2 + r + 4
        elif x1 - 2 * r - 4 < 0:            # sem espaço à esquerda: o círculo vai para a direita
            cx = x2 + r + 4
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERMELHO)
        d.text((cx, cy), str(n), fill='white', font=f, anchor='mm')
    return im


def depuracao(vs, marcas_topo, marcas_locais, ate_y=738):
    """Barra de ferramentas + editor (em cima) e a janela Locais (embaixo), da janela em depuração."""
    topo = vs.crop((0, 38, 1405, ate_y))
    locais = vs.crop((0, 745, 735, 985))
    marcar(topo, [(x1, y1 - 38, x2, y2 - 38, *resto) for x1, y1, x2, y2, *resto in marcas_topo])
    marcar(locais, [(x1, y1 - 745, x2, y2 - 745, *resto) for x1, y1, x2, y2, *resto in marcas_locais])
    out = Image.new('RGB', (topo.width, topo.height + 12 + locais.height), FUNDO)
    out.paste(topo, (0, 0))
    out.paste(locais, (0, topo.height + 12))
    return out


def abrir(pasta, nome):
    im = Image.open(pasta / f'{nome}.png').convert('RGB')
    assert im.size == (1920, 1020), (nome, im.size)
    return im


def telas_vs(pasta: Path):
    GAB_IMG.mkdir(parents=True, exist_ok=True)
    feitos = []
    # Guia do Visual Studio, seção 14 (treino das estrelas, sem a resposta da SA2)
    im = abrir(pasta, 'vs01_ponto').crop((0, 88, 1000, 668))   # antes de depurar: editor com o ponto vermelho
    marcar(im, [(36, 318 - 88, 380, 344 - 88, 1)])
    feitos.append((FERR / 'vs_13_ponto_de_interrupcao.png', im))
    im = abrir(pasta, 'vs02_parado')
    barra = im.crop((660, 40, 1270, 76))
    barra = barra.resize((barra.width * 3 // 2, barra.height * 3 // 2), Image.LANCZOS)
    fundo = Image.new('RGB', (barra.width + 40, barra.height + 56), FUNDO)
    fundo.paste(barra, (20, 8))
    d = ImageDraw.Draw(fundo)
    f = fonte(20)
    for x1, x2, n in ((675, 792, 1), (1003, 1031, 2), (1136, 1167, 3)):   # Continuar, Parar Depuração, Pular método
        a, b = 20 + int((x1 - 660) * 1.5), 20 + int((x2 - 660) * 1.5)
        d.rectangle([a, 10, b, 8 + barra.height - 2], outline=VERMELHO, width=3)
        cx, cy = (a + b) // 2, 8 + barra.height + 24
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=VERMELHO)
        d.text((cx, cy), str(n), fill='white', font=f, anchor='mm')
    feitos.append((FERR / 'vs_14_barra_de_depuracao.png', fundo))
    feitos.append((FERR / 'vs_15_parado_no_ponto.png',
                   depuracao(im, [(8, 362, 440, 388, 1)], [(10, 859, 592, 901, 2)])))
    feitos.append((FERR / 'vs_16_pular_metodo.png',
                   depuracao(abrir(pasta, 'vs03_linha11'), [(1136, 42, 1167, 73, 1, 'baixo'), (8, 405, 345, 431, 2)], [])))
    feitos.append((FERR / 'vs_17_depois_da_decisao.png',
                   depuracao(abrir(pasta, 'vs04_linha22'), [(8, 645, 600, 671, 1)], [(10, 880, 592, 901, 2)])))
    # Atividade de apoio (AT07): onde pôr o ponto de interrupção na versão antiga (sem os valores)
    im = abrir(pasta, 'vs04_p07_ponto').crop((0, 88, 1300, 740))
    marcar(im, [(36, 450 - 88, 620, 475 - 88, 1)])
    feitos.append((AULA / 'img' / 'vs_p07_ponto_de_interrupcao.png', im))
    # Gabarito (só para o docente): a inspeção mostra o defeito da linha 11
    feitos.append((GAB_IMG / 'vs_p07_locais_defeito.png',
                   depuracao(abrir(pasta, 'vs05_p07_locais'), [(160, 405, 530, 429, 1), (8, 493, 676, 518, 2)],
                             [(10, 880, 592, 901, 3), (10, 922, 592, 943, 4)])))
    feitos.append((GAB_IMG / 'vs_p07_linha19.png',
                   depuracao(abrir(pasta, 'vs06_p07_linha19'), [(8, 581, 640, 606, 1)], [])))
    for destino, im in feitos:
        destino.parent.mkdir(parents=True, exist_ok=True)
        im.save(destino, optimize=True)
        print(destino.relative_to(LOG), im.size)


def main():
    pasta = Path(sys.argv[1])
    for nome, destino in TERMINAL.items():
        f = telas_a006.recorte_terminal(pasta / f'{nome}.png', destino)
        print(f.relative_to(LOG), Image.open(f).size)
    telas_vs(pasta)


if __name__ == '__main__':
    main()
