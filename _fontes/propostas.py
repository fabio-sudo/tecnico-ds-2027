# -*- coding: utf-8 -*-
"""Planos de ensino aprovados, todos com o mesmo formato, para o cronograma, a matriz e a base do Power BI.

Uma unidade curricular só entra aqui depois que o docente responsável aprova o plano de ensino dela (APROVACAO_PLANO
preenchido em proposta_<uc>.py). Enquanto isso, o cronograma mostra "A definir no plano de ensino da UC".
"""
from datetime import date

import plano_oficial as po
import proposta_be as pb
import proposta_log as pl

PLANOS = {'LOG': pl, 'BE': pb}
EM = po.carregar_ementas()


def aprovados():
    """{sigla: módulo da proposta}, na ordem oficial das UCs."""
    return {u[0]: PLANOS[u[0]] for u in po.UCS if u[0] in PLANOS and PLANOS[u[0]].APROVACAO_PLANO}


def data_aprovacao(uc):
    return date(*PLANOS[uc].APROVACAO_PLANO['data'])


def producao(uc):
    return PLANOS[uc].PRODUCAO_AULAS


def nao_presenciais(uc, semestre=None):
    return [n for n in getattr(PLANOS[uc], 'NAO_PRESENCIAIS', []) if semestre in (None, n['semestre'])]


def _sa(uc, s):
    """SA no formato comum: horas totais e listas completas de capacidades e de conhecimentos."""
    if uc == 'LOG':
        cap, con, horas = s['capacidades'] + s['socio'], s['conhecimentos'], s['horas']
    else:
        m = PLANOS[uc]
        cap = m.capacidades(s, 'CT') + m.capacidades(s, 'CB') + m.capacidades(s, 'CS')
        con = m.conhecimentos(s, [k['codigo'] for k in EM[uc]['conhecimentos']])
        horas = sum(m.horas(s))
    return dict(s, uc=uc, todas_capacidades=cap, todos_conhecimentos=con, horas_totais=horas)


def sas(uc):
    return [_sa(uc, s) for s in PLANOS[uc].SAS]


def aulas(uc):
    """Tuplas (nº, SA, tema, capacidades, conhecimentos, estratégias, atividade, entregável, avaliação, complexidade)."""
    return PLANOS[uc].AULAS


def aula(uc, n):
    return next(a for a in aulas(uc) if a[0] == n)


def codigo(uc, n):
    return f'{uc}-A{n:03d}'


if __name__ == '__main__':
    for uc in aprovados():
        s = sas(uc)
        print(uc, f'{len(s)} SAs, {len(aulas(uc))} aulas, {sum(x["horas_totais"] for x in s):g} h,',
              f'{len(producao(uc))} aulas produzidas')
