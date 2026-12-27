# -*- coding: utf-8 -*-
"""Telas reais da Aula 14 de Programação Back-End: o Postman sem conta, a página da artilharia no Edge e a janela da API.
A API é ligada na hora, com o código que vai para o aluno; os gestos são os do caderno.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a014.py [postman] [erros] [navegador] [console]      (feche antes qualquer servidor que esteja na porta 5080)
"""
import subprocess
import sys
import time

from PIL import Image, ImageDraw

import codigo_be_a014 as c
import navegador_f12 as nf
from figuras_a011 import F, LARANJA
from postman_sem_conta import Postman

ALUNO, IMG, DOC = c.AULA / 'Atividades' / 'img', c.AULA / 'img', c.AULA / 'Material_do_Docente' / 'img'
L = 'localhost:5080/api/jogadores'
GABI = '{\n    "nome": "Gabi",\n    "time": "Verde",\n    "posicao": "Gol",\n    "gols": 0\n}'
IARA = '{\n    "nome": "Iara",\n    "time": "Azul",\n    "posicao": "Fixo",\n    "gols": 4\n}'


def guarde(im, pasta, nome, marcas=(), caixa=None, e=2, r=13):
    """marcas: (x, y, número), em pontos da tela; caixa: o pedaço que fica, também em pontos."""
    pasta.mkdir(parents=True, exist_ok=True)
    im = im.copy()
    d = ImageDraw.Draw(im)
    for x, y, n in marcas:
        a, b, k = x * e, y * e, r * e
        d.ellipse((a - k, b - k, a + k, b + k), fill=LARANJA, outline='white', width=3)
        d.text((a, b), str(n), font=F(int(k * 1.4)), fill='white', anchor='mm')
    if caixa:
        im = im.crop(tuple(int(v * e) for v in caixa))
    im.save(pasta / f'{nome}.png', optimize=True)
    print(nome, im.size, flush=True)


def postman():
    with c.Ligada() as api:
        P = Postman(c.BUILD, 1240, 760)
        g = P.pg
        try:
            a, b, r = P.entrar_sem_conta()
            lado = Image.new('RGB', (2 * 830, 2 * 350), 'white')
            meio = r[0] + r[2] / 2
            lado.paste(a.crop((int(2 * (meio - 200)), int(2 * (r[1] - 300)), int(2 * (meio + 200)), int(2 * (r[1] + 50)))), (0, 0))
            lado.paste(b.crop((2 * 800, 2 * 105, 2 * 1200, 2 * 455)), (2 * 430, 0))
            guarde(lado, ALUNO, 'tela_01_sem_conta', ((200 - r[2] / 2 - 22, 308, 1), (430 + 50, 300, 2)))
            P.tema_claro()
            g.clicar_em('[data-testid=aether-banner] button')
            P.endereco(L)
            P.enviar()
            guarde(P.foto(), ALUNO, 'tela_02_primeiro_pedido', ((485, 140, 1), (715, 157, 2), (1090, 138, 3), (905, 476, 4), (680, 620, 5)))
            P.metodo('POST')
            guarde(P.lista_de_metodos, IMG, 'postman_metodos', (), (380, 48, 1192, 455))
            P.metodo('GET')
            P.endereco(L + '/99')
            P.enviar()
            guarde(P.foto(), DOC, 'tela_01_ficha_99', (), (380, 48, 1192, 640))
            P.endereco(L)
            P.aba('params')
            P.parametro('time', 'Azul')
            P.enviar()
            guarde(P.foto(), ALUNO, 'tela_03_params', ((417, 184, 1), (520, 296, 2), (800, 157, 3)), (380, 48, 1192, 370))
            guarde(P.foto(), DOC, 'tela_02_filtro', (), (380, 48, 1192, 740))
            P.metodo('POST')
            P.endereco(L)
            P.corpo_json(GABI)
            guarde(P.lista_de_formatos, DOC, 'tela_03_escolher_json', (), (380, 48, 1192, 420))
            g.js('document.activeElement && document.activeElement.blur()')
            guarde(P.foto(), ALUNO, 'tela_04_corpo', ((485, 140, 1), (673, 184, 2), (738, 260, 3), (905, 236, 4)), (380, 48, 1192, 440))
            P.enviar()
            guarde(P.foto(), DOC, 'tela_04_post', (), (380, 48, 1192, 740))
            P.metodo('PATCH')
            P.endereco(L + '/1')
            P.escrever_corpo('{\n    "gols": 4\n}')
            P.enviar()
            guarde(P.foto(), DOC, 'tela_05_patch', (), (380, 48, 1192, 740))
            P.metodo('PUT')
            P.endereco(L + '/5')
            P.escrever_corpo(IARA)
            P.enviar()
            guarde(P.foto(), DOC, 'tela_06_put', (), (380, 48, 1192, 740))
            P.escrever_corpo('{\n    "nome": "Iara",\n    "gols": 5\n}')
            P.enviar()
            guarde(P.foto(), DOC, 'tela_07_put_pela_metade', (), (380, 48, 1192, 740))
            P.metodo('DELETE')
            P.endereco(L + '/6')
            g.clicar(*P._meio(P._texto('none')))
            P.enviar()
            guarde(P.foto(), DOC, 'tela_08_delete', (), (380, 48, 1192, 640))
            P.enviar()
            guarde(P.foto(), DOC, 'tela_09_delete_de_novo', (), (380, 48, 1192, 640))
            P.metodo('OPTIONS')
            P.endereco(L)
            P.enviar()
            aba = [x for x in g.achar('*', 'Headers', None) if x[1] > 440 and x[2] < 120][-1]
            g.clicar(*P._meio(aba))
            time.sleep(0.8)
            guarde(P.foto(), DOC, 'tela_10_options', ((aba[0] + 35, aba[1] - 18, 1),), (380, 48, 1192, 740))
            guarde(P.foto(), ALUNO, 'tela_05_options_onde', ((aba[0] + 35, aba[1] - 18, 1),), (380, 440, 1192, 496))
        finally:
            P.fechar()
        print(api.tela())


