# -*- coding: utf-8 -*-
"""Figuras e folhas impressas da Aula 20 de LOG: as cinco peças do parecer, do dado à recomendação, a pasta do parecer, o painel e a UC
inteira; e, para imprimir, o Exemplo de Parecer, a Lista do Parecer, os Cartões do Painel, o Acordo de Trabalho (o plano sem internet) e a
Folha do Aluno, com os critérios das quatro situações de aprendizagem e o plano de estudos.

Pessoas, time, quadras e preços do exemplo são fictícios. Uso: python figuras_a020.py
"""
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

import figuras_a013 as f13
from codigo_a020 import AULA, AVA
from figuras_a011 import AZUL, CINZA, ESCURO, F, LARANJA, MONO, VERDE
from figuras_a017 import LAR_CLARO, ROSA, VERDE_CLARO, VERMELHO, seta
from figuras_a018 import FOLHA_CSS, ROXO, _sem_estouro

ATV, IMG = AULA / 'Atividades', AULA / 'img'
f13.AULA = AULA
salvar = f13.salvar
AZ_CLARO, RX_CLARO = '#EEF3F9', '#F3ECFB'


def tela(w, h):
    im = Image.new('RGB', (w, h), 'white')
    return im, ImageDraw.Draw(im)


def caixa(d, x, y, w, h, cor, fundo, titulo, texto, tt=40, tx=33):
    d.rounded_rectangle((x, y, x + w, y + h), 22, fill=fundo, outline=cor, width=7)
    d.text((x + w / 2, y + 50), titulo, font=F(tt), fill=cor, anchor='mm')
    d.multiline_text((x + w / 2, y + 50 + (h - 50) / 2), texto, font=F(tx, False), fill=ESCURO, anchor='mm', align='center', spacing=13)


def cinco_pecas():
    im, d = tela(1840, 450)
    p = [('1', 'Fatos', 'o que aconteceu,\ncom dia e número', AZUL, AZ_CLARO), ('2', 'Comparação', 'as mesmas\nperguntas para\ntodas as opções', ROXO, RX_CLARO), ('3', 'Recomendação', 'uma escolha,\ncom o porquê', LARANJA, LAR_CLARO),
         ('4', 'O que se perde', 'toda escolha\ncusta alguma\ncoisa', VERMELHO, ROSA), ('5', 'Fontes', 'onde está\ncada dado', VERDE, VERDE_CLARO)]
    for i, (n, t, s, cor, fundo) in enumerate(p):
        x = 14 + i * 368
        caixa(d, x, 90, 340, 330, cor, fundo, '', s)
        d.ellipse((x + 130, 20, x + 210, 100), fill=cor)
        d.text((x + 170, 60), n, font=F(46), fill='white', anchor='mm')
        d.text((x + 170, 150), t, font=F(40), fill=cor, anchor='mm')
    salvar(im, IMG / 'cinco_pecas.png')


def do_dado():
    im, d = tela(1840, 400)
    p = [('O que o time precisa', 'Em abril, a chuva cancelou\n3 dos 8 treinos', AZUL, AZ_CLARO), ('O dado, com a fonte', 'O ginásio é coberto\n(visita de 06/05)', ROXO, RX_CLARO), ('A recomendação', 'Treinar no ginásio,\nporque lá não chove', LARANJA, LAR_CLARO)]
    for i, (t, s, cor, fundo) in enumerate(p):
        x = 14 + i * 630
        caixa(d, x, 30, 550, 250, cor, fundo, t, s, 42, 38)
        if i < 2:
            seta(d, (x + 556, 155), (x + 624, 155), CINZA, 13)
    d.text((920, 345), 'Leia de trás para a frente: "por quê?" leva de volta ao dado, e o dado leva à fonte.', font=F(36, False), fill=ESCURO, anchor='mm')
    salvar(im, IMG / 'do_dado_a_recomendacao.png')


