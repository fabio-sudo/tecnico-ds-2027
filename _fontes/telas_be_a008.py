# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 8 de Back-End (Visual Studio 2026, 25/12/2026).

vs_sem_base: a AT03 no passo 2, com ": Personagem" e sem ": base(nome)". vs_abstrata: o passo 6, com new Personagem depois do abstract.
Os dois projetos foram abertos com "devenv /Run"; a Lista de Erros abriu sozinha. Ficam de fora a barra de título (iniciais da conta), as
abas e o Gerenciador de Soluções. Uso: python telas_be_a008.py build/be_a008_telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a008 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    sem, abst = P('sem_base'), P('abstrata')
    saidas = {
        IMG / 'vs_sem_base.png': empilhar(marcar(sem.crop((66, 146, 1086, 418)), [(166, 58, 522, 88, 1), (204, 186, 500, 214, 2)]),
                                          marcar(sem.crop((44, 786, 1064, 910)), [(60, 92, 996, 122, 3)])),
        IMG / 'vs_abstrata.png': empilhar(marcar(abst.crop((66, 472, 1086, 608)), [(126, 64, 576, 94, 1)]),
                                          marcar(abst.crop((44, 786, 1064, 910)), [(60, 92, 704, 122, 2)])),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
