# -*- coding: utf-8 -*-
"""Telas reais para a Aula 19 de Programação Back-End: o Visual Studio criando o projeto de API (28/12/2026), a janela do servidor e o
navegador (Edge) com as respostas. Os programas são os testados por codigo_be_a019.py.

As telas com a resposta de uma tarefa ficam só no material do docente.

Uso: python capturas_be_a019.py [visualstudio] [servidor] [navegador]      (feche antes o que estiver na porta 5080)
O Visual Studio não é aberto por este programa: ele só recorta e marca as capturas guardadas em build/be_a019 (vs_*.png).
"""
import os
import subprocess
import sys
import time
from http.client import HTTPConnection

import capturas_be_a015 as cap
import capturas_be_a017 as cap17
import codigo_be_a019 as c
import navegador_f12 as nf

cap17.c = c
DOC, IMG = c.DOC / 'img', c.AULA / 'img'
SITE = f'http://localhost:{c.PORTA}'
UNIDADE = 'K:'                                      # subst K: build/be_a019/vs, para a janela mostrar K:\BE\Aula19


def visualstudio():
    e = 1926 / 1512                                 # as posições foram lidas numa tela de 1512 pontos
    q = lambda x, y, w, h, n: (int(x * e) - 5, int(y * e) - 5, int((x + w) * e) + 5, int((y + h) * e) + 5, n)
    cap17.recorte('vs_modelo.png', IMG / 'vs_criar_modelo.png', (440, 20, 1926, 1032), [q(388, 28, 350, 25, 1), q(389, 455, 963, 82, 2), q(1378, 770, 118, 24, 3)])
    cap17.recorte('vs_nome.png', IMG / 'vs_criar_nome.png', (0, 20, 860, 470), [q(16, 140, 542, 24, 1), q(574, 199, 35, 24, 2), q(16, 298, 290, 17, 3)], [(26, 258, 480, 280), (10, 432, 860, 466)])
    cap17.recorte('vs_extra.png', IMG / 'vs_criar_opcoes.png', (0, 20, 860, 730), [q(16, 232, 162, 16, 1), q(16, 400, 200, 16, 2), q(16, 451, 118, 16, 3)])


def servidor():
    """A janela de verdade do servidor, como abre com Ctrl + F5. Fica de fora a barra com o caminho."""
    subprocess.run(['subst', UNIDADE, str(c.BUILD / 'vs')])
    pasta = c.BUILD / 'programas' / 'at04' / c.CAMP
    amb = {**os.environ, 'ASPNETCORE_URLS': SITE, 'ASPNETCORE_ENVIRONMENT': 'Development', 'ASPNETCORE_CONTENTROOT': f'{UNIDADE}\\BE\\Aula19\\{c.CAMP}'}
    p = subprocess.Popen([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{c.CAMP}.exe')], cwd=pasta, env=amb, creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2.5)
    try:
        h = HTTPConnection('localhost', c.PORTA, timeout=5)
        h.request('GET', '/api/times')
        h.getresponse().read()
        time.sleep(0.5)
        cap17.janela(f'{c.CAMP}.exe', IMG / 'janela_do_servidor.png', (2, 54, 270))
    finally:
        p.kill()
        subprocess.run(['subst', UNIDADE, '/D'])


def navegador():
    def ver(chave, telas):
        with c.Ligado(chave, c.PROJETOS[chave][0]):
            n = nf.Navegador(c.BUILD, SITE + '/', porta=9335, largura=900, altura=740, f12=False)
            try:
                for caminho, pasta, nome, corte in telas:
                    n.site.cdp('Page.navigate', url=SITE + caminho)
                    time.sleep(1.5)
                    cap.foto(n, pasta, nome, '' if corte != 740 else 'localhost', (), corte)
            finally:
                n.fechar()
    ver('modelo', [('/weatherforecast', IMG, 'nav_previsao', 420)])
    ver('at04', [('/api/times', IMG, 'nav_times', 250), ('/api/times/lider', DOC, 'nav_lider', 210)])
    ver('at05', [('/api/equipamentos', DOC, 'nav_equipamentos', 300)])
    ver('at06', [('/api/partidas', DOC, 'nav_partidas', 300)])
    ver('exemplo', [('/api/jogos', IMG, 'nav_jogos', 300)])


if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    DOC.mkdir(parents=True, exist_ok=True)
    for passo in sys.argv[1:] or ('visualstudio', 'servidor', 'navegador'):
        globals()[passo]()
