# -*- coding: utf-8 -*-
"""Gera os diagramas da Aula 6 de Programação Back-End: o do exemplo e o da demonstração (atrasado de propósito), os da AT06 e os da
recuperação. Os da oficina são cópias dos da Aula 5: hoje nenhuma classe muda. Depois, transforma cada um em imagem.

Usa drawio_be_a005.py e capturas_be_a005.py. As imagens precisam de internet. Uso: python drawio_be_a006.py [imagens]
"""
import shutil
import sys
from concurrent.futures import ThreadPoolExecutor

import capturas_be_a005 as cap
import codigo_be_a005 as c5
import codigo_be_a006 as c
import drawio_be_a005 as d

NOME = 'Diagramas/Diagrama_de_Classes.drawio'
EXEMPLO = c.ALUNO / 'Exemplo_ControleSemFio' / NOME
DEMO = c.DOC / 'Demonstracao' / 'Demonstracao_Controle' / NOME
AT06 = c.ALUNO / 'AT06_Playlist' / NOME
AT06_SOL = c.GAB / 'AT06_Playlist_solucao' / NOME
LOJA_INICIO = c.REC / 'Loja_Diagrama_inicio.drawio'
LOJA_SOL = c.GAB / 'Recuperacao' / 'Loja_Diagrama_solucao.drawio'
OFICINA = [c.DOC / 'PontoDePartida_Aula5' / c.SOLUCAO, c.GAB / 'Turno_X' / c.SOLUCAO, c.GAB / 'Turno_Y' / c.SOLUCAO]


def loja_inicio():
    cel = d.texto('t', 'A loja de jogos', 40, 30, 640, 30)
    cel += d.caixa('c1', 'NomeDaClasse', *d.VAZIA, 40, 80, 400) + d.caixa('c2', 'NomeDaClasse', *d.VAZIA, 580, 80, 400)
    cel += d.caixa('l1', 'NomeDaLista', d.VALORES, [], 40, 460, 220, lista=True) + d.seta('s', '', '', solta=(600, 400, 760, 400))
    d.arquivo(LOJA_INICIO, 'Diagrama', cel, 1040, 640)


def main():
    for destino, projeto, titulo, extra in (
            (EXEMPLO, c.EXEMPLO, 'O controle sem fio', {}),
            (DEMO, c.DEMO, 'O controle sem fio', {'mude': (('Controle', 'metodos', '+ Carregar()', None),)}),
            (AT06, c.AT06_INICIO, 'A playlist do treino', {}),
            (AT06_SOL, c.AT06, 'A playlist do treino', {}),
            (LOJA_SOL, {'': c.LOJA_2}, 'A loja de jogos', {})):
        cel, w, h = d.do_codigo(projeto, titulo, **extra)
        d.arquivo(destino, 'Diagrama', cel, w, h)
    loja_inicio()
    for p in OFICINA:
        c5.diagramas_da_oficina(p / 'Diagramas')


if __name__ == '__main__':
    main()
    if 'imagens' in sys.argv:
        with ThreadPoolExecutor(5) as ex:
            for f in ex.map(cap.um_diagrama, [(a, a.with_suffix('.png')) for a in (EXEMPLO, DEMO, AT06, AT06_SOL, LOJA_SOL)]):
                print(f.relative_to(c.AULA))
