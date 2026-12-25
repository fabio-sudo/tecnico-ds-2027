# -*- coding: utf-8 -*-
"""Cria a estrutura de pastas do briefing (seção 13) e os documentos gerados a partir dos dados.

Gera: 00_Documentos_Oficiais (cópia dos PDFs), READMEs das UCs, pastas das aulas de LOG, 03_Matriz_Curricular.md,
04_Divergencias_e_Pendencias.md, tabela da sequência tecnológica, Referencias_Tecnicas.md, checklist de qualidade,
controle de validação da entrega 1, histórico de alterações, índice dos planos de ensino e a trilha do docente
(gerar_trilha.py). Executar sem -I.
"""
import shutil
from datetime import date

import calendario as cal
import divergencias as dv
import gerar_powerbi as gp
import gerar_trilha
import plano_oficial as po
import proposta_be as pb
import proposta_log as pl
import propostas as pr
import tecnologias as tc
import verificar_log
from estilo import RAIZ

PROJ = RAIZ.parent
EM = po.carregar_ementas()
HOJE = '15/12/2026'


def escrever(rel, linhas):
    p = RAIZ / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text('\n'.join(linhas) if isinstance(linhas, list) else linhas, encoding='utf-8')
    return p


def pastas():
    for d in ['00_Documentos_Oficiais', '01_Analise_Curricular', '02_Calendario_e_Cronograma', '03_Planos_de_Ensino',
              '05_Projeto_Integrador', '06_Referencias', '08_Validacao_Pedagogica', '09_Historico_de_Alteracoes']:
        (RAIZ / d).mkdir(parents=True, exist_ok=True)
    for d in ['Base_de_Dados', 'Power_Query', 'Medidas_DAX', 'Modelo_de_Dados', 'Tema_Visual', 'Dashboard']:
        (RAIZ / '07_Power_BI' / d).mkdir(parents=True, exist_ok=True)
    for nome in ['Book MSEP Digital.pdf', 'PC CT DESENVOLVIMENTO DE SISTEMAS_2023_FINAL.PDF']:
        destino = RAIZ / '00_Documentos_Oficiais' / nome
        if not destino.exists():
            shutil.copy2(PROJ / nome, destino)
    escrever('00_Documentos_Oficiais/README.md', [
        '# Documentos oficiais', '',
        '| Documento | Arquivo | Situação |', '|---|---|---|',
        '| Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023), 76 páginas | '
        '`PC CT DESENVOLVIMENTO DE SISTEMAS_2023_FINAL.PDF` | Recebido |',
        '| Metodologia SENAI de Educação Profissional (SENAI/DN, 2019), 178 páginas | `Book MSEP Digital.pdf` | '
        'Recebido |',
        '| Calendário escolar oficial da turma | — | **Pendente (PEN-01)** |',
        '| Regimento Comum das Unidades Escolares do SENAI-SP (Resolução RE 20/22) | — | **Pendente (PEN-04)** |',
        '| Proposta Pedagógica da unidade escolar | — | **Pendente (PEN-04)** |',
        '| Descrição de instalações e equipamentos (GIS/SGSET) | — | **Pendente (PEN-05)** |', '',
        'Paginação usada nas citações: no Plano de Curso, a página impressa coincide com a do PDF (a p. 23 não tem '
        'número impresso). Na MSEP, página impressa = página do PDF − 1.'])


