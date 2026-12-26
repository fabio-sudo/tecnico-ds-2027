# -*- coding: utf-8 -*-
"""Confere se as telas (blocos ```text) e os arquivos (blocos ```json) dos materiais de uma aula de Back-End saíram mesmo dos programas testados.

Uso: python confere_textos_be.py Aula_002 build/be_a002/execucoes.json
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1] / 'Planejamento_Tecnico_DS' / '04_Unidades_Curriculares_AULAS' / '07_Programacao_Backend'


def sem_relogio(texto):
    """A hora de cada pedido e os milissegundos mudam a cada execução: saem dos dois lados da comparação."""
    return re.sub(r'after \d+ ms', 'after N ms', re.sub(r'\b\d\d:\d\d:\d\d\b', 'HH:MM:SS', texto))


def main():
    dados = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
    telas = [e['tela'].rstrip() + '\n' + '\n'.join(e['erro']) for p in dados['programas'].values() for e in p['execucoes']]
    telas += [p['saida'] for p in dados.get('roteiro', [])]
    telas += [a or '' for p in dados['programas'].values() for e in p['execucoes'] for a in e.get('arquivos', {}).values()]
    telas += list(dados.get('entregues', {}).values())   # arquivos entregues prontos, que nenhum programa grava
    telas = [sem_relogio(t) for t in telas]
    linhas = {l.rstrip() for t in telas for l in t.splitlines()}
    fora = total = 0
    for md in sorted((RAIZ / sys.argv[1]).rglob('*.md')):
        for bloco in re.findall(r'```(?:text|json)\n(.*?)```', md.read_text(encoding='utf-8'), re.S):
            total += 1
            b = sem_relogio(bloco.strip('\n'))
            if any(b in t for t in telas):
                continue
            faltam = [l for l in b.splitlines() if l.strip() and not l.startswith('> ') and l.rstrip() not in linhas]
            if faltam:
                fora += 1
                print(f'{md.name}: não está nas execuções:', *faltam, sep='\n    ')
    print(f'{total} telas conferidas, {fora} com linha que não veio das execuções')


if __name__ == '__main__':
    main()
