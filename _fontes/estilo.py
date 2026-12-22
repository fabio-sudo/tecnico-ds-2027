# -*- coding: utf-8 -*-
"""Formatação comum das planilhas do planejamento (Arial, cabeçalho azul, tabelas do Excel)."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

RAIZ = Path(__file__).resolve().parent.parent / 'Planejamento_Tecnico_DS'
AZUL = '0B4F9C'
AZUL_CLARO = 'DCE8F5'
CINZA = 'F2F4F7'
AMARELO = 'FFF2CC'          # células de preenchimento pelo docente
FONTE = 'Arial'

F_NORMAL = Font(name=FONTE, size=10)
F_NEGRITO = Font(name=FONTE, size=10, bold=True)
F_CAB = Font(name=FONTE, size=10, bold=True, color='FFFFFF')
F_TITULO = Font(name=FONTE, size=14, bold=True, color=AZUL)
F_SUB = Font(name=FONTE, size=11, bold=True, color=AZUL)
F_NOTA = Font(name=FONTE, size=9, italic=True, color='555555')
FILL_CAB = PatternFill('solid', fgColor=AZUL)
FILL_ENTRADA = PatternFill('solid', fgColor=AMARELO)
FILL_CLARO = PatternFill('solid', fgColor=AZUL_CLARO)
BORDA = Border(bottom=Side(style='thin', color='D0D5DD'))
QUEBRA = Alignment(wrap_text=True, vertical='top')

FMT_DATA = 'dd/mm/yyyy'
FMT_HORAS = '0.00'
FMT_INT = '0'
FMT_PCT = '0.0%'


def novo_wb():
    wb = Workbook()
    wb.remove(wb.active)
    return wb


def texto(ws, linhas, coluna=1, largura=110):
    """Escreve linhas de texto (título, subtítulos e parágrafos) em uma planilha de leitura."""
    ws.column_dimensions[get_column_letter(coluna)].width = largura
    r = 1
    for item in linhas:
        if isinstance(item, tuple):
            tipo, valor = item
        else:
            tipo, valor = 'p', item
        c = ws.cell(row=r, column=coluna, value=valor)
        c.font = {'t': F_TITULO, 's': F_SUB, 'n': F_NOTA, 'b': F_NEGRITO}.get(tipo, F_NORMAL)
        c.alignment = Alignment(wrap_text=True, vertical='top')
        r += 1
    ws.sheet_view.showGridLines = False
    return r


def tabela(ws, cabecalho, linhas, nome, linha=1, coluna=1, formatos=None, larguras=None, entrada=(),
           estilo='TableStyleMedium2', quebra=(), congelar=True):
    """Escreve uma tabela do Excel com cabeçalho formatado.

    formatos: {nome da coluna: formato numérico}; larguras: {nome: largura}; entrada: colunas de
    preenchimento pelo docente (fundo amarelo); quebra: colunas com quebra de texto.
    """
    formatos, larguras = formatos or {}, larguras or {}
    for j, cab in enumerate(cabecalho):
        c = ws.cell(row=linha, column=coluna + j, value=cab)
        c.font, c.fill = F_CAB, FILL_CAB
        c.alignment = Alignment(wrap_text=True, vertical='center')
    for i, reg in enumerate(linhas, start=1):
        for j, cab in enumerate(cabecalho):
            v = reg[j] if j < len(reg) else None
            c = ws.cell(row=linha + i, column=coluna + j, value=v)
            c.font = F_NORMAL
            if cab in formatos:
                c.number_format = formatos[cab]
            if cab in entrada:
                c.fill = FILL_ENTRADA
            if cab in quebra:
                c.alignment = QUEBRA
    fim = linha + max(len(linhas), 1)
    ref = f'{get_column_letter(coluna)}{linha}:{get_column_letter(coluna + len(cabecalho) - 1)}{fim}'
    t = Table(displayName=nome, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name=estilo, showRowStripes=True)
    ws.add_table(t)
    for j, cab in enumerate(cabecalho):
        ws.column_dimensions[get_column_letter(coluna + j)].width = larguras.get(cab, max(10, min(45, len(cab) + 4)))
    ws.row_dimensions[linha].height = 30
    if congelar:
        ws.freeze_panes = ws.cell(row=linha + 1, column=coluna)
    return fim


def salvar(wb, caminho):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    wb.save(caminho)
    return caminho
