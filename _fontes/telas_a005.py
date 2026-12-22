# -*- coding: utf-8 -*-
"""Recorta as capturas reais do Terminal (Git) da Aula 5 e cobre o que não deve aparecer no material.

As capturas vêm de uma janela do PowerShell no Terminal do Windows que executou os comandos das atividades (script de
captura na pasta temporária da sessão), com a pasta LOG mapeada na unidade L: e uma aluna fictícia (Ana Souza) na
configuração local do Git. Cobertos com uma faixa cinza:
- no "git init", o início do caminho real da pasta temporária (o Git mostra o caminho real, não o da unidade L:);
- no commit sem identidade, o nome do usuário e do computador que o Git mostra entre aspas.

Uso: python telas_a005.py <pasta das capturas t01.png ... t13.png>
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
DOC = LOG / 'Aula_005' / 'Material_do_Docente' / 'img'

# Grade de caracteres do Terminal na captura (medida em t01): 1ª linha começa em y=61, 23 px por linha, 12,02 px por
# coluna a partir de x=11.
Y0, ALT, X0, LARG = 61, 23, 11, 12.02
PREFIXO = 'C:/Users/Admin/AppData/Local/Temp/claude/s/520383597846/scratchpad/cli_a005/'
INIT = 'Initialized empty Git repository in '
FATAL = "fatal: unable to auto-detect email address (got '"
IDENT = f"{os.environ.get('USERNAME', '')}@{os.environ.get('COMPUTERNAME', '')}.(none)"  # lido do sistema: o nome não fica no script

TELAS = {  # captura: (destino, coberturas [(linha, coluna inicial, nº de colunas)])
    't01': (FERR / 'git_01_init_status.png', [(3, len(INIT), len(PREFIXO))]),
    't02': (FERR / 'git_02_commit_sem_identidade.png', [(14, len(FATAL), len(IDENT))]),
    't03': (FERR / 'git_03_config_primeiro_commit.png', []),
    't04': (FERR / 'git_04_segundo_commit.png', []),
    't05': (FERR / 'git_05_bin_obj_gitignore.png', []),
    't06': (FERR / 'git_06_terceiro_commit.png', []),
    't07': (FERR / 'git_07_diff.png', []),
    't08': (FERR / 'git_08_sa1_init_status.png', [(2, len(INIT), len(PREFIXO))]),
    't09': (FERR / 'git_09_sa1_gitignore.png', []),
    't10': (FERR / 'git_10_sa1_primeiro_commit.png', []),
    't11': (FERR / 'git_11_sa1_segundo_commit.png', []),
    't12': (FERR / 'git_12_sa1_historico.png', []),
    't13': (DOC / 'tutorial_at04_repositorio_colega.png', []),   # resposta da AT04: só no material do docente
}


def recortar(origem: Path, destino: Path, coberturas):
    im = Image.open(origem).convert('RGB')
    d = ImageDraw.Draw(im)
    for linha, col, n in coberturas:
        x1 = X0 + col * LARG - 1
        y1 = Y0 + linha * ALT
        d.rectangle([x1, y1, x1 + n * LARG + 1, y1 + ALT - 2], fill=(96, 96, 96))
    a = np.asarray(im).astype(int).sum(axis=2)
    texto = np.where((a[56:, :1470] > 300).any(axis=1))[0] + 56
    fim = int(texto.max()) + 12
    colunas = np.where((a[56:fim, :1470] > 300).any(axis=0))[0]
    direita = max(900, int(colunas.max()) + 24)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.crop((0, 52, min(im.width, direita), fim)).save(destino, optimize=True)
    return destino


VERMELHO = (230, 57, 70)


def destacar(im, caixas):
    d = ImageDraw.Draw(im)
    for x1, y1, x2, y2 in caixas:
        d.rectangle([x1, y1, x2, y2], outline=VERMELHO, width=3)
    return im


def telas_vs(pasta: Path):
    """Visual Studio 2026 com a solução da SA1 depois dos três commits (22/12/2026).

    vs02_alteracoes_git.png: captura da janela (1920x1020) com a janela Alterações do Git aberta pelo lápis da barra
    de status. Fica de fora a barra de título (iniciais da conta): o recorte junta o painel e a barra de status.
    vs01_menu_commits.jpg: tela da ferramenta de controle (1512x803) com o menu que abre ao clicar no número de commits.
    """
    vs = Image.open(pasta / 'vs02_alteracoes_git.png').convert('RGB')
    painel = vs.crop((1620, 86, 1916, 500))
    barra = vs.crop((1380, 990, 1920, 1020))
    larg = max(painel.width, barra.width)
    out = Image.new('RGB', (larg, painel.height + 16 + barra.height), (24, 24, 24))
    out.paste(painel, (0, 0))
    out.paste(barra, (0, painel.height + 16))
    yb = painel.height + 16
    destacar(out, [(8, 66, 246, 90),                 # 3  Exibir todas as confirmações
                   (32, yb + 1, 104, yb + 29),        # 3 (commits)
                   (162, yb + 1, 268, yb + 29)])      # master
    f1 = FERR / 'vs_git_01_alteracoes_do_git.png'
    out.save(f1, optimize=True)
    menu = Image.open(pasta / 'vs01_menu_commits.jpg').convert('RGB').crop((1100, 632, 1512, 803))
    destacar(menu, [(14, 6, 192, 32), (12, 146, 60, 170)])
    f2 = FERR / 'vs_git_02_menu_commits.png'
    menu.save(f2, optimize=True)
    for f in (f1, f2):
        print(f.relative_to(LOG), Image.open(f).size)


AULA_IMG = LOG / 'Aula_005' / 'img'
AZUL, AZUL_CLARO, CINZA_ESC = (11, 79, 156), (220, 232, 245), (60, 60, 60)
VERDE, VERDE_CLARO, LARANJA, LARANJA_CLARO = (30, 130, 76), (222, 242, 230), (191, 90, 20), (253, 235, 220)


def fonte(tam, negrito=False):
    from PIL import ImageFont
    return ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if negrito else 'C:/Windows/Fonts/arial.ttf', tam)


def caixa(d, xy, titulo, linhas, cor, fundo):
    x1, y1, x2, y2 = xy
    d.rounded_rectangle(xy, radius=18, fill=fundo, outline=cor, width=4)
    d.text(((x1 + x2) / 2, y1 + 34), titulo, font=fonte(30, True), fill=cor, anchor='mm')
    for i, l in enumerate(linhas):
        d.text(((x1 + x2) / 2, y1 + 84 + i * 36), l, font=fonte(24), fill=CINZA_ESC, anchor='mm')


def seta(d, x1, x2, y, rotulo, cor=CINZA_ESC):
    d.line([(x1, y), (x2 - 16, y)], fill=cor, width=6)
    d.polygon([(x2, y), (x2 - 22, y - 14), (x2 - 22, y + 14)], fill=cor)
    d.rounded_rectangle([(x1 + x2) / 2 - 80, y - 62, (x1 + x2) / 2 + 80, y - 22], radius=8, fill=(40, 40, 40))
    d.text(((x1 + x2) / 2, y - 42), rotulo, font=fonte(24, True), fill=(255, 255, 255), anchor='mm')


def figuras():
    """Diagramas da Aula 5 (gerados aqui, sem dados de pessoas)."""
    AULA_IMG.mkdir(parents=True, exist_ok=True)
    # 1) o ciclo: pasta de trabalho -> área de preparação -> repositório
    im = Image.new('RGB', (1500, 430), 'white')
    d = ImageDraw.Draw(im)
    caixa(d, (20, 90, 370, 330), 'Pasta de trabalho', ['os arquivos que você', 'edita e salva', 'git status: vermelho'],
          LARANJA, LARANJA_CLARO)
    caixa(d, (575, 90, 925, 330), 'Área de preparação', ['o que vai entrar', 'na próxima foto', 'git status: verde'],
          AZUL, AZUL_CLARO)
    caixa(d, (1130, 90, 1480, 330), 'Repositório (.git)', ['as versões gravadas,', 'com autor e mensagem', 'git log: o histórico'],
          VERDE, VERDE_CLARO)
    seta(d, 370, 575, 210, 'git add')
    seta(d, 925, 1130, 210, 'git commit')
    d.text((750, 395), 'Uma vez por projeto: git init (cria o repositório) e git config (nome e e-mail).',
           font=fonte(24), fill=CINZA_ESC, anchor='mm')
    f1 = AULA_IMG / 'ciclo_git.png'
    im.save(f1, optimize=True)

    # 2) evolução: cópias manuais -> centralizado -> distribuído
    im = Image.new('RGB', (1500, 440), 'white')
    d = ImageDraw.Draw(im)
    titulos = [('Cópias manuais', LARANJA, LARANJA_CLARO), ('Centralizado', AZUL, AZUL_CLARO),
               ('Distribuído (Git)', VERDE, VERDE_CLARO)]
    textos = [['Program_final.cs', 'Program_final2.cs', 'Program_AGORA_VAI.cs', '', 'Qual é a certa?'],
              ['um servidor guarda', 'o histórico; cada um', 'pega só a versão atual', '', 'Servidor fora: parou'],
              ['cada computador tem', 'o histórico completo', 'e grava commits', 'mesmo sem internet', '']]
    for i, ((t, cor, fundo), linhas) in enumerate(zip(titulos, textos)):
        x1 = 30 + i * 500
        caixa(d, (x1, 30, x1 + 440, 340), t, linhas, cor, fundo)
        if i < 2:
            d.polygon([(x1 + 478, 185), (x1 + 452, 165), (x1 + 452, 205)], fill=CINZA_ESC)
    d.text((750, 395), 'O Git foi criado em 2005 pela comunidade que desenvolve o núcleo (kernel) do Linux.',
           font=fonte(24), fill=CINZA_ESC, anchor='mm')
    f2 = AULA_IMG / 'evolucao_versionamento.png'
    im.save(f2, optimize=True)
    for f in (f1, f2):
        print(f.relative_to(LOG), Image.open(f).size)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'figuras':
        figuras()
        return
    pasta = Path(sys.argv[1])
    for nome, (destino, cob) in TELAS.items():
        f = recortar(pasta / f'{nome}.png', destino, cob)
        print(f.relative_to(LOG), Image.open(f).size)
    telas_vs(pasta)


if __name__ == '__main__':
    main()
