# Dicionário de dados

Gerado de `_fontes/gerar_powerbi.py`. Granularidade, chave e origem de cada tabela.

## DimCurso

- **Granularidade:** Uma linha (o curso)
- **Chave:** IdCurso
- **Origem:** Plano de Curso p. 4, 12, 13, 64

| Coluna | Tipo | Descrição |
|---|---|---|
| IdCurso | Texto | Identificador do curso |
| Curso | Texto | Nome do curso |
| Eixo | Texto | Eixo tecnológico |
| Area | Texto | Área tecnológica |
| Segmento | Texto | Segmento |
| NivelQualificacao | Inteiro | Nível de qualificação |
| CBO | Texto | Ocupação CBO |
| CargaHorariaTotal | Decimal | Carga horária total (h) |
| Objetivo | Texto | Objetivo do curso |
| Fonte | Texto | Páginas do Plano |

## DimModulo

- **Granularidade:** Um módulo
- **Chave:** IdModulo
- **Origem:** Plano de Curso p. 22 e 25-26

| Coluna | Tipo | Descrição |
|---|---|---|
| IdModulo | Texto | MB, ME1, ME2 |
| Modulo | Texto | Nome do módulo |
| Ordem | Inteiro | Ordem no itinerário |
| CargaHoraria | Decimal | Carga declarada (h) |
| Origem | Texto | Funções do perfil de origem e página |

## DimUnidadeCurricular

- **Granularidade:** Uma UC
- **Chave:** IdUC
- **Origem:** Plano de Curso p. 22 e ementas p. 29-64

| Coluna | Tipo | Descrição |
|---|---|---|
| IdUC | Texto | Sigla da UC (LOG, SO, ...) |
| Ordem | Inteiro | Ordem do briefing |
| UnidadeCurricular | Texto | Nome oficial |
| IdModulo | Texto | Módulo (itinerário p. 22) |
| CargaHoraria | Decimal | Carga horária oficial (h). Única fonte das horas oficiais |
| PaginaInicial | Inteiro | Primeira página da ementa |
| PaginaFinal | Inteiro | Última página |
| Objetivo | Texto | Objetivo da UC (ementa) |
| Pasta | Texto | Pasta em 04_Unidades_Curriculares_AULAS |
| StatusPlanoEnsino | Texto | Status de produção do plano de ensino da UC |

## DimCapacidade

- **Granularidade:** Uma capacidade de uma UC
- **Chave:** IdCapacidade
- **Origem:** Ementas (PC p. 29-64)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdCapacidade | Texto | <UC>-CBnn, -CTnn ou -CSnn |
| IdUC | Texto | UC |
| Tipo | Texto | Básica, Técnica ou Socioemocional |
| Numero | Inteiro | Número na ementa |
| Capacidade | Texto | Texto oficial |
| Pagina | Inteiro | Página do Plano |

## DimConhecimento

- **Granularidade:** Um item de conhecimento de uma UC
- **Chave:** IdConhecimento
- **Origem:** Ementas

| Coluna | Tipo | Descrição |
|---|---|---|
| IdConhecimento | Texto | <UC>-K<código> |
| IdUC | Texto | UC |
| Codigo | Texto | Código na ementa |
| Nivel | Inteiro | Profundidade na hierarquia (1 = item principal) |
| IdConhecimentoPai | Texto | Item superior |
| Conhecimento | Texto | Texto oficial |
| Pagina | Inteiro | Página do Plano |

## DimSituacaoAprendizagem

- **Granularidade:** Uma SA
- **Chave:** IdSA
- **Origem:** Planos de ensino (proposta)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdSA | Texto | <UC>-SAn |
| IdUC | Texto | UC |
| Titulo | Texto | Título |
| Estrategia | Texto | Estratégia desafiadora (MSEP p. 114-120) |
| CargaHoraria | Decimal | Horas da SA, com as não presenciais |
| AulaInicial | Inteiro | Primeira aula |
| AulaFinal | Inteiro | Última aula |
| StatusProducao | Texto | Status de produção |
| Desafio | Texto | Desafio proposto |

## DimCriterio

- **Granularidade:** Um critério de avaliação de uma SA
- **Chave:** IdCriterio
- **Origem:** Planos de ensino (proposta)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdCriterio | Texto | <IdSA>-CRnn |
| IdSA | Texto | SA |
| IdUC | Texto | UC |
| TipoCriterio | Texto | Dicotômico ou Gradual (MSEP p. 129-133) |
| Criterio | Texto | Texto |
| Instrumentos | Texto | Instrumentos da SA |

## DimTecnologia

- **Granularidade:** Uma tecnologia
- **Chave:** IdTecnologia
- **Origem:** _fontes/tecnologias.py

| Coluna | Tipo | Descrição |
|---|---|---|
| IdTecnologia | Texto | Código |
| Tecnologia | Texto | Nome |
| Categoria | Texto | Categoria |
| Classificacao | Texto | Citada no Plano / Escolha do projeto / Enriquecimento |
| UCs | Texto | UCs em que é usada |
| RelacaoPlano | Texto | Capacidade ou conhecimento e página |
| Versao | Texto | Versão de referência |
| LicencaSuporte | Texto | Licença e suporte |
| URL | Texto | Página oficial |
| Verificacao | Texto | Como foi verificada |
| DataVerificacao | Data | Data da verificação |

