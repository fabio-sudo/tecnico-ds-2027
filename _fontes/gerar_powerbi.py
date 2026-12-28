# -*- coding: utf-8 -*-
"""Gera as fontes do Power BI (07_Power_BI): base em Excel, consultas Power Query, medidas DAX, tema e documentação.

O projeto do painel (PBIP) é gerado por gerar_pbip.py a partir destas definições. Consultas M e medidas DAX foram
executadas no Power BI Desktop 2.160.1233.0 em 15/12/2026 (ver 07_Power_BI/Dashboard/Verificacao_PBIP_2026-12-15.md).
Executar sem -I.
"""
import json
from datetime import date

import divergencias as dv
import gerar_cronograma as gc
import calendario as cal
import plano_oficial as po
import proposta_log as pl
import propostas as pr
import tecnologias as tc
from estilo import FMT_DATA, FMT_HORAS, RAIZ, novo_wb, salvar, tabela, texto

PBI = RAIZ / '07_Power_BI'
EM = po.carregar_ementas()
HOJE = date(2026, 12, 15)

STATUS_PRODUCAO = [
    ('Não iniciado', 'Nenhum arquivo produzido.'),
    ('Em elaboração', 'Produção em andamento pelo docente/equipe.'),
    ('Em revisão', 'Revisão interna (técnica, pedagógica ou de linguagem).'),
    ('Aguardando validação', 'Enviado ao responsável pela validação.'),
    ('Aprovado', 'Validado pelo responsável. Só o responsável atribui este status (briefing, seção 15).'),
    ('Necessita ajustes', 'Devolvido com ajustes solicitados.'),
]
STATUS_EXECUCAO = [
    ('Prevista', 'Aula ainda não ministrada.'),
    ('Realizada', 'Aula ministrada com a carga prevista.'),
    ('Realizada parcialmente', 'Aula ministrada com carga menor que a prevista.'),
    ('Reprogramada', 'Data alterada; a nova data fica em DataPrevista do cronograma atualizado.'),
    ('Não realizada', 'Aula cancelada sem reposição registrada.'),
]
TIPOS_MATERIAL = [
    # id, nome, arquivo/pasta na Aula_nnn, público, obrigatório
    ('MAT-01', 'Plano de aula', 'Plano_de_Aula.md', 'Docente', 'Sim'),
    ('MAT-02', 'Material teórico (apostila)', 'Material_Teorico.md', 'Aluno', 'Sim'),
    ('MAT-03', 'Apresentação', 'Apresentacao.pptx', 'Aluno', 'Sim'),
    ('MAT-04', 'Atividades', 'Atividades/', 'Aluno', 'Sim'),
    ('MAT-05', 'Código-fonte', 'Codigo_Fonte/', 'Aluno', 'Quando aplicável'),
    ('MAT-06', 'Avaliação', 'Avaliacao/', 'Aluno', 'Sim'),
    ('MAT-07', 'Gabaritos e rubricas', 'Material_do_Docente/Gabaritos/', 'Docente', 'Sim'),
    ('MAT-08', 'Material do docente (roteiro e checklist)', 'Material_do_Docente/', 'Docente', 'Sim'),
    ('MAT-09', 'Referências', 'Referencias.md', 'Aluno', 'Sim'),
]
ENTREGA_1 = [
    'Análise do Plano de Curso', 'Análise das exigências pedagógicas da MSEP', 'Matriz curricular completa',
    'Mapeamento das capacidades e conhecimentos', 'Distribuição oficial das cargas horárias',
    'Proposta de sequência tecnológica', 'Cronograma mestre preliminar', 'Estrutura das fontes de dados para o Power BI',
    'Identificação de informações pendentes', 'Proposta do plano de ensino de LOG',
]

# Dicionário: tabela -> (granularidade, chave, origem, [(coluna, tipo, descrição)])
DIC = {}


def reg_tab(nome, gran, chave, origem, colunas):
    DIC[nome] = (gran, chave, origem, colunas)
    return [c[0] for c in colunas]


