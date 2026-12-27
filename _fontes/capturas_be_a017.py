# -*- coding: utf-8 -*-
"""Telas reais para a Aula 17 de Programação Back-End: o Visual Studio criando o projeto (27/12/2026), o Terminal instalando o pacote, a
janela do servidor, o navegador (Edge) e o Insomnia sem conta. Os programas são os testados por codigo_be_a017.py.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a017.py [visualstudio] [terminal] [navegador] [insomnia]      (feche antes o que estiver na porta 5080)
O Visual Studio não é aberto por este programa: ele só recorta e marca as capturas guardadas em build/be_a017 (vs_*.png).
"""
import os
import subprocess
import sys
import time
from http.client import HTTPConnection

from PIL import Image

import capturas_be_a015 as cap
import codigo_be_a017 as c
import navegador_f12 as nf
from insomnia_sem_conta import Insomnia
from telas_a007 import marcar

ALUNO, DOC, IMG = c.AULA / 'Atividades' / 'img', c.DOC / 'img', c.AULA / 'img'
SITE, N = 'http://localhost:5080', 2
UNIDADE = 'K:'                                      # subst K: build/be_a017/vs, para a tela mostrar K:\BE\Aula17


def recorte(origem, destino, caixa, marcas=(), apagar=()):
    im = Image.open(c.BUILD / origem).convert('RGB')
    for x0, y0, x1, y1 in apagar:                   # caminhos do computador da captura
        im.paste(im.getpixel((x1 + 3, (y0 + y1) // 2)), (x0, y0, x1, y1))
    marcar(im, marcas)
    destino.parent.mkdir(parents=True, exist_ok=True)
    im.crop(caixa).save(destino, optimize=True)
    print(destino.name, im.crop(caixa).size, flush=True)


def visualstudio():
    e = 1926 / 1512                                 # as posições foram lidas numa tela de 1512 pontos
    q = lambda x, y, w, h, n: (int(x * e) - 5, int(y * e) - 5, int((x + w) * e) + 5, int((y + h) * e) + 5, n)
    recorte('vs_modelo.png', IMG / 'vs_criar_modelo.png', (440, 20, 1926, 1032), [q(388, 28, 350, 25, 1), q(389, 502, 962, 80, 2), q(1378, 770, 118, 24, 3)])
    recorte('vs_nome.png', IMG / 'vs_criar_nome.png', (0, 20, 860, 470), [q(16, 140, 542, 24, 1), q(574, 199, 35, 24, 2), q(16, 298, 290, 17, 3)], [(26, 258, 480, 280), (10, 432, 860, 466)])
    recorte('vs_extra_sem_https.png', IMG / 'vs_criar_sem_https.png', (0, 20, 860, 470), [q(16, 140, 542, 24, 1), q(16, 173, 160, 16, 2)])
    recorte('vs_program.png', IMG / 'vs_quatro_linhas.png', (44, 118, 860, 300))
    recorte('vs_segunda_vez.png', IMG / 'vs_botao_executar.png', (420, 36, 930, 80), [(760, 42, 790, 72, 1)])
    recorte('vs_csproj.png', IMG / 'vs_pacote_no_csproj.png', (44, 118, 900, 420))
    recorte('console_vs.png', IMG / 'janela_do_servidor.png', (2, 54, 1160, 440), [(76, 266, 556, 294, 1)])


def janela(titulo, destino, caixa=None):
    r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', nf.SCRIPT, '-Titulo', titulo, '-Arquivo', str(destino)], capture_output=True, text=True, errors='replace')
    assert r.returncode == 0, r.stderr[-300:]
    im = Image.open(destino).convert('RGB')
    if caixa:
        im = im.crop((caixa[0], caixa[1], im.width - 14, caixa[2]))
    im.save(destino, optimize=True)
    print(destino.name, im.size, flush=True)


def servidor_na_tela(chave, destino, pedidos, ate):
    """A janela de verdade do servidor, como abre com Ctrl + F5. Fica de fora a barra com o caminho."""
    nome = c.PROJETOS[chave][0]
    pasta = c.BUILD / 'programas' / chave / nome
    amb = {**os.environ, 'ASPNETCORE_URLS': SITE, 'ASPNETCORE_ENVIRONMENT': 'Development', 'ASPNETCORE_CONTENTROOT': f'{UNIDADE}\\BE\\Aula17\\{c.PROJETO}'}
    p = subprocess.Popen([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{nome}.exe')], cwd=pasta, env=amb, creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2.5)
    try:
        for e in pedidos:
            h = HTTPConnection('localhost', c.PORTA, timeout=5)
            h.request('GET', e)
            h.getresponse().read()
        time.sleep(0.5)
        janela(f'{nome}.exe', destino, (2, 54, ate))
    finally:
        p.kill()


PASSOS = {'terminal_ambiente': (['dotnet --version'], 3, 130), 'terminal_instalar': ([f'dotnet add package {c.PACOTE} --version {c.VERSAO}'], 9, 486), 'terminal_lista': (['dotnet list package --include-transitive'], 8, 330)}


def terminal():
    """O Terminal de verdade. Um script mostra cada comando antes de rodar; as respostas são as do .NET."""
    servidor_na_tela('quem_chama', DOC / 'quem_chama.png', ['/placar', '/placar'], 318)
    projeto = f'{UNIDADE}\\BE\\Aula17\\{c.PROJETO}'
    c.rodar('dotnet', 'remove', 'package', c.PACOTE, pasta=projeto)
    for nome, (comandos, espera, ate) in PASSOS.items():
        ps = c.BUILD / f'{nome}.ps1'
        ps.write_text('$Host.UI.RawUI.WindowTitle = "TelaDaAula17"\nClear-Host\n' + ''.join(f'Write-Host "PS {projeto}> {x}"\n{x}\n' for x in comandos) + 'Start-Sleep 60\n', encoding='utf-8-sig')
        p = subprocess.Popen(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(ps)], cwd=projeto, creationflags=subprocess.CREATE_NEW_CONSOLE)
        time.sleep(espera)
        try:
            janela('TelaDaAula17', IMG / f'{nome}.png', (2, 54, ate))
        finally:
            p.kill()


def navegador():
    def ver(chave, telas):
        with c.Ligado(chave, c.PROJETOS[chave][0]):
            n = nf.Navegador(c.BUILD, SITE + '/', porta=9335, largura=900, altura=740, f12=False)
            try:
                for caminho, pasta, nome, corte in telas:
                    n.site.cdp('Page.navigate', url=SITE + caminho)
                    time.sleep(1.5)
                    cap.foto(n, pasta, nome, '' if 'time' in caminho else 'localhost', (), corte)
            finally:
                n.fechar()
    ver('modelo', [('/', IMG, 'nav_hello', 210)])
    ver('at04', [('/placar', IMG, 'nav_placar', 210), ('/jogadores', DOC, 'nav_jogadores', 250)])
    ver('antes', [('/ultimo-jogo', IMG, 'nav_sem_pacote', 210)])
    ver('at05', [('/ultimo-jogo', DOC, 'nav_com_pacote', 210), ('/narrador', DOC, 'nav_narrador', 210)])
    ver('at06', [('/pistas', IMG, 'nav_pistas', 250), ('/ultima-corrida', IMG, 'nav_ultima_corrida', 210)])      # o exemplo do Material Teórico
    ver('at07', [('/time.html', DOC, 'nav_time_html', 800)])


def insomnia():
    with c.Ligado('at04', c.PROJETO):
        i = Insomnia(c.BUILD, largura=1240, altura=760, nitidez=N)
        try:
            i.entrar_sem_conta()
            i.tema_claro()
            i.novo_pedido()
            i.espere('URL PREVIEW')
            i.esconder_coluna()
            i.tamanho(1000, 600, N)
            for metodo, e, nome, ate in (('GET', '/xyz', 'tela_01_nao_existe', 300), ('GET', '/jogadores', 'tela_02_lista_em_json', 480), ('POST', '/placar', 'tela_03_metodo_errado', 300)):
                i.metodo(metodo)
                i.endereco('localhost:5080' + e)
                i.enviar()
                cap.salvar(i.foto(), DOC, nome, (0, 78, 1000, ate))
        except Exception:
            i.foto(c.BUILD / 'parou_aqui.png')
            raise
        finally:
            i.fechar()


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('visualstudio', 'terminal', 'navegador', 'insomnia'):
        globals()[passo]()
