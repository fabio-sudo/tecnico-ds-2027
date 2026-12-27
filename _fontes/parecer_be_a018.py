# -*- coding: utf-8 -*-
"""O parecer da Aula 18 de Back-End: o modelo em Word (para o aluno), a folha para escrever à mão (PDF) e o parecer de exemplo do gabarito
(Word e PDF). Os dados do exemplo são os do Gabarito da Aula 14, seção 9, lidos nas páginas oficiais em 27/12/2026.

Uso: python parecer_be_a018.py        (usa o Microsoft Word para gerar o PDF do exemplo e a prévia do modelo)
"""
import subprocess

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from playwright.sync_api import sync_playwright

import codigo_be_a018 as c
from figuras_be_a006 import sem_estouro
from figuras_be_a018 import BASE

ATV, GAB = c.AULA / 'Atividades', c.DOC / 'Gabaritos'
AZUL, CINZA = RGBColor(0x0B, 0x4F, 0x9C), RGBColor(0x59, 0x63, 0x6E)
LARGURA = 17.0                                      # A4 menos 2 cm de cada lado
PERGUNTA = 'Entre três frameworks, qual a Metalúrgica Horizonte deve adotar para o sistema da oficina?'
CRITERIOS = ('Linguagem', 'Até quando tem suporte', 'Funciona em Windows', 'Fazer API em JSON')

EXEMPLO = {
    'dupla': 'Nina Souza e Rui Prado', 'dia': '27/12/2026',
    'pergunta': PERGUNTA,
    'caso': ['A equipe já programa em C#.', 'Os servidores da empresa são Windows.', 'O sistema precisa durar vários anos.', 'O supervisor e o Front-End vão usar os mesmos dados, pelo navegador.'],
    'nomes': ('ASP.NET Core', 'Django', 'Laravel'),
    'linhas': [('Linguagem', 'C# [1]', 'Python [4]', 'PHP [6]'),
               ('Até quando tem suporte', '.NET 10 (LTS): até 14/11/2028 [2]', '5.2 LTS: até abril de 2028 [3]', 'Versão 13: segurança até 17/03/2028 [6]'),
               ('Funciona em Windows', 'Sim: Windows, Linux e macOS [1]', 'Tem um guia oficial de instalação no Windows [4]', 'A página de instalação tem os passos para Windows [7]'),
               ('Fazer API em JSON', 'Traz as Minimal APIs, feitas para isso [1]', 'Traz o JsonResponse [5]', 'Pode ser usado só como API [7]'),
               ('Nosso: documentação em português', 'Sim [1]', 'Em parte [4]', 'Não, em inglês [7]')],
    'recomendado': 'ASP.NET Core',
    'razoes': [('A linguagem é C#.', '[1]', 'A equipe já programa em C#. Por isso, começa sem aprender outra linguagem.'),
               ('O .NET 10 recebe correções até 14/11/2028.', '[2]', 'O sistema precisa durar. Por isso, dá para planejar com calma a troca para a versão seguinte.'),
               ('Funciona em Windows.', '[1]', 'Os servidores já são Windows. Por isso, a empresa não precisa trocar de sistema.')],
    'outro': [('Nina Souza', 'Se a equipe programasse em Python, eu recomendaria o Django. Ele é feito em Python [4], e a versão 5.2 tem suporte até abril de 2028 [3]. A maior vantagem do ASP.NET Core aqui é a linguagem que a equipe já sabe. Mudando a equipe, a vantagem passa para o Django.'),
              ('Rui Prado', 'Se a Horizonte já tivesse um sistema em PHP, com uma pessoa cuidando dele, eu recomendaria o Laravel. Ele pode ser usado só como API [7], e a empresa ficaria com uma linguagem só para manter. Eu avisaria que a segurança da versão 13 vai até março de 2028 [6].')],
    'fontes': [('Microsoft', 'Visão geral do ASP.NET Core', 'learn.microsoft.com/pt-br/aspnet/core/overview'), ('Microsoft', 'Política de suporte do .NET', 'dotnet.microsoft.com/pt-br/platform/support/policy/dotnet-core'), ('Django', 'Download', 'www.djangoproject.com/download/'),
               ('Django', 'Como instalar o Django no Windows', 'docs.djangoproject.com/pt-br/stable/howto/windows/'), ('Django', 'Objetos de requisição e resposta', 'docs.djangoproject.com/pt-br/stable/ref/request-response/'), ('Laravel', 'Release Notes', 'laravel.com/docs/releases'), ('Laravel', 'Installation', 'laravel.com/docs/installation')],
}
MODELO = {
    'dupla': '[os dois nomes]', 'dia': '[o dia de hoje]', 'pergunta': '[Copie a pergunta da dupla, da Aula 13.]',
    'caso': ['[Um fato da Horizonte que pesa na escolha.]', '[Outro fato.]', '[Mais um, se precisar.]'], 'nomes': ('ASP.NET Core', '[framework 2]', '[framework 3]'),
    'linhas': [(n, '', '', '') for n in CRITERIOS] + [('[Nosso critério]', '', '', '')],
    'recomendado': '[um nome só]', 'razoes': [('[O que a página oficial diz.]', '[nº]', '[O fato da Horizonte. Por isso, ...]'), ('', '', ''), ('', '', '')],
    'outro': [('[Pessoa 1]', '[Se ... mudasse, eu recomendaria ..., porque ... Escreva sem combinar com a outra pessoa.]'), ('[Pessoa 2]', '[A sua situação é diferente da que a outra pessoa escolheu.]')], 'fontes': [('', '', '')] * 6,
}


