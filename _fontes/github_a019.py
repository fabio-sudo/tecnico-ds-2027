# -*- coding: utf-8 -*-
"""O conflito da Aula 19 no GitHub de verdade: a cantina do time (demonstração e telas do Guia do Git) e o Monitor do Trio.

O docente autorizou em 24/12/2026 ("Pode testar") criar branches, abrir pull requests, comentar e juntar mudanças no repositório
PRIVADO de teste monitor-de-turno-teste, para as Aulas 18 e 19. Este script não cria repositório, não convida ninguém e não muda
configurações. As respostas ficam em dados/a019_github.json, com o usuário trocado por SEU-USUARIO.

Uso: python github_a019.py clonar | cantina PASSO | trio PASSO     (PASSO: abrir, conflito, resolver, trazer)
"""
import json
import subprocess
import sys
import time

import codigo_a005 as c5
import codigo_a018 as c18
import codigo_a019 as c19
import github_a018 as g

g.PASTA = g.AQUI / 'build' / 'a019gh'
g.DADOS = g.AQUI / 'dados' / 'a019_github.json'
REPO = f'{g.dono}/{g.TESTE}'
CORPO = {
    ('cantina', 1): 'O pedido mostra o tamanho do copo.\n\n**Por que**\nQuem monta o pedido perguntava toda vez.\n\n**Como testei**\nExecutei com 3 copos: apareceu "Copos de açaí de 300 ml: 3".',
    ('cantina', 2): 'O pedido mostra que o açaí vem com granola.\n\n**Por que**\nQuem tem alergia precisa saber antes.\n\n**Como testei**\nExecutei com 3 copos: apareceu "Copos de açaí com granola: 3".',
    ('trio', 1): 'De 66 °C até menos de 70 °C, a tela mostra OBSERVAR.\n\n**Por que**\nA manutenção quer tempo para chegar antes do alerta.\n\n**Como testei**\nA P-07 na hora 2 (69,5 °C) mostra OBSERVAR.',
    ('trio', 2): 'As leituras normais mostram OK.\n\n**Por que**\nO painel das prensas já usa OK.\n\n**Como testei**\nA P-03 na hora 1 (62,0 °C) mostra OK.',
    ('trio', 3): 'O README tem uma tabela com as três palavras.\n\n**Por que**\nQuem chega ao turno precisa saber o que elas querem dizer.\n\n**Como testei**\nAbri a branch no site: a tabela aparece montada.'}


def casa(caso, n):
    return g.PASTA / caso / f'pessoa_{n}' / c18.REPO


def guardar(nome, passos, caso):
    if caso == 'cantina':
        passos = [{**x, **{k: x[k].replace(c18.REPO, 'cantina-do-time') for k in ('comando', 'saida')}} for x in passos]
    g.guardar(nome, passos)


def pr(caso, n, ramo, titulo):
    g.gh('pr', 'create', '-R', REPO, '--base', 'main', '--head', ramo, '--title', titulo, '--body', '**O que mudou**\n' + CORPO[caso, n])


def juntar(ramo, apagar=True):
    g.gh('pr', 'merge', '-R', REPO, ramo, '--merge', *(['--delete-branch'] if apagar else []))


def situacao(ramo):
    for _ in range(12):            # o GitHub calcula se dá para juntar alguns segundos depois
        s = json.loads(g.gh('pr', 'view', ramo, '-R', REPO, '--json', 'number,mergeable,mergeStateStatus,state'))
        if s['mergeable'] != 'UNKNOWN':
            return s
        time.sleep(3)
    return s