def uc_readmes():
    for u in po.UCS:
        s, _, nome, mod, ch, pasta = u
        base = RAIZ / '04_Unidades_Curriculares_AULAS' / pasta
        for sub in ['Plano_de_Ensino', 'Situacoes_de_Aprendizagem']:
            (base / sub).mkdir(parents=True, exist_ok=True)
        e = EM[s]
        nb = sum(1 for c in e['capacidades'] if c['tipo'] != 'Socioemocional')
        ns = len(e['capacidades']) - nb
        sem3 = ', '.join(f'S{k}: {p} h' + (f' + {n} h NP' if n else '') for k, (p, n) in po.QUADRO_3S[s].items())
        sem4 = ', '.join(f'S{k}: {h} h' for k, h in po.QUADRO_4S[s].items())
        if s in ('LOG', 'BE'):   # a página de LOG é a trilha (gerar_trilha.py); a de BE vem de gerar_plano_be.py
            continue
        escrever(f'04_Unidades_Curriculares_AULAS/{pasta}/README.md', [
            f'# {nome}', '', '[← Início do repositório](../../../README.md)', '',
            '> **A iniciar.** O plano de ensino desta unidade curricular ainda não foi elaborado. Abaixo está o que o '
            'Plano de Curso (PC) define para ela.', '',
            f'| Campo | Valor |', '|---|---|',
            f'| Módulo | {mod} (PC p. 22) |', f'| Carga horária | {ch} h |',
            f'| Ementa | PC p. {e["pagina_inicial"]}-{e["pagina_final"]} |',
            f'| Capacidades | {nb} básicas/técnicas + {ns} socioemocionais |',
            f'| Conhecimentos | {len(e["conhecimentos"])} itens |',
            f'| Distribuição 3 semestres (PC p. 23) | {sem3} |', f'| Distribuição 4 semestres (PC p. 24) | {sem4} |',
            '',
            '## Estrutura', '',
            '- `Plano_de_Ensino/` — plano de ensino da UC (MSEP 3.2.1.5).',
            '- `Situacoes_de_Aprendizagem/` — uma SA por arquivo, com os 18 campos.',
            '- `Aula_nnn/` — criada quando a aula for detalhada: Plano_de_Aula.md, Material_Teorico.md, '
            'Apresentacao.pptx, Atividades/, Codigo_Fonte/, Avaliacao/, Material_do_Docente/ (gabaritos fora do '
            'material do aluno), Referencias.md.',
            '- `Cronograma.xlsx` — extrato do cronograma mestre, com datas simuladas (não editar aqui).',
            '',
            'Ordem de produção (briefing, seção 16): plano de ensino aprovado → aulas uma a uma, cada uma aprovada '
            'antes da próxima.'])
    # Pastas das aulas de LOG (esqueleto; conteúdo só após aprovação do plano)
    for a in pl.AULAS:
        base = RAIZ / '04_Unidades_Curriculares_AULAS' / '01_Logica_de_Programacao' / f'Aula_{a[0]:03d}'
        for sub in ['Atividades', 'Codigo_Fonte', 'Avaliacao', 'Material_do_Docente/Gabaritos']:
            (base / sub).mkdir(parents=True, exist_ok=True)


