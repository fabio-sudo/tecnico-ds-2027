"""Extrai do Plano de Curso (SENAI-SP, 2023) a ementa de cada unidade curricular, com a página de cada item.

Lê o PDF por posição: na tabela da ementa, a coluna da esquerda (x < 300) traz as capacidades e a da
direita traz os conhecimentos. Grava _fontes/extracao/ementas.json.

Uso: python extrair_ementas.py
"""
import json
import re
from pathlib import Path

import pymupdf

RAIZ = Path(__file__).resolve().parent.parent
PDF = RAIZ / 'PC CT DESENVOLVIMENTO DE SISTEMAS_2023_FINAL.PDF'
SAIDA = RAIZ / '_fontes' / 'extracao' / 'ementas.json'
PRIMEIRA, ULTIMA = 29, 64          # páginas da "d) Ementa de Conteúdos Formativos"
COLUNA = 306                        # x que separa capacidades (esq., até ~302) de conhecimentos (dir., a partir de 310)
ITEM = re.compile(r'^(\d+(?:\.\d+)*)\.?\s+(.*)$')

SIGLAS = {
    'LÓGICA DE PROGRAMAÇÃO E ALGORITMOS': 'LOG', 'LEVANTAMENTO DE REQUISITOS': 'REQ',
    'ARQUITETURA DE REDES COM IOT': 'RED', 'SISTEMAS OPERACIONAIS': 'SO', 'BANCO DE DADOS': 'BD',
    'LINGUAGEM DE MARCAÇÃO': 'MAR', 'PROGRAMAÇÃO BACK-END': 'BE', 'PROGRAMAÇÃO FRONT-END': 'FE',
    'PROGRAMAÇÃO PARA DISPOSITIVOS MÓVEIS': 'MOB', 'INTERNET DAS COISAS': 'IOT',
    'TESTE DE SOFTWARE': 'TST', 'PROJETOS DE SOFTWARE': 'PRJ',
}


def limpa(t):
    return re.sub(r'\s+', ' ', t.replace('–', '-').replace('—', '-')).strip()


def linhas_da_pagina(pagina):
    """Devolve (y, x, texto) por linha visual e por coluna.

    O texto justificado do PDF quebra uma linha em vários pedaços com y quase igual; os pedaços de uma
    mesma linha visual (diferença de y até 3 pt) são unidos na ordem de x, separadamente em cada coluna.
    """
    pecas = []
    for b in pagina.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if not t:
                continue
            x0, y0 = l['bbox'][0], l['bbox'][1]
            if y0 < 60 or y0 > 780:     # cabeçalho e rodapé
                continue
            pecas.append((y0, x0, t))
    pecas.sort()
    linhas, atual = [], []
    for y, x, t in pecas:
        if atual and y - atual[0][0] > 3:
            linhas.append(atual)
            atual = []
        atual.append((y, x, t))
    if atual:
        linhas.append(atual)
    out = []
    for linha in linhas:
        y = min(p[0] for p in linha)
        for lado in (0, 1):
            ps = sorted((p for p in linha if (p[1] >= COLUNA) == bool(lado)), key=lambda p: p[1])
            if not ps:
                continue
            # o marcador (•) fica isolado para continuar abrindo itens novos
            if ps[0][2] in ('\u2022', '\uf0b7'):
                out.append((round(y, 1), round(ps[0][1], 1), ps[0][2]))
                ps = ps[1:]
            if ps:
                out.append((round(y, 1), round(ps[0][1], 1), ' '.join(p[2] for p in ps)))
    return out