def main(caso, passo=None):
    v = subprocess.run(['gh', 'repo', 'view', REPO, '--json', 'visibility', '-q', '.visibility'], capture_output=True, text=True).stdout.strip()
    assert v == 'PRIVATE', v
    if caso == 'clonar':
        if g.PASTA.exists():
            c5._apagar(g.PASTA)
        for c, pessoas in (('cantina', (1, 2)), ('trio', (1, 2, 3))):
            for n in pessoas:
                casa(c, n).parent.mkdir(parents=True)
                g.git(casa(c, n).parent, 'clone', g.URL, c18.REPO, mostrar=False)
                g.git(casa(c, n), 'config', 'user.name', g.PESSOAS[n][0], mostrar=False)
                g.git(casa(c, n), 'config', 'user.email', g.PESSOAS[n][1], mostrar=False)
        assert (casa('trio', 1) / c18.SOL / 'Program.cs').read_text(encoding='utf-8-sig') == c19.PARTIDA
        assert (casa('cantina', 1) / 'Cantina' / 'Program.cs').read_text(encoding='utf-8-sig') == c19.CANTINA
        print('clonado')
        return
    ramos, msgs = (c19.RAMOS_CANTINA, c19.MSG_CANTINA) if caso == 'cantina' else ({k: c19.RAMOS[k] for k in (1, 2, 3)}, c19.MSG)
    codigo = {1: c19.CANTINA_1, 2: c19.CANTINA_2} if caso == 'cantina' else {1: c19.troca(c19.PARTIDA, *c19.P1), 2: c19.troca(c19.PARTIDA, *c19.P2)}
    junto = c19.CANTINA_JUNTA if caso == 'cantina' else c19.JUNTO
    prog = lambda n: casa(caso, n) / ('Cantina' if caso == 'cantina' else c18.SOL) / 'Program.cs'
    grava = lambda n, c: prog(n).write_text(c, encoding='utf-8-sig', newline='\r\n')
    if passo == 'abrir':
        for n, ramo in ramos.items():
            p = casa(caso, n)
            ps = [g.git(p, 'switch', '-c', ramo)]
            if n == 3:
                (p / 'README.md').write_text(c19.LEIAME_3, encoding='utf-8')
            else:
                grava(n, codigo[n])
            ps += [g.git(p, 'diff'), g.git(p, 'add', '.'), g.git(p, 'commit', '-m', msgs[n]), g.git(p, 'push', '-u', 'origin', ramo)]
            guardar(f'{caso}_ramo_{n}', ps, caso)
            pr(caso, n, ramo, msgs[n])
        print({r: situacao(r) for r in ramos.values()})
    elif passo == 'conflito':
        for n in (1, 3):
            if n in ramos:
                juntar(ramos[n])
        print(situacao(ramos[2]))
        p = casa(caso, 2)
        ps = [g.git(p, 'switch', 'main'), g.git(p, 'pull'), g.git(p, 'switch', ramos[2]), g.git(p, 'merge', 'main', checar=False)]
        assert ps[-1]['codigo_saida'] == 1
        guardar(f'{caso}_conflito', [*ps, g.git(p, 'status')], caso)
    elif passo == 'resolver':
        p = casa(caso, 2)
        assert prog(2).read_text(encoding='utf-8-sig') == junto or '<<<<<<<' in prog(2).read_text(encoding='utf-8-sig')
        grava(2, junto)
        msg = c19.MSG_JUNTA_CANTINA if caso == 'cantina' else c19.MSG_JUNTA
        guardar(f'{caso}_resolver', [g.git(p, 'add', '.'), g.git(p, 'status'), g.git(p, 'commit', '-m', msg), g.git(p, 'log', '--oneline', '--graph', '-4'), g.git(p, 'push')], caso)
        print(situacao(ramos[2]))
    elif passo == 'treinar':       # as pessoas 1 e 3 resolvem o mesmo conflito, cada uma na sua branch (só o trio)
        for n in (1, 3):
            p = casa(caso, n)
            ps = [g.git(p, *a, checar=a[0] != 'merge') for a in (('switch', 'main'), ('pull',), ('switch', ramos[2]), ('switch', '-c', f'resolucao-{n}'), ('merge', 'main'))]
            assert ps[-1]['codigo_saida'] == 1
            grava(n, junto)
            ps += [g.git(p, 'add', '.'), g.git(p, 'commit', '-m', c19.MSG_JUNTA), g.git(p, 'push', '-u', 'origin', f'resolucao-{n}')]
            guardar(f'{caso}_treinar_{n}', ps, caso)
    elif passo == 'trazer':
        juntar(ramos[2])
        for n in ramos:
            p = casa(caso, n)
            guardar(f'{caso}_trazer_{n}', [g.git(p, 'switch', 'main'), g.git(p, 'pull'), g.git(p, 'log', '--oneline', '--graph', '-8')], caso)
            assert prog(n).read_text(encoding='utf-8-sig') == junto


if __name__ == '__main__':
    main(*sys.argv[1:])
