# -*- coding: utf-8 -*-
"""Figuras e folhas impressas da Aula 18 de LOG: a jogada de treino, a pasta que muda, o caminho do pull request, quem revisa quem,
o comentário em três partes e os três branches do trio; e, para imprimir, as cartas do VAR do código, a Lista do Revisor e a
Folha do Pull Request (o plano sem internet).

Os códigos das cartas são os de codigo_a018.py, testados. Pessoas e comentários são fictícios.
Uso: python figuras_a018.py
"""
import html

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a018 import AULA, SET, VIDA
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a017 import LAR_CLARO, ROSA, VERDE_CLARO, VERMELHO, folha, seta

ATV, IMG, GIMG = AULA / 'Atividades', AULA / 'img', AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
f13.AULA = AULA
salvar = f13.salvar
ROXO = '#7B3FC4'


def commit(d, x, y, cor, r=28):
    d.ellipse((x - r, y - r, x + r, y + r), fill='white', outline=cor, width=12)


def etiqueta(d, x, y, texto, cor, tam=34):
    w = d.textlength(texto, font=MONO(tam)) + 36
    d.rounded_rectangle((x - w / 2, y - 30, x + w / 2, y + 30), 14, fill=cor)
    d.text((x, y), texto, font=MONO(tam), fill='white', anchor='mm')


