"""Aplica correções pontuais no modelo do módulo da SA1 (uma vez) e monta modulo-logica-sa1/index.html.

Uso: python montar_modulo.py
"""
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MODELO = AQUI / 'modulo_sa1.template.html'
DESTINO = AQUI.parent / '_arquivo' / 'modulo-logica-sa1'
URL_DRAWIO = Path(r'C:/Users/Admin/AppData/Local/Temp/claude/s/520383597846/scratchpad/drawio_url.txt')

# As correções pontuais já foram aplicadas ao modelo, que é a fonte única da página.
TROCAS = []


def main():
    s = MODELO.read_text(encoding='utf-8')
    mudou = False
    for antes, depois in TROCAS:
        if depois in s:
            continue  # já aplicada
        assert s.count(antes) == 1, 'trecho não encontrado: ' + antes[:70]
        s = s.replace(antes, depois)
        mudou = True
    if mudou:
        MODELO.write_text(s, encoding='utf-8')

    drawio = (DESTINO / 'fluxograma-alerta-sa1.drawio').read_text(encoding='utf-8')
    modelo_xml = re.search(r'<mxGraphModel.*</mxGraphModel>', drawio, re.S).group(0)
    url = URL_DRAWIO.read_text(encoding='utf-8').strip()
    html = (s.replace('__DRAWIO_URL__', url.replace('&', '&amp;'))
             .replace('__DRAWIO_XML__', json.dumps(modelo_xml, ensure_ascii=False).replace('</', '<\\/')))
    assert '__DRAWIO' not in html
    (DESTINO / 'index.html').write_text(html, encoding='utf-8')
    print('index.html:', len(html.encode('utf-8')), 'bytes')


if __name__ == '__main__':
    main()
