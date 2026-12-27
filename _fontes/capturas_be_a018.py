# -*- coding: utf-8 -*-
"""Telas reais para a Aula 18 de Programação Back-End: a sala de esportes no navegador (Edge), o pedido de exemplo no Insomnia sem conta e a
janela do servidor. O servidor é o que vai para o aluno, já testado por codigo_be_a018.py.

As telas com as respostas do cartão A ficam só no material do docente.

Uso: python capturas_be_a018.py [navegador] [janela] [insomnia]            (feche antes o que estiver na porta 5080)
"""
import json
import subprocess
import sys
import time
from http.client import HTTPConnection

import capturas_be_a015 as cap
import capturas_be_a017 as c17
import codigo_be_a018 as c
import navegador_f12 as nf
from insomnia_sem_conta import Insomnia

DOC, IMG = c.DOC / 'img', c.AULA / 'img'
SITE, N = 'http://localhost:5080', 2


def ir(n, caminho, espera=1.2):
    n.site.cdp('Page.navigate', url=SITE + caminho)
    time.sleep(espera)


def navegador():
    with c.Ligada() as s:
        n = nf.Navegador(c.BUILD, SITE + '/', porta=9336, largura=900, altura=900, f12=False)
        try:
            ir(n, '/')
            n.site.js("document.querySelector('input').value = 'Nina Souza'; document.querySelector('select').value = 'A'")
            cap.foto(n, IMG, 'nav_entrada', 'Sala de esportes', [(490, 158, 1), (490, 246, 2), (130, 336, 3)], 600)
            n.site.js("document.querySelector('form').submit()")
            time.sleep(1.2)
            cap.foto(n, IMG, 'nav_lista', 'Sala de esportes', (), 985)
            s.pedir('GET', f'{c.L}/1')
            ir(n, '/comprovante')
            cap.foto(n, IMG, 'nav_comprovante', 'Comprovante', (), 500)
            s.fazer('A')
            ir(n, '/comprovante')
            cap.foto(n, DOC, 'nav_comprovante_cheio', 'Comprovante', (), 880)
            ir(n, '/')
            cap.foto(n, DOC, 'nav_lista_depois', 'Sala de esportes', (), 985)
        finally:
            n.fechar()
    for a in (c.BUILD / 'programas' / c.API).glob('Comprovante_*.txt'):
        a.unlink()


def insomnia():
    with c.Ligada():
        i = Insomnia(c.BUILD, largura=1240, altura=760, nitidez=N)
        try:
            i.entrar_sem_conta()
            i.tema_claro()
            i.novo_pedido()
            i.espere('URL PREVIEW')
            i.esconder_coluna()
            i.tamanho(1000, 600, N)
            i.endereco('localhost:5080/api/materiais/1')
            i.enviar()
            cap.salvar(i.foto(), IMG, 'insomnia_ficha_1', (0, 78, 1000, 330))
            for metodo, e, nome, ate in (('GET', '?esporte=Futsal', 'tela_missao_1', 480), ('DELETE', '/7', 'tela_missao_4', 300), ('GET', '/40', 'tela_missao_5', 300)):
                i.metodo(metodo)
                i.endereco('localhost:5080/api/materiais' + e)
                i.enviar()
                cap.salvar(i.foto(), DOC, nome, (0, 78, 1000, ate))
            i.metodo('PATCH')
            i.endereco('localhost:5080/api/materiais/3')
            i.corpo('JSON', '{\n  "quantidade": 4\n}')
            i.enviar()
            cap.salvar(i.foto(), DOC, 'tela_missao_3', (0, 78, 1000, 330))
        except Exception:
            i.foto(c.BUILD / 'parou_aqui.png')
            raise
        finally:
            i.fechar()


def janela():
    """A janela de verdade do servidor, como abre com Ctrl + F5. Fica de fora a barra com o caminho."""
    pasta = c.BUILD / 'programas' / c.API
    p = subprocess.Popen([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{c.API}.exe')], cwd=pasta, creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2.5)
    try:
        for m, e, corpo, _ in [('GET', f'{c.L}/1', None, 200), *c.pedidos_do_cartao('A')]:
            h = HTTPConnection('localhost', c.PORTA, timeout=5)
            h.request(m, e, None if corpo is None else json.dumps(corpo), {} if corpo is None else {'Content-Type': 'application/json'})
            h.getresponse().read()
        time.sleep(0.5)
        c17.janela(f'{c.API}.exe', DOC / 'janela_do_servidor.png', (2, 54, 440))
    finally:
        p.kill()


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('navegador', 'janela', 'insomnia'):
        globals()[passo]()
