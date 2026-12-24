# -*- coding: utf-8 -*-
"""Figuras e folhas impressas da Aula 17 de LOG: o último a salvar, a nuvem que avisa, a solução do caso, as pistas e os cenários
(cartas) e o Quadro de análise do caso.

Os alertas são os das execuções reais (codigo_a017.py). Empresa, pessoas e mensagens são fictícias.
Uso: python figuras_a017.py
"""
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a017 import AULA, LEITURAS
from figuras_a011 import AZUL, CINZA, CLARO, ESCURO, F, LARANJA, MONO, VERDE

ATV, IMG, GIMG = AULA / 'Atividades', AULA / 'img', AULA / 'Material_do_Docente' / 'Gabaritos' / 'img'
f13.AULA = AULA
salvar = f13.salvar
VERMELHO, ROSA, LAR_CLARO, VERDE_CLARO = '#C62828', '#FBE9E7', '#FDEBD9', '#E6F4EA'


def seta(d, p0, p1, cor, larg=10):
    """Uma seta reta, em qualquer direção."""
    (x0, y0), (x1, y1) = p0, p1
    n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    bx, by = x1 - ux * 34, y1 - uy * 34
    d.line((x0, y0, bx, by), fill=cor, width=larg)
    d.polygon([(x1, y1), (bx - uy * 22, by + ux * 22), (bx + uy * 22, by - ux * 22)], fill=cor)


def folha(d, x, y, w, titulo, linhas, forte=None, cor=AZUL):
    h = 74 + 52 * len(linhas)
    d.rounded_rectangle((x, y, x + w, y + h), 14, fill='white', outline=cor, width=6)
    d.rounded_rectangle((x, y, x + w, y + 58), 14, fill=cor)
    d.rectangle((x, y + 40, x + w, y + 58), fill=cor)
    d.text((x + w / 2, y + 29), titulo, font=F(30), fill='white', anchor='mm')
    for i, t in enumerate(linhas):
        d.text((x + 22, y + 92 + i * 52), t, font=F(29, i == forte), fill=LARANJA if i == forte else ESCURO, anchor='lm')
    return y + h


def o_ultimo_apaga():
    im = Image.new('RGB', (1840, 760), 'white')
    d = ImageDraw.Draw(im)
    base = ['Horário: 9h', 'Local: quadra', 'Goleira: Duda']
    folha(d, 30, 270, 380, 'oficial, antes', base, cor=CINZA)
    for i, (nome, novo) in enumerate((('pessoa 1', 'Horário: 10h'), ('pessoa 2', 'Local: ginásio'), ('pessoa 3', 'Goleira: Nina'))):
        y = 20 + i * 250
        linhas = list(base)
        linhas[i] = novo
        folha(d, 620, y, 400, nome, linhas, i)
        seta(d, (424, 385), (606, y + 115), CINZA, 7)
        seta(d, (1034, y + 115), (1396, 385 + (i - 1) * 46), LARANJA if i == 2 else CINZA, 11 if i == 2 else 7)
        d.ellipse((1096, y + 84 + (1 - i) * 24, 1156, y + 144 + (1 - i) * 24), fill=LARANJA if i == 2 else CINZA)
        d.text((1126, y + 114 + (1 - i) * 24), f'{i + 1}º', font=F(30), fill='white', anchor='mm')
    folha(d, 1410, 270, 400, 'oficial, depois', ['Horário: 9h', 'Local: quadra', 'Goleira: Nina'], 2, LARANJA)
    d.text((1610, 540), 'só ficou a mudança', font=F(34), fill=ESCURO, anchor='mm')
    d.text((1610, 584), 'de quem salvou por último', font=F(34), fill=ESCURO, anchor='mm')
    salvar(im, GIMG / 'o_ultimo_apaga.png')


