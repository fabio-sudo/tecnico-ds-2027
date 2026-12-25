# Modelo de dados do painel de planejamento

**Situação:** proposta para validação (entrega 1, item 8).
- **Fontes em Excel:** geradas e conferidas por script.
- **Modelo:** montado em 15/12/2026 no projeto `../Dashboard/Painel_Planejamento_DS.pbip`, gerado por `_fontes/gerar_pbip.py`. Inclui as consultas Power Query, os relacionamentos e as medidas DAX.
- **Teste:** executado no Power BI Desktop 2.160.1233.0. Os resultados estão em `../Dashboard/Verificacao_PBIP_2026-12-15.md`.
- **Pendente:** a validação pedagógica cabe ao responsável.

## 1. Fontes

| Arquivo | Conteúdo | Quem edita |
|---|---|---|
| `07_Power_BI/Base_de_Dados/Base_Planejamento_DS.xlsx` | Dimensões, associações, materiais, validação, avaliações, referência, divergências, pendências, histórico | Docente (colunas em amarelo) |
| `02_Calendario_e_Cronograma/Cronograma_Mestre_DS_3S_225min.xlsx` | `tbCronogramaOriginal3S` (linha de base), `tbCronogramaAtualizado3S` (execução), `tbNaoLetivo` | Docente (aba Cronograma_Atualizado) |
| `02_Calendario_e_Cronograma/Cronograma_Alternativo_DS_4S_180min.xlsx` | Mesma estrutura, sufixo `4S` | Usar se a turma for de 4 semestres |

As tabelas são lidas pelo nome (`Excel.Workbook` + `Kind = "Table"`). Por isso a posição da tabela na aba pode mudar sem quebrar a consulta. Para trocar de variante, altere os parâmetros `CaminhoCronograma` e `Variante`.

**Migração para SQL Server.** Cada tabela tem chave explícita e tipos definidos no dicionário, então pode virar uma tabela SQL com o mesmo nome. Basta trocar `fnTabelaBase` e `fnTabelaCronograma` por `Sql.Database(...)`. Isso faz parte da sistematização e depende de autorização.

## 2. Tabelas e granularidade

| Tabela | Tipo | Granularidade | Chave |
|---|---|---|---|
| DimCurso | Dimensão | o curso | IdCurso |
| DimModulo | Dimensão | módulo | IdModulo |
| DimUnidadeCurricular | Dimensão | UC | IdUC |
| DimCapacidade | Dimensão | capacidade de uma UC | IdCapacidade |
| DimConhecimento | Dimensão | item de conhecimento | IdConhecimento |
| DimSituacaoAprendizagem | Dimensão | SA | IdSA |
| DimCriterio | Dimensão | critério de uma SA | IdCriterio |
| DimTecnologia | Dimensão | tecnologia | IdTecnologia |
| DimStatus → DimStatusProducao, DimStatusExecucao | Dimensão | status de um tipo | Status (único por tipo) |
| DimTipoMaterial | Dimensão | tipo de material | IdTipoMaterial |
| DimCalendario (Power Query) | Dimensão | dia de 2027 a 2028 | Data |
| DimAula (Power Query) | Dimensão | aula ou bloco não presencial | CodigoAula |
| FatoPlanejamentoAulas | Fato | encontro planejado (linha de base) | CodigoAula |
| FatoExecucaoAulas | Fato | aula no plano vigente e sua execução | CodigoAula |
| FatoAtividades | Fato | atividade de uma aula | IdAtividade |
| FatoMateriais | Fato | tipo de material × aula presencial | IdMaterial |
| FatoValidacao | Fato | registro de validação (histórico) | IdValidacao |
| FatoAvaliacoes | Fato | resultado de um aluno em um critério (vazia) | IdRegistro |
| AulaCapacidade, AulaConhecimento, AulaSituacaoAprendizagem, AtividadeCapacidade, CriterioCapacidade | Associação | par de chaves | chave composta |
| RefCargaHorariaPlano, RefPerfilProfissional, UCSubfuncao, Divergencias, Pendencias, HistoricoAlteracoes | Referência | ver dicionário | ver dicionário |

