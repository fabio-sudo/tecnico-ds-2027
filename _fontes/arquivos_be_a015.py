# -*- coding: utf-8 -*-
"""Faz os arquivos que o portal da Aula 15 de Programação Back-End entrega: um texto, um PDF, uma imagem, um vídeo curto e uma planilha.

Tudo é desenhado aqui, com times, pessoas e datas fictícios. Rodar de novo só se o conteúdo mudar: o PDF, o vídeo e a planilha guardam a hora
em que foram feitos.

Uso: python arquivos_be_a015.py
"""
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, ImageDraw, ImageFont

from codigo_be_a001 import UC
from gerar_pdfs_aula import EDGE

DESTINO = UC / 'Aula_015' / 'Codigo_Fonte' / 'AT03_PortalDoCampeonato' / 'Arquivos'
REGRAS = ['Cada time tem quatro jogadores na quadra e um no gol.', 'O jogo tem dois tempos de 20 minutos.', 'Empate no fim: cada time bate três pênaltis.',
          'Quem leva dois cartões amarelos fica fora do próximo jogo.', 'A súmula é escrita pela arbitragem, e só ela pode mudar.']
JOGOS = [('Azul', 'Verde', '09:00', 'Quadra 1'), ('Laranja', 'Roxo', '10:00', 'Quadra 1'), ('Azul', 'Laranja', '11:00', 'Quadra 2'), ('Verde', 'Roxo', '12:00', 'Quadra 2')]
AZUL, CLARO, VERDE = '#0B4F9E', '#E9F0F8', '#2E8B57'


def letra(tamanho, negrito=True):
    return ImageFont.truetype('C:/Windows/Fonts/' + ('calibrib.ttf' if negrito else 'calibri.ttf'), tamanho)


def texto():
    linhas = ['REGULAMENTO DO CAMPEONATO DO BAIRRO', ''] + [f'{n}. {r}' for n, r in enumerate(REGRAS, 1)] + ['', 'Campeonato, times e pessoas fictícios.']
    (DESTINO / 'regulamento.txt').write_text('\n'.join(linhas) + '\n', encoding='utf-8')


def pdf():
    itens = ''.join(f'<li>{r}</li>' for r in REGRAS)
    pagina = (f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Regulamento</title><style>@page {{ size: A5; margin: 14mm }} body {{ font: 13pt Calibri; color: #1F2933 }}'
              f'h1 {{ background: {AZUL}; color: white; padding: 8px 14px; border-radius: 8px; font-size: 18pt }} li {{ margin: 8px 0 }} p {{ color: #56606B; font-size: 10pt }}</style>'
              f'<h1>Regulamento</h1><ol>{itens}</ol><p>Campeonato, times e pessoas fictícios.</p></html>')
    with tempfile.TemporaryDirectory() as pasta:
        origem = Path(pasta) / 'regulamento.html'
        origem.write_text(pagina, encoding='utf-8')
        subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', f'--user-data-dir={pasta}/perfil', f'--print-to-pdf={DESTINO / "regulamento.pdf"}', origem.as_uri()],
                       capture_output=True, timeout=60)


def escudo():
    e = 4
    im = Image.new('RGBA', (240 * e, 260 * e), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pontos = [(120, 14), (220, 46), (220, 130), (196, 184), (120, 246), (44, 184), (20, 130), (20, 46)]
    d.polygon([(x * e, y * e) for x, y in pontos], fill=AZUL, outline='#1F2933', width=8 * e)
    d.ellipse((70 * e, 74 * e, 170 * e, 174 * e), fill='white', outline='#1F2933', width=4 * e)
    d.text((120 * e, 125 * e), 'A', font=letra(84 * e), fill=AZUL, anchor='mm')
    im.resize((240, 260), Image.LANCZOS).save(DESTINO / 'escudo.png', optimize=True)


def quadro(t):
    """Um instante do vídeo: a bola sai do pé, entra no canto do gol e aparece GOL!"""
    im = Image.new('RGB', (640, 360), '#3C8D5A')
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 640, 110), fill='#CFE3F5')
    for x in range(200, 441, 24):
        d.line((x, 70, x, 200), fill='#DDE6EE', width=1)
    for y in range(70, 201, 22):
        d.line((200, y, 440, y), fill='#DDE6EE', width=1)
    d.line([(200, 200), (200, 70), (440, 70), (440, 200)], fill='white', width=8)
    p = min(1, t / 1.1)
    x, y, r = 320 + 90 * p, 320 - 215 * p + 0 * p, 24 - 12 * p
    d.ellipse((x - r, y - r, x + r, y + r), fill='white', outline='#1F2933', width=3)
    if t > 1.2:
        d.rounded_rectangle((170, 220, 470, 320), 20, fill='#E87722')
        d.text((320, 270), 'GOL!', font=letra(80), fill='white', anchor='mm')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def video():
    arq = str(DESTINO / 'gol.mp4')
    v = cv2.VideoWriter(arq, cv2.CAP_MSMF, cv2.VideoWriter_fourcc(*'H264'), 25, (640, 360))
    assert v.isOpened()
    for n in range(75):
        v.write(quadro(n / 25))
    v.release()


def planilha():
    p = Workbook()
    a = p.active
    a.title = 'Jogos de sábado'
    a.append(['Mandante', 'Visitante', 'Hora', 'Quadra'])
    for j in JOGOS:
        a.append(j)
    for c in a[1]:
        c.font, c.fill, c.alignment = Font(name='Calibri', bold=True, color='FFFFFF'), PatternFill('solid', fgColor=AZUL[1:]), Alignment(horizontal='center')
    for coluna, largura in zip('ABCD', (16, 16, 10, 14)):
        a.column_dimensions[coluna].width = largura
    a['A7'] = 'Campeonato, times e datas fictícios.'
    p.save(DESTINO / 'tabela.xlsx')


if __name__ == '__main__':
    DESTINO.mkdir(parents=True, exist_ok=True)
    for f in (texto, pdf, escudo, video, planilha):
        f()
    for arq in sorted(DESTINO.iterdir()):
        print(arq.name, arq.stat().st_size)
