# -*- coding: utf-8 -*-
"""Gera a proposta do plano de ensino de LOG (md e xlsx) e as SAs com os 18 campos do briefing.

Estrutura conforme MSEP 3.2.1.5 (SENAI, 2019): Etapa 1 Análise prévia (p. 136), Etapa 2 Estruturação das SAs e
planos de aula (a–h, p. 137-142) e Etapa 3 Validação (p. 144). Executar sem -I.
"""
from datetime import date

import plano_oficial as po
import proposta_log as pl
from estilo import FMT_HORAS, RAIZ, novo_wb, salvar, tabela, texto

EM = po.carregar_ementas()['LOG']
CAP = {po.id_capacidade('LOG', c): c for c in EM['capacidades']}
CON = {c['codigo']: c for c in EM['conhecimentos']}
PASTA_UC = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao'
VERSAO = 'v0.2'  # plano de ensino
VERSAO_SA = 'v0.1'  # SAs (sem alteração desde a entrega 1)
DATA_APROV = date(*pl.APROVACAO_PLANO['data'])
MSEP_EST = {'Situação-problema': 'MSEP p. 116', 'Estudo de caso': 'MSEP p. 116-117', 'Projeto': 'MSEP p. 118',
            'Pesquisa aplicada': 'MSEP p. 114-115'}
SUB = {s[0]: s for s in po.SUBFUNCOES}


def cap_txt(i):
    c = CAP[i]
    return f"**{i}** — {c['texto']} *(PC p. {c['pagina']})*"


def con_txt(k):
    c = CON[k]
    return f"{k} {c['texto']}"


def sa_md(s):
    ini, fim = s['aulas']
    basicas = [c for c in s['capacidades']]
    linhas = [
        f"# {s['id']} — {s['titulo']}", '',
        f'> **Status de produção:** Aprovado pelo docente responsável em {DATA_APROV:%d/%m/%Y} · **Versão:** {VERSAO_SA} · '
        '**Categoria:** proposta da equipe. '
        'Empresa e dados fictícios, criados para fins didáticos.', '',
        '## 1. Identificação', '',
        f"| Campo | Valor |\n|---|---|\n| Código | {s['id']} |\n| Título | {s['titulo']} |\n"
        f"| Estratégia | {s['estrategia']} ({MSEP_EST[s['estrategia']]}) |\n| Módulo | Básico (PC p. 22) |\n"
        f"| Semestre | 1º (variante 3S, PC p. 23) |", '',
        '## 2. Unidade curricular', '', 'Lógica de Programação e Algoritmos (LOG), 75 h, PC p. 29-31.', '',
        '## 3. Carga horária', '',
        f"{s['horas']} h = {fim - ini + 1} encontros de 225 min (variante 3S).", '',
        '## 4. Aulas relacionadas', '',
    ]
    for a in pl.AULAS:
        if a[1] == s['id']:
            linhas.append(f'- **LOG-A{a[0]:03d}** — {a[2]}')
    linhas += ['', '## 5. Capacidades básicas', ''] + [f'- {cap_txt(c)}' for c in basicas]
    linhas += ['', '## 6. Capacidades socioemocionais', ''] + [f'- {cap_txt(c)}' for c in s['socio']]
    linhas += ['', '## 7. Conhecimentos (ementa, PC p. 29-30)', ''] + [f'- {con_txt(k)}' for k in s['conhecimentos']]
    linhas += ['', '## 8. Estratégia de aprendizagem desafiadora', '',
               f"{s['estrategia']} — {MSEP_EST[s['estrategia']]}. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).",
               '', '## 9. Contextualização profissional', '', pl.EMPRESA, '', s['contextualizacao'], '',
               '## 10. Desafio', '', s['desafio'], '', '## 11. Resultados esperados', '']
    linhas += [f'- {r}' for r in s['resultados']]
    linhas += ['', '## 12. Recursos disponíveis', ''] + [f'- {r}' for r in s['recursos']]
    linhas += ['', '## 13. Etapas de desenvolvimento', ''] + [f'{i}. {e}' for i, e in enumerate(s['etapas'], 1)]
    linhas += ['', '## 14. Critérios de avaliação', '',
               'Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). '
               'A conversão em menção ou nota depende do Regimento da unidade (PEN-04).', '',
               '| Id | Tipo | Capacidades | Critério |', '|---|---|---|---|']
    for i, (tp, caps, txt) in enumerate(s['criterios'], 1):
        linhas.append(f"| {s['id']}-CR{i:02d} | {'Dicotômico' if tp == 'D' else 'Gradual'} | {', '.join(caps)} | {txt} |")
    linhas += ['', '## 15. Instrumentos de avaliação', ''] + [f'- {x}' for x in s['instrumentos']]
    linhas += ['', '## 16. Evidências', ''] + [f'- {x}' for x in s['evidencias']]
    linhas += ['', '## 17. Orientações ao docente', ''] + [f'- {x}' for x in s['orientacoes']]
    linhas += ['', '## 18. Estratégias de recuperação', '', s['recuperacao'], '',
               '---', f'*Gerado por `_fontes/gerar_plano_log.py` em {date.today():%d/%m/%Y}. Alterações: registrar em '
                      '`09_Historico_de_Alteracoes`.*']
    return '\n'.join(linhas)


