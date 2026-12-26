# -*- coding: utf-8 -*-
"""Abre o Microsoft Edge instalado, com um perfil temporário e as ferramentas do desenvolvedor (F12) encaixadas, fora da área visível, e
deixa dar os mesmos cliques do aluno. As fotos são da janela inteira (PrintWindow), com a interface em português e no tema claro.

O perfil fica em build/ e não tem conta nem dados de ninguém. Usado por capturas_be_a013.py (e pelas próximas aulas da SA3).
"""
import json
import shutil
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen

import websocket
from PIL import Image

FONTES = Path(__file__).resolve().parent
EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
SCRIPT = str(FONTES / 'capturar_janela.ps1')

# acha um elemento pelo seletor e pelo texto, entrando nos pedaços escondidos (shadow DOM) da interface do F12
ACHAR = '''(function(sel, texto, n){
  const achados = [];
  function ande(raiz){ for (const e of raiz.querySelectorAll('*')) {
    if (e.matches(sel) && (!texto || (e.textContent || '').trim().startsWith(texto) || (e.getAttribute('aria-label') || '').startsWith(texto) || (e.title || '').startsWith(texto))) {
      const r = e.getBoundingClientRect(); if (r.width > 0 && r.height > 0) achados.push([r.x, r.y, r.width, r.height, (e.textContent || '').trim().slice(0, 60)]); }
    if (e.shadowRoot) ande(e.shadowRoot); } }
  ande(document); return n === null ? achados : achados[n]; })'''


class Alvo:
    """Uma página controlada: a do site ou a do próprio F12."""
    def __init__(self, url):
        self.ws, self.n = websocket.create_connection(url, timeout=20, suppress_origin=True), 0

    def cdp(self, metodo, **p):
        self.n += 1
        self.ws.send(json.dumps({'id': self.n, 'method': metodo, 'params': p}))
        while True:
            r = json.loads(self.ws.recv())
            if r.get('id') == self.n:
                return r.get('result', r)

    def js(self, codigo):
        r = self.cdp('Runtime.evaluate', expression=codigo, returnByValue=True, awaitPromise=True)
        return r.get('result', {}).get('value', r.get('exceptionDetails'))

    def achar(self, seletor, texto='', n=0):
        return self.js(f'{ACHAR}({json.dumps(seletor)}, {json.dumps(texto)}, {json.dumps(n)})')

    def clicar(self, x, y, vezes=1, botao='left'):
        self.cdp('Input.dispatchMouseEvent', type='mouseMoved', x=x, y=y)
        for v in range(1, vezes + 1):
            for t in ('mousePressed', 'mouseReleased'):
                self.cdp('Input.dispatchMouseEvent', type=t, x=x, y=y, button=botao, clickCount=v)
        time.sleep(0.5)

    def clicar_em(self, seletor, texto='', n=0, vezes=1, dx=None):
        r = self.achar(seletor, texto, n)
        assert r, (seletor, texto)
        self.clicar(r[0] + (r[2] / 2 if dx is None else dx), r[1] + r[3] / 2, vezes)
        return r

    def tecla(self, nome, codigo, texto='', mod=0):
        self.cdp('Input.dispatchKeyEvent', type='keyDown', key=nome, code=nome, windowsVirtualKeyCode=codigo, modifiers=mod, **({'text': texto} if texto else {}))
        self.cdp('Input.dispatchKeyEvent', type='keyUp', key=nome, code=nome, windowsVirtualKeyCode=codigo, modifiers=mod)
        time.sleep(0.3)

    def digitar(self, texto):
        self.cdp('Input.insertText', text=texto)
        time.sleep(0.3)


class Navegador:
    def __init__(self, build, endereco, porta=9333, largura=1360, altura=800, painel=740, f12=True):
        self.perfil, self.porta = Path(build) / f'perfil_{porta}', porta
        shutil.rmtree(self.perfil, ignore_errors=True)
        (self.perfil / 'Default').mkdir(parents=True)
        pref = {'browser': {'theme': {'color_scheme': 1, 'color_scheme2': 1}, 'show_toolbar_collections_button': False},
                'devtools': {'preferences': {'uiTheme': '"default"', 'ui-theme': '"default"', 'currentDockState': '"right"',
                                             'inspector-view.split-view-state': json.dumps({'vertical': {'size': painel}})}}}
        (self.perfil / 'Default' / 'Preferences').write_text(json.dumps(pref), encoding='utf-8')
        self.p = subprocess.Popen([EDGE, f'--user-data-dir={self.perfil}', f'--remote-debugging-port={porta}', '--remote-allow-origins=*', '--no-first-run',
                                   '--no-default-browser-check', '--lang=pt-BR', '--window-position=-2600,40', f'--window-size={largura},{altura}',
                                   '--disable-features=CalculateNativeWinOcclusion', '--disable-backgrounding-occluded-windows',
                                   *(['--auto-open-devtools-for-tabs'] if f12 else []), endereco])
        self.site = self.alvo('http://localhost')
        self.f12 = self.alvo('devtools://') if f12 else None
        time.sleep(2)

    def lista(self):
        return json.loads(urlopen(f'http://127.0.0.1:{self.porta}/json/list', timeout=3).read())

    def alvo(self, comeco):
        for _ in range(60):
            try:
                a = next((t for t in self.lista() if t['type'] == 'page' and t['url'].startswith(comeco)), None)
                if a:
                    return Alvo(a['webSocketDebuggerUrl'])
            except OSError:
                pass
            time.sleep(0.5)
        raise RuntimeError(f'não achei {comeco}')

    def foto(self, arquivo, titulo):
        r = subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', SCRIPT, '-Titulo', titulo, '-Processo', 'msedge', '-Arquivo', str(arquivo)],
                           capture_output=True, text=True, errors='replace')
        assert r.returncode == 0, r.stderr[-300:]
        return Image.open(arquivo).convert('RGB')

    def fechar(self):
        subprocess.run(['taskkill', '/PID', str(self.p.pid), '/T', '/F'], capture_output=True)
        time.sleep(1)
        shutil.rmtree(self.perfil, ignore_errors=True)