## DimStatus

- **Granularidade:** Um status de um tipo
- **Chave:** IdStatus
- **Origem:** Briefing, seção 15 (produção); proposta (execução)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdStatus | Texto | Código |
| Status | Texto | Nome |
| TipoStatus | Texto | Produção (materiais, aulas, planos) ou Execução (aulas ministradas) |
| Ordem | Inteiro | Ordem de exibição |
| Descricao | Texto | Significado |

## DimTipoMaterial

- **Granularidade:** Um tipo de material da aula
- **Chave:** IdTipoMaterial
- **Origem:** Briefing, seção 13 (pasta Aula_nnn)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdTipoMaterial | Texto | Código |
| TipoMaterial | Texto | Nome |
| ArquivoOuPasta | Texto | Local dentro de Aula_nnn |
| Publico | Texto | Aluno ou Docente |
| Obrigatorio | Texto | Sim ou Quando aplicável |

## FatoAtividades

- **Granularidade:** Uma atividade de uma aula
- **Chave:** IdAtividade
- **Origem:** Planos de aula

| Coluna | Tipo | Descrição |
|---|---|---|
| IdAtividade | Texto | <CodigoAula>-ATnn |
| CodigoAula | Texto | Aula |
| IdUC | Texto | UC |
| IdSA | Texto | SA |
| TipoAtividade | Texto | Atividade principal ou nível 1 a 7 (seção F) |
| Descricao | Texto | Descrição |
| StatusProducao | Texto | Status de produção |
| Caminho | Texto | Pasta da atividade |

## FatoMateriais

- **Granularidade:** Um tipo de material de uma aula presencial
- **Chave:** IdMaterial
- **Origem:** Gerado do cronograma mestre (3S); status mantido pelo docente

| Coluna | Tipo | Descrição |
|---|---|---|
| IdMaterial | Texto | <CodigoAula>-MATnn |
| CodigoAula | Texto | Aula |
| IdUC | Texto | UC |
| IdTipoMaterial | Texto | Tipo |
| Aplicavel | Texto | Sim/Não (ex.: aula sem código-fonte) |
| StatusProducao | Texto | Status de produção |
| Versao | Texto | Versão do arquivo |
| DataAtualizacao | Data | Última alteração |
| Responsavel | Texto | Quem produziu |
| Caminho | Texto | Caminho do arquivo |
| Observacao | Texto | Observação |

## FatoValidacao

- **Granularidade:** Um registro de validação (histórico; o mais recente por item é o vigente)
- **Chave:** IdValidacao
- **Origem:** Controle de validação do docente

| Coluna | Tipo | Descrição |
|---|---|---|
| IdValidacao | Texto | VAL-nnnn (sequencial, define a ordem) |
| TipoItem | Texto | Entrega, Plano de ensino, SA ou Aula |
| Referencia | Texto | Código do item validado |
| CodigoAula | Texto | Preencher quando o item é aula |
| IdUC | Texto | UC |
| Descricao | Texto | Item |
| DataSubmissao | Data | Envio para validação |
| Responsavel | Texto | Responsável pela validação (pendente PEN-13) |
| DataValidacao | Data | Data do parecer |
| Status | Texto | Status de produção |
| Parecer | Texto | Parecer do responsável |
| Versao | Texto | Versão avaliada |

## FatoAvaliacoes

- **Granularidade:** Um resultado de um aluno em um critério (estrutura vazia)
- **Chave:** IdRegistro
- **Origem:** Registros reais do docente (nenhum dado de aluno nesta entrega)

| Coluna | Tipo | Descrição |
|---|---|---|
| IdRegistro | Texto | AV-nnnnn |
| CodigoAluno | Texto | Código anônimo do aluno (sem nome) |
| IdSA | Texto | SA |
| IdCriterio | Texto | Critério |
| IdCapacidade | Texto | Capacidade avaliada |
| TipoAvaliacao | Texto | Diagnóstica, Formativa ou Somativa (MSEP p. 125) |
| Instrumento | Texto | Instrumento usado |
| Data | Data | Data |
| Resultado | Texto | Atingiu / Não atingiu (dicotômico) ou nível (gradual) |
| Nivel | Inteiro | Nível da rubrica (1 a 4) |
| Recuperacao | Texto | Sim/Não |
| Observacao | Texto | Observação |

## AulaCapacidade

- **Granularidade:** Uma capacidade trabalhada em uma aula
- **Chave:** CodigoAula + IdCapacidade
- **Origem:** Planos de aula e planos de ensino aprovados

| Coluna | Tipo | Descrição |
|---|---|---|
| CodigoAula | Texto | Aula |
| IdCapacidade | Texto | Capacidade |
| Avaliada | Texto | Sim quando a aula tem avaliação somativa que verifica a capacidade |

## AulaConhecimento

- **Granularidade:** Um conhecimento tratado em uma aula
- **Chave:** CodigoAula + IdConhecimento
- **Origem:** Planos de aula e planos de ensino aprovados

