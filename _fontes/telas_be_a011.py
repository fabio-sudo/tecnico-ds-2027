# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 11 de Back-End (Visual Studio 2026, 26/12/2026).

vs_arquivo_no_projeto: a AT03 depois do passo 3, com o saves.json no Gerenciador de Soluções. vs_virgula_esquecida: o mesmo arquivo sem a
vírgula depois de "Rafa" (o Visual Studio mostra um aviso, em verde). vs_excecao_json: o programa executado com esse arquivo. O projeto foi
aberto com "devenv /Run", e o arquivo, com "devenv /Edit". Ficam de fora a barra de título (iniciais da conta) e as outras janelas.
Uso: python telas_be_a011.py build/be_a011_telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a011 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def lado_a_lado(a, b, vao=16):
    im = Image.new('RGB', (a.width + vao + b.width, max(a.height, b.height)), 'white')
    im.paste(a, (0, 0))
    im.paste(b, (a.width + vao, 0))
    return im


def main():
    P = lambda n: Image.open(Path(sys.argv[1]) / f'{n}.png').convert('RGB')
    projeto, aviso, excecao = P('projeto'), P('json_aviso'), P('excecao')
    saidas = {
        IMG / 'vs_arquivo_no_projeto.png': lado_a_lado(projeto.crop((44, 142, 640, 520)), marcar(projeto.crop((1622, 186, 1912, 346)), [(58, 120, 164, 150, 1)])),
        IMG / 'vs_virgula_esquecida.png': empilhar(marcar(aviso.crop((44, 142, 760, 382)), [(166, 150, 372, 178, 1)]), marcar(aviso.crop((44, 742, 760, 776)), [(122, 2, 210, 32, 2)])),
        IMG / 'vs_excecao_json.png': marcar(excecao.crop((14, 304, 1262, 624)), [(456, 158, 1146, 206, 1)]),
    }
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