def montar():
    linhas_crono, _ = gc.montar(cal.VARIANTE_3S)
    planos = pr.aprovados()
    todas_sas = [s for uc in planos for s in pr.sas(uc)]
    todas_aulas = [(uc, a) for uc in planos for a in pr.aulas(uc)]
    aulas_presenciais = [x for x in linhas_crono if x[14] == 'Presencial']
    t = {}

    cols = reg_tab('DimCurso', 'Uma linha (o curso)', 'IdCurso', 'Plano de Curso p. 4, 12, 13, 64', [
        ('IdCurso', 'Texto', 'Identificador do curso'), ('Curso', 'Texto', 'Nome do curso'),
        ('Eixo', 'Texto', 'Eixo tecnológico'), ('Area', 'Texto', 'Área tecnológica'),
        ('Segmento', 'Texto', 'Segmento'), ('NivelQualificacao', 'Inteiro', 'Nível de qualificação'),
        ('CBO', 'Texto', 'Ocupação CBO'), ('CargaHorariaTotal', 'Decimal', 'Carga horária total (h)'),
        ('Objetivo', 'Texto', 'Objetivo do curso'), ('Fonte', 'Texto', 'Páginas do Plano')])
    c = po.CURSO
    t['DimCurso'] = (cols, [[c['CodigoCurso'], c['Nome'], c['Eixo'], c['Area'], c['Segmento'],
                             c['NivelQualificacao'], c['CBO'], c['CargaHorariaTotal'], c['Objetivo'], c['Fonte']]])

    cols = reg_tab('DimModulo', 'Um módulo', 'IdModulo', 'Plano de Curso p. 22 e 25-26', [
        ('IdModulo', 'Texto', 'MB, ME1, ME2'), ('Modulo', 'Texto', 'Nome do módulo'),
        ('Ordem', 'Inteiro', 'Ordem no itinerário'), ('CargaHoraria', 'Decimal', 'Carga declarada (h)'),
        ('Origem', 'Texto', 'Funções do perfil de origem e página')])
    t['DimModulo'] = (cols, [[m[0], m[1], m[3], m[2], m[4]] for m in po.MODULOS])

    cols = reg_tab('DimUnidadeCurricular', 'Uma UC', 'IdUC', 'Plano de Curso p. 22 e ementas p. 29-64', [
        ('IdUC', 'Texto', 'Sigla da UC (LOG, SO, ...)'), ('Ordem', 'Inteiro', 'Ordem do briefing'),
        ('UnidadeCurricular', 'Texto', 'Nome oficial'), ('IdModulo', 'Texto', 'Módulo (itinerário p. 22)'),
        ('CargaHoraria', 'Decimal', 'Carga horária oficial (h). Única fonte das horas oficiais'),
        ('PaginaInicial', 'Inteiro', 'Primeira página da ementa'), ('PaginaFinal', 'Inteiro', 'Última página'),
        ('Objetivo', 'Texto', 'Objetivo da UC (ementa)'), ('Pasta', 'Texto', 'Pasta em 04_Unidades_Curriculares_AULAS'),
        ('StatusPlanoEnsino', 'Texto', 'Status de produção do plano de ensino da UC')])
    t['DimUnidadeCurricular'] = (cols, [
        [u[0], u[1], u[2], po.MODULO_COD[u[3]], u[4], EM[u[0]]['pagina_inicial'], EM[u[0]]['pagina_final'],
         EM[u[0]]['objetivo'], u[5], 'Aprovado' if u[0] in planos else 'Não iniciado'] for u in po.UCS])

    cols = reg_tab('DimCapacidade', 'Uma capacidade de uma UC', 'IdCapacidade', 'Ementas (PC p. 29-64)', [
        ('IdCapacidade', 'Texto', '<UC>-CBnn, -CTnn ou -CSnn'), ('IdUC', 'Texto', 'UC'),
        ('Tipo', 'Texto', 'Básica, Técnica ou Socioemocional'), ('Numero', 'Inteiro', 'Número na ementa'),
        ('Capacidade', 'Texto', 'Texto oficial'), ('Pagina', 'Inteiro', 'Página do Plano')])
    t['DimCapacidade'] = (cols, [[po.id_capacidade(u[0], k), u[0], k['tipo'], int(k['numero']), k['texto'],
                                  k['pagina']] for u in po.UCS for k in EM[u[0]]['capacidades']])

    cols = reg_tab('DimConhecimento', 'Um item de conhecimento de uma UC', 'IdConhecimento', 'Ementas', [
        ('IdConhecimento', 'Texto', '<UC>-K<código>'), ('IdUC', 'Texto', 'UC'), ('Codigo', 'Texto', 'Código na ementa'),
        ('Nivel', 'Inteiro', 'Profundidade na hierarquia (1 = item principal)'),
        ('IdConhecimentoPai', 'Texto', 'Item superior'), ('Conhecimento', 'Texto', 'Texto oficial'),
        ('Pagina', 'Inteiro', 'Página do Plano')])
    lin = []
    for u in po.UCS:
        for k in EM[u[0]]['conhecimentos']:
            pai = k['codigo'].rsplit('.', 1)[0] if '.' in k['codigo'] else None
            lin.append([po.id_conhecimento(u[0], k), u[0], k['codigo'], k['nivel'],
                        f'{u[0]}-K{pai}' if pai else None, k['texto'], k['pagina']])
    t['DimConhecimento'] = (cols, lin)

    cols = reg_tab('DimSituacaoAprendizagem', 'Uma SA', 'IdSA', 'Planos de ensino (proposta)', [
        ('IdSA', 'Texto', '<UC>-SAn'), ('IdUC', 'Texto', 'UC'), ('Titulo', 'Texto', 'Título'),
        ('Estrategia', 'Texto', 'Estratégia desafiadora (MSEP p. 114-120)'), ('CargaHoraria', 'Decimal', 'Horas da SA, com as não presenciais'),
        ('AulaInicial', 'Inteiro', 'Primeira aula'), ('AulaFinal', 'Inteiro', 'Última aula'),
        ('StatusProducao', 'Texto', 'Status de produção'), ('Desafio', 'Texto', 'Desafio proposto')])
    t['DimSituacaoAprendizagem'] = (cols, [[s['id'], s['uc'], s['titulo'], s['estrategia'], s['horas_totais'], s['aulas'][0],
                                            s['aulas'][1], 'Aprovado', s['desafio']] for s in todas_sas])

    cols = reg_tab('DimCriterio', 'Um critério de avaliação de uma SA', 'IdCriterio', 'Planos de ensino (proposta)', [
        ('IdCriterio', 'Texto', '<IdSA>-CRnn'), ('IdSA', 'Texto', 'SA'), ('IdUC', 'Texto', 'UC'),
        ('TipoCriterio', 'Texto', 'Dicotômico ou Gradual (MSEP p. 129-133)'), ('Criterio', 'Texto', 'Texto'),
        ('Instrumentos', 'Texto', 'Instrumentos da SA')])
    t['DimCriterio'] = (cols, [[f"{s['id']}-CR{i:02d}", s['id'], s['uc'], 'Dicotômico' if tp == 'D' else 'Gradual',
                                txt, '; '.join(s['instrumentos'])]
                               for s in todas_sas for i, (tp, _, txt) in enumerate(s['criterios'], start=1)])

    cols = reg_tab('DimTecnologia', 'Uma tecnologia', 'IdTecnologia', '_fontes/tecnologias.py', [
        ('IdTecnologia', 'Texto', 'Código'), ('Tecnologia', 'Texto', 'Nome'), ('Categoria', 'Texto', 'Categoria'),
        ('Classificacao', 'Texto', 'Citada no Plano / Escolha do projeto / Enriquecimento'),
        ('UCs', 'Texto', 'UCs em que é usada'), ('RelacaoPlano', 'Texto', 'Capacidade ou conhecimento e página'),
        ('Versao', 'Texto', 'Versão de referência'), ('LicencaSuporte', 'Texto', 'Licença e suporte'),
        ('URL', 'Texto', 'Página oficial'), ('Verificacao', 'Texto', 'Como foi verificada'),
        ('DataVerificacao', 'Data', 'Data da verificação')])
    t['DimTecnologia'] = (cols, [[x[0], x[1], x[2], tc.CLASSIFICACAO[x[3]], ', '.join(x[4]), x[5], x[6], x[7],
                                  x[8], x[9], date.fromisoformat(tc.data_verificacao(x[0]))] for x in tc.TECNOLOGIAS])

    cols = reg_tab('DimStatus', 'Um status de um tipo', 'IdStatus', 'Briefing, seção 15 (produção); proposta '
                                                                   '(execução)', [
        ('IdStatus', 'Texto', 'Código'), ('Status', 'Texto', 'Nome'),
        ('TipoStatus', 'Texto', 'Produção (materiais, aulas, planos) ou Execução (aulas ministradas)'),
        ('Ordem', 'Inteiro', 'Ordem de exibição'), ('Descricao', 'Texto', 'Significado')])
    t['DimStatus'] = (cols, [[f'PROD-{i}', s, 'Produção', i, d] for i, (s, d) in enumerate(STATUS_PRODUCAO, 1)] +
                      [[f'EXEC-{i}', s, 'Execução', i, d] for i, (s, d) in enumerate(STATUS_EXECUCAO, 1)])

    cols = reg_tab('DimTipoMaterial', 'Um tipo de material da aula', 'IdTipoMaterial', 'Briefing, seção 13 (pasta '
                                                                                        'Aula_nnn)', [
        ('IdTipoMaterial', 'Texto', 'Código'), ('TipoMaterial', 'Texto', 'Nome'),
        ('ArquivoOuPasta', 'Texto', 'Local dentro de Aula_nnn'), ('Publico', 'Texto', 'Aluno ou Docente'),
        ('Obrigatorio', 'Texto', 'Sim ou Quando aplicável')])
    t['DimTipoMaterial'] = (cols, [list(x) for x in TIPOS_MATERIAL])

    # Fatos
    cols = reg_tab('FatoAtividades', 'Uma atividade de uma aula', 'IdAtividade', 'Planos de aula', [
        ('IdAtividade', 'Texto', '<CodigoAula>-ATnn'), ('CodigoAula', 'Texto', 'Aula'), ('IdUC', 'Texto', 'UC'),
        ('IdSA', 'Texto', 'SA'), ('TipoAtividade', 'Texto', 'Atividade principal ou nível 1 a 7 (seção F)'),
        ('Descricao', 'Texto', 'Descrição'), ('StatusProducao', 'Texto', 'Status de produção'),
        ('Caminho', 'Texto', 'Pasta da atividade')])
    lin, ativ_cap = [], []
    pasta_uc = {u[0]: u[5] for u in po.UCS}
    for uc, a in todas_aulas:
        cod = pr.codigo(uc, a[0])
        pasta = f'04_Unidades_Curriculares_AULAS/{pasta_uc[uc]}/Aula_{a[0]:03d}/Atividades'
        prod = pr.producao(uc).get(a[0])
        if prod:  # aula produzida: as atividades reais da seção F
            for n, tipo, desc, caps in prod['atividades']:
                lin.append([f'{cod}-AT{n:02d}', cod, uc, a[1], tipo, desc, prod['status'], pasta])
                ativ_cap += [[f'{cod}-AT{n:02d}', c] for c in caps]
        else:  # aula ainda não produzida: a atividade principal prevista no plano de ensino
            lin.append([f'{cod}-AT01', cod, uc, a[1], 'Atividade principal', a[6], 'Não iniciado', pasta])
            ativ_cap += [[f'{cod}-AT01', c] for c in a[3]]
    t['FatoAtividades'] = (cols, lin)

    cols = reg_tab('FatoMateriais', 'Um tipo de material de uma aula presencial', 'IdMaterial',
                   'Gerado do cronograma mestre (3S); status mantido pelo docente', [
        ('IdMaterial', 'Texto', '<CodigoAula>-MATnn'), ('CodigoAula', 'Texto', 'Aula'), ('IdUC', 'Texto', 'UC'),
        ('IdTipoMaterial', 'Texto', 'Tipo'), ('Aplicavel', 'Texto', 'Sim/Não (ex.: aula sem código-fonte)'),
        ('StatusProducao', 'Texto', 'Status de produção'), ('Versao', 'Texto', 'Versão do arquivo'),
        ('DataAtualizacao', 'Data', 'Última alteração'), ('Responsavel', 'Texto', 'Quem produziu'),
        ('Caminho', 'Texto', 'Caminho do arquivo'), ('Observacao', 'Texto', 'Observação')])
    lin = []
    for x in aulas_presenciais:
        for m in TIPOS_MATERIAL:
            prod = pr.producao(x[11]).get(x[3]) if x[11] in planos else None
            if prod:
                na = prod['nao_aplicavel'].get(m[0])
                lin.append([f'{x[1]}-{m[0].replace("-", "")}', x[1], x[11], m[0], 'Não' if na else 'Sim',
                            prod['status'], prod['versao'], date(*prod['data']), prod['responsavel'],
                            f'{x[26]}/{m[2]}', na or prod['materiais'].get(m[0])])
            else:
                lin.append([f'{x[1]}-{m[0].replace("-", "")}', x[1], x[11], m[0], 'Sim', 'Não iniciado', None, None,
                            None, f'{x[26]}/{m[2]}', None])
    t['FatoMateriais'] = (cols, lin)

    cols = reg_tab('FatoValidacao', 'Um registro de validação (histórico; o mais recente por item é o vigente)',
                   'IdValidacao', 'Controle de validação do docente', [
        ('IdValidacao', 'Texto', 'VAL-nnnn (sequencial, define a ordem)'), ('TipoItem', 'Texto',
                                                                           'Entrega, Plano de ensino, SA ou Aula'),
        ('Referencia', 'Texto', 'Código do item validado'), ('CodigoAula', 'Texto', 'Preencher quando o item é aula'),
        ('IdUC', 'Texto', 'UC'), ('Descricao', 'Texto', 'Item'), ('DataSubmissao', 'Data', 'Envio para validação'),
        ('Responsavel', 'Texto', 'Responsável pela validação (pendente PEN-13)'),
        ('DataValidacao', 'Data', 'Data do parecer'), ('Status', 'Texto', 'Status de produção'),
        ('Parecer', 'Texto', 'Parecer do responsável'), ('Versao', 'Texto', 'Versão avaliada')])
    lin = [[f'VAL-{i:04d}', 'Entrega', f'ENT1-{i:02d}', None, 'LOG' if i == 10 else None, d, HOJE, None, None,
            'Aguardando validação', None, 'v0.1'] for i, d in enumerate(ENTREGA_1, start=1)]
    k = len(lin)
    for s in pl.SAS:
        k += 1
        lin.append([f'VAL-{k:04d}', 'SA', s['id'], None, 'LOG', s['titulo'], HOJE, None, None, 'Aguardando validação',
                    None, 'v0.1'])
    # Reenvio do plano de LOG revisado (v0.2) para a Etapa 4: novo registro do mesmo item; o mais recente é o vigente.
    lin.append([f'VAL-{k + 1:04d}', 'Entrega', 'ENT1-10', None, 'LOG', ENTREGA_1[9] + ' (v0.2, revisão para a Etapa 4)',
                HOJE, None, None, 'Aguardando validação', None, 'v0.2'])
    # Aprovação do docente responsável (Etapa 4): plano v0.2 e as 4 SAs v0.1. Novos registros; o mais recente é o vigente.
    ap = pl.APROVACAO_PLANO
    dt = date(*ap['data'])
    k = len(lin)
    lin.append([f'VAL-{k + 1:04d}', 'Entrega', 'ENT1-10', None, 'LOG', ENTREGA_1[9] + ' (v0.2)', HOJE,
                ap['responsavel'], dt, 'Aprovado', ap['parecer'], ap['versao_plano']])
    for j, s in enumerate(pl.SAS, start=2):
        lin.append([f'VAL-{k + j:04d}', 'SA', s['id'], None, 'LOG', s['titulo'], HOJE, ap['responsavel'], dt,
                    'Aprovado', 'Aprovada com o plano de ensino de LOG v0.2.', ap['versao_sas']])
    # Aulas produzidas na Etapa 5, enviadas para validação uma a uma.
    for num, prod in sorted(pl.PRODUCAO_AULAS.items()):
        a = pl.AULAS[num - 1]
        envio = None
        for versao, dt, status, resp, parecer in prod['validacoes']:
            if status == 'Aguardando validação':
                envio = date(*dt)
            lin.append([f'VAL-{len(lin) + 1:04d}', 'Aula', f'LOG-A{num:03d}', f'LOG-A{num:03d}', 'LOG',
                        f'Aula {num} — {a[2]} (plano de aula e materiais)', envio, resp,
                        date(*dt) if resp else None, status, parecer, versao])
    # Demais planos de ensino: envio e aprovação do plano, das SAs e, depois, das aulas (LOG fica acima, na ordem em que foi feito).
    for uc, m in planos.items():
        if uc == 'LOG':
            continue
        ap, dt = m.APROVACAO_PLANO, pr.data_aprovacao(uc)
        nome = f'Plano de ensino de {uc}'
        itens = [('Plano de ensino', f'{uc}-PLANO', nome, ap['versao_plano'], ap['parecer'])] + [
            ('SA', s['id'], s['titulo'], ap['versao_sas'], f'Aprovada com o plano de ensino de {uc} {ap["versao_plano"]}.')
            for s in pr.sas(uc)]
        for tipo, ref, desc, versao, _ in itens:
            lin.append([f'VAL-{len(lin) + 1:04d}', tipo, ref, None, uc, desc, dt, None, None, 'Aguardando validação', None, versao])
        for tipo, ref, desc, versao, parecer in itens:
            lin.append([f'VAL-{len(lin) + 1:04d}', tipo, ref, None, uc, desc, dt, ap['responsavel'], dt, 'Aprovado', parecer,
                        versao])
        for num, prod in sorted(m.PRODUCAO_AULAS.items()):
            envio, cod = None, pr.codigo(uc, num)
            for versao, d, status, resp, parecer in prod['validacoes']:
                if status == 'Aguardando validação':
                    envio = date(*d)
                lin.append([f'VAL-{len(lin) + 1:04d}', 'Aula', cod, cod, uc,
                            f'Aula {num} — {pr.aula(uc, num)[2]} (plano de aula e materiais)', envio, resp,
                            date(*d) if resp else None, status, parecer, versao])
    t['FatoValidacao'] = (cols, lin)

    cols = reg_tab('FatoAvaliacoes', 'Um resultado de um aluno em um critério (estrutura vazia)', 'IdRegistro',
                   'Registros reais do docente (nenhum dado de aluno nesta entrega)', [
        ('IdRegistro', 'Texto', 'AV-nnnnn'), ('CodigoAluno', 'Texto', 'Código anônimo do aluno (sem nome)'),
        ('IdSA', 'Texto', 'SA'), ('IdCriterio', 'Texto', 'Critério'), ('IdCapacidade', 'Texto', 'Capacidade avaliada'),
        ('TipoAvaliacao', 'Texto', 'Diagnóstica, Formativa ou Somativa (MSEP p. 125)'),
        ('Instrumento', 'Texto', 'Instrumento usado'), ('Data', 'Data', 'Data'),
        ('Resultado', 'Texto', 'Atingiu / Não atingiu (dicotômico) ou nível (gradual)'),
        ('Nivel', 'Inteiro', 'Nível da rubrica (1 a 4)'), ('Recuperacao', 'Texto', 'Sim/Não'),
        ('Observacao', 'Texto', 'Observação')])
    t['FatoAvaliacoes'] = (cols, [])

    # Associações
    cols = reg_tab('AulaCapacidade', 'Uma capacidade trabalhada em uma aula', 'CodigoAula + IdCapacidade',
                   'Planos de aula e planos de ensino aprovados', [
        ('CodigoAula', 'Texto', 'Aula'), ('IdCapacidade', 'Texto', 'Capacidade'),
        ('Avaliada', 'Texto', 'Sim quando a aula tem avaliação somativa que verifica a capacidade')])
    crit_caps = {s['id']: {c for _, cs, _ in s['criterios'] for c in cs} for s in todas_sas}
    t['AulaCapacidade'] = (cols, [[pr.codigo(uc, a[0]), c, 'Sim' if 'Somativa' in a[8] and c in crit_caps[a[1]] else
                                   'Não'] for uc, a in todas_aulas for c in a[3]])
    cols = reg_tab('AulaConhecimento', 'Um conhecimento tratado em uma aula', 'CodigoAula + IdConhecimento',
                   'Planos de aula e planos de ensino aprovados', [('CodigoAula', 'Texto', 'Aula'),
                                                        ('IdConhecimento', 'Texto', 'Conhecimento')])
    t['AulaConhecimento'] = (cols, [[pr.codigo(uc, a[0]), f'{uc}-K{k}'] for uc, a in todas_aulas for k in a[4]])
    cols = reg_tab('AulaSituacaoAprendizagem', 'Uma aula em uma SA', 'CodigoAula + IdSA', 'Planos de ensino', [
        ('CodigoAula', 'Texto', 'Aula'), ('IdSA', 'Texto', 'SA')])
    t['AulaSituacaoAprendizagem'] = (cols, [[pr.codigo(uc, a[0]), a[1]] for uc, a in todas_aulas])
    cols = reg_tab('AtividadeCapacidade', 'Uma capacidade mobilizada por uma atividade', 'IdAtividade + IdCapacidade',
                   'Planos de aula', [('IdAtividade', 'Texto', 'Atividade'), ('IdCapacidade', 'Texto', 'Capacidade')])
    t['AtividadeCapacidade'] = (cols, ativ_cap)
    cols = reg_tab('CriterioCapacidade', 'Uma capacidade verificada por um critério', 'IdCriterio + IdCapacidade',
                   'Planos de ensino', [('IdCriterio', 'Texto', 'Critério'), ('IdCapacidade', 'Texto', 'Capacidade')])
    t['CriterioCapacidade'] = (cols, [[f"{s['id']}-CR{i:02d}", c] for s in todas_sas
                                      for i, (_, cs, _) in enumerate(s['criterios'], start=1) for c in cs])

    # Referência
    cols = reg_tab('RefCargaHorariaPlano', 'Horas de uma UC em um semestre de uma variante', 'Variante + IdUC + '
                                                                                           'Semestre',
                   'Plano de Curso p. 23 e 24', [
        ('Variante', 'Texto', '3S ou 4S'), ('IdUC', 'Texto', 'UC'), ('Semestre', 'Inteiro', 'Semestre'),
        ('HorasPresenciais', 'Decimal', 'Horas presenciais'), ('HorasNaoPresenciais', 'Decimal', 'Horas não '
                                                                                                   'presenciais'),
        ('Fonte', 'Texto', 'Página')])
    lin = [['3S', s, sem, p, n, 'PC p. 23'] for s, d in po.QUADRO_3S.items() for sem, (p, n) in d.items()]
    lin += [['4S', s, sem, h, 0, 'PC p. 24'] for s, d in po.QUADRO_4S.items() for sem, h in d.items()]
    t['RefCargaHorariaPlano'] = (cols, lin)
    cols = reg_tab('RefPerfilProfissional', 'Um elemento do perfil (função, subfunção ou padrão)', 'Codigo',
                   'Plano de Curso p. 13-17', [('Nivel', 'Texto', 'Função, Subfunção ou Padrão de desempenho'),
                                               ('Codigo', 'Texto', 'Código'), ('Funcao', 'Texto', 'Função'),
                                               ('CodigoPai', 'Texto', 'Subfunção do padrão'),
                                               ('Texto', 'Texto', 'Texto oficial'), ('Pagina', 'Inteiro', 'Página')])
    lin = [['Função', f, f, None, txt, pg] for f, txt, pg in po.FUNCOES]
    for cod, f, txt, pg, padroes in po.SUBFUNCOES:
        lin.append(['Subfunção', cod, f, None, txt, pg])
        lin += [['Padrão de desempenho', pc, f, cod, pt, pp] for pc, pt, pp in padroes]
    t['RefPerfilProfissional'] = (cols, lin)
    cols = reg_tab('UCSubfuncao', 'Uma relação proposta entre UC e subfunção', 'IdUC + Subfuncao',
                   'Proposta da equipe — aguardando validação', [
        ('IdUC', 'Texto', 'UC'), ('Subfuncao', 'Texto', 'Subfunção do perfil'), ('Justificativa', 'Texto', 'Motivo'),
        ('Situacao', 'Texto', 'Aguardando validação')])
    t['UCSubfuncao'] = (cols, [[s, cod, j, 'Aguardando validação'] for s, lst in po.UC_SUBFUNCAO_PROPOSTA.items()
                               for cod, j in lst])
    cols = reg_tab('Divergencias', 'Uma divergência registrada', 'Id', 'Análise curricular', [
        ('Id', 'Texto', 'DIV-nn'), ('Tema', 'Texto', 'Tema'), ('Descricao', 'Texto', 'Descrição'),
        ('Fontes', 'Texto', 'Páginas'), ('Impacto', 'Texto', 'Impacto'), ('Encaminhamento', 'Texto', 'Proposta'),
        ('Situacao', 'Texto', 'Situação')])
    t['Divergencias'] = (cols, [list(d) for d in dv.DIVERGENCIAS])
    cols = reg_tab('Pendencias', 'Uma informação pendente', 'Id', 'Análise curricular', [
        ('Id', 'Texto', 'PEN-nn'), ('Informacao', 'Texto', 'Informação'), ('NecessariaPara', 'Texto', 'Uso'),
        ('QuemFornece', 'Texto', 'Responsável'), ('ImpactoSeFaltar', 'Texto', 'Impacto'),
        ('Situacao', 'Texto', 'Pendente ou Recebida')])
    t['Pendencias'] = (cols, [list(p) + [dv.situacao_pendencia(p[0])] for p in dv.PENDENCIAS])
    cols = reg_tab('HistoricoAlteracoes', 'Uma alteração relevante', 'IdAlteracao', '09_Historico_de_Alteracoes', [
        ('IdAlteracao', 'Texto', 'ALT-nnnn'), ('Data', 'Data', 'Data'), ('Item', 'Texto', 'Arquivo ou item'),
        ('Alteracao', 'Texto', 'O que mudou'), ('Motivo', 'Texto', 'Por quê'), ('Responsavel', 'Texto', 'Quem'),
        ('Versao', 'Texto', 'Versão')])
    t['HistoricoAlteracoes'] = (cols, HISTORICO)
    return t


