# -*- coding: utf-8 -*-
"""Telas reais da Aula 20 de Programação Back-End (28/12/2026): o Postman sem conta, com os pedidos do campeonato e da oficina. Os programas são
os testados por codigo_be_a020.py.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a020.py [campeonato] [oficina]      (feche antes o que estiver na porta 5080)
"""
import sys

import codigo_be_a020 as c
from capturas_be_a014 import guarde
from postman_sem_conta import Postman

ALUNO, DOC = c.AULA / 'img', c.DOC / 'img'
SITE = 'localhost:5080'
PEDACO = (380, 48, 1192, 540)                               # tira a coluna da esquerda e a barra do Postman
ALTO = (380, 48, 1192, 620)


def abrir():
    P = Postman(c.BUILD, 1240, 760)
    P.entrar_sem_conta()
    P.tema_claro()
    P.pg.clicar_em('[data-testid=aether-banner] button')
    P.endereco(SITE)
    P.enviar()
    # sobe a linha que separa o pedido da resposta: some o vazio do meio e cabe mais resposta
    rato = lambda tipo, y, **k: P.pg.cdp('Input.dispatchMouseEvent', type=tipo, x=786, y=y, **k)
    linha = P.pg.js('(() => { const e = [...document.querySelectorAll("*")].filter(x => getComputedStyle(x).cursor.includes("row-resize") || getComputedStyle(x).cursor.includes("ns-resize")).map(x => x.getBoundingClientRect()).filter(r => r.width > 300); return e.length ? e[0].y + e[0].height / 2 : 0; })()')
    rato('mouseMoved', linha)
    rato('mousePressed', linha, button='left', clickCount=1)
    for k in range(1, 11):
        rato('mouseMoved', linha + (325 - linha) * k / 10, button='left', buttons=1)
    rato('mouseReleased', 325, button='left', clickCount=1)
    return P


def pedir(P, caminho, pasta, nome, marcas=(), caixa=PEDACO):
    P.endereco(SITE + caminho)
    P.enviar()
    guarde(P.foto(), pasta, nome, marcas, caixa)


def telas(chave, lista):
    """Uma API ligada e, com ela, os pedidos em ordem. O Postman é o mesmo do começo ao fim."""
    with c.Ligado(chave, c.PROJETOS.get(chave, (c.CAMP,))[0]):
        for item in lista:
            pedir(POSTMAN, *item)


def campeonato():
    telas('at03', [('/api/jogadores', ALUNO, 'postman_todos', ((396, 137, 1), (800, 157, 2), (1090, 138, 3), (884, 340, 4), (760, 500, 5)), ALTO), ('/api/jogadores/3', DOC, 'postman_o_3'), ('/api/jogadores/99', DOC, 'postman_o_99'),
                   ('/api/jogadores?time=Azul', DOC, 'postman_do_azul', (), ALTO), ('/api/jogadores?time=Amarelo', DOC, 'postman_do_amarelo'), ('/api/jogador/3', DOC, 'postman_endereco_errado'), ('/api/jogadores/abc', DOC, 'postman_abc', (), ALTO)])
    telas('at03_sem_if', [('/api/jogadores/99', DOC, 'postman_sem_o_if')])
    telas('erro_first', [('/api/jogadores/99', DOC, 'postman_first', (), (380, 48, 1192, 476))])            # sem as linhas que mostram as pastas deste computador


def oficina():
    telas('at04', [('/api/ordens/12', DOC, 'postman_ordem_12'), ('/api/ordens?status=Aberta', DOC, 'postman_abertas', (), ALTO), ('/api/ordens?status=Banana', DOC, 'postman_banana', (), ALTO)])


if __name__ == '__main__':
    POSTMAN = abrir()
    try:
        for passo in sys.argv[1:] or ('campeonato', 'oficina'):
            globals()[passo]()
    finally:
        POSTMAN.fechar()