def jogada_de_treino():
    im = Image.new('RGB', (1800, 640), 'white')
    d = ImageDraw.Draw(im)
    y0, y1 = 470, 190
    d.line((60, y0, 1740, y0), fill=AZUL, width=14)
    d.line((520, y0, 700, y1, 1120, y1, 1300, y0), fill=LARANJA, width=14, joint='curve')
    for x, y, cor in ((200, y0, AZUL), (520, y0, AZUL), (910, y1, LARANJA), (1300, y0, VERDE)):
        commit(d, x, y, cor)
    etiqueta(d, 910, 70, 'treino-escanteio', LARANJA)
    d.multiline_text((910, 300), 'a jogada nova,\nsem mexer no plano', font=F(36, False), fill=ESCURO, anchor='mm', align='center', spacing=12)
    d.text((400, 330), 'cria a branch', font=F(34, False), fill=ESCURO, anchor='mm')
    d.text((400, 378), 'git switch -c', font=MONO(34), fill=LARANJA, anchor='mm')
    d.text((1460, 330), 'deu certo: junta', font=F(34, False), fill=ESCURO, anchor='mm')
    d.text((1460, 378), 'git merge', font=MONO(34), fill=VERDE, anchor='mm')
    etiqueta(d, 130, 570, 'main', AZUL)
    d.text((220, 570), 'o plano oficial, que vale para o jogo', font=F(38), fill=AZUL, anchor='lm')
    d.text((1300, 570), 'agora com a jogada nova', font=F(36, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'jogada_de_treino.png')


def a_pasta_muda():
    im = Image.new('RGB', (1800, 560), 'white')
    d = ImageDraw.Draw(im)
    base = ['Goleira: Duda', 'Falta: Nina', 'Escanteio: bola curta', 'Lateral: Leo']
    novo = [*base[:2], 'Escanteio: 2º poste', base[3]]
    for x, nome, linhas, cor, k in ((40, 'main', base, AZUL, None), (1240, 'treino-escanteio', novo, LARANJA, 2)):
        etiqueta(d, x + 260, 60, nome, cor)
        folha(d, x, 130, 520, 'plano_de_jogo.txt', linhas, k, cor)
    seta(d, (620, 220), (1180, 220), LARANJA, 12)
    d.text((900, 170), 'git switch treino-escanteio', font=MONO(31), fill=LARANJA, anchor='mm')
    seta(d, (1180, 330), (620, 330), AZUL, 12)
    d.text((900, 380), 'git switch main', font=MONO(34), fill=AZUL, anchor='mm')
    d.text((900, 500), 'A pasta é a mesma. O Git troca o que está dentro do arquivo.', font=F(42), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'a_pasta_muda.png')


def caminho():
    im = Image.new('RGB', (1840, 700), 'white')
    d = ImageDraw.Draw(im)
    for y, cor, fundo, tit in ((20, AZUL, '#EEF3F9', 'No seu computador'), (370, ROXO, '#F3ECFB', 'No site do GitHub')):
        d.rounded_rectangle((20, y, 1820, y + 310), 26, fill=fundo, outline=cor, width=6)
        d.text((60, y + 42), tit, font=F(36), fill=cor, anchor='lm')
    passos = [(60, 100, '1', 'criar a branch', 'git switch -c', AZUL), (500, 100, '2', 'mudar e testar', 'git commit', AZUL), (940, 100, '3', 'enviar a branch', 'git push -u', AZUL),
              (940, 450, '4', 'pedir para juntar', 'pull request', ROXO), (500, 450, '5', 'o colega revisa', 'comentários', ROXO), (60, 450, '6', 'juntar na main', 'merge', ROXO), (1420, 100, '7', 'trazer a main', 'git pull', VERDE)]
    for x, y, n, t, c, cor in passos:
        d.rounded_rectangle((x, y, x + 360, y + 200), 18, fill='white', outline=cor, width=7)
        d.ellipse((x + 18, y + 18, x + 82, y + 82), fill=cor)
        d.text((x + 50, y + 50), n, font=F(40), fill='white', anchor='mm')
        d.text((x + 100, y + 50), t, font=F(31), fill=ESCURO, anchor='lm')
        d.text((x + 180, y + 142), c, font=MONO(38), fill=cor, anchor='mm')
    seta(d, (424, 200), (496, 200), AZUL)
    seta(d, (864, 200), (936, 200), AZUL)
    seta(d, (1120, 304), (1120, 446), ROXO)
    seta(d, (936, 550), (864, 550), ROXO)
    seta(d, (496, 550), (424, 550), ROXO)
    d.line((240, 654, 240, 690, 1600, 690), fill=VERDE, width=10)
    seta(d, (1600, 695), (1600, 306), VERDE)
    d.text((1420, 560), 'todos fazem', font=F(34), fill=VERDE, anchor='mm')
    salvar(im, IMG / 'caminho_do_pull_request.png')


def quem_revisa():
    im = Image.new('RGB', (1500, 640), 'white')
    d = ImageDraw.Draw(im)
    p = {1: (750, 120, 'melhoria-titulo', AZUL), 2: (1200, 500, 'melhoria-leituras', VERDE), 3: (300, 500, 'melhoria-resumo', LARANJA)}
    for a, b in ((1, 2), (2, 3), (3, 1)):
        (x0, y0, *_), (x1, y1, *_) = p[a], p[b]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        r = 290 if a == 2 else 165
        seta(d, (x0 + ux * r, y0 + uy * r), (x1 - ux * r, y1 - uy * r), CINZA, 12)
    for n, (x, y, ramo, cor) in p.items():
        d.rounded_rectangle((x - 250, y - 95, x + 250, y + 95), 22, fill='white', outline=cor, width=8)
        d.text((x, y - 38), f'Pessoa {n}', font=F(46), fill=cor, anchor='mm')
        d.text((x, y + 36), ramo, font=MONO(36), fill=ESCURO, anchor='mm')
    d.text((750, 330), 'a seta aponta para', font=F(36, False), fill=ESCURO, anchor='mm')
    d.text((750, 378), 'quem recebe a revisão', font=F(36), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'quem_revisa_quem.png')


def tres_partes():
    im = Image.new('RGB', (1720, 520), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 1700, 90), 14, fill='#E6F4EA')
    d.text((50, 55), '+ double t = 8.40 * copos;', font=MONO(38), fill=ESCURO, anchor='lm')
    for x, tit, txt, cor, fundo in ((20, 'Vi', 'O 8.40 está solto\nna conta.', AZUL, '#EEF3F9'), (590, 'Por quê', 'É o preço do açaí. Quando\nmudar, alguém vai esquecer\nde trocar aqui.', LARANJA, LAR_CLARO), (1160, 'Sugestão', 'Que tal\nconst double PrecoDoAcai\n= 8.40;', VERDE, VERDE_CLARO)):
        d.rounded_rectangle((x, 130, x + 540, 500), 24, fill=fundo, outline=cor, width=7)
        d.text((x + 34, 190), tit, font=F(52), fill=cor, anchor='lm')
        d.multiline_text((x + 34, 250), txt, font=F(37, False), fill=ESCURO, spacing=16)
    salvar(im, IMG / 'vi_por_que_sugestao.png')