def matriz_md():
    L = ['# Matriz curricular', '',
         'Fonte: Plano de Curso (PC). Planilha completa com fórmulas de conferência: '
         '`Matriz_Curricular_e_Rastreabilidade.xlsx`.', '',
         '## Itinerário e cargas horárias oficiais (PC p. 22)', '',
         '| Ordem | UC | Sigla | Módulo | CH | Ementa | Cap. básicas/técnicas | Cap. socioemocionais | '
         'Conhecimentos |', '|---|---|---|---|---|---|---|---|---|']
    for s, o, nome, mod, ch, _ in po.UCS:
        e = EM[s]
        nb = sum(1 for c in e['capacidades'] if c['tipo'] != 'Socioemocional')
        tipo = '/'.join(sorted({c['tipo'][0] for c in e['capacidades'] if c['tipo'] != 'Socioemocional'}))
        L.append(f'| {o} | {nome} | {s} | {mod} | {ch} | p. {e["pagina_inicial"]}-{e["pagina_final"]} | {nb} ({tipo}) | '
                 f'{len(e["capacidades"]) - nb} | {len(e["conhecimentos"])} |')
    tot_c = sum(len(EM[u[0]]['capacidades']) for u in po.UCS)
    tot_k = sum(len(EM[u[0]]['conhecimentos']) for u in po.UCS)
    L += [f'| | **Total** | | | **1.200** | | | **{tot_c} capacidades** | **{tot_k}** |', '',
          'B = básica; T = técnica. As UCs do Módulo Básico têm só capacidades básicas; as dos módulos específicos, '
          'técnicas.', '',
          '## Módulos (PC p. 22 e 25)', '', '| Módulo | CH | UCs | Soma | Situação |', '|---|---|---|---|---|']
    for cod, nome, ch, _, _ in po.MODULOS:
        ucs = [u for u in po.UCS if po.MODULO_COD[u[3]] == cod]
        L.append(f'| {nome} | {ch} | {", ".join(u[0] for u in ucs)} | {sum(u[4] for u in ucs)} | '
                 f'{"OK" if sum(u[4] for u in ucs) == ch else "DIVERGENTE"} |')
    L += ['', 'Com IoT no Específico I (itinerário, p. 22). Ver DIV-01.', '',
          '## Distribuição por semestre — 3 semestres (PC p. 23)', '',
          'P = presencial; NP = não presencial. Cada semestre tem 375 h P + 25 h NP = 400 h.', '',
          '| UC | S1 P | S1 NP | S2 P | S2 NP | S3 P | S3 NP | Total | Encontros de 225 min |', '|---|---|---|---|---|---|---|---|---|']
    for u in po.UCS:
        q = po.QUADRO_3S[u[0]]
        v = [q.get(k, (0, 0)) for k in (1, 2, 3)]
        cel = ' | '.join(f'{p or "—"} | {n or "—"}' for p, n in v)
        enc = sum(p for p, _ in v) / 3.75
        L.append(f'| {u[0]} | {cel} | {u[4]} | {enc:.0f} |')
    L += ['', '## Distribuição por semestre — 4 semestres (PC p. 24)', '', 'Cada semestre tem 300 h.', '',
          '| UC | S1 | S2 | S3 | S4 | Total | Encontros de 180 min |', '|---|---|---|---|---|---|---|']
    for u in po.UCS:
        q = po.QUADRO_4S[u[0]]
        L.append(f'| {u[0]} | ' + ' | '.join(str(q.get(k, '—')) for k in (1, 2, 3, 4)) +
                 f' | {u[4]} | {u[4] / 3:.0f} |')
    L += ['', '## Perfil profissional (PC p. 13-17)', '',
          'Competência geral: ' + po.CURSO['CompetenciaGeral'], '']
    for f, txt, pg in po.FUNCOES:
        L.append(f'- **{f}** — {txt} *(p. {pg})*')
        for cod, ff, st, sp, pads in po.SUBFUNCOES:
            if ff == f:
                L.append(f'  - **{cod}** {st} *(p. {sp}; {len(pads)} padrões de desempenho)*')
    L += ['', 'Competências socioemocionais do perfil (p. 21): ' + '; '.join(po.SOCIOEMOCIONAIS_PERFIL) + '.', '',
          '## Relação UC × subfunção (PROPOSTA — aguardando validação)', '',
          'O Plano relaciona apenas módulos a funções (p. 25-26). A relação abaixo é inferência da equipe a partir '
          'das capacidades de cada UC.', '', '| UC | Subfunções | Justificativa |', '|---|---|---|']
    for s, lst in po.UC_SUBFUNCAO_PROPOSTA.items():
        L.append(f'| {s} | {", ".join(c for c, _ in lst)} | {"; ".join(j for _, j in lst)} |')
    L += ['', '## Mapeamento de capacidades e conhecimentos', '',
          'A lista completa (164 capacidades e 700 conhecimentos, com página) está nas abas `Capacidades` e '
          '`Conhecimentos` da planilha. Unidades com plano de ensino aprovado, em que tudo está coberto: ' +
          '; '.join(f'**{u}**, {len(EM[u]["capacidades"])} capacidades e {len(EM[u]["conhecimentos"])} conhecimentos (aba '
                    f'`Rastreabilidade_{u}`)' for u in pr.aprovados()) + '. As demais UCs aguardam os seus planos de ensino.']
    return escrever('01_Analise_Curricular/03_Matriz_Curricular.md', L)


def divergencias_md():
    L = ['# Divergências documentais e informações pendentes', '',
         'Nenhuma divergência foi resolvida unilateralmente. Cada item tem encaminhamento proposto e aguarda decisão '
         'da coordenação; a DIV-05 foi decidida pelo docente em 15/12/2026 (variante 3S). A mesma lista está nas abas `Divergencias` e `Pendencias` da matriz e na base do Power BI.',
         '', '## Divergências', '']
    for i, tema, desc, fontes, imp, enc, sit in dv.DIVERGENCIAS:
        L += [f'### {i} — {tema}', '', f'- **Fontes:** {fontes}', f'- **Descrição:** {desc}', f'- **Impacto:** {imp}',
              f'- **Encaminhamento proposto:** {enc}', f'- **Situação:** {sit}', '']
    L += ['## Informações pendentes', '', '| Id | Informação | Necessária para | Quem fornece | Enquanto isso | Situação |',
          '|---|---|---|---|---|---|']
    L += [f'| {a} | {b} | {c} | {d} | {e} | {dv.situacao_pendencia(a)} |' for a, b, c, d, e in dv.PENDENCIAS]
    L += ['', '## Pendências do calendário', ''] + [f'- {p}' for p in cal.PENDENTES_CALENDARIO]
    return escrever('01_Analise_Curricular/04_Divergencias_e_Pendencias.md', L)