def a_nuvem_avisa():
    im = Image.new('RGB', (1760, 640), 'white')
    d = ImageDraw.Draw(im)
    for k, (tit, cor, fundo) in enumerate((('No pendrive', VERMELHO, ROSA), ('Na nuvem, com o Git', VERDE, VERDE_CLARO))):
        x = 20 + k * 880
        d.rounded_rectangle((x, 20, x + 840, 620), 26, fill=fundo, outline=cor, width=7)
        d.text((x + 420, 74), tit, font=F(46), fill=cor, anchor='mm')
        for i, t in enumerate(('pessoa 1', 'pessoa 2')):
            y = 170 + i * 190
            d.rounded_rectangle((x + 40, y, x + 280, y + 110), 14, fill='white', outline=AZUL, width=6)
            d.text((x + 160, y + 55), t, font=F(34), fill=AZUL, anchor='mm')
        d.rounded_rectangle((x + 560, 220, x + 800, 420), 18, fill='white', outline=cor, width=7)
        d.multiline_text((x + 680, 320), 'arquivo\noficial', font=F(38), fill=ESCURO, anchor='mm', align='center', spacing=8)
        seta(d, (x + 292, 225), (x + 548, 285), VERDE)
        d.text((x + 420, 200), 'entra', font=F(32), fill=VERDE, anchor='mm')
        if k == 0:
            seta(d, (x + 292, 415), (x + 548, 355), VERMELHO)
            d.text((x + 430, 440), 'entra também', font=F(32), fill=VERMELHO, anchor='mm')
            d.multiline_text((x + 420, 548), 'apaga a mudança da pessoa 1\ne ninguém é avisado', font=F(36), fill=ESCURO, anchor='mm', align='center', spacing=10)
        else:
            d.line((x + 292, 415, x + 470, 373), fill=VERMELHO, width=10)
            d.line((x + 452, 336, x + 502, 402), fill=VERMELHO, width=12)
            d.line((x + 502, 336, x + 452, 402), fill=VERMELHO, width=12)
            d.text((x + 430, 450), 'rejected', font=MONO(36), fill=VERMELHO, anchor='mm')
            d.multiline_text((x + 420, 548), 'recusa o segundo envio:\n"há algo aqui que você ainda não tem"', font=F(36), fill=ESCURO, anchor='mm', align='center', spacing=10)
    salvar(im, IMG / 'a_nuvem_avisa.png')


def solucao_adotada():
    im = Image.new('RGB', (1800, 620), 'white')
    d = ImageDraw.Draw(im)
    y0, y1 = 460, 200
    d.line((60, y0, 1740, y0), fill=AZUL, width=14)
    d.line((420, y0, 560, y1, 1060, y1), fill=LARANJA, width=14, joint='curve')
    d.line((1330, y1 + 60, 1450, y0), fill=VERDE, width=14)
    for x, y, cor in ((160, y0, AZUL), (420, y0, AZUL), (660, y1, LARANJA), (900, y1, LARANJA), (1450, y0, VERDE)):
        d.ellipse((x - 30, y - 30, x + 30, y + 30), fill='white', outline=cor, width=12)
    d.rounded_rectangle((1060, 110, 1600, 300), 20, fill=VERDE_CLARO, outline=VERDE, width=7)
    d.text((1330, 160), 'pull request', font=F(40), fill=VERDE, anchor='mm')
    d.multiline_text((1330, 238), 'outra pessoa lê, comenta\ne aprova (a revisão)', font=F(30, False), fill=ESCURO, anchor='mm', align='center', spacing=8)
    d.text((790, 110), 'branch: a mudança', font=F(36), fill=LARANJA, anchor='mm')
    d.text((790, 268), 'feita à parte', font=F(32, False), fill=ESCURO, anchor='mm')
    d.text((60, 530), 'linha principal: a versão que a fábrica usa', font=F(38), fill=AZUL, anchor='lm')
    d.text((1450, 530), 'só entra depois de aprovada', font=F(34), fill=VERDE, anchor='mm')
    for n, x, y in ((1, 90, 390), (2, 560, 110), (3, 1100, 110)):
        d.ellipse((x - 32, y - 32, x + 32, y + 32), fill=ESCURO)
        d.text((x, y), str(n), font=F(38), fill='white', anchor='mm')
    d.text((140, 390), 'repositório', font=F(30), fill=ESCURO, anchor='lm')
    salvar(im, IMG / 'solucao_adotada.png')


