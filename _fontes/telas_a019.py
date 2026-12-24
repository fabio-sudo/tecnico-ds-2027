# -*- coding: utf-8 -*-
"""Monta as telas reais da Aula 19 de LOG: o conflito no site do GitHub e no Visual Studio 2026 (24/12/2026).

GitHub: repositório PRIVADO de teste, com a autorização do docente ("Pode testar"), em partes ampliadas (2x) que aqui são juntadas.
Só na exibição: o usuário virou SEU-USUARIO, o repositório virou cantina-do-time ou monitor-do-trio e as fotos viraram círculos.
Visual Studio: a cantina em conflito numa pasta temporária, aberta numa janela própria; ficam de fora a barra de título e a conta, e
o caminho da pasta no painel foi trocado pelo nome do repositório. O editor de mesclagem foi aberto por vsDiffMerge.exe.
As telas do Guia do Git usam a cantina: o conflito do Monitor do Trio é atividade e só aparece nos gabaritos.
Uso: python telas_a019.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

import telas_a018 as t18
from codigo_a019 import AULA
from figuras_a011 import F
from telas_a007 import marcar
from telas_a015 import FERR

CAP = Path(__file__).parent / 'build' / 'a019_capturas'
t18.PARTES = CAP / 'partes'
GAB = AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'


def vs(n):
    return Image.open(CAP / f'vs_{n}.png').convert('RGB')


def main():
    conf = t18.pagina(730, 430, {'conf_b': (200, 610), 'conf_a': (20, 610)}, 20, 610)
    web = t18.pagina(815, 430, {'web_b': (535, 205), 'web_a': (270, 205)}, 270, 205)
    livre = t18.pagina(730, 430, {'livre_b': (200, 560), 'livre_a': (20, 560)}, 20, 560)
    ramos = t18.pagina(800, 430, {'ramos_b': (520, 430), 'ramos_a': (270, 430)}, 270, 430)
    pais = t18.pagina(1065, 430, {'pais_b': (530, 110), 'pais_a': (15, 110)}, 15, 110)
    v1, v2, v3 = vs(1), vs(2), vs(3)
    editor = v1.crop((42, 78, 1190, 520))
    painel = v2.crop((1622, 84, 1912, 494))
    d = ImageDraw.Draw(painel)
    d.rectangle((62, 251, 262, 271), fill=painel.getpixel((200, 290)))
    d.text((64, 261), 'cantina-do-time', font=F(15, False), fill='#D6D6D6', anchor='lm')
    mescla = v3.crop((42, 78, 1610, 780))
    saidas = {
        FERR / 'gh_18_conflito_no_pedido.png': marcar(conf.crop((10, 34, 980, 326)), [(158, 26, 640, 62, 1), (100, 207, 356, 262, 2)]),
        FERR / 'gh_19_editor_do_site.png': web.crop((8, 8, 1118, 480)),
        FERR / 'gh_20_conflito_resolvido.png': marcar(livre.crop((10, 100, 980, 408)), [(168, 14, 466, 46, 1), (158, 118, 470, 152, 2), (100, 224, 354, 274, 3)]),
        FERR / 'vs_git_03_conflito.png': editor, FERR / 'vs_git_04_nao_mescladas.png': painel, FERR / 'vs_git_05_editor_de_mesclagem.png': mescla,
        GAB / 'tres_resolucoes.png': ramos.crop((8, 6, 1100, 302)), GAB / 'commit_com_dois_pais.png': pais.crop((0, 10, 1464, 318))}
    GAB.mkdir(parents=True, exist_ok=True)
    for f, im in saidas.items():
        im.save(f, optimize=True)
        print(f.name, im.size)


if __name__ == '__main__':
    main()
