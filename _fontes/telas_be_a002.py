# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 2 de Back-End (Visual Studio 2026, 25/12/2026).

vs_this: a demonstração aberta com "devenv /Run" parou sozinha na linha 29; na janela Locais, a linha this foi aberta com um clique.
vs_falta: o projeto da AT04 com um dado a menos no new da linha 5. Ficam de fora a barra de título (iniciais da conta) e as abas.
Uso: python telas_be_a002.py build/be_a002/telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a002 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    this, falta = P('vs_this'), P('vs_falta')
    saidas = {
        IMG / 'vs_quem_trabalha.png': empilhar(marcar(this.crop((16, 260, 1266, 692)), [(224, 214, 446, 240, 1)]),
                                               marcar(this.crop((16, 745, 732, 947)), [(3, 115, 640, 136, 2), (3, 157, 640, 178, 3)])),
        IMG / 'vs_faltou_um_dado.png': empilhar(marcar(falta.crop((66, 146, 1086, 259)), [(120, 86, 552, 112, 1)]),
                                                marcar(falta.crop((44, 786, 1086, 910)), [(60, 92, 1036, 122, 2)])),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
