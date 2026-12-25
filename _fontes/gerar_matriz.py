# -*- coding: utf-8 -*-
"""Gera a matriz curricular e de rastreabilidade (01_Analise_Curricular) e as referências do Plano (06_Referencias).

Executar sem -I. Todas as linhas trazem a página do Plano de Curso de onde a informação foi transcrita.
"""
from datetime import date
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill

import divergencias as dv
import plano_oficial as po
import propostas as pr
from estilo import F_NEGRITO, F_NORMAL, FMT_HORAS, RAIZ, novo_wb, salvar, tabela, texto

EM = po.carregar_ementas()
UCS = po.UCS


def pagina_recomendacoes():
    """Página em que começa o bloco "Recomendações Metodológicas" de cada UC (texto extraído do PDF)."""
    import re
    pag, res = None, {}
    for linha in (po.PASTA / 'extracao' / 'plano_paginas.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'===== PDF (\d+)', linha)
        if m:
            pag = int(m.group(1))
        elif linha.startswith('Recomendações Metodológicas'):
            for u in UCS:
                e = EM[u[0]]
                if e['pagina_inicial'] <= pag <= e['pagina_final'] and u[0] not in res:
                    res[u[0]] = pag
    return res


PAG_REC = pagina_recomendacoes()
VERDE, VERM = PatternFill('solid', fgColor='D1FADF'), PatternFill('solid', fgColor='FEE4E2')


def uso():
    """Para cada capacidade (id) e conhecimento (UC, código) das UCs com plano aprovado: SAs e aulas em que aparece."""
    cap, con, criterios = {}, {}, {}
    for uc in pr.aprovados():
        for s in pr.sas(uc):
            for c in s['todas_capacidades']:
                cap.setdefault(c, [set(), set()])[0].add(s['id'])
            for k in s['todos_conhecimentos']:
                con.setdefault((uc, k), [set(), set()])[0].add(s['id'])
            for i, (_, caps, _) in enumerate(s['criterios'], start=1):
                for c in caps:
                    criterios.setdefault(c, []).append(f"{s['id']}-CR{i:02d}")
        for a in pr.aulas(uc):
            for c in a[3]:
                cap.setdefault(c, [set(), set()])[1].add(a[0])
            for k in a[4]:
                con.setdefault((uc, k), [set(), set()])[1].add(a[0])
    fmt = lambda v: (', '.join(sorted(v[0])), ', '.join(f'A{n:02d}' for n in sorted(v[1]))) if v else ('', '')
    return cap, con, criterios, fmt


def ok_formula(ws, faixa):
    ws.conditional_formatting.add(faixa, CellIsRule(operator='equal', formula=['"OK"'], fill=VERDE))
    ws.conditional_formatting.add(faixa, CellIsRule(operator='equal', formula=['"DIVERGENTE"'], fill=VERM))


def gerar():
    wb = novo_wb()
    cap_uso, con_uso, crit_uso, fmt = uso()
    planos = pr.aprovados()

    ws = wb.create_sheet('LEIA-ME')
    texto(ws, [
        ('t', 'Matriz curricular e de rastreabilidade — Técnico em Desenvolvimento de Sistemas'),
        ('b', 'STATUS: Aguardando validação da coordenação técnica e pedagógica.'),
        '',
        'Fonte principal: Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023), aqui "PC". A '
        'coluna Pagina indica a página impressa (igual à página do PDF; a p. 23 não tem número impresso).',
        'Capacidades, conhecimentos, objetivos, ambientes e referências foram extraídos do PDF por posição na página '
        '(_fontes/extrair_ementas.py) e conferidos por contagem. Nada foi reescrito ou resumido.',
        '',
        ('s', 'Categorias usadas (briefing, seção 3)'),
        'Oficial — transcrito do Plano de Curso. Proposta — decisão da equipe que precisa de validação. '
        'Orientação MSEP — regra metodológica da MSEP (2019).',
        '',
        ('s', 'Identificadores'),
        'Capacidade: <UC>-CB nn (básica), <UC>-CT nn (técnica), <UC>-CS nn (socioemocional); o número é o da ementa. '
        'Exemplo: LOG-CB04 = capacidade básica 4 de LOG.',
        'Conhecimento: <UC>-K<código da ementa>. Exemplo: LOG-K3.4.2.',
        '',
        ('s', 'Abas'),
        'UCs; Modulos; Carga_Horaria_3S e Carga_Horaria_4S (com conferência por fórmula); Perfil_Profissional; '
        'Socioemocionais_Perfil; Capacidades; Conhecimentos; Rastreabilidade_UC_Subfuncao (PROPOSTA); '
        ', '.join(f'Rastreabilidade_{u}' for u in planos) + ' (capacidade → SA → aula → critério); Ambientes_Recomendacoes; Referencias; '
        'Divergencias; Pendencias.',
        ('n', f'Gerado por _fontes/gerar_matriz.py em {date.today():%d/%m/%Y}.'),
    ])

    # UCs
    ws = wb.create_sheet('UCs')
    reg = []
    for s, ordem, nome, mod, ch, pasta in UCS:
        e = EM[s]
        nb = sum(1 for c in e['capacidades'] if c['tipo'] != 'Socioemocional')
        ns = sum(1 for c in e['capacidades'] if c['tipo'] == 'Socioemocional')
        tipo = sorted({c['tipo'] for c in e['capacidades'] if c['tipo'] != 'Socioemocional'})
        reg.append([s, ordem, nome, mod, po.MODULO_COD[mod], ch, f"{e['pagina_inicial']}-{e['pagina_final']}",
                    e['objetivo'], e['pagina_objetivo'], ', '.join(tipo), nb, ns, len(e['conhecimentos']),
                    len(e['ref_basicas']), len(e['ref_complementares']), 'Oficial (PC p. 22 e ementa)'])
    cab = ['SiglaUC', 'Ordem', 'UnidadeCurricular', 'Modulo', 'CodModulo', 'CargaHoraria', 'PaginasEmenta',
           'Objetivo', 'PaginaObjetivo', 'TipoCapacidades', 'QtdCapacidadesBasicasTecnicas',
           'QtdCapacidadesSocioemocionais', 'QtdConhecimentos', 'QtdRefBasicas', 'QtdRefComplementares', 'Categoria']
    fim = tabela(ws, cab, reg, 'tbUCs', larguras={'UnidadeCurricular': 36, 'Objetivo': 70, 'Categoria': 26},
                 quebra=('Objetivo',))
    ws.cell(row=fim + 2, column=1, value='Total').font = F_NEGRITO
    ws.cell(row=fim + 2, column=6, value=f'=SUM(F2:F{fim})').font = F_NEGRITO
    ws.cell(row=fim + 3, column=1, value='Conferência com a carga do curso (1.200 h, PC p. 4)').font = F_NORMAL
    ws.cell(row=fim + 3, column=6, value=f'=IF(F{fim + 2}=1200,"OK","DIVERGENTE")')
    ok_formula(ws, f'F{fim + 3}')

    # Módulos
    ws = wb.create_sheet('Modulos')
    reg = [[cod, nome, ch, f'=SUMIFS(UCs!$F:$F,UCs!$E:$E,A{i})', f'=IF(D{i}=C{i},"OK","DIVERGENTE")',
            ', '.join(u[0] for u in UCS if po.MODULO_COD[u[3]] == cod), orig]
           for i, (cod, nome, ch, _, orig) in enumerate(po.MODULOS, start=2)]
    fim = tabela(ws, ['CodModulo', 'Modulo', 'CargaDeclarada', 'SomaUCs', 'Situacao', 'UCs (itinerário PC p. 22)',
                      'Origem'], reg, 'tbModulos', larguras={'Modulo': 22, 'UCs (itinerário PC p. 22)': 36,
                                                              'Origem': 60})
    ok_formula(ws, f'E2:E{fim}')
    ws.cell(row=fim + 2, column=1, value='Ver DIV-01: a p. 26 coloca IoT no Específico II; com essa leitura o '
                                         'Específico I somaria 645 h e o Específico II 255 h.').font = F_NORMAL

    # Carga horária 3S
    ws = wb.create_sheet('Carga_Horaria_3S')
    cab = ['SiglaUC', 'S1_Presencial', 'S1_NaoPresencial', 'S2_Presencial', 'S2_NaoPresencial', 'S3_Presencial',
           'S3_NaoPresencial', 'TotalQuadro', 'CargaItinerario', 'Situacao']
    reg = []
    for i, u in enumerate(UCS, start=2):
        q = po.QUADRO_3S[u[0]]
        linha = [u[0]]
        for sem in (1, 2, 3):
            p, n = q.get(sem, (0, 0))
            linha += [p, n]
        linha += [f'=SUM(B{i}:G{i})', u[4], f'=IF(H{i}=I{i},"OK","DIVERGENTE")']
        reg.append(linha)
    fim = tabela(ws, cab, reg, 'tbCH3S')
    ok_formula(ws, f'J2:J{fim}')
    r = fim + 1
    ws.cell(row=r, column=1, value='Soma').font = F_NEGRITO
    for c in 'BCDEFGHI':
        ws[f'{c}{r}'] = f'=SUM({c}2:{c}{fim})'
        ws[f'{c}{r}'].font = F_NEGRITO
    ws.cell(row=r + 1, column=1, value='Quadro PC p. 23').font = F_NORMAL
    for j, sem in enumerate((1, 2, 3)):
        ws.cell(row=r + 1, column=2 + 2 * j, value=po.TOTAIS_3S[sem][0])
        ws.cell(row=r + 1, column=3 + 2 * j, value=po.TOTAIS_3S[sem][1])
    ws.cell(row=r + 1, column=8, value=1200)
    ws.cell(row=r + 2, column=1, value='Conferência').font = F_NEGRITO
    for c in 'BCDEFGH':
        ws[f'{c}{r + 2}'] = f'=IF({c}{r}={c}{r + 1},"OK","DIVERGENTE")'
    ok_formula(ws, f'B{r + 2}:H{r + 2}')
    ws.cell(row=r + 4, column=1, value='Fonte: PC p. 23 (quadro em 3 semestres: 400 h por semestre = 375 h '
                                       'presenciais + 25 h não presenciais).').font = F_NORMAL

    # Carga horária 4S
    ws = wb.create_sheet('Carga_Horaria_4S')
    cab = ['SiglaUC', 'S1', 'S2', 'S3', 'S4', 'TotalQuadro', 'CargaItinerario', 'Situacao']
    reg = []
    for i, u in enumerate(UCS, start=2):
        q = po.QUADRO_4S[u[0]]
        reg.append([u[0]] + [q.get(s, 0) for s in (1, 2, 3, 4)] + [f'=SUM(B{i}:E{i})', u[4],
                                                                   f'=IF(F{i}=G{i},"OK","DIVERGENTE")'])
    fim = tabela(ws, cab, reg, 'tbCH4S')
    ok_formula(ws, f'H2:H{fim}')
    r = fim + 1
    ws.cell(row=r, column=1, value='Soma').font = F_NEGRITO
    for c in 'BCDEFG':
        ws[f'{c}{r}'] = f'=SUM({c}2:{c}{fim})'
    ws.cell(row=r + 1, column=1, value='Quadro PC p. 24').font = F_NORMAL
    for j, sem in enumerate((1, 2, 3, 4)):
        ws.cell(row=r + 1, column=2 + j, value=po.TOTAIS_4S[sem])
    ws.cell(row=r + 1, column=6, value=1200)
    ws.cell(row=r + 2, column=1, value='Conferência').font = F_NEGRITO
    for c in 'BCDEF':
        ws[f'{c}{r + 2}'] = f'=IF({c}{r}={c}{r + 1},"OK","DIVERGENTE")'
    ok_formula(ws, f'B{r + 2}:F{r + 2}')
    ws.cell(row=r + 4, column=1, value='Fonte: PC p. 24 (quadro em 4 semestres: 300 h por semestre, sem divisão '
                                       'presencial/não presencial).').font = F_NORMAL

    # Perfil profissional
    ws = wb.create_sheet('Perfil_Profissional')
    reg = [['Competência geral', '', '', po.CURSO['CompetenciaGeral'], 13]]
    for f, txt, pg in po.FUNCOES:
        reg.append(['Função', f, '', txt, pg])
    for cod, f, txt, pg, padroes in po.SUBFUNCOES:
        reg.append(['Subfunção', f, cod, txt, pg])
        for pc, pt, pp in padroes:
            reg.append(['Padrão de desempenho', f, pc, pt, pp])
    tabela(ws, ['Nivel', 'Funcao', 'Codigo', 'Texto', 'Pagina'], reg, 'tbPerfil', larguras={'Texto': 100},
           quebra=('Texto',))

    ws = wb.create_sheet('Socioemocionais_Perfil')
    tabela(ws, ['Ordem', 'CompetenciaSocioemocional', 'Pagina'],
           [[i, c, 21] for i, c in enumerate(po.SOCIOEMOCIONAIS_PERFIL, start=1)], 'tbSocioPerfil',
           larguras={'CompetenciaSocioemocional': 45})

    # Capacidades
    ws = wb.create_sheet('Capacidades')
    reg = []
    for u in UCS:
        for c in EM[u[0]]['capacidades']:
            idc = po.id_capacidade(u[0], c)
            sas, aulas = fmt(cap_uso.get(idc))
            reg.append([idc, u[0], c['tipo'], int(c['numero']), c['texto'], c['pagina'], sas, aulas,
                        ', '.join(crit_uso.get(idc, [])),
                        'Coberta na proposta' if sas else (
                            'SEM COBERTURA' if u[0] in planos else 'Plano de ensino não elaborado')])
    fim = tabela(ws, ['IdCapacidade', 'SiglaUC', 'Tipo', 'Numero', 'Capacidade', 'Pagina', 'SAs (proposta)',
                      'Aulas (proposta)', 'Criterios (proposta)', 'SituacaoCobertura'], reg, 'tbCapacidades',
                 larguras={'Capacidade': 70, 'SAs (proposta)': 22, 'Aulas (proposta)': 30,
                           'Criterios (proposta)': 34, 'SituacaoCobertura': 26}, quebra=('Capacidade',))

    # Conhecimentos
    ws = wb.create_sheet('Conhecimentos')
    reg = []
    for u in UCS:
        for k in EM[u[0]]['conhecimentos']:
            sas, aulas = fmt(con_uso.get((u[0], k['codigo'])))
            pai = k['codigo'].rsplit('.', 1)[0] if '.' in k['codigo'] else ''
            reg.append([po.id_conhecimento(u[0], k), u[0], k['codigo'], k['nivel'],
                        po.id_conhecimento(u[0], {'codigo': pai}) if pai else '', k['texto'], k['pagina'], sas, aulas,
                        'Coberto na proposta' if sas else (
                            'SEM COBERTURA' if u[0] in planos else 'Plano de ensino não elaborado')])
    tabela(ws, ['IdConhecimento', 'SiglaUC', 'Codigo', 'Nivel', 'IdConhecimentoPai', 'Conhecimento', 'Pagina',
                'SAs (proposta)', 'Aulas (proposta)', 'SituacaoCobertura'], reg, 'tbConhecimentos',
           larguras={'Conhecimento': 60, 'IdConhecimentoPai': 16, 'SAs (proposta)': 22, 'Aulas (proposta)': 30,
                     'SituacaoCobertura': 26})

    # Rastreabilidade UC × subfunção (proposta)
    ws = wb.create_sheet('Rastreabilidade_UC_Subfuncao')
    sub = {s[0]: s for s in po.SUBFUNCOES}
    reg = []
    for u in UCS:
        for cod, just in po.UC_SUBFUNCAO_PROPOSTA[u[0]]:
            reg.append([u[0], u[3], sub[cod][1], cod, sub[cod][2], sub[cod][3], just,
                        'Proposta da equipe (o Plano relaciona só módulos e funções, p. 25-26)',
                        'Aguardando validação'])
    tabela(ws, ['SiglaUC', 'Modulo', 'Funcao', 'Subfuncao', 'TextoSubfuncao', 'PaginaSubfuncao', 'Justificativa',
                'Categoria', 'Situacao'], reg, 'tbUCSubfuncao',
           larguras={'TextoSubfuncao': 42, 'Justificativa': 60, 'Categoria': 44, 'Situacao': 22}, quebra=('Justificativa',))

    # Rastreabilidade de cada UC com plano aprovado: capacidade → SA → aula → critério → instrumento
    for uc in planos:
        ws = wb.create_sheet(f'Rastreabilidade_{uc}')
        reg = []
        for s in pr.sas(uc):
            for i, (tipo, caps, txt) in enumerate(s['criterios'], start=1):
                for c in caps:
                    aulas = sorted(a[0] for a in pr.aulas(uc) if a[1] == s['id'] and c in a[3])
                    reg.append([c, s['id'], s['titulo'], s['estrategia'], ', '.join(f'A{n:02d}' for n in aulas),
                                f"{s['id']}-CR{i:02d}", 'Dicotômico' if tipo == 'D' else 'Gradual (rubrica)', txt,
                                '; '.join(s['instrumentos']), 'Proposta'])
        tabela(ws, ['IdCapacidade', 'IdSA', 'TituloSA', 'Estrategia', 'Aulas', 'IdCriterio', 'TipoCriterio', 'Criterio',
                    'Instrumentos', 'Categoria'], reg, f'tbRastreabilidade{uc}',
               larguras={'TituloSA': 36, 'Criterio': 70, 'Instrumentos': 60, 'Aulas': 24}, quebra=('Criterio',))

    # Ambientes e recomendações
    ws = wb.create_sheet('Ambientes_Recomendacoes')
    reg = []
    for u in UCS:
        e = EM[u[0]]
        for a in e['ambiente']:
            reg.append([u[0], 'Ambiente pedagógico', a['texto'], a['pagina']])
        if e['recomendacoes']:
            reg.append([u[0], 'Recomendações metodológicas', e['recomendacoes'], PAG_REC.get(u[0])])
    tabela(ws, ['SiglaUC', 'Tipo', 'Texto', 'Pagina'], reg, 'tbAmbientes', larguras={'Texto': 110},
           quebra=('Texto',))

    # Referências
    ws = wb.create_sheet('Referencias')
    reg = []
    for u in UCS:
        e = EM[u[0]]
        for tipo, lista in (('Básica', e['ref_basicas']), ('Complementar', e['ref_complementares'])):
            for i, r in enumerate(lista, start=1):
                reg.append([f"{u[0]}-REF-{'B' if tipo == 'Básica' else 'C'}{i:02d}", u[0], tipo, r['texto'],
                            r['pagina'], 'Verificar disponibilidade na biblioteca e edição atual'])
    tabela(ws, ['IdReferencia', 'SiglaUC', 'Tipo', 'Referencia', 'Pagina', 'Verificacao'], reg, 'tbReferencias',
           larguras={'Referencia': 100, 'Verificacao': 44}, quebra=('Referencia',))

    ws = wb.create_sheet('Divergencias')
    tabela(ws, ['Id', 'Tema', 'Descricao', 'Fontes', 'Impacto', 'EncaminhamentoProposto', 'Situacao'],
           [list(d) for d in dv.DIVERGENCIAS], 'tbDivergencias',
           larguras={'Tema': 30, 'Descricao': 70, 'Fontes': 22, 'Impacto': 50, 'EncaminhamentoProposto': 60,
                     'Situacao': 20}, quebra=('Descricao', 'Impacto', 'EncaminhamentoProposto', 'Tema'))
    ws = wb.create_sheet('Pendencias')
    tabela(ws, ['Id', 'Informacao', 'Necessaria para', 'Quem fornece', 'Impacto se faltar', 'Situacao'],
           [list(p) + [dv.situacao_pendencia(p[0])] for p in dv.PENDENCIAS], 'tbPendencias',
           larguras={'Informacao': 60, 'Necessaria para': 44, 'Quem fornece': 24, 'Impacto se faltar': 40, 'Situacao': 36},
           quebra=('Informacao', 'Necessaria para', 'Situacao'))

    destino = salvar(wb, RAIZ / '01_Analise_Curricular' / 'Matriz_Curricular_e_Rastreabilidade.xlsx')
    return destino


def referencias_md():
    linhas = ['# Referências bibliográficas previstas no Plano de Curso', '',
              'Transcritas das ementas do *Plano de Curso Técnico em Desenvolvimento de Sistemas* (SENAI-SP, 2023). '
              'A página indicada é a do Plano. A existência, a edição atual e a disponibilidade na biblioteca da '
              'unidade **ainda não foram verificadas** (pendência PEN-12).', '',
              'Referências técnicas complementares (documentação oficial das ferramentas) estão em '
              '`Referencias_Tecnicas.md`.', '']
    for u in UCS:
        e = EM[u[0]]
        linhas += [f'## {u[2]} ({u[0]}) — PC p. {e["pagina_referencias"]}', '']
        for tipo, lista in (('Básicas', e['ref_basicas']), ('Complementares', e['ref_complementares'])):
            linhas.append(f'**{tipo}**')
            linhas.append('')
            for r in lista:
                linhas.append(f'- {r["texto"]} *(PC p. {r["pagina"]})*')
            linhas.append('')
    destino = RAIZ / '06_Referencias' / 'Referencias_Plano_de_Curso.md'
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text('\n'.join(linhas), encoding='utf-8')
    return destino


if __name__ == '__main__':
    print(gerar().name)
    print(referencias_md().name)
