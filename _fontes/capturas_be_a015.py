# -*- coding: utf-8 -*-
"""Telas reais para a Aula 15 de Programação Back-End: o Insomnia sem conta, o navegador com o F12 e a janela do portal. O portal é ligado na
hora, com o código que vai para o aluno; os passos são os do caderno.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a015.py            (feche antes qualquer servidor que esteja na porta 5080)
"""
import subprocess
import sys
import time

from PIL import Image, ImageDraw

import codigo_be_a015 as c
import navegador_f12 as nf
from figuras_a011 import F, LARANJA
from insomnia_sem_conta import Insomnia

ALUNO = c.AULA / 'Atividades' / 'img'
DOC = c.DOC / 'img'
IMG = c.AULA / 'img'
SITE = 'http://localhost:5080'
GABI = '{\n  "nome": "Gabi",\n  "time": "Verde",\n  "posicao": "Gol",\n  "gols": 0\n}'
N = 2          # nitidez das telas do Insomnia


def marcar(im, marcas, escala=N, r=26):
    """marcas: (x, y, número) em pontos da página."""
    d = ImageDraw.Draw(im)
    for x, y, num in marcas:
        a, b = x * escala, y * escala
        d.ellipse((a - r, b - r, a + r, b + r), fill=LARANJA, outline='white', width=3)
        d.text((a, b), str(num), font=F(int(r * 1.4)), fill='white', anchor='mm')
    return im


def salvar(im, pasta, nome, caixa=None, marcas=(), escala=N):
    """caixa em pontos da página. As marcas são postas antes do corte."""
    pasta.mkdir(parents=True, exist_ok=True)
    im = marcar(im.copy(), marcas, escala)
    if caixa:
        im = im.crop(tuple(int(v * escala) for v in caixa))
    im.save(pasta / f'{nome}.png', optimize=True)
    print(nome, im.size, flush=True)


def insomnia():
    with c.Ligado() as srv:
        i = Insomnia(c.BUILD, largura=1000, altura=640, nitidez=N)
        try:
            i.tamanho(1240, 760, N)
            a, b, _, r = i.entrar_sem_conta()
            # as duas telas de entrada, lado a lado
            ca, cb = a.crop((750, 400, 1730, 1120)), b.crop((830, 170, 1650, 1230))
            cb = cb.resize((int(cb.width * 720 / cb.height), 720), Image.LANCZOS)
            junto = Image.new('RGB', (ca.width + 40 + cb.width, 720), 'white')
            junto.paste(ca, (0, 0))
            junto.paste(cb, (ca.width + 40, 0))
            k = 720 / 1060
            salvar(marcar(junto, [(750, 616, 1), (ca.width + 40 + ((r[0] + r[2]) * N - 830) * k - 34, (r[1] * N + r[3] - 170) * k, 2)], 1), ALUNO, 'tela_01_sem_conta')
            i.tema_claro()
            foto, p, q = i.novo_pedido()
            salvar(foto, ALUNO, 'tela_02_criar', (0, 40, 620, 420), [(p[0] - 16, p[1] + 12, 1), (q[0] + 90, q[1] + 8, 2)])
            i.esconder_coluna()
            i.tamanho(1000, 600, N)

            # o primeiro pedido, com as marcas do caderno
            i.endereco('localhost:5080/api/jogadores')
            i.enviar()
            s = i.barra
            cab = next(x for x in i.pg.achar('[role=tab]', 'Headers', None) if x[0] > s[0] + 70)
            cod = i.achar('200 OK')
            salvar(i.foto(), ALUNO, 'tela_03_pedido_e_resposta', (0, 78, 1000, 460),
                   [(28, 102, 1), (250, s[1] + 15, 2), (s[0] + 24, 102, 3), (cod[0] + 24, 102, 4), (900, 300, 5), (cab[0] + 42, cab[1] + 48, 6)])

            # AT03: os erros e o endereço que mudou
            for endereco, nome in (('api/sumula', 'tela_02_sumula_401'), ('api/media?time=Amarelo', 'tela_03_media_500'), ('api/jogadores/99', 'tela_04_ficha_404')):
                i.endereco('localhost:5080/' + endereco)
                i.enviar()
                salvar(i.foto(), DOC, nome, (0, 78, 1000, 330))
            i.endereco('localhost:5080/ranking')
            i.enviar()
            i.aba('Console', True)
            salvar(i.foto(), DOC, 'tela_05_console_301', (0, 78, 1000, 560))
            i.aba('Preview', True)

            # AT04: as etiquetas. Cada uma é desligada antes da próxima
            i.endereco('localhost:5080/api/espelho')
            i.aba('Headers')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_06_espelho_insomnia', (0, 78, 1000, 430))
            i.etiqueta('Accept-Language', 'es')
            t = next(x for x in i.pg.achar('[role=tab]', 'Headers', None) if x[0] < s[0])
            li = i.pg.achar('*', 'Accept-Language', None)[-1]
            s = i.barra
            salvar(i.foto(), ALUNO, 'tela_04_escrever_etiqueta', (0, 78, s[0] + 82, 430),
                   [(t[0] + 72, t[1] - 4, 1), (li[0] + 130, li[1] + 8, 2), (li[0] + 270, li[1] + 8, 3), (s[0] - 8, li[1] + 8, 4)])
            i.ligar_etiqueta('Accept-Language')
            i.etiqueta('Accept-Language', 'en')
            i.endereco('localhost:5080/api/aviso')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_07_aviso_en', (0, 78, 1000, 430))
            i.ligar_etiqueta('Accept-Language')
            i.etiqueta('Accept', 'text/csv')
            i.endereco('localhost:5080/api/jogadores')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_08_planilha', (0, 78, 1000, 470))
            i.ligar_etiqueta('Accept')
            i.etiqueta('Authorization', 'Bearer arbitragem-2027')
            i.endereco('localhost:5080/api/sumula')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_09_sumula_200', (0, 78, 1000, 500))
            i.ligar_etiqueta('Authorization')

            # um corpo: com a etiqueta certa e com a errada
            i.metodo('POST')
            i.corpo('JSON', GABI.replace('  "nome": "Gabi",\n', ''))
            jason = next(x for x in i.pg.achar('button', 'JSON', None))
            salvar(i.lista_de_formatos, ALUNO, 'tela_05_corpo', (0, 78, s[0] + 82, 480), [(112, 156, 1), (jason[0] + 104, jason[1] + 10, 2), (90, 328, 3)])
            i.endereco('localhost:5080/api/jogadores')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_18_sem_nome_400', (0, 78, 1000, 400))
            i.corpo('JSON', GABI)
            i.enviar()
            salvar(i.foto(), DOC, 'tela_01_criar_201', (0, 78, 1000, 400))
            i.corpo('Plain Text')
            i.enviar()
            i.aba('Headers')
            salvar(i.foto(), DOC, 'tela_10_texto_415', (0, 78, 1000, 520))
            srv.p.kill()
            srv.p.wait()
            i.enviar(2.5)
            salvar(i.foto(), DOC, 'tela_11_desligado', (0, 78, 1000, 460))
        finally:
            i.fechar()
        print(srv.tela())


