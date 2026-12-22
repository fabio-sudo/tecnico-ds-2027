# Verificação técnica do projeto Power BI — 15/12/2026

**Projeto:** `Painel_Planejamento_DS.pbip`, nesta pasta.

**Geração:** por script.
1. `_fontes/gerar_powerbi.py` gera as fontes, as consultas e as medidas.
2. `_fontes/gerar_pbip.py` gera o modelo (TMDL) e o relatório (PBIR).

**Escopo:** verificação **técnica**. Ela confere que o projeto abre, carrega os dados e calcula o esperado. **Não é a validação pedagógica**: o painel continua "Aguardando validação" do responsável.

## 1. Ambiente

- **Sistema:** Windows 11.
- **Power BI Desktop:** versão da Microsoft Store 2.160.1233.0.
- **Fontes de dados:** `07_Power_BI/Base_de_Dados/Base_Planejamento_DS.xlsx` e `02_Calendario_e_Cronograma/Cronograma_Mestre_DS_3S_225min.xlsx`.
- **Parâmetro:** `Variante` = `3S`.

## 2. Procedimento

1. **Estrutura do modelo.** A pasta `definition` do modelo foi lida pela biblioteca de serialização TMDL do próprio Power BI Desktop (`Microsoft.PowerBI.Tabular.dll`). Resultado: compatibilidade 1601, 31 tabelas, 22 relacionamentos, 6 expressões e 68 medidas, sem erro de leitura.
2. **Abertura.** O arquivo `.pbip` foi aberto no Power BI Desktop. Não apareceu nenhuma mensagem de erro de modelo nem de relatório.
3. **Atualização.** Foi feita uma atualização completa dos dados no motor local do Desktop. Ela terminou sem erros, em 5 a 30 s conforme a carga da máquina.
4. **Estado do modelo.** As visões de sistema do motor foram consultadas e não mostraram nenhuma coluna, medida ou partição com erro. Também não houve nenhuma violação de integridade referencial.
5. **Medidas.** Foram feitas consultas DAX no modelo carregado. Os resultados estão na seção 3.
6. **Páginas.** As 8 páginas foram abertas e capturadas uma a uma. Os problemas encontrados estão na seção 4.

## 3. Resultados das consultas DAX (sem filtros, variante 3S)

| Medida | Obtido | Esperado | Confere |
|---|---|---|---|
| Horas Oficiais | 1.200 | 1.200 (PC p. 4 e p. 23) | OK |
| Horas Planejadas | 1.200 | 1.200 | OK |
| Diferença CH Planejada x Oficial | 0 | 0 | OK |
| UCs com Divergência de CH | 0 | 0 | OK |
| Aulas Planejadas | 300 | 300 | OK |
| Aulas Realizadas | 0 | 0 (sem execução registrada) | OK |
| Horas Ministradas | 0 | 0 | OK |
| Capacidades Previstas | 164 | 164 | OK |
| Capacidades Contempladas | 18 | 18 (só LOG) | OK |
| Conhecimentos Previstos | 700 | 700 | OK |
| Conhecimentos Contemplados | 53 | 53 (só LOG) | OK |
| SAs Propostas | 4 | 4 (LOG) | OK |
| Atividades Planejadas | 20 | 20 (LOG) | OK |
| Materiais Previstos | 2.700 | 2.700 (300 aulas × 9 tipos) | OK |
| Materiais Aprovados | 0 | 0 | OK |
| Itens Aguardando Validação | 14 | 14 | OK |
| Aulas Validadas | 0 | 0 | OK |
| Aprovações sem Responsável (R08) | 0 | 0 | OK |
| Execuções com Data Futura (R09) | 0 | 0 | OK |
| Registros de Avaliação | 0 | 0 (sem dados de alunos) | OK |

