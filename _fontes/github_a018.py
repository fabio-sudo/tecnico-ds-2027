# -*- coding: utf-8 -*-
"""O caminho de verdade da Aula 18 no GitHub: três pessoas fictícias, três branches e três pull requests; e o exemplo da
cantina, que o docente demonstra e que ilustra o Guia do Git.

O docente autorizou em 24/12/2026 ("Pode testar") criar branches, abrir pull requests, comentar e juntar mudanças no repositório
PRIVADO de teste monitor-de-turno-teste, que ele já tinha autorizado na Aula 15. Este script não cria repositório, não convida
ninguém e não muda configurações. As respostas do Git ficam em dados/a018_github.json, com o usuário trocado por SEU-USUARIO e o
repositório com o nome usado na aula (monitor-do-trio). Os commits são de pessoas fictícias; no site, todos os pull requests e
comentários são da mesma conta, porque só ela existe no teste.

Uso: python github_a018.py base | clones | ramo N | pr N | corrigir N | juntar N | trazer | cantina PASSO | git PESSOA args...
"""
import json
import subprocess
import sys
import time
from pathlib import Path

import codigo_a005 as c5
import codigo_a018 as c18
from codigo_a015 import USUARIO

AQUI = Path(__file__).resolve().parent
PASTA = AQUI / 'build' / 'a018gh'
DADOS = AQUI / 'dados' / 'a018_github.json'
TESTE = 'monitor-de-turno-teste'
LOGIN = ['-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential']    # o login do docente, já feito no gh
dono = subprocess.run(['gh', 'api', 'user', '-q', '.login'], capture_output=True, text=True, check=True).stdout.strip()
URL = f'https://github.com/{dono}/{TESTE}.git'
PESSOAS = {1: ('Ana Souza', 'ana.souza@example.com'), 2: ('Bruno Lima', 'bruno.lima@example.com'), 3: ('Carla Dias', 'carla.dias@example.com')}
limpo = lambda t: t.replace(TESTE, c18.REPO).replace(dono, USUARIO).replace(str(PASTA), r'C:\LOG')


def casa(n):
    return PASTA / f'pessoa_{n}' / c18.REPO


def git(pasta, *args, checar=True, mostrar=True):
    r = subprocess.run(['git', *LOGIN, *args], cwd=pasta, env=c5.ambiente_git(), capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=90)
    p = {'comando': limpo('git ' + ' '.join(c5._aspas(a) for a in args)), 'codigo_saida': r.returncode, 'saida': limpo((r.stdout + r.stderr).rstrip('\n'))}
    if mostrar:
        print('>', p['comando'], f'[{r.returncode}]\n' + p['saida'])
    if checar and r.returncode:
        raise SystemExit('parou')
    return p


def gh(*args, entrada=None):
    r = subprocess.run(['gh', *args], capture_output=True, text=True, encoding='utf-8', input=entrada, timeout=60)
    print('gh', args[0], args[1], f'[{r.returncode}]', limpo((r.stdout + r.stderr).strip())[:300])
    if r.returncode:
        raise SystemExit('parou')
    return r.stdout.strip()


def guardar(nome, passos):
    d = json.loads(DADOS.read_text(encoding='utf-8')) if DADOS.exists() else {}
    d[nome] = {'data': time.strftime('%d/%m/%Y'), 'passos': passos}
    DADOS.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')


def corpo(n):
    mudou = {1: 'O título mostra quantas leituras chegaram, de quantas eram esperadas.', 2: 'Cada leitura normal mostra quanto falta para o alerta.',
             3: 'O resumo mostra a maior temperatura do turno e de qual prensa ela é.'}[n]
    testei = {1: 'Executei: apareceu "Leituras recebidas: 12 de 12". Apaguei uma linha do arquivo e apareceu "11 de 12".',
              2: 'Executei: a P-07 na hora 2 mostra 69,5 °C e "faltam 0,5 °C". As leituras em alerta não mudaram.',
              3: 'Executei: apareceu "Maior do turno: 74,5 °C, na P-07". Conferi no arquivo.'}[n]
    return f'**O que mudou**\n{mudou}\n\n**Por que**\n{c18.PORQUE[n]}\n\n**Como testei**\n{testei}\n'


def cantina(passo):
    """O exemplo da demonstração. A revisão e a junção são feitas no site, para as telas do Guia do Git."""
    p = PASTA / 'cantina' / 'cantina-do-time'
    prog = p / 'Cantina' / 'Program.cs'
    gravar = lambda c: prog.write_text(c, encoding='utf-8-sig', newline='\r\n')
    como = lambda ps: [{**x, **{k: x[k].replace(c18.REPO, 'cantina-do-time') for k in ('comando', 'saida')}} for x in ps]
    if passo == 'base':
        p.parent.mkdir(parents=True)
        git(p.parent, 'clone', URL, p.name)
        git(p, 'config', 'user.name', PESSOAS[1][0])
        git(p, 'config', 'user.email', PESSOAS[1][1])
        git(p, 'switch', '-c', 'cantina-ponto-de-partida')
        c18.c14.c13.escrever(p / 'Cantina', c18.CANTINA, {}, False)
        gravar(c18.CANTINA)
        git(p, 'add', '.')
        git(p, 'commit', '-m', 'Cantina do time: ponto de partida')
        git(p, 'push', '-u', 'origin', 'cantina-ponto-de-partida')
        gh('pr', 'create', '-R', f'{dono}/{TESTE}', '--base', 'main', '--head', 'cantina-ponto-de-partida', '--title', 'Cantina do time: ponto de partida', '--body', 'Ponto de partida do exemplo da Aula 18.')
        gh('pr', 'merge', '-R', f'{dono}/{TESTE}', 'cantina-ponto-de-partida', '--merge', '--delete-branch')
        git(p, 'switch', 'main')
        git(p, 'pull')
    elif passo == 'ramo':
        ps = [git(p, 'switch', '-c', c18.RAMO_CANTINA)]
        gravar(c18.CANTINA_RASCUNHO)
        guardar('cantina_ramo', como([*ps, git(p, 'status'), git(p, 'diff'), git(p, 'add', '.'), git(p, 'commit', '-m', c18.MSG_CANTINA), git(p, 'push', '-u', 'origin', c18.RAMO_CANTINA)]))
    elif passo == 'corrigir':       # depois de aceitar a sugestão no site
        ps = [git(p, 'pull')]
        assert prog.read_text(encoding='utf-8-sig') == c18.CANTINA_ACEITA
        gravar(c18.CANTINA_OK)
        guardar('cantina_corrigir', como([*ps, git(p, 'add', '.'), git(p, 'commit', '-m', c18.MSG_REV_CANTINA), git(p, 'push')]))
    elif passo == 'trazer':
        guardar('cantina_trazer', como([git(p, 'switch', 'main'), git(p, 'pull'), git(p, 'log', '--oneline', '--graph', '-6'), git(p, 'branch', '-d', c18.RAMO_CANTINA)]))
        assert prog.read_text(encoding='utf-8-sig') == c18.CANTINA_OK