def recursos_consolidados(campo):
    """Une os itens de um campo das SAs, sem repetir, indicando em quais SAs aparecem."""
    ordem, onde = [], {}
    for sa in pl.SAS:
        for item in sa[campo]:
            if item not in onde:
                ordem.append(item)
                onde[item] = []
            onde[item].append(sa['id'][4:])
    return [f"- {item} *({', '.join(onde[item])})*" for item in ordem]


def plano_md():
    caps_b = [c for c in CAP if '-CB' in c]
    caps_s = [c for c in CAP if '-CS' in c]
    L = [
        '# Plano de Ensino — Lógica de Programação e Algoritmos (LOG)', '',
        f'> **APROVADO {VERSAO}** pelo docente responsável em {DATA_APROV:%d/%m/%Y} (MSEP 3.2.1.5, Etapa 3, p. 144). '
        'Ciência das coordenações técnica e pedagógica: pendente (PEN-13). As aulas são aprovadas uma a uma.', '',
        '| Campo | Valor | Fonte |', '|---|---|---|',
        '| Curso | Técnico em Desenvolvimento de Sistemas | PC p. 4 |',
        '| Unidade curricular | Lógica de Programação e Algoritmos | PC p. 22 e 29 |',
        '| Módulo | Básico (300 h) | PC p. 22 e 25 |',
        '| Carga horária | 75 h presenciais | PC p. 22 e 23 |',
        '| Semestre | 1º semestre | PC p. 23 |',
        '| Encontros | 20 × 225 min (variante 3S, definida em 15/12/2026; horário a confirmar) | Cronograma mestre |',
        '| Docente | (preencher) | — |', '| Responsáveis pela validação | (pendente PEN-13) | — |', '',
        '## Etapa 1 — Análise prévia (MSEP p. 136)', '',
        '### a) Análise do Plano de Curso', '',
        f"- **Competência geral (PC p. 13):** {po.CURSO['CompetenciaGeral']}",
        '- **Função relacionada:** F1 — Desenvolver sistemas computacionais (PC p. 13).',
        f"- **Subfunção relacionada (proposta da equipe, não explícita no Plano):** 1.2 {SUB['1.2'][2]} (PC p. 14). "
        'Padrões de desempenho pertinentes (PC p. 14): ' +
        '; '.join(f'{c} {t}' for c, t, _ in SUB['1.2'][4] if c in ('1.2.1', '1.2.3', '1.2.4')) + '.',
        '- **Requisito de acesso ao curso (PC p. 12):** ensino médio a partir da 2ª série ou concluído. LOG não tem '
        'pré-requisito de outra UC: abre o Módulo Básico.',
        f"- **Objetivo da UC (PC p. {EM['pagina_objetivo']}):** {EM['objetivo']}",
        '- **Ambiente pedagógico (PC p. 30-31):** ' + '; '.join(a['texto'] for a in EM['ambiente']) + '.',
        '- **Recomendações metodológicas:** o campo está vazio na ementa de LOG (PC p. 30).',
        '- **Referências do Plano (PC p. 31):** listadas na seção "Referências bibliográficas" deste plano.', '',
        '### b) Análise da unidade curricular', '',
        f'**{len(caps_b)} capacidades básicas** (PC p. 29-30):', '']
    L += [f'- {cap_txt(c)}' for c in caps_b]
    L += ['', f'**{len(caps_s)} capacidades socioemocionais** (PC p. 30):', ''] + [f'- {cap_txt(c)}' for c in caps_s]
    L += ['', '**Capacidades técnicas:** não se aplicam. LOG pertence ao Módulo Básico e a ementa traz apenas '
              'capacidades básicas e socioemocionais (PC p. 29-30).']
    L += ['', f"**{len(EM['conhecimentos'])} itens de conhecimento** (PC p. 29-30), organizados em 7 blocos:", '']
    L += [f"- {k['codigo']} {k['texto']}" for k in EM['conhecimentos'] if k['nivel'] == 1]
    L += ['', '**Conhecimentos instrumentais** (usados como meio, sem constar nominalmente da ementa): operadores '
              'relacionais (para 3.4), métodos/funções (para 3.8 código limpo), branch/push/pull/clone (para 7.2 e 7.3), '
              'switch, do-while e foreach. Ficam registrados nas orientações ao docente e não são avaliados como '
              'capacidade.', '',
          '**Relação com outras UCs:** prepara Programação Back-End (C#, POO, API), Teste de Software (teste de mesa, '
          'depuração), Programação para Dispositivos Móveis e Projetos de Software (versionamento e trabalho em '
          'equipe). Na variante 3S, BE começa no mesmo semestre (DIV-04); no cronograma simulado BE só inicia na 14ª '
          'semana (07/05/2027 na simulação).', '',
          '### c) Análise do perfil da turma', '',
          '**Pendente (PEN-07).** A aula 1 aplica uma avaliação diagnóstica (MSEP p. 125 e 152) sobre: raciocínio '
          'lógico (ordenação de passos), leitura de enunciado, uso do computador (arquivos, pastas, teclado), '
          'experiência prévia com programação, expectativas e disponibilidade de computador fora da escola. O resultado '
          'ajusta o nível dos desafios e forma as duplas de apoio.', '',
          '## Etapa 2 — Estruturação das situações de aprendizagem e planos de aula (MSEP p. 137-142)', '',
          '### a) Seleção de capacidades e conhecimentos e b) escolha das estratégias desafiadoras (p. 137)', '',
          '| SA | Título | Estratégia | Horas | Aulas | Capacidades | Socioemocional |', '|---|---|---|---|---|---|---|']
    for s in pl.SAS:
        L.append(f"| {s['id']} | {s['titulo']} | {s['estrategia']} ({MSEP_EST[s['estrategia']]}) | {s['horas']} | "
                 f"A{s['aulas'][0]:02d}–A{s['aulas'][1]:02d} | {', '.join(c[4:] for c in s['capacidades'])} | "
                 f"{', '.join(c[4:] for c in s['socio'])} |")
    L += ['', 'A sequência vai do problema fechado (SA1, SA2) ao projeto (SA3) e termina com o estudo de caso sobre '
              'trabalho em equipe e versionamento em nuvem (SA4). Todas as situações acontecem na mesma empresa '
              'fictícia (Metalúrgica Horizonte), mas cada SA é independente e pode ser substituída sem afetar as '
              'demais.', '',
          '### c) Contextualização e desafio (p. 138)', '',
          'Descritos em cada SA (campos 9 e 10, pasta `Situacoes_de_Aprendizagem`).', '',
          '### d) Estratégias de ensino (p. 139; catálogo em p. 120-125)', '',
          'Exposição dialogada, demonstração, atividade prática guiada, trabalho em grupo, dinâmica de grupo, '
          'gameficação, revisão em pares, seminário, painel temático, pesquisa orientada. A estratégia de cada aula '
          'está na tabela de aulas.', '',
          '### e) Recursos didáticos e ambientes (p. 140)', '',
          'Ambiente: laboratório com um computador por aluno, coworking e biblioteca (PC p. 30-31). Recursos '
          'consolidados das quatro SAs (campo 12 de cada SA):', '']
    L += recursos_consolidados('recursos')
    L += ['',
          '### f) Critérios de avaliação (p. 141) · g) Instrumentos (p. 142)', '',
          'Os critérios são, na maioria, dicotômicos e ligados às capacidades. As capacidades socioemocionais e o '
          'código limpo usam rubricas graduais de 4 níveis (MSEP p. 129-133). Os instrumentos são prova prática, '
          'lista de verificação, ficha de observação, portfólio, relatório e autoavaliação (MSEP p. 126-129).',
          'O peso proposto de cada SA na menção da UC acompanha as horas: ' +
          ', '.join(f'{k} {v}%' for k, v in pl.PESOS_SA.items()) + '. A conversão em nota ou conceito e os critérios '
          'de aprovação e recuperação dependem do Regimento Comum (RE 20/22) e da Proposta Pedagógica da unidade (PC '
          'p. 69; PEN-04).', '',
          '**Funções da avaliação (MSEP p. 125):** diagnóstica na aula 1, formativa em todas as aulas e somativa nas '
          'aulas 4, 8, 16 e 20. **Recuperação (MSEP p. 157-158):** contínua durante as SAs e paralela no fim de cada '
          'SA e na aula 20.', '',
          '**Evidências de aprendizagem** (campo 16 de cada SA):', '']
    L += recursos_consolidados('evidencias')
    L += ['', '### h) Detalhamento em planos de aula (p. 142)', '',
          '| Aula | SA | Tema | Capacidades | Conhecimentos | Estratégias de ensino | Entregável | Avaliação | '
          'Complexidade | CH acumulada |', '|---|---|---|---|---|---|---|---|---|---|']
    for a in pl.AULAS:
        L.append(f"| LOG-A{a[0]:03d} | {a[1][4:]} | {a[2]} | {', '.join(c[4:] for c in a[3])} | {', '.join(a[4])} | "
                 f"{a[5]} | {a[7]} | {a[8]} | {a[9]} | {a[0] * 3.75:.2f} h |")
    L += ['', 'Cada aula será detalhada no seu próprio plano (seções A a I do briefing), **uma por vez e somente após '
              'a aprovação deste plano de ensino**.', '',
          '## Cobertura conferida (script `proposta_log.py`)', '',
          '- 75 h = 20 encontros × 225 min; as horas de cada SA são iguais ao número de aulas × 225 min.',
          f'- {len(caps_b)} de {len(caps_b)} capacidades básicas e {len(caps_s)} de {len(caps_s)} socioemocionais '
          'aparecem em pelo menos uma aula e uma SA.',
          f"- {len(EM['conhecimentos'])} de {len(EM['conhecimentos'])} itens de conhecimento aparecem em pelo menos "
          'uma aula ou SA. Nenhum identificador fora da ementa.', '',
          '## Etapa 3 — Validação (MSEP p. 144)', '',
          '| Item | Responsável | Data | Parecer | Status |', '|---|---|---|---|---|',
          f"| Plano de ensino de LOG {VERSAO} | {pl.APROVACAO_PLANO['responsavel']} | {DATA_APROV:%d/%m/%Y} | "
          f"{pl.APROVACAO_PLANO['parecer']} | Aprovado |",
          f'| Plano de ensino de LOG {VERSAO} | (coordenação técnica) | | | Ciência pendente (PEN-13) |',
          f'| Plano de ensino de LOG {VERSAO} | (coordenação pedagógica) | | | Ciência pendente (PEN-13) |', '',
          '**Decisões aprovadas:** (1) as 4 SAs e suas estratégias; (2) Visual Studio 2026 Community como IDE '
          'principal (VS Code como alternativa); (3) pesos 20/20/40/20; (4) mesma empresa fictícia em todas as SAs. '
          'A variante 3S com encontros de 225 min foi definida em 15/12/2026.', '',
          '## Referências bibliográficas', '',
          'Do Plano de Curso (PC p. 31). Disponibilidade na biblioteca: **verificar** (PEN-12).', '',
          '**Básicas**', ''] + [f"- {r['texto']}" for r in EM['ref_basicas']] + [
          '', '**Complementares**', ''] + [f"- {r['texto']}" for r in EM['ref_complementares']] + [
          '', 'Documentação técnica oficial (C#, CLI do .NET, depurador do Visual Studio, Git, GitHub e draw.io): ver '
          '`../Referencias.md`.', '',
          '## Histórico do plano', '',
          '- **v0.1 (15/12/2026):** proposta inicial (entrega 1, item 10).',
          '- **v0.2 aprovada (15/12/2026):** aprovada sem ajustes pelo docente responsável.',
          '- **v0.2 (15/12/2026):** revisão para a Etapa 4. Mudanças: padrões de desempenho com o texto do Plano; '
          'ambiente com as páginas 30 e 31; nota sobre capacidades técnicas; recursos, evidências e referências '
          'consolidados. Capacidades, conhecimentos, SAs (seguem em v0.1), aulas e horas não mudaram.', '',
          '---', f'*Gerado por `_fontes/gerar_plano_log.py` a partir de `_fontes/proposta_log.py` em '
                 f'{date.today():%d/%m/%Y}.*']
    return '\n'.join(L)


