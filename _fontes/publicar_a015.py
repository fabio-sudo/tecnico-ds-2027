# -*- coding: utf-8 -*-
"""O envio de verdade da Aula 15: o Monitor de Turno da aluna fictícia vai para o repositório PRIVADO de teste.

O docente autorizou em 24/12/2026 ("Pode criar") um repositório chamado monitor-de-turno-teste, na conta dele, só com o
programa da aluna fictícia. Este script não cria nem apaga repositório: ele prepara a pasta e envia. As respostas do Git
ficam em dados/a015_github.json, com o usuário trocado por SEU-USUARIO e o nome do repositório sem o "-teste".

Uso: python publicar_a015.py preparar | enviar1 | enviar2 | clonar | errado
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import codigo_a005 as c5
import codigo_a014 as c14
import codigo_a015 as c15

AQUI = Path(__file__).resolve().parent
PASTA = AQUI / 'build' / 'a015gh'
SOL = PASTA / 'LOG' / c15.SOLUCAO
DADOS = AQUI / 'dados' / 'a015_github.json'
LOGIN = ['-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential']    # o login do docente, já feito no gh
dono = subprocess.run(['gh', 'api', 'user', '-q', '.login'], capture_output=True, text=True, check=True).stdout.strip()
URL = f'https://github.com/{dono}/monitor-de-turno-teste.git'


def git(pasta, *args, rede=False, checar=True):
    r = subprocess.run(['git', *(LOGIN if rede else []), *args], cwd=pasta, env=c5.ambiente_git(data='2027-04-05T21:30:00-03:00'),
                       capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60)
    limpo = lambda t: t.replace('monitor-de-turno-teste', c15.REPO).replace(dono, c15.USUARIO)
    p = {'comando': limpo('git ' + ' '.join(c5._aspas(a) for a in args)), 'codigo_saida': r.returncode, 'saida': limpo((r.stdout + r.stderr).rstrip('\n'))}
    print('>', p['comando'], f'[{r.returncode}]\n' + p['saida'])
    if checar and r.returncode:
        raise SystemExit('parou')
    return p


def guardar(nome, passos):
    d = json.loads(DADOS.read_text(encoding='utf-8')) if DADOS.exists() else {}
    d[nome] = {'data': time.strftime('%d/%m/%Y'), 'passos': passos}
    DADOS.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')


passo = sys.argv[1]
if passo == 'preparar':
    if PASTA.exists():
        c5._apagar(PASTA)
    PASTA.mkdir(parents=True)
    c14.BUILD = PASTA
    c14.roteiro_aula14()
    (SOL / c15.SOLUCAO / 'Program.cs').write_text(c15.MONITOR_COM_NOME, encoding='utf-8-sig')
    git(SOL, 'add', '.')
    git(SOL, 'commit', '-m', c15.MSG_LEITURA)
    git(SOL, 'log', '--oneline')
    git(SOL, 'log', '--format=%an %ae', '-8')
    git(SOL, 'ls-files')
elif passo == 'enviar1':
    v = subprocess.run(['gh', 'repo', 'view', f'{dono}/monitor-de-turno-teste', '--json', 'visibility', '-q', '.visibility'], capture_output=True, text=True).stdout.strip()
    assert v == 'PRIVATE', v
    guardar('envio1', [git(SOL, 'remote', 'add', 'origin', URL), git(SOL, 'remote', '-v'), git(SOL, 'branch', '-M', 'main'),
                       git(SOL, 'push', '-u', 'origin', 'main', rede=True), git(SOL, 'status')])
elif passo == 'enviar2':
    (SOL / 'README.md').write_text(c15.readmes()[c15.GAB.parent / 'README' / 'monitor-de-turno' / 'README.md'], encoding='utf-8')
    guardar('envio2', [git(SOL, 'status'), git(SOL, 'add', '.'), git(SOL, 'commit', '-m', c15.MSG_README), git(SOL, 'status'),
                       git(SOL, 'push', '--progress', rede=True),    # com as linhas de contagem que o Terminal mostra
                       git(SOL, 'log', '--oneline'), git(SOL, 'push', rede=True)])
elif passo == 'clonar':
    d = PASTA / 'LOG' / 'Aula15'
    d.mkdir(exist_ok=True)
    guardar('clone', [git(d, 'clone', URL, rede=True)])
elif passo == 'errado':
    # o mesmo repositório, com uma letra faltando no endereço: nada é enviado
    d = PASTA / 'LOG' / 'errado'
    if d.exists():
        c5._apagar(d)
    d.mkdir()
    git(d, 'init')
    git(d, '-c', 'user.name=Ana Souza', '-c', 'user.email=ana.souza@example.com', 'commit', '--allow-empty', '-m', 'x')
    guardar('endereco_errado', [git(d, 'remote', 'add', 'origin', URL.replace('-teste', '-tste')), git(d, 'branch', '-M', 'main'),
                                git(d, 'push', '-u', 'origin', 'main', rede=True, checar=False)])
elif passo == 'imagem':    # AT06: a tela do programa dentro do README
    (SOL / 'img').mkdir(exist_ok=True)
    (SOL / 'img' / 'tela.png').write_bytes((c15.GAB.parent / 'README' / 'monitor-de-turno' / 'img' / 'tela.png').read_bytes())
    t = (SOL / 'README.md').read_text(encoding='utf-8')
    assert 'img/tela.png' not in t
    (SOL / 'README.md').write_text(t.replace('\nO relatório fica na pasta', '\n![A tabela do turno na tela do programa](img/tela.png)\n\nO relatório fica na pasta'), encoding='utf-8')
    guardar('imagem', [git(SOL, 'status'), git(SOL, 'add', '.'), git(SOL, 'commit', '-m', 'Tela do programa no README'), git(SOL, 'push', rede=True)])
