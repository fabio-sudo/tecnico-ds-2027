# -*- coding: utf-8 -*-
"""Gera o cronograma mestre preliminar (variante principal 3S/225 min e alternativa 4S/180 min).

Saídas em Planejamento_Tecnico_DS/02_Calendario_e_Cronograma/ e um extrato por UC em
04_Unidades_Curriculares_AULAS/<UC>/Cronograma.xlsx. Executar sem -I (importa os módulos desta pasta).
"""
from datetime import date
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

import calendario as cal
import plano_oficial as po
import propostas as pr
from estilo import (FILL_ENTRADA, FMT_DATA, FMT_HORAS, FMT_INT, F_NEGRITO, F_NORMAL, RAIZ, novo_wb, salvar,
                    tabela, texto)

PASTA_CRONO = RAIZ / '02_Calendario_e_Cronograma'
STATUS_EXECUCAO = ['Prevista', 'Realizada', 'Realizada parcialmente', 'Reprogramada', 'Não realizada']
UC = {u[0]: u for u in po.UCS}
ARQUIVO = {'3S': 'Cronograma_Mestre_DS_3S_225min.xlsx', '4S': 'Cronograma_Alternativo_DS_4S_180min.xlsx'}

COLS_ORIGINAL = ['CodigoEncontro', 'CodigoAula', 'SequenciaUC', 'NumeroAula', 'Variante', 'Semestre',
                 'SemanaLetiva', 'DiaSemana', 'DataPrevista', 'DataSimulada', 'SituacaoData', 'SiglaUC',
                 'UnidadeCurricular', 'Modulo', 'Modalidade', 'Tema', 'HorasPrevistas', 'HorasAcumuladasUC',
                 'HorasAcumuladasCurso', 'IdSA', 'AtividadePrincipal', 'Entregavel', 'Avaliacao', 'Alocacao',
                 'StatusExecucao', 'Observacoes', 'CaminhoMaterial']


def quadro(variante):
    """{semestre: {sigla: (horas presenciais, horas não presenciais)}} conforme o quadro do Plano."""
    q = {}
    if variante['codigo'] == '3S':
        for s, sems in po.QUADRO_3S.items():
            for sem, (p, n) in sems.items():
                q.setdefault(sem, {})[s] = (p, n)
    else:
        for s, sems in po.QUADRO_4S.items():
            for sem, h in sems.items():
                q.setdefault(sem, {})[s] = (h, 0)
    return q


def presenciais(variante):
    dur_h = variante['duracao_min'] / 60
    out = {}
    for sem, ucs in quadro(variante).items():
        out[sem] = {}
        for s, (p, _) in ucs.items():
            n = p / dur_h
            assert abs(n - round(n)) < 1e-9, f'{s} S{sem}: {p} h não é múltiplo de {dur_h} h'
            if p:
                out[sem][s] = int(round(n))
    # ordem estável: a ordem oficial das UCs
    return {sem: {s: d[s] for s in [u[0] for u in po.UCS] if s in d} for sem, d in out.items()}


def dados_aula(uc, numero, variante):
    """SA e dados da aula de uma UC com plano aprovado. Na 3S vêm da proposta; na 4S só a SA (pela carga horária)."""
    if variante['codigo'] == '3S':
        a = pr.aula(uc, numero)
        return a[1], a[2], a[6], a[7], a[8]
    limites, acum = [], 0
    for s in pr.sas(uc):
        acum += s['horas_totais'] * 60
        limites.append((round(acum / variante['duracao_min']), s['id']))
    sa = next(i for lim, i in limites if numero <= lim)
    return sa, 'Conversão da proposta para encontros de 180 min pendente', None, None, None


