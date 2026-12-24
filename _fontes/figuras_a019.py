# -*- coding: utf-8 -*-
"""Figuras e folhas impressas da Aula 19 de LOG: duas ideias para a mesma linha, as marcas do conflito, quando o Git junta sozinho, o
caminho para resolver e cada um na sua branch; e, para imprimir, as cartas "Quem fica?" e a Lista da Mesclagem.

Os blocos das cartas são os que o Git escreveu nos testes de codigo_a019.py. Pessoas, times e empresa são fictícios.
Uso: python figuras_a019.py
"""
import html
import json

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a019 import AULA, BUILD, CARTAS
from figuras_a011 import AZUL, CINZA, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a017 import LAR_CLARO, ROSA, VERDE_CLARO, VERMELHO, seta
from figuras_a018 import BASE_CSS, FOLHA_CSS, ROXO, _sem_estouro, commit, etiqueta

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
AZ_CLARO = '#EEF3F9'


def tela(w, h):
    im = Image.new('RGB', (w, h), 'white')
    return im, ImageDraw.Draw(im)


def bloco(d, x, y, w, cor, fundo, titulo, texto, tam=34):
    linhas = texto.split('\n')
    h = 74 + len(linhas) * (tam + 16)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=fundo, outline=cor, width=7)
    d.text((x + 28, y + 40), titulo, font=F(36), fill=cor, anchor='lm')
    d.multiline_text((x + 28, y + 70), texto, font=MONO(tam), fill=ESCURO, spacing=16)
    return y + h


