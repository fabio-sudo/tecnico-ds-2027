# -*- coding: utf-8 -*-
"""Recorta as telas reais da Aula 11 de LOG (Visual Studio 2026, 23/12/2026).

A exceção: o projeto Exemplo_PosicaoQueNaoExiste foi aberto com "devenv /Run", que inicia a depuração, e parou sozinho na
linha 8. Ficam de fora a barra de título (iniciais da conta), a barra de processos e o Gerenciador de Soluções.
Os códigos: cópias dos projetos da aula, só o editor.
Uso: python telas_a011.py <pasta das capturas>
"""
import sys
from pathlib import Path

from PIL import Image

import telas_a004
from estilo import RAIZ
from telas_a007 import FUNDO, marcar

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
AULA = LOG / 'Aula_011'
GI = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
VS = {
    'v01_sem': AULA / 'img' / 'vs_camisas_sem_vetor.png',
    'v02_com': AULA / 'img' / 'vs_camisas_com_vetor.png',
    'v03_gols': GI / 'vs_gols_codigo.png',
    'v04_ranking': GI / 'vs_ranking_codigo.png',
}

LIMITE = {'v03_gols': 731}     # o editor não mostra as 32 linhas: a imagem termina na linha 27, inteira


def excecao(vs):
    """O aviso da exceção, com a linha parada (em cima), e a janela Locais (embaixo)."""
    topo = marcar(vs.crop((0, 158, 1010, 585)), [(162, 184, 656, 206, 1), (166, 260, 748, 286, 2, 'baixo')])
    locais = marcar(vs.crop((8, 745, 712, 925)), [(12, 135, 480, 177, 3)])
    out = Image.new('RGB', (topo.width, topo.height + 12 + locais.height), FUNDO)
    out.paste(topo, (0, 0))
    out.paste(locais, (0, topo.height + 12))
    return out


def main():
    pasta = Path(sys.argv[1])
    f = FERR / 'vs_19_posicao_que_nao_existe.png'
    excecao(Image.open(pasta / 'v05_excecao.png').convert('RGB')).save(f, optimize=True)
    print(f.relative_to(LOG), Image.open(f).size)
    for nome, destino in VS.items():
        destino.parent.mkdir(parents=True, exist_ok=True)
        telas_a004.recorte_codigo(Image.open(pasta / f'{nome}.png').convert('RGB'), LIMITE.get(nome)).save(destino, optimize=True)
        print(destino.relative_to(LOG), Image.open(destino).size)


if __name__ == '__main__':
    main()
