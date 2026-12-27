# -*- coding: utf-8 -*-
"""Telas reais para a Aula 16 de Programação Back-End: o Insomnia sem conta, a página da API antiga e a janela do servidor. O servidor é
ligado na hora, com o código que vai para o aluno; os passos são os do caderno.

As telas com a resposta de uma pergunta ficam só no material do docente.

Uso: python capturas_be_a016.py [insomnia] [navegador] [console]      (feche antes qualquer servidor que esteja na porta 5080)
"""
import subprocess
import sys
import time

from PIL import Image

import capturas_be_a015 as cap
import codigo_be_a016 as c
import navegador_f12 as nf
from insomnia_sem_conta import Insomnia

ALUNO, DOC, IMG = c.AULA / 'Atividades' / 'img', c.DOC / 'img', c.AULA / 'img'
SITE, N = 'http://localhost:5080', 2
salvar = cap.salvar


def insomnia():
    with c.Ligado() as srv:
        i = Insomnia(c.BUILD, largura=1240, altura=760, nitidez=N)
        try:
            i.entrar_sem_conta()
            i.tema_claro()
            i.novo_pedido()
            i.espere('URL PREVIEW')
            i.esconder_coluna()
            i.tamanho(1000, 600, N)
            s = i.barra

            # AT03: um item da antiga e o mesmo na nova
            i.endereco('localhost:5080/antiga/time?numero=1')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_01_antiga', (0, 78, 1000, 400))
            i.endereco('localhost:5080/api/times/1')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_02_nova', (0, 78, 1000, 400))
            for endereco, nome in (('antiga/time?numero=99', 'tela_03_antiga_99'), ('api/times/99', 'tela_04_nova_99'), ('api/time/1', 'tela_05_singular_404'), ('api/times?numero=1', 'tela_06_filtro_400')):
                i.endereco('localhost:5080/' + endereco)
                i.enviar()
                salvar(i.foto(), DOC, nome, (0, 78, 1000, 330))

            # AT04: o mesmo endereço, com a etiqueta Accept
            i.endereco('localhost:5080/api/times/1')
            i.aba('Headers')
            i.etiqueta('Accept', 'application/xml')
            i.enviar()
            li = i.pg.achar('*', 'application/xml', None)[-1]
            salvar(i.foto(), DOC, 'tela_07_time_em_xml', (0, 78, 1000, 520))
            t = next(x for x in i.pg.achar('[role=tab]', 'Headers', None) if x[0] < s[0])
            im = i.foto()
            # a versão do aluno cobre o corpo da resposta: quem copia os dois formatos é a dupla
            from PIL import ImageDraw, ImageFilter
            caixa = (int((s[0] + 90) * N), 175 * N, 1000 * N, 520 * N)
            im.paste(im.crop(caixa).filter(ImageFilter.GaussianBlur(16)), caixa[:2])
            salvar(im, ALUNO, 'tela_01_pedir_xml', (0, 78, 1000, 400), [(t[0] + 72, t[1] - 4, 1), (li[0] - 26, li[1] + 8, 2), (s[0] + 24, 102, 3), (718, 136, 4)])
            i.endereco('localhost:5080/api/jogadores')
            i.enviar()
            salvar(i.foto(), DOC, 'tela_08_fichas_em_xml', (0, 78, 1000, 520))
            i.ligar_etiqueta('Accept')

            # AT05: um corpo em XML. Primeiro com o erro, depois consertado
            i.metodo('POST')
            i.corpo('XML', c.FICHAS[1].rstrip())
            salvar(i.lista_de_formatos, ALUNO, 'tela_02_corpo_xml', (0, 78, s[0] + 82, 480), [(112, 156, 1), (74, 351, 2)])
            i.enviar()
            salvar(i.foto(), DOC, 'tela_09_ficha_1_erro', (0, 78, 1000, 430))
            i.corpo('XML', c.FICHAS_CERTAS[1].rstrip())
            i.enviar()
            salvar(i.foto(), DOC, 'tela_10_ficha_1_certa', (0, 78, 1000, 430))
            i.corpo('XML', c.FICHAS_CERTAS[4].rstrip())
            i.enviar()
            salvar(i.foto(), DOC, 'tela_11_ficha_4_certa', (0, 78, 1000, 560))

            # AT07: a carta
            i.endereco('localhost:5080/servico')
            i.corpo('XML', c.CARTA.rstrip())
            i.enviar()
            salvar(i.foto(), DOC, 'tela_12_carta', (0, 78, 1000, 560))
            i.corpo('XML', c.CARTA.replace('>1<', '>99<').rstrip())
            i.enviar()
            salvar(i.foto(), DOC, 'tela_13_carta_500', (0, 78, 1000, 480))
        except Exception:
            i.foto(c.BUILD / 'parou_aqui.png')
            raise
        finally:
            i.fechar()
        print(srv.tela())


def navegador():
    with c.Ligado() as srv:
        n = nf.Navegador(c.BUILD, SITE + '/', porta=9334, largura=1000, altura=740, f12=False)
        try:
            cap.foto(n, IMG, 'pagina_da_api_antiga', 'API antiga')
            n.site.cdp('Page.navigate', url=SITE + '/antiga/apagarJogador?numero=4')
            time.sleep(1.2)
            cap.foto(n, DOC, 'tela_14_clique_apagou', 'localhost', (), 330)
            n.site.cdp('Page.navigate', url=SITE + '/api/times/1')
            time.sleep(1.2)
            cap.foto(n, IMG, 'json_no_navegador', 'localhost', (), 420)
        finally:
            n.fechar()
        print(srv.tela())


def console():
    """A janela de verdade: os mesmos três pedidos, nas duas portas. Fica de fora a barra com o caminho."""
    pasta = c.BUILD / 'programas' / c.API
    p = subprocess.Popen([str(pasta / 'bin' / 'Debug' / 'net10.0' / f'{c.API}.exe')], cwd=pasta, creationflags=subprocess.CREATE_NEW_CONSOLE)
    time.sleep(2)
    try:
        s = c.Ligado()
        for m, e, etq in (('GET', '/antiga/listarTimes', {}), ('GET', '/api/times', {}), ('GET', '/api/times/1', {'Accept': 'application/xml'}), ('GET', '/antiga/apagarJogador?numero=4', {}), ('DELETE', '/api/jogadores/5', {})):
            s.cru(m, e, **etq)
        time.sleep(0.5)
        arq = IMG / 'janela_do_servidor.png'
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', nf.SCRIPT, '-Titulo', f'{c.API}.exe', '-Arquivo', str(arq)], capture_output=True, text=True, errors='replace')
        im = Image.open(arq).convert('RGB')
        im.crop((2, 54, im.width - 40, 310)).save(arq, optimize=True)
        print(r.stdout.strip()[-20:], Image.open(arq).size)
    finally:
        p.kill()


if __name__ == '__main__':
    for passo in sys.argv[1:] or ('insomnia', 'navegador', 'console'):
        globals()[passo]()