| Coluna | Tipo | Descrição |
|---|---|---|
| CodigoAula | Texto | Aula |
| IdConhecimento | Texto | Conhecimento |

## AulaSituacaoAprendizagem

- **Granularidade:** Uma aula em uma SA
- **Chave:** CodigoAula + IdSA
- **Origem:** Planos de ensino

| Coluna | Tipo | Descrição |
|---|---|---|
| CodigoAula | Texto | Aula |
| IdSA | Texto | SA |

## AtividadeCapacidade

- **Granularidade:** Uma capacidade mobilizada por uma atividade
- **Chave:** IdAtividade + IdCapacidade
- **Origem:** Planos de aula

| Coluna | Tipo | Descrição |
|---|---|---|
| IdAtividade | Texto | Atividade |
| IdCapacidade | Texto | Capacidade |

## CriterioCapacidade

- **Granularidade:** Uma capacidade verificada por um critério
- **Chave:** IdCriterio + IdCapacidade
- **Origem:** Planos de ensino

| Coluna | Tipo | Descrição |
|---|---|---|
| IdCriterio | Texto | Critério |
| IdCapacidade | Texto | Capacidade |

## RefCargaHorariaPlano

- **Granularidade:** Horas de uma UC em um semestre de uma variante
- **Chave:** Variante + IdUC + Semestre
- **Origem:** Plano de Curso p. 23 e 24

| Coluna | Tipo | Descrição |
|---|---|---|
| Variante | Texto | 3S ou 4S |
| IdUC | Texto | UC |
| Semestre | Inteiro | Semestre |
| HorasPresenciais | Decimal | Horas presenciais |
| HorasNaoPresenciais | Decimal | Horas não presenciais |
| Fonte | Texto | Página |

## RefPerfilProfissional

- **Granularidade:** Um elemento do perfil (função, subfunção ou padrão)
- **Chave:** Codigo
- **Origem:** Plano de Curso p. 13-17

| Coluna | Tipo | Descrição |
|---|---|---|
| Nivel | Texto | Função, Subfunção ou Padrão de desempenho |
| Codigo | Texto | Código |
| Funcao | Texto | Função |
| CodigoPai | Texto | Subfunção do padrão |
| Texto | Texto | Texto oficial |
| Pagina | Inteiro | Página |

## UCSubfuncao

- **Granularidade:** Uma relação proposta entre UC e subfunção
- **Chave:** IdUC + Subfuncao
- **Origem:** Proposta da equipe — aguardando validação

| Coluna | Tipo | Descrição |
|---|---|---|
| IdUC | Texto | UC |
| Subfuncao | Texto | Subfunção do perfil |
| Justificativa | Texto | Motivo |
| Situacao | Texto | Aguardando validação |

## Divergencias

- **Granularidade:** Uma divergência registrada
- **Chave:** Id
- **Origem:** Análise curricular

| Coluna | Tipo | Descrição |
|---|---|---|
| Id | Texto | DIV-nn |
| Tema | Texto | Tema |
| Descricao | Texto | Descrição |
| Fontes | Texto | Páginas |
| Impacto | Texto | Impacto |
| Encaminhamento | Texto | Proposta |
| Situacao | Texto | Situação |

## Pendencias

- **Granularidade:** Uma informação pendente
- **Chave:** Id
- **Origem:** Análise curricular

| Coluna | Tipo | Descrição |
|---|---|---|
| Id | Texto | PEN-nn |
| Informacao | Texto | Informação |
| NecessariaPara | Texto | Uso |
| QuemFornece | Texto | Responsável |
| ImpactoSeFaltar | Texto | Impacto |
| Situacao | Texto | Pendente ou Recebida |

## HistoricoAlteracoes

- **Granularidade:** Uma alteração relevante
- **Chave:** IdAlteracao
- **Origem:** 09_Historico_de_Alteracoes

| Coluna | Tipo | Descrição |
|---|---|---|
| IdAlteracao | Texto | ALT-nnnn |
| Data | Data | Data |
| Item | Texto | Arquivo ou item |
| Alteracao | Texto | O que mudou |
| Motivo | Texto | Por quê |
| Responsavel | Texto | Quem |
| Versao | Texto | Versão |

## FatoPlanejamentoAulas (do cronograma, aba Cronograma_Original)

- **Granularidade:** um encontro presencial ou um bloco não presencial (UC × semestre)
- **Chave:** CodigoAula (ex.: LOG-A001; SO-NP1)
- **Origem:** tbCronogramaOriginal3S (ou 4S) em 02_Calendario_e_Cronograma

## FatoExecucaoAulas (do cronograma, aba Cronograma_Atualizado)

- **Granularidade:** uma aula ou bloco; execução registrada pelo docente
- **Chave:** CodigoAula
- **Origem:** tbCronogramaAtualizado3S (ou 4S)

## DimAula e DimCalendario (criadas no Power Query)

- **DimAula:** uma linha por CodigoAula do cronograma atualizado.
- **DimCalendario:** um dia de 2027 a 2028, com os dias não letivos da tabela tbNaoLetivo.