def tecnologias_tabela():
    L = ['| Código | Tecnologia | Classificação | UCs | Relação com o Plano | Versão de referência | Licença e suporte | '
         'Verificação |', '|---|---|---|---|---|---|---|---|']
    for x in tc.TECNOLOGIAS:
        L.append(f'| {x[0]} | {x[1]} | {tc.CLASSIFICACAO[x[3]]} | {", ".join(x[4])} | {x[5]} | {x[6]} | {x[7]} | '
                 f'{x[9]} |')
    return '\n'.join(L)


def referencias_tecnicas():
    L = ['# Referências técnicas (documentação oficial)', '',
         f'Consultadas nas datas indicadas. "HTTP 200" indica apenas que a página respondeu; as informações de versão, '
         'licença e suporte foram lidas na página indicada.', '']
    for x in tc.TECNOLOGIAS:
        if x[8]:
            dia = date.fromisoformat(tc.data_verificacao(x[0]))
            L.append(f'- {x[1]}. {x[8]} (acesso em {dia:%d/%m/%Y}). {x[9]}.')
    L += ['', '## Metodologia e currículo', '',
          '- SENAI. Departamento Nacional. *Metodologia SENAI de Educação Profissional*. Brasília: SENAI/DN, 2019. '
          '(arquivo em 00_Documentos_Oficiais).',
          '- SENAI-SP. *Plano de Curso para Habilitação de Técnico em Desenvolvimento de Sistemas*. São Paulo, 2023. '
          '(arquivo em 00_Documentos_Oficiais).']
    return escrever('06_Referencias/Referencias_Tecnicas.md', L)


CHECKLIST = [
    'Está alinhada ao Plano de Curso?', 'Está fundamentada na MSEP?', 'Possui capacidades claramente identificadas?',
    'Os conhecimentos estão corretos?', 'O tempo das atividades é realista?',
    'A soma dos tempos corresponde à duração da aula?', 'Existe material teórico completo?',
    'Existem exemplos práticos?', 'Existem atividades contextualizadas?', 'Os exemplos de código estão corretos?',
    'Existem gabaritos?', 'Existem critérios de avaliação?', 'Existem instrumentos de avaliação?',
    'As referências são verificáveis?', 'Está adequada ao nível do aluno?', 'Possui conexão com as aulas anteriores?',
    'Está registrada no cronograma?', 'Está vinculada à base de dados do Power BI?',
]


def validacao():
    L = ['# Checklist de qualidade da aula (briefing, seção 15)', '',
         'Preencher para cada aula antes de mudar o status para "Aguardando validação". "Aprovado" só após o parecer '
         'do responsável.', '', '**Aula:** ______ · **Versão:** ______ · **Revisor:** ______ · **Data:** ______', '',
         '| Nº | Verificação | Sim/Não | Evidência ou observação |', '|---|---|---|---|']
    L += [f'| {i} | {q} | | |' for i, q in enumerate(CHECKLIST, 1)]
    L += ['', '## Status de produção', '', '| Status | Significado |', '|---|---|']
    L += [f'| {s} | {d} |' for s, d in gp.STATUS_PRODUCAO]
    L += ['', 'O status de produção é separado do status de execução (Prevista, Realizada, Realizada parcialmente, '
              'Reprogramada, Não realizada). Aulas aprovadas não são alteradas sem registro em '
              '09_Historico_de_Alteracoes.']
    escrever('08_Validacao_Pedagogica/Checklist_Qualidade_Aula.md', L)
    L = ['# Controle de validação — Entrega 1', '', f'Submetida em {HOJE}. Responsáveis: pendente (PEN-13).', '',
         '| Item | Entrega | Arquivo principal | Status | Parecer |', '|---|---|---|---|---|']
    arquivos = ['01_Analise_Curricular/01_Analise_Plano_de_Curso.md', '01_Analise_Curricular/02_Analise_MSEP.md',
                '01_Analise_Curricular/03_Matriz_Curricular.md',
                '01_Analise_Curricular/Matriz_Curricular_e_Rastreabilidade.xlsx (Capacidades, Conhecimentos)',
                '01_Analise_Curricular/Matriz_Curricular_e_Rastreabilidade.xlsx (Carga_Horaria_3S/4S)',
                '01_Analise_Curricular/05_Sequencia_Tecnologica.md',
                '02_Calendario_e_Cronograma/Cronograma_Mestre_DS_3S_225min.xlsx',
                '07_Power_BI/Modelo_de_Dados/Modelo_Relacional_e_Regras.md',
                '01_Analise_Curricular/04_Divergencias_e_Pendencias.md',
                '04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/Plano_de_Ensino/Plano_de_Ensino_LOG.md']
    ap = pl.APROVACAO_PLANO
    for i, (d, a) in enumerate(zip(gp.ENTREGA_1, arquivos), 1):
        if i == 10:  # plano de ensino de LOG: aprovado pelo docente responsável (Etapa 4)
            L.append(f'| {i} | {d} | `{a}` | Aprovado ({ap["versao_plano"]}, {date(*ap["data"]):%d/%m/%Y}) | '
                     f'{ap["parecer"]} |')
        else:
            L.append(f'| {i} | {d} | `{a}` | Aguardando validação | |')
    escrever('08_Validacao_Pedagogica/Controle_Validacao_Entrega_01.md', L)