def pasta():
    im, d = tela(1840, 640)
    d.rounded_rectangle((14, 14, 1130, 626), 20, fill='white', outline=CINZA, width=6)
    d.text((50, 62), 'parecer', font=MONO(42), fill=ESCURO, anchor='lm')
    linhas = [('1_o_que_aconteceu.md', 1, 'Aula 19'), ('2_o_que_a_empresa_mudou.md', 2, 'Aula 19'), ('3_o_que_nos_vivemos.md', 3, 'Aula 19'), ('4_comparacao.md', 1, 'hoje'), ('5_recomendacao.md', 2, 'hoje'), ('6_fontes.md', 3, 'hoje'), ('README.md', 3, 'hoje')]
    cores = {1: (AZUL, AZ_CLARO), 2: (LARANJA, LAR_CLARO), 3: (VERDE, VERDE_CLARO)}
    for i, (n, q, quando) in enumerate(linhas):
        y = 104 + i * 73
        cor, fundo = cores[q]
        d.rounded_rectangle((46, y, 1098, y + 62), 10, fill=fundo)
        d.text((70, y + 31), n, font=MONO(36), fill=ESCURO, anchor='lm')
        d.text((800, y + 31), f'pessoa {q}', font=F(33), fill=cor, anchor='lm')
        d.text((1076, y + 31), quando, font=F(30, False), fill=ESCURO, anchor='rm')
    caixa(d, 1240, 60, 580, 240, ROXO, RX_CLARO, 'README.md é a capa', 'O site mostra este texto\nquando alguém abre a pasta.', 40, 34)
    caixa(d, 1240, 350, 580, 240, CINZA, 'white', 'Um arquivo por pessoa', 'Ninguém mexe na linha\nde ninguém: não dá conflito.', 40, 34)
    d.line((1104, 573, 1180, 573, 1180, 180, 1204, 180), fill=ROXO, width=10, joint='curve')
    seta(d, (1190, 180), (1238, 180), ROXO, 10)
    salvar(im, IMG / 'pasta_do_parecer.png')


def painel():
    im, d = tela(1840, 760)
    d.rounded_rectangle((330, 40, 1510, 170), 20, fill=LAR_CLARO, outline=LARANJA, width=7)
    d.text((920, 105), 'Painelistas: uma pessoa de cada trio', font=F(44), fill=LARANJA, anchor='mm')
    d.rounded_rectangle((20, 40, 290, 170), 20, fill=RX_CLARO, outline=ROXO, width=7)
    d.multiline_text((155, 105), 'Mediação:\ndocente', font=F(36), fill=ROXO, anchor='mm', align='center', spacing=10)
    for r in range(2):
        for c in range(14):
            x, y = 300 + c * 95 + r * 40, 270 + r * 80
            d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=AZ_CLARO, outline=AZUL, width=6)
    d.text((920, 430), 'Plateia: escreve uma pergunta no cartão enquanto ouve', font=F(40), fill=AZUL, anchor='mm')
    etapas = [('Abertura', 2, CINZA, '#EEF0F3'), ('Preparo', 5, AZUL, AZ_CLARO), ('Exposições', 12, LARANJA, LAR_CLARO), ('Debate', 8, VERDE, VERDE_CLARO), ('Resumo', 3, ROXO, RX_CLARO)]
    larg = {2: 210, 5: 300, 12: 600, 8: 430, 3: 230}
    x = 25
    for t, m, cor, fundo in etapas:
        w = larg[m]
        d.rounded_rectangle((x, 520, x + w, 700), 16, fill=fundo, outline=cor, width=6)
        d.text((x + w / 2, 580), t, font=F(36), fill=cor, anchor='mm')
        d.text((x + w / 2, 645), f'{m} min', font=F(38), fill=ESCURO, anchor='mm')
        x += w + 5
    salvar(im, IMG / 'painel.png')


def uc_inteira():
    im, d = tela(1840, 700)
    sas = [('SA1', 'Aulas 1 a 4', 'Fechamento\ndo turno', 'contas,\ntipos,\nfluxograma', AZUL, AZ_CLARO), ('SA2', 'Aulas 5 a 8', 'Alerta da\nprensa P-07', 'decisão,\ndepurador,\ncommits', LARANJA, LAR_CLARO),
           ('SA3', 'Aulas 9 a 16', 'Monitor\nde Turno', 'laço, vetor,\nmatriz, arquivo,\nmétodo, GitHub', VERDE, VERDE_CLARO), ('SA4', 'Aulas 17 a 20', 'A semana\nperdida', 'branch, revisão,\nconflito,\nparecer', ROXO, RX_CLARO)]
    d.line((40, 120, 1740, 120), fill='#C9D1DA', width=18)
    seta(d, (1700, 120), (1826, 120), '#9AA5B1', 18)
    for i, (s, a, t, k, cor, fundo) in enumerate(sas):
        x = 20 + i * 455
        d.ellipse((x + 145, 50, x + 285, 190), fill=cor)
        d.text((x + 215, 120), s, font=F(50), fill='white', anchor='mm')
        d.rounded_rectangle((x, 220, x + 430, 680), 22, fill=fundo, outline=cor, width=7)
        d.text((x + 215, 262), a, font=F(33, False), fill=ESCURO, anchor='mm')
        d.multiline_text((x + 215, 350), t, font=F(44), fill=cor, anchor='mm', align='center', spacing=12)
        d.multiline_text((x + 215, 545), k, font=F(39, False), fill=ESCURO, anchor='mm', align='center', spacing=16)
    salvar(im, IMG / 'a_uc_inteira.png')