def montar(variante):
    dur_h = variante['duracao_min'] / 60
    alocacao = cal.alocar(variante, presenciais(variante))
    q, planos = quadro(variante), pr.aprovados()
    linhas, enc, num_uc, seq_uc, acum_uc, acum_curso = [], 0, {}, {}, {}, 0.0
    for sem in sorted(alocacao):
        inicio = variante['semestres'][sem]['inicio']
        ult_data = {}
        for d, s, realocado in alocacao[sem]:
            enc += 1
            num_uc[s] = num_uc.get(s, 0) + 1
            seq_uc[s] = seq_uc.get(s, 0) + 1
            acum_uc[s] = acum_uc.get(s, 0) + dur_h
            acum_curso += dur_h
            ult_data[s] = d
            n = num_uc[s]
            tema, sa, ativ, entreg, aval = 'A definir no plano de ensino da UC', None, None, None, None
            if s in planos:
                sa, tema, ativ, entreg, aval = dados_aula(s, n, variante)
            obs = 'Encontro realocado: o dia da semana já completou a cota da grade.' if realocado else None
            linhas.append([f'ENC-{enc:04d}', f'{s}-A{n:03d}', seq_uc[s], n, variante['codigo'], sem,
                           cal.semana_letiva(inicio, d), cal.DIAS[d.weekday()], None, d, 'Pendente de confirmação',
                           s, UC[s][2], UC[s][3], 'Presencial', tema, dur_h, acum_uc[s], acum_curso, sa, ativ,
                           entreg, aval, 'Realocado' if realocado else 'Grade semanal', 'Prevista', obs,
                           f'04_Unidades_Curriculares_AULAS/{UC[s][5]}/Aula_{n:03d}'])
        # Horas não presenciais: um registro por UC e semestre, com prazo no último encontro presencial da UC.
        np_n = {}
        for s, (_, h_np) in q[sem].items():
            if not h_np:
                continue
            np_n[s] = sum(1 for x in linhas if x[11] == s and x[14] == 'Não presencial') + 1
            seq_uc[s] = seq_uc.get(s, 0) + 1
            acum_uc[s] = acum_uc.get(s, 0) + h_np
            acum_curso += h_np
            nps = pr.nao_presenciais(s, sem) if s in planos and variante['codigo'] == '3S' else []
            assert not nps or sum(x['horas'] for x in nps) == h_np, (s, sem)
            tema_np = ('; '.join(f"{x['id']}: {x['titulo']} ({x['horas']} h)" for x in nps) or
                       'Atividades não presenciais (a definir no plano de ensino)')
            linhas.append([f'ENP-S{sem}-{s}', f'{s}-NP{np_n[s]}', seq_uc[s], None, variante['codigo'], sem, None,
                           None, None, ult_data[s], 'Pendente de confirmação', s, UC[s][2], UC[s][3],
                           'Não presencial', tema_np, float(h_np),
                           acum_uc[s], acum_curso, None, None, None, None, 'Quadro do Plano (p. 23)', 'Prevista',
                           'Data simulada = prazo no último encontro presencial da UC no semestre.' + (
                               ' Prazo de cada atividade: ' + '; '.join(
                                   f"{x['id']}, {x['quando'][0].lower() + x['quando'][1:]}" for x in nps) + '.' if nps else ''),
                           f'04_Unidades_Curriculares_AULAS/{UC[s][5]}/Nao_Presencial'])
    return linhas, alocacao


def resumo_semestres(variante, alocacao):
    res = []
    for sem, lista in alocacao.items():
        ini = variante['semestres'][sem]['inicio']
        nl = [d for d in cal.dias_nao_letivos() if lista[0][0] <= d <= lista[-1][0] and d.weekday() < 5]
        res.append([sem, ini, lista[0][0], lista[-1][0], len(lista), cal.semana_letiva(ini, lista[-1][0]), len(nl),
                    sum(1 for x in lista if x[2])])
    return res