def sombra(cel, cor):
    e = OxmlElement('w:shd')
    for k, v in (('val', 'clear'), ('color', 'auto'), ('fill', cor)):
        e.set(qn('w:' + k), v)
    cel._tc.get_or_add_tcPr().append(e)


def escreva(par, texto, **f):
    """Um trecho entre colchetes que não é o número de uma fonte é uma dica: sai em cinza e itálico, para a dupla trocar."""
    dica = texto.startswith('[') and not texto[1:2].isdigit()
    r = par.add_run(texto)
    r.bold = f.get('negrito', False)
    if f.get('tam'):
        r.font.size = Pt(f['tam'])
    if dica:
        r.italic, r.font.color.rgb = True, CINZA
    elif f.get('cor') is not None:
        r.font.color.rgb = f['cor']
    return r


def tabela(doc, cabeca, linhas, larguras, alto=None, coluna0=False, tam=11):
    t = doc.add_table(rows=1 + len(linhas), cols=len(cabeca), style='Table Grid')
    t.alignment, t.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    for i, linha in enumerate([cabeca, *linhas]):
        lin = t.rows[i]
        nao = OxmlElement('w:cantSplit')
        lin._tr.get_or_add_trPr().append(nao)
        if i == 0:
            lin._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        elif alto:
            lin.height = Cm(alto)
        for j, texto in enumerate(linha):
            cel = lin.cells[j]
            cel.width = Cm(larguras[j])
            p = cel.paragraphs[0]
            p.paragraph_format.space_before = p.paragraph_format.space_after = Pt(2.5)
            escreva(p, texto, negrito=i == 0 or coluna0 and j == 0, tam=tam)
            if i == 0:
                sombra(cel, 'E6EEF8')
    for j, w in enumerate(larguras):
        t.columns[j].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    doc.paragraphs[-1].paragraph_format.line_spacing = Pt(6)
    return t