O detalhe de cada coluna está em `Dicionario_de_Dados.md` e na aba `Dicionario` da base.

## 3. Relacionamentos

São 22 relacionamentos. Todos são um-para-muitos, ativos e com filtro em direção única (da dimensão para o fato).

| Lado 1 | Lado * | Ativo | Observação |
|---|---|---|---|
| DimModulo[IdModulo] | DimUnidadeCurricular[IdModulo] | Sim | |
| DimUnidadeCurricular[IdUC] | DimAula[IdUC] | Sim | |
| DimUnidadeCurricular[IdUC] | DimCapacidade[IdUC] | Sim | |
| DimUnidadeCurricular[IdUC] | DimConhecimento[IdUC] | Sim | |
| DimUnidadeCurricular[IdUC] | DimSituacaoAprendizagem[IdUC] | Sim | |
| DimUnidadeCurricular[IdUC] | RefCargaHorariaPlano[IdUC] | Sim | Fonte das horas oficiais (por variante e semestre) |
| DimUnidadeCurricular[IdUC] | UCSubfuncao[IdUC] | Sim | |
| DimAula[CodigoAula] | FatoPlanejamentoAulas[CodigoAula] | Sim | |
| DimAula[CodigoAula] | FatoExecucaoAulas[CodigoAula] | Sim | |
| DimAula[CodigoAula] | FatoMateriais[CodigoAula] | Sim | |
| DimAula[CodigoAula] | FatoAtividades[CodigoAula] | Sim | |
| DimAula[CodigoAula] | AulaCapacidade, AulaConhecimento, AulaSituacaoAprendizagem [CodigoAula] | Sim | |
| FatoAtividades[IdAtividade] | AtividadeCapacidade[IdAtividade] | Sim | |
| DimCriterio[IdCriterio] | CriterioCapacidade[IdCriterio] | Sim | |
| DimCriterio[IdCriterio] | FatoAvaliacoes[IdCriterio] | Sim | |
| DimCapacidade[IdCapacidade] | FatoAvaliacoes[IdCapacidade] | Sim | |
| DimCalendario[Data] | FatoPlanejamentoAulas[DataReferencia] | Sim | Marcar DimCalendario como tabela de datas |
| DimTipoMaterial[IdTipoMaterial] | FatoMateriais[IdTipoMaterial] | Sim | |
| DimStatusProducao[Status] | FatoMateriais[StatusProducao] | Sim | |
| DimStatusExecucao[Status] | FatoExecucaoAulas[StatusExecucao] | Sim | |

**Ligações por `TREATAS`, sem relacionamento.**
- `FatoValidacao` não se liga a `DimAula`. As linhas de entregas e SAs não têm aula, e o relacionamento criaria um membro "(Em branco)" e violação de integridade. A medida `UCs com Plano Aprovado` usa `TREATAS ( VALUES ( DimAula[CodigoAula] ), FatoValidacao[CodigoAula] )`.
- `FatoExecucaoAulas[DataRealizada]` não se liga ao calendário, pelo mesmo motivo: fica vazia até a aula acontecer. As medidas por data de realização usam `TREATAS ( VALUES ( DimCalendario[Data] ), FatoExecucaoAulas[DataRealizada] )`. São elas `Horas Ministradas por Data` e `Aulas Realizadas por Data`.

Essas duas ligações estavam previstas como relacionamentos na versão anterior deste documento. Foram trocadas durante o teste de 15/12/2026.