**Conferências complementares:**
- **Por semestre:** cada um dos 3 semestres tem 400 h oficiais, 400 h planejadas e 100 encontros.
- **Por UC:** nenhuma UC tem horas planejadas diferentes das oficiais. A tabela da página "Unidades curriculares" mostra as 12 UCs com diferença 0,0.
- **Cobertura de capacidades:** 18 estão "Contempladas no planejamento" e 146 estão "Sem cobertura (UC sem plano)".
- **Filtro LOG:**
  - 75 h oficiais;
  - 20 encontros;
  - 18 capacidades previstas e 18 contempladas.
- **Aula LOG-A001:**
  - data prevista **simulada** de 01/02/2027;
  - situação "Prevista";
  - capacidades LOG-CB01 e LOG-CB09.
- **Calendário de abril de 2027:** 21/04 aparece como "Tiradentes", em cinza. Os demais dias úteis mostram as UCs do dia.
- **Totais de linhas:**
  - 306 aulas, sendo 300 encontros e 6 blocos não presenciais;
  - 731 dias de calendário;
  - 14 registros de validação;
  - 7 alterações no histórico.

## 4. Problemas encontrados no teste e corrigidos

| Problema | Correção |
|---|---|
| Coluna calculada `DimCapacidade[SituacaoCobertura]` com erro de sintaxe (variável DAX chamada `id`) | Variável renomeada para `vCapacidade` |
| Violação de integridade referencial em quatro relacionamentos e membro "(Em branco)" nos eixos | Removidos os relacionamentos `DimAula → FatoValidacao` e `DimCalendario → FatoExecucaoAulas[DataRealizada]`; medidas passaram a usar `TREATAS` |
| Cartões mostravam "1,2 Mil" | Unidade de exibição fixada em "Nenhuma" |
| Gantts vazios: o segmentador de mês (seleção única) iniciava em 2027-01 e filtrava a página inteira | Segmentador de mês passou a filtrar só o calendário e inicia em 2027-02 |
| Gantt planejado mostrava 6 das 12 UCs; tabelas com linha "Total" sem sentido | Visuais maiores; totais desligados nas tabelas |
| Calendário cortava a sexta-feira por causa de nomes longos de feriado | Motivo do dia não letivo encurtado (até 16 caracteres) |
| Página de detalhe com a identificação vazia (produto cartesiano entre `DimAula` e `FatoExecucaoAulas` e visual baixo) | Medidas novas `Data Prevista` e `Situação da Execução`; visual mais alto |
| Rótulos e valores truncados nos cartões | Rótulos mais curtos e fonte menor nas fileiras com 8 ou mais cartões |
| Gráficos de barras com 12 UCs exigiam rolagem | Trocados por gráficos de colunas |

## 5. O que **não** foi testado

- **Cliques no relatório:**
  - os botões do navegador de páginas e a escolha de valores nos segmentadores não foram acionados com o mouse;
  - cada página foi aberta diretamente pelo arquivo do projeto;
  - os filtros e seleções iniciais foram conferidos nas capturas.
- **Dados de execução:** o Gantt realizado, as horas ministradas, os atrasos e as reprogramações só foram vistos vazios, porque ainda não há aula realizada.
- **Dados de avaliação:** `FatoAvaliacoes` está vazia por decisão do briefing, sem dados de alunos. A página 6 só mostra a estrutura.
- **Variante 4S:** o parâmetro `Variante = "4S"` não foi testado. Ele exigiria apontar `CaminhoCronograma` para o cronograma 4S.
- **Salvar no Desktop:** o projeto não foi salvo a partir do Desktop. Por isso ele abre sem cache e pede "Atualizar" na primeira vez.
- **Mudança de pasta:** os parâmetros de caminho são absolutos. Se a pasta do projeto mudar de lugar, eles precisam ser ajustados ou o projeto precisa ser gerado de novo.
- **Publicação:** nada foi publicado no serviço do Power BI. A publicação está fora do escopo do briefing.
- **Desempenho:** não foi medido com volume real de dados.