def gerar(variante):
    linhas, alocacao = montar(variante)
    n = len(linhas)
    wb = novo_wb()
    cod = variante['codigo']
    principal = cod == '3S'

    # LEIA-ME
    ws = wb.create_sheet('LEIA-ME')
    texto(ws, [
        ('t', f'Cronograma {"mestre" if principal else "alternativo"} preliminar — Técnico em Desenvolvimento de '
              f'Sistemas ({variante["nome"]})'),
        ('b', 'STATUS: PRELIMINAR — aguardando validação da coordenação e o calendário escolar oficial.' if principal else
              'STATUS: ALTERNATIVA NÃO ADOTADA — o docente definiu a variante de 3 semestres em 15/12/2026. Mantida só '
              'como referência.'),
        '',
        ('s', 'O que é oficial e o que é hipótese'),
        'Oficial: cargas horárias por UC e por semestre (Plano de Curso, p. 22, 23 e 24) e a carga total de 1.200 h '
        '(p. 4).',
        f'Hipótese: encontros de {variante["duracao_min"]} min letivos (intervalo de {variante["intervalo_min"]} min '
        'fora da carga), segunda a sexta, um encontro por dia, uma UC por encontro.',
        'Hipótese: datas de início dos semestres e grade semanal. A coluna DataSimulada NÃO é data oficial; a coluna '
        'DataPrevista fica vazia até o calendário escolar ser recebido (briefing, seção 10).',
        'Feriados considerados: nacionais e estadual (SP) da aba Calendario_Nao_Letivo. Feriados municipais de '
        'Sertãozinho, recessos e eventos da unidade estão pendentes.',
        '',
        ('s', 'Abas'),
        'Parametros — hipóteses da simulação. Grade_Semanal — distribuição proposta dos dias da semana.',
        'Calendario_Nao_Letivo — feriados e pontos facultativos usados (todos com situação "Confirmar").',
        'Cronograma_Original — linha de base do planejamento. Não editar: serve para comparar planejado e realizado.',
        'Cronograma_Atualizado — cópia de trabalho do docente. Colunas em amarelo são de preenchimento.',
        'Validacao_CH — soma das horas por UC e semestre comparada com o Plano de Curso (fórmulas).',
        'Resumo_Semestres — início, fim, encontros e realocações de cada semestre simulado.',
        '',
        ('s', 'Como registrar a execução (Cronograma_Atualizado)'),
        'Exemplo de preenchimento (ilustrativo, não é registro real): DataRealizada 01/02/2027; HorasRealizadas '
        f'{variante["duracao_min"] / 60:.2f}; StatusExecucao Realizada; Observacoes "Turma completou o diagnóstico".',
        'StatusExecucao: Prevista, Realizada, Realizada parcialmente, Reprogramada, Não realizada (lista na célula).',
        'Reprogramação: altere DataPrevista ou DataSimulada no Atualizado e explique em MotivoAlteracao. O Original '
        'não muda.',
        'O status de execução é diferente do status de produção dos materiais (base do Power BI, FatoMateriais).',
        '',
        ('s', 'Fontes'),
        'Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023): p. 4, 22, 23, 24.',
        'Planos de ensino aprovados (03_Planos_de_Ensino) — temas e SAs das aulas de ' + ' e '.join(pr.aprovados()) + '.',
        ('n', f'Gerado por _fontes/gerar_cronograma.py em {date.today():%d/%m/%Y}.'),
    ])

    # Parâmetros
    ws = wb.create_sheet('Parametros')
    par = [
        ['Variante', variante['nome'], 'Plano de Curso p. 23 (3S) e p. 24 (4S)', variante['situacao']],
        ['Duração letiva do encontro (min)', variante['duracao_min'], 'Hipótese: horas do quadro ÷ 100 encontros',
         'Adotada como base em 15/12/2026; horário real a confirmar' if principal else 'Pendente'],
        ['Intervalo (min, fora da carga horária)', variante['intervalo_min'], 'Hipótese', 'Pendente'],
        ['Encontros por semestre', 100, 'Hipótese: 20 semanas × 5 dias', 'Pendente'],
        ['Dias de aula', 'Segunda a sexta', 'Hipótese', 'Pendente'],
        ['Carga horária total do curso (h)', 1200, 'Plano de Curso p. 4 e p. 22', 'Oficial'],
    ]
    for sem, cfg in variante['semestres'].items():
        par.append([f'Início simulado do {sem}º semestre', cfg['inicio'], 'Hipótese (não é data oficial)',
                    'Pendente'])
    tabela(ws, ['Parametro', 'Valor', 'Origem', 'Situacao'], par, f'tbParametros{cod}',
           formatos={'Valor': 'General'}, larguras={'Parametro': 40, 'Valor': 22, 'Origem': 48, 'Situacao': 30})
    for r in range(2, len(par) + 2):
        if isinstance(ws.cell(row=r, column=2).value, date):
            ws.cell(row=r, column=2).number_format = FMT_DATA

    # Grade semanal
    ws = wb.create_sheet('Grade_Semanal')
    gr = []
    for sem, cfg in variante['semestres'].items():
        for dia, blocos in cfg['grade'].items():
            for ordem, (s, qtd) in enumerate(blocos, start=1):
                gr.append([sem, cal.DIAS[dia], ordem, s, UC[s][2], qtd, qtd * variante['duracao_min'] / 60])
    tabela(ws, ['Semestre', 'DiaSemana', 'OrdemNoDia', 'SiglaUC', 'UnidadeCurricular', 'Encontros', 'Horas'], gr,
           f'tbGrade{cod}', formatos={'Horas': FMT_HORAS}, larguras={'UnidadeCurricular': 40})

    # Calendário não letivo
    ws = wb.create_sheet('Calendario_Nao_Letivo')
    nl = [[d, cal.DIAS[d.weekday()] if d.weekday() < 5 else '', desc, tipo, fund, sit]
          for d, desc, tipo, fund, sit in cal.NAO_LETIVOS]
    fim = tabela(ws, ['Data', 'DiaSemana', 'Descricao', 'Tipo', 'Fundamento', 'Situacao'], nl, 'tbNaoLetivo',
                 formatos={'Data': FMT_DATA}, entrada=('Situacao',),
                 larguras={'Descricao': 42, 'Tipo': 32, 'Fundamento': 36, 'Situacao': 14})
    r = fim + 2
    ws.cell(row=r, column=1, value='Pendências do calendário').font = F_NEGRITO
    for i, p in enumerate(cal.PENDENTES_CALENDARIO, start=1):
        ws.cell(row=r + i, column=1, value=f'• {p}').font = F_NORMAL
    r += len(cal.PENDENTES_CALENDARIO) + 2
    ws.cell(row=r, column=1, value='Datas em fim de semana (sem efeito na simulação)').font = F_NEGRITO
    for i, (d, desc) in enumerate(cal.NAO_LETIVOS_FIM_DE_SEMANA, start=1):
        ws.cell(row=r + i, column=1, value=d).number_format = FMT_DATA
        ws.cell(row=r + i, column=3, value=desc).font = F_NORMAL

    fmt = {'DataPrevista': FMT_DATA, 'DataSimulada': FMT_DATA, 'HorasPrevistas': FMT_HORAS,
           'HorasAcumuladasUC': FMT_HORAS, 'HorasAcumuladasCurso': FMT_HORAS, 'SequenciaUC': FMT_INT}
    larg = {'UnidadeCurricular': 34, 'Tema': 46, 'AtividadePrincipal': 46, 'Entregavel': 34, 'Avaliacao': 30,
            'Observacoes': 40, 'CaminhoMaterial': 52, 'Modulo': 20, 'SituacaoData': 22, 'DataPrevista': 13,
            'DataSimulada': 13, 'CodigoEncontro': 15, 'CodigoAula': 12}

    # Original
    ws = wb.create_sheet('Cronograma_Original')
    tabela(ws, COLS_ORIGINAL, linhas, f'tbCronogramaOriginal{cod}', formatos=fmt, larguras=larg)
    ws.sheet_properties.tabColor = '0B4F9C'

    # Atualizado: mesmas colunas de planejamento + execução
    ws = wb.create_sheet('Cronograma_Atualizado')
    cols_at = COLS_ORIGINAL[:] + ['DataRealizada', 'HorasRealizadas', 'HorasAcumuladasRealizadasUC',
                                  'MotivoAlteracao']
    at = [x[:] + [None, None, None, None] for x in linhas]
    idx = {c: i for i, c in enumerate(cols_at)}
    L = {c: get_column_letter(i + 1) for c, i in idx.items()}
    ult = n + 1
    for i, x in enumerate(at, start=2):
        # Acumulados como fórmulas na cópia de trabalho (visão do docente; o Power BI calcula pelas medidas DAX).
        x[idx['HorasAcumuladasUC']] = (f'=SUMIFS(${L["HorasPrevistas"]}$2:${L["HorasPrevistas"]}${ult},'
                                       f'${L["SiglaUC"]}$2:${L["SiglaUC"]}${ult},{L["SiglaUC"]}{i},'
                                       f'${L["SequenciaUC"]}$2:${L["SequenciaUC"]}${ult},"<="&{L["SequenciaUC"]}{i})')
        x[idx['HorasAcumuladasCurso']] = f'=SUM(${L["HorasPrevistas"]}$2:{L["HorasPrevistas"]}{i})'
        x[idx['HorasAcumuladasRealizadasUC']] = (
            f'=SUMIFS(${L["HorasRealizadas"]}$2:${L["HorasRealizadas"]}${ult},'
            f'${L["SiglaUC"]}$2:${L["SiglaUC"]}${ult},{L["SiglaUC"]}{i},'
            f'${L["SequenciaUC"]}$2:${L["SequenciaUC"]}${ult},"<="&{L["SequenciaUC"]}{i})')
    entrada = ('DataPrevista', 'StatusExecucao', 'Observacoes', 'DataRealizada', 'HorasRealizadas',
               'MotivoAlteracao')
    fmt2 = dict(fmt, DataRealizada=FMT_DATA, HorasRealizadas=FMT_HORAS, HorasAcumuladasRealizadasUC=FMT_HORAS)
    tabela(ws, cols_at, at, f'tbCronogramaAtualizado{cod}', formatos=fmt2, larguras=dict(larg, MotivoAlteracao=40),
           entrada=entrada)
    dv = DataValidation(type='list', formula1='"' + ','.join(STATUS_EXECUCAO) + '"', allow_blank=True,
                        showErrorMessage=True, errorTitle='Status de execução',
                        error='Escolha um status da lista.')
    ws.add_data_validation(dv)
    dv.add(f'{L["StatusExecucao"]}2:{L["StatusExecucao"]}{ult}')
    dvh = DataValidation(type='decimal', operator='between', formula1='0', formula2=str(variante['duracao_min'] / 60),
                         allow_blank=True, showErrorMessage=True, errorTitle='Horas realizadas',
                         error='Informe de 0 até a duração do encontro.')
    ws.add_data_validation(dvh)
    dvh.add(f'{L["HorasRealizadas"]}2:{L["HorasRealizadas"]}{ult}')
    ws.sheet_properties.tabColor = 'F2C94C'

    # Validação da carga horária
    ws = wb.create_sheet('Validacao_CH')
    o = 'Cronograma_Original'
    a = 'Cronograma_Atualizado'
    rng = lambda aba, col, lista=COLS_ORIGINAL: (
        f"{aba}!${get_column_letter(lista.index(col) + 1)}$2:${get_column_letter(lista.index(col) + 1)}${ult}")
    q = quadro(variante)
    cab = ['SiglaUC', 'Semestre', 'OficialPresencial', 'OficialNaoPresencial', 'OficialTotal', 'PlanejadoPresencial',
           'PlanejadoNaoPresencial', 'PlanejadoTotal', 'DiferencaOriginal', 'SituacaoOriginal', 'AtualizadoTotal',
           'DiferencaAtualizado', 'SituacaoAtualizado', 'Fonte']
    reg = []
    r = 2
    for s in [u[0] for u in po.UCS]:
        for sem in sorted(q):
            if s not in q[sem]:
                continue
            p, npres = q[sem][s]
            hp = rng(o, 'HorasPrevistas')
            us, ss, md = rng(o, 'SiglaUC'), rng(o, 'Semestre'), rng(o, 'Modalidade')
            hpa = rng(a, 'HorasPrevistas', cols_at)
            usa, ssa = rng(a, 'SiglaUC', cols_at), rng(a, 'Semestre', cols_at)
            reg.append([s, sem, p, npres, f'=C{r}+D{r}',
                        f'=SUMIFS({hp},{us},A{r},{ss},B{r},{md},"Presencial")',
                        f'=SUMIFS({hp},{us},A{r},{ss},B{r},{md},"Não presencial")',
                        f'=F{r}+G{r}', f'=H{r}-E{r}', f'=IF(ABS(I{r})<0.001,"OK","DIVERGENTE")',
                        f'=SUMIFS({hpa},{usa},A{r},{ssa},B{r})', f'=K{r}-E{r}',
                        f'=IF(ABS(L{r})<0.001,"OK","DIVERGENTE")',
                        f'Plano de Curso p. {23 if principal else 24}'])
            r += 1
    fim = tabela(ws, cab, reg, f'tbValidacaoCH{cod}', formatos={c: FMT_HORAS for c in cab[2:9] + ['AtualizadoTotal',
                                                                                                  'DiferencaAtualizado']},
                 larguras={'Fonte': 22, 'SituacaoOriginal': 16, 'SituacaoAtualizado': 16})
    # Conferências por UC (itinerário p. 22), por semestre (linha de total do quadro) e total do curso.
    r = fim + 2
    ws.cell(row=r, column=1, value='Conferência por unidade curricular (itinerário, PC p. 22)').font = F_NEGRITO
    r += 1
    cab2 = ['SiglaUC', 'CargaOficialUC', 'PlanejadoUC', 'Diferenca', 'Situacao']
    reg2 = []
    for k, u in enumerate(po.UCS):
        rr = r + 1 + k
        reg2.append([u[0], u[4], f'=SUMIFS(H$2:H${fim},A$2:A${fim},A{rr})', f'=C{rr}-B{rr}',
                     f'=IF(ABS(D{rr})<0.001,"OK","DIVERGENTE")'])
    fim2 = tabela(ws, cab2, reg2, f'tbValidacaoUC{cod}', linha=r, formatos={c: FMT_HORAS for c in cab2[1:4]},
                  congelar=False)
    r = fim2 + 2
    ws.cell(row=r, column=1, value=f'Conferência por semestre (linha de total do quadro, PC p. '
                                   f'{23 if principal else 24})').font = F_NEGRITO
    r += 1
    tot = po.TOTAIS_3S if principal else {k: (v, 0) for k, v in po.TOTAIS_4S.items()}
    cab3 = ['Semestre', 'OficialSemestre', 'PlanejadoSemestre', 'DiferencaSemestre', 'SituacaoSemestre']
    reg3 = []
    for k, sem in enumerate(sorted(tot)):
        rr = r + 1 + k
        reg3.append([sem, sum(tot[sem]), f'=SUMIFS(H$2:H${fim},B$2:B${fim},A{rr})', f'=C{rr}-B{rr}',
                     f'=IF(ABS(D{rr})<0.001,"OK","DIVERGENTE")'])
    fim3 = tabela(ws, cab3, reg3, f'tbValidacaoSemestre{cod}', linha=r, formatos={c: FMT_HORAS for c in cab3[1:4]},
                  congelar=False)
    r = fim3 + 2
    ws.cell(row=r, column=1, value='Total do curso (PC p. 4)').font = F_NEGRITO
    ws.cell(row=r + 1, column=1, value='Oficial').font = F_NORMAL
    ws.cell(row=r + 1, column=2, value=1200).number_format = FMT_HORAS
    ws.cell(row=r + 2, column=1, value='Planejado').font = F_NORMAL
    ws.cell(row=r + 2, column=2, value=f'=SUM({rng(o, "HorasPrevistas")})').number_format = FMT_HORAS
    ws.cell(row=r + 3, column=1, value='Situação').font = F_NEGRITO
    ws.cell(row=r + 3, column=2, value=f'=IF(ABS(B{r + 2}-B{r + 1})<0.001,"OK","DIVERGENTE")').font = F_NEGRITO
    ws.cell(row=r + 4, column=1, value='Divergências na tabela').font = F_NORMAL
    ws.cell(row=r + 4, column=2, value=f'=COUNTIF(J2:J{fim},"DIVERGENTE")+COUNTIF(E{fim2 - len(reg2) + 1}:'
                                       f'E{fim2},"DIVERGENTE")+COUNTIF(E{fim3 - len(reg3) + 1}:E{fim3},"DIVERGENTE")')
    verde = PatternFill('solid', fgColor='D1FADF')
    verm = PatternFill('solid', fgColor='FEE4E2')
    for faixa in (f'J2:J{fim}', f'M2:M{fim}', f'E{fim2 - len(reg2) + 1}:E{fim2}', f'E{fim3 - len(reg3) + 1}:E{fim3}',
                  f'B{r + 3}'):
        ws.conditional_formatting.add(faixa, CellIsRule(operator='equal', formula=['"OK"'], fill=verde))
        ws.conditional_formatting.add(faixa, CellIsRule(operator='equal', formula=['"DIVERGENTE"'], fill=verm))

    # Resumo dos semestres
    ws = wb.create_sheet('Resumo_Semestres')
    cab = ['Semestre', 'InicioSimulado', 'PrimeiroEncontro', 'UltimoEncontro', 'EncontrosPresenciais',
           'SemanasLetivas', 'DiasNaoLetivosNoPeriodo', 'EncontrosRealocados']
    tabela(ws, cab, resumo_semestres(variante, alocacao), f'tbResumoSemestres{cod}',
           formatos={'InicioSimulado': FMT_DATA, 'PrimeiroEncontro': FMT_DATA, 'UltimoEncontro': FMT_DATA})

    destino = salvar(wb, PASTA_CRONO / ARQUIVO[cod])
    return destino, linhas, alocacao


