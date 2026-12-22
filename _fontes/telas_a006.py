# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 6 de LOG (Terminal e Visual Studio, 22/12/2026).

Terminal: uma janela do PowerShell no Terminal do Windows executou os comandos da AT05 (Partes B e C) numa cópia do
repositório da SA1 do fim da Aula 5, com a pasta LOG mapeada na unidade L: e a aluna fictícia (Ana Souza) na
configuração local do Git. Fica de fora a barra de abas da janela.
Visual Studio 2026: a mesma solução depois da AT05, com os dois projetos (SA1 e SA2). Ficam de fora a barra de título
(iniciais da conta) e o painel Propriedades. A lista do projeto de inicialização é uma janela à parte, que a captura
por processo não pega: ela vem de uma captura da tela (resolução menor, ampliada aqui).
Uso: python telas_a006.py <pasta das capturas>
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import telas_a004
from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA_IMG = LOG / 'Aula_006' / 'img'
VERMELHO = (230, 57, 70)

TERMINAL = {
    't01': FERR / 'git_13_sa1_antes_da_sa2.png',
    't02': FERR / 'git_14_commit_do_fluxograma.png',
    't03': FERR / 'git_15_projeto_novo_na_solucao.png',
    't04': FERR / 'git_16_commit_do_codigo_sa2.png',
}


def destacar(im, caixas):
    d = ImageDraw.Draw(im)
    for x1, y1, x2, y2 in caixas:
        d.rectangle([x1, y1, x2, y2], outline=VERMELHO, width=3)
    return im


def recorte_terminal(origem: Path, destino: Path):
    """Sem a barra de abas (y < 52); até a última linha com texto; largura até o texto mais à direita."""
    im = Image.open(origem).convert('RGB')
    a = np.asarray(im).astype(int).sum(axis=2)
    area = a[56:, :im.width - 20]
    linhas = np.where((area > 300).any(axis=1))[0] + 56
    fim = int(linhas.max()) + 12
    colunas = np.where((a[56:fim, :im.width - 20] > 300).any(axis=0))[0]
    direita = min(im.width, max(900, int(colunas.max()) + 24))
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.crop((0, 52, direita, fim)).save(destino, optimize=True)
    return destino


def telas_vs(pasta: Path):
    vs = Image.open(pasta / 'vs03_sa2_inicializacao.png').convert('RGB')   # janela 1920 x 1020
    assert vs.size == (1920, 1020), vs.size
    # 1) o código da SA2 no editor (mesmo recorte das telas da Aula 4)
    f1 = AULA_IMG / 'vs_sa2_codigo.png'
    telas_a004.recorte_codigo(vs).save(f1, optimize=True)
    # 2) barra de ferramentas (projeto de inicialização e botão de executar) + Gerenciador de Soluções
    barra = vs.crop((450, 40, 1000, 76))
    painel = vs.crop((1622, 88, 1912, 268))
    larg = max(barra.width, painel.width)
    out = Image.new('RGB', (larg, barra.height + 14 + painel.height), (24, 24, 24))
    out.paste(barra, (0, 0))
    yp = barra.height + 14
    out.paste(painel, (0, yp))
    destacar(out, [(224, 2, 374, 34),                        # seletor do projeto de inicialização (SA2_AlertaP07)
                   (380, 2, 524, 34),                        # botão de executar (SA2_AlertaP07)
                   (6, yp + 146, 186, yp + 172)])            # SA2_AlertaP07 em negrito no Gerenciador
    f2 = FERR / 'vs_12_projeto_de_inicializacao.png'
    out.save(f2, optimize=True)
    # 3) a lista do seletor aberta (captura da tela, 1456 x 819)
    tela = Image.open(pasta / 'vs02_lista_tela.jpg').convert('RGB')
    assert tela.size == (1456, 819), tela.size
    lista = tela.crop((503, 28, 770, 134))   # do seletor até o fim da lista
    fator = 1920 / 1456
    lista = lista.resize((round(lista.width * fator), round(lista.height * fator)), Image.LANCZOS)
    destacar(lista, [(round(9 * fator), round(55 * fator), round(255 * fator), round(77 * fator))])
    f3 = FERR / 'vs_11_lista_projeto_de_inicializacao.png'
    lista.save(f3, optimize=True)
    for f in (f1, f2, f3):
        print(f.relative_to(LOG), Image.open(f).size)


def main():
    pasta = Path(sys.argv[1])
    for nome, destino in TERMINAL.items():
        f = recorte_terminal(pasta / f'{nome}.png', destino)
        print(f.relative_to(LOG), Image.open(f).size)
    telas_vs(pasta)


if __name__ == '__main__':
    main()
