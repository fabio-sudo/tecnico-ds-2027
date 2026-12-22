"""Cartões da AT01 da Aula 6 (jogo verdadeiro ou falso).

Gera Aula_006/Atividades/img/cartoes_at01.png: uma folha A4 (retrato) com
4 cartões grandes (V, F, E, OU) e linhas tracejadas de recorte.
Uso: python cartoes_a006.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
AULA = RAIZ / "Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Aula_006"
SAIDA = AULA / "Atividades/img/cartoes_at01.png"

L, A = 1654, 2339          # A4 a 200 ppp
MARGEM = 70
FONTE = "C:/Windows/Fonts/arialbd.ttf"
FONTE_N = "C:/Windows/Fonts/arial.ttf"

CARTOES = [
    ("V", "VERDADEIRO", "1E7B34"),
    ("F", "FALSO", "B3261E"),
    ("E", "&&  (as duas)", "1F4E9A"),
    ("OU", "||  (pelo menos uma)", "B35C00"),
]


def cor(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tracejado(d, p0, p1, passo=22, cheio=12):
    (x0, y0), (x1, y1) = p0, p1
    comp = max(abs(x1 - x0), abs(y1 - y0))
    for t in range(0, comp, passo):
        a = t / comp
        b = min(t + cheio, comp) / comp
        d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a),
                (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)], fill=(110, 110, 110), width=4)


def main():
    img = Image.new("RGB", (L, A), "white")
    d = ImageDraw.Draw(img)
    f_titulo = ImageFont.truetype(FONTE_N, 40)
    d.text((L // 2, 50), "AT01 · Cartões da equipe · recorte nas linhas tracejadas",
           font=f_titulo, fill=(60, 60, 60), anchor="mt")
    topo = 130
    cw = (L - 2 * MARGEM) // 2
    ch = (A - topo - MARGEM) // 2
    f_grande = ImageFont.truetype(FONTE, 520)
    f_medio = ImageFont.truetype(FONTE, 400)
    f_legenda = ImageFont.truetype(FONTE, 60)
    for i, (sigla, legenda, hexcor) in enumerate(CARTOES):
        cx = MARGEM + (i % 2) * cw
        cy = topo + (i // 2) * ch
        c = cor(hexcor)
        d.rounded_rectangle([cx + 30, cy + 30, cx + cw - 30, cy + ch - 30], radius=40, fill=c)
        fonte = f_grande if len(sigla) == 1 else f_medio
        d.text((cx + cw // 2, cy + ch // 2 - 70), sigla, font=fonte, fill="white", anchor="mm")
        d.text((cx + cw // 2, cy + ch - 150), legenda, font=f_legenda, fill="white", anchor="mm")
    # linhas de recorte
    tracejado(d, (MARGEM, topo), (L - MARGEM, topo))
    tracejado(d, (MARGEM, topo + ch), (L - MARGEM, topo + ch))
    tracejado(d, (MARGEM, topo + 2 * ch), (L - MARGEM, topo + 2 * ch))
    tracejado(d, (MARGEM, topo), (MARGEM, topo + 2 * ch))
    tracejado(d, (MARGEM + cw, topo), (MARGEM + cw, topo + 2 * ch))
    tracejado(d, (L - MARGEM, topo), (L - MARGEM, topo + 2 * ch))
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    img.save(SAIDA, dpi=(200, 200))
    print("ok", SAIDA.relative_to(RAIZ), img.size)


if __name__ == "__main__":
    main()
