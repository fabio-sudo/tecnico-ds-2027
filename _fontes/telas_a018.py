# -*- coding: utf-8 -*-
"""Monta as telas reais da Aula 18 de LOG: branch, pull request, revisão e junção no site do GitHub (24/12/2026).

As páginas são do repositório PRIVADO de teste, com a autorização do docente ("Pode testar"), fotografadas em partes ampliadas (2x)
que aqui são juntadas. Só na exibição: o usuário virou SEU-USUARIO, o repositório virou cantina-do-time (telas do Guia do Git) ou
monitor-do-trio (telas do gabarito e lista de pull requests), o e-mail virou seu-email@example.com, as fotos de perfil viraram círculos cinza, o tema é o claro e ficaram de fora dois comentários automáticos
de uma ferramenta instalada na conta do docente. A mesma conta fez os dois papéis (quem escreve e quem revisa): por isso aparece
"Author" nos comentários do revisor e as opções Approve e Request changes estão apagadas.
As telas do Guia do Git usam a cantina do time, que não é atividade dos alunos: a revisão do Monitor de Turno é resposta da
Atividade 5 e fica só nos gabaritos.
Uso: python telas_a018.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

from telas_a007 import marcar
from telas_a015 import FERR, K, empilhar

GAB = Path(__file__).parents[1] / 'Planejamento_Tecnico_DS' / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / 'Aula_018' / 'Material_do_Docente' / 'Gabaritos' / 'img'
PARTES = Path(__file__).parent / 'build' / 'a018_capturas' / 'partes'


def pagina(largura, altura, partes, x0=0, y0=0):
    """Junta as partes {nome: (x, y)}; (x, y) é o canto na página e (x0, y0) o canto da tela montada."""
    out = Image.new('RGB', (round(largura * K), round(altura * K)), 'white')
    for nome, (x, y) in partes.items():
        out.paste(Image.open(PARTES / f'{nome}.png').convert('RGB'), (round((x - x0) * K), round((y - y0) * K)))
    return out


def em_branco(im, largura):
    out = Image.new('RGB', (largura, im.height), 'white')
    out.paste(im, (0, 0))
    return out


def main():
    # telas do Guia do Git: a cantina do time (pull request 6 do repositório de teste)
    aviso = pagina(790, 215, {'c_aviso_a': (20, 60), 'c_aviso_b': (240, 60)}, 20, 60)
    form = pagina(740, 650, {'c_form_a1': (29, 340), 'c_form_b1': (190, 340), 'c_form_a0': (29, 123), 'c_form_b0': (190, 123)}, 29, 123)
    topo = pagina(1050, 245, {'c_topo_a': (25, 125), 'c_topo_b': (510, 125)}, 25, 125)
    arq = pagina(560, 370, {'c_arq_mais': (510, 300)}, 510, 300)
    coment = pagina(550, 450, {'c_coment': (510, 415)}, 510, 415)
    rev = pagina(745, 572, {'c_rev_b1': (345, 440), 'c_rev_a1': (150, 440), 'c_rev_b0': (345, 298), 'c_rev_a0': (150, 298)}, 150, 298)
    conv = pagina(675, 630, {'c_conv_b0': (200, 640), 'c_conv_a0': (75, 640), 'c_conv_b1': (200, 840), 'c_conv_a1': (75, 840)}, 75, 640)
    sug = pagina(630, 430, {'c_sug_b': (200, 1290), 'c_sug_a': (120, 1290)}, 120, 1290)
    resp = pagina(675, 580, {'c_resp_b0': (200, 860), 'c_resp_a0': (75, 860), 'c_resp_b1': (200, 1010), 'c_resp_a1': (75, 1010)}, 75, 860)
    jun = pagina(730, 430, {'c_jun_b': (200, 0), 'c_jun_a': (20, 0)}, 20, 0)
    conf = pagina(730, 450, {'c_conf_b': (200, 0), 'c_conf_a': (20, 0)}, 20, 0)
    fim = pagina(730, 430, {'c_fim_b': (200, 0), 'c_fim_a': (20, 0)}, 20, 0)
    lista = pagina(815, 430, {'lista_b': (530, 115), 'lista_a': (265, 115)}, 265, 115)
    saidas = {
        'gh_08_aviso_pull_request.png': marcar(aviso.crop((0, 70, 1030, 262)), [(757, 123, 1003, 171, 1)]),
        'gh_09_abrir_pull_request.png': marcar(form.crop((0, 0, 980, 896)), [(68, 123, 478, 167, 1), (80, 236, 976, 283, 2), (91, 411, 976, 762, 3), (720, 830, 936, 878, 4)]),
        'gh_10_files_changed.png': empilhar(marcar(topo.crop((0, 118, 812, 180)), [(580, 6, 794, 56, 1)]), marcar(em_branco(arq.crop((44, 36, 758, 300)), 812), [(48, 190, 88, 230, 2)]), vao=14),
        'gh_11_comentario_na_linha.png': marcar(coment.crop((55, 68, 726, 574)), [(93, 172, 639, 342, 1), (471, 400, 654, 450, 2)]),
        'gh_12_enviar_revisao.png': marcar(rev.crop((0, 4, 862, 780)), [(16, 151, 812, 323, 1), (2, 446, 410, 498, 2), (639, 707, 847, 757, 3)]),
        'gh_13_conversa.png': marcar(conv.crop((15, 62, 900, 848)), [(122, 637, 870, 683, 1), (78, 711, 303, 761, 2)]),
        'gh_14_resposta_e_correcao.png': marcar(resp.crop((70, 0, 896, 785)), [(64, 446, 524, 481, 1), (236, 19, 332, 52, 2), (23, 629, 248, 679, 3)]),
        'gh_15_juntar.png': empilhar(marcar(jun.crop((10, 155, 980, 378)), [(104, 138, 353, 187, 1)]), marcar(conf.crop((10, 12, 980, 556)), [(104, 469, 277, 518, 2)]), marcar(fim.crop((10, 74, 980, 300)), [(776, 131, 939, 181, 3)])),
        'gh_16_sugestao.png': marcar(sug.crop((8, 30, 835, 470)), [(361, 372, 561, 416, 1)]),
        'gh_17_lista_fechados.png': marcar(lista.crop((0, 8, 1123, 580)), [(208, 152, 330, 190, 1)]),
    }
    for nome, im in saidas.items():
        im.save(FERR / nome, optimize=True)
        print(nome, im.size)

    # exemplo real de uma boa revisão do Monitor de Turno: é resposta da Atividade 5, só para o docente
    conv = pagina(725, 1340, {'conv_b0': (200, 110), 'conv_a0': (25, 110), 'conv_b1': (200, 640), 'conv_a1': (75, 640), 'conv_b2': (200, 1020), 'conv_a2': (75, 1020)}, 25, 110)
    resp = pagina(675, 430, {'resp_b': (200, 1110), 'resp_a': (75, 1110)}, 75, 1110)
    sug = pagina(630, 430, {'sug_b': (200, 975), 'sug_a': (120, 975)}, 120, 975)
    GAB.mkdir(parents=True, exist_ok=True)
    for nome, im in {
        'revisao_do_titulo.png': conv.crop((95, 757, 968, 1575)),
        'resposta_do_titulo.png': resp.crop((68, 45, 902, 556)),
        'sugestao_nas_leituras.png': sug.crop((8, 48, 838, 392)),
    }.items():
        im.save(GAB / nome, optimize=True)
        print('gabarito', nome, im.size)


if __name__ == '__main__':
    main()