def tres_branches():
    im = Image.new('RGB', (1840, 620), 'white')
    d = ImageDraw.Draw(im)
    y0 = 500
    d.line((60, y0, 1780, y0), fill=AZUL, width=14)
    for y, x1, cor, ramo in ((130, 1500, LARANJA, 'melhoria-resumo'), (255, 1180, VERDE, 'melhoria-leituras'), (380, 860, ROXO, 'melhoria-titulo')):
        d.line((200, y0, 330, y, x1 - 130, y, x1, y0), fill=cor, width=11, joint='curve')
        commit(d, 420, y, cor, 22)
        commit(d, x1 - 220, y, cor, 22)
        d.text((470, y - 34), ramo, font=MONO(32), fill=cor, anchor='lm')
        commit(d, x1, y0, cor)
    commit(d, 200, y0, AZUL)
    d.text((200, 575), 'ponto de partida', font=F(34), fill=AZUL, anchor='mm')
    d.text((1180, 575), 'um de cada vez, depois da revisão', font=F(34), fill=ESCURO, anchor='mm')
    d.text((420, 60), 'rascunho', font=F(32, False), fill=ESCURO, anchor='mm')
    d.text((1280, 60), 'revisão', font=F(32, False), fill=ESCURO, anchor='mm')
    d.text((1740, 450), 'main', font=MONO(38), fill=AZUL, anchor='mm')
    salvar(im, IMG / 'tres_branches.png')


# ---------------------------------------------------------------- AT04: as cartas do VAR do código
COMENTARIOS = {
    'A': ('Linha 4', '<code>d</code> não diz o que guarda. Só entendi lendo a conta. Que tal <code>vantagem</code>?'),
    'B': ('Geral', 'Que código feio. Parece que foi feito de qualquer jeito.'),
    'C': ('Linha 6', 'O 25 é a pontuação do set e está solto. No set de desempate são 15 pontos. Sugiro <code>const int PontosDoSet = 25;</code>'),
    'D': ('Linha 4', 'Você nunca dá nome direito para as variáveis.'),
    'E': ('Linha 6', 'Arruma isso.'),
    'F': ('Geral', 'Testei com 25 a 24 e o programa não mostrou a vitória, como manda a regra. Boa conferência!'),
    'G': ('Linha 6', 'Por que a comparação é com 2? Se for a regra dos dois pontos de vantagem, uma constante explicaria.'),
    'H': ('Geral', 'Legal.'),
}
BASE_CSS = "* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328 } code { font-family: Consolas, monospace; background: #EEF3F9; border-radius: 5px; padding: 0 5px }"
CARTA_CSS = """.aba { display: flex; align-items: center; gap: 12px; margin-bottom: 10px; color: #59636e; font-size: 13pt } .aba strong { background: #E8771E; color: white; font-size: 21pt; border-radius: 9px; padding: 0 14px }
.txt { font-size: 15.5pt; line-height: 1.4; margin: 0 } .txt code { font-size: 14pt } h2 { margin: 0 0 8px; color: #0B4F9C; font-size: 18pt } .nota { font-size: 13pt; line-height: 1.4; margin: 10px 0 0 }
ol.cod { margin: 0; padding: 12px 10px 12px 46px; background: #F6F8FA; border: 1px solid #8c959f; border-radius: 8px; font-family: Consolas, monospace; font-size: 13.5pt; line-height: 1.5 } ol.cod li { white-space: pre-wrap; padding-left: 8px } ol.cod li::marker { color: #59636e }"""


def codigo_html(c):
    return '<ol class="cod">' + ''.join(f'<li>{html.escape(x, False) or "&nbsp;"}</li>' for x in c.strip('\n').split('\n')) + '</ol>'


def _sem_estouro(pag, seletor):
    e = pag.evaluate("s => [...document.querySelectorAll(s)].map(x => [x.scrollHeight - x.clientHeight, x.scrollWidth - x.clientWidth])", seletor)
    assert e and max(max(i) for i in e) <= 0, e