HISTORICO = [
    ['ALT-0001', HOJE, 'Planejamento_Tecnico_DS (estrutura)', 'Criação da estrutura de pastas e da entrega 1',
     'Briefing de 15/12/2026', 'Equipe (Claude)', 'v0.1'],
    ['ALT-0002', HOJE, 'modulo-logica-sa1 (módulo interativo da SA1)', 'Reclassificado de "pronto" para "Em elaboração"',
     'Produzido antes do briefing; SA ainda não aprovada (DIV-10)', 'Equipe (Claude)', 'v0.1'],
    ['ALT-0003', HOJE, 'Cronograma_DS_2027-2028.xlsx (antigo)', 'Reclassificado como "Demonstrativo"',
     'Encontros de 4 h e SAs não aprovadas; substituído pelo cronograma mestre preliminar (DIV-10)', 'Equipe (Claude)',
     'v0.1'],
    ['ALT-0004', HOJE, 'BI_DS2027_base_ficticia.xlsx (antigo)', 'Reclassificado como "Demonstrativo — dados fictícios"',
     'Contém 20 alunos fictícios e regra de aprovação não verificada (DIV-07 e DIV-10)', 'Equipe (Claude)', 'v0.1'],
    ['ALT-0005', HOJE, 'Proposta do plano de ensino de LOG', 'Versão inicial para validação', 'Entrega 1, item 10',
     'Equipe (Claude)', 'v0.1'],
    ['ALT-0006', HOJE, 'Cronogramas e parâmetros', 'Variante 3S com encontros de 225 min adotada como base; '
     'cronograma 4S mantido só como referência', 'Decisão do docente responsável em 15/12/2026 (DIV-05, PEN-02)',
     'Docente responsável', 'v0.2'],
    ['ALT-0007', HOJE, 'Painel do Power BI', 'Projeto PBIP do painel gerado por script (gerar_pbip.py), aberto, '
     'atualizado e conferido no Power BI Desktop: 31 tabelas, 68 medidas, 22 relacionamentos, 8 páginas',
     'Etapa 3 do briefing, autorizada pelo docente em 15/12/2026 ("Sim, usar 3S")', 'Equipe (Claude)', 'v0.3'],
    ['ALT-0008', HOJE, 'Plano de ensino de LOG', 'Revisão v0.2: padrões de desempenho com o texto do PC p. 14; '
     'ambiente PC p. 30-31; nota sobre capacidades técnicas; recursos, evidências e referências consolidados. '
     'Capacidades, conhecimentos, SAs, aulas e horas sem alteração',
     'Etapa 4 do briefing: apresentação do plano para aprovação, autorizada pelo docente em 15/12/2026',
     'Equipe (Claude)', 'v0.4'],
    ['ALT-0009', HOJE, 'Plano de ensino de LOG e SAs 1 a 4', 'Status de produção: Aprovado (plano v0.2, SAs v0.1)',
     'Aprovação do docente responsável em 15/12/2026, sem ajustes; ciência das coordenações pendente (PEN-13)',
     'Docente responsável', 'v0.5'],
    ['ALT-0010', HOJE, 'Aula 1 de LOG (LOG-A001)', 'Produção da aula completa, v0.1: plano de aula, material teórico '
     '(MD e PDF), apresentação de 31 slides, atividades AT01 a AT07, avaliação diagnóstica, critérios, gabaritos, guia '
     'do docente e demonstração em C# testada. Status: Aguardando validação',
     'Etapa 5 do briefing, autorizada pelo docente em 15/12/2026 ("Sim aprovo ... material passo a passo de cada aula '
     '... slides")', 'Equipe (Claude)', 'v0.6'],
    ['ALT-0011', date(2026, 12, 15), 'Aula 1 de LOG (LOG-A001) v0.1', 'Status: Necessita ajustes',
     'Parecer do docente responsável: aula muito complexa para a primeira aula (contas do desafio, muitos conceitos, '
     'etapas e atividades, diagnóstica longa); pedido de ferramenta e de material de apoio já desenvolvido',
     'Docente responsável', 'v0.7'],
    ['ALT-0012', date(2026, 12, 17), 'Aula 1 de LOG (LOG-A001) v0.2', 'Versão simplificada: 3 ideias, 1 conta, '
     'draw.io; 8 arquivos .drawio (exemplos, arquivos iniciais e soluções), Guia do draw.io com 12 telas reais, 30 '
     'slides, diagnóstica de 20 min. v0.1 arquivada em 09_Historico_de_Alteracoes. Status: Aguardando validação',
     'Atende ao parecer de 15/12/2026 (caminho "Cotidiano e fábrica" escolhido pelo docente)', 'Equipe (Claude)', 'v0.8'],
    ['ALT-0013', date(2026, 12, 17), 'Aula 1 de LOG (LOG-A001) v0.2', 'Status: Necessita ajustes (exemplos aprovados)',
     'Parecer do docente responsável: mais exemplos de esporte e videogame; sequência didática por atividade nos slides; '
     'tutorial do docente', 'Docente responsável', 'v0.9'],
    ['ALT-0014', date(2026, 12, 17), 'Aula 1 de LOG (LOG-A001) v0.3', 'Exemplos de esporte e videogame no draw.io; 40 '
     'slides com abertura de cada atividade (o que vai ser ensinado, ferramenta, o que esperar do aluno); Guia do '
     'docente como tutorial com telas. Status: Aguardando validação', 'Atende ao parecer de 17/12/2026',
     'Equipe (Claude)', 'v1.0'],
    ['ALT-0015', date(2026, 12, 17), 'Pasta das unidades curriculares',
     'Scripts passaram a usar 04_Unidades_Curriculares_AULAS', 'O docente renomeou a pasta 04_Unidades_Curriculares',
     'Equipe (Claude)', 'v1.0'],
    ['ALT-0016', date(2026, 12, 17), 'Aula 1 de LOG (LOG-A001) v0.3', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 17/12/2026, sem ajustes ("Aprovo a v0.3")', 'Docente responsável', 'v1.1'],
    ['ALT-0017', date(2026, 12, 18), 'Aula 2 de LOG (LOG-A002) v0.1', 'Produção da aula completa: plano, material '
     'teórico, 31 slides com abertura por atividade, AT01 a AT07, critérios, gabarito, tutorial do docente; 11 '
     'fluxogramas .drawio e 6 pseudocódigos .txt. Status: Aguardando validação',
     'Etapa 5 do briefing, após a aprovação da Aula 1. Recorte definido pelo docente em 18/12/2026: duas contas '
     '(peças boas e percentual de refugo) e pseudocódigo no Bloco de Notas', 'Equipe (Claude)', 'v1.2'],
    ['ALT-0018', date(2026, 12, 18), 'Guia do draw.io (Ferramentas)', 'Nova seção 11: símbolos do fluxograma e copiar '
     'da legenda, com 3 telas reais. Seções 1 a 10, usadas na Aula 1 aprovada, sem alteração',
     'Necessária para a Aula 2', 'Equipe (Claude)', 'v1.2'],
    ['ALT-0019', date(2026, 12, 18), 'Aula 2 de LOG (LOG-A002) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 18/12/2026, sem ajustes ("Aprovo a v0.1")', 'Docente responsável', 'v1.3'],
    ['ALT-0020', date(2026, 12, 18), 'Aula 3 de LOG (LOG-A003) v0.1', 'Produção da aula completa: plano, material '
     'teórico, 37 slides com abertura por atividade, AT01 a AT07, critérios, gabarito, tutorial do docente com as telas '
     'do Visual Studio; 9 projetos C# (.NET 10) compilados e testados. Status: Aguardando validação',
     'Etapa 5 do briefing, após a aprovação da Aula 2. Recorte definido pelo docente em 18/12/2026: Visual Studio '
     'primeiro (terminal demonstrado e repetido na AT06) e o programa só mostra mensagens', 'Equipe (Claude)', 'v1.4'],
    ['ALT-0021', date(2026, 12, 18), 'Guia do Visual Studio (Ferramentas)', 'Novo guia, 12 seções, com 11 telas reais '
     'do Visual Studio 2026 e do Terminal capturadas em 18/12/2026 (edição Enterprise; a escola usa a Community)',
     'Necessário para a Aula 3; captura das telas autorizada pelo docente em 18/12/2026', 'Equipe (Claude)', 'v1.4'],
    ['ALT-0022', date(2026, 12, 18), 'Aula 3 de LOG (LOG-A003) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 18/12/2026, sem ajustes ("Aprovo a v0.1")', 'Docente responsável', 'v1.5'],
    ['ALT-0023', date(2026, 12, 22), 'Aula 4 de LOG (LOG-A004) v0.1', 'Produção da aula completa: plano, material '
     'teórico, 42 slides com abertura por atividade, AT01 a AT07 (AT05 = prova prática da SA1), autoavaliação, '
     'critérios e instrumentos da SA1, recuperação, gabarito, tutorial do docente com as telas do Visual Studio; 9 '
     'projetos C# (.NET 10) compilados e testados. Status: Aguardando validação',
     'Etapa 5 do briefing, após a aprovação da Aula 3. Recorte definido pelo docente em 18/12/2026: ensino com '
     'exemplo e depois prova; leitura pelo teclado; CR01 e CR02 avaliados nos trabalhos das Aulas 2 e 3',
     'Equipe (Claude)', 'v1.6'],
    ['ALT-0024', date(2026, 12, 22), 'Aula 4 de LOG (LOG-A004) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões da prova '
     'propostas na seção G do plano de aula', 'Docente responsável', 'v1.7'],
    ['ALT-0025', date(2026, 12, 22), 'Aula 5 de LOG (LOG-A005) v0.1', 'Produção da aula completa: plano, material '
     'teórico, 43 slides com abertura por atividade, AT01 a AT07 (AT05 = desafio da SA2 no papel), critérios e '
     'instrumentos (lista R1 a R6 do repositório), gabarito, tutorial do docente com as telas reais do Terminal; 3 '
     'projetos com repositórios Git prontos e 6 roteiros testados com o Git 2.51.2 e o .NET 10. Status: Aguardando '
     'validação',
     'Etapa 5 do briefing, após a aprovação da Aula 4. Recorte definido pelo docente em 22/12/2026: Terminal primeiro; '
     'treino e depois a SA1; apresentação da SA2 com a tabela das faixas no papel', 'Equipe (Claude)', 'v1.8'],
    ['ALT-0026', date(2026, 12, 22), 'Guia do Git (Ferramentas)', 'Novo guia, 16 seções, com 12 telas reais do '
     'Terminal (Git 2.51.2) e 2 do Visual Studio 2026 capturadas em 22/12/2026 (edição Enterprise; a escola usa a '
     'Community)', 'Necessário para a Aula 5 (conhecimentos 6.2.1 a 6.2.6, PC p. 30)', 'Equipe (Claude)', 'v1.8'],
    ['ALT-0027', date(2026, 12, 22), 'Aula 5 de LOG (LOG-A005) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula', 'Docente responsável', 'v1.9'],
    ['ALT-0028', date(2026, 12, 22), 'Repositório Git local do planejamento',
     'Repositório Git local, sem servidor remoto: um commit por aula aprovada, etiquetas entrega-1, plano-LOG e '
     'LOG-A001 a LOG-A005, e um ramo por aula em produção (aula-006). O que fica fora está no .gitignore e no LEIA-ME '
     'da raiz', 'Pedido do docente em 22/12/2026, para seguir a sequência das aulas pelo Git', 'Equipe (Claude)',
     'v2.0'],
    ['ALT-0029', date(2026, 12, 22), '_fontes/telas_a005.py (captura das telas da Aula 5)',
     'A identificação usada para mascarar as telas passou a vir de variáveis de ambiente; o nome do computador saiu '
     'do script e do histórico do repositório', 'Privacidade. As telas e os arquivos da Aula 5 aprovada não mudaram',
     'Equipe (Claude)', 'v2.0'],
    ['ALT-0030', date(2026, 12, 22), 'Aula 6 de LOG (LOG-A006) v0.1',
     'Produção da aula completa: plano, material teórico, 54 slides, caderno AT01 a AT07 com os cartões da AT01, '
     'critérios e instrumentos, gabarito, guia do docente, 5 projetos e o ponto de partida da SA2 (15 programas '
     'testados com o .NET 10 em 22/12/2026). Status de produção: Aguardando validação',
     'Etapa 5 do briefing, após a aprovação da Aula 5. Recorte definido pelo docente em 22/12/2026: só CRÍTICO ou não; '
     'cartões V/F por equipe; a recusa de leituras inválidas fica para a Aula 7', 'Equipe (Claude)', 'v2.0'],
    ['ALT-0031', date(2026, 12, 22), 'Guias do draw.io, do Visual Studio e do Git (Ferramentas)',
     'Seções novas, sem mudar as existentes: draw.io 12 (o losango e as saídas Sim e Não), Visual Studio 13 (o '
     'projeto de inicialização) e Git 17 (um projeto novo na mesma solução), com telas reais de 22/12/2026; PDFs '
     'regenerados. As telas novas do draw.io mostram mudanças da interface (seção Recentes, botão Mais formas); as '
     'telas usadas nas Aulas 1 e 2 não foram trocadas',
     'Necessário para a Aula 6 (conhecimentos 1.3 e 3.4.2, PC p. 29; código da SA2 no repositório da SA1). Os guias '
     'também servem a aulas aprovadas: só houve acréscimos', 'Equipe (Claude)', 'v2.0'],
    ['ALT-0032', date(2026, 12, 22), 'Referência do tutorial de fluxograma do draw.io',
     'O endereço citado nas Aulas 1 e 2 agora redireciona para https://www.drawio.com/docs/getting-started/'
     'basic-flowchart/ (conferido em 22/12/2026). A Aula 6 cita o endereço novo; as Aulas 1 e 2 aprovadas não foram '
     'alteradas', 'Referência conferida na produção da Aula 6; o endereço antigo continua funcionando',
     'Equipe (Claude)', 'v2.0'],
    ['ALT-0033', date(2026, 12, 22), '_fontes/gerar_pdfs_aula.py',
     'O conversor tira a barra invertida do | escapado nas tabelas (ex.: o operador ||) e imprime os cartões da '
     'AT01 da Aula 6 em página quase inteira', 'Os .md das Aulas 1 a 5 e dos guias não têm | escapado: os PDFs deles '
     'não mudam', 'Equipe (Claude)', 'v2.0'],
    ['ALT-0034', date(2026, 12, 22), 'Aula 6 de LOG (LOG-A006) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-006 foi juntado ao main, com a tag LOG-A006', 'Docente responsável',
     'v2.1'],
    ['ALT-0035', date(2026, 12, 22), 'Aula 7 de LOG (LOG-A007) v0.1',
     'Produção da aula completa: plano, material teórico, 50 slides, caderno AT01 a AT07, critérios e instrumentos, '
     'gabarito, guia do docente e 5 projetos (25 programas testados com o .NET 10 em 22/12/2026; 1 não compila de '
     'propósito). Status de produção: Aguardando validação',
     'Etapa 5 do briefing, após a aprovação da Aula 6. Recorte definido pelo docente em 22/12/2026: faixa fictícia do '
     'sensor para a recusa; depurador treinado com um jogo e depois na P-07; teste de mesa no papel, com tabela pronta',
     'Equipe (Claude)', 'v2.2'],
    ['ALT-0036', date(2026, 12, 22), 'Guias do draw.io, do Visual Studio e do Git (Ferramentas)',
     'Seções novas, sem mudar as existentes: draw.io 13 (losangos em cascata), Visual Studio 14 (o depurador) e Git 18 '
     '(os commits da Aula 7), com telas reais de 22/12/2026; PDFs regenerados',
     'Necessário para a Aula 7 (conhecimentos 3.4.3, PC p. 29, e 4.3, PC p. 30). Os guias também servem a aulas '
     'aprovadas: só houve acréscimos', 'Equipe (Claude)', 'v2.2'],
    ['ALT-0037', date(2026, 12, 22), 'Repositório do planejamento no GitHub',
     'Cópia do repositório Git no GitHub, em repositório privado (fabio-sudo/tecnico-ds-2027), com o main, os ramos das '
     'aulas e as tags. LEIA-ME da raiz com as instruções para baixar e enviar. Os PDFs oficiais do SENAI continuam fora; '
     'o texto extraído deles (_fontes/extracao) está no repositório',
     'Autorização do docente em 22/12/2026 ("Pode criar e enviar"), para pegar os arquivos das aulas em qualquer '
     'computador', 'Equipe (Claude)', 'v2.2'],
    ['ALT-0038', date(2026, 12, 22), 'Aula 7 de LOG (LOG-A007) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-007 foi juntado ao main, com a tag LOG-A007, e enviado ao GitHub',
     'Docente responsável', 'v2.3'],
    ['ALT-0039', date(2026, 12, 22), 'Aula 8 de LOG (LOG-A008) v0.1',
     'Aula completa para validação: plano, material teórico, 44 slides, atividades AT01 a AT07 com a prova prática da SA2, '
     'código testado, critérios com a bateria de 12 casos, conferidor opcional, recuperação, autoavaliação, gabarito e '
     'guia do docente. Página inicial do repositório (README.md) criada',
     'Formato autorizado pelo docente em 22/12/2026 ("Pode começar"): devolutiva e revisão com jogo, prova individual com '
     'bateria de casos, conversa rápida com cada aluno, aproveitamento do que foi feito na Aula 7, autoavaliação e '
     'recuperação', 'Equipe (Claude)', 'v2.4'],
    ['ALT-0040', date(2026, 12, 22), 'Aula 8 de LOG (LOG-A008) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-008 foi juntado ao main, com a tag LOG-A008, e enviado ao GitHub',
     'Docente responsável', 'v2.5'],
    ['ALT-0041', date(2026, 12, 22), 'Aula 9 de LOG (LOG-A009) v0.1',
     'Aula completa para validação, que abre a SA3: plano, material teórico, 49 slides, atividades AT01 a AT07, código '
     'testado, critérios formativos (M1 a M6), folha da devolutiva da SA2, gabarito e guia do docente. Seções novas nos '
     'guias das ferramentas: draw.io (14), Visual Studio (15) e Git (19), só com acréscimos',
     'Formato autorizado pelo docente em 22/12/2026 ("Pode começar"): devolutiva da SA2, um comando novo só (while), papel '
     'e fluxograma antes do código, o programa que nunca para provocado de propósito, planejamento em grupo com papel e '
     'post-it e programa individual; for, contadores e totais ficam para a Aula 10', 'Equipe (Claude)', 'v2.6'],
    ['ALT-0042', date(2026, 12, 22), 'Aula 9 de LOG (LOG-A009) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 22/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-009 foi juntado ao main, com a tag LOG-A009, e enviado ao GitHub',
     'Docente responsável', 'v2.7'],
    ['ALT-0043', date(2026, 12, 23), 'Repositório e trilha do docente no GitHub',
     'Página inicial, página de LOG e uma página para cada aula (preparar, entregar aos alunos, dar a aula, registrar), '
     'geradas do material aprovado por gerar_trilha.py. Os LEIA-ME das pastas passam a se chamar README, que o GitHub abre '
     'sozinho; as instruções de uso ficam em COMO_USAR.md. Os materiais anteriores ao briefing vão para _arquivo. Os três '
     'repositórios prontos da Aula 5 entram também em ZIP. O conteúdo das aulas aprovadas não mudou. O README do '
     'planejamento passa a mostrar a Entrega 1 como aprovada (dizia "Aguardando validação")',
     'Pedido do docente: "tem que ser algo profissional toda nossa trilha git hub de forma que o docente consiga seguir e '
     'fique repositorio profissional"', 'Equipe (Claude)', 'v2.8'],
    ['ALT-0044', date(2026, 12, 23), 'Verificação de LOG com o Plano de Curso',
     'Relatório em 08_Validacao_Pedagogica: nada da ementa foi pulado nas Aulas 1 a 9 (38 de 53 conhecimentos com aula '
     'pronta; os outros 15 têm aula marcada). Dois ajustes propostos: adequações de acessibilidade e Educação para o Trabalho '
     '(PC p. 28), que não estão registradas nos planos de aula. As aulas aprovadas não foram alteradas',
     'Pedido do docente: "verificasse se a forma que estamos fazendo atende o plano de curso se não pulamos nada"',
     'Equipe (Claude)', 'v2.9'],
    ['ALT-0045', date(2026, 12, 23), 'Aula 10 de LOG (LOG-A010) v0.1',
     'Aula completa para validação, que entrega a Etapa 1 da SA3: plano, material teórico, 51 slides, atividades AT01 a '
     'AT07, código testado, critérios formativos (P1 a P6), folha do portfólio da SA3, gabarito e guia do docente. Seção '
     'nova no Guia do Git (20), só com acréscimo. O plano de aula passa a ter os campos Educação para o Trabalho e '
     'Adequações (PC p. 28)',
     'Formato autorizado pelo docente ("Pode começar" e "Continue a Aula 10"): o for nasce do while, contador e acumulador '
     'num jogo com cartões, treino com esporte e videogame e Etapa 1 individual, no portfólio; vetores ficam para a Aula '
     '11', 'Equipe (Claude)', 'v2.10'],
    ['ALT-0046', date(2026, 12, 23), 'Aula 10 de LOG (LOG-A010) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 23/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-010 foi juntado ao main, com a tag LOG-A010, e enviado ao GitHub',
     'Docente responsável', 'v2.11'],
    ['ALT-0047', date(2026, 12, 23), 'Aula 11 de LOG (LOG-A011) v0.1',
     'Aula completa para validação, preparação da Etapa 2 da SA3: plano, material teórico, 50 slides, atividades AT01 a '
     'AT07, cartões do jogo, código testado, critérios formativos (V1 a V6), gabarito e guia do docente. Seção nova no Guia '
     'do Visual Studio (16), só com acréscimo. As "funções de estatística com vetores" do plano são feitas direto no '
     'programa e viram métodos na Aula 14',
     'Formato autorizado pelo docente ("Pode começar"): o vetor como fileira de armários, o vetor humano com cartões, treino '
     'com esporte e videogame, o erro de propósito e as leituras da prensa P-07 no Monitor de Turno; métodos ficam para a '
     'Aula 14', 'Equipe (Claude)', 'v2.12'],
    ['ALT-0048', date(2026, 12, 23), 'Aula 11 de LOG (LOG-A011) v0.1', 'Status de produção: Aprovado',
     'Aprovação do docente responsável em 23/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na '
     'seção G do plano de aula. O ramo aula-011 foi juntado ao main, com a tag LOG-A011, e enviado ao GitHub',
     'Docente responsável', 'v2.13'],
    ['ALT-0049', date(2026, 12, 23), 'Aula 12 de LOG (LOG-A012) v0.1',
     'Aula completa para validação, com a entrega da Etapa 2 da SA3: plano, material teórico, 50 slides, atividades AT01 a '
     'AT07, folha da batalha naval, código testado, critérios formativos (V1 a V6), gabarito e guia do docente. Seção nova '
     'no Guia do Visual Studio (17), só com acréscimo. O critério LOG-SA3-CR02 é conferido no portfólio, com devolutiva na '
     'Aula 13',
     'Produção em sequência autorizada pelo docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação"), no '
     'mesmo formato das aulas aprovadas. A aula ainda não foi vista pelo docente e por isso não está como Aprovada',
     'Equipe (Claude)', 'v2.14'],
    ['ALT-0050', date(2026, 12, 24), 'Aula 13 de LOG (LOG-A013) v0.1',
     'Aula completa para validação, início da Etapa 3 da SA3: plano, material teórico, 58 slides, atividades AT01 a AT07, '
     'cartelas do bingo do CSV, código testado com os arquivos do coletor, critérios formativos (V1 a V6), gabarito e guia do '
     'docente. Seções novas no Guia do Visual Studio (18 e 19), só com acréscimo. A linha com defeito, o relatório e os '
     'métodos ficam para a Aula 14, com o critério LOG-SA3-CR03',
     'Produção em sequência autorizada pelo docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação"), no '
     'mesmo formato das aulas aprovadas. A aula ainda não foi vista pelo docente e por isso não está como Aprovada',
     'Equipe (Claude)', 'v2.15'],
    ['ALT-0051', date(2026, 12, 24), 'Aula 14 de LOG (LOG-A014) v0.1',
     'Aula completa para validação, entrega da Etapa 3 da SA3: plano, material teórico, 54 slides, atividades AT01 a AT07, '
     'cartas da caixa misteriosa, código testado (relatório gravado, linha com defeito e métodos), critérios formativos (V1 a '
     'V6), gabarito e guia do docente. Seções novas no Guia do Visual Studio (20 e 21), só com acréscimo e sem telas '
     'capturadas (PEN-05). O critério LOG-SA3-CR03 é conferido nesta aula; o LOG-SA3-CR04 fica para a Aula 16',
     'Produção em sequência autorizada pelo docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação"), no '
     'mesmo formato das aulas aprovadas. A aula ainda não foi vista pelo docente e por isso não está como Aprovada',
     'Equipe (Claude)', 'v2.16'],
    ['ALT-0052', date(2026, 12, 24), 'Aula 15 de LOG (LOG-A015) v0.1',
     'Aula completa para validação, primeira parte da Etapa 4 da SA3: plano, material teórico, 56 slides, atividades AT01 a '
     'AT07, cartas da caça ao README, código testado (leituras que não param com letras), dois README de exemplo, critérios '
     'formativos (V1 a V6), gabarito e guia do docente. Seções novas no Guia do Git (21 a 28) e no Guia do Visual Studio (22), '
     'só com acréscimo. O critério LOG-SA3-CR05 tem a primeira conferência nesta aula e o registro na Aula 16. Contas dos '
     'alunos no GitHub: PEN-10; telas não capturadas: PEN-05',
     'Produção em sequência autorizada pelo docente em 23/12/2026. Os envios foram testados num repositório privado de teste, '
     'autorizado pelo docente em 24/12/2026. A aula ainda não foi vista pelo docente e por isso não está como Aprovada',
     'Equipe (Claude)', 'v2.17'],
    ['ALT-0053', date(2026, 12, 24), 'Aulas 12, 13, 14 e 15 de LOG (LOG-A012 a LOG-A015) v0.1',
     'Status de produção: Aprovado, nas quatro aulas. A verificação com o Plano de Curso foi atualizada: Cidadania e Ética, que '
     'não aparecia, está nas Aulas 13, 14 e 15',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo as quatro"), com as decisões propostas na seção G de '
     'cada plano de aula. Os ramos aula-012 a aula-015 foram juntados ao main, com as tags LOG-A012 a LOG-A015, e enviados ao '
     'repositório privado no GitHub', 'Docente responsável', 'v2.18'],
    ['ALT-0054', date(2026, 12, 24), 'Aula 16 de LOG (LOG-A016) v0.1',
     'Aula completa para validação, entrega e apresentação da SA3 (fim da Etapa 4), com a avaliação somativa: plano, material '
     'teórico, 45 slides, atividades AT01 a AT07, cartas da rubrica, quatro turnos para as bancas, prova prática com dois '
     'turnos, critérios com as rubricas do CR04 e do CR06, conferidor opcional, autoavaliação, recuperação paralela (estufa de '
     'pintura), gabarito e guia do docente. Seção nova no Guia do Visual Studio (23), só com acréscimo. Conferência no '
     'laboratório: PEN-05; menção e data da recuperação: PEN-04',
     'Produção em sequência autorizada pelo docente em 23/12/2026. A aula ainda não foi vista pelo docente e por isso não está '
     'como Aprovada', 'Equipe (Claude)', 'v2.19'],
    ['ALT-0055', date(2026, 12, 24), 'Aula 16 de LOG (LOG-A016) v0.1',
     'Status de produção: Aprovado. Com ela, as aulas da SA3 (9 a 16) estão todas aprovadas. A verificação com o Plano de Curso foi '
     'atualizada. Depois da aprovação, foi corrigida só uma citação: os conhecimentos 3.6 a 3.8 estão na p. 30 do Plano de Curso, e '
     'não na p. 29 (plano, caderno e referências)',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo aula-016 foi juntado ao main, com a tag LOG-A016, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.20'],
    ['ALT-0056', date(2026, 12, 24), 'Aula 17 de LOG (LOG-A017) v0.1',
     'Aula completa para validação, primeira da SA4 (estudo de caso "A semana perdida"): plano, material teórico, 53 slides, '
     'atividades AT01 a AT07, cartas de pistas e de cenário, texto do caso, Quadro de análise, links da pesquisa, duas versões '
     'do Painel de Alertas, critérios, gabarito, ficha de reserva, preparador da demonstração e guia do docente. Seção nova no '
     'Guia do Git (29, git diff --no-index), usado também pelas aulas já aprovadas: só acréscimo, nenhuma seção anterior mudou. '
     'Acesso aos sites no laboratório: PEN-05; recuperação da SA3: PEN-04',
     'Produção em sequência autorizada pelo docente em 23/12/2026. A aula ainda não foi vista pelo docente e por isso não está '
     'como Aprovada', 'Equipe (Claude)', 'v2.21'],
    ['ALT-0057', date(2026, 12, 24), 'Aula 17 de LOG (LOG-A017) v0.1',
     'Status de produção: Aprovado. É a primeira aula aprovada da SA4. A seção 29 do Guia do Git foi aprovada junto. A verificação '
     'com o Plano de Curso foi atualizada',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo aula-017 foi juntado ao main, com a tag LOG-A017, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.22'],
    ['ALT-0058', date(2026, 12, 24), 'Aula 18 de LOG (LOG-A018) v0.1',
     'Aula completa para validação, segunda da SA4 (branches e pull requests com revisão de código): plano, material teórico, 48 '
     'slides, atividades AT01 a AT07, cartas, Lista do Revisor, Folha do Pull Request, programas, critérios, gabarito, '
     'demonstração da cantina do time, melhoria extra para grupos de quatro e guia do docente. Onze seções novas no Guia do Git '
     '(30 a 40), usado também pelas aulas já aprovadas: só acréscimo de texto, nenhuma seção anterior mudou. No PDF desse guia, '
     'as telas altas que saíam esticadas voltaram à proporção certa. Não testados: aprovar com uma segunda conta e aceitar o '
     'convite. Acesso ao GitHub no laboratório: PEN-05; contas dos alunos: PEN-10',
     'Produção em sequência autorizada pelo docente em 23/12/2026; testes no repositório privado de teste autorizados em '
     '24/12/2026. A aula ainda não foi vista pelo docente e por isso não está como Aprovada', 'Equipe (Claude)', 'v2.23'],
    ['ALT-0059', date(2026, 12, 24), 'Aula 18 de LOG (LOG-A018) v0.1',
     'Status de produção: Aprovado. As seções 30 a 40 do Guia do Git foram aprovadas junto. A verificação com o Plano de Curso foi '
     'atualizada',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo aula-018 foi juntado ao main, com a tag LOG-A018, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.24'],
    ['ALT-0060', date(2026, 12, 24), 'Aula 19 de LOG (LOG-A019) v0.1',
     'Aula completa para validação, terceira da SA4 (conflitos: provocar, entender e resolver): plano, material teórico, 50 slides, '
     'atividades AT01 a AT07, cartas, Lista da Mesclagem, programas, critérios, gabarito, demonstração da cantina em conflito, '
     'ponto de partida para o trio que precisar, quarto pedido para grupos de quatro e guia do docente. Seis seções novas no Guia '
     'do Git (41 a 46), usado também pelas aulas já aprovadas: só acréscimo de texto, nenhuma seção anterior mudou. Não testados: '
     'aprovar com uma segunda conta e resolver só pelo Editor de Mesclagem do Visual Studio. Acesso ao GitHub no laboratório: '
     'PEN-05; contas dos alunos: PEN-10',
     'Produção em sequência autorizada pelo docente em 23/12/2026; testes no repositório privado de teste autorizados em '
     '24/12/2026. A aula ainda não foi vista pelo docente e por isso não está como Aprovada', 'Equipe (Claude)', 'v2.25'],
    ['ALT-0061', date(2026, 12, 24), 'Aula 19 de LOG (LOG-A019) v0.1',
     'Status de produção: Aprovado. As seções 41 a 46 do Guia do Git foram aprovadas junto. A verificação com o Plano de Curso foi '
     'atualizada',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo aula-019 foi juntado ao main, com a tag LOG-A019, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.26'],
    ['ALT-0062', date(2026, 12, 24), 'Aula 20 de LOG (LOG-A020) v0.1',
     'Aula completa para validação, quarta da SA4 e última da UC (parecer técnico, recuperação e fechamento): plano, material '
     'teórico, 48 slides, atividades AT01 a AT07, folhas para imprimir, autoavaliação da UC, programas, critérios, regras do '
     'plantão de recuperação das quatro SAs, recuperação da SA4, gabarito com um parecer de exemplo e guia do docente. Não '
     'testados: o caminho no site do GitHub nesta aula (é o mesmo testado nas Aulas 18 e 19) e aprovar com uma segunda conta. '
     'Acesso ao GitHub no laboratório: PEN-05; conversão em menção ou nota: PEN-04',
     'Produção em sequência autorizada pelo docente em 23/12/2026. A aula ainda não foi vista pelo docente e por isso não está '
     'como Aprovada', 'Equipe (Claude)', 'v2.27'],
    ['ALT-0063', date(2026, 12, 24), 'Aula 20 de LOG (LOG-A020) v0.1',
     'Status de produção: Aprovado. Com ela, as 20 aulas de Lógica de Programação (75 h) estão aprovadas. A verificação com o '
     'Plano de Curso foi atualizada',
     'Aprovação do docente responsável em 24/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo aula-020 foi juntado ao main, com a tag LOG-A020, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.28'],
    ['ALT-0064', date(2026, 12, 24), 'Consolidação de LOG (Etapa 6 do briefing) v0.1',
     'Auditoria da unidade inteira, para validação: 75 h, 18 capacidades, 53 conhecimentos, 23 critérios, 171 projetos em C#, '
     '953 slides, citações e endereços. Cinco ajustes propostos em material já aprovado, nenhum aplicado, e a lista de testes do '
     'laboratório. O painel do Power BI não foi aberto de novo: só a base foi atualizada',
     'Etapa 6 do briefing: consolidação ao finalizar cada unidade curricular. O relatório ainda não foi visto pelo docente',
     'Equipe (Claude)', 'v2.29'],
    ['ALT-0065', date(2026, 12, 24), 'Cinco ajustes em aulas aprovadas de LOG',
     '(1) Recuperação de estudos: MSEP p. 157, e não p. 157-158, nas 20 aulas, no plano de ensino, na SA1, na SA3, na análise da '
     'MSEP e nas anotações dos slides das Aulas 3, 8, 9 e 16. (2) Critérios da Aula 16, seção 8: o trecho do plano de estudos é da '
     'LOG-SA3. (3) Aula 5, slide 27: letra maior e comando em preto. (4) Aula 15: Material_Teorico.pdf gerado de novo, sem imagem '
     'esticada. (5) Folha complementar das Aulas 1 a 9, com adequações e Educação para o Trabalho (PC p. 28). Na verificação com o '
     'Plano de Curso, corrigida a descrição da dinâmica da Aula 1, que é escrita, e não ditada. Atividades, tempos e critérios não '
     'mudaram',
     'Autorizado pelo docente responsável em 24/12/2026 ("Pode fazer e enviar"). O texto da folha complementar ainda aguarda a '
     'validação dele', 'Equipe (Claude)', 'v2.30'],
    ['ALT-0066', date(2026, 12, 24), 'Plano de ensino de Programação Back-End v0.1',
     'Proposta com 6 situações de aprendizagem, 52 aulas (195 h) e 6 atividades não presenciais (30 h), distribuídas como no '
     'quadro do Plano (PC p. 23). As 18 capacidades e os 98 conhecimentos têm aula, e cada capacidade tem critério. Documentos: '
     'plano em md, PDF e xlsx, SAs com os 18 campos, referências e página da unidade. O cronograma, a matriz e as tabelas de '
     'aulas do painel não mudaram: recebem os dados depois da aprovação',
     'Continuidade autorizada pelo docente responsável ("Pode começar"). Status: aguardando validação', 'Equipe (Claude)', 'v2.31'],
    ['ALT-0067', date(2026, 12, 24), 'Plano de ensino de Programação Back-End v0.1: aprovação',
     'Plano e 6 situações de aprendizagem aprovados sem ajustes. Os temas, as situações de aprendizagem, os critérios e as '
     'atividades previstas das 52 aulas, mais as 6 atividades não presenciais, entraram no cronograma mestre, na matriz (aba '
     'Rastreabilidade_BE) e na base do painel. Swagger UI, Insomnia e SignalR entraram na sequência tecnológica. As datas simuladas, '
     'as cargas horárias e os dados de LOG não mudaram. Painel conferido em uma cópia no Power BI Desktop: atualizou sem erro',
     'Aprovação do docente responsável em 24/12/2026 ("Aprovo a v0.1"). Ciência das coordenações pendente (PEN-13)',
     'Docente responsável', 'v2.32'],
    ['ALT-0068', date(2026, 12, 25), 'Aula 1 de Programação Back-End v0.1: material completo para validação',
     'Primeira aula da unidade: classes e objetos, da planilha com a coluna trocada à ficha da máquina. Plano de aula, material '
     'teórico, 50 slides, 7 atividades, cartas da dinâmica, planilha da oficina, 10 projetos para o aluno, critérios, gabarito e Guia '
     'do Docente. 54 programas testados com o .NET 10. A trilha do repositório passou a ter a página das aulas de Back-End. Nenhuma '
     'aula de Lógica mudou',
     'Aprovação do plano de ensino em 24/12/2026 ("Aprovo a v0.1"), com o início da Aula 1. Status: aguardando validação',
     'Equipe (Claude)', 'v2.33'],
    ['ALT-0069', date(2026, 12, 25), 'Aula 1 de Programação Back-End (BE-A001) v0.1',
     'Status de produção: Aprovado. Primeira das 52 aulas da unidade',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-001 foi juntado ao main, com a tag BE-A001, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.34'],
    ['ALT-0070', date(2026, 12, 25), 'Aula 2 de Programação Back-End (BE-A002) v0.1',
     'Pacote completo da Aula 2 (Métodos e construtor: o objeto que sabe fazer): plano, material teórico, 7 atividades, 50 slides, '
     'programas, gabarito, critérios e guia do docente. Status de produção: Aguardando validação',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 1 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.35'],
    ['ALT-0071', date(2026, 12, 25), 'Aula 2 de Programação Back-End (BE-A002) v0.1',
     'Status de produção: Aprovado. Segunda das 52 aulas da unidade',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-002 foi juntado ao main, com a tag BE-A002, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.36'],
    ['ALT-0072', date(2026, 12, 25), 'Aula 3 de Programação Back-End (BE-A003) v0.1',
     'Pacote completo da Aula 3 (Encapsulamento: o dado protegido): plano, material teórico, 7 atividades, roteiro da atividade não '
     'presencial BE-NP1a, 50 slides, programas, gabarito, critérios e guia do docente. Status de produção: Aguardando validação. '
     'No gerador de PDF dos textos, os códigos longos passam a diminuir a letra em vez de quebrar a linha; os PDFs já aprovados não '
     'foram refeitos',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 2 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.37'],
    ['ALT-0073', date(2026, 12, 25), 'Aula 3 de Programação Back-End (BE-A003) v0.1',
     'Status de produção: Aprovado. Terceira das 52 aulas da unidade',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-003 foi juntado ao main, com a tag BE-A003, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.38'],
    ['ALT-0074', date(2026, 12, 25), 'Aula 4 de Programação Back-End (BE-A004) v0.1',
     'Pacote completo da Aula 4 (Enumerações e organização em pacotes: a ordem de serviço): plano, material teórico, 7 atividades, '
     '52 slides, programas, gabarito, critérios e guia do docente. Status de produção: Aguardando validação. A base comum dos '
     'programas de Back-End passa a aceitar projetos com vários arquivos; os projetos já aprovados não foram refeitos',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 3 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.39'],
    ['ALT-0075', date(2026, 12, 25), 'Aula 4 de Programação Back-End (BE-A004) v0.1',
     'Status de produção: Aprovado. Quarta das 52 aulas da unidade',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-004 foi juntado ao main, com a tag BE-A004, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.40'],
    ['ALT-0076', date(2026, 12, 25), 'Aula 5 de Programação Back-End (BE-A005) v0.1',
     'Pacote completo da Aula 5 (Diagrama de classes no draw.io: o mapa do cadastro da oficina): plano, material teórico, 7 '
     'atividades, 48 slides, arquivos do draw.io, programas, gabarito, critérios e guia do docente. Status de produção: Aguardando '
     'validação. Os guias das ferramentas já aprovados não foram alterados: os gestos novos do draw.io estão no material teórico',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 4 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.41'],
    ['ALT-0077', date(2026, 12, 25), 'Aula 5 de Programação Back-End (BE-A005) v0.1',
     'Status de produção: Aprovado. Quinta das 52 aulas da unidade',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-005 foi juntado ao main, com a tag BE-A005, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.42'],
    ['ALT-0078', date(2026, 12, 25), 'Aula 6 de Programação Back-End (BE-A006) v0.1',
     'Pacote completo da Aula 6 (Entrega da SA1: cadastro da oficina): plano, material teórico, 7 atividades com a prova prática em '
     'dois cartões, autoavaliação, 44 slides, programas, gabarito, critérios com as duas rubricas, conferidor opcional, recuperação e '
     'guia do docente. Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 5 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.43'],
    ['ALT-0079', date(2026, 12, 25), 'Aula 6 de Programação Back-End (BE-A006) v0.1',
     'Status de produção: Aprovado. Sexta das 52 aulas da unidade. Fecha a produção da BE-SA1 (Aulas 1 a 6)',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-006 foi juntado ao main, com a tag BE-A006, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.44'],
    ['ALT-0080', date(2026, 12, 25), 'Aula 7 de Programação Back-End (BE-A007) v0.1',
     'Pacote completo da Aula 7 (Objetos que se juntam: composição, agregação e listas), que abre a BE-SA2: plano, material teórico, 7 '
     'atividades com a dinâmica das cartas e o desafio em dupla, 53 slides, programas, diagramas, gabarito, critérios e guia do docente. '
     'Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 6 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.45'],
    ['ALT-0081', date(2026, 12, 25), 'Aula 7 de Programação Back-End (BE-A007) v0.1',
     'Status de produção: Aprovado. Sétima das 52 aulas da unidade. Primeira da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-007 foi juntado ao main, com a tag BE-A007, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.46'],
    ['ALT-0082', date(2026, 12, 25), 'Aula 8 de Programação Back-End (BE-A008) v0.1',
     'Pacote completo da Aula 8 (Herança e classe abstrata: prensa e torno são equipamentos), segunda da BE-SA2: plano, material teórico, '
     '7 atividades com a dinâmica das placas e o desafio em dupla, 49 slides, programas, diagramas, gabarito, critérios e guia do docente. '
     'Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 7 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.47'],
    ['ALT-0083', date(2026, 12, 25), 'Aula 8 de Programação Back-End (BE-A008) v0.1',
     'Status de produção: Aprovado. Oitava das 52 aulas da unidade. Segunda da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-008 foi juntado ao main, com a tag BE-A008, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.48'],
    ['ALT-0084', date(2026, 12, 25), 'Aula 9 de Programação Back-End (BE-A009) v0.1',
     'Pacote completo da Aula 9 (Polimorfismo e interface: o mesmo pedido, respostas diferentes), terceira da BE-SA2: plano, material '
     'teórico, 7 atividades com a dinâmica das cartas e o desafio em dupla, o roteiro da atividade não presencial BE-NP1b (5 h), '
     '54 slides, programas, diagramas, gabarito, critérios e guia do docente. '
     'Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 8 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.49'],
    ['ALT-0085', date(2026, 12, 25), 'Aula 9 de Programação Back-End (BE-A009) v0.1',
     'Status de produção: Aprovado. Nona das 52 aulas da unidade. Terceira da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 25/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-009 foi juntado ao main, com a tag BE-A009, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.50'],
    ['ALT-0086', date(2026, 12, 25), 'Aula 10 de Programação Back-End (BE-A010) v0.1',
     'Pacote completo da Aula 10 (Perguntas para a lista: consultas, tipo anônimo e classe aninhada), quarta da BE-SA2: plano, material '
     'teórico, 7 atividades com o jogo das cartas e o desafio em dupla com os cartões do supervisor, 52 slides, programas, gabarito, '
     'critérios e guia do docente. Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 9 ("Aprovo a v0.1", 25/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.51'],
    ['ALT-0087', date(2026, 12, 26), 'Aula 10 de Programação Back-End (BE-A010) v0.1',
     'Status de produção: Aprovado. Décima das 52 aulas da unidade. Quarta da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 26/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-010 foi juntado ao main, com a tag BE-A010, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.52'],
    ['ALT-0088', date(2026, 12, 26), 'Correção de texto na Aula 9 de Programação Back-End, já aprovada',
     'O texto oficial da BE-CT03 é "Aplicar técnicas de código limpo (clean code)" (PC p. 48). Estava "Utilizar" no plano de aula, no '
     'caderno de atividades (3 vezes) e no roteiro da BE-NP1b. Os dois PDFs foram gerados de novo. Atividades, tempos e critérios não '
     'mudaram',
     'Erro encontrado ao produzir a Aula 10. Correção autorizada pelo docente responsável em 26/12/2026, junto com a aprovação da Aula 10',
     'Equipe (Claude)', 'v2.53'],
    ['ALT-0089', date(2026, 12, 26), 'Aula 11 de Programação Back-End (BE-A011) v0.1',
     'Pacote completo da Aula 11 (A oficina não esquece: salvar e carregar em JSON), quinta da BE-SA2: plano, material teórico, 7 atividades '
     'com a devolutiva da BE-NP1b, o jogo do fiscal de JSON e o desafio em dupla que guarda e recupera as ordens, 52 slides, programas, '
     'gabarito, critérios e guia do docente. Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 10 ("Aprovo a v0.1", 26/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.54'],
    ['ALT-0090', date(2026, 12, 26), 'Aula 11 de Programação Back-End (BE-A011) v0.1',
     'Status de produção: Aprovado. Décima primeira das 52 aulas da unidade. Quinta da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 26/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-011 foi juntado ao main, com a tag BE-A011, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.55'],
    ['ALT-0091', date(2026, 12, 26), 'Aula 12 de Programação Back-End (BE-A012) v0.1',
     'Pacote completo da Aula 12 (Entrega da SA2, apresentação e recuperação do semestre), sexta e última da BE-SA2: plano, material teórico, '
     '7 atividades com a prova prática em dupla do equipamento surpresa, autoavaliação e avaliação por pares, roteiro individual e recuperação '
     'da SA2 (clube do bairro), conferidor opcional, 49 slides, programas, gabarito, critérios com duas rubricas e guia do docente. Status de '
     'produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 11 ("Aprovo a v0.1", 26/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.56'],
    ['ALT-0092', date(2026, 12, 26), 'Aula 12 de Programação Back-End (BE-A012) v0.1',
     'Status de produção: Aprovado. Décima segunda das 52 aulas da unidade. Sexta e última da BE-SA2 (Aulas 7 a 12)',
     'Aprovação do docente responsável em 26/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-012 foi juntado ao main, com a tag BE-A012, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.57'],
    ['ALT-0093', date(2026, 12, 26), 'Aula 13 de Programação Back-End (BE-A013) v0.1',
     'Pacote completo da Aula 13 (O que acontece quando o navegador pede uma página), primeira da BE-SA3 e do 2º semestre: plano, material '
     'teórico, 8 atividades com a dinâmica da lanchonete e a diagnóstica do 1º semestre, 53 slides, dois servidores prontos em C#, kit e cartões '
     'para imprimir, modelo da devolutiva individual da SA2, gabarito, critérios com a primeira observação da autonomia e guia do docente. Status '
     'de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 12 ("Aprovo a v0.1", 26/12/2026). '
     'Orientação do docente em 23/12/2026 para continuar no mesmo padrão. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.58'],
    ['ALT-0094', date(2026, 12, 26), 'Aula 13 de Programação Back-End (BE-A013) v0.1',
     'Status de produção: Aprovado. Décima terceira das 52 aulas da unidade. Primeira da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 26/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-013 foi juntado ao main, com a tag BE-A013, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.59'],
    ['ALT-0095', date(2026, 12, 27), 'Aula 14 de Programação Back-End (BE-A014) v0.1',
     'Pacote completo da Aula 14 (Ver, criar, trocar e apagar: os métodos HTTP), segunda da BE-SA3: plano, material teórico, 8 atividades com a '
     'dinâmica da secretaria, 49 slides, uma API pronta em C#, o arquivo de pedidos .http, kit para imprimir, roteiro da atividade não '
     'presencial BE-NP2a (5 h), gabarito, critérios com seis pedidos de recuperação e guia do docente com o Postman passo a passo. A evidência '
     '"Coleção do Postman" é entregue como arquivo .http, sem conta; o plano de ensino aprovado não foi alterado. Status de produção: '
     'Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 13 ("Aprovo a v0.1", 26/12/2026). Escolhas do docente '
     'em 27/12/2026: instalar o Postman e guardar os pedidos num arquivo .http, sem conta. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.60'],
    ['ALT-0096', date(2026, 12, 27), 'Aula 14 de Programação Back-End (BE-A014) v0.1',
     'Status de produção: Aprovado. Décima quarta das 52 aulas da unidade. Segunda da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 27/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-014 foi juntado ao main, com a tag BE-A014, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.61'],
    ['ALT-0097', date(2026, 12, 27), 'Aula 15 de Programação Back-End (BE-A015) v0.1',
     'Pacote completo da Aula 15 (De quem é a vez? Códigos de status, cabeçalhos e tipos de mídia), terceira da BE-SA3: plano, material '
     'teórico, 8 atividades com o jogo dos códigos, 55 slides, um portal pronto em C#, kit do jogo e quadro de consulta para imprimir, '
     'gabarito, critérios com seis situações de recuperação e guia do docente com o Insomnia e o F12 passo a passo. Status de produção: '
     'Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 14 ("Aprovo a v0.1", 27/12/2026). Escolha do docente '
     'em 27/12/2026: instalar o Insomnia e usar só o modo sem conta. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.62'],
    ['ALT-0098', date(2026, 12, 27), 'Aula 15 de Programação Back-End (BE-A015) v0.1',
     'Status de produção: Aprovado. Décima quinta das 52 aulas da unidade. Terceira da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 27/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-015 foi juntado ao main, com a tag BE-A015, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.63'],
    ['ALT-0099', date(2026, 12, 27), 'Aula 16 de Programação Back-End (BE-A016) v0.1',
     'Pacote completo da Aula 16 (Que endereço é esse? REST, JSON e XML), quarta da BE-SA3: plano, material teórico, 8 atividades com o kit '
     'Monte o Pedido, 48 slides, uma API pronta em C# com duas portas, fichas em XML, gabarito, critérios com seis situações de recuperação e '
     'guia do docente com o Insomnia passo a passo. O SOAP é só comparado com o REST. Status de produção: Aguardando validação. Nenhuma aula '
     'aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 15 ("Aprovo a v0.1", 27/12/2026). A validação do '
     'docente continua pendente',
     'Equipe (Claude)', 'v2.64'],
    ['ALT-0100', date(2026, 12, 27), 'Aula 16 de Programação Back-End (BE-A016) v0.1',
     'Status de produção: Aprovado. Décima sexta das 52 aulas da unidade. Quarta da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 27/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-016 foi juntado ao main, com a tag BE-A016, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.65'],
    ['ALT-0101', date(2026, 12, 27), 'Aula 17 de Programação Back-End (BE-A017) v0.1',
     'Pacote completo da Aula 17 (O seu primeiro servidor: ASP.NET Core), quinta da BE-SA3: plano, material teórico, 8 atividades com o kit '
     'Quem Cuida Disso?, 53 slides, projetos web em C#, gabarito, critérios com a lista de verificação do ambiente (BE-SA3-CR02) e a '
     'recuperação, e guia do docente com o Visual Studio e o Terminal passo a passo. Traz também a devolutiva da pesquisa BE-NP2a. Status de '
     'produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 16 ("Aprovo a v0.1", 27/12/2026). O download do '
     'pacote Humanizer 3.0.10 foi autorizado pelo docente em 27/12/2026. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.66'],
    ['ALT-0102', date(2026, 12, 27), 'Aula 17 de Programação Back-End (BE-A017) v0.1',
     'Status de produção: Aprovado. Décima sétima das 52 aulas da unidade. Quinta da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 27/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-017 foi juntado ao main, com a tag BE-A017, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.67'],
    ['ALT-0103', date(2026, 12, 27), 'Aula 18 de Programação Back-End (BE-A018) v0.1',
     'Pacote completo da Aula 18 (Entrega da SA3: parecer sobre o framework), última da BE-SA3: plano, material teórico, 7 atividades com o '
     'parecer da chuteira, o parecer da Horizonte e o painel, 44 slides, a API da prova prática de HTTP com seis cartões e comprovante, '
     'gabarito com parecer de exemplo, critérios BE-SA3-CR01 a CR05, recuperação, autoavaliação, devolutiva individual e guia do docente. '
     'Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 17 ("Aprovo a v0.1", 27/12/2026). Em 27/12/2026 o '
     'docente confirmou a ordem: seguir no Back-End, com as aulas na sequência do plano de ensino. A validação do docente continua pendente',
     'Equipe (Claude)', 'v2.68'],
    ['ALT-0104', date(2026, 12, 28), 'Aula 18 de Programação Back-End (BE-A018) v0.1',
     'Status de produção: Aprovado. Décima oitava das 52 aulas da unidade. Fecha a produção da BE-SA3 (Aulas 13 a 18)',
     'Aprovação do docente responsável em 28/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-018 foi juntado ao main, com a tag BE-A018, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.69'],
    ['ALT-0105', date(2026, 12, 28), 'Aula 19 de Programação Back-End (BE-A019) v0.1',
     'Pacote completo da Aula 19 (Projeto da API: planejamento e primeira rota), primeira das 16 aulas da BE-SA4: plano, material teórico, '
     '7 atividades com a tabela de rotas da oficina, o quadro do projeto e a primeira API com controllers, 53 slides, códigos de partida, '
     'gabarito com quatro projetos prontos, critérios com a rubrica da autogestão, acompanhamento da SA4 (Aulas 19 a 34), plano B e guia do '
     'docente. Status de produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 18 ("Aprovo a v0.1", 28/12/2026). A validação do '
     'docente continua pendente',
     'Equipe (Claude)', 'v2.70'],
    ['ALT-0106', date(2026, 12, 28), 'Aula 19 de Programação Back-End (BE-A019) v0.1',
     'Status de produção: Aprovado. Décima nona das 52 aulas da unidade. Abre a produção da BE-SA4 (Aulas 19 a 34)',
     'Aprovação do docente responsável em 28/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-019 foi juntado ao main, com a tag BE-A019, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.71'],
    ['ALT-0107', date(2026, 12, 28), 'Aula 20 de Programação Back-End (BE-A020) v0.1',
     'Pacote completo da Aula 20 (GET: listar e buscar ordens), segunda das 16 aulas da BE-SA4: plano, material teórico, 7 atividades com o '
     'álbum de figurinhas, o quebra-cabeça do método, os jogadores do campeonato e as ordens da oficina, 50 slides, códigos de partida, '
     'gabarito com quatro projetos prontos, critérios com a lista da segunda peça do portfólio, plano B e guia do docente. Status de '
     'produção: Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 19 ("Aprovo a v0.1", 28/12/2026). A validação do '
     'docente continua pendente',
     'Equipe (Claude)', 'v2.72'],
    ['ALT-0108', date(2026, 12, 28), 'Aula 20 de Programação Back-End (BE-A020) v0.1',
     'Status de produção: Aprovado. Vigésima das 52 aulas da unidade e segunda da BE-SA4 (Aulas 19 a 34)',
     'Aprovação do docente responsável em 28/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-020 foi juntado ao main, com a tag BE-A020, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.73'],
    ['ALT-0109', date(2026, 12, 28), 'Aula 21 de Programação Back-End (BE-A021) v0.1',
     'Pacote completo da Aula 21 (POST: abrir uma ordem com dados validados), terceira das 16 aulas da BE-SA4: plano, material teórico, 7 '
     'atividades com a tela do personagem, o balcão de inscrições, o campeonato e a oficina, 46 slides, códigos de partida, gabarito com '
     'quatro projetos prontos, critérios com a lista da terceira peça do portfólio, plano B e guia do docente. Status de produção: '
     'Aguardando validação. Nenhuma aula aprovada foi alterada',
     'Próxima aula na ordem do plano de ensino aprovado, iniciada com a aprovação da Aula 20 ("Aprovo a v0.1", 28/12/2026). A validação do '
     'docente continua pendente',
     'Equipe (Claude)', 'v2.74'],
    ['ALT-0110', date(2026, 12, 28), 'Aula 21 de Programação Back-End (BE-A021) v0.1',
     'Status de produção: Aprovado. Vigésima primeira das 52 aulas da unidade e terceira da BE-SA4 (Aulas 19 a 34)',
     'Aprovação do docente responsável em 28/12/2026, sem ajustes ("Aprovo a v0.1"), com as decisões propostas na seção G do plano '
     'de aula. O ramo back-end-aula-021 foi juntado ao main, com a tag BE-A021, e enviado ao repositório privado no GitHub',
     'Docente responsável', 'v2.75'],
]

# ---------------------------------------------------------------- Power Query (M)
M = {}
M['Parametros'] = '''// Parâmetros (criar em Página Inicial > Transformar dados > Gerenciar parâmetros > Novo parâmetro).
// Tipo Texto, valor obrigatório. Ajuste os caminhos para a pasta onde o projeto foi salvo.
// CaminhoBase        = "C:\\...\\Planejamento_Tecnico_DS\\07_Power_BI\\Base_de_Dados\\Base_Planejamento_DS.xlsx"
// CaminhoCronograma  = "C:\\...\\Planejamento_Tecnico_DS\\02_Calendario_e_Cronograma\\Cronograma_Mestre_DS_3S_225min.xlsx"
// Variante           = "3S"   (use "4S" com o arquivo Cronograma_Alternativo_DS_4S_180min.xlsx)
// DataReferencia     = deixar vazio para usar a data de hoje (medida [Data de Referência])
'''
M['fnTabelaBase'] = '''// Função auxiliar: lê uma tabela do Excel da base pelo nome.
(nome as text) as table =>
let
    Origem = Excel.Workbook(File.Contents(CaminhoBase), null, true),
    Tabela = Origem{[Item = nome, Kind = "Table"]}[Data]
in
    Tabela
'''
M['fnTabelaCronograma'] = '''// Função auxiliar: lê uma tabela do cronograma (o nome termina com a variante, ex.: tbCronogramaOriginal3S).
(nome as text) as table =>
let
    Origem = Excel.Workbook(File.Contents(CaminhoCronograma), null, true),
    Tabela = Origem{[Item = nome & Variante, Kind = "Table"]}[Data]
in
    Tabela
'''


def m_simples(nome, tipos):
    pares = ', '.join('{"%s", %s}' % (c, tp) for c, tp in tipos)
    return f'''let
    Fonte = fnTabelaBase("tb{nome}"),
    Tipos = Table.TransformColumnTypes(Fonte, {{{pares}}}),
    // Tabela do Excel sem dados tem uma linha em branco: descartada.
    Linhas = Table.SelectRows(Tipos, each [{tipos[0][0]}] <> null)
in
    Linhas
'''


TIPO_M = {'Texto': 'type text', 'Inteiro': 'Int64.Type', 'Decimal': 'type number', 'Data': 'type date'}

M['FatoPlanejamentoAulas'] = '''// Linha de base do planejamento: uma linha por encontro presencial ou bloco não presencial (UC x semestre).
let
    Fonte = fnTabelaCronograma("tbCronogramaOriginal"),
    Linhas = Table.SelectRows(Fonte, each [CodigoAula] <> null),
    Tipos = Table.TransformColumnTypes(Linhas, {
        {"CodigoEncontro", type text}, {"CodigoAula", type text}, {"SequenciaUC", Int64.Type},
        {"NumeroAula", Int64.Type}, {"Variante", type text}, {"Semestre", Int64.Type}, {"SemanaLetiva", Int64.Type},
        {"DiaSemana", type text}, {"DataPrevista", type date}, {"DataSimulada", type date},
        {"SituacaoData", type text}, {"SiglaUC", type text}, {"Modalidade", type text}, {"Tema", type text},
        {"HorasPrevistas", type number}, {"IdSA", type text}, {"AtividadePrincipal", type text},
        {"Entregavel", type text}, {"Alocacao", type text}, {"CaminhoMaterial", type text}}),
    // Data usada nos visuais: a oficial quando existir; senão, a simulada.
    DataReferencia = Table.AddColumn(Tipos, "DataReferencia",
        each if [DataPrevista] <> null then [DataPrevista] else [DataSimulada], type date),
    Renomeia = Table.RenameColumns(DataReferencia, {{"SiglaUC", "IdUC"}}),
    // As colunas de horas acumuladas são calculadas por medida (evita dupla contagem).
    Remove = Table.RemoveColumns(Renomeia, {"HorasAcumuladasUC", "HorasAcumuladasCurso", "UnidadeCurricular",
        "Modulo", "StatusExecucao", "Observacoes", "Avaliacao"}, MissingField.Ignore)
in
    Remove
'''
M['FatoExecucaoAulas'] = '''// Cópia de trabalho do docente: uma linha por aula; datas e horas atualizadas e execução.
let
    Fonte = fnTabelaCronograma("tbCronogramaAtualizado"),
    Linhas = Table.SelectRows(Fonte, each [CodigoAula] <> null),
    Seleciona = Table.SelectColumns(Linhas, {"CodigoAula", "SiglaUC", "Semestre", "Modalidade", "DataPrevista",
        "DataSimulada", "HorasPrevistas", "DataRealizada", "HorasRealizadas", "StatusExecucao", "MotivoAlteracao",
        "Observacoes", "CaminhoMaterial"}),
    Tipos = Table.TransformColumnTypes(Seleciona, {
        {"CodigoAula", type text}, {"SiglaUC", type text}, {"Semestre", Int64.Type}, {"Modalidade", type text},
        {"DataPrevista", type date}, {"DataSimulada", type date}, {"HorasPrevistas", type number},
        {"DataRealizada", type date}, {"HorasRealizadas", type number}, {"StatusExecucao", type text},
        {"MotivoAlteracao", type text}, {"Observacoes", type text}, {"CaminhoMaterial", type text}}),
    DataAtual = Table.AddColumn(Tipos, "DataPrevistaAtual",
        each if [DataPrevista] <> null then [DataPrevista] else [DataSimulada], type date),
    Status = Table.ReplaceValue(DataAtual, null, "Prevista", Replacer.ReplaceValue, {"StatusExecucao"}),
    Renomeia = Table.RenameColumns(Status, {{"SiglaUC", "IdUC"}, {"HorasPrevistas", "HorasPrevistasAtual"}})
in
    Renomeia
'''
M['DimAula'] = '''// Dimensão de aulas derivada do cronograma atualizado (inclui reposições que o docente acrescentar).
let
    Fonte = FatoExecucaoAulas,
    Seleciona = Table.SelectColumns(Fonte, {"CodigoAula", "IdUC", "Semestre", "Modalidade", "CaminhoMaterial"}),
    Plan = Table.SelectColumns(FatoPlanejamentoAulas, {"CodigoAula", "NumeroAula", "SequenciaUC", "Tema", "IdSA"}),
    Junta = Table.NestedJoin(Seleciona, {"CodigoAula"}, Plan, {"CodigoAula"}, "P", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "P", {"NumeroAula", "SequenciaUC", "Tema", "IdSA"}),
    Unicas = Table.Distinct(Expande, {"CodigoAula"}),
    Tipos = Table.TransformColumnTypes(Unicas, {{"NumeroAula", Int64.Type}, {"SequenciaUC", Int64.Type},
        {"Tema", type text}, {"IdSA", type text}}),
    Rotulo = Table.AddColumn(Tipos, "Aula", each [CodigoAula] & " · " & (if [Tema] = null then "" else [Tema]),
        type text)
in
    Rotulo
'''
M['DimCalendario'] = '''// Calendário de 2027 e 2028 com os dias não letivos do cronograma.
let
    Origem = Excel.Workbook(File.Contents(CaminhoCronograma), null, true),
    NaoLetivo = Table.TransformColumnTypes(Origem{[Item = "tbNaoLetivo", Kind = "Table"]}[Data], {{"Data", type date}}),
    Inicio = #date(2027, 1, 1),
    Fim = #date(2028, 12, 31),
    Datas = List.Dates(Inicio, Duration.Days(Fim - Inicio) + 1, #duration(1, 0, 0, 0)),
    Tabela = Table.TransformColumnTypes(Table.FromList(Datas, Splitter.SplitByNothing(), {"Data"}), {{"Data", type date}}),
    Ano = Table.AddColumn(Tabela, "Ano", each Date.Year([Data]), Int64.Type),
    Mes = Table.AddColumn(Ano, "Mes", each Date.Month([Data]), Int64.Type),
    NomeMes = Table.AddColumn(Mes, "NomeMes", each Text.Proper(Date.MonthName([Data], "pt-BR")), type text),
    AnoMes = Table.AddColumn(NomeMes, "AnoMes", each Date.ToText([Data], "yyyy-MM"), type text),
    DiaNum = Table.AddColumn(AnoMes, "DiaSemanaNumero", each Date.DayOfWeek([Data], Day.Monday) + 1, Int64.Type),
    Dia = Table.AddColumn(DiaNum, "DiaSemana",
        each {"Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"}{Date.DayOfWeek([Data], Day.Monday)}, type text),
    SemMes = Table.AddColumn(Dia, "SemanaDoMes", each Date.WeekOfMonth([Data], Day.Monday), Int64.Type),
    Semana = Table.AddColumn(SemMes, "InicioSemana", each Date.StartOfWeek([Data], Day.Monday), type date),
    Junta = Table.NestedJoin(Semana, {"Data"}, NaoLetivo, {"Data"}, "NL", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "NL", {"Descricao", "Tipo"}, {"DescricaoNaoLetivo", "TipoNaoLetivo"}),
    TiposNL = Table.TransformColumnTypes(Expande, {{"DescricaoNaoLetivo", type text}, {"TipoNaoLetivo", type text}}),
    Util = Table.AddColumn(TiposNL, "EhDiaUtil", each [DiaSemanaNumero] <= 5, type logical),
    NaoLet = Table.AddColumn(Util, "EhNaoLetivo", each [DescricaoNaoLetivo] <> null, type logical),
    Ordena = Table.Sort(NaoLet, {{"Data", Order.Ascending}})
in
    Ordena
'''
M['FatoValidacao'] = '''// Histórico de validação; marca o registro vigente (o de maior IdValidacao) de cada item.
let
    Fonte = fnTabelaBase("tbFatoValidacao"),
    Tipos = Table.TransformColumnTypes(Fonte, {{"IdValidacao", type text}, {"TipoItem", type text},
        {"Referencia", type text}, {"CodigoAula", type text}, {"IdUC", type text}, {"Descricao", type text},
        {"DataSubmissao", type date}, {"Responsavel", type text}, {"DataValidacao", type date}, {"Status", type text},
        {"Parecer", type text}, {"Versao", type text}}),
    Linhas = Table.SelectRows(Tipos, each [IdValidacao] <> null),
    Ultimos = Table.Group(Linhas, {"Referencia"}, {{"UltimoId", each List.Max([IdValidacao]), type text}}),
    Junta = Table.NestedJoin(Linhas, {"Referencia"}, Ultimos, {"Referencia"}, "U", JoinKind.LeftOuter),
    Expande = Table.ExpandTableColumn(Junta, "U", {"UltimoId"}),
    Vigente = Table.AddColumn(Expande, "Vigente", each [IdValidacao] = [UltimoId], type logical),
    Remove = Table.RemoveColumns(Vigente, {"UltimoId"})
in
    Remove
'''
M['DimStatusProducao'] = '''let
    Fonte = DimStatus,
    Filtra = Table.SelectRows(Fonte, each [TipoStatus] = "Produção")
in
    Filtra
'''
M['DimStatusExecucao'] = '''let
    Fonte = DimStatus,
    Filtra = Table.SelectRows(Fonte, each [TipoStatus] = "Execução")
in
    Filtra
'''

# ---------------------------------------------------------------- DAX
PEND = '{ "Prevista", "Reprogramada" }'
REAL = '{ "Realizada", "Realizada parcialmente" }'
INDICADORES = [
    # nome, numerador, denominador, regra, DAX, pasta
    # ---------------------------------------------------------------- Apoio
    ('Variante do Cronograma', '—', '—', 'Variante lida do cronograma (3S adotada em 15/12/2026).',
     'CALCULATE ( MAX ( FatoPlanejamentoAulas[Variante] ), REMOVEFILTERS () )', 'Apoio'),
    ('Data de Referência', '—', '—',
     'Hoje, limitado ao último dia do calendário. Não muda com o filtro de data. Usada em atrasos, próximas aulas e '
     'desvio.', 'MIN ( TODAY (), CALCULATE ( MAX ( DimCalendario[Data] ), REMOVEFILTERS ( DimCalendario ) ) )', 'Apoio'),
    ('Texto de Atualização', '—', '—', 'Rótulo da faixa lateral.',
     '"Ref. " & FORMAT ( [Data de Referência], "dd/MM/yy" ) & " · " & [Variante do Cronograma]', 'Apoio'),
    # ---------------------------------------------------------------- Horas
    ('Horas Oficiais', 'Horas do quadro do Plano de Curso (presenciais + não presenciais) da variante, nas UCs e '
                       'semestres do filtro', '—',
     'Fonte única: RefCargaHorariaPlano (PC p. 23 para 3S; p. 24 para 4S). Respeita o filtro de semestre.',
     'VAR v = [Variante do Cronograma] RETURN CALCULATE ( SUM ( RefCargaHorariaPlano[HorasPresenciais] ) + '
     'SUM ( RefCargaHorariaPlano[HorasNaoPresenciais] ), RefCargaHorariaPlano[Variante] = v, '
     'TREATAS ( VALUES ( DimAula[Semestre] ), RefCargaHorariaPlano[Semestre] ) )', 'Horas'),
    ('Horas Planejadas', 'Soma de FatoPlanejamentoAulas[HorasPrevistas]', '—',
     'Linha de base (cronograma original), presencial + não presencial.',
     'SUM ( FatoPlanejamentoAulas[HorasPrevistas] )', 'Horas'),
    ('Horas Planejadas Atualizadas', 'Soma de FatoExecucaoAulas[HorasPrevistasAtual]', '—',
     'Plano vigente após reprogramações.', 'SUM ( FatoExecucaoAulas[HorasPrevistasAtual] )', 'Horas'),
    ('Horas Ministradas', 'Soma de HorasRealizadas com status Realizada ou Realizada parcialmente', '—',
     'Só conta horas registradas pelo docente; aulas futuras não entram. Zero enquanto não houver registro.',
     f'COALESCE ( CALCULATE ( SUM ( FatoExecucaoAulas[HorasRealizadas] ), '
     f'FatoExecucaoAulas[StatusExecucao] IN {REAL} ), 0 )', 'Horas'),
    ('Horas Ministradas por Data', 'Horas ministradas pela data de realização', '—',
     'Liga o calendário à data de realização por TREATAS (sem relacionamento, para não criar membro em branco).',
     f'CALCULATE ( SUM ( FatoExecucaoAulas[HorasRealizadas] ), FatoExecucaoAulas[StatusExecucao] IN {REAL}, '
     'TREATAS ( VALUES ( DimCalendario[Data] ), FatoExecucaoAulas[DataRealizada] ) )', 'Horas'),
    ('Saldo de Horas', '[Horas Oficiais] − [Horas Ministradas]', '—', 'Horas que faltam ministrar.',
     '[Horas Oficiais] - [Horas Ministradas]', 'Horas'),
    ('Horas Previstas até a Data', 'Horas da linha de base com DataReferencia ≤ Data de Referência', '—',
     'Quanto deveria ter sido ministrado até hoje.',
     'VAR d = [Data de Referência] RETURN COALESCE ( CALCULATE ( [Horas Planejadas], '
     'FatoPlanejamentoAulas[DataReferencia] <= d ), 0 )', 'Horas'),
    ('Desvio do Cronograma (h)', '[Horas Ministradas] − [Horas Previstas até a Data]', '—',
     'Negativo = atraso em horas; positivo = adiantamento.',
     '[Horas Ministradas] - [Horas Previstas até a Data]', 'Horas'),
    ('Horas Planejadas Acumuladas', 'Horas Planejadas até o último dia do período do eixo', '—',
     'Curva da linha de base.',
     'VAR f = MAX ( DimCalendario[Data] ) RETURN CALCULATE ( [Horas Planejadas], REMOVEFILTERS ( DimCalendario ), '
     'DimCalendario[Data] <= f )', 'Horas'),
    ('Horas Ministradas Acumuladas', 'Horas ministradas até o último dia do período do eixo', '—',
     'Só aparece até a Data de Referência.',
     'VAR f = MAX ( DimCalendario[Data] ) RETURN IF ( MIN ( DimCalendario[Data] ) <= [Data de Referência], '
     'CALCULATE ( [Horas Ministradas por Data], REMOVEFILTERS ( DimCalendario ), DimCalendario[Data] <= f ) )',
     'Horas'),
    # ---------------------------------------------------------------- Execução
    ('% Execução', '[Horas Ministradas]', '[Horas Planejadas]', 'Execução sobre o total planejado no filtro.',
     'DIVIDE ( [Horas Ministradas], [Horas Planejadas] )', 'Execução'),
    ('% Execução até a Data', '[Horas Ministradas]', '[Horas Previstas até a Data]',
     'Execução sobre o que já deveria ter ocorrido.', 'DIVIDE ( [Horas Ministradas], [Horas Previstas até a Data] )',
     'Execução'),
    ('Aulas Planejadas', 'Linhas presenciais de FatoPlanejamentoAulas', '—', 'Encontros presenciais da linha de base.',
     'CALCULATE ( COUNTROWS ( FatoPlanejamentoAulas ), FatoPlanejamentoAulas[Modalidade] = "Presencial" )',
     'Execução'),
    ('Aulas Realizadas', 'Aulas presenciais com status Realizada ou Realizada parcialmente', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), FatoExecucaoAulas[Modalidade] = "Presencial", '
     f'FatoExecucaoAulas[StatusExecucao] IN {REAL} ), 0 )', 'Execução'),
    ('Aulas Realizadas por Data', 'Aulas realizadas pela data de realização', '—',
     'Usada no Gantt realizado (calendário ligado à data de realização por TREATAS).',
     'CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), FatoExecucaoAulas[Modalidade] = "Presencial", '
     f'FatoExecucaoAulas[StatusExecucao] IN {REAL}, '
     'TREATAS ( VALUES ( DimCalendario[Data] ), FatoExecucaoAulas[DataRealizada] ) )', 'Execução'),
    ('Aulas Pendentes', '[Aulas Planejadas] − [Aulas Realizadas]', '—', '', '[Aulas Planejadas] - [Aulas Realizadas]',
     'Execução'),
    ('Aulas Atrasadas', 'Aulas presenciais Prevista ou Reprogramada com DataPrevistaAtual < Data de Referência',
     '—', 'Aula que já passou da data e não foi registrada como realizada ou não realizada.',
     'VAR d = [Data de Referência] RETURN COALESCE ( CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), '
     'FatoExecucaoAulas[Modalidade] = "Presencial", FatoExecucaoAulas[DataPrevistaAtual] < d, '
     f'FatoExecucaoAulas[StatusExecucao] IN {PEND} ), 0 )', 'Execução'),
    ('Aulas Reprogramadas', 'Aulas com status Reprogramada', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), FatoExecucaoAulas[StatusExecucao] = "Reprogramada" ), 0 )',
     'Execução'),
    ('UCs Concluídas', 'UCs com Horas Ministradas ≥ carga oficial', '—', '',
     'COALESCE ( COUNTROWS ( FILTER ( DimUnidadeCurricular, [Horas Ministradas] >= DimUnidadeCurricular[CargaHoraria] '
     ') ), 0 )', 'Execução'),
    ('UCs em Andamento', 'UCs com 0 < Horas Ministradas < carga oficial', '—', '',
     'COALESCE ( COUNTROWS ( FILTER ( DimUnidadeCurricular, [Horas Ministradas] > 0 && '
     '[Horas Ministradas] < DimUnidadeCurricular[CargaHoraria] ) ), 0 )', 'Execução'),
    # ---------------------------------------------------------------- Cronograma (apoio aos visuais)
    ('Cor Gantt Planejado', '—', '—', 'Cor das células do Gantt planejado.',
     'IF ( [Aulas Planejadas] > 0, "#0B4F9C" )', 'Cronograma'),
    ('Cor Gantt Realizado', '—', '—', 'Cor das células do Gantt realizado.',
     'IF ( [Aulas Realizadas por Data] > 0, "#1B998B" )', 'Cronograma'),
    ('UCs do Dia', 'Siglas das UCs com encontro presencial no dia', '—', '',
     'CONCATENATEX ( CALCULATETABLE ( VALUES ( FatoPlanejamentoAulas[IdUC] ), '
     'FatoPlanejamentoAulas[Modalidade] = "Presencial" ), FatoPlanejamentoAulas[IdUC], ", " )', 'Cronograma'),
    ('Dia no Calendário', 'Dia do mês e UCs do dia (ou motivo do dia não letivo)', '—',
     'Calendário mensal: só dias úteis e só quando um único dia está no contexto.',
     'IF ( HASONEVALUE ( DimCalendario[Data] ) && SELECTEDVALUE ( DimCalendario[EhDiaUtil] ), '
     'VAR uc = [UCs do Dia] VAR nl = SELECTEDVALUE ( DimCalendario[DescricaoNaoLetivo] ) '
     'VAR pos = SEARCH ( " (", nl, 1, 0 ) VAR nlCurto = LEFT ( IF ( pos > 0, LEFT ( nl, pos - 1 ), nl ), 16 ) '
     'RETURN FORMAT ( SELECTEDVALUE ( DimCalendario[Data] ), "dd" ) & IF ( NOT ISBLANK ( uc ), "  " & uc, '
     'IF ( NOT ISBLANK ( nl ), "  " & nlCurto ) ) )', 'Cronograma'),
    ('Cor do Calendário', '—', '—', 'Cinza para dia não letivo; azul-claro para dia com aula.',
     'IF ( SELECTEDVALUE ( DimCalendario[EhNaoLetivo] ), "#E4E7EB", IF ( NOT ISBLANK ( [UCs do Dia] ), "#DCE9F7" ) )',
     'Cronograma'),
    ('Data Prevista', 'Data prevista atual da aula (simulada até o calendário oficial, PEN-01)', '—',
     'Usada no detalhe da aula; em branco quando há mais de uma aula no contexto.',
     'IF ( HASONEVALUE ( DimAula[CodigoAula] ), MAX ( FatoExecucaoAulas[DataPrevistaAtual] ) )', 'Cronograma'),
    ('Situação da Execução', 'Status de execução registrado para a aula', '—',
     'Lido do Cronograma_Atualizado; em branco quando há mais de uma aula no contexto.',
     'IF ( HASONEVALUE ( DimAula[CodigoAula] ), SELECTEDVALUE ( FatoExecucaoAulas[StatusExecucao] ) )', 'Execução'),
    ('Próxima Aula', 'Data das 10 próximas aulas presenciais pendentes a partir da Data de Referência', '—',
     'Em branco para as demais aulas (a tabela mostra só as 10 próximas).',
     'VAR d = [Data de Referência] '
     'VAR dt = CALCULATE ( MIN ( FatoExecucaoAulas[DataPrevistaAtual] ), FatoExecucaoAulas[Modalidade] = "Presencial", '
     f'FatoExecucaoAulas[StatusExecucao] IN {PEND} ) '
     'VAR antes = CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), ALLSELECTED ( DimAula ), '
     f'FatoExecucaoAulas[Modalidade] = "Presencial", FatoExecucaoAulas[StatusExecucao] IN {PEND}, '
     'FatoExecucaoAulas[DataPrevistaAtual] >= d, FatoExecucaoAulas[DataPrevistaAtual] < dt ) '
     'RETURN IF ( NOT ISBLANK ( dt ) && dt >= d && COALESCE ( antes, 0 ) < 10, dt )', 'Cronograma'),
    ('Atraso (dias)', 'Dias entre a data prevista atual e a Data de Referência, para aulas pendentes', '—', '',
     'VAR d = [Data de Referência] VAR dt = CALCULATE ( MIN ( FatoExecucaoAulas[DataPrevistaAtual] ), '
     f'FatoExecucaoAulas[Modalidade] = "Presencial", FatoExecucaoAulas[StatusExecucao] IN {PEND} ) '
     'RETURN IF ( NOT ISBLANK ( dt ) && dt < d, INT ( d - dt ) )', 'Cronograma'),
    ('Reprogramada para', 'Nova data das aulas reprogramadas', '—', '',
     'CALCULATE ( MAX ( FatoExecucaoAulas[DataPrevistaAtual] ), FatoExecucaoAulas[StatusExecucao] = "Reprogramada" )',
     'Cronograma'),
    ('Motivo da Alteração', 'Motivo registrado no cronograma atualizado', '—', '',
     'CALCULATE ( MAX ( FatoExecucaoAulas[MotivoAlteracao] ), FatoExecucaoAulas[StatusExecucao] = "Reprogramada" )',
     'Cronograma'),
    # ---------------------------------------------------------------- Cobertura
    ('Capacidades Previstas', 'Linhas de DimCapacidade', '—', 'Capacidades oficiais das UCs no filtro.',
     'COUNTROWS ( DimCapacidade )', 'Cobertura'),
    ('Capacidades Contempladas', 'Capacidades distintas com pelo menos uma aula em AulaCapacidade', '—',
     'Planejamento (não indica que a aula ocorreu).',
     'COALESCE ( CALCULATE ( DISTINCTCOUNT ( AulaCapacidade[IdCapacidade] ), '
     'TREATAS ( VALUES ( DimCapacidade[IdCapacidade] ), AulaCapacidade[IdCapacidade] ) ), 0 )', 'Cobertura'),
    ('Capacidades sem Cobertura', '[Capacidades Previstas] − [Capacidades Contempladas]', '—',
     'Capacidades de UCs cujo plano de ensino ainda não foi elaborado.',
     '[Capacidades Previstas] - [Capacidades Contempladas]', 'Cobertura'),
    ('% Cobertura Curricular', '[Capacidades Contempladas]', '[Capacidades Previstas]',
     'Cobertura do planejamento sobre as capacidades oficiais.',
     'DIVIDE ( [Capacidades Contempladas], [Capacidades Previstas] )', 'Cobertura'),
    ('Capacidades Trabalhadas', 'Capacidades de aulas com execução registrada', '—', 'Execução (aula ocorreu).',
     'COALESCE ( CALCULATE ( DISTINCTCOUNT ( AulaCapacidade[IdCapacidade] ), '
     'TREATAS ( VALUES ( DimCapacidade[IdCapacidade] ), AulaCapacidade[IdCapacidade] ), '
     'FILTER ( VALUES ( DimAula[CodigoAula] ), CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), '
     f'FatoExecucaoAulas[StatusExecucao] IN {REAL} ) > 0 ) ), 0 )', 'Cobertura'),
    ('Capacidades Avaliadas', 'Capacidades com critério de avaliação em CriterioCapacidade', '—',
     'Planejamento da avaliação.',
     'COALESCE ( CALCULATE ( DISTINCTCOUNT ( CriterioCapacidade[IdCapacidade] ), '
     'TREATAS ( VALUES ( DimCapacidade[IdCapacidade] ), CriterioCapacidade[IdCapacidade] ) ), 0 )', 'Cobertura'),
    ('Conhecimentos Previstos', 'Linhas de DimConhecimento', '—', '', 'COUNTROWS ( DimConhecimento )', 'Cobertura'),
    ('Conhecimentos Contemplados', 'Conhecimentos distintos com aula em AulaConhecimento', '—', '',
     'COALESCE ( CALCULATE ( DISTINCTCOUNT ( AulaConhecimento[IdConhecimento] ), '
     'TREATAS ( VALUES ( DimConhecimento[IdConhecimento] ), AulaConhecimento[IdConhecimento] ) ), 0 )', 'Cobertura'),
    ('% Cobertura de Conhecimentos', '[Conhecimentos Contemplados]', '[Conhecimentos Previstos]', '',
     'DIVIDE ( [Conhecimentos Contemplados], [Conhecimentos Previstos] )', 'Cobertura'),
    ('SAs Propostas', 'Linhas de DimSituacaoAprendizagem', '—', 'SAs elaboradas (qualquer status de produção).',
     'COALESCE ( COUNTROWS ( DimSituacaoAprendizagem ), 0 )', 'Cobertura'),
    ('Atividades Planejadas', 'Linhas de FatoAtividades', '—', '', 'COALESCE ( COUNTROWS ( FatoAtividades ), 0 )',
     'Cobertura'),
    ('Vínculo Capacidade', 'Marca ✓ quando a capacidade está associada à aula no contexto', '—',
     'Matriz de rastreabilidade e detalhe da aula.',
     'IF ( CALCULATE ( COUNTROWS ( AulaCapacidade ), TREATAS ( VALUES ( DimCapacidade[IdCapacidade] ), '
     'AulaCapacidade[IdCapacidade] ) ) > 0, "✓" )', 'Cobertura'),
    ('Vínculo Conhecimento', 'Marca ✓ quando o conhecimento está associado à aula no contexto', '—', '',
     'IF ( CALCULATE ( COUNTROWS ( AulaConhecimento ), TREATAS ( VALUES ( DimConhecimento[IdConhecimento] ), '
     'AulaConhecimento[IdConhecimento] ) ) > 0, "✓" )', 'Cobertura'),
    # ---------------------------------------------------------------- Materiais
    ('Materiais Previstos', 'Linhas de FatoMateriais com Aplicavel = "Sim"', '—', '',
     'CALCULATE ( COUNTROWS ( FatoMateriais ), FatoMateriais[Aplicavel] = "Sim" )', 'Materiais'),
    ('Materiais Produzidos', 'Materiais aplicáveis com status diferente de Não iniciado e Em elaboração', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoMateriais ), FatoMateriais[Aplicavel] = "Sim", '
     'NOT FatoMateriais[StatusProducao] IN { "Não iniciado", "Em elaboração" } ), 0 )', 'Materiais'),
    ('Materiais Aprovados', 'Materiais aplicáveis com status Aprovado', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoMateriais ), FatoMateriais[Aplicavel] = "Sim", '
     'FatoMateriais[StatusProducao] = "Aprovado" ), 0 )', 'Materiais'),
    ('% Materiais Completos', '[Materiais Aprovados]', '[Materiais Previstos]',
     'Completo = aprovado pelo responsável.', 'DIVIDE ( [Materiais Aprovados], [Materiais Previstos] )', 'Materiais'),
    ('Aulas com Material Completo', 'Aulas cujos materiais aplicáveis estão todos aprovados', '—', '',
     'COALESCE ( COUNTROWS ( FILTER ( VALUES ( DimAula[CodigoAula] ), [Materiais Previstos] > 0 && '
     '[Materiais Aprovados] = [Materiais Previstos] ) ), 0 )', 'Materiais'),
    ('Aulas sem Material', 'Aulas com materiais previstos e nenhum produzido', '—', '',
     'COALESCE ( COUNTROWS ( FILTER ( VALUES ( DimAula[CodigoAula] ), [Materiais Previstos] > 0 && '
     '[Materiais Produzidos] = 0 ) ), 0 )', 'Materiais'),
    ('Materiais Pendentes de Revisão', 'Materiais Em revisão, Aguardando validação ou Necessita ajustes', '—',
     'Em branco quando não há nenhum (a tabela só lista os pendentes).',
     'CALCULATE ( COUNTROWS ( FatoMateriais ), FatoMateriais[StatusProducao] IN { "Em revisão", '
     '"Aguardando validação", "Necessita ajustes" } )', 'Materiais'),
    # ---------------------------------------------------------------- Validação
    ('Diferença CH Planejada x Oficial', '[Horas Planejadas] − [Horas Oficiais]', '—',
     'Deve ser zero por UC e por semestre; diferente de zero indica divergência de carga (regra R01).',
     '[Horas Planejadas] - [Horas Oficiais]', 'Validação'),
    ('UCs com Divergência de CH', 'UCs com Diferença CH Planejada x Oficial ≠ 0', '—', 'Deve ser zero.',
     'COALESCE ( COUNTROWS ( FILTER ( VALUES ( DimUnidadeCurricular[IdUC] ), '
     '[Diferença CH Planejada x Oficial] <> 0 ) ), 0 )', 'Validação'),
    ('Aulas Validadas', 'Aulas com registro vigente "Aprovado" em FatoValidacao', '—',
     'Só o responsável aprova (briefing, seção 15). Filtrada pelas aulas do contexto via TREATAS.',
     'COALESCE ( CALCULATE ( DISTINCTCOUNT ( FatoValidacao[CodigoAula] ), FatoValidacao[TipoItem] = "Aula", '
     'FatoValidacao[Vigente] = TRUE (), FatoValidacao[Status] = "Aprovado", '
     'TREATAS ( VALUES ( DimAula[CodigoAula] ), FatoValidacao[CodigoAula] ) ), 0 )', 'Validação'),
    ('% Aulas Validadas', '[Aulas Validadas]', '[Aulas Planejadas]', '',
     'DIVIDE ( [Aulas Validadas], [Aulas Planejadas] )', 'Validação'),
    ('Itens Aguardando Validação', 'Registros vigentes com status Aguardando validação', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoValidacao ), FatoValidacao[Vigente] = TRUE (), '
     'FatoValidacao[Status] = "Aguardando validação" ), 0 )', 'Validação'),
    ('Itens com Ajustes', 'Registros vigentes com status Necessita ajustes', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoValidacao ), FatoValidacao[Vigente] = TRUE (), '
     'FatoValidacao[Status] = "Necessita ajustes" ), 0 )', 'Validação'),
    ('Última Revisão', 'Maior DataValidacao', '—', '"Nenhuma" enquanto não houver parecer registrado.',
     'VAR u = MAX ( FatoValidacao[DataValidacao] ) RETURN IF ( ISBLANK ( u ), "Nenhuma", FORMAT ( u, "dd/MM/yyyy" ) )',
     'Validação'),
    ('Status Vigente', 'Status do registro vigente de cada item', '—',
     'A tabela de validação mostra só os registros vigentes.',
     'IF ( SELECTEDVALUE ( FatoValidacao[Vigente] ) = TRUE (), SELECTEDVALUE ( FatoValidacao[Status] ) )', 'Validação'),
    ('Aprovações sem Responsável', 'Registros com Status Aprovado e Responsavel ou DataValidacao vazios', '—',
     'Regra R08: deve ser zero. Aprovado só com responsável e data.',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoValidacao ), FatoValidacao[Status] = "Aprovado", '
     'ISBLANK ( FatoValidacao[Responsavel] ) || ISBLANK ( FatoValidacao[DataValidacao] ) ), 0 )', 'Validação'),
    ('Execuções com Data Futura', 'Aulas com DataRealizada posterior à Data de Referência', '—',
     'Regra R09: deve ser zero.',
     'VAR d = [Data de Referência] RETURN COALESCE ( CALCULATE ( COUNTROWS ( FatoExecucaoAulas ), '
     'FatoExecucaoAulas[DataRealizada] > d ), 0 )', 'Validação'),
    ('UCs com Plano Aprovado', 'UCs com StatusPlanoEnsino = "Aprovado"', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( DimUnidadeCurricular ), '
     'DimUnidadeCurricular[StatusPlanoEnsino] = "Aprovado" ), 0 )', 'Validação'),
    # ---------------------------------------------------------------- Aprendizagem
    ('Registros de Avaliação', 'Linhas de FatoAvaliacoes', '—', 'Desenvolvimento das capacidades pelos alunos. Zero '
                                                                   'até haver registros reais.',
     'COALESCE ( COUNTROWS ( FatoAvaliacoes ), 0 )', 'Aprendizagem'),
    ('% Critérios Atingidos', 'Registros com Resultado "Atingiu"', 'Registros de avaliação', '',
     'DIVIDE ( CALCULATE ( COUNTROWS ( FatoAvaliacoes ), FatoAvaliacoes[Resultado] = "Atingiu" ), '
     'COUNTROWS ( FatoAvaliacoes ) )', 'Aprendizagem'),
    ('Recuperações', 'Registros com Recuperacao = "Sim"', '—', '',
     'COALESCE ( CALCULATE ( COUNTROWS ( FatoAvaliacoes ), FatoAvaliacoes[Recuperacao] = "Sim" ), 0 )',
     'Aprendizagem'),
]


def escrever_textos(t):
    pasta_m = PBI / 'Power_Query'
    pasta_m.mkdir(parents=True, exist_ok=True)
    # Consultas simples das tabelas da base
    complexas = {'FatoValidacao'}
    for nome, (cols, _) in t.items():
        if nome in complexas:
            continue
        tipos = [(c, TIPO_M[tp]) for c, tp, _ in DIC[nome][3]]
        M.setdefault(nome, m_simples(nome, tipos))
    ordem = ['Parametros', 'fnTabelaBase', 'fnTabelaCronograma'] + sorted(k for k in M if k not in
                                                                         ('Parametros', 'fnTabelaBase',
                                                                          'fnTabelaCronograma'))
    for i, nome in enumerate(ordem, start=1):
        (pasta_m / f'{i:02d}_{nome}.pq').write_text(M[nome], encoding='utf-8')

    pasta_d = PBI / 'Medidas_DAX'
    pasta_d.mkdir(parents=True, exist_ok=True)
    dax = ['// Medidas DAX do painel de planejamento (tabela de medidas: _Medidas).',
           '// Situação: executadas no Power BI Desktop 2.160.1233.0 em 15/12/2026 (projeto PBIP em ../Dashboard).',
           '// Valores conferidos em ../Dashboard/Verificacao_PBIP_2026-12-15.md. Validação pedagógica pendente.', '']
    for nome, num, den, regra, expr, pastam in INDICADORES:
        dax += [f'// [{pastam}] {regra}'.rstrip(), f'{nome} =', f'    {expr}', '']
    (pasta_d / 'Medidas.dax').write_text('\n'.join(dax), encoding='utf-8')
    doc = ['# Documentação dos indicadores', '',
           'Cada indicador traz numerador, denominador e regra de negócio (briefing, seção 12). As medidas estão em '
           '`Medidas.dax`. Foram executadas no Power BI Desktop em 15/12/2026, no projeto '
           '`../Dashboard/Painel_Planejamento_DS.pbip`; os valores conferidos estão em '
           '`../Dashboard/Verificacao_PBIP_2026-12-15.md`.', '',
           '**Três dimensões que não se misturam:**', '',
           '1. **Progresso do planejamento** — materiais, cobertura curricular e validação (FatoMateriais, '
           'AulaCapacidade, FatoValidacao).',
           '2. **Execução das aulas** — horas e aulas ministradas (FatoExecucaoAulas).',
           '3. **Desenvolvimento das capacidades pelos alunos** — resultados de avaliação (FatoAvaliacoes, vazia até '
           'haver dados reais).', '',
           '| Pasta | Indicador | Numerador | Denominador | Regra de negócio |', '|---|---|---|---|---|']
    for nome, num, den, regra, _, pastam in INDICADORES:
        doc.append(f'| {pastam} | {nome} | {num} | {den} | {regra or "—"} |')
    doc += ['', '## Regras para evitar dupla contagem de horas', '',
            '- Horas oficiais vêm só de `DimUnidadeCurricular[CargaHoraria]`.',
            '- Horas planejadas vêm só de `FatoPlanejamentoAulas` (uma linha por encontro ou bloco não presencial).',
            '- Horas ministradas vêm só de `FatoExecucaoAulas` (uma linha por aula).',
            '- As tabelas de associação (`AulaCapacidade`, `AulaConhecimento`, `AulaSituacaoAprendizagem`, '
            '`AtividadeCapacidade`, `CriterioCapacidade`) não têm horas: uma aula com 5 capacidades não soma 5 vezes.',
            '- As colunas de horas acumuladas do Excel não são carregadas; o acumulado é calculado por medida.']
    (pasta_d / 'Documentacao_Indicadores.md').write_text('\n'.join(doc), encoding='utf-8')


TEMA = {
    'name': 'Planejamento DS — tema inspirado no SENAI (não é a identidade visual oficial)',
    'dataColors': ['#0B4F9C', '#2E7BCF', '#7FB2E5', '#F2A900', '#1B998B', '#5B6770', '#C0392B', '#9AA5B1'],
    'background': '#FFFFFF', 'foreground': '#1F2933', 'tableAccent': '#0B4F9C',
    'good': '#1B998B', 'neutral': '#F2A900', 'bad': '#C0392B',
    'maximum': '#0B4F9C', 'center': '#7FB2E5', 'minimum': '#EEF3FA',
    'textClasses': {
        'callout': {'fontSize': 26, 'fontFace': 'Segoe UI Semibold', 'color': '#0B4F9C'},
        'title': {'fontSize': 12, 'fontFace': 'Segoe UI Semibold', 'color': '#1F2933'},
        'header': {'fontSize': 11, 'fontFace': 'Segoe UI Semibold', 'color': '#1F2933'},
        'label': {'fontSize': 10, 'fontFace': 'Segoe UI', 'color': '#52606D'},
    },
    'visualStyles': {
        '*': {'*': {
            'background': [{'show': True, 'color': {'solid': {'color': '#FFFFFF'}}, 'transparency': 0}],
            'border': [{'show': True, 'color': {'solid': {'color': '#D9E2EC'}}, 'radius': 6}],
            'title': [{'show': True, 'fontColor': {'solid': {'color': '#1F2933'}}, 'fontSize': 12}],
        }},
        'page': {'*': {'background': [{'color': {'solid': {'color': '#F2F4F7'}}, 'transparency': 0}]}},
    },
}


def gerar():
    t = montar()
    wb = novo_wb()
    ws = wb.create_sheet('LEIA-ME')
    texto(ws, [
        ('t', 'Base de dados do painel de planejamento (Power BI Desktop)'),
        ('b', 'Edite os dados aqui e no cronograma; no Power BI, use Atualizar. Não edite dentro do Power BI.'),
        '',
        'Cada aba tem uma tabela do Excel com nome tb<NomeDaTabela> (ex.: tbDimCapacidade). As consultas Power Query '
        'em 07_Power_BI/Power_Query leem essas tabelas pelo nome.',
        'FatoPlanejamentoAulas e FatoExecucaoAulas vêm do cronograma mestre (02_Calendario_e_Cronograma), abas '
        'Cronograma_Original e Cronograma_Atualizado.',
        'FatoAvaliacoes está vazia de propósito: não há dados de alunos (briefing, seções 11 e 14).',
        'FatoMateriais foi gerada com todos os materiais "Não iniciado". Atualize StatusProducao conforme a produção; '
        'o status "Aprovado" só pode ser registrado após a validação do responsável.',
        'Colunas em amarelo: preenchimento pelo docente.',
        '',
        ('s', 'Dicionário de dados'),
        'Ver a aba Dicionario e 07_Power_BI/Modelo_de_Dados/Dicionario_de_Dados.md.',
        ('n', f'Gerado por _fontes/gerar_powerbi.py em {date.today():%d/%m/%Y}.'),
    ])
    entrada = {'FatoMateriais': ('Aplicavel', 'StatusProducao', 'Versao', 'DataAtualizacao', 'Responsavel',
                                 'Observacao'),
               'FatoValidacao': ('Responsavel', 'DataValidacao', 'Status', 'Parecer'),
               'FatoAtividades': ('StatusProducao',), 'Pendencias': ('Situacao',)}
    for nome, (cols, linhas) in t.items():
        ws = wb.create_sheet(nome[:31])
        fmts = {c: (FMT_DATA if tp == 'Data' else FMT_HORAS if tp == 'Decimal' else 'General')
                for c, tp, _ in DIC[nome][3]}
        larg = {c: 50 for c in cols if c in ('Capacidade', 'Conhecimento', 'Objetivo', 'Desafio', 'Criterio',
                                             'Descricao', 'Texto', 'Justificativa', 'RelacaoPlano', 'Impacto',
                                             'Encaminhamento', 'Informacao', 'Alteracao', 'Motivo', 'Caminho')}
        tabela(ws, cols, linhas, f'tb{nome}', formatos=fmts, larguras=larg, entrada=entrada.get(nome, ()))
    ws = wb.create_sheet('Dicionario')
    lin = [[n, g, k, o, c, tp, d] for n, (g, k, o, cs) in DIC.items() for c, tp, d in cs]
    tabela(ws, ['Tabela', 'Granularidade', 'Chave', 'Origem', 'Coluna', 'Tipo', 'Descricao'], lin, 'tbDicionario',
           larguras={'Granularidade': 40, 'Origem': 36, 'Descricao': 60, 'Chave': 26})
    destino = salvar(wb, PBI / 'Base_de_Dados' / 'Base_Planejamento_DS.xlsx')

    escrever_textos(t)
    (PBI / 'Tema_Visual').mkdir(parents=True, exist_ok=True)
    (PBI / 'Tema_Visual' / 'Tema_Planejamento_DS.json').write_text(json.dumps(TEMA, ensure_ascii=False, indent=2),
                                                                   encoding='utf-8')
    dic = ['# Dicionário de dados', '', 'Gerado de `_fontes/gerar_powerbi.py`. Granularidade, chave e origem de cada '
                                         'tabela.', '']
    for n, (g, k, o, cs) in DIC.items():
        dic += [f'## {n}', '', f'- **Granularidade:** {g}', f'- **Chave:** {k}', f'- **Origem:** {o}', '',
                '| Coluna | Tipo | Descrição |', '|---|---|---|'] + [f'| {c} | {tp} | {d} |' for c, tp, d in cs] + ['']
    dic += ['## FatoPlanejamentoAulas (do cronograma, aba Cronograma_Original)', '',
            '- **Granularidade:** um encontro presencial ou um bloco não presencial (UC × semestre)',
            '- **Chave:** CodigoAula (ex.: LOG-A001; SO-NP1)',
            '- **Origem:** tbCronogramaOriginal3S (ou 4S) em 02_Calendario_e_Cronograma', '',
            '## FatoExecucaoAulas (do cronograma, aba Cronograma_Atualizado)', '',
            '- **Granularidade:** uma aula ou bloco; execução registrada pelo docente',
            '- **Chave:** CodigoAula', '- **Origem:** tbCronogramaAtualizado3S (ou 4S)', '',
            '## DimAula e DimCalendario (criadas no Power Query)', '',
            '- **DimAula:** uma linha por CodigoAula do cronograma atualizado.',
            '- **DimCalendario:** um dia de 2027 a 2028, com os dias não letivos da tabela tbNaoLetivo.']
    (PBI / 'Modelo_de_Dados').mkdir(parents=True, exist_ok=True)
    (PBI / 'Modelo_de_Dados' / 'Dicionario_de_Dados.md').write_text('\n'.join(dic), encoding='utf-8')
    return destino, t


if __name__ == '__main__':
    destino, t = gerar()
    print(destino.name)
    for n, (c, l) in t.items():
        print(f'  {n:28s} {len(l):5d} linhas')
    # Conferências de chaves únicas e de integridade
    def chaves(n, i=0):
        return [r[i] for r in t[n][1]]
    for n in t:
        unico = DIC[n][1].count('+') == 0
        k = chaves(n, t[n][0].index(DIC[n][1])) if t[n][1] and unico else []
        if unico and len(k) != len(set(k)):
            raise SystemExit(f'Chave duplicada em {n}')
    caps = set(chaves('DimCapacidade'))
    cons = set(chaves('DimConhecimento'))
    assert {r[1] for r in t['AulaCapacidade'][1]} <= caps
    assert {r[1] for r in t['AulaConhecimento'][1]} <= cons
    assert {r[1] for r in t['CriterioCapacidade'][1]} <= caps
    aulas = {x[1] for x in gc.montar(cal.VARIANTE_3S)[0]}
    assert {r[1] for r in t['FatoMateriais'][1]} <= aulas
    assert {r[0] for r in t['AulaCapacidade'][1]} <= aulas
    ativs = {r[0] for r in t['FatoAtividades'][1]}
    assert {r[0] for r in t['AtividadeCapacidade'][1]} <= ativs and {r[1] for r in t['AtividadeCapacidade'][1]} <= caps
    assert {r[1] for r in t['FatoAtividades'][1]} <= aulas
    json.loads((PBI / 'Tema_Visual' / 'Tema_Planejamento_DS.json').read_text(encoding='utf-8'))
    print('Chaves únicas, integridade referencial e JSON do tema conferidos.')