# ---------------------------------------------------------------- as folhas impressas
Q = '<td class="q"><span class="cx"></span></td>'
EXTRA_CSS = """.parecer h2 { font-size: 15pt; margin-top: 18px } .parecer { font-size: 13pt; line-height: 1.5 } .parecer h2 .n { display: inline-block; width: 12mm; height: 8mm; border: 1.6px solid #1f2328; border-radius: 6px; margin-right: 8px; vertical-align: -1.6mm }
.car { width: 210mm; height: 296.4mm; display: grid; grid-template-columns: 105mm 105mm; grid-auto-rows: 98.8mm } .car > div { padding: 9mm 10mm; border-right: 1px dashed #8c959f; border-bottom: 1px dashed #8c959f; overflow: hidden } .car h2 { margin: 0 0 6px } .car p { margin: 6px 0 0; font-weight: 600 }
.nota { color: #59636e; font-size: 10.5pt } .ass td { height: 10mm } .crit td, .crit th { padding: 3.6px 7px; font-size: 10.8pt; line-height: 1.28 } .crit .sa { background: #0B4F9C; color: white; font-weight: 600 } .cr { width: 13mm; font-weight: 600 } .r { width: 24mm } .linha td { height: 9mm } .plano h2 { margin-top: 11px }"""

EXEMPLO = """<section class="parecer"><h1>Parecer: onde o time deve treinar?</h1><p class="nota">Exemplo para a Atividade 1. Time, quadras, preços e datas fictícios.</p>
<p><b>Para:</b> a comissão do time &nbsp;&nbsp; <b>De:</b> Nina e Davi &nbsp;&nbsp; <b>Data:</b> 10/05</p>
<h2><span class="n"></span>O problema</h2><p>O time treina na quadra da escola, que é descoberta. Em abril, a chuva cancelou 3 dos 8 treinos. O time tem R$ 150 por mês para gastar.</p>
<h2><span class="n"></span>As três quadras</h2><table><tr><th>Pergunta</th><th>Quadra da escola</th><th>Ginásio municipal</th><th>Quadra do clube</th></tr>
<tr><td>Quanto custa por mês?</td><td>Nada [1]</td><td>R$ 120 [2]</td><td>R$ 200 [3]</td></tr><tr><td>É coberta?</td><td>Não [1]</td><td>Sim [2]</td><td>Sim [3]</td></tr><tr><td>Que dias tem livres?</td><td>terça e quinta, 18h</td><td>terça, 19h [2]</td><td>quarta e sexta, 18h [3]</td></tr></table>
<h2><span class="n"></span>O que recomendamos</h2><p>Recomendamos o ginásio municipal. Ele é coberto, e a chuva não cancela mais o treino. Ele custa R$ 100 por mês e cabe no dinheiro do time. A quadra do clube também é coberta, mas passa dos R$ 150.</p>
<h2><span class="n"></span>O que o time perde</h2><p>Um treino por semana: o ginásio só tem a terça-feira livre.</p>
<h2><span class="n"></span>De onde vieram os dados</h2><p>[1] Conversa com a secretaria da escola, em 05/05.<br>[2] Cartaz de preços e horários na entrada do ginásio, lido em 06/05.<br>[3] Conversa com a recepção do clube, em 07/05.</p></section>"""