def cartas(nav):
    com = [f'<section><div class="aba"><strong>{k}</strong><span>{onde}</span></div><p class="txt">{t}</p></section>' for k, (onde, t) in COMENTARIOS.items()]
    cod = [f'<section class="meia"><h2>{t}</h2>{codigo_html(c)}<p class="nota">{n}</p></section>' for t, c, n in (
        ('Parte A: o código que os comentários A a H revisam', SET, 'O programa funciona. Com 25 a 22, ele mostra <b>O Azul venceu o set!</b>'),
        ('Parte B: agora o comentário é de vocês', VIDA, 'O programa funciona. Ele mostra <b>Vida: 25%</b> e <b>Procure um kit médico!</b>'))]
    css = BASE_CSS + CARTA_CSS + """@page { size: A4 portrait; margin: 0 } main { width: 210mm; height: 296.5mm; display: grid; grid-template-columns: 105mm 105mm; grid-auto-rows: 74mm; break-after: page } main.b { grid-template-columns: 210mm; grid-auto-rows: 148mm; break-after: auto }
    section { padding: 8mm; border-right: 1px dashed #8c959f; border-bottom: 1px dashed #8c959f; overflow: hidden } section.meia { padding: 10mm 14mm }"""
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style><main>{"".join(com)}</main><main class="b">{"".join(cod)}</main>')
    _sem_estouro(pag, 'section, ol')
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_O_VAR_do_Codigo.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    (ATV / 'img').mkdir(exist_ok=True)
    for nome, itens, col, larg in (('cartas_comentarios', com, 4, 400), ('cartas_codigos', cod, 2, 720)):
        pag = nav.new_page(viewport={'width': col * larg + 60, 'height': 700})
        pag.set_content(f'<meta charset="utf-8"><style>{BASE_CSS}{CARTA_CSS} main {{ display: grid; grid-template-columns: repeat({col}, {larg - 12}px); gap: 12px; padding: 8px; width: max-content; background: white }} section {{ border: 1px solid #8c959f; border-radius: 10px; padding: 16px }}</style><main>{"".join(itens)}</main>')
        pag.locator('main').screenshot(path=str(ATV / 'img' / f'{nome}.png'))
        pag.close()
    print('cartas: 8 comentários e 2 códigos, em 2 páginas')


# ---------------------------------------------------------------- a Lista do Revisor e a Folha do Pull Request
FOLHA_CSS = BASE_CSS + """@page { size: A4 portrait; margin: 0 } body { font-size: 12pt; line-height: 1.4 } section { width: 210mm; height: 296.5mm; padding: 12mm 14mm; overflow: hidden }
h1 { margin: 0 0 4px; font-size: 20pt; color: #0B4F9C } h2 { margin: 16px 0 6px; font-size: 14pt; color: #0B4F9C } p { margin: 6px 0 } table { border-collapse: collapse; width: 100% } th, td { border: 1px solid #5B6B7F; padding: 6px 8px; text-align: left; vertical-align: top; font-weight: normal } th { background: #EEF3F9; font-weight: 600 }
u { display: inline-block; width: 60mm; border-bottom: 1px solid #5B6B7F; text-decoration: none; height: 14px } u.c { width: 34mm } .q { width: 11mm; text-align: center } .l { border-bottom: 1px solid #9aa5b1; height: 8.4mm } .cx { display: inline-block; width: 4.4mm; height: 4.4mm; border: 1.6px solid #1f2328; vertical-align: -0.8mm }
.tres { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px } .tres div { border-radius: 9px; padding: 9px 11px; border: 2px solid } .tres b { font-size: 14pt; display: block }"""
REGRAS = [('O título e a descrição', 'Dá para saber o que mudou sem abrir o código?'), ('O nome diz o que é', 'Sem ler o resto, você sabe o que a variável guarda? Um nome de uma letra só pede explicação. O <code>i</code> do <code>for</code> é a exceção.'),
          ('Sem número solto', 'Há um número no meio do código que alguém vai querer mudar? Ele já tem uma constante em outro lugar?'),
          ('Um método, uma tarefa', 'O método ganhou um segundo trabalho? Há um bloco copiado?'), ('O que está bom', 'Ache <b>uma</b> coisa que você faria igual e diga qual é.')]