def main(passo, *a):
    v = subprocess.run(['gh', 'repo', 'view', f'{dono}/{TESTE}', '--json', 'visibility', '-q', '.visibility'], capture_output=True, text=True).stdout.strip()
    assert v == 'PRIVATE', v
    if passo == 'base':          # troca o conteúdo da main pelo ponto de partida do trio, também por pull request
        if PASTA.exists():
            c5._apagar(PASTA)
        PASTA.mkdir(parents=True)
        d = PASTA / 'base'
        git(PASTA, 'clone', URL, str(d))
        git(d, 'config', 'user.name', PESSOAS[1][0])
        git(d, 'config', 'user.email', PESSOAS[1][1])
        git(d, 'switch', '-c', 'ponto-de-partida')
        git(d, 'rm', '-r', '-q', '.')
        c18._repositorio(PASTA / 'modelo')
        for f in git(PASTA / 'modelo', 'ls-files', mostrar=False)['saida'].splitlines():
            (d / f).parent.mkdir(parents=True, exist_ok=True)
            (d / f).write_bytes((PASTA / 'modelo' / f).read_bytes())
        git(d, 'add', '.')
        git(d, 'commit', '-m', 'Monitor do trio: ponto de partida')
        git(d, 'push', '-u', 'origin', 'ponto-de-partida')
        gh('pr', 'create', '-R', f'{dono}/{TESTE}', '--base', 'main', '--head', 'ponto-de-partida', '--title', 'Monitor do trio: ponto de partida', '--body', 'Ponto de partida do teste da Aula 18.')
        gh('pr', 'merge', '-R', f'{dono}/{TESTE}', 'ponto-de-partida', '--merge', '--delete-branch')
    elif passo == 'clones':
        for n, (nome, email) in PESSOAS.items():
            casa(n).parent.mkdir(parents=True)
            ps = [git(casa(n).parent, 'clone', URL, c18.REPO, mostrar=n == 2)]
            ps[0]['comando'] = f'git clone https://github.com/{USUARIO}/{c18.REPO}.git'
            ps += [git(casa(n), 'config', 'user.name', nome), git(casa(n), 'config', 'user.email', email), git(casa(n), 'status')]
            guardar(f'clone_{n}', ps)
    elif passo == 'ramo':
        n = int(a[0])
        p = casa(n)
        ps = [git(p, 'switch', '-c', c18.RAMOS[n])]
        c18._gravar(p, c18.versao(c18.RASCUNHO[n]))
        ps += [git(p, 'status'), git(p, 'diff'), git(p, 'add', '.'), git(p, 'commit', '-m', c18.MSG[n]), git(p, 'push', checar=False), git(p, 'push', '-u', 'origin', c18.RAMOS[n]), git(p, 'status')]
        guardar(f'ramo_{n}', ps)
    elif passo == 'pr':
        n = int(a[0])
        gh('pr', 'create', '-R', f'{dono}/{TESTE}', '--base', 'main', '--head', c18.RAMOS[n], '--title', c18.MSG[n], '--body', corpo(n))
    elif passo == 'corrigir':
        n = int(a[0])
        p = casa(n)
        c18._gravar(p, c18.versao(c18.REVISADA[n]))
        guardar(f'corrigir_{n}', [git(p, 'branch'), git(p, 'add', '.'), git(p, 'commit', '-m', c18.MSG_REV[n]), git(p, 'push')])
    elif passo == 'juntar':
        gh('pr', 'merge', '-R', f'{dono}/{TESTE}', c18.RAMOS[int(a[0])], '--merge', '--delete-branch')
    elif passo == 'trazer':
        for n in PESSOAS:
            p = casa(n)
            guardar(f'trazer_{n}', [git(p, 'switch', 'main'), git(p, 'pull'), git(p, 'log', '--oneline', '--graph', '-8'), git(p, 'branch', '-d', c18.RAMOS[n]), git(p, 'branch'), git(p, 'pull')])
            assert (p / c18.SOL / 'Program.cs').read_text(encoding='utf-8-sig') == c18.FINAL
    elif passo == 'cantina':
        cantina(a[0])
    elif passo == 'corpo':
        print(corpo(int(a[0])))
    elif passo == 'git':
        git(casa(int(a[0])), *a[1:], checar=False)


if __name__ == '__main__':
    main(*sys.argv[1:])
