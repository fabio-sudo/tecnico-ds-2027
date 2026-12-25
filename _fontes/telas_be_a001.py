# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 1 de Back-End (Visual Studio 2026, 24/12/2026).

O projeto Exemplo_LugarVazio foi aberto com "devenv /Run" e parou sozinho na linha 19; na janela Locais, a ficha ana e o vetor
time foram abertos com um clique. O código da AT03: cópia da solução, aberta com "devenv /Edit". Ficam de fora as barras de
título (iniciais da conta) e as abas.
Uso: python telas_be_a001.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a001 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    exc, ana, time, cod = P('vs_exc'), P('vs_ana'), P('vs_time'), P('vs_cod')
    saidas = {
        IMG / 'vs_ficha_da_ana.png': marcar(ana.crop((16, 745, 716, 950)), [(3, 113, 640, 135, 1), (3, 136, 640, 199, 2)]),
        IMG / 'vs_lugar_vazio.png': empilhar(marcar(exc.crop((16, 180, 1016, 625)), [(217, 98, 334, 130, 1), (183, 398, 950, 429, 2)]),
                                             marcar(time.crop((16, 745, 716, 950)), [(3, 156, 640, 178, 3)])),
        IMG / 'vs_codigo_da_ficha.png': cod.crop((30, 145, 960, 740)),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