def main():
    doc = pymupdf.open(PDF)
    ucs, uc, modulo = [], None, None
    estado = None              # 'pre' | 'tabela' | 'pos'
    secao_pos = None
    tipo_cap = None
    marcador = False
    for pn in range(PRIMEIRA, ULTIMA + 1):
        for y, x, t in linhas_da_pagina(doc[pn - 1]):
            tt = limpa(t)
            up = tt.upper()
            if tt in ('\u2022', '\uf0b7', '-'):
                marcador = True
                continue
            if up.startswith('E) ORGANIZAÇÃO DE TURMAS'):
                estado = 'fim'
                break
            if up.startswith('MÓDULO ') and len(tt) < 30:
                modulo = up.title().replace('Ii', 'II').replace(' I', ' I').replace('Específico I', 'Específico I')
                continue
            m = re.match(r'UNIDADE CURRICULAR:\s*(.+?)\s*-+\s*(\d+)\s*h', tt, re.I)
            if m:
                nome = limpa(m.group(1)).upper()
                if uc is None or uc['nome_maiusculo'] != nome:
                    uc = {'sigla': SIGLAS.get(nome, '?'), 'nome_maiusculo': nome, 'nome': '', 'modulo': modulo,
                          'carga_horaria': int(m.group(2)), 'pagina_inicial': pn, 'pagina_final': pn,
                          'objetivo': '', 'pagina_objetivo': None, 'capacidades': [], 'conhecimentos': [],
                          'recomendacoes': '', 'ambiente': [], 'ref_basicas': [], 'ref_complementares': [],
                          'pagina_referencias': None}
                    ucs.append(uc)
                    estado, secao_pos, tipo_cap = 'pre', None, None
                uc['pagina_final'] = pn
                continue
            if uc is None or estado == 'fim':
                continue
            uc['pagina_final'] = pn
            if estado == 'pre':
                if up.startswith('OBJETIVO'):
                    uc['objetivo'] = re.sub(r'^Objetivo:\s*', '', tt, flags=re.I)
                    uc['pagina_objetivo'] = pn
                elif up.startswith('COMPETÊNCIAS ESPECÍFICAS'):
                    estado = 'tabela'
                elif uc['objetivo']:
                    uc['objetivo'] += ' ' + tt
                continue
            if estado == 'tabela':
                if x < COLUNA and re.match(r'(RECOMENDAÇÕES METODOLÓGICAS|AMBIENTE PEDAGÓGICO|REFERÊNCIAS)', up):
                    estado = 'pos'
                else:
                    if x < COLUNA:
                        if up.startswith('CAPACIDADES SOCIOEMOCIONAIS'):
                            tipo_cap = 'Socioemocional'; continue
                        if up.startswith('CAPACIDADES TÉCNICAS'):
                            tipo_cap = 'Técnica'; continue
                        if up.startswith('CAPACIDADES BÁSICAS'):
                            tipo_cap = 'Básica'; continue
                        lista, cod_key = uc['capacidades'], 'numero'
                    else:
                        if up == 'CONHECIMENTOS':
                            continue
                        lista, cod_key = uc['conhecimentos'], 'codigo'
                    mi = ITEM.match(tt)
                    if mi and (x >= COLUNA or re.fullmatch(r'\d+', mi.group(1))):
                        item = {cod_key: mi.group(1), 'texto': mi.group(2), 'pagina': pn}
                        if x < COLUNA:
                            item['tipo'] = tipo_cap
                        else:
                            item['nivel'] = mi.group(1).count('.') + 1
                        lista.append(item)
                    elif lista:
                        lista[-1]['texto'] += ' ' + tt
                    continue
            # estado 'pos'
            if up.startswith('RECOMENDAÇÕES METODOLÓGICAS'):
                secao_pos = 'recomendacoes'
                resto = tt.split(':', 1)[1].strip() if ':' in tt else ''
                if resto:
                    uc['recomendacoes'] += resto + ' '
                continue
            if up.startswith('AMBIENTE PEDAGÓGICO'):
                secao_pos = 'ambiente'; continue
            if up.startswith('REFERÊNCIAS BÁSICAS'):
                secao_pos = 'ref_basicas'; uc['pagina_referencias'] = uc['pagina_referencias'] or pn; continue
            if up.startswith('REFERÊNCIAS COMPLEMENTARES'):
                secao_pos = 'ref_complementares'; continue
            if secao_pos == 'recomendacoes':
                uc['recomendacoes'] += tt + ' '
            elif secao_pos in ('ambiente', 'ref_basicas', 'ref_complementares'):
                lst = uc[secao_pos]
                novo = marcador or not lst     # o marcador (•) abre um item novo
                marcador = False
                if novo:
                    lst.append({'texto': tt, 'pagina': pn})
                else:
                    lst[-1]['texto'] += ' ' + tt
        if estado == 'fim':
            break

    for uc in ucs:
        for k in ('ref_basicas', 'ref_complementares'):    # referências numeradas num só marcador
            separadas = []
            for r in uc[k]:
                texto = limpa(r['texto'])
                partes = re.split(r'\s(?=\d+\.\s+[A-ZÁÉÍÓÚ])', texto) if re.match(r'^1\.\s', texto) else [texto]
                for parte in partes:
                    separadas.append({'texto': re.sub(r'^\d+\.\s+', '', parte), 'pagina': r['pagina']})
            uc[k] = separadas
        uc['objetivo'] = limpa(uc['objetivo'])
        uc['recomendacoes'] = limpa(uc['recomendacoes'])
        for k in ('capacidades', 'conhecimentos', 'ambiente', 'ref_basicas', 'ref_complementares'):
            for it in uc[k]:
                it['texto'] = limpa(it['texto'])
    SAIDA.write_text(json.dumps(ucs, ensure_ascii=False, indent=1), encoding='utf-8')
    for uc in ucs:
        caps = uc['capacidades']
        print(f"{uc['sigla']:4} {uc['carga_horaria']:4}h p.{uc['pagina_inicial']}-{uc['pagina_final']} "
              f"cap={sum(c['tipo'] != 'Socioemocional' for c in caps)} socio={sum(c['tipo'] == 'Socioemocional' for c in caps)} "
              f"conh={len(uc['conhecimentos'])} amb={len(uc['ambiente'])} refB={len(uc['ref_basicas'])} refC={len(uc['ref_complementares'])} mod={uc['modulo']}")


if __name__ == '__main__':
    main()