def duas_ideias():
    im, d = tela(1840, 620)
    y0, y1 = 470, 170
    d.line((60, y0, 1780, y0), fill=AZUL, width=14)
    d.line((330, y0, 500, y1, 1090, y1, 1260, y0), fill=LARANJA, width=14, joint='curve')
    commit(d, 330, y0, AZUL), commit(d, 780, y1, LARANJA), commit(d, 780, y0, AZUL)
    d.ellipse((1260 - 52, y0 - 52, 1260 + 52, y0 + 52), fill=VERMELHO)
    d.text((1260, y0), '!', font=F(70), fill='white', anchor='mm')
    commit(d, 1610, y0, VERDE)
    etiqueta(d, 780, 58, 'ideia-da-lia', LARANJA)
    d.text((780, 236), 'Falta: ... no canto esquerdo', font=MONO(32), fill=ESCURO, anchor='mm')
    d.text((780, 404), 'Falta: ... por cima da barreira', font=MONO(32), fill=ESCURO, anchor='mm')
    d.text((1310, 372), 'conflito', font=F(42), fill=VERMELHO, anchor='lm')
    d.text((1610, 404), 'as duas ideias', font=F(38), fill=VERDE, anchor='mm')
    etiqueta(d, 130, 570, 'main', AZUL)
    d.text((330, 570), 'o mesmo ponto', font=F(34, False), fill=ESCURO, anchor='mm')
    d.text((780, 570), 'mudou a mesma linha', font=F(34, False), fill=ESCURO, anchor='mm')
    d.text((1260, 570), 'o Git para e pergunta', font=F(34, False), fill=ESCURO, anchor='mm')
    d.text((1610, 570), 'você decide', font=F(34, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'duas_ideias.png')


def marcas():
    im, d = tela(1840, 560)
    linhas = [('<<<<<<< HEAD', '#D9E6F5', AZUL, True), ('Falta: Nina chuta direto, por cima da barreira', AZ_CLARO, ESCURO, False), ('=======', '#E3E7EC', '#59636E', True),
              ('Falta: Nina chuta direto, no canto esquerdo', LAR_CLARO, ESCURO, False), ('>>>>>>> ideia-da-lia', '#FBD9B5', LARANJA, True)]
    notas = [('começa aqui: a branch em que você está', AZUL), ('o que está na sua branch', AZUL), ('a divisória entre os dois lados', '#59636E'), ('o que está chegando', LARANJA), ('termina aqui: o nome da outra branch', LARANJA)]
    for i, ((t, fundo, cor, _), (n, cn)) in enumerate(zip(linhas, notas)):
        y = 20 + i * 106
        d.rectangle((20, y, 1090, y + 98), fill=fundo)
        d.text((44, y + 49), t, font=MONO(36), fill=cor, anchor='lm')
        seta(d, (1180, y + 49), (1104, y + 49), cn, 9)
        d.text((1200, y + 49), n, font=F(31, i in (0, 2, 4)), fill=cn, anchor='lm')
    salvar(im, IMG / 'marcas_do_conflito.png')


def quando():
    im, d = tela(1840, 620)
    casos = [('Arquivos diferentes', 'Program.cs', 'README.md', None, 'O Git junta sozinho', VERDE, VERDE_CLARO), ('Mesmo arquivo, longe', 'linha 14', 'linha 86', 'Program.cs', 'O Git junta sozinho', VERDE, VERDE_CLARO),
             ('Mesma linha ou vizinha', 'linha 88', 'linha 88', 'Program.cs', 'Conflito: você decide', VERMELHO, ROSA)]
    for i, (tit, a, b, arq, fim, cor, fundo) in enumerate(casos):
        x = 20 + i * 610
        d.rounded_rectangle((x, 20, x + 580, 600), 26, fill='white', outline=cor, width=7)
        d.text((x + 290, 74), tit, font=F(41), fill=ESCURO, anchor='mm')
        if arq is None:
            for k, (n, c) in enumerate(((a, AZUL), (b, LARANJA))):
                xx = x + 40 + k * 260
                d.rounded_rectangle((xx, 140, xx + 240, 440), 12, fill='white', outline=c, width=6)
                d.text((xx + 120, 180), n, font=MONO(31), fill=c, anchor='mm')
                for j in range(5):
                    d.line((xx + 30, 230 + j * 40, xx + 210, 230 + j * 40), fill=c if j == 2 else '#C9D1DA', width=16 if j == 2 else 9)
        else:
            d.rounded_rectangle((x + 60, 140, x + 520, 440), 12, fill='white', outline=CINZA, width=6)
            d.text((x + 290, 180), arq, font=MONO(33), fill=ESCURO, anchor='mm')
            for j in range(5):
                d.line((x + 200, 230 + j * 40, x + 490, 230 + j * 40), fill='#C9D1DA', width=9)
            if a == b:
                d.line((x + 200, 304, x + 490, 304), fill=AZUL, width=15), d.line((x + 200, 320, x + 490, 320), fill=LARANJA, width=15)
                d.text((x + 188, 311), 'as duas', font=F(27), fill=VERMELHO, anchor='rm')
            else:
                d.line((x + 200, 230, x + 490, 230), fill=AZUL, width=16), d.line((x + 200, 390, x + 490, 390), fill=LARANJA, width=16)
                d.text((x + 188, 230), 'uma', font=F(27), fill=AZUL, anchor='rm'), d.text((x + 188, 390), 'outra', font=F(27), fill=LARANJA, anchor='rm')
        d.rounded_rectangle((x + 30, 480, x + 550, 570), 18, fill=fundo)
        d.text((x + 290, 525), fim, font=F(39), fill=cor, anchor='mm')
    salvar(im, IMG / 'quando_da_conflito.png')


def caminho():
    im, d = tela(1840, 430)
    passos = [('1', 'Pare e leia', 'o que cada\nlado queria?', AZUL), ('2', 'Escreva', 'como deve ficar,\nsem as marcas', LARANJA), ('3', 'Execute', 'e confira os\ncasos de teste', ROXO), ('4', 'Grave', 'git add\ngit commit', VERDE)]
    for i, (n, t, s, cor) in enumerate(passos):
        x = 20 + i * 460
        d.rounded_rectangle((x, 60, x + 400, 370), 22, fill='white', outline=cor, width=8)
        d.ellipse((x + 160, 20, x + 240, 100), fill=cor)
        d.text((x + 200, 60), n, font=F(46), fill='white', anchor='mm')
        d.text((x + 200, 150), t, font=F(48), fill=cor, anchor='mm')
        d.multiline_text((x + 200, 270), s, font=MONO(38) if n == '4' else F(38, False), fill=ESCURO, anchor='mm', align='center', spacing=14)
        if i < 3:
            seta(d, (x + 404, 215), (x + 456, 215), CINZA, 12)
    salvar(im, IMG / 'quatro_passos.png')


def cada_um():
    im, d = tela(1840, 640)
    y0 = 560
    d.line((60, y0, 1780, y0), fill=AZUL, width=14)
    d.line((140, y0, 280, 320, 1240, 320, 1420, y0), fill=LARANJA, width=13, joint='curve')
    for y, n in ((120, 1), (210, 3)):
        d.line((500, 320, 600, y, 1010, y), fill=CINZA, width=11, joint='curve')
        commit(d, 1010, y, CINZA, 24)
        d.text((640, y - 34), f'resolucao-{n}', font=MONO(34), fill='#59636E', anchor='lm')
        d.text((1060, y), f'a resolução da pessoa {n}', font=F(33, False), fill=ESCURO, anchor='lm')
    commit(d, 420, 320, LARANJA, 26), commit(d, 1010, 320, LARANJA, 26)
    d.text((420, 372), 'troca por OK', font=F(30, False), fill=ESCURO, anchor='mm')
    d.text((1060, 284), 'a resolução da pessoa 2', font=F(33, False), fill=ESCURO, anchor='lm')
    d.text((250, 270), 'palavra-ok', font=MONO(34), fill=LARANJA, anchor='mm')
    seta(d, (720, y0 - 8), (960, 342), AZUL, 10)
    d.text((785, 450), 'git merge main', font=MONO(32), fill=AZUL, anchor='rm')
    commit(d, 140, y0, AZUL), commit(d, 720, y0, AZUL), commit(d, 1420, y0, VERDE)
    d.text((1450, 490), 'só esta entra na main', font=F(33), fill=VERDE, anchor='lm')
    d.text((720, 612), 'já com OBSERVAR', font=F(30, False), fill=ESCURO, anchor='mm')
    d.text((1700, 612), 'main', font=MONO(36), fill=AZUL, anchor='mm')
    d.text((920, 36), 'Os três resolvem o mesmo conflito, cada um na sua branch', font=F(38), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'cada_um_resolve.png')


# ---------------------------------------------------------------- AT02: as cartas
CARTA_CSS = """.aba { display: flex; align-items: center; gap: 12px; margin-bottom: 8px } .aba strong { background: #E8771E; color: white; font-size: 20pt; border-radius: 9px; padding: 0 14px } .aba span { font-size: 15pt; font-weight: 600; color: #0B4F9C }
pre { margin: 8px 0; padding: 10px 14px; background: #F6F8FA; border: 1px solid #8c959f; border-radius: 8px; font-family: Consolas, monospace; font-size: 13pt; line-height: 1.45 } pre i { font-style: normal; color: #59636e; font-weight: 600 }
p { margin: 5px 0; font-size: 13.5pt; line-height: 1.35 } b.a { color: #0B4F9C } b.b { color: #B4530A }"""


def carta_html(n, c, real):
    cod = '\n'.join(f'<i>{html.escape(l, False)}</i>' if l[:7] in ('<<<<<<<', '=======', '>>>>>>>') else html.escape(l, False) for l in real.split('\n'))
    return (f'<section><div class="aba"><strong>{n}</strong><span>{c["onde"]}</span></div><p>Antes, a linha era: <code>{html.escape(c["base"], False)}</code></p><pre>{cod}</pre>'
            f'<p><b class="a">Em cima</b> (HEAD): {html.escape(c["qa"], False)}</p><p><b class="b">Embaixo</b> ({c["ramo"]}): {html.escape(c["qb"], False)}</p></section>')


def cartas(nav):
    real = json.loads((BUILD / 'execucoes.json').read_text(encoding='utf-8'))['cartas']
    itens = [carta_html(n, c, real[str(n)]) for n, c in CARTAS.items()]
    css = BASE_CSS + CARTA_CSS + '@page { size: A4 portrait; margin: 0 } main { width: 210mm; height: 296.4mm; break-after: page } main:last-child { break-after: auto } section { height: 98.8mm; padding: 9mm 14mm; border-bottom: 1px dashed #8c959f; overflow: hidden }'
    pag = nav.new_page(viewport={'width': 794, 'height': 1121})
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>' + ''.join(f'<main>{"".join(itens[k:k + 3])}</main>' for k in (0, 3)))
    _sem_estouro(pag, 'section, pre')
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_Quem_Fica.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    (ATV / 'img').mkdir(exist_ok=True)
    pag = nav.new_page(viewport={'width': 1700, 'height': 700})
    pag.set_content(f'<meta charset="utf-8"><style>{BASE_CSS}{CARTA_CSS} main {{ display: grid; grid-template-columns: repeat(2, 790px); gap: 12px; padding: 8px; width: max-content; background: white }} section {{ border: 1px solid #8c959f; border-radius: 10px; padding: 14px }}</style><main>{"".join(itens)}</main>')
    pag.locator('main').screenshot(path=str(ATV / 'img' / 'cartas_quem_fica.png'))
    pag.close()
    print('cartas: 6, em 2 páginas')


def lista(nav):
    q = '<td class="q"><span class="cx"></span></td>'
    corpo = f"""<section><h1>Lista da Mesclagem</h1><p>Conflito não é erro de ninguém. É o Git dizendo: "duas pessoas mudaram o mesmo lugar, e eu não sei escolher".</p>
    <h2>1. O que as marcas dizem</h2><table><tr><th style="width:52mm">No arquivo</th><th>Quer dizer</th></tr><tr><td><code>&lt;&lt;&lt;&lt;&lt;&lt;&lt; HEAD</code></td><td>Começa aqui o que está na <b>branch em que você está</b></td></tr><tr><td><code>=======</code></td><td>A divisória</td></tr><tr><td><code>&gt;&gt;&gt;&gt;&gt;&gt;&gt; nome</code></td><td>Termina aqui o que <b>está chegando</b>, da outra <i>branch</i></td></tr></table>
    <h2>2. Os quatro passos</h2><div class="tres" style="grid-template-columns: repeat(4, 1fr)"><div style="border-color:#0B4F9C;background:#EEF3F9"><b>1. Leia</b>O que cada lado queria? Na dúvida, pergunte.</div><div style="border-color:#E8771E;background:#FDEBD9"><b>2. Escreva</b>A versão que atende aos dois. Apague as três marcas e salve.</div><div style="border-color:#7B3FC4;background:#F3ECFB"><b>3. Execute</b>Compile e confira cada caso de teste.</div><div style="border-color:#2E7D32;background:#E6F4EA"><b>4. Grave</b><code>git add .</code><br><code>git commit -m "Junta ..."</code></div></div>
    <h2>3. Antes de gravar</h2><table><tr><th>Confira</th><th class="q">Sim</th></tr><tr><td>Não sobrou nenhuma das três marcas no arquivo. O Git <b>não</b> avisa se sobrar.</td>{q}</tr><tr><td>O programa compila, sem erros e <b>sem avisos novos</b>.</td>{q}</tr><tr><td>A mudança de quem escreveu <b>em cima</b> está lá.</td>{q}</tr><tr><td>A mudança de quem escreveu <b>embaixo</b> está lá.</td>{q}</tr><tr><td>O que já funcionava antes continua funcionando.</td>{q}</tr></table>
    <h2>4. O que dizer</h2><table><tr><th style="width:62mm">Em vez de</th><th>Diga</th></tr><tr><td>"Quem mexeu na minha linha?"</td><td>"Nós dois mudamos a mesma linha. O que você queria com a sua mudança?"</td></tr><tr><td>"Vou deixar a minha."</td><td>"Dá para ficar com as duas? Olhe como ficaria."</td></tr><tr><td>"O Git quebrou o meu código."</td><td>"O Git parou para a gente decidir."</td></tr></table>
    <h2>5. Quero desistir</h2><p><code>git merge --abort</code> desfaz a tentativa. O que já estava gravado continua lá.</p></section>"""
    pag = nav.new_page(viewport={'width': 794, 'height': 1121})
    pag.set_content(f'<meta charset="utf-8"><style>{FOLHA_CSS}</style>{corpo}')
    _sem_estouro(pag, 'section')
    pag.pdf(path=str(ATV / 'Lista_da_Mesclagem.pdf'), prefer_css_page_size=True, print_background=True)
    pag.screenshot(path=str(ATV / 'img' / 'lista_da_mesclagem.png'))
    pag.close()
    print('Lista da Mesclagem: 1 página')


if __name__ == '__main__':
    for f in (duas_ideias, marcas, quando, caminho, cada_um):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        lista(nav)
        nav.close()