def historico():
    L = ['# Histórico de alterações', '', 'Toda alteração relevante é registrada aqui e na tabela '
                                        '`tbHistoricoAlteracoes` da base do Power BI.', '',
         '| Id | Data | Item | Alteração | Motivo | Responsável | Versão |', '|---|---|---|---|---|---|---|']
    L += [f'| {h[0]} | {h[1]:%d/%m/%Y} | {h[2]} | {h[3]} | {h[4]} | {h[5]} | {h[6]} |' for h in gp.HISTORICO]
    L += ['', '## Materiais anteriores ao briefing', '',
          'Ficam na pasta `_arquivo`, fora de `Planejamento_Tecnico_DS`, e não fazem parte do planejamento oficial:', '',
          '- `modulo-logica-sa1/` (e o artefato publicado do módulo SA1) — **Em elaboração**. O conteúdo (fluxograma no '
          'draw.io, primeiros programas em C#, Git) será reaproveitado nas aulas LOG-A001 a LOG-A008 depois da '
          'aprovação do plano de ensino.',
          '- `Cronograma_DS_2027-2028.xlsx` — **Demonstrativo**: encontros de 4 h e SAs não aprovadas.',
          '- `BI_DS2027_base_ficticia.xlsx` (e o painel web publicado) — **Demonstrativo, dados fictícios**: 20 alunos '
          'inventados e regra de aprovação não verificada (DIV-07).']
    escrever('09_Historico_de_Alteracoes/Historico_de_Alteracoes.md', L)


def indice_planos():
    L = ['# Planos de ensino — índice', '', 'Os planos ficam em `04_Unidades_Curriculares_AULAS/<UC>/Plano_de_Ensino/`. '
                                          'Ordem de elaboração definida no briefing (seção 16).', '',
         '| Ordem | UC | CH | Status | Arquivo |', '|---|---|---|---|---|']
    for s, o, nome, _, ch, pasta in po.UCS:
        if s == 'LOG':
            ap = pl.APROVACAO_PLANO
            L.append(f'| {o} | {nome} | {ch} | Aprovado ({ap["versao_plano"]}, {date(*ap["data"]):%d/%m/%Y}) | '
                     f'`04_Unidades_Curriculares_AULAS/{pasta}/Plano_de_Ensino/Plano_de_Ensino_LOG.md` |')
        elif s == 'BE':
            ap = pb.APROVACAO_PLANO
            sit = (f'Aprovado ({ap["versao_plano"]}, {date(*ap["data"]):%d/%m/%Y})' if ap
                   else 'Aguardando validação (v0.1, 24/12/2026)')
            L.append(f'| {o} | {nome} | {ch} | {sit} | '
                     f'`04_Unidades_Curriculares_AULAS/{pasta}/Plano_de_Ensino/Plano_de_Ensino_BE.md` |')
        else:
            L.append(f'| {o} | {nome} | {ch} | Não iniciado | — |')
    escrever('03_Planos_de_Ensino/Indice_Planos_de_Ensino.md', L)


