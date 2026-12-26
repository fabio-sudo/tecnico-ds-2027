# -*- coding: utf-8 -*-
"""Telas reais do navegador para a Aula 13 de Programação Back-End: as ferramentas do desenvolvedor (F12) no site do campeonato e a
oficina no navegador. Os dois servidores são ligados na hora, com o código que vai para o aluno; os cliques são os do caderno.

As telas com a resposta de uma pergunta (quantos pedidos, o que aparece com o servidor desligado) ficam só no material do docente.

Uso: python capturas_be_a013.py            (feche antes qualquer servidor que esteja nas portas 5080 e 5090)
"""
import subprocess
import sys
import time

from PIL import Image, ImageDraw

import codigo_be_a013 as c
import navegador_f12 as nf
from figuras_a011 import F, LARANJA

ALUNO = c.AULA / 'Atividades' / 'img'
IMG = c.AULA / 'img'
DOC = c.DOC / 'img'
E, X0, Y0 = 1.25, 7, 100          # escala da tela; onde começa a página dentro da janela
SITE, OFICINA = 'http://localhost:5080', 'http://localhost:5090'


def foto(n, pasta, nome, titulo, marcas=(), corte=None, r=19):
    """marcas: (x, y, número) em pontos da página; corte: até que altura, em pixels da janela."""
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / f'{nome}.png'
    im = n.foto(arq, titulo)
    d = ImageDraw.Draw(im)
    d.rectangle((im.width - 180, 54, im.width - 128, 96), fill=im.getpixel((im.width - 190, 60)))   # o lugar da foto da conta
    for x, y, num in marcas:
        a, b = X0 + x * E, Y0 + y * E
        d.ellipse((a - r, b - r, a + r, b + r), fill=LARANJA, outline='white', width=2)
        d.text((a, b), str(num), font=F(int(r * 1.4)), fill='white', anchor='mm')
    im.crop((0, 0, im.width, corte or im.height)).save(arq, optimize=True)
    print(nome, im.size, flush=True)


def meio(r):
    return r[0] + r[2] / 2, r[1] + r[3] / 2


def ir(n, endereco):
    n.site.cdp('Page.navigate', url=endereco)
    time.sleep(1.4)


def rede():
    with c.Ligado(c.SITE) as srv:
        n = nf.Navegador(c.BUILD, SITE + '/api/jogos')
        f = n.f12
        try:
            f.clicar_em('[role=tab]', 'Rede')
            time.sleep(0.8)
            n.site.cdp('Page.reload')
            time.sleep(1.4)
            f.js('document.activeElement && document.activeElement.blur()')
            aba, linha = f.achar('[role=tab]', 'Rede'), f.achar('td.name-column', 'jogos')
            foto(n, ALUNO, 'tela_01_rede', 'localhost', [(aba[0] - 14, aba[1] + 14, 1), (linha[0] + 130, meio(linha)[1], 2)], 520)
            f.clicar(linha[0] + 40, meio(linha)[1])
            time.sleep(0.8)
            foto(n, ALUNO, 'tela_02_cabecalhos', 'localhost', [(1190, 265, 3), (1190, 285, 4), (1190, 305, 5)], 520, 13)
            ir(n, SITE + '/')
            foto(n, DOC, 'tela_03_seis_pedidos', 'Campeonato', (), 640)
            f.clicar_em('td.name-column', 'localhost')
            f.clicar_em('[role=tab]', 'Resposta')
            time.sleep(1)
            foto(n, DOC, 'tela_04_resposta', 'Campeonato')
            f.clicar_em('[role=tab]', 'Cabeçalhos')
            ir(n, SITE + '/ranking')
            foto(n, DOC, 'tela_05_nao_existe', 'Não temos essa página', (), 640)
        finally:
            n.fechar()
        print(srv.tela())