def folhas(nav):
    q = '<td class="q"><span class="cx"></span></td>'
    lista = f"""<section><h1>Lista do Revisor</h1><p>Revisa-se o <b>código</b>, e não a pessoa. No VAR, a cabine revisa o lance, e não o jogador.</p>
    <h2>1. O que olhar</h2><table><tr><th style="width:42mm">Olhe</th><th>Pergunte</th><th class="q">Olhei</th></tr>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td>{q}</tr>' for a, b in REGRAS)}</table>
    <h2>2. Como escrever o comentário</h2><div class="tres"><div style="border-color:#0B4F9C;background:#EEF3F9"><b>Vi</b>A linha e o que está nela.</div><div style="border-color:#E8771E;background:#FDEBD9"><b>Por quê</b>O que pode dar errado, ou o que custou para entender.</div><div style="border-color:#2E7D32;background:#E6F4EA"><b>Sugestão</b>Um nome, uma constante, um jeito. Pode ser uma pergunta.</div></div>
    <p>Antes de enviar, leia em voz baixa: <b>eu gostaria de receber este comentário?</b></p>
    <h2>3. Como responder a quem revisou</h2><table><tr><th style="width:42mm">Se você...</th><th>Responda</th></tr><tr><td>concorda</td><td>"Concordo. Criei a constante <code>PrecoDoAcai</code>." Primeiro corrija e envie; depois responda.</td></tr>
    <tr><td>pensa diferente</td><td>"Pensei diferente: ... O que você acha?" Dê o motivo. Quem revisa também pode estar errado.</td></tr><tr><td>não entendeu</td><td>"Não entendi. Você pode mostrar como ficaria?"</td></tr></table>
    <h2>4. Pode juntar?</h2><table><tr><td>Todo comentário tem resposta.</td>{q}</tr><tr><td>A correção foi enviada, e o programa executa.</td>{q}</tr><tr><td>Quem revisou disse que pode.</td>{q}</tr></table></section>"""
    pr = f"""<section><h1>Folha do Pull Request</h1><p>Para o dia sem internet: esta folha faz o papel da página do GitHub. Quem escreveu o código preenche a parte 1 e passa a folha.</p>
    <h2>1. O pedido (quem escreveu o código)</h2><p>Nome: <u></u> &nbsp; Branch: <u class="c"></u> &nbsp; Data: <u class="c" style="width:24mm"></u></p><p>Título: <u style="width:160mm"></u></p>
    <p>O que mudou:</p><div class="l"></div><div class="l"></div><p>Por que:</p><div class="l"></div><p>Como testei:</p><div class="l"></div><div class="l"></div>
    <h2>2. A revisão (o colega)</h2><p>Quem revisou: <u></u></p><table><tr><th style="width:14mm">Linha</th><th>Vi</th><th>Por quê</th><th>Sugestão</th><th style="width:38mm">Resposta de quem escreveu</th></tr>{('<tr style="height:25mm">' + '<td></td>' * 5 + '</tr>') * 3}</table>
    <p>O que está bom:</p><div class="l"></div>
    <h2>3. A decisão (o colega, depois da correção)</h2><p><span class="cx"></span> Pode juntar. &nbsp;&nbsp;&nbsp; <span class="cx"></span> Ainda falta: <u style="width:110mm"></u></p></section>"""
    for nome, corpo in (('Lista_do_Revisor', lista), ('Folha_do_Pull_Request', pr)):
        pag = nav.new_page(viewport={'width': 794, 'height': 1121})
        pag.set_content(f'<meta charset="utf-8"><style>{FOLHA_CSS}</style>{corpo}')
        _sem_estouro(pag, 'section')
        pag.pdf(path=str(ATV / f'{nome}.pdf'), prefer_css_page_size=True, print_background=True)
        pag.screenshot(path=str(ATV / 'img' / f'{nome.lower()}.png'))
        pag.close()
    print('Lista do Revisor e Folha do Pull Request: 1 página cada')


if __name__ == '__main__':
    for f in (jogada_de_treino, a_pasta_muda, caminho, quem_revisa, tres_partes, tres_branches):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        folhas(nav)
        nav.close()
