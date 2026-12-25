# -*- coding: utf-8 -*-
"""Gera o plano de ensino de BE (md e xlsx), as SAs com os 18 campos do briefing e as referências.

Estrutura conforme MSEP 3.2.1.5 (SENAI, 2019): Etapa 1 Análise prévia (p. 136), Etapa 2 Estruturação das SAs e
planos de aula (a–h, p. 137-142) e Etapa 3 Validação (p. 144). Executar sem -I. O PDF sai de gerar_pdfs_aula.py.
"""
from datetime import date

import plano_oficial as po
import proposta_be as pb
from estilo import FMT_HORAS, RAIZ, novo_wb, salvar, tabela, texto

EM = po.carregar_ementas()['BE']
CAP = {po.id_capacidade('BE', c): c for c in EM['capacidades']}
CON = {c['codigo']: c for c in EM['conhecimentos']}
PASTA = '07_Programacao_Backend'
PASTA_UC = RAIZ / '04_Unidades_Curriculares_AULAS' / PASTA
VERSAO = 'v0.1'
DATA = date(2026, 12, 24)           # data da versão; não muda a cada geração
MSEP_EST = {'Situação-problema': 'MSEP p. 116', 'Estudo de caso': 'MSEP p. 116-117', 'Projeto': 'MSEP p. 118',
            'Pesquisa aplicada': 'MSEP p. 114-115'}
SUB = {s[0]: s for s in po.SUBFUNCOES}
AP = pb.APROVACAO_PLANO
STATUS = (f'Aprovado pelo docente responsável em {date(*AP["data"]):%d/%m/%Y}' if AP
          else 'Proposta aguardando validação do docente responsável')
RODAPE = '*Gerado por `_fontes/gerar_plano_be.py` a partir de `_fontes/proposta_be.py`. Alterações: registrar em ' \
         '`09_Historico_de_Alteracoes`.*'


