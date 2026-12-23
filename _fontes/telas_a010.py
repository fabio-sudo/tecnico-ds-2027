# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 10 de LOG (Terminal do Windows e Visual Studio, 23/12/2026).

Terminal: uma janela do PowerShell executou os comandos da Parte E da AT05 numa cópia do projeto SA3_MonitorDeTurno que já
tinha o commit da Aula 9, com a pasta LOG mapeada na unidade L: e a aluna fictícia (Ana Souza) na configuração local do
Git. Fica de fora a barra de abas da janela.
Visual Studio 2026: cópias dos projetos da aula, só o editor (sem a barra de título, que mostra as iniciais da conta).
Uso: python telas_a010.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image

import telas_a004
import telas_a006
from estilo import RAIZ

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA = LOG / 'Aula_010'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
TERMINAL = {'t01': FERR / 'git_24_sa3_etapa1_modificado.png', 't02': FERR / 'git_25_sa3_etapa1_commit.png'}
VS = {
    'v01_while': AULA / 'img' / 'vs_aquecimento_com_while.png',
    'v02_for': AULA / 'img' / 'vs_aquecimento_com_for.png',
    'v03_campeonato': GI / 'vs_campeonato_codigo.png',
    'v04_recorde': GI / 'vs_recorde_codigo.png',
}


def main():
    pasta = Path(sys.argv[1])
    for nome, destino in TERMINAL.items():
        f = telas_a006.recorte_terminal(pasta / f'{nome}.png', destino)
        print(f.relative_to(LOG), Image.open(f).size)
    for nome, destino in VS.items():
        destino.parent.mkdir(parents=True, exist_ok=True)
        telas_a004.recorte_codigo(Image.open(pasta / f'{nome}.png').convert('RGB')).save(destino, optimize=True)
        print(destino.relative_to(LOG), Image.open(destino).size)


if __name__ == '__main__':
    main()