**Associações sem relacionamento com DimCapacidade, DimConhecimento e DimSituacaoAprendizagem.** Se `AulaCapacidade` também se ligasse a `DimCapacidade`, haveria dois caminhos de `DimUnidadeCurricular` até ela: um por `DimAula` e outro por `DimCapacidade`. O Power BI recusa caminhos ambíguos. Por isso as medidas de cobertura usam `TREATAS ( VALUES ( DimCapacidade[IdCapacidade] ), AulaCapacidade[IdCapacidade] )`, e o mesmo vale para conhecimentos e SAs. O resultado é o mesmo de um relacionamento, sem ambiguidade.

## 4. Como o modelo evita contar horas duas vezes

- Cada tipo de hora tem uma única tabela de origem:
  - oficiais: RefCargaHorariaPlano, filtrada pela variante do cronograma (parâmetro `Variante`) e pelo semestre (PC p. 23);
  - planejadas: FatoPlanejamentoAulas;
  - ministradas: FatoExecucaoAulas.
- As associações não carregam horas.
- As colunas de horas acumuladas do Excel não são importadas. O acumulado é calculado por medida.
- As horas não presenciais ficam em um único registro por UC e semestre (`<UC>-NPn`), com `Modalidade = "Não presencial"`. Para contar só encontros, filtre `Modalidade = "Presencial"`.

## 5. Regras de validação

| Regra | Descrição | Onde é verificada |
|---|---|---|
| R01 | A soma das horas planejadas de cada UC é igual à carga oficial | Aba `Validacao_CH` do cronograma; medida `Diferença CH Planejada x Oficial` |
| R02 | A soma de todas as UCs é 1.200 h | `Validacao_CH`; medida `Horas Planejadas` |
| R03 | `CodigoAula` é único em cada tabela do cronograma | Script gerador; no Power BI, relacionamento 1:* com DimAula |
| R04 | Toda capacidade e todo conhecimento das associações existem na ementa | Script `gerar_powerbi.py` (integridade conferida) |
| R05 | Toda aula das associações existe no cronograma | Script `gerar_powerbi.py` |
| R06 | `HorasRealizadas` fica entre 0 e a duração do encontro | Validação de dados do Excel (Cronograma_Atualizado) |
| R07 | Os status pertencem às listas oficiais (produção e execução) | Validação de dados do Excel; relacionamento com DimStatus* |
| R08 | Status "Aprovado" exige `Responsavel` e `DataValidacao` | Medida `Aprovações sem Responsável` (deve ser 0) |
| R09 | `DataRealizada` não pode ser posterior à data de referência | Medida `Execuções com Data Futura` (deve ser 0) |
| R10 | Material marcado `Aplicavel = "Não"` deve ter justificativa em `Observacao` | Revisão do docente (página Validação) |
| R11 | O status de produção não se confunde com o de execução | Colunas e dimensões separadas (DimStatusProducao × DimStatusExecucao) |

## 6. Resultados esperados (conferidos no Power BI em 15/12/2026)

Todos os valores abaixo foram obtidos por consulta DAX no modelo carregado e conferem com o esperado. O detalhamento está em `../Dashboard/Verificacao_PBIP_2026-12-15.md`. Os valores depois do plano de Back-End estão em `../Dashboard/Verificacao_PBIP_2026-12-24.md`.

| Medida (sem filtros) | Valor esperado | Fonte |
|---|---|---|
| Horas Oficiais | 1.200 | PC p. 4 e p. 22 |
| Horas Planejadas | 1.200 | Cronograma mestre (Validacao_CH = OK) |
| Aulas Planejadas | 300 (3S) | 100 encontros por semestre |
| Capacidades Previstas | 164 | Ementas (113 básicas ou técnicas e 51 socioemocionais) |
| Conhecimentos Previstos | 700 | Ementas |
| Capacidades Contempladas | 18 em 15/12/2026 (LOG); 36 desde 24/12/2026 (LOG e BE, 100% das duas) | Planos de ensino aprovados |
| Materiais Previstos | 2.700 em 15/12/2026; 2.698 desde a produção de LOG | 300 aulas × 9 tipos, menos os que não se aplicam |
| Registros de Avaliação | 0 | Sem dados de alunos |
