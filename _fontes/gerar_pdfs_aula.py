# -*- coding: utf-8 -*-
"""Converte os materiais Markdown de uma aula em PDF (A4) para distribuição, usando o Microsoft Edge em modo headless.

Uso: python gerar_pdfs_aula.py <pasta da aula> <arquivo.md> [<arquivo.md> ...]
Os caminhos dos .md são relativos à pasta da aula. O PDF é gravado ao lado do .md, com o mesmo nome.
"""
import html
import re
import subprocess
import sys
import time
from pathlib import Path

import markdown

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
BUILD = Path(__file__).resolve().parent / 'build' / 'pdf'
PASTAS_UC = {'07_Programacao_Backend': 'BE'}   # sigla no rodapé; sem correspondência, LOG

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm;
  @bottom-left { content: "SENAI · Técnico em Desenvolvimento de Sistemas · @UC@"; font: 8pt Arial; color: #5B6B7F; }
  @bottom-right { content: "Página " counter(page) " de " counter(pages); font: 8pt Arial; color: #5B6B7F; } }
body { font-family: Calibri, Arial, sans-serif; font-size: 11pt; line-height: 1.45; color: #1B2430; }
h1 { font-family: Arial, sans-serif; color: #0B3C73; font-size: 20pt; margin: 0 0 6pt; }
h2 { font-family: Arial, sans-serif; color: #0B4F9C; font-size: 14pt; margin: 18pt 0 6pt; break-after: avoid; }
h3 { font-family: Arial, sans-serif; color: #0B3C73; font-size: 12pt; margin: 12pt 0 4pt; break-after: avoid; }
h4 { font-size: 11pt; margin: 10pt 0 4pt; break-after: avoid; }
p, li { orphans: 3; widows: 3; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 10pt; break-inside: auto; }
tr { break-inside: avoid; }
th { background: #0B4F9C; color: #fff; text-align: left; padding: 4pt 6pt; }
td { border-bottom: 1px solid #D0D5DD; padding: 4pt 6pt; vertical-align: top; }
tr:nth-child(even) td { background: #F5F8FC; }
blockquote { margin: 8pt 0; padding: 6pt 10pt; background: #EEF3F9; border-radius: 6px; color: #0B3C73; }
code { font-family: Consolas, 'Courier New', monospace; font-size: 9.5pt; background: #F2F4F7; padding: 0 3px; border-radius: 3px; white-space: pre-wrap; }
pre { background: #1B2430; color: #E6EDF3; padding: 8pt 10pt; border-radius: 6px; font-size: 9pt; white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; color: inherit; padding: 0; }
th code { background: none; color: inherit; padding: 0; }
img { max-width: 100%; max-height: 105mm; object-fit: contain; display: block; margin: 8pt auto; break-inside: avoid; }
td:empty { height: 8mm; }
table { break-inside: avoid; }
blockquote { break-inside: avoid; }
img[src*='exemplo_'], img[src*='_solucao'] { max-height: 165mm; }
img[src*='embaralhado'] { max-height: 95mm; }
img[src*='gh_09'], img[src*='gh_12'], img[src*='gh_13'], img[src*='gh_14'], img[src*='gh_15'] { max-height: 130mm; }
p:has(+ pre), p:has(+ table), p:has(+ ul), p:has(+ ol), p:has(+ p > img:first-child), p:has(+ img) { break-after: avoid; }
img[src*='cartoes_at'] { max-height: 225mm; }
hr { border: 0; border-top: 1px solid #D0D5DD; margin: 14pt 0; }
.cartoes table { font-size: 13pt; }
.plano table { font-size: 9pt; }
.plano table.longa { break-inside: auto; }
.plano code { font-size: 8.5pt; }
.cartoes td { border: 2px dashed #5B6B7F; height: 24mm; width: 50%; padding: 3mm 4mm; vertical-align: middle; background: #fff !important; }
.cartoes th { display: none; }
"""

COLUNAS = 88   # caracteres que cabem numa linha de código com a letra de 9,5 pt


def letra_que_cabe(m):
    linhas = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).split('\n')
    maior = max(len(l) for l in linhas)
    if maior <= COLUNAS:
        return m.group(0)
    return f'<pre>{m.group(1)}</pre>'.replace('<code', f'<code style="font-size: {max(7, 9.5 * COLUNAS / maior):.2f}pt"', 1)


def para_html(md_path: Path) -> str:
    texto = md_path.read_text(encoding='utf-8')
    ext = ['tables', 'fenced_code', 'sane_lists']
    if md_path.name.startswith(('Avaliacao_Diagnostica', 'Ficha_do_Turno')):
        ext.append('nl2br')  # formulários: cada linha do .md vira uma linha impressa
    corpo = markdown.markdown(texto, extensions=ext)
    # Numa tabela, o | de um código (ex.: `\|\|`) vem escapado no .md, como no GitHub; aqui o \ sobraria no texto.
    corpo = corpo.replace('\\|', '|')
    # Linha de código que não cabe na página: a letra do bloco diminui, até 7 pt, em vez de a linha quebrar no meio.
    corpo = re.sub(r'<pre>(<code.*?</code>)</pre>', letra_que_cabe, corpo, flags=re.S)
    classe = 'cartoes' if 'Cartoes' in md_path.name else ''
    if md_path.name.startswith(('Plano_de_Ensino', 'BE-SA')):   # tabelas longas podem continuar na página seguinte
        classe = 'plano'
        corpo = re.sub(r'<table>(?=(.*?)</table>)', lambda m: '<table class="longa">' if m.group(1).count('<tr>') > 9 or
                       len(m.group(1)) > 3500 else m.group(0), corpo, flags=re.S)
    uc = next((s for p, s in PASTAS_UC.items() if p in md_path.as_posix()), 'LOG')
    base = md_path.parent.as_uri() + '/'
    titulo = re.search(r'^# (.+)$', texto, re.M)
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><base href="{base}">'
            f'<title>{titulo.group(1) if titulo else md_path.stem}</title><style>{CSS.replace("@UC@", uc)}</style></head>'
            f'<body class="{classe}">{corpo}</body></html>')


def main():
    pasta = Path(sys.argv[1]).resolve()
    BUILD.mkdir(parents=True, exist_ok=True)
    for rel in sys.argv[2:]:
        md = pasta / rel
        pagina = BUILD / (md.stem + '.html')
        pagina.write_text(para_html(md), encoding='utf-8')
        pdf = md.with_suffix('.pdf')
        antes = pdf.stat().st_mtime_ns if pdf.exists() else 0
        subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                        f'--print-to-pdf={pdf}', pagina.as_uri()], check=True, capture_output=True, timeout=120)
        # O Edge pode devolver o controle antes de gravar o arquivo: espera o PDF novo ficar completo.
        for _ in range(120):
            if pdf.exists() and pdf.stat().st_mtime_ns != antes and pdf.read_bytes().rstrip().endswith(b'%%EOF'):
                break
            time.sleep(0.25)
        else:
            raise SystemExit(f'O Edge não gravou {pdf.name}')
        print('PDF:', pdf.relative_to(pasta), f'{pdf.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
