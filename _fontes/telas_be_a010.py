# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 10 de Back-End (Visual Studio 2026, 25/12/2026).

vs_sem_tolist: a AT03 no passo 3, sem o ToList(). vs_mural_pede_time: a AT04, com o mural pedindo o time, que não foi copiado (só a Lista de Erros).
Os dois projetos foram abertos com "devenv /Run" e, na pergunta sobre a última compilação, "Não". Ficam de fora a barra de título (iniciais
da conta), as abas e o Gerenciador de Soluções. Uso: python telas_be_a010.py build/be_a010_telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a010 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    lista, time = P('sem_tolist'), P('pede_time')
    saidas = {
        IMG / 'vs_sem_tolist.png': empilhar(marcar(lista.crop((66, 560, 1186, 700)), [(400, 38, 866, 72, 1)]),
                                            marcar(lista.crop((44, 786, 1164, 950)), [(60, 94, 1118, 162, 2)])),
        IMG / 'vs_mural_pede_time.png': marcar(time.crop((44, 786, 1164, 950)), [(156, 94, 748, 118, 1)]),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
