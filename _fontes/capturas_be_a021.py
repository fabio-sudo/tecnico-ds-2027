# -*- coding: utf-8 -*-
"""Telas reais da Aula 21 de Programação Back-End (28/12/2026): o Postman sem conta, com o POST do campeonato e o da oficina: o certo, os errados
e a lista que esquece. Os programas são os testados por codigo_be_a021.py.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a021.py [formato] [campeonato] [oficina]      (feche antes o que estiver na porta 5080)
"""
import sys
import time

import codigo_be_a021 as c
from capturas_be_a014 import guarde
from postman_sem_conta import Postman

ALUNO, DOC = c.AULA / 'img', c.DOC / 'img'
SITE = 'localhost:5080'
CIMA, MEIO, ALTO = (380, 48, 1192, 400), (380, 48, 1192, 600), (380, 48, 1192, 700)     # sem a coluna da esquerda e a barra do Postman
J, R = '/api/jogadores', '/api/ordens'


def abrir():
    P = Postman(c.BUILD, 1240, 760)
    P.entrar_sem_conta()
    P.tema_claro()
    P.pg.clicar_em('[data-testid=aether-banner] button')
    return P


def lista(P, caminho, pasta, nome, caixa=ALTO):
    """Um GET. O corpo do POST fica guardado na aba Body: o Postman não o manda junto com o GET."""
    P.metodo('GET')
    P.endereco(SITE + caminho)
    P.enviar()
    guarde(P.foto(), pasta, nome, (), caixa)


def criar(P, caminho, texto, pasta, nome, caixa=ALTO, marcas=()):
    P.escrever_corpo(texto)
    P.enviar()
    guarde(P.foto(), pasta, nome, marcas, caixa)


def abrir_post(P, caminho, texto):
    P.metodo('POST')
    P.endereco(SITE + caminho)
    P.corpo_json(texto)
    P.pg.js('document.activeElement && document.activeElement.blur()')


def campeonato():
    P = POSTMAN
    with c.Ligado('at03a', c.CAMP):                         # sem static e sem regra
        abrir_post(P, J, c.NINA)
        guarde(P.foto(), ALUNO, 'postman_post', ((485, 140, 1), (800, 157, 2), (673, 184, 3), (738, 260, 4), (905, 236, 5), (1090, 138, 6)), CIMA)
        P.enviar()
        guarde(P.foto(), DOC, 'postman_201', (), ALTO)
        aba = [x for x in P.pg.achar('*', 'Headers', None) if x[1] > 440 and x[2] < 120][-1]
        P.pg.clicar(*P._meio(aba))
        time.sleep(0.8)
        guarde(P.foto(), ALUNO, 'postman_location', ((aba[0] + 35, aba[1] - 18, 1),), ALTO)
        P.pg.clicar(*P._meio([x for x in P.pg.achar('*', 'Body', None) if x[1] > 440 and x[2] < 120][-1]))
        time.sleep(0.5)
        lista(P, J + '/7', DOC, 'postman_o_7_sumiu')
        P.metodo('POST')
        P.endereco(SITE + J)
        criar(P, J, c.corpo(time='Roxo', posicao='Ala'), DOC, 'postman_sem_nome_passou')
    with c.Ligado('at03', c.CAMP):
        criar(P, J, c.corpo(time='Roxo', posicao='Ala'), DOC, 'postman_sem_nome_400')
        criar(P, J, '{}', DOC, 'postman_chaves_vazias')
        criar(P, J, c.BALCAO[6][2], DOC, 'postman_sem_virgula')
        criar(P, J, c.BALCAO[4][2], DOC, 'postman_esperta')
    with c.Ligado('erro_recebe_jogador', c.CAMP):
        criar(P, J, c.BALCAO[4][2], DOC, 'postman_recebe_jogador')


def oficina():
    P = POSTMAN
    with c.Ligado('at04', c.OFI):
        if 'campeonato' in PASSOS:
            P.endereco(SITE + R)
        else:
            abrir_post(P, R, c.TORNO)
        criar(P, R, c.TORNO, DOC, 'postman_ordem_16')
        criar(P, R, c.corpo(equipamento='TORNO-01'), DOC, 'postman_ordem_sem_problema')
        criar(P, R, c.ATAQUE[6][2], DOC, 'postman_prensa_99')


def formato():
    """O corpo que ficou em Text, o que o Postman escolhe sozinho. Precisa vir antes dos outros: depois de escolher JSON, ele não volta para Text."""
    P = POSTMAN
    with c.Ligado('at04', c.OFI):
        P.metodo('POST')
        P.endereco(SITE + R)
        P.aba('body')
        P.pg.clicar(*P._meio(P._texto('raw')))
        time.sleep(0.6)
        criar(P, R, c.TORNO, DOC, 'postman_415')


if __name__ == '__main__':
    PASSOS = sys.argv[1:] or ('formato', 'campeonato', 'oficina')
    POSTMAN = abrir()
    try:
        for passo in PASSOS:
            globals()[passo]()
    finally:
        POSTMAN.fechar()