def tres_casas():
    im = Image.new('RGB', (1760, 600), 'white')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((640, 20, 1120, 130), 20, fill=ESCURO)
    d.text((880, 58), 'Git', font=F(50), fill='white', anchor='mm')
    d.text((880, 104), 'o programa, no seu computador', font=F(26, False), fill='white', anchor='mm')
    for i, (n, cor) in enumerate((('GitHub', AZUL), ('Bitbucket', LARANJA), ('Azure Repos', VERDE))):
        x = 40 + i * 580
        d.polygon([(x - 10, 320), (x + 260, 210), (x + 530, 320)], fill=cor)
        d.rectangle((x + 20, 318, x + 500, 580), fill='white', outline=cor, width=8)
        d.text((x + 260, 376), n, font=F(48), fill=cor, anchor='mm')
        d.multiline_text((x + 260, 484), 'quantas pessoas de graça?\ncomo é a revisão?\ncom que ferramentas combina?', font=F(29, False), fill=ESCURO, anchor='mm', align='center', spacing=12)
        seta(d, (880, 136), (x + 260, 206), CINZA, 7)
    salvar(im, IMG / 'mesmo_git_tres_servicos.png')


def alertas_por_versao():
    """Gabarito: o que cada versão mostra. 70 é o limite certo; a versão da linha usa 80, sem a P-09 e sem a última linha."""
    im = Image.new('RGB', (1620, 640), 'white')
    d = ImageDraw.Draw(im)
    for j, (dia, *_) in enumerate(LEITURAS):
        d.text((380 + j * 260, 50), dia, font=F(38), fill=ESCURO, anchor='mm')
    vistos = perdidos = 0
    for i, m in enumerate(('P-03', 'P-07', 'P-09')):
        y = 100 + i * 130
        d.text((40, y + 55), m, font=F(42), fill=ESCURO, anchor='lm')
        for j, (dia, *ts) in enumerate(LEITURAS):
            t, x = ts[i], 260 + j * 260
            na_linha = t >= 80 and m != 'P-09'
            fundo, cor = ('#C8E6C9', VERDE) if na_linha else (LAR_CLARO, LARANJA) if t >= 70 else ('white', CINZA)
            vistos, perdidos = vistos + na_linha, perdidos + (t >= 70 and not na_linha)
            d.rounded_rectangle((x, y, x + 240, y + 110), 14, fill=fundo, outline=cor, width=7 if t >= 70 else 3)
            d.text((x + 120, y + 55), f'{t:.1f}'.replace('.', ','), font=F(44, t >= 70), fill=ESCURO, anchor='mm')
    assert (vistos, perdidos) == (1, 9)
    for x, fundo, cor, t in ((40, '#C8E6C9', VERDE, 'as duas versões avisam: 1'), (640, LAR_CLARO, LARANJA, 'só a versão de quinta avisa: 9')):
        d.rounded_rectangle((x, 540, x + 70, 590), 10, fill=fundo, outline=cor, width=6)
        d.text((x + 90, 565), t, font=F(34), fill=ESCURO, anchor='lm')
    salvar(im, GIMG / 'alertas_por_versao.png')


def substituir():
    """A pergunta do Windows, captura real de 24/12/2026."""
    im = Image.open(Path(__file__).parent / 'dados' / 'a017_substituir.png')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 119, 426, 168), 8, outline='#E63946', width=3)
    salvar(im, IMG / 'substituir_arquivo.png', 110)


def comparar_no_vs():
    """Para o guia e o gabarito: a mesma comparação no Visual Studio 2026 (devenv /diff), captura real de 24/12/2026."""
    im = Image.open(Path(__file__).parent / 'dados' / 'a017_vs_comparar.png')
    d = ImageDraw.Draw(im)
    for n, y in enumerate((207, 317, 360, 492), 1):
        d.ellipse((4, y - 17, 38, y + 17), fill=LARANJA)
        d.text((21, y), str(n), font=F(22), fill='white', anchor='mm')
    salvar(im, GIMG / 'vs_comparar.png', 170)


# ---------------------------------------------------------------- as cartas: 8 pistas e 3 cenários
def _pista(tipo, corpo):
    return tipo, corpo


