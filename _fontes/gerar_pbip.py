# -*- coding: utf-8 -*-
"""Gera o projeto do Power BI Desktop (PBIP) do painel de planejamento.

- Modelo semântico em TMDL (Painel_Planejamento_DS.SemanticModel/definition).
- Relatório em PBIR (Painel_Planejamento_DS.Report/definition), no formato gravado pelo Power BI Desktop 2.160.
Fonte única: gerar_powerbi (consultas M, dicionário, medidas e tema). Executar sem -I, depois de gerar_powerbi.py.
"""
import hashlib
import json
import re
import shutil
import uuid
from pathlib import Path

import gerar_powerbi as gp
import proposta_log as plog
from estilo import RAIZ

NOME = 'Painel_Planejamento_DS'
DEST = RAIZ / '07_Power_BI' / 'Dashboard'
SM = DEST / f'{NOME}.SemanticModel'
RP = DEST / f'{NOME}.Report'
MODELOS = Path(__file__).resolve().parent / 'modelos' / 'pbir'
NS = uuid.UUID('6f1c1d1e-2a7b-4c55-9d1e-5a0b3c2d1e00')
TEMA_BASE = 'Fluent2-CY26SU10'
TEMA_PROPRIO = 'Tema_Planejamento_DS.json'
VERSAO_IMPORT = {'visual': '2.14.0', 'report': '3.4.0', 'page': '2.3.1'}
SCHEMA = 'https://developer.microsoft.com/json-schemas/fabric'

AZUL, VERDE, AMBAR, VERMELHO, CINZA = '#0B4F9C', '#1B998B', '#F2A900', '#C0392B', '#5B6770'


def tag(chave):
    return str(uuid.uuid5(NS, chave))


def nome_vis(chave):
    return hashlib.sha1(chave.encode('utf-8')).hexdigest()[:20]


# =====================================================================================================================
# Modelo semântico (TMDL)
# =====================================================================================================================
TIPO_TMDL = {'Texto': 'string', 'Inteiro': 'int64', 'Decimal': 'double', 'Data': 'dateTime', 'Lógico': 'boolean'}

# Tabelas criadas no Power Query a partir do cronograma (colunas na ordem da consulta)
DERIVADAS = {
    'FatoPlanejamentoAulas': ('Fatos', [
        ('CodigoEncontro', 'Texto'), ('CodigoAula', 'Texto'), ('SequenciaUC', 'Inteiro'), ('NumeroAula', 'Inteiro'),
        ('Variante', 'Texto'), ('Semestre', 'Inteiro'), ('SemanaLetiva', 'Inteiro'), ('DiaSemana', 'Texto'),
        ('DataPrevista', 'Data'), ('DataSimulada', 'Data'), ('SituacaoData', 'Texto'), ('IdUC', 'Texto'),
        ('Modalidade', 'Texto'), ('Tema', 'Texto'), ('HorasPrevistas', 'Decimal'), ('IdSA', 'Texto'),
        ('AtividadePrincipal', 'Texto'), ('Entregavel', 'Texto'), ('Alocacao', 'Texto'), ('CaminhoMaterial', 'Texto'),
        ('DataReferencia', 'Data')]),
    'FatoExecucaoAulas': ('Fatos', [
        ('CodigoAula', 'Texto'), ('IdUC', 'Texto'), ('Semestre', 'Inteiro'), ('Modalidade', 'Texto'),
        ('DataPrevista', 'Data'), ('DataSimulada', 'Data'), ('HorasPrevistasAtual', 'Decimal'),
        ('DataRealizada', 'Data'), ('HorasRealizadas', 'Decimal'), ('StatusExecucao', 'Texto'),
        ('MotivoAlteracao', 'Texto'), ('Observacoes', 'Texto'), ('CaminhoMaterial', 'Texto'),
        ('DataPrevistaAtual', 'Data')]),
    'DimAula': ('Dimensoes', [
        ('CodigoAula', 'Texto'), ('IdUC', 'Texto'), ('Semestre', 'Inteiro'), ('Modalidade', 'Texto'),
        ('CaminhoMaterial', 'Texto'), ('NumeroAula', 'Inteiro'), ('SequenciaUC', 'Inteiro'), ('Tema', 'Texto'),
        ('IdSA', 'Texto'), ('Aula', 'Texto')]),
    'DimCalendario': ('Dimensoes', [
        ('Data', 'Data'), ('Ano', 'Inteiro'), ('Mes', 'Inteiro'), ('NomeMes', 'Texto'), ('AnoMes', 'Texto'),
        ('DiaSemanaNumero', 'Inteiro'), ('DiaSemana', 'Texto'), ('SemanaDoMes', 'Inteiro'), ('InicioSemana', 'Data'),
        ('DescricaoNaoLetivo', 'Texto'), ('TipoNaoLetivo', 'Texto'), ('EhDiaUtil', 'Lógico'),
        ('EhNaoLetivo', 'Lógico')]),
}
T = gp.montar()  # preenche gp.DIC
AULA_INICIAL = f'LOG-A001 · {plog.AULAS[0][2]}'  # mesmo rótulo da coluna DimAula[Aula] (M)
STATUS_COLS = [(c, tp) for c, tp, _ in gp.DIC['DimStatus'][3]]
DERIVADAS['DimStatusProducao'] = ('Dimensoes', STATUS_COLS)
DERIVADAS['DimStatusExecucao'] = ('Dimensoes', STATUS_COLS)

GRUPO_BASE = {'Dim': 'Dimensoes', 'Fat': 'Fatos'}
ASSOCIACOES = {'AulaCapacidade', 'AulaConhecimento', 'AulaSituacaoAprendizagem', 'AtividadeCapacidade',
               'CriterioCapacidade'}
NAO_CARREGAR = {'DimStatus'}  # consulta auxiliar (expressão), base de DimStatusProducao/Execucao

ORDENAR_POR = {('DimUnidadeCurricular', 'IdUC'): 'Ordem', ('DimUnidadeCurricular', 'UnidadeCurricular'): 'Ordem',
               ('DimStatusProducao', 'Status'): 'Ordem', ('DimStatusExecucao', 'Status'): 'Ordem',
               ('DimCalendario', 'NomeMes'): 'Mes', ('DimCalendario', 'DiaSemana'): 'DiaSemanaNumero',
               ('DimTipoMaterial', 'TipoMaterial'): 'IdTipoMaterial', ('DimModulo', 'Modulo'): 'Ordem'}
OCULTAS = {('DimCalendario', 'DiaSemanaNumero'), ('DimCalendario', 'Mes')}

# Colunas calculadas (DAX)
CALCULADAS = {
    'DimCapacidade': [
        ('SituacaoCobertura', 'Texto',
         'VAR vCapacidade = DimCapacidade[IdCapacidade] RETURN IF ( COUNTROWS ( FILTER ( AulaCapacidade, '
         'AulaCapacidade[IdCapacidade] = vCapacidade ) ) > 0, "Contemplada no planejamento", "Sem cobertura (UC sem plano)" )'),
    ],
}