def erros():
    """O que a turma vai errar: o nome e o valor do filtro em linhas trocadas, o corpo que ficou em Text e a API desligada."""
    with c.Ligada() as api:
        P = Postman(c.BUILD, 1240, 760)
        g = P.pg
        try:
            P.entrar_sem_conta()
            P.tema_claro()
            g.clicar_em('[data-testid=aether-banner] button')
            P.endereco(L)
            chave = [x for x in g.achar('*', 'Key', None) if x[4] == 'Key' and x[1] > 180][-1]
            g.clicar(*P._meio(chave))
            g.digitar('time')
            time.sleep(0.4)
            valor = [x for x in g.achar('*', 'Value', None) if x[4] == 'Value' and x[1] > 180][-1]           # já é a linha de baixo?
            g.clicar(valor[0] + valor[2] / 2, valor[1] + valor[3] / 2 + (26 if valor[1] < chave[1] + 10 else 0))
            g.digitar('Azul')
            time.sleep(0.4)
            P.enviar()
            guarde(P.foto(), DOC, 'tela_11_linhas_trocadas', (), (380, 48, 1192, 500))
            P.metodo('POST')
            P.endereco(L, fecha=False)
            guarde(P.foto(), DOC, 'tela_14_sugestao_em_cima', (), (380, 48, 1192, 330))
            g.tecla('Escape', 27)
            P.aba('body')
            g.clicar(*P._meio(P._texto('raw')))
            time.sleep(0.6)
            P.escrever_corpo(GABI)
            P.enviar()
            guarde(P.foto(), DOC, 'tela_12_ficou_em_text', (), (380, 48, 1192, 640))
            api.__exit__(None, None, None)
            P.enviar()
            time.sleep(1)
            guarde(P.foto(), DOC, 'tela_13_api_desligada', (), (380, 48, 1192, 740))
        finally:
            P.fechar()


def navegador():
    """A página da artilharia, antes e depois de um dia de pedidos."""
    with c.Ligada() as api:
        n = nf.Navegador(c.BUILD, 'http://localhost:5080/', largura=1000, altura=830, f12=False)
        try:
            for nome in ('artilharia_antes', 'artilharia_depois'):
                arq = IMG / f'{nome}.png'
                IMG.mkdir(parents=True, exist_ok=True)
                im = n.foto(arq, 'Campeonato')
                im.crop((8, 100, im.width - 8, 790)).save(arq, optimize=True)
                print(nome, im.size)
                for _, metodo, endereco, tipo, corpo in c.ler_http(c.PRONTO):
                    api.pedir(metodo, endereco.replace('http://localhost:5080', ''), corpo, tipo or 'application/json')
                n.site.cdp('Page.reload')
                time.sleep(1.5)
        finally:
            n.fechar()


def console():
    """A janela de verdade da API, no Terminal do Windows, depois dos pedidos da AT05. Fica de fora a barra com o caminho."""
    p = subprocess.Popen([str(c.BUILD / 'programas' / c.API / 'bin' / 'Debug' / 'net10.0' / f'{c.API}.exe')], cwd=c.BUILD / 'programas' / c.API,
                         creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2)
    try:
        for _, metodo, endereco, tipo, corpo in c.ler_http(c.PRONTO):
            c.Ligada.pedir(None, metodo, endereco.replace('http://localhost:5080', ''), corpo, tipo or 'application/json')
        time.sleep(0.6)
        arq = IMG / 'janela_da_api.png'
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', nf.SCRIPT, '-Titulo', f'{c.API}.exe', '-Arquivo', str(arq)], capture_output=True, text=True, errors='replace')
        im = Image.open(arq).convert('RGB')
        im.crop((2, 54, min(im.width - 2, 1130), 390)).save(arq, optimize=True)
        print(r.stdout.strip()[-20:], im.size)
    finally:
        p.kill()


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('postman', 'erros', 'navegador', 'console'):
        globals()[passo]()
