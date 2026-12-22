# Painel de planejamento no Power BI Desktop: especificação e montagem

**Situação (15/12/2026).** O painel existe como projeto do Power BI (`Painel_Planejamento_DS.pbip`, nesta pasta).
- **Como foi gerado.** Pelo script `_fontes/gerar_pbip.py`, a partir das definições de `_fontes/gerar_powerbi.py`.
- **Onde foi testado.** Power BI Desktop da Microsoft Store, versão 2.160.1233.0, neste computador.
- **O que foi feito no teste:**
  - o projeto abriu sem erros;
  - os dados foram atualizados;
  - as 8 páginas foram conferidas visualmente;
  - as medidas foram conferidas por consultas DAX.

O resultado está em `Verificacao_PBIP_2026-12-15.md`.

O painel continua sendo uma **proposta para validação**: a aprovação pedagógica cabe ao responsável. Todos os visuais são nativos do Power BI, sem visuais personalizados do AppSource. As seções 1 e 2 abaixo são a especificação original. A seção 3 lista onde o projeto gerado difere dela.

## 1. Layout

- **Tela.** 1280 × 720, fundo `#F2F4F7` (vem do tema `Tema_Visual/Tema_Planejamento_DS.json`).
- **Navegação lateral.** Faixa azul `#0B4F9C` de 190 px à esquerda, com a sigla do curso, o *Navegador de páginas* (Inserir > Botões > Navegador > Navegador de páginas) na vertical e, abaixo, a data de atualização (`[Data de Referência]`) e a variante do cronograma.
- **Cabeçalho.** Faixa de 56 px com o título da página e os segmentadores de uso comum (Semestre, UC).
- **Identidade.** As cores são *inspiradas* no SENAI: azul, branco e neutros. Não se usa logotipo nem a identidade visual oficial sem a autorização da unidade.
- **Ícones.** Usar os ícones nativos dos botões do Power BI.
- **Tooltips.** Uma página de dica de ferramenta "Dica — Aula", de 320 × 240, com tema, SA, capacidades e status da aula.
- **Formatação condicional.**
  - Verde `#1B998B`: dentro do previsto ou aprovado.
  - Âmbar `#F2A900`: aguardando ou em revisão.
  - Vermelho `#C0392B`: atrasado, divergente ou necessita ajustes.

## 2. Páginas

### Página 1 — Visão geral do curso

- **Cartões:**
  - Horas Oficiais
  - Horas Planejadas
  - Horas Ministradas
  - Saldo de Horas
  - % Execução
  - Aulas Planejadas
  - Aulas Realizadas
  - Aulas Pendentes
  - Aulas Atrasadas
  - UCs Concluídas
  - UCs em Andamento
  - Materiais Produzidos
  - Materiais Aprovados
- **Barras empilhadas por UC:** Horas Ministradas e Saldo de Horas, ordenadas pela ordem oficial (DimUnidadeCurricular[Ordem]).
- **Linha por semana (DimCalendario[InicioSemana]):** horas planejadas acumuladas e horas ministradas acumuladas.

### Página 2 — Cronograma de aulas

- **Gantt nativo.**
  - Matriz com linhas `DimUnidadeCurricular[IdUC]` e colunas `DimCalendario[InicioSemana]`.
  - Valor: `Aulas Planejadas`, com fundo por formatação condicional (sem número).
  - Uma segunda matriz igual com `Aulas Realizadas` para comparar.
- **Calendário mensal.** Matriz com linhas = semana do mês, colunas = `DimCalendario[DiaSemana]` (segunda a sexta), valor = primeiro `IdUC` do dia, mais o segmentador de `AnoMes`. Dias não letivos aparecem em cinza (`EhNaoLetivo`).
- **Planejado × realizado.** Colunas por semana.
- **Tabelas:**
  - Próximas aulas: as 10 primeiras com `DataPrevistaAtual >= [Data de Referência]`.
  - Aulas atrasadas.
  - Aulas reprogramadas (com `MotivoAlteracao`).
- **Segmentadores:** Semestre, período (`DimCalendario[Data]`), UC, `StatusExecucao`.
- **Detalhe da aula.** Uma página de detalhamento oculta, "Detalhe da aula", com campo `DimAula[CodigoAula]`. Ela mostra:
  - tema e SA;
  - as atividades (FatoAtividades);
  - as capacidades, numa tabela de DimCapacidade filtrada por `TREATAS` com uma medida "Vinculada" = 1;
  - os conhecimentos;
  - os materiais e seus status;
  - o caminho da pasta da aula, em `CaminhoMaterial`.

### Página 3 — Unidades curriculares

