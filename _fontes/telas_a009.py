# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 9 de LOG (Terminal do Windows e Visual Studio, 22/12/2026).

Terminal: uma janela do PowerShell executou os comandos da AT05 (Parte D) numa cópia do projeto SA3_MonitorDeTurno, com a
pasta LOG mapeada na unidade L: e a aluna fictícia (Ana Souza) na configuração local do Git. A quarta tela é o narrador da
AT03 sem a leitura dentro do laço, em execução de verdade (o programa nunca para; o processo foi encerrado depois da
captura). Fica de fora a barra de abas da janela; no "git init", uma faixa cinza cobre o caminho da pasta temporária.
Visual Studio 2026: cópias dos projetos da aula, só o editor (sem a barra de título, que mostra as iniciais da conta).
Uso: python telas_a009.py <pasta das capturas> [terminal] [vs]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

import telas_a004
import telas_a006
from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA = LOG / 'Aula_009'
TERMINAL = {
    't01': FERR / 'git_21_sa3_init_gitignore.png',
    't02': FERR / 'git_22_sa3_config_add.png',
    't03': FERR / 'git_23_sa3_primeiro_commit.png',
}
VS = {
    'v01_vidas': AULA / 'img' / 'vs_exemplo_vidas_codigo.png',
    'v02_nunca_para': AULA / 'img' / 'vs_nunca_para_codigo.png',
    'v03_menu': AULA / 'Material_do_Docente' / 'Gabaritos' / 'img' / 'vs_menu_codigo.png',
}


def main():
    pasta, partes = Path(sys.argv[1]), sys.argv[2:] or ['terminal', 'vs']
    if 'terminal' in partes:
        for nome, destino in TERMINAL.items():
            f = telas_a006.recorte_terminal(pasta / f'{nome}.png', destino)
            if nome == 't01':      # 2ª linha, depois de "Initialized empty Git repository in " (36 colunas de 12,02 px)
                im = Image.open(f).convert('RGB')
                x = 11 + 36 * 12.02 - 1
                ImageDraw.Draw(im).rectangle([x, 9 + 23, x + 76 * 12.02, 9 + 2 * 23 - 2], fill=(96, 96, 96))
                im.save(f, optimize=True)
            print(f.relative_to(LOG), Image.open(f).size)
        im = Image.open(pasta / 't04.png').convert('RGB')      # só o começo da tela: o resto é a mesma pergunta repetida
        f = FERR / 'vs_18_programa_que_nunca_para.png'
        im.crop((0, 52, im.width - 20, 52 + 9 + 23 * 12)).save(f, optimize=True)
        print(f.relative_to(LOG), Image.open(f).size)
    if 'vs' in partes:
        for nome, destino in VS.items():
            destino.parent.mkdir(parents=True, exist_ok=True)
            telas_a004.recorte_codigo(Image.open(pasta / f'{nome}.png').convert('RGB')).save(destino, optimize=True)
            print(destino.relative_to(LOG), Image.open(destino).size)


if __name__ == '__main__':
    main()