def pagina_planejamento():
    arq = lambda rel, nome=None: f'[{nome or rel.split("/")[-1]}]({rel})'
    A = '01_Analise_Curricular'
    L = ['# Planejamento do Técnico em Desenvolvimento de Sistemas', '', '[← Início do repositório](../README.md)', '',
         'Os documentos que sustentam as aulas: a análise do Plano de Curso, o cronograma, os planos de ensino e o painel.',
         '', '## O que tem em cada pasta', '', '| Pasta | O que tem |', '|---|---|',
         '| [00_Documentos_Oficiais](00_Documentos_Oficiais/README.md) | Lista dos documentos oficiais recebidos e pendentes |',
         f'| `{A}` | {arq(A + "/01_Analise_Plano_de_Curso.md", "Análise do Plano de Curso")} · '
         f'{arq(A + "/02_Analise_MSEP.md", "Análise da MSEP")} · {arq(A + "/03_Matriz_Curricular.md", "Matriz curricular")} · '
         f'{arq(A + "/04_Divergencias_e_Pendencias.md", "Divergências e pendências")} · '
         f'{arq(A + "/05_Sequencia_Tecnologica.md", "Sequência tecnológica")} |',
         '| `02_Calendario_e_Cronograma` | Cronograma mestre de 3 semestres (adotado) e de 4 semestres (só referência), com datas '
         'simuladas |',
         '| `03_Planos_de_Ensino` | ' + arq('03_Planos_de_Ensino/Indice_Planos_de_Ensino.md', 'Índice dos planos de ensino') +
         ' |',
         '| `04_Unidades_Curriculares_AULAS` | As 12 unidades curriculares. As aulas prontas estão na ' +
         arq('04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/README.md', 'Trilha de Lógica') + ' |',
         '| `06_Referencias` | ' + arq('06_Referencias/Referencias_Plano_de_Curso.md', 'Referências do Plano de Curso') + ' · ' +
         arq('06_Referencias/Referencias_Tecnicas.md', 'Referências técnicas') + ' |',
         '| `07_Power_BI` | Base de dados e ' + arq('07_Power_BI/Dashboard/Especificacao_e_Montagem.md',
                                                    'painel do planejamento') + ' |',
         '| `08_Validacao_Pedagogica` | Listas de conferência e ' +
         arq('08_Validacao_Pedagogica/Verificacao_LOG_x_Plano_de_Curso.md', 'verificação de Lógica com o Plano de Curso') + ' e ' +
         arq('08_Validacao_Pedagogica/Relatorio_de_Consolidacao_LOG.md', 'relatório de consolidação de Lógica') + ' |',
         '| `09_Historico_de_Alteracoes` | ' + arq('09_Historico_de_Alteracoes/Historico_de_Alteracoes.md',
                                                   'Histórico de alterações') + ' e o briefing do projeto |', '',
         '## Situação', '',
         '- **Entrega 1** (análise dos documentos e estrutura do planejamento): aprovada pelo docente responsável em '
         '15/12/2026.',
         '- **Planos de ensino:** Lógica, aprovado em 15/12/2026' + (
             f'; Back-End, aprovado em {pr.data_aprovacao("BE"):%d/%m/%Y}' if pb.APROVACAO_PLANO else '') +
         '. A ciência das coordenações está pendente (PEN-13).',
         '- **Aulas:** aprovadas uma a uma; a situação de cada uma está na página da unidade curricular.', '',
         '## Convenções', '',
         '- **PC** = Plano de Curso (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (2019). '
         'Toda definição pedagógica cita documento e página.',
         '- **Categorias:** Oficial (transcrito do PC) · Orientação MSEP · Proposta da equipe · Atualização '
         'tecnológica sugerida (escolha do projeto ou enriquecimento).',
         '- **Datas:** o cronograma tem `DataPrevista` vazia (sem calendário oficial) e `DataSimulada` (hipótese).',
         '- **Dados de alunos:** nenhum. `FatoAvaliacoes` está vazia.',
         '- **Gabaritos:** sempre em `Material_do_Docente/Gabaritos`, nunca no material do aluno.', '',
         'Os arquivos gerados por programa são refeitos com os scripts de [`_fontes`](../_fontes/README.md).']
    escrever('README.md', L)


if __name__ == '__main__':
    pastas()
    uc_readmes()
    print(matriz_md().name, divergencias_md().name, referencias_tecnicas().name)
    modelo = (po.PASTA / 'modelos' / '05_Sequencia_Tecnologica.md').read_text(encoding='utf-8')
    escrever('01_Analise_Curricular/05_Sequencia_Tecnologica.md', modelo.replace('{{TABELA_TECNOLOGIAS}}',
                                                                               tecnologias_tabela()))
    validacao()
    historico()
    indice_planos()
    pagina_planejamento()
    gerar_trilha.gerar()
    verificar_log.gerar()
    print('Estrutura e documentos gerados.')