RELACOES = [  # muitos (tabela, coluna) -> um (tabela, coluna), ativo
    ('DimUnidadeCurricular', 'IdModulo', 'DimModulo', 'IdModulo', True),
    ('DimAula', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('DimCapacidade', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('DimConhecimento', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('DimSituacaoAprendizagem', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('RefCargaHorariaPlano', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('UCSubfuncao', 'IdUC', 'DimUnidadeCurricular', 'IdUC', True),
    ('FatoPlanejamentoAulas', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('FatoExecucaoAulas', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('FatoMateriais', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('FatoAtividades', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('AulaCapacidade', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('AulaConhecimento', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('AulaSituacaoAprendizagem', 'CodigoAula', 'DimAula', 'CodigoAula', True),
    ('AtividadeCapacidade', 'IdAtividade', 'FatoAtividades', 'IdAtividade', True),
    ('CriterioCapacidade', 'IdCriterio', 'DimCriterio', 'IdCriterio', True),
    ('FatoAvaliacoes', 'IdCriterio', 'DimCriterio', 'IdCriterio', True),
    ('FatoAvaliacoes', 'IdCapacidade', 'DimCapacidade', 'IdCapacidade', True),
    ('FatoPlanejamentoAulas', 'DataReferencia', 'DimCalendario', 'Data', True),
    ('FatoMateriais', 'IdTipoMaterial', 'DimTipoMaterial', 'IdTipoMaterial', True),
    ('FatoMateriais', 'StatusProducao', 'DimStatusProducao', 'Status', True),
    ('FatoExecucaoAulas', 'StatusExecucao', 'DimStatusExecucao', 'Status', True),
]

MEDIDAS_TEXTO = {'Situação da Execução', 'Variante do Cronograma', 'Texto de Atualização', 'Cor Gantt Planejado', 'Cor Gantt Realizado',
                 'UCs do Dia', 'Dia no Calendário', 'Cor do Calendário', 'Motivo da Alteração', 'Vínculo Capacidade',
                 'Vínculo Conhecimento', 'Última Revisão', 'Status Vigente'}
MEDIDAS_DATA = {'Data Prevista', 'Data de Referência', 'Próxima Aula', 'Reprogramada para'}


def formato_medida(nome, pasta):
    if nome in MEDIDAS_TEXTO:
        return None
    if nome in MEDIDAS_DATA:
        return 'dd/MM/yyyy'
    if nome.startswith('%'):
        return '0.0%'
    if pasta == 'Horas' or nome == 'Diferença CH Planejada x Oficial':
        return '#,##0.0'
    if nome == 'Atraso (dias)':
        return '0'
    return '#,##0'


def q(nome):
    """Nome no TMDL: entre aspas simples se tiver espaço ou caractere especial."""
    return nome if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', nome) else "'" + nome.replace("'", "''") + "'"


def bloco(texto, nivel):
    """Expressão em várias linhas, recuada com tabulações (sem linhas vazias)."""
    return [('\t' * nivel) + linha.rstrip() for linha in texto.strip('\n').splitlines() if linha.strip()]


def coluna_tmdl(tab, col, tp):
    L = [f'\tcolumn {q(col)}', f'\t\tdataType: {TIPO_TMDL[tp]}']
    if tp == 'Data':
        L.append('\t\tformatString: ' + ('dd/MM/yy' if col == 'InicioSemana' else 'dd/MM/yyyy'))
    elif tp == 'Decimal':
        L.append('\t\tformatString: #,##0.0')
    elif tp == 'Inteiro':
        L.append('\t\tformatString: 0')
    if (tab, col) in OCULTAS:
        L.append('\t\tisHidden')
    if tab == 'DimCalendario' and col == 'Data':
        L.append('\t\tisKey')
    L.append(f'\t\tlineageTag: {tag(tab + "." + col)}')
    L.append('\t\tsummarizeBy: ' + ('sum' if tp == 'Decimal' else 'none'))
    L.append(f'\t\tsourceColumn: {col}')
    if (tab, col) in ORDENAR_POR:
        L.append(f'\t\tsortByColumn: {ORDENAR_POR[(tab, col)]}')
    L += ['', '\t\tannotation SummarizationSetBy = Automatic', '']
    if tp == 'Data':
        L[-1:-1] = ['\t\tannotation UnderlyingDateTimeDataType = Date']
    return L


def tabela_tmdl(nome, colunas, m, grupo, descricao=None, data_categoria=None):
    L = []
    if descricao:
        L.append(f'/// {descricao}')
    L += [f'table {q(nome)}']
    if data_categoria:
        L.append(f'\tdataCategory: {data_categoria}')
    L += [f'\tlineageTag: {tag(nome)}', '']
    for col, tp in colunas:
        L += coluna_tmdl(nome, col, tp)
    for col, tp, dax in CALCULADAS.get(nome, []):
        L += [f'\tcolumn {q(col)} = {dax}', f'\t\tdataType: {TIPO_TMDL[tp]}', f'\t\tlineageTag: {tag(nome + "." + col)}',
              '\t\tsummarizeBy: none', '', '\t\tannotation SummarizationSetBy = Automatic', '']
    L += [f'\tpartition {q(nome)} = m', '\t\tmode: import', f'\t\tqueryGroup: {grupo}', '\t\tsource =']
    L += bloco(m, 4)
    L += ['', '\tannotation PBI_ResultType = Table', '']
    return '\n'.join(L)


def medidas_tmdl():
    L = ['table _Medidas', f'\tlineageTag: {tag("_Medidas")}', '']
    for nome, num, den, regra, dax, pasta in gp.INDICADORES:
        desc = regra or (f'Numerador: {num}. Denominador: {den}.' if den != '—' else num)
        L.append(f'\t/// {desc}'.replace('\n', ' '))
        L.append(f'\tmeasure {q(nome)} = {dax}')
        fmt = formato_medida(nome, pasta)
        if fmt:
            L.append(f'\t\tformatString: {fmt}')
        L += [f'\t\tdisplayFolder: {pasta}', f'\t\tlineageTag: {tag("medida." + nome)}', '']
    L += ['\tcolumn Coluna', '\t\tdataType: string', '\t\tisHidden', f'\t\tlineageTag: {tag("_Medidas.Coluna")}',
          '\t\tsummarizeBy: none', '\t\tsourceColumn: Coluna', '', '\t\tannotation SummarizationSetBy = Automatic', '',
          '\tpartition _Medidas = m', '\t\tmode: import', '\t\tqueryGroup: Medidas', '\t\tsource =',
          '\t\t\t\tlet', '\t\t\t\t    // Tabela só para guardar as medidas (sem dados).',
          '\t\t\t\t    Tabela = #table(type table [Coluna = text], {})', '\t\t\t\tin', '\t\t\t\t    Tabela', '',
          '\tannotation PBI_ResultType = Table', '']
    return '\n'.join(L)


def consultas():
    """Consultas M de cada tabela carregada, na forma usada pelo gerar_powerbi."""
    t = T
    for nome, (cols, _) in t.items():
        if nome not in gp.M and nome != 'FatoValidacao':
            gp.M[nome] = gp.m_simples(nome, [(c, gp.TIPO_M[tp]) for c, tp, _ in gp.DIC[nome][3]])
    return t


def caminho_windows(p):
    return str(p.resolve()).replace('/', '\\')


def expressoes_tmdl():
    base = caminho_windows(gp.PBI / 'Base_de_Dados' / 'Base_Planejamento_DS.xlsx')
    crono = caminho_windows(RAIZ / '02_Calendario_e_Cronograma' / 'Cronograma_Mestre_DS_3S_225min.xlsx')
    L = []
    for nome, valor, desc in [
            ('CaminhoBase', base, 'Caminho completo da base do planejamento (Base_Planejamento_DS.xlsx).'),
            ('CaminhoCronograma', crono, 'Caminho completo do cronograma mestre (variante 3S).'),
            ('Variante', '3S', 'Sufixo das tabelas do cronograma: 3S (adotada em 15/12/2026) ou 4S.')]:
        L += [f'/// {desc}',
              f'expression {nome} = "{valor}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]',
              f'\tlineageTag: {tag("param." + nome)}', '\tqueryGroup: Parametros', '',
              '\tannotation PBI_NavigationStepName = Navegação', '', '\tannotation PBI_ResultType = Text', '']
    for nome in ('fnTabelaBase', 'fnTabelaCronograma'):
        L += [f'expression {nome} =', *bloco(gp.M[nome], 2), f'\tlineageTag: {tag("fn." + nome)}',
              '\tqueryGroup: Funcoes', '', '\tannotation PBI_ResultType = Function', '']
    L += ['/// Consulta auxiliar (não carregada): base de DimStatusProducao e DimStatusExecucao.',
          'expression DimStatus =', *bloco(gp.M['DimStatus'], 2), f'\tlineageTag: {tag("exp.DimStatus")}',
          '\tqueryGroup: Funcoes', '', '\tannotation PBI_ResultType = Table', '']
    return '\n'.join(L)


def relacoes_tmdl():
    L = []
    for de, cde, para, cpara, ativo in RELACOES:
        L.append(f'relationship {tag(f"rel.{de}.{cde}.{para}.{cpara}")}')
        if not ativo:
            L.append('\tisActive: false')
        if para == 'DimCalendario':
            L.append('\tjoinOnDateBehavior: datePartOnly')
        L += [f'\tfromColumn: {q(de)}.{q(cde)}', f'\ttoColumn: {q(para)}.{q(cpara)}', '']
    return '\n'.join(L)


def gerar_modelo():
    t = consultas()
    if 'DimStatus' not in gp.M:
        gp.M['DimStatus'] = gp.m_simples('DimStatus', [(c, gp.TIPO_M[tp]) for c, tp, _ in gp.DIC['DimStatus'][3]])
    if SM.exists():
        shutil.rmtree(SM)
    (SM / 'definition' / 'tables').mkdir(parents=True)
    tabelas = []
    for nome in gp.DIC:
        if nome in NAO_CARREGAR:
            continue
        grupo = 'Associacoes' if nome in ASSOCIACOES else GRUPO_BASE.get(nome[:3], 'Referencia')
        cols = [(c, tp) for c, tp, _ in gp.DIC[nome][3]]
        if nome == 'FatoValidacao':
            cols.append(('Vigente', 'Lógico'))
        tabelas.append((nome, cols, gp.M[nome], grupo, gp.DIC[nome][0], None))
    for nome, (grupo, cols) in DERIVADAS.items():
        tabelas.append((nome, cols, gp.M[nome], grupo, None, 'Time' if nome == 'DimCalendario' else None))
    for nome, cols, m, grupo, desc, cat in tabelas:
        (SM / 'definition' / 'tables' / f'{nome}.tmdl').write_text(
            tabela_tmdl(nome, cols, m, grupo, desc, cat), encoding='utf-8', newline='\n')
    (SM / 'definition' / 'tables' / '_Medidas.tmdl').write_text(medidas_tmdl(), encoding='utf-8', newline='\n')
    (SM / 'definition' / 'expressions.tmdl').write_text(expressoes_tmdl(), encoding='utf-8', newline='\n')
    (SM / 'definition' / 'relationships.tmdl').write_text(relacoes_tmdl(), encoding='utf-8', newline='\n')
    (SM / 'definition' / 'database.tmdl').write_text('database\n\tcompatibilityLevel: 1601\n\n', encoding='utf-8', newline='\n')
    grupos = ['Parametros', 'Funcoes', 'Dimensoes', 'Fatos', 'Associacoes', 'Referencia', 'Medidas']
    ordem = ['CaminhoBase', 'CaminhoCronograma', 'Variante', 'fnTabelaBase', 'fnTabelaCronograma', 'DimStatus'] + \
        [n for n, *_ in tabelas] + ['_Medidas']
    model = ['model Model', '\tculture: pt-BR', '\tdefaultPowerBIDataSourceVersion: powerBI_V3',
             '\tdiscourageImplicitMeasures', '\tsourceQueryCulture: pt-BR', '\tdataAccessOptions',
             '\t\tlegacyRedirects', '\t\treturnErrorValuesAsNull', '']
    for i, g in enumerate(grupos):
        model += [f'queryGroup {g}', '', f'\tannotation PBI_QueryGroupOrder = {i}', '']
    model += ['annotation __PBI_TimeIntelligenceEnabled = 0', '',
              f'annotation PBI_QueryOrder = {json.dumps(ordem, ensure_ascii=False)}', '',
              'annotation PBI_ProTooling = ["DevMode"]', '']
    model += [f'ref table {q(n)}' for n, *_ in tabelas] + ['ref table _Medidas', '']
    (SM / 'definition' / 'model.tmdl').write_text('\n'.join(model), encoding='utf-8', newline='\n')
    (SM / 'definition.pbism').write_text(json.dumps({
        '$schema': f'{SCHEMA}/item/semanticModel/definitionProperties/1.0.0/schema.json',
        'version': '4.2', 'settings': {}}, indent=2), encoding='utf-8', newline='\n')
    (SM / '.platform').write_text(json.dumps({
        '$schema': f'{SCHEMA}/gitIntegration/platformProperties/2.0.0/schema.json',
        'metadata': {'type': 'SemanticModel', 'displayName': NOME},
        'config': {'version': '2.0', 'logicalId': tag('logical.sm')}}, indent=2), encoding='utf-8', newline='\n')
    return t, tabelas


# =====================================================================================================================
# Relatório (PBIR)
# =====================================================================================================================
def lit(v):
    if isinstance(v, bool):
        s = 'true' if v else 'false'
    elif isinstance(v, (int, float)):
        s = f'{v}D'
    else:
        s = "'" + str(v).replace("'", "''") + "'"
    return {'expr': {'Literal': {'Value': s}}}


def cor(h):
    return {'solid': {'color': lit(h)}}


def campo(ent, prop):
    medida = ent == '_Medidas'
    return {('Measure' if medida else 'Column'): {'Expression': {'SourceRef': {'Entity': ent}}, 'Property': prop}}


def proj(ref, rotulo=None, ativo=False):
    ent, prop = ref.split('.', 1)
    p = {'field': campo(ent, prop), 'queryRef': ref, 'nativeQueryRef': prop}
    if rotulo:
        p['displayName'] = rotulo
    if ativo:
        p['active'] = True
    return p


def M(nome):
    return f'_Medidas.{nome}'


class Pagina:
    def __init__(self, chave, titulo, altura=720, subtitulo=''):
        self.chave, self.titulo, self.altura, self.subtitulo = chave, titulo, altura, subtitulo
        self.nome = nome_vis('pagina.' + chave)
        self.visuais = []
        self.interacoes = []
        self.z = 0

    def isolar(self, origem, alvos_filtrados):
        """O visual `origem` (ex.: segmentador de mês) só filtra os visuais em `alvos_filtrados`."""
        for v in self.visuais:
            if v['name'] != origem and v['name'] not in alvos_filtrados:
                self.interacoes.append({'source': origem, 'target': v['name'], 'type': 'NoFilter'})

    def add(self, chave, x, y, w, h, tipo, consulta=None, objetos=None, cont=None, titulo=None, ordenar=None,
            sub=None):
        self.z += 1000
        cont = dict(cont or {})
        if titulo is not None:
            cont.setdefault('title', [{'properties': {'show': lit(True), 'text': lit(titulo)}}])
        if sub:
            cont['subTitle'] = [{'properties': {'show': lit(True), 'text': lit(sub)}}]
        vis = {'visualType': tipo}
        if consulta:
            qs = {'queryState': {papel: {'projections': ps} for papel, ps in consulta.items()}}
            if ordenar:
                ref, direcao = ordenar
                ent, prop = ref.split('.', 1)
                qs['sortDefinition'] = {'sort': [{'field': campo(ent, prop), 'direction': direcao}],
                                        'isDefaultSort': False}
            vis['query'] = qs
        if objetos:
            vis['objects'] = objetos
        if cont:
            vis['visualContainerObjects'] = cont
        vis['drillFilterOtherVisuals'] = True
        nome = nome_vis(f'{self.chave}.{chave}')
        self.visuais.append({
            '$schema': f'{SCHEMA}/item/report/definition/visualContainer/2.14.0/schema.json',
            'name': nome, 'position': {'x': x, 'y': y, 'z': self.z, 'height': h, 'width': w, 'tabOrder': self.z},
            'visual': vis})
        return nome


SEM_FUNDO = {'background': [{'properties': {'show': lit(False)}}], 'border': [{'properties': {'show': lit(False)}}],
             'title': [{'properties': {'show': lit(False)}}], 'dropShadow': [{'properties': {'show': lit(False)}}]}


def texto(pg, chave, x, y, w, h, partes, fundo=None, borda=False):
    """partes: lista de parágrafos; cada parágrafo é lista de (texto, tamanho_pt, negrito, cor)."""
    pars = []
    for par in partes:
        runs = []
        for t, tam, neg, c in par:
            st = {'fontSize': f'{tam}pt', 'color': c}
            if neg:
                st['fontWeight'] = 'bold'
            runs.append({'value': t, 'textStyle': st})
        pars.append({'textRuns': runs})
    cont = dict(SEM_FUNDO)
    if fundo:
        cont = dict(cont, background=[{'properties': {'show': lit(True), 'color': cor(fundo),
                                                      'transparency': lit(0)}}])
    if borda:
        cont['border'] = [{'properties': {'show': lit(True), 'color': cor(AMBAR), 'radius': lit(6)}}]
    return pg.add(chave, x, y, w, h, 'textbox', objetos={'general': [{'properties': {'paragraphs': pars}}]},
                  cont=cont)


def filtro_inicial(ref, valor):
    ent, prop = ref.split('.', 1)
    return {'filter': {'Version': 2, 'From': [{'Name': 'f', 'Entity': ent, 'Type': 0}],
                       'Where': [{'Condition': {'In': {
                           'Expressions': [{'Column': {'Expression': {'SourceRef': {'Source': 'f'}}, 'Property': prop}}],
                           'Values': [[{'Literal': {'Value': "'" + valor.replace("'", "''") + "'"}}]]}}}]}}


def segmentador(pg, chave, x, y, w, ref, rotulo, unico=False, padrao=None):
    obj = {'data': [{'properties': {'mode': lit('Dropdown')}}],
           'header': [{'properties': {'show': lit(True), 'text': lit(rotulo)}}]}
    if unico:
        obj['selection'] = [{'properties': {'strictSingleSelect': lit(True)}}]
    if padrao:
        obj['general'] = [{'properties': {'filter': filtro_inicial(ref, padrao)}}]
    return pg.add(chave, x, y, w, 52, 'slicer', {'Values': [proj(ref, rotulo, ativo=True)]}, obj,
                  cont={'title': [{'properties': {'show': lit(False)}}]})


ROTULO = {
    'Horas Oficiais': 'Horas oficiais', 'Horas Planejadas': 'Horas planejadas', 'Horas Ministradas': 'Horas ministradas',
    'Saldo de Horas': 'Saldo de horas', '% Execução': '% execução', 'Desvio do Cronograma (h)': 'Desvio (h)',
    'Aulas Planejadas': 'Aulas planejadas', 'Aulas Realizadas': 'Aulas realizadas', 'Aulas Pendentes': 'Aulas pendentes',
    'Aulas Atrasadas': 'Aulas atrasadas', 'UCs Concluídas': 'UCs concluídas', 'UCs em Andamento': 'UCs em curso',
    'Materiais Produzidos': 'Mat. produzidos', 'Materiais Aprovados': 'Mat. aprovados',
    'Capacidades Previstas': 'Capacidades', 'Capacidades Contempladas': 'Contempladas',
    'Capacidades Trabalhadas': 'Trabalhadas', 'Capacidades Avaliadas': 'Com critério',
    'Capacidades sem Cobertura': 'Sem cobertura', '% Cobertura Curricular': '% cobertura',
    'Conhecimentos Previstos': 'Conhecimentos', 'Conhecimentos Contemplados': 'Conh. contempl.',
    'SAs Propostas': 'SAs propostas', 'Materiais Previstos': 'Materiais previstos',
    '% Materiais Completos': '% completos', 'Aulas com Material Completo': 'Aulas completas',
    'Aulas sem Material': 'Aulas sem material', 'Itens Aguardando Validação': 'A validar',
    'Aulas Validadas': 'Aulas validadas', 'Itens com Ajustes': 'Com ajustes', '% Aulas Validadas': '% validadas',
    'Última Revisão': 'Última revisão', 'Aprovações sem Responsável': 'Aprov. s/ resp.',
    'Execuções com Data Futura': 'Exec. futura', 'UCs com Plano Aprovado': 'Planos aprov.',
    'UCs com Divergência de CH': 'Diverg. de CH', 'Registros de Avaliação': 'Registros de avaliação',
    '% Critérios Atingidos': '% critérios atingidos', 'Recuperações': 'Recuperações'}


def cartoes(pg, chave, x, y, w, h, medidas):
    tamanho = 20 if len(medidas) <= 6 else 15
    return pg.add(chave, x, y, w, h, 'cardVisual', {'Data': [proj(M(m), ROTULO.get(m)) for m in medidas]},
                  objetos={'value': [{'properties': {'labelDisplayUnits': lit(1), 'fontSize': lit(tamanho)},
                                      'selector': {'id': 'default'}}],
                           'label': [{'properties': {'fontSize': lit(9)}, 'selector': {'id': 'default'}}]},
                  cont={'title': [{'properties': {'show': lit(False)}}]})


def tabela(pg, chave, x, y, w, h, campos, titulo, ordenar=None, sub=None):
    ps = [proj(r, rot) for r, rot in campos]
    return pg.add(chave, x, y, w, h, 'tableEx', {'Values': ps}, titulo=titulo, ordenar=ordenar, sub=sub,
                  objetos={'total': [{'properties': {'totals': lit(False)}}]})


def cond_formato(medida_valor, medida_cor, fonte=True):
    props = {'backColor': {'solid': {'color': {'expr': campo('_Medidas', medida_cor)}}}}
    if fonte:
        props['fontColor'] = {'solid': {'color': {'expr': campo('_Medidas', medida_cor)}}}
    return {'properties': props, 'selector': {'data': [{'dataViewWildcard': {'matchingOption': 1}}],
                                              'metadata': M(medida_valor)}}


X0, LARG = 196, 1068


def moldura(pg):
    """Faixa lateral com navegação e cabeçalho da página."""
    pg.add('faixa', 0, 0, 180, pg.altura, 'textbox', objetos={'general': [{'properties': {'paragraphs': [
        {'textRuns': [{'value': 'Técnico em', 'textStyle': {'fontSize': '10pt', 'color': '#CFE0F5'}}]},
        {'textRuns': [{'value': 'Desenvolvimento de Sistemas', 'textStyle': {'fontSize': '13pt', 'color': '#FFFFFF',
                                                                              'fontWeight': 'bold'}}]},
        {'textRuns': [{'value': 'Planejamento 2027–2028', 'textStyle': {'fontSize': '9pt', 'color': '#CFE0F5'}}]},
    ]}}]}, cont=dict(SEM_FUNDO, background=[{'properties': {'show': lit(True), 'color': cor(AZUL),
                                                               'transparency': lit(0)}}]))
    pg.add('navegador', 8, 104, 164, 380, 'pageNavigator', objetos={
        'layout': [{'properties': {'orientation': lit(1)}}],
        'fill': [{'properties': {'fillColor': cor('#FFFFFF'), 'transparency': lit(100)}, 'selector': {'id': 'default'}},
                 {'properties': {'fillColor': cor('#FFFFFF'), 'transparency': lit(0)}, 'selector': {'id': 'selected'}},
                 {'properties': {'fillColor': cor('#FFFFFF'), 'transparency': lit(80)}, 'selector': {'id': 'hover'}}],
        'text': [{'properties': {'fontColor': cor('#FFFFFF'), 'fontSize': lit(10),
                                 'horizontalAlignment': lit('left')}, 'selector': {'id': 'default'}},
                 {'properties': {'fontColor': cor(AZUL), 'bold': lit(True)}, 'selector': {'id': 'selected'}}],
        'outline': [{'properties': {'show': lit(False)}, 'selector': {'id': 'default'}}],
    }, cont=dict(SEM_FUNDO))
    pg.add('referencia', 8, 500, 164, 64, 'card', {'Values': [proj(M('Texto de Atualização'))]}, objetos={
        'labels': [{'properties': {'color': cor('#FFFFFF'), 'fontSize': lit(9)}}],
        'categoryLabels': [{'properties': {'show': lit(False)}}],
        'wordWrap': [{'properties': {'show': lit(True)}}]}, cont=dict(SEM_FUNDO))
    texto(pg, 'aviso_ficticio', 8, 572, 164, 120, [
        [('Dados do planejamento. Sem dados de alunos.', 8, False, '#CFE0F5')],
        [('Datas simuladas até o calendário oficial (PEN-01).', 8, False, '#CFE0F5')]])
    partes = [[(pg.titulo, 16, True, '#1F2933')]]
    if pg.subtitulo:
        partes.append([(pg.subtitulo, 9, False, CINZA)])
    texto(pg, 'titulo', X0, 4, 560, 52, partes)


def paginas():
    P = []
    # ------------------------------------------------------------------ 1. Visão geral
    p = Pagina('visao', 'Visão geral do curso', subtitulo='Carga horária oficial × planejada × ministrada')
    moldura(p)
    segmentador(p, 'f_sem', 860, 4, 196, 'DimAula.Semestre', 'Semestre')
    segmentador(p, 'f_uc', 1068, 4, 196, 'DimUnidadeCurricular.IdUC', 'Unidade curricular')
    cartoes(p, 'kpi_horas', X0, 62, LARG, 112, ['Horas Oficiais', 'Horas Planejadas', 'Horas Ministradas',
                                               'Saldo de Horas', '% Execução', 'Desvio do Cronograma (h)'])
    cartoes(p, 'kpi_aulas', X0, 182, LARG, 112, ['Aulas Planejadas', 'Aulas Realizadas', 'Aulas Pendentes',
                                                'Aulas Atrasadas', 'UCs Concluídas', 'UCs em Andamento',
                                                'Materiais Produzidos', 'Materiais Aprovados'])
    p.add('barras_uc', X0, 302, 528, 406, 'barChart',
          {'Category': [proj('DimUnidadeCurricular.IdUC', 'UC', ativo=True)],
           'Y': [proj(M('Horas Ministradas')), proj(M('Saldo de Horas'))]},
          titulo='Horas por unidade curricular: ministradas e saldo', ordenar=('DimUnidadeCurricular.IdUC', 'Ascending'),
          objetos={'labels': [{'properties': {'show': lit(True)}}]})
    p.add('linha_semana', 732, 302, 532, 406, 'lineChart',
          {'Category': [proj('DimCalendario.InicioSemana', 'Semana', ativo=True)],
           'Y': [proj(M('Horas Planejadas Acumuladas')), proj(M('Horas Ministradas Acumuladas'))]},
          titulo='Horas acumuladas por semana', sub='Ministradas aparecem só até a data de referência')
    P.append(p)

    # ------------------------------------------------------------------ 2. Cronograma
    p = Pagina('cronograma', 'Cronograma de aulas', 1570, 'Gantt por semana, próximas aulas e calendário do mês')
    moldura(p)
    segmentador(p, 'f_sem', 652, 4, 200, 'DimAula.Semestre', 'Semestre')
    segmentador(p, 'f_uc', 860, 4, 200, 'DimUnidadeCurricular.IdUC', 'Unidade curricular')
    segmentador(p, 'f_status', 1068, 4, 196, 'DimStatusExecucao.Status', 'Status de execução')
    gantt_obj = {'values': [{'properties': {'fontSize': lit(8)}}, cond_formato('Aulas Planejadas', 'Cor Gantt Planejado')],
                 'columnHeaders': [{'properties': {'fontSize': lit(8)}}],
                 'rowHeaders': [{'properties': {'fontSize': lit(9)}}],
                 'subTotals': [{'properties': {'rowSubtotals': lit(False), 'columnSubtotals': lit(False)}}]}
    p.add('gantt_plan', X0, 62, LARG, 400, 'pivotTable',
          {'Rows': [proj('DimUnidadeCurricular.IdUC', 'UC', ativo=True)],
           'Columns': [proj('DimCalendario.InicioSemana', 'Semana', ativo=True)],
           'Values': [proj(M('Aulas Planejadas'))]}, gantt_obj,
          titulo='Gantt planejado: encontros por UC e semana (início da semana)',
          sub='Filtre o semestre para ver uma faixa de 21–22 semanas')
    tabela(p, 'proximas', X0, 470, 420, 300, [('DimAula.CodigoAula', 'Aula'), ('DimAula.Tema', 'Tema'),
                                              (M('Próxima Aula'), 'Data')],
           'Próximas 10 aulas', ordenar=(M('Próxima Aula'), 'Ascending'))
    tabela(p, 'atrasadas', 624, 470, 316, 300, [('DimAula.CodigoAula', 'Aula'), ('DimAula.Tema', 'Tema'),
                                                (M('Atraso (dias)'), 'Atraso (dias)')],
           'Aulas atrasadas', ordenar=(M('Atraso (dias)'), 'Descending'))
    tabela(p, 'reprogramadas', 948, 470, 316, 300, [('DimAula.CodigoAula', 'Aula'), (M('Reprogramada para'), 'Nova data'),
                                                    (M('Motivo da Alteração'), 'Motivo')],
           'Aulas reprogramadas')
    gantt_r = dict(gantt_obj, values=[{'properties': {'fontSize': lit(8)}},
                                      cond_formato('Aulas Realizadas por Data', 'Cor Gantt Realizado')])
    p.add('gantt_real', X0, 778, LARG, 400, 'pivotTable',
          {'Rows': [proj('DimUnidadeCurricular.IdUC', 'UC', ativo=True)],
           'Columns': [proj('DimCalendario.InicioSemana', 'Semana', ativo=True)],
           'Values': [proj(M('Aulas Realizadas por Data'))]}, gantt_r,
          titulo='Gantt realizado: encontros registrados como realizados (data de realização)',
          sub='Vazio até o docente registrar a execução no Cronograma_Atualizado')
    p.add('plan_real', X0, 1186, 528, 376, 'clusteredColumnChart',
          {'Category': [proj('DimCalendario.InicioSemana', 'Semana', ativo=True)],
           'Y': [proj(M('Horas Planejadas')), proj(M('Horas Ministradas por Data'))]},
          titulo='Planejado × realizado por semana (horas)')
    f_mes = segmentador(p, 'f_mes', 732, 1186, 220, 'DimCalendario.AnoMes', 'Mês do calendário', unico=True,
                        padrao='2027-02')
    texto(p, 'dica_mes', 960, 1190, 304, 48, [[('Escolha um mês para ver o calendário. Cinza = dia não letivo.', 9,
                                              False, CINZA)]])
    p.add('calendario', 732, 1246, 532, 316, 'pivotTable',
          {'Rows': [proj('DimCalendario.SemanaDoMes', 'Sem.', ativo=True)],
           'Columns': [proj('DimCalendario.DiaSemana', 'Dia', ativo=True)],
           'Values': [proj(M('Dia no Calendário'), 'Dia')]},
          {'values': [{'properties': {'fontSize': lit(9)}},
                      cond_formato('Dia no Calendário', 'Cor do Calendário', fonte=False)],
           'subTotals': [{'properties': {'rowSubtotals': lit(False), 'columnSubtotals': lit(False)}}]},
          titulo='Calendário do mês (data simulada)')
    p.isolar(f_mes, {nome_vis('cronograma.calendario')})
    P.append(p)

    # ------------------------------------------------------------------ 3. Unidades curriculares
    p = Pagina('ucs', 'Unidades curriculares', subtitulo='Carga oficial (PC p. 23) × planejada × ministrada por UC')
    moldura(p)
    segmentador(p, 'f_sem', 1068, 4, 196, 'DimAula.Semestre', 'Semestre')
    tabela(p, 'tabela_uc', X0, 62, LARG, 420, [
        ('DimUnidadeCurricular.IdUC', 'UC'), ('DimUnidadeCurricular.UnidadeCurricular', 'Unidade curricular'),
        ('DimUnidadeCurricular.StatusPlanoEnsino', 'Plano de ensino'), (M('Horas Oficiais'), 'H oficiais'),
        (M('Horas Planejadas'), 'H planejadas'), (M('Diferença CH Planejada x Oficial'), 'Diferença'),
        (M('Horas Ministradas'), 'H ministradas'), (M('Saldo de Horas'), 'Saldo'), (M('% Execução'), '% execução'),
        (M('Aulas Planejadas'), 'Aulas'), (M('Atividades Planejadas'), 'Atividades'), (M('SAs Propostas'), 'SAs')],
        'Situação por unidade curricular', ordenar=('DimUnidadeCurricular.IdUC', 'Ascending'))
    p.add('barras_exec', X0, 490, 760, 218, 'clusteredColumnChart',
          {'Category': [proj('DimUnidadeCurricular.IdUC', 'UC', ativo=True)], 'Y': [proj(M('% Execução'))]},
          titulo='% de execução por UC', ordenar=('DimUnidadeCurricular.IdUC', 'Ascending'))
    cartoes(p, 'kpi_div', 964, 490, 300, 218, ['UCs com Divergência de CH', 'UCs com Plano Aprovado'])
    P.append(p)

    # ------------------------------------------------------------------ 4. Aderência à MSEP
    p = Pagina('msep', 'Aderência à MSEP', 1000, 'Capacidades e conhecimentos do Plano de Curso × planejamento das aulas')
    moldura(p)
    segmentador(p, 'f_uc', 1068, 4, 196, 'DimUnidadeCurricular.IdUC', 'Unidade curricular')
    cartoes(p, 'kpi_cob', X0, 62, LARG, 112, ['Capacidades Previstas', 'Capacidades Contempladas',
                                             'Capacidades Trabalhadas', 'Capacidades Avaliadas',
                                             'Capacidades sem Cobertura', '% Cobertura Curricular',
                                             'Conhecimentos Previstos', 'Conhecimentos Contemplados', 'SAs Propostas'])
    p.add('rastreab', X0, 182, LARG, 430, 'pivotTable',
          {'Rows': [proj('DimCapacidade.IdCapacidade', 'Capacidade', ativo=True)],
           'Columns': [proj('DimAula.CodigoAula', 'Aula', ativo=True)],
           'Values': [proj(M('Vínculo Capacidade'), '✓')]},
          {'values': [{'properties': {'fontSize': lit(9)}}],
           'columnHeaders': [{'properties': {'fontSize': lit(8)}}],
           'subTotals': [{'properties': {'rowSubtotals': lit(False), 'columnSubtotals': lit(False)}}]},
          titulo='Matriz de rastreabilidade: capacidade × aula',
          sub='Só aparecem capacidades e aulas das UCs com plano de ensino aprovado')
    tabela(p, 'criterios', X0, 620, 700, 372, [
        ('DimCriterio.IdCriterio', 'Critério'), ('DimCriterio.IdSA', 'SA'), ('DimCriterio.TipoCriterio', 'Tipo'),
        ('DimCriterio.Criterio', 'Descrição'), ('DimCriterio.Instrumentos', 'Instrumentos')],
        'Critérios e instrumentos de avaliação (MSEP p. 126-133)', ordenar=('DimCriterio.IdCriterio', 'Ascending'))
    p.add('cap_tipo', 904, 620, 360, 372, 'barChart',
          {'Category': [proj('DimCapacidade.Tipo', 'Tipo', ativo=True)],
           'Series': [proj('DimCapacidade.SituacaoCobertura', 'Situação', ativo=True)],
           'Y': [proj(M('Capacidades Previstas'))]},
          titulo='Capacidades por tipo e situação de cobertura')
    P.append(p)

    # ------------------------------------------------------------------ 5. Materiais didáticos
    p = Pagina('materiais', 'Materiais didáticos', subtitulo='Produção por aula e tipo de material')
    moldura(p)
    segmentador(p, 'f_sem', 860, 4, 196, 'DimAula.Semestre', 'Semestre')
    segmentador(p, 'f_uc', 1068, 4, 196, 'DimUnidadeCurricular.IdUC', 'Unidade curricular')
    cartoes(p, 'kpi_mat', X0, 62, LARG, 112, ['Materiais Previstos', 'Materiais Produzidos', 'Materiais Aprovados',
                                             '% Materiais Completos', 'Aulas com Material Completo',
                                             'Aulas sem Material'])
    p.add('mat_status', X0, 182, 640, 300, 'pivotTable',
          {'Rows': [proj('DimTipoMaterial.TipoMaterial', 'Tipo de material', ativo=True)],
           'Columns': [proj('DimStatusProducao.Status', 'Status', ativo=True)],
           'Values': [proj(M('Materiais Previstos'), 'Materiais')]},
          {'subTotals': [{'properties': {'rowSubtotals': lit(True), 'columnSubtotals': lit(True)}}]},
          titulo='Materiais por tipo e status de produção')
    p.add('mat_uc', 844, 182, 420, 300, 'columnChart',
          {'Category': [proj('DimUnidadeCurricular.IdUC', 'UC', ativo=True)],
           'Series': [proj('DimStatusProducao.Status', 'Status', ativo=True)],
           'Y': [proj(M('Materiais Previstos'), 'Materiais')]},
          titulo='Materiais por UC e status', ordenar=('DimUnidadeCurricular.IdUC', 'Ascending'))
    tabela(p, 'revisao', X0, 490, LARG, 218, [
        ('FatoMateriais.IdMaterial', 'Material'), ('FatoMateriais.CodigoAula', 'Aula'),
        ('FatoMateriais.IdTipoMaterial', 'Tipo'), ('FatoMateriais.StatusProducao', 'Status'),
        ('FatoMateriais.Responsavel', 'Responsável'), ('FatoMateriais.Observacao', 'Observação'),
        (M('Materiais Pendentes de Revisão'), 'Qtde')],
        'Revisões pendentes (em revisão, aguardando validação ou com ajustes)')
    P.append(p)

    # ------------------------------------------------------------------ 6. Avaliação da aprendizagem
    p = Pagina('avaliacao', 'Avaliação da aprendizagem', subtitulo='Estrutura pronta; sem dados de alunos nesta etapa')
    moldura(p)
    segmentador(p, 'f_uc', 1068, 4, 196, 'DimUnidadeCurricular.IdUC', 'Unidade curricular')
    texto(p, 'aviso', X0, 62, LARG, 56, [[(
        'Sem dados de alunos nesta etapa. Os visuais exibem resultados apenas quando houver registros reais em '
        'FatoAvaliacoes, com código de aluno anônimo. O limite para "reforço" depende do Regimento (PEN-04).',
        10, True, '#7A5200')]], fundo='#FFF4D6', borda=True)
    cartoes(p, 'kpi_av', X0, 126, LARG, 100, ['Registros de Avaliação', '% Critérios Atingidos', 'Recuperações'])
    p.add('desemp_cap', X0, 234, 528, 474, 'clusteredBarChart',
          {'Category': [proj('DimCapacidade.IdCapacidade', 'Capacidade', ativo=True)],
           'Y': [proj(M('% Critérios Atingidos'))]}, titulo='Desempenho por capacidade (% de critérios atingidos)')
    p.add('sa_crit', 732, 234, 532, 230, 'pivotTable',
          {'Rows': [proj('DimCriterio.IdSA', 'SA', ativo=True), proj('DimCriterio.IdCriterio', 'Critério', ativo=True)],
           'Values': [proj(M('% Critérios Atingidos'))]}, titulo='Resultados por SA e critério')
    p.add('evolucao', 732, 472, 532, 236, 'lineChart',
          {'Category': [proj('FatoAvaliacoes.Data', 'Data', ativo=True)], 'Y': [proj(M('% Critérios Atingidos'))]},
          titulo='Evolução por data')
    P.append(p)

    # ------------------------------------------------------------------ 7. Validação pedagógica
    p = Pagina('validacao', 'Validação pedagógica', 1110, 'Pareceres, pendências, divergências e histórico')
    moldura(p)
    cartoes(p, 'kpi_val', X0, 62, LARG, 112, ['Itens Aguardando Validação', 'Aulas Validadas', 'Itens com Ajustes',
                                             '% Aulas Validadas', 'Última Revisão', 'Aprovações sem Responsável',
                                             'Execuções com Data Futura', 'UCs com Plano Aprovado'])
    tabela(p, 'val', X0, 182, LARG, 260, [
        ('FatoValidacao.TipoItem', 'Tipo'), ('FatoValidacao.Referencia', 'Item'),
        ('FatoValidacao.Descricao', 'Descrição'), ('FatoValidacao.Responsavel', 'Responsável'),
        ('FatoValidacao.DataValidacao', 'Data do parecer'), ('FatoValidacao.Versao', 'Versão'),
        (M('Status Vigente'), 'Status')], 'Validação: registro vigente de cada item',
        ordenar=('FatoValidacao.Referencia', 'Ascending'))
    tabela(p, 'pend', X0, 450, LARG, 270, [
        ('Pendencias.Id', 'Id'), ('Pendencias.Informacao', 'Informação'), ('Pendencias.QuemFornece', 'Quem fornece'),
        ('Pendencias.Situacao', 'Situação')], 'Informações pendentes', ordenar=('Pendencias.Id', 'Ascending'))
    tabela(p, 'div', X0, 728, LARG, 190, [
        ('Divergencias.Id', 'Id'), ('Divergencias.Tema', 'Tema'), ('Divergencias.Fontes', 'Fontes'),
        ('Divergencias.Situacao', 'Situação')], 'Divergências documentais', ordenar=('Divergencias.Id', 'Ascending'))
    tabela(p, 'hist', X0, 926, LARG, 176, [
        ('HistoricoAlteracoes.IdAlteracao', 'Id'), ('HistoricoAlteracoes.Data', 'Data'),
        ('HistoricoAlteracoes.Item', 'Item'), ('HistoricoAlteracoes.Alteracao', 'Alteração'),
        ('HistoricoAlteracoes.Responsavel', 'Responsável'), ('HistoricoAlteracoes.Versao', 'Versão')],
        'Histórico de alterações (mais recente primeiro)', ordenar=('HistoricoAlteracoes.IdAlteracao', 'Descending'))
    P.append(p)

    # ------------------------------------------------------------------ 8. Detalhe da aula
    p = Pagina('detalhe', 'Detalhe da aula', subtitulo='Escolha a aula para ver atividades, capacidades, '
                                                      'conhecimentos e materiais')
    moldura(p)
    segmentador(p, 'f_aula', 760, 4, 504, 'DimAula.Aula', 'Aula', unico=True, padrao=AULA_INICIAL)
    tabela(p, 'info', X0, 62, LARG, 150, [
        ('DimAula.CodigoAula', 'Aula'), ('DimAula.Tema', 'Tema'), ('DimAula.IdSA', 'SA'),
        ('DimAula.Semestre', 'Semestre'), (M('Data Prevista'), 'Data prevista (simulada)'),
        (M('Situação da Execução'), 'Execução'), ('DimAula.CaminhoMaterial', 'Pasta da aula')],
        'Identificação')
    tabela(p, 'ativ', X0, 220, 528, 240, [
        ('FatoAtividades.IdAtividade', 'Atividade'), ('FatoAtividades.TipoAtividade', 'Tipo'),
        ('FatoAtividades.Descricao', 'Descrição'), ('FatoAtividades.StatusProducao', 'Status')], 'Atividades')
    tabela(p, 'caps', 732, 220, 532, 240, [
        ('DimCapacidade.IdCapacidade', 'Id'), ('DimCapacidade.Capacidade', 'Capacidade'),
        (M('Vínculo Capacidade'), '✓')], 'Capacidades da aula')
    tabela(p, 'conh', X0, 468, 528, 240, [
        ('DimConhecimento.IdConhecimento', 'Id'), ('DimConhecimento.Conhecimento', 'Conhecimento'),
        (M('Vínculo Conhecimento'), '✓')], 'Conhecimentos da aula')
    tabela(p, 'mats', 732, 468, 532, 240, [
        ('FatoMateriais.IdTipoMaterial', 'Tipo'), ('FatoMateriais.StatusProducao', 'Status'),
        ('FatoMateriais.Versao', 'Versão'), ('FatoMateriais.Caminho', 'Arquivo')], 'Materiais da aula',
        ordenar=('FatoMateriais.IdTipoMaterial', 'Ascending'))
    P.append(p)
    return P


def gerar_relatorio():
    if RP.exists():
        shutil.rmtree(RP)
    d = RP / 'definition'
    (d / 'pages').mkdir(parents=True)
    P = paginas()
    for p in P:
        pasta = d / 'pages' / p.nome
        (pasta / 'visuals').mkdir(parents=True)
        page = {'$schema': f'{SCHEMA}/item/report/definition/page/2.1.0/schema.json', 'name': p.nome,
                'displayName': p.titulo, 'displayOption': 'FitToPage' if p.altura == 720 else 'FitToWidth',
                'height': p.altura, 'width': 1280}
        if p.interacoes:
            page['visualInteractions'] = p.interacoes
        (pasta / 'page.json').write_text(json.dumps(page, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
        for v in p.visuais:
            (pasta / 'visuals' / v['name']).mkdir()
            (pasta / 'visuals' / v['name'] / 'visual.json').write_text(
                json.dumps(v, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
    (d / 'pages' / 'pages.json').write_text(json.dumps({
        '$schema': f'{SCHEMA}/item/report/definition/pagesMetadata/1.1.0/schema.json',
        'pageOrder': [p.nome for p in P], 'activePageName': P[0].nome}, indent=2), encoding='utf-8', newline='\n')
    (d / 'version.json').write_text(json.dumps({
        '$schema': f'{SCHEMA}/item/report/definition/versionMetadata/1.0.0/schema.json', 'version': '2.0.0'},
        indent=2), encoding='utf-8', newline='\n')
    report = {
        '$schema': f'{SCHEMA}/item/report/definition/report/3.3.0/schema.json',
        'themeCollection': {
            'baseTheme': {'name': TEMA_BASE, 'reportVersionAtImport': VERSAO_IMPORT, 'type': 'SharedResources'},
            'customTheme': {'name': TEMA_PROPRIO, 'reportVersionAtImport': VERSAO_IMPORT,
                            'type': 'RegisteredResources'}},
        'objects': {'section': [{'properties': {'verticalAlignment': lit('Top')}}],
                    'outspacePane': [{'properties': {'expanded': lit(False)}}]},
        'resourcePackages': [
            {'name': 'SharedResources', 'type': 'SharedResources',
             'items': [{'name': TEMA_BASE, 'path': f'BaseThemes/{TEMA_BASE}.json', 'type': 'BaseTheme'}]},
            {'name': 'RegisteredResources', 'type': 'RegisteredResources',
             'items': [{'name': TEMA_PROPRIO, 'path': TEMA_PROPRIO, 'type': 'CustomTheme'}]}],
        'settings': {'useStylableVisualContainerHeader': True, 'exportDataMode': 'AllowSummarized',
                     'defaultDrillFilterOtherVisuals': True, 'allowChangeFilterTypes': True,
                     'useEnhancedTooltips': True, 'useDefaultAggregateDisplayName': True}}
    (d / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
    sr = RP / 'StaticResources'
    (sr / 'SharedResources' / 'BaseThemes').mkdir(parents=True)
    (sr / 'RegisteredResources').mkdir(parents=True)
    shutil.copy(MODELOS / f'{TEMA_BASE}.json', sr / 'SharedResources' / 'BaseThemes' / f'{TEMA_BASE}.json')
    (sr / 'RegisteredResources' / TEMA_PROPRIO).write_text(json.dumps(gp.TEMA, ensure_ascii=False, indent=2),
                                                           encoding='utf-8', newline='\n')
    (RP / 'definition.pbir').write_text(json.dumps({
        '$schema': f'{SCHEMA}/item/report/definitionProperties/2.0.0/schema.json', 'version': '4.0',
        'datasetReference': {'byPath': {'path': f'../{NOME}.SemanticModel'}}}, indent=2), encoding='utf-8', newline='\n')
    (RP / '.platform').write_text(json.dumps({
        '$schema': f'{SCHEMA}/gitIntegration/platformProperties/2.0.0/schema.json',
        'metadata': {'type': 'Report', 'displayName': NOME},
        'config': {'version': '2.0', 'logicalId': tag('logical.rp')}}, indent=2), encoding='utf-8', newline='\n')
    (DEST / f'{NOME}.pbip').write_text(json.dumps({
        '$schema': f'{SCHEMA}/pbip/pbipProperties/1.0.0/schema.json', 'version': '1.0',
        'artifacts': [{'report': {'path': f'{NOME}.Report'}}], 'settings': {'enableAutoRecovery': True}},
        indent=2), encoding='utf-8', newline='\n')
    return P


def conferir_referencias(tabelas, P):
    """Todo campo usado no relatório existe no modelo."""
    cols = {(n, c) for n, cs, *_ in tabelas for c, _ in cs}
    cols |= {(n, c) for n, lst in CALCULADAS.items() for c, *_ in lst}
    meds = {m[0] for m in gp.INDICADORES}
    faltam = set()
    for p in P:
        for v in p.visuais:
            txt = json.dumps(v, ensure_ascii=False)
            for ent, prop in re.findall(r'"Entity": "([^"]+)"\}\}, "Property": "([^"]+)"', txt):
                if (ent == '_Medidas' and prop not in meds) or (ent != '_Medidas' and (ent, prop) not in cols):
                    faltam.add(f'{ent}.{prop}')
    for de, cde, para, cpara, _ in RELACOES:
        for t, c in ((de, cde), (para, cpara)):
            if (t, c) not in cols:
                faltam.add(f'relação {t}.{c}')
    if faltam:
        raise SystemExit('Campos inexistentes: ' + ', '.join(sorted(faltam)))


if __name__ == '__main__':
    t, tabelas = gerar_modelo()
    P = gerar_relatorio()
    conferir_referencias(tabelas, P)
    print(f'Modelo: {len(tabelas) + 1} tabelas, {len(gp.INDICADORES)} medidas, {len(RELACOES)} relacionamentos.')
    print(f'Relatório: {len(P)} páginas, {sum(len(p.visuais) for p in P)} visuais.')
    print(DEST / f'{NOME}.pbip')
