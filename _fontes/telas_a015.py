# -*- coding: utf-8 -*-
"""Monta as telas reais da Aula 15 de LOG: o site do GitHub e a janela de login do Git (24/12/2026).

GitHub: as páginas foram abertas no repositório PRIVADO de teste, com a autorização do docente, e fotografadas em partes
ampliadas (2x), que aqui são juntadas. Só na exibição, o usuário virou SEU-USUARIO, o nome do repositório perdeu o "-teste",
as fotos de perfil viraram círculos cinza e o tema é o claro. O formulário de criação não foi enviado pela página.
Janela de login: o Git Credential Manager foi aberto por um push de teste e fechado sem entrar com nada.
README no Visual Studio 2026: o modelo aberto com "devenv /Edit"; ficam de fora a barra de título e as abas.
Uso: python telas_a015.py [pasta das capturas]
"""
import sys
from pathlib import Path

from PIL import Image

from estilo import RAIZ
from telas_a007 import marcar

LOG = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
FERR = LOG / 'Ferramentas' / 'img'
GAB = LOG / 'Aula_015' / 'Material_do_Docente' / 'Gabaritos' / 'README' / 'monitor-de-turno'
PASTA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / 'build' / 'a015_capturas'
K = 758 / 550     # pixels da imagem para cada pixel da página


def pagina(largura, altura, partes):
    """Junta as partes: {nome: (x, y)}, com x e y em pixels da página."""
    out = Image.new('RGB', (round(largura * K), round(altura * K)), 'white')
    for nome, (x, y) in partes.items():
        out.paste(Image.open(PASTA / 'partes' / f'{nome}.png').convert('RGB'), (round(x * K), round(y * K)))
    return out


def corte(im, x0, y0, x1, y1):
    return im.crop(tuple(round(v * K) for v in (x0, y0, x1, y1)))


def empilhar(*ims, vao=26):
    out = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims) + vao * (len(ims) - 1)), '#8C959F')
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + vao
    return out


def main():
    novo = pagina(1100, 970, {'novo_00': (0, 0), 'novo_10': (550, 0), 'novo_01': (0, 430), 'novo_11': (550, 430), 'novo_botao': (380, 541.9)})
    vazio = pagina(1100, 1210, {'vazio_00': (0, 0), 'vazio_10': (550, 0), 'vazio_01': (0, 430), 'vazio_11': (550, 430), 'vazio_02': (0, 780)})
    env1 = pagina(1100, 860, {'env1_00': (0, 0), 'env1_10': (550, 0), 'env1_01': (0, 430), 'env1_11': (550, 430)})
    pronto = pagina(760, 1470, {'rd_00': (0, 0), 'rd_10': (210, 0), 'rd_01': (0, 430), 'rd_11': (210, 430), 'rd_02': (0, 860), 'rd_12': (210, 860)})
    colab = pagina(1100, 710, {'colab_01': (0, 280), 'colab_11': (550, 280), 'colab_00': (0, 0), 'colab_10': (550, 0)})
    commits = pagina(550, 780, {'commits_0': (0, 0), 'commits_1': (0, 350)})
    code = Image.open(PASTA / 'partes' / 'menu_code.png').convert('RGB').crop((26, 22, 600, 584))
    saidas = {
        'gh_01_novo_repositorio.png': marcar(corte(novo, 150, 75, 920, 925), [(322, 228, 1042, 284, 1), (850, 582, 1020, 640, 2), (904, 700, 1020, 750, 3), (842, 1093, 1044, 1149, 4)]),
        'gh_02_repositorio_vazio.png': empilhar(marcar(corte(vazio, 0, 60, 1100, 170), []), marcar(corte(vazio, 0, 425, 1100, 582), [(518, 82, 1462, 148, 1)]),
                                                corte(vazio, 0, 805, 548, 935)),
        'gh_03_sem_readme.png': corte(env1, 0, 0, 775, 675),
        'gh_04_com_readme.png': corte(pronto, 18, 0, 756, 436),     # só até o título: o README inteiro é a resposta do desafio
        'gh_05_commits.png': corte(commits, 15, 10, 545, 695),
        'gh_06_botao_code.png': marcar(code, [(404, 4, 566, 60, 1), (24, 246, 532, 296, 2)]),
        'gh_07_convidar.png': marcar(corte(colab, 0, 60, 1100, 680), [(1198, 2, 1324, 44, 1), (42, 198, 400, 246, 2), (876, 716, 1026, 772, 3)]),
        'vs_25_readme_modelo.png': marcar(Image.open(PASTA / 'vs_readme.png').convert('RGB').crop((8, 116, 830, 704)), [(6, 4, 132, 36, 1)]),
        'git_26_login_github.png': Image.open(PASTA / 'gcm.png').convert('RGB'),
    }
    GAB.mkdir(parents=True, exist_ok=True)
    corte(pronto, 18, 0, 756, 1290).save(GAB / 'pagina_no_github.png', optimize=True)   # só para o docente
    for nome, im in saidas.items():
        im.save(FERR / nome, optimize=True)
        print(nome, im.size)


if __name__ == '__main__':
    main()