- **Tabela por UC:**
  - Horas Oficiais
  - Horas Planejadas
  - Diferença CH Planejada x Oficial (vermelho se ≠ 0)
  - Horas Ministradas
  - Saldo de Horas
  - % Execução (barra de dados)
  - Aulas Planejadas
  - quantidade de atividades: `COUNTROWS(FatoAtividades)`
  - quantidade de SAs: `COUNTROWS(DimSituacaoAprendizagem)`
  - `StatusPlanoEnsino`
- **Barras horizontais:** % Execução por UC.
- **Cartão de divergências:** número de UCs com diferença ≠ 0. Deve ser 0.

### Página 4 — Aderência à MSEP

- **Cartões:**
  - Capacidades Previstas
  - Capacidades Contempladas
  - Capacidades Trabalhadas
  - Capacidades Avaliadas
  - Capacidades sem Cobertura
  - Conhecimentos Previstos
  - Conhecimentos Contemplados
  - % Cobertura Curricular
  - SAs elaboradas
- **Matriz de rastreabilidade.**
  - Linhas: `DimCapacidade[IdCapacidade]` e `[Capacidade]`.
  - Colunas: `DimAula[CodigoAula]` (filtrada por UC).
  - Valor: medida "Vínculo", igual a `COUNTROWS` de AulaCapacidade com `TREATAS`; ícone ✓ por formatação condicional.
- **Tabela de critérios e instrumentos:** DimCriterio com IdSA, tipo (dicotômico ou gradual) e instrumentos.
- **Rosca:** capacidades por Tipo (Básica, Técnica, Socioemocional) e por situação de cobertura.

### Página 5 — Materiais didáticos

- **Cartões:**
  - Aulas com Material Completo
  - aulas sem material: aulas cujo `Materiais Produzidos` = 0
  - Materiais Produzidos
  - Materiais Aprovados
  - % Materiais Completos
- **Matriz:** UC × `DimTipoMaterial[TipoMaterial]`, com contagem por `StatusProducao` e cores do status. Os tipos já distinguem apostilas (Material teórico), apresentações, atividades e gabaritos.
- **Barras empilhadas:** materiais por status de produção, na ordem de `DimStatusProducao[Ordem]`.
- **Tabela de revisões pendentes:** materiais com status "Em revisão", "Aguardando validação" e "Necessita ajustes".

### Página 6 — Avaliação da aprendizagem (estrutura)

- **Aviso fixo:** "Sem dados de alunos nesta etapa. Os visuais exibem resultados apenas quando houver registros reais em FatoAvaliacoes."
- **Visuais preparados:**
  - Desempenho por capacidade: % Critérios Atingidos por DimCapacidade.
  - Resultados por SA e critério.
  - Evolução por data.
  - Recuperações: contagem de `Recuperacao = "Sim"`.
  - Capacidades que precisam de reforço: % Critérios Atingidos abaixo do limite definido pela unidade. O limite depende do Regimento (PEN-04).
- **Regra de privacidade:** usar só `CodigoAluno` anônimo. Nomes de alunos não entram na base.

### Página 7 — Validação pedagógica

- **Cartões:**
  - Itens Aguardando Validação
  - Aulas Validadas
  - Itens com Ajustes
  - % Aulas Validadas
  - Última Revisão
  - Aprovações sem Responsável (deve ser 0)
  - Execuções com Data Futura (deve ser 0)
- **Tabela de validação:** registros vigentes (`Vigente = TRUE`), com tipo, item, responsável, data e status.
- **Tabelas de apoio:**
  - Pendências (Situacao = "Pendente")
  - Divergências
  - Histórico de alterações, ordenado por data, da mais recente para a mais antiga
- **UCs revisadas:** contagem de UCs com `StatusPlanoEnsino = "Aprovado"`.

## 3. Projeto gerado e diferenças em relação à especificação

### 3.1 Como abrir

1. **Abrir.** Abra `Painel_Planejamento_DS.pbip` no Power BI Desktop.
2. **Atualizar.** Na primeira abertura aparece o aviso "Algumas das tabelas estão incompletas ou não têm dados". Clique em *Atualizar agora* ou em *Página Inicial > Atualizar*. Isso acontece porque o projeto é gerado sem cache de dados.
3. **Se a pasta mudar de lugar:**
   - **Por que importa.** Os parâmetros `CaminhoBase` e `CaminhoCronograma` guardam o caminho completo das planilhas `Base_de_Dados/Base_Planejamento_DS.xlsx` e `02_Calendario_e_Cronograma/Cronograma_Mestre_DS_3S_225min.xlsx`.
   - **O que fazer.** Ajuste os dois em *Transformar dados > Editar parâmetros* ou rode de novo `gerar_pbip.py`.
   - **Variante.** O parâmetro `Variante` vale `3S`, a variante adotada em 15/12/2026.
