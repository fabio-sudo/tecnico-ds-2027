# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 4 de Back-End (Visual Studio 2026, 25/12/2026).

vs_fora_da_lista: o passo 4 da AT03 (PosicaoEmCampo.Batata), aberto com "devenv /Run"; a Lista de Erros abriu sozinha.
vs_falta_o_using: a AT04 organizada, sem um dos dois using do Program.cs.
vs_gavetas: a AT04 pronta, com o arquivo da lista aberto e as pastas no Gerenciador de Soluções (cópia fora de repositório do Git).
Ficam de fora a barra de título (iniciais da conta), as abas e o Gerenciador de Soluções das duas primeiras (sinais do Git desta máquina).
Uso: python telas_be_a004.py build/be_a004/telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a004 import AULA
from telas_a007 import marcar
from telas_a013 import ao_lado, empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    lista, falta, pastas = P('lista'), P('using'), P('pastas')
    saidas = {
        IMG / 'vs_fora_da_lista.png': empilhar(marcar(lista.crop((66, 146, 1086, 386)), [(118, 130, 528, 156, 1)]),
                                               marcar(lista.crop((44, 786, 1086, 910)), [(60, 92, 580, 122, 2)])),
        IMG / 'vs_falta_o_using.png': empilhar(marcar(falta.crop((66, 146, 1246, 386)), [(118, 0, 480, 24, 1), (118, 86, 582, 156, 2)]),
                                               marcar(falta.crop((44, 786, 1224, 960)), [(60, 92, 1104, 122, 3)])),
        IMG / 'vs_gavetas.png': ao_lado(marcar(pastas.crop((66, 146, 706, 390)), [(118, 0, 510, 24, 1), (160, 62, 430, 88, 2)]),
                                        marcar(pastas.crop((1622, 88, 1912, 342)), [(58, 170, 176, 222, 3)])),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