def extrato_uc(linhas):
    """Cronograma.xlsx de cada UC: extrato somente leitura da variante principal."""
    for u in po.UCS:
        s = u[0]
        wb = novo_wb()
        ws = wb.create_sheet('LEIA-ME')
        texto(ws, [('t', f'Cronograma da UC {u[2]} ({s}) — extrato do cronograma mestre (3S, 225 min)'),
                   ('b', 'Extrato gerado automaticamente. Edite somente o cronograma mestre em '
                         '02_Calendario_e_Cronograma; este arquivo é regerado a partir dele.'),
                   'Datas simuladas: não são oficiais até o recebimento do calendário escolar.'])
        ws = wb.create_sheet('Cronograma')
        sel = [x for x in linhas if x[11] == s]
        tabela(ws, COLS_ORIGINAL, sel, f'tbCronograma{s}',
               formatos={'DataPrevista': FMT_DATA, 'DataSimulada': FMT_DATA, 'HorasPrevistas': FMT_HORAS,
                         'HorasAcumuladasUC': FMT_HORAS, 'HorasAcumuladasCurso': FMT_HORAS},
               larguras={'Tema': 46, 'AtividadePrincipal': 46, 'UnidadeCurricular': 34, 'CaminhoMaterial': 52})
        salvar(wb, RAIZ / '04_Unidades_Curriculares_AULAS' / u[5] / 'Cronograma.xlsx')


if __name__ == '__main__':
    for v in (cal.VARIANTE_3S, cal.VARIANTE_4S):
        destino, linhas, aloc = gerar(v)
        print(destino.name, len(linhas), 'linhas')
        for r in resumo_semestres(v, aloc):
            print('  S%d  %s → %s  encontros=%d  semanas=%d  não letivos=%d  realocados=%d' % (
                r[0], r[2].strftime('%d/%m/%Y'), r[3].strftime('%d/%m/%Y'), r[4], r[5], r[6], r[7]))
        horas = {}
        for x in linhas:
            horas[x[11]] = horas.get(x[11], 0) + x[16]
        assert all(abs(horas[u[0]] - u[4]) < 1e-9 for u in po.UCS), horas
        assert abs(sum(horas.values()) - 1200) < 1e-9
        if v['codigo'] == '3S':
            extrato_uc(linhas)
    print('Horas por UC e total de 1.200 h conferidos nas duas variantes.')