# A ordem dos fatos é F, C, H, A, E, B, G, D. As letras são embaralhadas de propósito, e as cartas saem em ordem alfabética.
PISTAS = {
    'F': _pista('E-mail', '<div class="cab">De: Renata<br>Para: Igor; Sandro<br>Enviado: <b>segunda, 16h10</b><br>Assunto: painel corrigido<br>Anexo: Program.cs</div>'
                '<p>Pessoal, o painel não lia a <b>última linha</b> do arquivo do coletor. Corrigi. Segue o programa. Troquem na máquina de vocês.</p>'),
    'C': _pista('Bilhete colado no computador da linha', '<div class="bilhete">Incluí a <b>prensa nova, a P&#8209;09</b>, no painel. Usei a versão da Renata. Já está neste computador.<br><br>Igor, <b>quarta</b>, 9h</div>'),
    'H': _pista('Livro de ocorrências do turno', '<table><tr><th>Dia</th><th>Hora</th><th>O que foi feito</th></tr><tr><td><b>Quinta</b></td><td>19h50</td><td>A engenharia baixou o limite do alerta de 80 para <b>70 °C</b>. '
                'Mudei direto no computador da linha e testei. Funcionou.<br>Sandro</td></tr></table>'),
    'A': _pista('Mensagem da supervisão', '<div class="balao">Sandro, amanhã tem visita. Preciso do <b>nome da linha no título</b> do painel ainda hoje. Consegue?<span><b>sexta</b>, 17h20</span></div>'
                '<div class="balao meu">Consigo. Tenho o programa no meu pendrive.<span>sexta, 17h22</span></div>'),
    'E': _pista('Propriedades do arquivo no computador da linha', '<table><tr><th>Nome</th><td>Program.cs</td></tr><tr><th>Copiado de</th><td>pendrive do Sandro</td></tr><tr><th>Modificado em</th><td><b>sexta, 17h38</b></td></tr>'
                '<tr><th>Substituiu</th><td>um arquivo de quinta, 19h48</td></tr><tr><th>Observação da TI</th><td>a cópia no pendrive foi feita na <b>semana anterior</b></td></tr></table>'),
    'B': _pista('Tela do painel', '<pre>PAINEL DE ALERTAS - Linha de estampagem\nquarta: P-07 com 81,5 °C\nAlertas: 1</pre><p>Foto tirada pela operadora na <b>quarta, 13h55</b>. "Foi o primeiro aviso desde sábado."</p>'),
    'G': _pista('Ordem de manutenção', '<table><tr><th>Máquina</th><td>P-07</td></tr><tr><th>Quando</th><td><b>quarta, 14h15</b></td></tr><tr><th>Motivo</th><td>parou por aquecimento</td></tr><tr><th>Parada</th><td>6 horas</td></tr>'
                '<tr><th>Pergunta</th><td>por que o painel não avisou antes?</td></tr></table>'),
    'D': _pista('Grupo de mensagens da equipe', '<div class="balao">Quem foi o irresponsável que mexeu no painel?<span><b>quarta</b>, 15h02</span></div><div class="balao">Foi o Sandro. É sempre ele.<span>15h03</span></div>'
                '<div class="balao meu">Eu só mudei o título! Se vocês guardassem o arquivo direito, isso não acontecia.<span>15h05</span></div><div class="balao">Ninguém avisa nada nesta equipe.<span>15h06</span></div>'),
}
CENARIOS = {
    '1': ('A equipe vai crescer', ['Hoje são três técnicos. No ano que vem entram mais quatro: serão <b>sete pessoas</b>.', 'O dinheiro para o serviço, no primeiro ano, é <b>zero</b>.', 'O código é da empresa: o repositório precisa ser <b>privado</b>.']),
    '2': ('As tarefas já estão no Jira', ['São três técnicos, e a equipe não vai crescer.', 'A manutenção já controla todas as tarefas no <b>Jira</b>, e quer ver ali qual mudança resolveu cada tarefa.', 'O código é da empresa: o repositório precisa ser <b>privado</b>.']),
    '3': ('A revisão é obrigatória', ['São três técnicos, e a equipe não vai crescer.', 'A direção exige que <b>o próprio site impeça</b> uma mudança sem aprovação. Combinar de boca não basta. O dinheiro para o serviço é zero.', 'O código é da empresa: o repositório precisa ser <b>privado</b>.']),
}
CSS = """* { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1f2328; font-size: 15pt; line-height: 1.42 } p { margin: 9px 0 }
.aba { display: flex; align-items: center; gap: 12px; margin-bottom: 14px; color: #59636e; font-size: 13pt; line-height: 1.2 } .aba strong { background: #E8771E; color: white; font-size: 22pt; border-radius: 9px; padding: 0 14px }
.cab { border-bottom: 2px solid #8c959f; padding-bottom: 8px; margin-bottom: 12px } table { border-collapse: collapse; width: 100%; font-size: 13.5pt } th, td { border: 1px solid #8c959f; padding: 8px 10px; text-align: left; vertical-align: top } th { background: #EEF3F9 }
pre { margin: 0 0 12px; background: #0C0C0C; color: #F2F2F2; border-radius: 8px; padding: 14px; font-family: Consolas, monospace; font-size: 10pt; line-height: 1.6 }
.bilhete { background: #FFF6C9; border: 1px solid #d8c36a; padding: 28px 24px; font-size: 18pt; line-height: 1.5 } .balao { background: #EEF3F9; border-radius: 12px; padding: 9px 13px; margin: 0 40px 9px 0 } .balao.meu { background: #E6F4EA; margin: 0 0 9px 40px }
.balao span { display: block; text-align: right; font-size: 11.5pt; color: #59636e } ul { margin: 6px 0; padding-left: 20px } li { margin-bottom: 14px }"""