def h(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.').replace('.', ',')


def minus(t):
    """Primeira letra minúscula, sem mexer em siglas (API)."""
    return t if t[:2].isupper() else t[0].lower() + t[1:]


def curta(c):
    return c.split('-', 1)[1]


def cap_txt(i):
    return f"**{i}** — {CAP[i]['texto']} *(PC p. {CAP[i]['pagina']})*"


def faixa(s):
    return f"A{s['aulas'][0]:02d} a A{s['aulas'][1]:02d}"


def pags(codigos):
    p = sorted({CON[k]['pagina'] for k in codigos})
    return f'p. {p[0]}' if len(p) == 1 else f'p. {p[0]}-{p[-1]}'


def np_md(n):
    return (f"- **{n['id']} — {n['titulo']}** ({n['horas']} h, {minus(n['quando'])}). {n['tarefa']} "
            f"Evidência: {minus(n['evidencia'])}. Devolutiva na "
            f"{minus(n['devolutiva'])}.")


def sa_md(s):
    pres, np = pb.horas(s)
    con = pb.conhecimentos(s, list(CON))
    n = s['aulas'][1] - s['aulas'][0] + 1
    ch = f'{h(pres)} h presenciais ({n} encontros de 225 min)' + (
        f' + {np} h não presenciais = {h(pres + np)} h' if np else '; sem atividade não presencial')
    L = [f"# {s['id']} — {s['titulo']}", '',
         f'> **Status de produção:** {STATUS} · **Versão:** {VERSAO} · **Categoria:** proposta da equipe. '
         'Empresas, pessoas e dados fictícios, criados para fins didáticos.', '',
         '## 1. Identificação', '', '| Campo | Valor |', '|---|---|', f"| Código | {s['id']} |", f"| Título | {s['titulo']} |",
         f"| Estratégia | {s['estrategia']} ({MSEP_EST[s['estrategia']]}) |", '| Módulo | Específico I (PC p. 22) |',
         f"| Semestre | {s['semestre']}º (variante 3S, PC p. 23) |", '',
         '## 2. Unidade curricular', '', 'Programação Back-End (BE), 225 h, PC p. 48-51.', '',
         '## 3. Carga horária', '', ch + '.', '', '## 4. Aulas relacionadas', '']
    L += [f'- **BE-A{a[0]:03d}** — {a[2]}' for a in pb.aulas_da(s['id'])]
    if s['np']:
        L += ['', 'Atividades não presenciais:', ''] + [np_md(x) for x in pb.np_da(s['id'])]
    L += ['', '## 5. Capacidades técnicas', ''] + [f'- {cap_txt(c)}' for c in pb.capacidades(s, 'CT')]
    L += ['', '## 6. Capacidades socioemocionais', ''] + [f'- {cap_txt(c)}' for c in pb.capacidades(s, 'CS')]
    L += ['', f'## 7. Conhecimentos (ementa, PC {pags(con)})', ''] + [f"- {k} {CON[k]['texto']}" for k in con]
    L += ['', '## 8. Estratégia de aprendizagem desafiadora', '',
          f"{s['estrategia']} — {MSEP_EST[s['estrategia']]}. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).", '',
          '## 9. Contextualização profissional', '']
    if s['id'] != 'BE-SA6':
        L += [pb.EMPRESA, '']
    L += [s['contextualizacao'], '', '## 10. Desafio', '', s['desafio'], '', '## 11. Resultados esperados', '']
    L += [f'- {x}' for x in s['resultados']]
    L += ['', '## 12. Recursos disponíveis', ''] + [f'- {x}' for x in s['recursos']]
    L += ['', '## 13. Etapas de desenvolvimento', ''] + [f'{i}. {x}' for i, x in enumerate(s['etapas'], 1)]
    L += ['', '## 14. Critérios de avaliação', '',
          'Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em '
          'menção ou nota depende do Regimento da unidade (PEN-04).', '', '| Id | Tipo | Capacidades | Critério |',
          '|---|---|---|---|']
    L += [f"| {s['id']}-CR{i:02d} | {'Dicotômico' if tp == 'D' else 'Gradual'} | {', '.join(c)} | {t} |"
          for i, (tp, c, t) in enumerate(s['criterios'], 1)]
    L += ['', '## 15. Instrumentos de avaliação', ''] + [f'- {x}' for x in s['instrumentos']]
    L += ['', '## 16. Evidências', ''] + [f'- {x}' for x in s['evidencias']]
    L += ['', '## 17. Orientações ao docente', '',
          f"- Treino antes do desafio, com exemplo do cotidiano: {minus(s['treino'])}."]
    L += [f'- {x}' for x in s['orientacoes']]
    L += ['', '## 18. Estratégias de recuperação', '', s['recuperacao'], '', '---', RODAPE]
    return '\n'.join(L) + '\n'


def consolidar(campo):
    onde = {}
    for s in pb.SAS:
        for x in s[campo]:
            onde.setdefault(x, []).append(curta(s['id']))
    return [f"- {x} *({', '.join(v)})*" for x, v in onde.items()]


def quadro_resumo():
    L = ['| SA | Título | Estratégia | Aulas | Horas (presenciais + não presenciais) | Peso |', '|---|---|---|---|---|---|']
    for s in pb.SAS:
        p, n = pb.horas(s)
        L.append(f"| {curta(s['id'])} | {s['titulo']} | {s['estrategia']} | {faixa(s)} | {h(p)} + {n} = {h(p + n)} | "
                 f"{s['peso']}% |")
    L.append('| **Total** | | | **52 encontros** | **195 + 30 = 225** | **100%** |')
    return L


DECISOES = [
    ('As seis situações de aprendizagem e as estratégias', 'Duas situações-problema no 1º semestre; pesquisa aplicada, dois '
     'projetos e um estudo de caso no 2º'),
    ('Um sistema só, do começo ao fim', 'A oficina de manutenção da Metalúrgica Horizonte começa em console, vira API, ganha '
     'painel e termina protegida e publicada'),
    ('Tecnologias', 'C# e .NET 10, ASP.NET Core (API e MVC), Entity Framework Core 10 com SQL Server, SignalR, Swagger, Postman '
     'e Insomnia, no Visual Studio 2026 Community. SignalR, Swagger UI e Insomnia entraram na sequência tecnológica '
     'com a aprovação'),
    ('Pesos', '12/12/12/32/22/10, acompanhando as horas, como em Lógica'),
    ('Horas não presenciais', 'Seis atividades de 5 h, cada uma com roteiro, evidência e devolutiva em aula. A plataforma e o '
     'registro dependem da coordenação (PEN-09)'),
    ('Publicação da aplicação', 'Só na rede local do laboratório, com dados fictícios. Nada vai para a internet nem para a nuvem'),
]


def plano_md():
    ct = [c for c in CAP if '-CT' in c]
    cs = [c for c in CAP if '-CS' in c]
    capa = (f'> **APROVADO {AP["versao_plano"]}** pelo docente responsável em {date(*AP["data"]):%d/%m/%Y} (MSEP 3.2.1.5, Etapa '
            '3, p. 144). Ciência das coordenações: pendente (PEN-13).' if AP else
            f'> **PROPOSTA {VERSAO}, de {DATA:%d/%m/%Y} — aguardando validação do docente responsável** (MSEP 3.2.1.5, Etapa 3, p. '
            '144). Nenhuma aula foi produzida: as aulas começam depois da aprovação deste plano.')
    L = ['# Plano de Ensino — Programação Back-End (BE)', '', capa, '',
         '| Campo | Valor | Fonte |', '|---|---|---|',
         '| Curso | Técnico em Desenvolvimento de Sistemas | PC p. 4 |',
         f"| Unidade curricular | Programação Back-End | PC p. 22 e {EM['pagina_inicial']} |",
         '| Módulo | Específico I | PC p. 22 |',
         '| Carga horária | 225 h = 195 h presenciais + 30 h não presenciais | PC p. 22 e 23 |',
         '| Semestres | 1º: 45 h + 10 h não presenciais · 2º: 150 h + 20 h não presenciais | PC p. 23 |',
         '| Encontros | 52 × 225 min: 12 no 1º semestre e 40 no 2º (datas simuladas, PEN-01) | Cronograma mestre |',
         '| Docente | (preencher) | — |', '| Responsáveis pela validação | (pendente, PEN-13) | — |', '',
         '## O plano em resumo', '',
         'No 1º semestre a turma aprende a programar com objetos e faz o sistema da oficina de manutenção em console. No 2º, esse '
         'mesmo sistema vai para a web: primeiro a API, depois o banco de dados, depois o painel na tela. No fim, ele ganha login '
         'e é publicado na rede do laboratório.', ''] + quadro_resumo() + [
         '', 'Em cada situação de aprendizagem, o assunto novo aparece primeiro em um treino com exemplo do cotidiano e só depois '
             'no desafio da oficina:', '']
    L += [f"- **{curta(s['id'])}:** {minus(s['treino'])}." for s in pb.SAS]
    L += ['', '### Decisões aprovadas' if AP else '### Decisões para validar', '', '| N.º | Decisão | Proposta |', '|---|---|---|']
    L += [f'| {i} | {a} | {b} |' for i, (a, b) in enumerate(DECISOES, 1)]

    L += ['', '## Etapa 1 — Análise prévia (MSEP p. 136)', '', '### a) Análise do Plano de Curso', '',
          f"- **Competência geral (PC p. 13):** {po.CURSO['CompetenciaGeral']}",
          f"- **Objetivo da UC (PC p. {EM['pagina_objetivo']}):** {EM['objetivo']}",
          '- **Subfunções relacionadas (proposta da equipe, não explícita no Plano):** ' + '; '.join(
              f'{c} {SUB[c][2]} (PC p. {SUB[c][3]}) — {m}' for c, m in po.UC_SUBFUNCAO_PROPOSTA['BE']) + '.',
          '- **Ambiente pedagógico (PC p. 51):** ' + '; '.join(a['texto'] for a in EM['ambiente']) + '.',
          f"- **Recomendações metodológicas (PC p. 51):** {EM['recomendacoes']}",
          '- **Referências do Plano (PC p. 51):** no fim deste documento.', '',
          '**Por que C# (DIV-06).** As capacidades da UC não fixam linguagem: pedem orientação a objetos, frameworks, API, banco '
          'de dados e publicação (PC p. 48-49). Python, Java, JavaScript, PHP e Ruby aparecem nas recomendações, como exemplos '
          '(PC p. 51). O briefing define C# para o Back-End, a turma já programa em C# desde Lógica e uma das referências '
          'básicas da UC trata de ASP.NET MVC. C# com ASP.NET Core é, portanto, escolha do projeto compatível com a ementa, e '
          'não exigência do Plano. Os frameworks recomendados são estudados e comparados na SA3.', '',
          '### b) Análise da unidade curricular', '', f'**{len(ct)} capacidades técnicas** (PC p. 48-49):', '']
    L += [f'- {cap_txt(c)}' for c in ct]
    L += ['', f'**{len(cs)} capacidades socioemocionais** (PC p. 49):', ''] + [f'- {cap_txt(c)}' for c in cs]
    L += ['', f"**{len(CON)} itens de conhecimento** (PC p. 48-51), em 9 blocos:", '']
    L += [f"- {k['codigo']} {k['texto']}" for k in EM['conhecimentos'] if k['nivel'] == 1]
    L += ['', '**Conhecimentos instrumentais** (usados como meio, sem constar nominalmente da ementa): listas e LINQ, exceções, '
              'programação assíncrona, injeção de dependência, DTO, testes unitários e de integração, CORS, login e token. A '
              'segurança é recomendação do Plano (PC p. 51); os testes unitários estão no perfil profissional (padrão 1.2.2, PC '
              'p. 14); os demais vêm do briefing. Ficam nas orientações ao docente.', '',
          '**Exigências do briefing e onde aparecem:**', '', '| Exigência | Aulas |', '|---|---|']
    L += [f'| {a} | {b} |' for a, b in pb.BRIEFING]
    L += ['', '**Relação com outras unidades curriculares.** BE começa no 1º semestre, antes do fim de Lógica (DIV-04). A ordem das '
              'aulas foi montada para cada assunto chegar depois da base de que precisa:', '',
          '| UC | O que BE precisa ou entrega | Situação no cronograma simulado |', '|---|---|---|']
    L += [f'| {a} | {b} | {c} |' for a, b, c in pb.DEPENDENCIAS]
    L += ['', '### c) Análise do perfil da turma', '',
          '**Pendente (PEN-07).** O diagnóstico é feito duas vezes (MSEP p. 125 e 152): na A01, sobre variáveis, decisões, '
          'repetição e vetores de Lógica; na A13, na volta das férias, sobre objetos, classes e listas. O resultado ajusta o '
          'treino e forma as duplas. Também se verifica quem tem computador fora da escola, por causa das atividades não '
          'presenciais.', '',
          '## Etapa 2 — Situações de aprendizagem e planos de aula (MSEP p. 137-142)', '',
          '### a) Capacidades e conhecimentos e b) estratégias desafiadoras (p. 137)', '',
          '| SA | Estratégia | Capacidades técnicas | Socioemocional | Itens de conhecimento |', '|---|---|---|---|---|']
    for s in pb.SAS:
        L.append(f"| {curta(s['id'])} | {s['estrategia']} ({MSEP_EST[s['estrategia']]}) | "
                 f"{', '.join(curta(c) for c in pb.capacidades(s, 'CT'))} | "
                 f"{', '.join(curta(c) for c in pb.capacidades(s, 'CS'))} | {len(pb.conhecimentos(s, list(CON)))} |")
    L += ['', 'As quatro estratégias da MSEP são usadas. A pesquisa aplicada fica na escolha do framework, porque a capacidade 8 '
              'pede justamente definir o framework. Os itens de conhecimento se repetem entre as SAs: são apresentados em uma e '
              'praticados em outras.', '',
          '### c) Contextualização e desafio (p. 138)', '',
          'Descritos em cada SA (campos 9 e 10, pasta `Situacoes_de_Aprendizagem`).', '',
          '### d) Estratégias de ensino (p. 139; exemplos nas p. 121-124)', '',
          'Exposição dialogada, demonstração, atividade prática guiada, desafio, trabalho em grupo, dinâmica de grupo, '
          'gameficação, revisão em pares, seminário, painel temático e pesquisa orientada. As atividades não presenciais '
          'aproveitam a ideia da sala de aula invertida (MSEP p. 124): o aluno pratica fora e a aula parte do que ele trouxe. A '
          'estratégia de cada aula está nas tabelas do item h).', '',
          '### e) Recursos didáticos e ambientes (p. 140)', '',
          'Ambientes do Plano (PC p. 51): laboratórios com um computador por aluno, coworking e biblioteca. Recursos das seis SAs '
          '(campo 12):', ''] + consolidar('recursos')
    L += ['', '**A confirmar com a TI da unidade (PEN-05):** instalação do SQL Server e do Management Studio, uso do Postman e do '
              'Insomnia sem conta e liberação de um computador para servir o sistema na rede do laboratório. Alternativas já '
              'previstas: o SQL Server LocalDB, que pode ser instalado com o Visual Studio, e os arquivos `.http` do próprio Visual Studio.', '',
          '### f) Critérios de avaliação (p. 141) e g) instrumentos (p. 142)', '',
          f"São {sum(len(s['criterios']) for s in pb.SAS)} critérios, listados no campo 14 de cada SA: "
          f"{sum(1 for s in pb.SAS for c in s['criterios'] if c[0] == 'D')} dicotômicos (atende ou não atende) e "
          f"{sum(1 for s in pb.SAS for c in s['criterios'] if c[0] == 'G')} graduais, com rubrica de 4 níveis (MSEP p. 129-133). "
          'Os instrumentos são prova prática, lista de verificação, ficha de observação, portfólio, relatório e autoavaliação '
          '(MSEP p. 126-129).', '',
          'O peso de cada SA acompanha as horas: ' + ', '.join(f'{curta(k)} {v}%' for k, v in pb.PESOS_SA.items()) + '. A conversão '
          'em nota ou conceito, a forma de registrar o resultado no fim do 1º semestre e as regras de aprovação dependem do '
          'Regimento Comum (RE 20/22) e da Proposta Pedagógica da unidade (PC p. 69; PEN-04).', '',
          '**Funções da avaliação (MSEP p. 125):** diagnóstica na A01 e na A13; formativa em todas as aulas; somativa nas aulas ' +
          ', '.join(f"A{s['aulas'][1]:02d}" for s in pb.SAS[:-1]) + f" e A{pb.SAS[-1]['aulas'][1]:02d}. **Recuperação (MSEP p. "
          '157):** contínua durante as SAs, paralela no fim de cada SA e com tempo reservado na A12, no fim do 1º semestre, e na '
          'A52, no fim da UC.', '',
          '**Evidências de aprendizagem** (campo 16 de cada SA):', ''] + consolidar('evidencias')
    L += ['', '### h) Aulas (p. 142)', '',
          'As capacidades e os conhecimentos usam os códigos da ementa. As horas abaixo do número da aula são a carga horária '
          'presencial acumulada.', '']
    for s in pb.SAS:
        p, n = pb.horas(s)
        L += [f"#### {curta(s['id'])} — {s['titulo']} ({faixa(s)}, {h(p)} h" + (f' + {n} h não presenciais' if n else '') + ')', '',
              '| Aula | Tema | O que a turma faz | Entregável | Capacidades e conhecimentos | Estratégias e avaliação |',
              '|---|---|---|---|---|---|']
        for a in pb.aulas_da(s['id']):
            L.append(f"| **A{a[0]:02d}**<br>{h(a[0] * 3.75)}\u00a0h | {a[2]}<br>*Nível: {minus(a[9])}* | "
                     f"{a[6].replace('List<T>', '`List<T>`')} | {a[7]} | "
                     f"{', '.join(curta(c) for c in a[3])}<br>{', '.join(a[4])} | {a[5]}<br>**Avaliação:** {minus(a[8])} |")
        L.append('')
    L += ['Cada aula tem o próprio plano (seções A a I do briefing) e é aprovada uma a uma.' if AP else
          'Cada aula terá o próprio plano (seções A a I do briefing), **depois da aprovação deste plano de ensino**.', '',
          '### Atividades não presenciais (30 h)', '',
          'O quadro do Plano prevê 10 h no 1º semestre e 20 h no 2º (PC p. 23), mas não diz como cumpri-las (DIV-02). A proposta é '
          'dividir em seis atividades de 5 h, com roteiro impresso ou em PDF. Quem não tiver computador fora da escola usa o '
          'laboratório, o coworking ou a biblioteca em horário a combinar com a coordenação.', '']
    L += [np_md(x) for x in pb.NAO_PRESENCIAIS]
    L += ['', '## Conferência da proposta', '',
          'Feita pelo programa `proposta_be.py`, que compara a proposta com a ementa e com o quadro oficial:', '',
          '- 45 h + 10 h no 1º semestre e 150 h + 20 h no 2º, iguais ao quadro do Plano (PC p. 23). Total: 225 h.',
          f'- {len(ct)} de {len(ct)} capacidades técnicas e {len(cs)} de {len(cs)} socioemocionais aparecem em aula, têm critério '
          'de avaliação e são verificadas na aula de entrega da SA.',
          f'- {len(CON)} de {len(CON)} itens de conhecimento aparecem em pelo menos uma aula. Nenhum código fora da ementa.',
          '- Nenhuma situação de aprendizagem atravessa a virada do semestre.', '',
          '**Teste técnico prévio (24/12/2026).** Um protótipo pequeno, feito fora do material, confirmou que página MVC, rotas da '
          'API (respostas 200, 201, 400 e 404), envio de arquivo, canal do SignalR e Swagger funcionam juntos em um só projeto do '
          '.NET 10, e que a versão publicada é gerada. **Ainda não testados:** Entity Framework Core com SQL Server, testes com '
          'xUnit e de integração, login, token e acesso pela rede. Serão testados na preparação das aulas correspondentes.', '',
          '## Etapa 3 — Validação (MSEP p. 144)', '', '| Item | Responsável | Data | Parecer | Status |', '|---|---|---|---|---|']
    if AP:
        L.append(f"| Plano de ensino de BE {AP['versao_plano']} | {AP['responsavel']} | {date(*AP['data']):%d/%m/%Y} | "
                 f"{AP['parecer']} | Aprovado |")
    else:
        L.append(f'| Plano de ensino de BE {VERSAO} | Docente responsável | | | Aguardando validação |')
    L += [f'| Plano de ensino de BE {VERSAO} | (coordenação técnica) | | | Ciência pendente (PEN-13) |',
          f'| Plano de ensino de BE {VERSAO} | (coordenação pedagógica) | | | Ciência pendente (PEN-13) |', '',
          '## Referências bibliográficas', '',
          'Do Plano de Curso (PC p. 51). Disponibilidade na biblioteca: **verificar** (PEN-12). As obras são de linguagens e versões '
          'anteriores às usadas aqui; servem para os conceitos, e o código segue a documentação oficial.', '', '**Básicas**', '']
    L += [f"- {r['texto']}" for r in EM['ref_basicas']] + ['', '**Complementares**', '']
    L += [f"- {r['texto']}" for r in EM['ref_complementares']]
    L += ['', 'Documentação técnica oficial: ver `../Referencias.md`.', '', '## Histórico do plano', '',
          f'- **{VERSAO} ({DATA:%d/%m/%Y}):** proposta inicial, para validação.' + (
              f' Aprovada em {date(*AP["data"]):%d/%m/%Y}, sem ajustes.' if AP else ''), '', '---', RODAPE]
    return '\n'.join(L) + '\n'


def plano_xlsx():
    wb = novo_wb()
    ws = wb.create_sheet('LEIA-ME')
    texto(ws, [('t', f'Plano de Ensino — BE ({VERSAO})'),
               ('b', f'{STATUS}. Documento principal: Plano_de_Ensino_BE.md (mesma pasta).'),
               'Abas: SAs, Criterios, Aulas, Nao_Presenciais, Cobertura_Capacidades (matriz capacidade × aula) e '
               'Cobertura_Conhecimentos.', 'Empresas, pessoas e dados das situações são fictícios.'])
    ws = wb.create_sheet('SAs')
    tabela(ws, ['IdSA', 'Titulo', 'Estrategia', 'FonteMSEP', 'Semestre', 'AulaInicial', 'AulaFinal', 'HorasPresenciais',
                'HorasNaoPresenciais', 'Capacidades', 'Socioemocionais', 'PesoProposto'],
           [[s['id'], s['titulo'], s['estrategia'], MSEP_EST[s['estrategia']], s['semestre'], *s['aulas'], *pb.horas(s),
             ', '.join(pb.capacidades(s, 'CT')), ', '.join(pb.capacidades(s, 'CS')), s['peso'] / 100] for s in pb.SAS],
           'tbSAsBE', formatos={'PesoProposto': '0%', 'HorasPresenciais': FMT_HORAS, 'HorasNaoPresenciais': FMT_HORAS},
           larguras={'Titulo': 44, 'Capacidades': 60})
    ws = wb.create_sheet('Criterios')
    tabela(ws, ['IdCriterio', 'IdSA', 'Tipo', 'Capacidades', 'Criterio'],
           [[f"{s['id']}-CR{i:02d}", s['id'], 'Dicotômico' if tp == 'D' else 'Gradual', ', '.join(c), t]
            for s in pb.SAS for i, (tp, c, t) in enumerate(s['criterios'], 1)], 'tbCriteriosBE',
           larguras={'Criterio': 90, 'Capacidades': 26}, quebra=('Criterio',))
    ws = wb.create_sheet('Aulas')
    sem = lambda n: next(k for k, (i, f) in pb.AULAS_SEMESTRE.items() if i <= n <= f)
    tabela(ws, ['CodigoAula', 'Semestre', 'IdSA', 'Tema', 'Capacidades', 'Conhecimentos', 'EstrategiasEnsino',
                'AtividadePrincipal', 'Entregavel', 'Avaliacao', 'Complexidade', 'DuracaoMin', 'CHAcumulada', 'StatusProducao'],
           [[f'BE-A{a[0]:03d}', sem(a[0]), a[1], a[2], ', '.join(a[3]), ', '.join(a[4]), a[5], a[6], a[7], a[8], a[9],
             pb.DURACAO_MIN, a[0] * pb.DURACAO_MIN / 60, 'Não iniciado'] for a in pb.AULAS], 'tbAulasBE',
           formatos={'CHAcumulada': FMT_HORAS}, larguras={'Tema': 44, 'AtividadePrincipal': 50, 'Capacidades': 40})
    ws = wb.create_sheet('Nao_Presenciais')
    tabela(ws, ['IdAtividade', 'IdSA', 'Semestre', 'Horas', 'Quando', 'Titulo', 'Capacidades', 'Conhecimentos', 'Tarefa',
                'Evidencia', 'Devolutiva'],
           [[n['id'], n['sa'], n['semestre'], n['horas'], n['quando'], n['titulo'], ', '.join(n['capacidades']),
             ', '.join(n['conhecimentos']), n['tarefa'], n['evidencia'], n['devolutiva']] for n in pb.NAO_PRESENCIAIS],
           'tbNaoPresenciaisBE', larguras={'Titulo': 40, 'Tarefa': 90, 'Evidencia': 44, 'Devolutiva': 44}, quebra=('Tarefa',))
    estreitas = {f'A{a[0]:02d}': 5 for a in pb.AULAS}
    ws = wb.create_sheet('Cobertura_Capacidades')
    lin = []
    for i, c in CAP.items():
        m = ['●' if i in a[3] else '' for a in pb.AULAS]
        lin.append([i, c['texto']] + m + [sum(1 for x in m if x)])
    tabela(ws, ['IdCapacidade', 'Capacidade', *estreitas, 'TotalAulas'], lin, 'tbCoberturaCapBE',
           larguras={'Capacidade': 60, **estreitas})
    ws = wb.create_sheet('Cobertura_Conhecimentos')
    lin = []
    for k, c in CON.items():
        m = ['●' if k in a[4] else '' for a in pb.AULAS]
        lin.append([k, c['texto']] + m + [sum(1 for x in m if x)])
    tabela(ws, ['Codigo', 'Conhecimento', *estreitas, 'TotalAulas'], lin, 'tbCoberturaConBE',
           larguras={'Conhecimento': 50, **estreitas})
    return salvar(wb, PASTA_UC / 'Plano_de_Ensino' / 'Plano_de_Ensino_BE.xlsx')


def readme_md():
    """Página da unidade curricular (o gerar_estrutura.py não mexe nela)."""
    prod = pb.PRODUCAO_AULAS
    aprov = sum(p['status'] == 'Aprovado' for p in prod.values())
    sit = (f'**Plano de ensino aprovado em {date(*AP["data"]):%d/%m/%Y}.** {aprov} de {len(pb.AULAS)} aulas aprovadas.' if AP else
           f'**Plano de ensino {VERSAO} aguardando validação.** Nenhuma aula foi produzida ainda.')
    L = ['# Programação Back-End', '', '[← Início do repositório](../../../README.md)', '', f'> {sit}', '',
         '## Por onde começar', '']
    if prod:
        L += ['1. **Para dar uma aula**, abra a página dela na tabela "Aulas". Ela traz os quatro passos: preparar, entregar aos '
              'alunos, dar a aula e registrar.', '2. Para ver o caminho da unidade, abra o '
              '[plano de ensino](Plano_de_Ensino/Plano_de_Ensino_BE.md) ([PDF](Plano_de_Ensino/Plano_de_Ensino_BE.pdf)).',
              '3. Os guias das ferramentas são os mesmos de Lógica: '
              '[Visual Studio](../01_Logica_de_Programacao/Ferramentas/Guia_Visual_Studio.md), '
              '[Git](../01_Logica_de_Programacao/Ferramentas/Guia_Git.md) e '
              '[draw.io](../01_Logica_de_Programacao/Ferramentas/Guia_drawio.md).',
              '4. [Referências](Referencias.md) do Plano de Curso e documentação oficial.', '',
              '## Aulas', '', '| Aula | SA | Tema | O que o aluno entrega | Situação | Atalhos |', '|---|---|---|---|---|---|']
        for a in pb.AULAS:
            if a[0] not in prod:
                continue
            d = f'Aula_{a[0]:03d}'
            nome = {'Aprovado': 'Aprovada'}.get(prod[a[0]]['status'], prod[a[0]]['status'])
            L.append(f'| {a[0]} | [{a[1].replace("BE-", "")}](Situacoes_de_Aprendizagem/{a[1]}.md) | [{a[2]}]({d}/README.md) | {a[7]} | '
                     f'{nome} | [Guia]({d}/Material_do_Docente/Guia_do_Docente.md) · [Slides]({d}/Apresentacao.pptx) · '
                     f'[Atividades]({d}/Atividades/Atividades_Aula_{a[0]:03d}.pdf) |')
        falta = len(pb.AULAS) - len(prod)
        L += ['', f'As outras {falta} aulas entram nesta tabela quando forem produzidas. O tema de cada uma está no plano de '
              'ensino.', '']
    else:
        L += ['1. [Plano de ensino](Plano_de_Ensino/Plano_de_Ensino_BE.md) ([PDF](Plano_de_Ensino/Plano_de_Ensino_BE.pdf)): começa por '
              'um resumo e pelas ' + ('decisões aprovadas.' if AP else 'decisões para validar.'),
              '2. As situações de aprendizagem, na tabela abaixo.', '3. [Referências](Referencias.md) do Plano de Curso e documentação '
              'oficial.', '']
    L += ['## Situações de aprendizagem', '', '| SA | Título | Estratégia | Aulas | Horas | Peso |', '|---|---|---|---|---|---|']
    for s in pb.SAS:
        L.append(f"| [{s['id']}](Situacoes_de_Aprendizagem/{s['id']}.md) | {s['titulo']} | {s['estrategia']} | {faixa(s)} | "
                 f"{h(sum(pb.horas(s)))} | {s['peso']}% |")
    L += ['', 'As horas incluem as atividades não presenciais.', '', '## O que o Plano de Curso (PC) define', '',
          '| Campo | Valor |', '|---|---|', '| Módulo | Específico I (PC p. 22) |', '| Carga horária | 225 h (PC p. 22) |',
          '| Distribuição | 1º semestre: 45 h + 10 h não presenciais; 2º semestre: 150 h + 20 h não presenciais (PC p. 23) |',
          f"| Ementa | PC p. {EM['pagina_inicial']}-{EM['pagina_final']} |",
          f"| Capacidades | {sum('-CT' in c for c in CAP)} técnicas + {sum('-CS' in c for c in CAP)} socioemocionais |",
          f'| Conhecimentos | {len(CON)} itens |', '', '## O que tem na pasta', '',
          '- `Plano_de_Ensino/`: o plano em Markdown e PDF e a planilha com a cobertura de capacidades e conhecimentos.',
          '- `Situacoes_de_Aprendizagem/`: um arquivo por situação, com os 18 campos do briefing.',
          '- `Cronograma.xlsx`: extrato do cronograma mestre, com datas simuladas (não editar aqui).', '- `Aula_nnn/`: criada quando a aula for produzida.', '',
          'Ordem de produção (briefing, seção 16): plano de ensino aprovado → aulas uma a uma, cada uma aprovada antes da próxima.']
    return '\n'.join(L) + '\n'


DOCS = [   # (autor, título, endereço, para quê) — páginas abertas e conferidas em 24/12/2026
    ('Microsoft', 'Programação orientada a objetos (C#)', 'https://learn.microsoft.com/pt-br/dotnet/csharp/fundamentals/object-oriented/', 'SA1 e SA2'),
    ('Microsoft', 'Tipos aninhados (guia de programação em C#)', 'https://learn.microsoft.com/pt-br/dotnet/csharp/programming-guide/classes-and-structs/nested-types', 'A10'),
    ('Microsoft', 'Serialização JSON no .NET', 'https://learn.microsoft.com/pt-br/dotnet/standard/serialization/system-text-json/overview', 'A11 e A42'),
    ('Microsoft', 'LINQ to XML', 'https://learn.microsoft.com/pt-br/dotnet/standard/linq/linq-xml-overview', 'A42'),
    ('MDN', 'HTTP', 'https://developer.mozilla.org/pt-BR/docs/Web/HTTP', 'A13 a A16'),
    ('MDN', 'Códigos de status de respostas HTTP', 'https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status', 'A15'),
    ('Postman', 'Learning Center', 'https://learning.postman.com/docs/getting-started/overview/', 'A14 e A25'),
    ('Kong', 'Insomnia', 'https://developer.konghq.com/insomnia/', 'A15 e A25'),
    ('Microsoft', 'Criar uma API Web com o ASP.NET Core', 'https://learn.microsoft.com/pt-br/aspnet/core/tutorials/first-web-api', 'A17 a A22'),
    ('Microsoft', 'Usar arquivos .http no Visual Studio (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/test/http-files', 'Alternativa ao Postman'),
    ('Microsoft', 'Usar o documento OpenAPI e o Swagger UI (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/using-openapi-documents', 'A25'),
    ('Microsoft', 'Entity Framework Core', 'https://learn.microsoft.com/pt-br/ef/core/', 'A24 e A30 a A33'),
    ('Microsoft', 'Banco em memória do EF Core (em inglês)', 'https://learn.microsoft.com/en-us/ef/core/providers/in-memory/', 'A24'),
    ('Microsoft', 'Migrations do EF Core', 'https://learn.microsoft.com/pt-br/ef/core/managing-schemas/migrations/', 'A31 e A51'),
    ('Microsoft', 'Testes unitários de C# com xUnit (em inglês)', 'https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-csharp-with-xunit', 'A26'),
    ('Microsoft', 'CORS no ASP.NET Core (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/security/cors', 'A27'),
    ('Microsoft', 'Visão geral do ASP.NET Core MVC', 'https://learn.microsoft.com/pt-br/aspnet/core/mvc/overview', 'A35 a A38'),
    ('Microsoft', 'Envio de arquivos no ASP.NET Core (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/mvc/models/file-uploads', 'A39 e A40'),
    ('Microsoft', 'Introdução ao SignalR (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction', 'A43 e A44'),
    ('OWASP', 'OWASP Top 10 (em inglês)', 'https://owasp.org/www-project-top-ten/', 'A47'),
    ('Microsoft', 'Autenticação com token JWT (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/security/authentication/configure-jwt-bearer-authentication', 'A49'),
    ('Microsoft', 'Hospedar e publicar o ASP.NET Core (em inglês)', 'https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/', 'A50 e A51'),
]


def referencias_md():
    L = ['# Referências — Programação Back-End', '',
         'Referências do Plano de Curso (PC p. 51). Disponibilidade na biblioteca: **verificar** (PEN-12).', '', '## Básicas', '']
    L += [f"- {r['texto']}" for r in EM['ref_basicas']] + ['', '## Complementares', '']
    L += [f"- {r['texto']}" for r in EM['ref_complementares']]
    L += ['', '## Documentação técnica', '', 'Páginas oficiais abertas em 24/12/2026.', '', '| Fonte | Onde será usada |', '|---|---|']
    L += [f'| {a}. *{t}*. <{u}> (acesso em 24/12/2026) | {q} |' for a, t, u, q in DOCS]
    return '\n'.join(L) + '\n'


if __name__ == '__main__':
    erros = pb.conferir(EM)
    assert not erros, erros
    esc = lambda p, t: p.write_text(t, encoding='utf-8')
    for sub in ('Plano_de_Ensino', 'Situacoes_de_Aprendizagem'):
        (PASTA_UC / sub).mkdir(parents=True, exist_ok=True)
    esc(PASTA_UC / 'Plano_de_Ensino' / 'Plano_de_Ensino_BE.md', plano_md())
    print(plano_xlsx().name)
    for s in pb.SAS:
        esc(PASTA_UC / 'Situacoes_de_Aprendizagem' / f"{s['id']}.md", sa_md(s))
    esc(PASTA_UC / 'Referencias.md', referencias_md())
    esc(PASTA_UC / 'README.md', readme_md())
    print(f'Plano de ensino de BE, {len(pb.SAS)} SAs e referências gerados.')
