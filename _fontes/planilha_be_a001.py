# -*- coding: utf-8 -*-
"""Planilha da oficina (dados fictícios) usada na AT05 da Aula 1 de Back-End: a coluna do limite foi ordenada sozinha.
Uso: python planilha_be_a001.py        gera Atividades/Planilha_da_Oficina.xlsx
     (a imagem do caderno vem do Excel: exportar_xlsx_pdf.ps1 e figuras_be_a001.py)
"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

from codigo_be_a001 import AULA, LIMITES_PLANILHA, ORDENS, PLACAS

FINA = Side(style='thin', color='BFC7D2')


def aba(ws, cab, linhas, larguras):
    ws.append(cab)
    for l in linhas:
        ws.append(l)
    for col, larg in zip('ABCDE', larguras):
        ws.column_dimensions[col].width = larg
    for i, linha in enumerate(ws.iter_rows(min_row=1, max_row=len(linhas) + 1)):
        ws.row_dimensions[i + 1].height = 21
        for c in linha:
            c.font = Font(name='Arial', size=11, bold=i == 0, color='FFFFFF' if i == 0 else '1B2430')
            c.fill = PatternFill('solid', fgColor='0B4F9C') if i == 0 else PatternFill()
            c.border = Border(FINA, FINA, FINA, FINA)
            c.alignment = Alignment(vertical='center', horizontal='center' if isinstance(c.value, int) else 'left')
    ws.freeze_panes = 'A2'
    ws.page_setup.orientation = 'landscape'
    ws.print_options.headings = True


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = 'Maquinas'
    aba(ws, ['Máquina', 'Limite de temperatura (°C)', 'Status'], [[p[0], l, p[3]] for p, l in zip(PLACAS, LIMITES_PLANILHA)], (16, 30, 20))
    aba(wb.create_sheet('Ordens'), ['Ordem', 'Máquina', 'Serviço', 'Status', 'Técnico'], [[o[0], o[1], o[2], o[3], o[4] or None] for o in ORDENS],
        (10, 16, 34, 16, 18))
    wb.properties.title = 'Planilha da oficina (Metalúrgica Horizonte, empresa e dados fictícios)'
    wb.properties.creator = 'Equipe de planejamento'
    destino = AULA / 'Atividades' / 'Planilha_da_Oficina.xlsx'
    destino.parent.mkdir(parents=True, exist_ok=True)
    wb.save(destino)
    print(destino.relative_to(AULA))


if __name__ == '__main__':
    main()
