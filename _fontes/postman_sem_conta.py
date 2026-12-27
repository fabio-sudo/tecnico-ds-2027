# -*- coding: utf-8 -*-
"""Abre o Postman instalado com um perfil temporário e vazio (sem conta, como o aluno), fora da área visível, e deixa fazer os mesmos
passos da aula. As fotos são da janela inteira, no tema claro.

O perfil fica em build/ e não tem conta nem dados de ninguém: o Postman que a pessoa usa no computador não é aberto nem mudado.
Usado por capturas_be_a014.py (e pelas próximas aulas da SA3).
"""
import base64
import io
import json
import os
import shutil
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen

from PIL import Image

from navegador_f12 import Alvo

APP = max((Path(os.environ['LOCALAPPDATA']) / 'Postman').glob('app-*'), key=lambda p: [int(n) for n in p.name[4:].split('.')])


class Postman:
    def __init__(self, build, largura=1240, altura=760, nitidez=2, reaproveitar=False):
        self.perfil = Path(build) / 'perfil_postman'
        if reaproveitar:                                    # só para ensaiar: usa o Postman de teste que já está aberto
            self.p, self.pg = None, self._pagina()
            self.tamanho(largura, altura, nitidez)
            return
        shutil.rmtree(self.perfil, ignore_errors=True)
        self.perfil.mkdir(parents=True)
        self.p = subprocess.Popen([str(APP / 'Postman.exe'), f'--user-data-dir={self.perfil.resolve()}', '--disable-backgrounding-occluded-windows',
                                   '--disable-features=CalculateNativeWinOcclusion'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.pg = self._pagina()
        self.tamanho(largura, altura, nitidez)

    def tamanho(self, largura, altura, nitidez=2):
        self.pg.cdp('Emulation.setDeviceMetricsOverride', width=largura, height=altura, deviceScaleFactor=nitidez, mobile=False)
        time.sleep(0.6)

    def _pagina(self):
        for _ in range(90):
            time.sleep(0.5)
            try:
                porta = (self.perfil / 'DevToolsActivePort').read_text().split()[0]
                lista = json.loads(urlopen(f'http://127.0.0.1:{porta}/json/list', timeout=3).read())
                a = next((t for t in lista if t['type'] == 'page' and 'scratchpad.html' in t['url']), None)
                if a:
                    return Alvo(a['webSocketDebuggerUrl'])
            except (OSError, IndexError):
                pass
        raise RuntimeError('o Postman não abriu')

    def espere(self, texto, segundos=20):
        """Espera um texto aparecer na tela."""
        for _ in range(segundos * 5):
            if texto in (self.pg.js('document.body.innerText') or ''):
                return
            time.sleep(0.2)
        raise RuntimeError(f'não apareceu: {texto}')

    # ------------------------------------------------------------ os gestos do aluno
    def entrar_sem_conta(self, fotos=None):
        self.espere('Continue without an account', 60)
        time.sleep(1)
        a = self.foto()
        r = self.pg.achar('*', 'Continue without an account', None)[-1]
        self.pg.clicar(r[0] + r[2] / 2, r[1] + r[3] / 2)
        self.espere('Open Lightweight API Client')
        time.sleep(1)
        b = self.foto()
        self.pg.clicar_em('button', 'Open Lightweight')
        self.espere('Untitled Request')
        time.sleep(1.5)
        return a, b, r

    def tema_claro(self):
        g = self.pg
        g.clicar(*self._meio([x for x in g.achar('[data-testid=aether-icon]', '', None) if x[1] < 30 and x[0] > 700][-1]))
        g.clicar(*self._meio([x for x in g.achar('*', 'Settings', None) if x[4] == 'Settings' and x[1] < 90][-1]))
        time.sleep(1)
        g.clicar(*self._meio(self._texto('Themes')))
        g.clicar(*self._meio(self._texto('Light')))
        time.sleep(1)
        g.tecla('Escape', 27)
        time.sleep(0.8)

    def _texto(self, texto, n=0):
        """O elemento que tem exatamente este texto, do mais de dentro para fora."""
        for _ in range(25):
            r = [x for x in self.pg.achar('*', texto, None) if x[4] == texto]
            if r:
                break
            time.sleep(0.2)
        assert r, texto
        return r[-1] if n == 0 else r[n]

    @staticmethod
    def _meio(r):
        return r[0] + r[2] / 2, r[1] + r[3] / 2

    def esconder_historico(self):
        """O primeiro botão do rodapé esconde a coluna da esquerda."""
        r = max((x for x in self.pg.achar('[data-testid=aether-icon]', '', None) if x[0] < 40), key=lambda x: x[1])
        self.pg.clicar(*self._meio(r))
        time.sleep(0.8)

    def metodo(self, nome):
        g = self.pg
        r = next(x for x in g.achar('input', '', None) if x[1] > 100 and x[2] < 120)
        g.clicar(*self._meio(r))
        time.sleep(0.6)
        self.lista_de_metodos = self.foto()
        g.clicar(*self._meio([x for x in g.achar('*', nome, None) if x[4] == nome and x[1] > r[1] + 20 and abs(x[0] - r[0]) < 60][-1]))

    def endereco(self, texto, fecha=True):
        """Escreve o endereço. O Postman mostra sugestões do histórico em cima das abas: Esc fecha."""
        g = self.pg
        r = g.achar('[data-testid=http-request-url-bar]')
        g.clicar(r[0] + 40, r[1] + r[3] / 2)
        g.tecla('a', 65, mod=2)
        g.tecla('Backspace', 8)
        g.digitar(texto)
        if fecha:
            g.tecla('Escape', 27)
        time.sleep(0.4)

    def aba(self, nome):
        self.pg.clicar_em(f'[data-testid=request-editor-tab--{nome}]')
        time.sleep(0.6)

    def parametro(self, chave, valor):
        """Preenche a linha vazia da tabela Params: o nome e, na mesma linha, o valor."""
        g = self.pg
        chaves = [x for x in g.achar('*', 'Key', None) if x[4] == 'Key' and x[1] > 180]       # o convite cinza da linha vazia é o último
        valores = [x for x in g.achar('*', 'Value', None) if x[4] == 'Value' and x[1] > 180]
        for r, texto in ((chaves[-1], chave), (valores[-1], valor)):
            g.clicar(*self._meio(r))
            g.digitar(texto)
        time.sleep(0.4)

    def corpo_json(self, texto):
        """Body, raw e JSON; depois, o texto no lugar do que estava."""
        g = self.pg
        self.aba('body')
        g.clicar(*self._meio(self._texto('raw')))
        time.sleep(0.6)
        lista = [x for x in g.achar('*', 'Text', None) if x[4] == 'Text' and x[1] < 330]
        if lista:
            g.clicar(*self._meio(lista[-1]))
            time.sleep(0.5)
            self.lista_de_formatos = self.foto()
            g.clicar(*self._meio([x for x in g.achar('*', 'JSON', None) if x[4] == 'JSON' and x[1] < 420][-1]))
            time.sleep(0.5)
        self.escrever_corpo(texto)

    def escrever_corpo(self, texto):
        g = self.pg
        r = next(x for x in g.achar('.monaco-editor', '', None) if x[3] > 60)
        g.clicar(r[0] + r[2] / 2, r[1] + 12)
        g.tecla('a', 65, mod=2)
        g.tecla('Backspace', 8)
        # colar, e não digitar: digitando, o editor fecha a chave e recua as linhas sozinho
        g.js('(() => { const d = new DataTransfer(); d.setData("text/plain", ' + json.dumps(texto) + '); document.activeElement.dispatchEvent(new ClipboardEvent("paste", {clipboardData: d, bubbles: true, cancelable: true})); })()')
        time.sleep(0.5)

    def enviar(self):
        self.pg.clicar_em('[data-testid=send-request-button] button', 'Send')
        time.sleep(1.8)
        dica = [x for x in self.pg.achar('button', 'Got it', None)]      # o balão de dicas que aparece depois de alguns pedidos
        if dica:
            self.pg.clicar(*self._meio(dica[-1]))

    def foto(self, arquivo=None):
        dados = self.pg.cdp('Page.captureScreenshot', format='png')['data']
        im = Image.open(io.BytesIO(base64.b64decode(dados))).convert('RGB')
        if arquivo:
            im.save(arquivo)
        return im

    def fechar(self):
        subprocess.run(['taskkill', '/PID', str(self.p.pid), '/T', '/F'], capture_output=True)
        time.sleep(1)
        shutil.rmtree(self.perfil, ignore_errors=True)
