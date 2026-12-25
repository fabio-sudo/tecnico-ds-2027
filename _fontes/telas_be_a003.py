# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 3 de Back-End (Visual Studio 2026, 25/12/2026).

vs_porta_nao_existe: o projeto da AT03 com os dados trancados e a linha ana.Gols = -5; ainda no programa.
vs_porteiro_recusou: um programa pequeno (Tela_PortaQueConfere, em codigo_be_a003.py) aberto com "devenv /Run"; parou sozinho no throw.
Ficam de fora a barra de título (iniciais da conta) e as abas.
Uso: python telas_be_a003.py build/be_a003/telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a003 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    recusa, erro = P('recusa_c'), P('erro1')
    saidas = {
        IMG / 'vs_porta_nao_existe.png': empilhar(marcar(erro.crop((66, 146, 1086, 410)), [(120, 152, 290, 178, 1)]),
                                                  marcar(erro.crop((44, 786, 1086, 910)), [(60, 92, 960, 122, 2)])),
        IMG / 'vs_porteiro_recusou.png': empilhar(marcar(recusa.crop((12, 188, 1112, 698)), [(8, 298, 830, 322, 1), (156, 376, 560, 402, 2)]),
                                                  marcar(recusa.crop((12, 745, 732, 905)), [(6, 135, 640, 158, 3)])),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
