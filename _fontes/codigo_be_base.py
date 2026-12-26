# -*- coding: utf-8 -*-
"""Funções comuns dos programas das aulas de Back-End, a partir da Aula 2: gravar os projetos, compilar, executar e guardar as telas.

A Aula 1 tem a própria cópia, dentro de codigo_be_a001.py.
"""
import ctypes
import json
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

import codigo_a005 as c5


def escrever(pasta, codigo):
    """Grava o projeto. O código é o texto do Program.cs ou, a partir da Aula 4, um dicionário {'Pasta/Arquivo.cs': texto}."""
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / f'{pasta.name}.csproj').write_text(c5.CSPROJ, encoding='utf-8')
    for arq, texto in (codigo if isinstance(codigo, dict) else {'Program.cs': codigo}).items():
        (pasta / arq).parent.mkdir(parents=True, exist_ok=True)
        (pasta / arq).write_text(texto, encoding='utf-8' if arq.endswith('.json') else 'utf-8-sig')  # .cs com BOM, como o Visual Studio grava


def gerar(aula, programas):
    for pasta, codigo in programas.items():
        escrever(pasta, codigo)
        print('projeto:', pasta.relative_to(aula))


def um_programa(build, nome, codigo, sessoes=None):
    """Compila e executa. Sem sessoes, executa uma vez, sem digitar nada. Cada sessão é um dicionário: caso; digita (o que entra pelo
    teclado) e pergunta (o texto que vem antes, para a tela sair como a pessoa vê); antes ({'arquivo.json': texto ou None para apagar});
    le (arquivos do projeto para guardar depois)."""
    destino = build / 'programas' / nome
    escrever(destino, codigo)
    b = subprocess.run(['dotnet', 'build', '-nologo', '-v', 'q', '-clp:NoSummary'], cwd=destino, capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    avisos = sorted({re.sub(r'^.*[\\/](\w+\.cs)\(', r'\1(', l).split(' [C:')[0].strip() for l in b.stdout.splitlines()
                     if ': warning ' in l or ': error ' in l})
    res = {'build_ok': b.returncode == 0, 'avisos_erros': avisos, 'execucoes': []}
    if res['build_ok']:
        saida = destino / 'bin' / 'Debug' / 'net10.0'
        pagina = f'cp{ctypes.windll.kernel32.GetOEMCP()}'
        for s in sessoes or [{}]:
            for arq, texto in s.get('antes', {}).items():
                (destino / arq).unlink(missing_ok=True) if texto is None else (destino / arq).write_text(texto, encoding='utf-8')
            r = subprocess.run([str(saida / f'{nome}.exe')], cwd=saida, capture_output=True, timeout=30, creationflags=subprocess.CREATE_NO_WINDOW,
                               input=s.get('digita', '').encode(pagina))
            erro = [l.replace(str(saida), '...').replace(str(destino), '...') for l in r.stderr.decode(pagina).strip().splitlines()]
            tela = r.stdout.decode(pagina).replace('\r\n', '\n')
            if s.get('pergunta'):   # se o programa parou antes de perguntar, a tela fica como está
                tela = tela.replace(s['pergunta'], s['pergunta'] + s['digita'].rstrip('\n') + '\n', 1)
            res['execucoes'].append({'caso': s.get('caso', 'nada digitado'), 'codigo_saida': r.returncode, 'tela': tela,
                                     'erro': erro[:2], 'linha_do_erro': next((m[1] for l in reversed(erro) if (m := re.search(r'\.cs:(.*)$', l))), '')})
            if s.get('le'):
                res['execucoes'][-1]['arquivos'] = {a: (destino / a).read_text(encoding='utf-8').replace('\r\n', '\n') if (destino / a).exists() else None for a in s['le']}
    return nome, res


def testar(build, codigos, roteiro=None, nomes=(), sessoes={}):
    """Compila e executa os programas (todos ou só os indicados) e, na rodada completa, o roteiro do Git."""
    arq = build / 'execucoes.json'
    t0 = time.time()
    if nomes:
        dados = json.loads(arq.read_text(encoding='utf-8'))
        for n in nomes:
            if (build / 'programas' / n).exists():
                c5._apagar(build / 'programas' / n)
    else:
        if build.exists():
            c5._apagar(build)
        build.mkdir(parents=True)
        dados = {'git_versao': c5.git(build, '--version'), 'data': time.strftime('%d/%m/%Y'), 'programas': {},
                 'dotnet_versao': subprocess.run(['dotnet', '--version'], capture_output=True, text=True).stdout.strip()}
    with ThreadPoolExecutor(9) as ex:   # 8 programas por vez e o roteiro do Git ao lado
        rot = ex.submit(roteiro) if roteiro and not nomes else None
        for n, r in ex.map(lambda i: um_programa(build, *i), [(n, codigos[n], sessoes.get(n)) for n in (nomes or codigos)]):
            dados['programas'][n] = r
            print(f'\n[{n}]' + ('' if r['build_ok'] else ' NÃO COMPILA'), *r['avisos_erros'], sep='\n  ' if r['avisos_erros'] else '')
            for e in r['execucoes']:
                print(e['tela'].rstrip() + (f'\n  (código {e["codigo_saida"]}: {e["erro"]} {e["linha_do_erro"]})' if e['codigo_saida'] else ''))
        if rot:
            dados['roteiro'] = rot.result()
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding='utf-8')
    p = dados['programas'].values()
    print(f'\n{len(nomes or codigos)} programas agora; no total, {len(p)}: {sum(x["build_ok"] for x in p)} compilam, '
          f'{sum(not x["build_ok"] for x in p)} não compilam; {time.time() - t0:.0f} s')
    for p in ([] if nomes else dados.get('roteiro', [])):
        print('>', p['comando'], f'[{p["codigo_saida"]}]')
        if p['saida']:
            print('  ' + p['saida'].replace('\n', '\n  '))
