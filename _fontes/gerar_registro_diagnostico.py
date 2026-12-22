# -*- coding: utf-8 -*-
"""Planilha de registro da avaliação diagnóstica da Aula 1 de LOG (campos vazios; preenchimento pelo docente).

Não contém dados de alunos: o briefing proíbe inventar resultados. As fórmulas calculam o total da Parte C,
a faixa de planejamento e o resumo da turma conforme o docente lança as respostas.
"""
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from estilo import RAIZ, F_NEGRITO, F_NORMAL, FMT_PCT, novo_wb, salvar, tabela, texto

DESTINO = RAIZ / '04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_001/Material_do_Docente/Registro_Diagnostico.xlsx'
N = 22  # 20 alunos previstos + 2 linhas de folga

wb = novo_wb()
ws = wb.create_sheet('Instruções')
texto(ws, [
    ('t', 'Registro da avaliação diagnóstica — LOG-A001 (Aula 1, versão simplificada v0.2)'),
    ('n', 'USO EXCLUSIVO DO DOCENTE. Dados pessoais dos alunos: usar somente para o planejamento pedagógico da UC.'),
    '',
    ('s', 'Como preencher'),
    '1. Na aba Registro, digite o nome do aluno e preencha só as células amarelas.',
    '2. A1 a A3: escolha a opção marcada pelo aluno (ou deixe vazio; a Parte A é opcional).',
    '3. B1: soma dos quatro itens de autoavaliação (de 4 a 16). B2: Fez tudo, Parcial ou Não fez (lista).',
    '4. C1 a C5: 0 (errou ou não fez), 1 (parcial) ou 2 (correta), conforme o gabarito '
    '(Gabaritos/Gabarito_Aula_001.md, seção 1).',
    '5. Total C e Faixa são calculados. A aba Resumo mostra o retrato da turma.',
    '',
    ('s', 'Faixas para planejamento (não é nota)'),
    '0 a 4: Precisa de apoio (AT07, dupla de apoio). 5 a 8: Adequado. 9 a 10: Avançado (AT06, monitoria).',
    '',
    ('n', 'Fundamento: avaliação diagnóstica (MSEP p. 125 e 152). Critérios: Avaliacao/Criterios_e_Instrumentos_Aula_001.md.'),
])

ws = wb.create_sheet('Registro')
cab = ['Nº', 'Aluno', 'A1 Experiência', 'A2 Uso do computador', 'A3 Acesso fora da escola',
       'B1 Autoavaliação (4-16)', 'B2 Tarefa prática', 'C1', 'C2', 'C3', 'C4', 'C5', 'Total C',
       'Faixa', 'Dupla de apoio (Aula 2)', 'Observações']
linhas = []
for i in range(1, N + 1):
    r = i + 1
    linhas.append([i, None, None, None, None, None, None, None, None, None, None, None,
                   f'=IF(COUNT(H{r}:L{r})=0,"",SUM(H{r}:L{r}))',
                   f'=IF(M{r}="","",IF(M{r}<=4,"Precisa de apoio",IF(M{r}<=8,"Adequado","Avançado")))', None, None])
entrada = cab[1:12] + ['Dupla de apoio (Aula 2)', 'Observações']
tabela(ws, cab, linhas, 'RegistroDiagnostico', entrada=entrada,
       larguras={'Aluno': 28, 'A2 Uso do computador': 22, 'Observações': 36, 'Dupla de apoio (Aula 2)': 22,
                 'Faixa': 18, **{f'C{k}': 6 for k in range(1, 6)}, 'Total C': 9})
ultima = N + 1
dv_c = DataValidation(type='whole', operator='between', formula1='0', formula2='2', allow_blank=True,
                      showErrorMessage=True, errorTitle='Valor inválido', error='Use 0, 1 ou 2.')
dv_b1 = DataValidation(type='whole', operator='between', formula1='4', formula2='16', allow_blank=True,
                       showErrorMessage=True, errorTitle='Valor inválido', error='A soma vai de 4 a 16.')
dv_b2 = DataValidation(type='list', formula1='"Fez tudo,Parcial,Não fez"', allow_blank=True)
dv_a1 = DataValidation(type='list', formula1='"Nunca,Só tutoriais,Pequenos programas,Com frequência"', allow_blank=True)
dv_a2 = DataValidation(type='list', formula1='"Quase nunca,Algumas vezes por mês,Algumas vezes por semana,Todos os dias"',
                       allow_blank=True)
dv_a3 = DataValidation(type='list', formula1='"Sim,Às vezes,Não,Prefiro não responder"', allow_blank=True)
for dv, faixa in [(dv_c, f'H2:L{ultima}'), (dv_b1, f'F2:F{ultima}'), (dv_b2, f'G2:G{ultima}'),
                  (dv_a1, f'C2:C{ultima}'), (dv_a2, f'D2:D{ultima}'), (dv_a3, f'E2:E{ultima}')]:
    ws.add_data_validation(dv)
    dv.add(faixa)
ws.conditional_formatting.add(f'N2:N{ultima}', CellIsRule(operator='equal', formula=['"Precisa de apoio"'],
                                                          fill=PatternFill('solid', fgColor='F8D7DA')))
ws.conditional_formatting.add(f'N2:N{ultima}', CellIsRule(operator='equal', formula=['"Avançado"'],
                                                          fill=PatternFill('solid', fgColor='D4EDDA')))

ws = wb.create_sheet('Resumo')
R = f"Registro!$M$2:$M${ultima}"
F = f"Registro!$N$2:$N${ultima}"
ws['A1'], ws['A1'].font = 'Resumo da turma — avaliação diagnóstica da Aula 1', F_NEGRITO
res = [
    ['Avaliações lançadas', f'=COUNT({R})', 'Alunos com a Parte C lançada'],
    ['Precisa de apoio (0-4)', f'=COUNTIF({F},"Precisa de apoio")', 'Candidatos à AT07 e a dupla de apoio'],
    ['Adequado (5-8)', f'=COUNTIF({F},"Adequado")', ''],
    ['Avançado (9-10)', f'=COUNTIF({F},"Avançado")', 'Candidatos à AT06 e a monitor'],
    ['Média do total da Parte C', f'=IF(COUNT({R})=0,"",AVERAGE({R}))', 'De 0 a 10'],
    ['Tarefa prática: não fez ou parcial', f'=COUNTIF(Registro!$G$2:$G${ultima},"Não fez")+COUNTIF(Registro!$G$2:$G${ultima},"Parcial")',
     'Revisão de organização de arquivos na Aula 2'],
]
for k in range(1, 6):
    col = 'HIJKL'[k - 1]
    rng = f'Registro!${col}$2:${col}${ultima}'
    res.append([f'C{k}: % de acerto total (2 pontos)', f'=IF(COUNT({rng})=0,"",COUNTIF({rng},2)/COUNT({rng}))',
                'Abaixo de 60 %: retomar no início da Aula 2'])
tabela(ws, ['Indicador', 'Valor', 'Uso'], res, 'ResumoDiagnostico', linha=3,
       larguras={'Indicador': 38, 'Valor': 12, 'Uso': 48}, congelar=False)
for r in range(10, 15):
    ws.cell(row=r, column=2).number_format = FMT_PCT
ws.cell(row=8, column=2).number_format = '0.0'
wb.move_sheet('Registro', offset=-1)
print('Gerado:', salvar(wb, DESTINO))