def montar(d, destino, exemplo):
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2)
    s.top_margin = s.bottom_margin = Cm(1.8)
    n = doc.styles['Normal']
    n.font.name, n.font.size = 'Calibri', Pt(11)
    n.paragraph_format.space_after = Pt(4)
    lang = OxmlElement('w:lang')
    lang.set(qn('w:val'), 'pt-BR')
    n.element.get_or_add_rPr().append(lang)
    for nome, tam, antes in (('Title', 20, 0), ('Heading 1', 13, 8)):
        e = doc.styles[nome]
        e.font.name, e.font.size, e.font.bold, e.font.color.rgb = 'Calibri', Pt(tam), True, AZUL
        rf = e.element.get_or_add_rPr().get_or_add_rFonts()
        for a in list(rf.attrib):
            if 'Theme' in a or 'theme' in a:
                del rf.attrib[a]
        rf.set(qn('w:ascii'), 'Calibri')
        rf.set(qn('w:hAnsi'), 'Calibri')
        e.paragraph_format.space_before, e.paragraph_format.space_after, e.paragraph_format.keep_with_next = Pt(antes), Pt(3), True
    borda = doc.styles['Title'].element.pPr.find(qn('w:pBdr'))
    if borda is not None:
        doc.styles['Title'].element.pPr.remove(borda)

    doc.add_paragraph('Parecer técnico: o framework da Horizonte', style='Title')
    p = doc.add_paragraph()
    escreva(p, 'De: ', negrito=True)
    escreva(p, d['dupla'])
    escreva(p, '     Para: ', negrito=True)
    escreva(p, 'Metalúrgica Horizonte')
    escreva(p, '     Dia: ', negrito=True)
    escreva(p, d['dia'])
    doc.add_heading('1. A pergunta', 1)
    escreva(doc.add_paragraph(), d['pergunta'])
    doc.add_heading('2. O caso', 1)
    for f in d['caso']:
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(1)
        escreva(p, f)
    doc.add_heading('3. A comparação', 1)
    if not exemplo:
        escreva(doc.add_paragraph(), '[Em cada dado, o número da fonte: C# [1]. Não achou? Escreva "não informado nas páginas que li" e o número delas.]', tam=10)
    tabela(doc, ('Critério', *d['nomes']), d['linhas'], (3.8, 4.4, 4.4, 4.4), None if exemplo else 1.6, True)
    doc.add_heading('4. A recomendação', 1)
    p = doc.add_paragraph()
    escreva(p, 'Recomendamos: ', negrito=True)
    escreva(p, d['recomendado'], negrito=exemplo)
    tabela(doc, ('O fato', 'Fonte', 'Por isso, na Horizonte...'), d['razoes'], (6.2, 1.8, 9.0), None if exemplo else 1.7)
    doc.add_heading('5. Quando recomendaríamos outro', 1).paragraph_format.page_break_before = True
    tabela(doc, ('Quem escreveu', 'A situação, o nome e o motivo'), d['outro'], (3.2, 13.8), None if exemplo else 4)
    doc.add_heading('6. As fontes', 1)
    tabela(doc, ('Nº', 'Quem fez', 'Página', 'Endereço', 'Lida em'), [(f'[{i}]', a, b, e, d['dia'] if exemplo else '') for i, (a, b, e) in enumerate(d['fontes'], 1)], (1.1, 2.2, 4.4, 7.1, 2.2), None if exemplo else 1.2, tam=10)
    p = s.footer.paragraphs[0]
    escreva(p, 'A Metalúrgica Horizonte é fictícia. Os frameworks e as páginas são reais.' + (' Pessoas fictícias. Exemplo do gabarito, só para o docente: páginas lidas em 27/12/2026; confira de novo antes da aula.' if exemplo else ''), tam=8.5, cor=CINZA)
    doc.core_properties.title = 'Parecer técnico: o framework da Horizonte'
    doc.core_properties.author, doc.core_properties.language = 'Programação Back-End', 'pt-BR'
    destino.parent.mkdir(parents=True, exist_ok=True)
    zoom = doc.settings.element.find(qn('w:zoom'))   # o modelo do python-docx vem sem o percentual, que o padrão exige
    if zoom is not None:
        zoom.set(qn('w:percent'), '100')
    doc.save(destino)
    print(destino.name, flush=True)


def pdf(origem, destino):
    """O próprio Word exporta: é a prova de que o arquivo abre nele."""
    ps = f"""$w = New-Object -ComObject Word.Application; $w.Visible = $false; $w.DisplayAlerts = 0
try {{ $d = $w.Documents.Open('{origem}', $false, $true); $d.ExportAsFixedFormat('{destino}', 17); $d.Close($false) }} finally {{ $w.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) }}"""
    r = subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, text=True, errors='replace', timeout=100)
    assert r.returncode == 0 and destino.exists(), r.stderr[-400:]