# ---------------------------------------------------------------- o navegador
E, X0, Y0 = 1.25, 7, 100          # escala da tela; onde começa a página dentro da janela


def foto(n, pasta, nome, titulo, marcas=(), corte=None, r=19):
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


def navegador():
    with c.Ligado() as srv:
        n = nf.Navegador(c.BUILD, SITE + '/')
        n.site.cdp('Browser.setDownloadBehavior', behavior='deny')       # nada vai para a pasta Downloads da pessoa
        n.site.cdp('Page.setDownloadBehavior', behavior='deny')
        f = n.f12

        def ir(caminho, pausa=1.5):
            n.site.cdp('Page.navigate', url=SITE + caminho)
            time.sleep(pausa)
        try:
            f.clicar_em('[role=tab]', 'Rede')
            time.sleep(0.8)
            ir('/ranking')
            f.js('document.activeElement && document.activeElement.blur()')
            foto(n, DOC, 'tela_12_ranking_301', 'Campeonato', (), 640)
            ir('/ao-vivo', 7.5)
            foto(n, DOC, 'tela_13_ao_vivo_101', 'Campeonato', (), 520)
            ir('/arquivos')
            aba, linha = f.achar('[role=tab]', 'Rede'), f.achar('td.name-column', 'arquivos')
            f.clicar(linha[0] + 40, linha[1] + linha[3] / 2)
            time.sleep(0.8)
            cab = f.achar('[role=tab]', 'Cabeçalhos')
            tipo = next((x for x in reversed(f.achar('*', '', None)) if x[4].lower() == 'content-type'), (560, 300, 100, 16))
            foto(n, ALUNO, 'tela_06_f12_tipo', 'Campeonato', [(aba[0] - 14, aba[1] + 14, 1), (linha[0] + 130, linha[1] + 8, 2), (cab[0] + 40, cab[1] + 34, 3), (tipo[0] - 16, tipo[1] + 8, 4)], 900)
            print('tipo em', tipo)
            for nome, titulo, pausa in (('escudo-trocado.png', 'escudo', 1.5), ('gol.mp4', 'gol', 4), ('tabela.xlsx', '', 3)):
                if nome == 'tabela.xlsx':
                    ir('/arquivos')
                    titulo = 'Campeonato'
                ir('/arquivos/' + nome, pausa)
                foto(n, DOC, {'e': 'tela_14_escudo_trocado', 'g': 'tela_15_video', 't': 'tela_16_planilha'}[nome[0]], titulo, (), 900)
        finally:
            n.fechar()
        n = nf.Navegador(c.BUILD, SITE + '/', porta=9334, largura=1000, altura=640, f12=False)
        try:
            foto(n, IMG, 'pagina_do_portal', 'Campeonato')
            n.site.cdp('Page.navigate', url=SITE + '/api/espelho')
            time.sleep(1.2)
            foto(n, DOC, 'tela_17_espelho_navegador', 'localhost')
        finally:
            n.fechar()
        print(srv.tela())


def console():
    """A janela de verdade do portal, com um pedido de cada família. Fica de fora a barra com o caminho."""
    pasta = c.BUILD / 'programas' / c.API
    p = subprocess.Popen([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{c.API}.exe')], cwd=pasta, creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2)
    try:
        s = c.Ligado()
        s.ao_vivo(1)
        s.pedir('GET', c.L)
        s.cru('GET', '/ranking')
        s.pedir('GET', '/artilharia')
        s.pedir('GET', f'{c.L}/99')
        s.pedir('GET', '/api/media?time=Amarelo')
        time.sleep(0.5)
        arq = IMG / 'janela_do_portal.png'
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', nf.SCRIPT, '-Titulo', f'{c.API}.exe', '-Arquivo', str(arq)], capture_output=True, text=True, errors='replace')
        im = Image.open(arq).convert('RGB')
        im.crop((2, 54, im.width - 40, 330)).save(arq, optimize=True)
        print(r.stdout.strip()[-20:], Image.open(arq).size)
    finally:
        p.kill()


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('insomnia', 'navegador', 'console'):
        globals()[passo]()