def cartas(nav):
    pistas = [f'<section><div class="aba"><strong>{k}</strong><span>{t}</span></div>{c}</section>' for k, (t, c) in sorted(PISTAS.items())]
    cen = [f'<section><div class="aba"><strong>{k}</strong><span>Carta do cenário</span></div><h2>{t}</h2><ul>{"".join(f"<li>{i}</li>" for i in ls)}</ul></section>' for k, (t, ls) in CENARIOS.items()]
    css = CSS + """@page { size: A4 portrait; margin: 0 } main { width: 210mm; display: grid; grid-template-columns: 105mm 105mm; break-after: page } main:last-of-type { break-after: auto }
    section { height: 148mm; padding: 9mm 8mm; border-right: 1px dashed #8c959f; border-bottom: 1px dashed #8c959f; overflow: hidden } h2 { margin: 4px 0 10px; color: #0B4F9C; font-size: 17pt }"""
    grupos = [pistas[:4], pistas[4:], cen]
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>' + ''.join(f'<main>{"".join(g)}</main>' for g in grupos))
    estouro = pag.evaluate("[...document.querySelectorAll('section, pre')].map(s => [s.scrollHeight - s.clientHeight, s.scrollWidth - s.clientWidth])")
    assert max(max(e) for e in estouro) <= 0, estouro
    ATV.mkdir(exist_ok=True)
    pag.pdf(path=str(ATV / 'Cartas_A_Semana_Perdida.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    (ATV / 'img').mkdir(exist_ok=True)
    for nome, itens, col, larg in (('pistas', pistas, 4, 470), ('cenarios', cen, 3, 560)):
        pag = nav.new_page(viewport={'width': col * larg + 60, 'height': 800})
        pag.set_content(f'<meta charset="utf-8"><style>{CSS} main {{ display: grid; grid-template-columns: repeat({col}, {larg - 12}px); gap: 12px; padding: 8px; width: max-content }} section {{ border: 1px solid #8c959f; border-radius: 10px; padding: 16px }} h2 {{ margin: 4px 0 10px; color: #0B4F9C }}</style><main>{"".join(itens)}</main>')
        pag.locator('main').screenshot(path=str(ATV / 'img' / f'cartas_{nome}.png'))
        pag.close()
    print('cartas: 8 pistas e 3 cenários, em 3 páginas')


# ---------------------------------------------------------------- o Quadro de análise do caso (a evidência da aula)
def quadro(nav):
    linha = '<div class="l"></div>'
    vaz = lambda n: '<td></td>' * n
    p1 = f"""<section><header><h1>Quadro de análise do caso: a semana perdida</h1><p>Grupo: <u></u> &nbsp; Turma: <u class="c"></u> &nbsp; Data: <u class="c"></u></p><p>Nomes: <u class="g"></u></p></header>
    <h2>1. O que aconteceu, em três frases</h2>{linha * 4}
    <h2>2. Por que aconteceu</h2><table class="causas"><tr><th>Causas técnicas</th><th class="p">Pista</th><th>Causas de comportamento</th><th class="p">Pista</th></tr>{('<tr>' + vaz(4) + '</tr>') * 4}</table>
    <h2>3. A solução que a empresa adotou</h2><table class="sol"><tr><th style="width:24%">Medida</th><th>Que causa resolve</th><th>O que custa ou complica</th><th style="width:27%">Concordamos? Por quê?</th></tr>
    <tr><td>Repositório privado num serviço em nuvem</td>{vaz(3)}</tr><tr><td>Cada mudança numa branch, com pull request</td>{vaz(3)}</tr><tr><td>Revisão de outra pessoa antes de entrar</td>{vaz(3)}</tr></table>
    <p class="r">Outra solução possível, e o que ela não resolve:</p>{linha * 2}</section>"""
    p2 = f"""<section><h2>4. Os três serviços</h2><table class="serv"><tr><th style="width:25%">Critério</th><th>GitHub</th><th>Bitbucket</th><th>Azure Repos</th></tr>
    {''.join(f'<tr><td>{c}</td>{vaz(3)}</tr>' for c in ('Pessoas no plano gratuito, com repositório privado', 'Como se chama a revisão e o que o revisor faz', 'Com que outras ferramentas combina', 'Critério do grupo:'))}</table>
    <h2>5. A nossa recomendação</h2><p class="r">Cenário nº <u class="c"></u> &nbsp; O que ele exige: <u class="m"></u></p><p class="r">Recomendamos: <u class="m"></u></p><p class="r">Porque (dois argumentos, com um dado da pesquisa):</p>{linha * 3}<p class="r">O que perdemos com esta escolha:</p>{linha}
    <h2>6. Fontes</h2><table class="fontes"><tr><th style="width:16%">Serviço</th><th style="width:30%">Título da página</th><th>Endereço</th><th style="width:15%">Data de acesso</th></tr>{''.join(f'<tr><td>{s}</td>{vaz(3)}</tr>' for s in ('GitHub', 'Bitbucket', 'Azure Repos'))}</table>
    <h2>7. Comentários de quem visitou o quadro</h2><table class="visita"><tr><th style="width:17%">Grupo visitante</th><th>Um argumento forte deste quadro</th><th>Uma pergunta sobre o que está escrito</th></tr>{('<tr>' + vaz(3) + '</tr>') * 2}</table></section>"""
    css = """@page { size: A4 portrait; margin: 0 } * { box-sizing: border-box } body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #1B2430; font-size: 10.5pt } section { width: 210mm; height: 296.5mm; padding: 11mm 12mm; overflow: hidden; break-after: page } section:last-of-type { break-after: auto }
    h1 { margin: 0 0 6px; font-size: 17pt; color: #0B4F9C } h2 { margin: 13px 0 6px; font-size: 12.5pt; color: #0B4F9C } header p, .r { margin: 7px 0 } u { display: inline-block; width: 62mm; border-bottom: 1px solid #5B6B7F; text-decoration: none; height: 13px } u.c { width: 27mm } u.g { width: 165mm } u.m { width: 108mm } .l { border-bottom: 1px solid #9aa5b1; height: 7.4mm }
    table { border-collapse: collapse; width: 100% } th, td { border: 1px solid #5B6B7F; padding: 4px 6px; text-align: left; vertical-align: top; font-weight: normal } th { background: #EEF3F9; font-weight: 600 } .p { width: 13mm } .causas tr:not(:first-child) { height: 15mm } .sol tr:not(:first-child) { height: 28mm } .serv tr:not(:first-child) { height: 18mm } .fontes tr:not(:first-child) { height: 10mm } .visita tr:not(:first-child) { height: 15mm }"""
    pag = nav.new_page()
    pag.set_content(f'<meta charset="utf-8"><style>{css}</style>{p1}{p2}')
    estouro = pag.evaluate("[...document.querySelectorAll('section')].map(s => s.scrollHeight - s.clientHeight)")
    assert max(estouro) <= 0, estouro
    pag.pdf(path=str(ATV / 'Quadro_de_Analise_do_Caso.pdf'), prefer_css_page_size=True, print_background=True)
    pag.set_viewport_size({'width': 1640, 'height': 1130})
    pag.add_style_tag(content='body { display: flex; gap: 10px }')
    (ATV / 'img').mkdir(exist_ok=True)
    pag.screenshot(path=str(ATV / 'img' / 'quadro_de_analise.png'), clip={'x': 0, 'y': 0, 'width': 1598, 'height': 1122})
    pag.close()
    print('quadro: 2 páginas')


if __name__ == '__main__':
    for f in (o_ultimo_apaga, a_nuvem_avisa, solucao_adotada, tres_casas, alertas_por_versao, substituir, comparar_no_vs):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        cartas(nav)
        quadro(nav)
        nav.close()
