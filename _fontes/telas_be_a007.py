# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 7 de Back-End (Visual Studio 2026, 25/12/2026).

vs_lista_sem_new: o projeto da AT03 sem a linha Elenco = new List<Jogador>(); aberto com "devenv /Run"; parou sozinho na linha 15.
vs_lista_cheia: a mochila da AT01, na lista, com a linha a mais Console.WriteLine(mochila[4]); parou sozinho na linha 17.
Ficam de fora a barra de título (iniciais da conta) e as abas.
Uso: python telas_be_a007.py build/be_a007_telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a007 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    sem, cheia = P('sem_new'), P('lista')
    saidas = {
        IMG / 'vs_lista_sem_new.png': marcar(sem.crop((12, 190, 1012, 680)), [(4, 400, 730, 425, 1), (156, 102, 556, 130, 2)]),
        IMG / 'vs_lista_cheia.png': empilhar(marcar(cheia.crop((12, 190, 1262, 590)), [(4, 347, 450, 373, 1), (464, 158, 1200, 206, 2)]),
                                             marcar(cheia.crop((12, 745, 732, 905)), [(6, 135, 580, 158, 3)])),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
