# -*- coding: utf-8 -*-
"""Confere os links relativos e as âncoras de todas as páginas .md como o GitHub as vê.

O alvo precisa estar no repositório (rastreado ou pronto para entrar), com as mesmas maiúsculas e minúsculas; um arquivo que
só existe no computador (ignorado pelo Git) conta como erro. Uso: python conferir_links.py
"""
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import unquote

from gerar_trilha import PROJ, ancora


LINK = r'!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(<?([^)\s>]+)>?(?: "[^"]*")?\)'

# Modelos que o aluno copia para uma pasta onde já estão os arquivos de outra aula: o link vale lá, e é lá que se confere.
LOG = 'Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/'
BE = 'Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/07_Programacao_Backend/'
CONTINUA_DE = {LOG + 'Aula_020/Codigo_Fonte/parecer': LOG + 'Aula_019/Codigo_Fonte/parecer',
               BE + 'Aula_012/Codigo_Fonte/AT05_Modelo_README': BE + 'Aula_012/Material_do_Docente/PontoDePartida_Aula11/SA1_CadastroDaOficina'}


def no_repositorio():
    r = subprocess.run(['git', '-c', 'core.quotepath=false', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                       cwd=PROJ, capture_output=True, encoding='utf-8', check=True)
    return {a for a in r.stdout.split('\0') if a and (PROJ / a).exists()}


def sem_blocos(t):
    """O texto sem os blocos de código."""
    return re.sub(r'^\s*(```|~~~).*?^\s*\1[^\n]*$', '', t, flags=re.M | re.S)


def sem_exemplos(t):
    """O texto sem blocos e sem os exemplos de link escritos como código (`![texto](arquivo.png)`), que o GitHub não abre."""
    return re.sub(r'`[^`\n]*`', lambda m: '' if '](' in m.group(0) else m.group(0), sem_blocos(t))


def ancoras(t):
    visto, saida = Counter(), set()
    for m in re.finditer(r'^#{1,6} +(.+?)\s*$', sem_blocos(t), flags=re.M):
        a = ancora(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m.group(1)))
        saida.add(a + (f'-{visto[a]}' if visto[a] else ''))
        visto[a] += 1
    return saida


def normal(p):
    partes = []
    for x in p.parts:
        if x == '..':
            partes.pop()
        elif x != '.':
            partes.append(x)
    return '/'.join(partes)


def main():
    arquivos = no_repositorio()
    pastas = {str(p) for a in arquivos for p in PurePosixPath(a).parents}
    textos = {a: (PROJ / a).read_text(encoding='utf-8-sig') for a in arquivos if a.endswith('.md')}
    erros, total = [], 0
    for a, t in sorted(textos.items()):
        for m in re.finditer(LINK, sem_exemplos(t)):
            alvo = m.group(1)
            if re.match(r'[a-z]+:', alvo):
                continue
            total += 1
            rel, _, frag = alvo.partition('#')
            destino = normal(PurePosixPath(a).parent / unquote(rel)) if rel else a
            anterior = CONTINUA_DE.get(str(PurePosixPath(a).parent))
            if destino not in arquivos and rel and anterior:
                destino = normal(PurePosixPath(anterior) / unquote(rel))
            if destino not in arquivos and destino.rstrip('/') not in pastas:
                erros.append(f'{a}: não encontrei {alvo}')
            elif frag and destino in textos and unquote(frag) not in ancoras(textos[destino]):
                erros.append(f'{a}: não existe o título {alvo}')
    print(f'{len(textos)} páginas, {total} links internos, {len(erros)} erros')
    print('\n'.join(erros))
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())