def plano_xlsx():
    wb = novo_wb()
    ws = wb.create_sheet('LEIA-ME')
    texto(ws, [('t', f'Plano de Ensino — LOG (proposta {VERSAO})'),
               ('b', 'Aguardando validação. Documento principal: Plano_de_Ensino_LOG.md (mesma pasta).'),
               'Abas: SAs, Criterios, Aulas, Cobertura_Capacidades (matriz capacidade × aula), '
               'Cobertura_Conhecimentos.'])
    ws = wb.create_sheet('SAs')
    tabela(ws, ['IdSA', 'Titulo', 'Estrategia', 'FonteMSEP', 'Horas', 'AulaInicial', 'AulaFinal', 'Capacidades',
                'Socioemocionais', 'PesoProposto'],
           [[s['id'], s['titulo'], s['estrategia'], MSEP_EST[s['estrategia']], s['horas'], s['aulas'][0], s['aulas'][1],
             ', '.join(s['capacidades']), ', '.join(s['socio']), pl.PESOS_SA[s['id']] / 100] for s in pl.SAS],
           'tbSAsLOG', formatos={'PesoProposto': '0%'}, larguras={'Titulo': 44, 'Capacidades': 60})
    ws = wb.create_sheet('Criterios')
    tabela(ws, ['IdCriterio', 'IdSA', 'Tipo', 'Capacidades', 'Criterio'],
           [[f"{s['id']}-CR{i:02d}", s['id'], 'Dicotômico' if tp == 'D' else 'Gradual', ', '.join(c), txt]
            for s in pl.SAS for i, (tp, c, txt) in enumerate(s['criterios'], 1)], 'tbCriteriosLOG',
           larguras={'Criterio': 90, 'Capacidades': 26}, quebra=('Criterio',))
    ws = wb.create_sheet('Aulas')
    tabela(ws, ['CodigoAula', 'IdSA', 'Tema', 'Capacidades', 'Conhecimentos', 'EstrategiasEnsino',
                'AtividadePrincipal', 'Entregavel', 'Avaliacao', 'Complexidade', 'DuracaoMin', 'CHAcumulada',
                'StatusProducao'],
           [[f'LOG-A{a[0]:03d}', a[1], a[2], ', '.join(a[3]), ', '.join(a[4]), a[5], a[6], a[7], a[8], a[9],
             pl.DURACAO_MIN, a[0] * pl.DURACAO_MIN / 60, 'Não iniciado'] for a in pl.AULAS], 'tbAulasLOG',
           formatos={'CHAcumulada': FMT_HORAS}, larguras={'Tema': 44, 'AtividadePrincipal': 50, 'Capacidades': 40})
    ws = wb.create_sheet('Cobertura_Capacidades')
    cab = ['IdCapacidade', 'Capacidade'] + [f'A{a[0]:02d}' for a in pl.AULAS] + ['TotalAulas']
    lin = []
    for i, c in CAP.items():
        marcas = ['●' if i in a[3] else '' for a in pl.AULAS]
        lin.append([i, c['texto']] + marcas + [sum(1 for m in marcas if m)])
    tabela(ws, cab, lin, 'tbCoberturaCapLOG', larguras={'Capacidade': 60, **{f'A{n:02d}': 5 for n in range(1, 21)}})
    ws = wb.create_sheet('Cobertura_Conhecimentos')
    cab = ['Codigo', 'Conhecimento'] + [f'A{a[0]:02d}' for a in pl.AULAS] + ['NaSA']
    lin = []
    for k, c in CON.items():
        sas = ', '.join(s['id'][4:] for s in pl.SAS if k in s['conhecimentos'])
        lin.append([k, c['texto']] + ['●' if k in a[4] else '' for a in pl.AULAS] + [sas])
    tabela(ws, cab, lin, 'tbCoberturaConLOG', larguras={'Conhecimento': 50, **{f'A{n:02d}': 5 for n in range(1, 21)}})
    return salvar(wb, PASTA_UC / 'Plano_de_Ensino' / 'Plano_de_Ensino_LOG.xlsx')


