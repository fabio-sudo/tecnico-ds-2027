# -*- coding: utf-8 -*-
"""Abre o Insomnia instalado com um perfil temporário e vazio (sem conta, no Scratch Pad, como o aluno) e deixa fazer os mesmos passos da
aula. As fotos são da janela inteira, no tema claro.

O perfil fica em build/ e não tem conta nem dados de ninguém: o Insomnia que a pessoa usa no computador não é aberto nem mudado.
Usado por capturas_be_a015.py (e pelas próximas aulas).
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

APP = max((Path(os.environ['LOCALAPPDATA']) / 'insomnia').glob('app-*'), key=lambda p: [int(n) for n in p.name[4:].split('.')])


class Insomnia:
    def __init__(self, build, largura=1240, altura=760, nitidez=2, porta=9444, reaproveitar=False):
        self.perfil, self.porta, self.p = Path(build) / 'perfil_insomnia', porta, None
        if not reaproveitar:                                # reaproveitar: só para ensaiar, com o Insomnia de teste que já está aberto
            shutil.rmtree(self.perfil, ignore_errors=True)
            self.perfil.mkdir(parents=True)
            self.p = subprocess.Popen([str(APP / f'insomnia-{APP.name[4:]}.exe'), f'--user-data-dir={self.perfil.resolve()}', f'--remote-debugging-port={porta}',
                                       '--remote-allow-origins=*', '--disable-backgrounding-occluded-windows', '--disable-features=CalculateNativeWinOcclusion'],
                                      env={**os.environ, 'INSOMNIA_DATA_PATH': str(self.perfil.resolve())}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.pg = self._pagina()
        self.tamanho(largura, altura, nitidez)

    def tamanho(self, largura, altura, nitidez=2):
        self.pg.cdp('Emulation.setDeviceMetricsOverride', width=largura, height=altura, deviceScaleFactor=nitidez, mobile=False)
        time.sleep(0.6)

    def _pagina(self):
        for _ in range(90):
            time.sleep(0.5)
            try:
                lista = json.loads(urlopen(f'http://127.0.0.1:{self.porta}/json/list', timeout=3).read())
                a = next((t for t in lista if t['type'] == 'page' and 'insomnia-app.local' in t['url']), None)
                if a:
                    return Alvo(a['webSocketDebuggerUrl'])
            except OSError:
                pass
        raise RuntimeError('o Insomnia não abriu')

    def texto_da_tela(self):
        return self.pg.js('document.body.innerText') or ''

    def espere(self, texto, segundos=20):
        for _ in range(segundos * 5):
            if texto in self.texto_da_tela():
                return
            time.sleep(0.2)
        raise RuntimeError(f'não apareceu: {texto}')

    def foto(self, arquivo=None):
        dados = self.pg.cdp('Page.captureScreenshot', format='png')['data']
        im = Image.open(io.BytesIO(base64.b64decode(dados))).convert('RGB')
        if arquivo:
            im.save(arquivo)
        return im

    def achar(self, texto, seletor='*', se=lambda r: True):
        """O elemento mais de dentro que tem exatamente este texto e passa no teste."""
        for _ in range(25):
            r = [x for x in self.pg.achar(seletor, texto, None) if x[4] == texto and se(x)]
            if r:
                return r[-1]
            time.sleep(0.2)
        raise RuntimeError(f'não achei: {texto}')

    def clicar(self, texto, seletor='*', se=lambda r: True, pausa=0.7):
        r = self.achar(texto, seletor, se)
        self.pg.clicar(*self._meio(r))
        time.sleep(pausa)
        return r

    # ------------------------------------------------------------ os gestos do aluno
    def entrar_sem_conta(self):
        """As novidades (Continue) e o modo local (Use local Scratch Pad). Devolve as duas fotos e o lugar do segundo botão."""
        self.espere('Continue', 60)
        time.sleep(1)
        a = self.foto()
        self.clicar('Continue')
        self.espere('Use local Scratch Pad')
        time.sleep(1.5)
        b, r = self.foto(), self.achar('Use local Scratch Pad')
        self.pg.clicar(*self._meio(r))
        self.espere('No requests yet')
        time.sleep(1.5)
        c = self.foto()
        self.clicar('Got It')
        self.clicar('Not right now')
        return a, b, c, r

    def tema_claro(self):
        self.clicar('Preferences', pausa=1)
        self.clicar('Themes', '[role=tab]')
        r = self.achar('One Light')
        self.pg.clicar(r[0] + r[2] / 2, r[1] + 50)
        time.sleep(0.6)
        self.pg.tecla('Escape', 27)
        time.sleep(0.8)
        if 'Insomnia Preferences' in self.texto_da_tela():
            r = self.achar('General', '[role=tab]')
            self.pg.clicar(*self._meio(next(x for x in self.pg.achar('button', '', None) if x[1] < r[1] and x[0] > r[0] + 400 and x[1] > 40)))
            time.sleep(0.8)

    def novo_pedido(self):
        """Create e HTTP Request, na coluna da esquerda. Devolve a foto da lista aberta e os dois lugares."""
        a = self.clicar('Create', 'button', lambda r: r[0] < 400)
        foto, b = self.foto(), self.achar('HTTP Request')
        self.pg.clicar(*self._meio(b))
        time.sleep(1.2)
        return foto, a, b

    def esconder_coluna(self):
        """O botão do rodapé, à esquerda, esconde a lista de pedidos: sobra espaço para o pedido e a resposta."""
        r = min((x for x in self.pg.achar('button', '', None) if x[1] > 700), key=lambda x: x[0])
        self.pg.clicar(*self._meio(r))
        time.sleep(0.8)

    @property
    def barra(self):
        """O botão Send: tudo o mais se localiza por ele."""
        return self.achar('Send', 'button')

    def metodo(self, nome):
        s = self.barra
        r = min((x for x in self.pg.achar('button', '', None) if abs(x[1] - s[1]) < 12 and x[4]), key=lambda x: x[0])
        self.pg.clicar(*self._meio(r))
        time.sleep(0.6)
        self.lista_de_metodos = self.foto()
        self.pg.clicar(*self._meio(self.achar(nome, se=lambda x: x[1] > s[1] + 20)))
        time.sleep(0.6)

    def endereco(self, texto):
        s, g = self.barra, self.pg
        g.clicar(s[0] - 60, s[1] + s[3] / 2)
        g.tecla('a', 65, mod=2)
        g.tecla('Backspace', 8)
        g.digitar(texto)
        time.sleep(0.4)

    def enviar(self, pausa=1.4):
        self.pg.clicar(*self._meio(self.barra))
        time.sleep(pausa)
        dica = [x for x in self.pg.achar('*', 'Don', None) if x[4].endswith('show again')]      # o balão que aparece no segundo pedido
        if dica:
            self.pg.clicar(*self._meio(dica[-1]))

    def aba(self, nome, resposta=False):
        """As abas do pedido ficam à esquerda; as da resposta, à direita do Send."""
        meio = self.barra[0] + 70
        r = next(x for x in self.pg.achar('[role=tab]', nome, None) if (x[0] > meio) == resposta)
        self.pg.clicar(*self._meio(r))
        time.sleep(0.7)
        return r

    def etiqueta(self, nome, valor):
        """Escreve um cabeçalho na linha vazia: o nome e, na mesma linha, o valor."""
        g, vazia = self.pg, [x for x in self.pg.achar('*', 'header', None) if x[4].startswith('header') and x[1] > 200][-1]
        coluna = [x for x in g.achar('*', 'value', None) if x[4].startswith('value') and abs(x[1] - vazia[1]) < 12][-1]
        for r, texto in ((vazia, nome), (coluna, valor)):
            g.clicar(r[0] + 20, r[1] + r[3] / 2)
            g.digitar(texto)
            time.sleep(0.4)

    def ligar_etiqueta(self, nome):
        """O quadradinho no fim da linha liga e desliga a etiqueta, sem apagar."""
        linha = self.pg.achar('*', nome, None)[-1]
        caixa = [x for x in self.pg.achar('button', '', None) if abs(x[1] + x[3] / 2 - linha[1] - linha[3] / 2) < 14 and linha[0] + 150 < x[0] < self.barra[0] + 90]
        self.pg.clicar(*self._meio(caixa[0]))
        time.sleep(0.5)

    def corpo(self, tipo, texto=None):
        """Body: escolhe JSON ou Plain Text na lista e, se for o caso, escreve."""
        self.aba('Body')
        s = self.barra
        r = min((x for x in self.pg.achar('button', '', None) if s[1] + 50 < x[1] < s[1] + 100 and x[4]), key=lambda x: x[0])
        self.pg.clicar(*self._meio(r))
        time.sleep(0.6)
        self.lista_de_formatos = self.foto()
        self.pg.clicar(*self._meio(self.achar(tipo, se=lambda x: x[1] > r[1] + 15)))
        time.sleep(0.8)
        if texto:
            self.pg.clicar(s[0] - 60, s[1] + 160)
            self.pg.tecla('a', 65, mod=2)
            self.pg.tecla('Backspace', 8)
            self.pg.digitar(texto)
            time.sleep(0.5)

    @staticmethod
    def _meio(r):
        return r[0] + r[2] / 2, r[1] + r[3] / 2

    def fechar(self):
        if self.p:
            subprocess.run(['taskkill', '/PID', str(self.p.pid), '/T', '/F'], capture_output=True)
            time.sleep(1)
            shutil.rmtree(self.perfil, ignore_errors=True)