LISTA = f"""<section><h1>Lista do Parecer</h1><p>Quem escreve confere primeiro. Depois, quem revisa. Revisa-se o <b>texto</b>, e não a pessoa.</p>
<h2>1. Confira</h2><table><tr><th>O parecer...</th><th class="q">Autor</th><th class="q">Revisor</th></tr>
<tr><td><b>1. compara.</b> Os três serviços respondem às mesmas perguntas: três ou mais, sem casa vazia.</td>{Q}{Q}</tr>
<tr><td><b>2. diz de onde veio.</b> Cada dado da tabela tem o número da fonte. Cada fonte tem título, endereço e data.</td>{Q}{Q}</tr>
<tr><td><b>3. recomenda com um porquê.</b> A escolha responde ao que o cenário exige e usa um dado da tabela.</td>{Q}{Q}</tr>
<tr><td><b>4. diz o que se perde</b> com a escolha.</td>{Q}{Q}</tr>
<tr><td><b>5. conta fatos,</b> com o dia ou o número, sem procurar culpado.</td>{Q}{Q}</tr>
<tr><td><b>6. não se contradiz.</b> Os números do texto são os mesmos da tabela e do repositório.</td>{Q}{Q}</tr></table>
<p>Os itens <b>1 e 2</b> são o critério <b>LOG-SA4-CR03</b>.</p>
<h2>2. O comentário, em três partes</h2><div class="tres"><div style="border-color:#0B4F9C;background:#EEF3F9"><b>Vi</b>A tabela diz "até 5". O texto da recomendação diz "até 6".</div><div style="border-color:#E8771E;background:#FDEBD9"><b>Por quê</b>Quem lê não sabe em qual número confiar.</div><div style="border-color:#2E7D32;background:#E6F4EA"><b>Sugestão</b>Conferir na fonte 2 e deixar o mesmo número nos dois lugares.</div></div>
<h2>3. O que não ajuda</h2><table><tr><th style="width:62mm">Em vez de</th><th>Diga</th></tr><tr><td>"Ficou bom."</td><td>"O argumento do preço tem a fonte ao lado. Dá para conferir."</td></tr><tr><td>"Está confuso."</td><td>"Na segunda frase, não achei quem faz a revisão."</td></tr><tr><td>"Eu escreveria de outro jeito."</td><td>Nada. Gosto pessoal não é problema do texto.</td></tr></table>
<h2>4. Como a fonte aparece</h2><table><tr><th>Nº</th><th>Título da página</th><th>Endereço</th><th>Acesso em</th></tr><tr><td>1</td><td>Planos do GitHub</td><td>docs.github.com/pt/ (o endereço inteiro)</td><td>dia/mês/ano</td></tr></table></section>"""

_L = '<div class="l"></div>'
CARTAO = f'<div style="display:block"><h2>Pergunta para o painel</h2><p>Para o trio:</p>{_L}<p>Eles disseram que...</p>{_L * 2}<p>A minha pergunta:</p>{_L * 3}</div>'
CARTOES = f'<div class="car">{CARTAO * 6}</div>'

ACORDO = f"""<section><h1>Acordo de trabalho da equipe</h1><p>Para o dia sem internet. Com internet, o acordo é escrito no arquivo <code>acordo_de_trabalho.md</code> e assinado no <i>pull request</i>.</p><p>Equipe: <u></u> &nbsp; Turma: <u class="c"></u> &nbsp; Data: <u class="c"></u></p>
<p>Cada combinado diz <b>quem</b> faz, <b>o que</b> faz e <b>até quando</b>.</p>
{''.join(f'<h2>{n}. {t}</h2>{_L * 2}' for n, t in enumerate(('Antes de mudar o programa', 'Quando alguém pede revisão', 'No comentário da revisão', 'Quando der conflito', 'Numa urgência'), 1))}
<h2>Vamos reler este acordo em</h2>{_L}
<h2>Li e concordo</h2><table class="ass"><tr><th>Nome</th><th>Assinatura</th></tr>{'<tr><td></td><td></td></tr>' * 4}</table></section>"""

CRITERIOS = {'SA1 — Fechamento do turno': ['Os passos do algoritmo estão na ordem certa', 'O fluxograma usa os símbolos certos, com tudo ligado', 'Cada dado tem o tipo adequado, e a meta é constante', 'Os quatro indicadores estão certos nos três casos', 'O projeto é criado, compilado e executado no Visual Studio', 'Autogestão (nível)'],
             'SA2 — Alerta da prensa P-07': ['Classifica todos os casos, inclusive os limites', 'Combina temperatura e vibração com o operador certo', 'O fluxograma tem a decisão, na ordem do código', 'Acha o defeito com o ponto de interrupção e anota a causa', 'Quatro commits, com mensagens que dizem a mudança', 'Pensamento analítico (nível)'],
             'SA3 — Monitor de Turno': ['Usa laço para validar a entrada e percorrer as leituras', 'Vetor, matriz e contas certas', 'Lê o CSV, trata defeito e arquivo ausente, e grava o relatório', 'Código limpo (nível)', 'GitHub com README e commits das quatro etapas', 'Autonomia (nível)'],
             'SA4 — A semana perdida': ['Pull request com título, descrição e respostas à revisão', 'Resolve o conflito sem perder nada, e os testes passam', 'O parecer compara os três serviços em três critérios, com fontes', 'Revisão de código com sugestões (nível)', 'Inteligência emocional (nível)']}