4. **Salvar.** Salvar no Desktop grava o cache dos dados na subpasta `.pbi` do modelo. Rodar `gerar_pbip.py` de novo **recria o projeto e descarta ajustes feitos à mão no Desktop**: alterações duradouras devem ir para o script.

### 3.2 Conteúdo

**Modelo:**
- 31 tabelas.
- 68 medidas em `_Medidas`, organizadas em pastas de exibição.
- 22 relacionamentos, todos ativos, muitos-para-um, com filtro em direção única.
- Data/hora automática desligada.

**Relatório:**
- 8 páginas e 90 visuais.
- Tema `Tema_Planejamento_DS.json` sobre o tema base Fluent 2.

**Páginas longas, com rolagem (ajuste à largura):**
- Cronograma, com 1570 px;
- Aderência à MSEP, com 1000 px;
- Validação, com 1110 px.

**Cartões e faixa lateral.** Os cartões mostram o valor completo, sem a abreviação "Mil" (horas com 1 casa decimal). A faixa lateral traz a data de referência e a variante. Ela avisa ainda que não há dados de alunos e que as datas são simuladas (PEN-01).

### 3.3 Diferenças em relação às seções 1 e 2

| Especificado | No projeto gerado | Motivo |
|---|---|---|
| Página "Detalhe da aula" oculta, por detalhamento (drill-through) | Página visível com segmentador de aula (seleção única, inicia em LOG-A001) | Funciona sem clique-direito e pode ser conferida em segundo plano; o detalhamento pode ser acrescentado depois |
| Página de dica de ferramenta "Dica — Aula" | Não criada | Fica para a próxima revisão do painel |
| Segmentador de período (`DimCalendario[Data]`) no cronograma | Segmentadores de semestre, UC, status de execução e mês do calendário | O segmentador de mês afeta **só** o calendário; os demais filtram a página toda |
| Calendário com "primeiro IdUC do dia" | Dia do mês + todas as UCs do dia; dia não letivo mostra o motivo (até 16 caracteres) em cinza | Mais informativo |
| Segunda matriz do Gantt com `Aulas Realizadas` | Usa `Aulas Realizadas por Data` (data de realização) | Mostra quando a aula ocorreu, não quando estava prevista |
| Diferença em vermelho e % de execução com barra de dados na tabela por UC | Sem formatação condicional na tabela; há cartão "Diverg. de CH" e gráfico de colunas de % de execução | Fica para a próxima revisão |
| Cores verde/âmbar/vermelho por status | Aplicadas só ao Gantt (azul) e ao calendário (cinza/azul-claro) | Fica para a próxima revisão |
| Rosca de capacidades por tipo e cobertura | Barras empilhadas por tipo e situação de cobertura | Leitura mais precisa com três tipos e duas situações |
| Matriz de materiais UC × tipo | Matriz tipo × status de produção e colunas empilhadas UC × status | Mostra o andamento da produção, que é a pergunta da página |
| Linhas da matriz de rastreabilidade com `IdCapacidade` e texto da capacidade | Só `IdCapacidade` (o texto está na página de detalhe) | Mantém a matriz legível |
| Faixa lateral de 190 px | 180 px | Ajuste de layout |

### 3.4 Ajustes do modelo feitos durante o teste

- **Coluna `DimCapacidade[SituacaoCobertura]`.** Estava com erro porque usava `id` como nome de variável DAX. Corrigida para `vCapacidade`.
- **Relacionamentos `DimAula → FatoValidacao` e `DimCalendario → FatoExecucaoAulas[DataRealizada]`.** Foram removidos por dois motivos:
  - as linhas de validação sem aula (entregas e SAs) e as datas realizadas vazias geravam violação de integridade referencial e um membro "(Em branco)" nos visuais;
  - as medidas que dependiam deles passaram a usar `TREATAS`, com o mesmo resultado.
- **Duas medidas novas para a página de detalhe:** `Data Prevista` e `Situação da Execução`. Tabelas que misturavam colunas de `DimAula` e `FatoExecucaoAulas` sem medida produziam produto cartesiano.

## 4. Rotina de atualização

1. **Execução:** o docente registra no `Cronograma_Atualizado` a data realizada, as horas realizadas, o status e as observações.
2. **Produção e validação:** atualiza `FatoMateriais` (status de produção) e `FatoValidacao` (novo registro a cada parecer; o registro mais recente de cada item é o vigente).
3. **Atualizar no Power BI:** *Página Inicial > Atualizar*.
4. **Conferir a página 7:** as duas medidas de regra (R08 e R09) devem ser 0.