def elementos():
    """O placar, no Elementos: primeiro o botão que aponta, depois o número na página. No fim, o servidor é desligado."""
    with c.Ligado(c.SITE) as srv:
        n = nf.Navegador(c.BUILD, SITE + '/')
        f = n.f12
        try:
            f.clicar(f.achar('[role=tab]', 'Bem-vindo')[0] - 55, 16)
            alvo = n.site.js('(() => { const r = document.querySelector(".jogo b").getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })()')
            n.site.clicar(*meio(alvo))
            time.sleep(1.2)
            sel = f.achar('li.selected', '')
            foto(n, ALUNO, 'tela_03_elementos', 'Campeonato', [(alvo[0] + alvo[2] / 2, alvo[1] - 14, 1), (sel[0] + 150, meio(sel)[1], 2)] if sel else (), 640)
            print('selecionado:', sel)
            num = f.achar('li.selected .webkit-html-text-node') or f.achar('li.selected span', '2')
            f.clicar(*meio(num), vezes=2)
            f.digitar('9')
            f.tecla('Enter', 13, '\r')
            time.sleep(0.8)
            foto(n, DOC, 'tela_06_nove_a_um', 'Campeonato', (), 640)
            print('na página:', n.site.js('document.querySelector(".jogo").innerText'))
            f.clicar_em('[role=tab]', 'Rede')
            srv.p.kill()
            srv.p.wait()
            n.site.cdp('Page.reload')
            time.sleep(5)
            foto(n, DOC, 'tela_07_desligado', 'localhost', (), 640)
        finally:
            n.fechar()
        print(srv.tela())


def oficina():
    with c.Ligado(c.OFICINA) as srv:
        n = nf.Navegador(c.BUILD, OFICINA + '/', porta=9334, largura=1100, altura=860, f12=False)
        try:
            foto(n, IMG, 'oficina_no_navegador', 'Oficina')
            ir(n, OFICINA + '/ordens/111')
            foto(n, IMG, 'oficina_ordem_111', 'Oficina', (), 560)
        finally:
            n.fechar()
        print(srv.tela())


def console():
    """A janela de verdade do servidor, no Terminal do Windows, com os pedidos que a página fez. Fica de fora a barra com o caminho."""
    p = subprocess.Popen([str(c.BUILD / 'programas' / c.SITE / 'bin' / 'Debug' / 'net10.0' / f'{c.SITE}.exe')], cwd=c.BUILD / 'programas' / c.SITE,
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2)
    n = nf.Navegador(c.BUILD, SITE + '/', porta=9336, f12=False)
    try:
        time.sleep(1)
        arq = IMG / 'janela_do_servidor.png'
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', nf.SCRIPT, '-Titulo', f'{c.SITE}.exe', '-Arquivo', str(arq)], capture_output=True, text=True, errors='replace')
        im = Image.open(arq).convert('RGB')
        im.crop((2, 54, 720, 330)).save(arq, optimize=True)
        print(r.stdout.strip()[-20:], Image.open(arq).size)
    finally:
        n.fechar()
        p.kill()


def desligado():
    """A página de erro que o próprio navegador escreve quando ninguém responde."""
    n = nf.Navegador(c.BUILD, SITE + '/', porta=9335, largura=1100, altura=760, f12=False)
    try:
        time.sleep(3)
        foto(n, DOC, 'tela_08_pagina_do_navegador', 'localhost')
    finally:
        n.fechar()


def recortes():
    """Pedaços das telas, maiores, para os slides e para o caderno."""
    for de, caixa, para in ((DOC / 'tela_03_seis_pedidos.png', None, IMG / 'tela_seis_pedidos.png'), (DOC / 'tela_03_seis_pedidos.png', (4, 102, 768, 640), IMG / 'pagina_do_campeonato.png'),
                            (DOC / 'tela_03_seis_pedidos.png', (772, 50, 1700, 560), DOC / 'tela_09_seis_de_perto.png'), (ALUNO / 'tela_02_cabecalhos.png', (772, 50, 1700, 520), DOC / 'tela_10_cabecalhos_de_perto.png'),
                            (IMG / 'oficina_no_navegador.png', (0, 0, 1375, 645), ALUNO / 'tela_04_oficina.png')):
        im = Image.open(de).convert('RGB')
        (im.crop(caixa) if caixa else im).save(para, optimize=True)
        print(para.name)


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('rede', 'elementos', 'oficina', 'desligado', 'console', 'recortes'):
        globals()[passo]()