_crit = ''.join(f'<tr><td class="sa" colspan="4">{sa}</td></tr>' + ''.join(f'<tr><td class="cr">CR{i:02}</td><td>{c}</td><td class="r"></td>{Q}</tr>' for i, c in enumerate(cs, 1)) for sa, cs in CRITERIOS.items())
FOLHA_1 = f"""<section><h1>Os meus critérios na UC</h1><p>Lógica de Programação e Algoritmos &nbsp; Aluno(a): <u></u></p>
<p class="nota">O docente preenche antes da Aula 20 e entrega em particular. A = atende. N = ainda não atende. Nível = 1 a 4. O texto completo de cada critério está nas situações de aprendizagem.</p>
<table class="crit"><tr><th class="cr"></th><th>O critério, em poucas palavras</th><th class="r">Resultado</th><th class="q">Recuperar</th></tr>{_crit}</table>
<p class="nota">A transformação em nota ou menção segue o Regimento da escola. Esta folha não define nota.</p></section>"""
FOLHA_2 = f"""<section class="plano"><h1>O meu plano de estudos</h1><p>Só para quem tem critério a recuperar. É preenchido <b>junto</b> com o docente, no plantão da Aula 20.</p>
<h2>1. O que falta</h2><table class="linha"><tr><th style="width:24mm">Critério</th><th>O que ainda não apareceu no meu trabalho</th></tr>{'<tr><td></td><td></td></tr>' * 3}</table>
<h2>2. O que usar</h2><table class="crit"><tr><th style="width:18mm">SA</th><th>Material, entregue pelo docente</th><th>O caso</th><th class="q">Uso</th></tr>
<tr><td>SA1</td><td>Recuperação da SA1</td><td>Fechamento do turno do setor de embalagem</td>{Q}</tr><tr><td>SA2</td><td>Recuperação da SA2</td><td>Alerta do compressor de ar</td>{Q}</tr><tr><td>SA3</td><td>Recuperação da SA3</td><td>Monitor da estufa de pintura</td>{Q}</tr><tr><td>SA4</td><td>Recuperação da SA4</td><td>A cantina do time</td>{Q}</tr></table>
<h2>3. O que eu vou fazer</h2><table class="linha"><tr><th>Tarefa</th><th style="width:44mm">Entregar até</th><th class="q">Feito</th></tr>{f'<tr><td></td><td></td>{Q}</tr>' * 3}</table>
<h2>4. Quem me ajuda, e quando</h2>{_L}
<h2>5. Combinado</h2><table class="ass"><tr><th>Aluno(a)</th><th>Docente</th><th>Data</th></tr><tr><td></td><td></td><td></td></tr></table>
<h2>6. Resultado (docente)</h2><table class="linha"><tr><th style="width:24mm">Critério</th><th>O que o aluno mostrou</th><th style="width:26mm">A, N ou nível</th><th style="width:30mm">Data</th></tr>{'<tr><td></td><td></td><td></td><td></td></tr>' * 2}</table></section>"""


def folhas(nav):
    (ATV / 'img').mkdir(parents=True, exist_ok=True)
    for pasta_, nome, corpo in ((ATV, 'Exemplo_de_Parecer', EXEMPLO), (ATV, 'Lista_do_Parecer', LISTA), (ATV, 'Cartoes_do_Painel', CARTOES), (ATV, 'Acordo_de_Trabalho', ACORDO), (AVA, 'Folha_do_Aluno', FOLHA_1 + FOLHA_2)):
        pag = nav.new_page(viewport={'width': 794, 'height': 1121})
        pag.set_content(f'<meta charset="utf-8"><title>{nome.replace("_", " ")}</title><style>{FOLHA_CSS}{EXTRA_CSS}</style>{corpo}')
        _sem_estouro(pag, '.car > div' if nome.startswith('Cartoes') else 'section')
        pag.pdf(path=str(pasta_ / f'{nome}.pdf'), prefer_css_page_size=True, print_background=True)
        if pasta_ == ATV:
            pag.screenshot(path=str(ATV / 'img' / f'{nome.lower()}.png'))
        pag.close()
        print('folha:', nome)


if __name__ == '__main__':
    for f in (cinco_pecas, do_dado, pasta, painel, uc_inteira):
        f()
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        folhas(nav)
        nav.close()