def referencias_md():
    L = ['# Referências — Lógica de Programação e Algoritmos', '',
         'Referências do Plano de Curso (PC p. 31). Disponibilidade na biblioteca: **verificar** (PEN-12).', '',
         '## Básicas', ''] + [f"- {r['texto']}" for r in EM['ref_basicas']] + [
        '', '## Complementares', ''] + [f"- {r['texto']}" for r in EM['ref_complementares']] + [
        '', '## Documentação técnica (verificada em 15/12/2026)', '',
        '- Microsoft. *Documentação do C#*. https://learn.microsoft.com/dotnet/csharp/ (acesso em 15/12/2026).',
        '- Microsoft. *Visão geral da CLI do .NET*. https://learn.microsoft.com/dotnet/core/tools/ (acesso em '
        '15/12/2026).',
        '- Microsoft. *Depurador do Visual Studio*. https://learn.microsoft.com/visualstudio/debugger/ (acesso em '
        '15/12/2026).',
        '- Git. *Documentation*. https://git-scm.com/doc (acesso em 15/12/2026).',
        '- GitHub. *GitHub Docs*. https://docs.github.com/ (acesso em 15/12/2026).',
        '- JGraph. *draw.io*. https://www.drawio.com/ (acesso em 15/12/2026).']
    (PASTA_UC / 'Plano_de_Ensino').mkdir(parents=True, exist_ok=True)
    (PASTA_UC / 'Referencias.md').write_text('\n'.join(L), encoding='utf-8')


if __name__ == '__main__':
    erros = pl.conferir(EM)
    assert not erros, erros
    pasta = PASTA_UC / 'Plano_de_Ensino'
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / 'Plano_de_Ensino_LOG.md').write_text(plano_md(), encoding='utf-8')
    print(plano_xlsx().name)
    pasta_sa = PASTA_UC / 'Situacoes_de_Aprendizagem'
    pasta_sa.mkdir(parents=True, exist_ok=True)
    for s in pl.SAS:
        (pasta_sa / f"{s['id']}.md").write_text(sa_md(s), encoding='utf-8')
    referencias_md()
    print('Plano de ensino de LOG, 4 SAs e referências gerados.')
