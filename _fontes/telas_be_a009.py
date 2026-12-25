# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 9 de Back-End (Visual Studio 2026, 25/12/2026).

vs_tres_devem: a AT03 no passo 2, com a promessa na base e nenhuma resposta. vs_contrato_vazio: a AT04, com o barril que assinou e não cumpriu.
Os dois projetos foram abertos com "devenv /Run" e, na pergunta sobre a última compilação, "Não". Ficam de fora a barra de título (iniciais
da conta), as abas e o Gerenciador de Soluções. Uso: python telas_be_a009.py build/be_a009_telas
"""
import sys
from pathlib import Path

from PIL import Image

from codigo_be_a009 import AULA
from telas_a007 import marcar
from telas_a013 import empilhar

IMG = AULA / 'img'


def main():
    P = lambda n, ext='png': Image.open(Path(sys.argv[1]) / f'{n}.{ext}').convert('RGB')
    tres, vazio = P('tres_devem'), P('contrato_vazio')
    saidas = {
        IMG / 'vs_tres_devem.png': empilhar(marcar(tres.crop((66, 146, 1086, 420)), [(166, 58, 522, 88, 1)]),
                                            marcar(tres.crop((44, 786, 1064, 956)), [(60, 92, 700, 168, 2)])),
        IMG / 'vs_contrato_vazio.png': empilhar(marcar(vazio.crop((66, 146, 1086, 330)), [(166, 58, 500, 88, 1)]),
                                                marcar(vazio.crop((44, 786, 1064, 934)), [(60, 92, 740, 144, 2)])),
    }
    # draw.io no navegador: um clique na linha, Ctrl + D e Ctrl + I, numa caixa de teste
    saidas[AULA / 'Atividades' / 'img' / 'tela_01_linha_nova.png'] = P('drawio_linha_nova', 'jpg').crop((340, 200, 752, 392)).resize((824, 384), Image.LANCZOS)
    for f, im in saidas.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, optimize=True)
        print(f.relative_to(AULA), im.size)


if __name__ == '__main__':
    main()