def folha(nav):
    """Para quem escreve à mão, ou se o laboratório não tiver o Word."""
    css = """@page { size: A4 portrait; margin: 0 } section { width: 210mm; height: 296.5mm; overflow: hidden; padding: 10mm 13mm 8mm; break-after: page; display: flex; flex-direction: column } section:last-child { break-after: auto } h1 { font-size: 18pt; margin: 0 0 2mm; color: #0B4F9C } h2 { font-size: 13pt; margin: 4mm 0 1mm; color: #0B4F9C } p { margin: 0 0 1mm; font-size: 11pt; line-height: 1.5 }
    .l { border-bottom: 1px solid #8c959f; height: 8.2mm } table { font-size: 11pt; table-layout: fixed } td { height: var(--h) } td:first-child { font-weight: 600 } footer { margin-top: auto }"""
    li = lambda n: '<div class="l"></div>' * n
    def tab(cab, linhas, h, larg=''):
        return f'<table style="--h:{h}mm">{larg}<tr>' + ''.join(f'<th>{x}</th>' for x in cab) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in linhas) + '</table>'
    b = lambda n: ('',) * n
    p1 = f'''<section><h1>Parecer técnico: o framework da Horizonte</h1><p><b>De:</b> ____________________________ e ____________________________ &nbsp; <b>Dia:</b> ____/____/______</p><h2>1. A pergunta</h2>{li(2)}<h2>2. O caso: os fatos que pesam na escolha</h2>{li(3)}
      <h2>3. A comparação</h2><p>Em cada dado, escreva o número da fonte: C# [1]. Não achou? "Não informado nas páginas que li".</p>{tab(('Critério', 'ASP.NET Core', '2.', '3.'), [(n, '', '', '') for n in CRITERIOS] + [('Nosso:', '', '', '')], 25, '<colgroup><col style="width:34mm"><col><col><col></colgroup>')}<footer>AT02 · Página 1 de 2 · A Metalúrgica Horizonte é fictícia. Os frameworks e as páginas são reais.</footer></section>'''
    p2 = f'''<section><h2 style="margin-top:0">4. A recomendação</h2><p><b>Recomendamos:</b> ______________________________</p>{tab(('O fato', 'Fonte', 'Por isso, na Horizonte...'), [b(3)] * 3, 21, '<colgroup><col style="width:70mm"><col style="width:17mm"><col></colgroup>')}
      <h2>5. Quando recomendaríamos outro: cada pessoa escreve a sua</h2><p><b>Pessoa 1:</b> ____________________________</p>{li(3)}<p style="margin-top:3mm"><b>Pessoa 2:</b> ____________________________</p>{li(3)}
      <h2>6. As fontes</h2>{tab(('Nº', 'Quem fez', 'Página', 'Endereço', 'Lida em'), [(f'[{i}]', *b(4)) for i in range(1, 8)], 11, '<colgroup><col style="width:11mm"><col style="width:26mm"><col style="width:48mm"><col><col style="width:22mm"></colgroup>')}<footer>AT02 · Página 2 de 2 · A dupla guarda uma foto antes de entregar.</footer></section>'''
    pag = nav.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pag.set_content(f'<meta charset="utf-8"><style>{BASE}{css}</style>{p1}{p2}')
    sem_estouro(pag, 'section')
    pag.pdf(path=str(ATV / 'Folha_do_Parecer_AT02.pdf'), prefer_css_page_size=True, print_background=True)
    pag.close()
    print('folha do parecer: 2 páginas')


if __name__ == '__main__':
    montar(MODELO, ATV / 'Modelo_de_Parecer_AT02.docx', False)
    montar(EXEMPLO, GAB / 'Parecer_de_Exemplo.docx', True)
    pdf(GAB / 'Parecer_de_Exemplo.docx', GAB / 'Parecer_de_Exemplo.pdf')
    pdf(ATV / 'Modelo_de_Parecer_AT02.docx', c.BUILD / 'modelo.pdf')
    with sync_playwright() as p:
        nav = p.chromium.launch(channel='msedge', headless=True)
        folha(nav)
        nav.close()
