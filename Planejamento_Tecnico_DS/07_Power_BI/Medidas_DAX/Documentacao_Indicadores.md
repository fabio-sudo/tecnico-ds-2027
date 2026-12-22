# Documentação dos indicadores

Cada indicador traz numerador, denominador e regra de negócio (briefing, seção 12). As medidas estão em `Medidas.dax`. Foram executadas no Power BI Desktop em 15/12/2026, no projeto `../Dashboard/Painel_Planejamento_DS.pbip`; os valores conferidos estão em `../Dashboard/Verificacao_PBIP_2026-12-15.md`.

**Três dimensões que não se misturam:**

1. **Progresso do planejamento** — materiais, cobertura curricular e validação (FatoMateriais, AulaCapacidade, FatoValidacao).
2. **Execução das aulas** — horas e aulas ministradas (FatoExecucaoAulas).
3. **Desenvolvimento das capacidades pelos alunos** — resultados de avaliação (FatoAvaliacoes, vazia até haver dados reais).

| Pasta | Indicador | Numerador | Denominador | Regra de negócio |
|---|---|---|---|---|
| Apoio | Variante do Cronograma | — | — | Variante lida do cronograma (3S adotada em 15/12/2026). |
| Apoio | Data de Referência | — | — | Hoje, limitado ao último dia do calendário. Não muda com o filtro de data. Usada em atrasos, próximas aulas e desvio. |
| Apoio | Texto de Atualização | — | — | Rótulo da faixa lateral. |
| Horas | Horas Oficiais | Horas do quadro do Plano de Curso (presenciais + não presenciais) da variante, nas UCs e semestres do filtro | — | Fonte única: RefCargaHorariaPlano (PC p. 23 para 3S; p. 24 para 4S). Respeita o filtro de semestre. |
| Horas | Horas Planejadas | Soma de FatoPlanejamentoAulas[HorasPrevistas] | — | Linha de base (cronograma original), presencial + não presencial. |
| Horas | Horas Planejadas Atualizadas | Soma de FatoExecucaoAulas[HorasPrevistasAtual] | — | Plano vigente após reprogramações. |
| Horas | Horas Ministradas | Soma de HorasRealizadas com status Realizada ou Realizada parcialmente | — | Só conta horas registradas pelo docente; aulas futuras não entram. Zero enquanto não houver registro. |
| Horas | Horas Ministradas por Data | Horas ministradas pela data de realização | — | Liga o calendário à data de realização por TREATAS (sem relacionamento, para não criar membro em branco). |
| Horas | Saldo de Horas | [Horas Oficiais] − [Horas Ministradas] | — | Horas que faltam ministrar. |
| Horas | Horas Previstas até a Data | Horas da linha de base com DataReferencia ≤ Data de Referência | — | Quanto deveria ter sido ministrado até hoje. |
| Horas | Desvio do Cronograma (h) | [Horas Ministradas] − [Horas Previstas até a Data] | — | Negativo = atraso em horas; positivo = adiantamento. |
| Horas | Horas Planejadas Acumuladas | Horas Planejadas até o último dia do período do eixo | — | Curva da linha de base. |
| Horas | Horas Ministradas Acumuladas | Horas ministradas até o último dia do período do eixo | — | Só aparece até a Data de Referência. |
| Execução | % Execução | [Horas Ministradas] | [Horas Planejadas] | Execução sobre o total planejado no filtro. |
| Execução | % Execução até a Data | [Horas Ministradas] | [Horas Previstas até a Data] | Execução sobre o que já deveria ter ocorrido. |
| Execução | Aulas Planejadas | Linhas presenciais de FatoPlanejamentoAulas | — | Encontros presenciais da linha de base. |
| Execução | Aulas Realizadas | Aulas presenciais com status Realizada ou Realizada parcialmente | — | — |
| Execução | Aulas Realizadas por Data | Aulas realizadas pela data de realização | — | Usada no Gantt realizado (calendário ligado à data de realização por TREATAS). |
| Execução | Aulas Pendentes | [Aulas Planejadas] − [Aulas Realizadas] | — | — |
| Execução | Aulas Atrasadas | Aulas presenciais Prevista ou Reprogramada com DataPrevistaAtual < Data de Referência | — | Aula que já passou da data e não foi registrada como realizada ou não realizada. |
| Execução | Aulas Reprogramadas | Aulas com status Reprogramada | — | — |
| Execução | UCs Concluídas | UCs com Horas Ministradas ≥ carga oficial | — | — |
| Execução | UCs em Andamento | UCs com 0 < Horas Ministradas < carga oficial | — | — |
| Cronograma | Cor Gantt Planejado | — | — | Cor das células do Gantt planejado. |
| Cronograma | Cor Gantt Realizado | — | — | Cor das células do Gantt realizado. |
| Cronograma | UCs do Dia | Siglas das UCs com encontro presencial no dia | — | — |
| Cronograma | Dia no Calendário | Dia do mês e UCs do dia (ou motivo do dia não letivo) | — | Calendário mensal: só dias úteis e só quando um único dia está no contexto. |
| Cronograma | Cor do Calendário | — | — | Cinza para dia não letivo; azul-claro para dia com aula. |
| Cronograma | Data Prevista | Data prevista atual da aula (simulada até o calendário oficial, PEN-01) | — | Usada no detalhe da aula; em branco quando há mais de uma aula no contexto. |
| Execução | Situação da Execução | Status de execução registrado para a aula | — | Lido do Cronograma_Atualizado; em branco quando há mais de uma aula no contexto. |
| Cronograma | Próxima Aula | Data das 10 próximas aulas presenciais pendentes a partir da Data de Referência | — | Em branco para as demais aulas (a tabela mostra só as 10 próximas). |
| Cronograma | Atraso (dias) | Dias entre a data prevista atual e a Data de Referência, para aulas pendentes | — | — |
| Cronograma | Reprogramada para | Nova data das aulas reprogramadas | — | — |
| Cronograma | Motivo da Alteração | Motivo registrado no cronograma atualizado | — | — |
| Cobertura | Capacidades Previstas | Linhas de DimCapacidade | — | Capacidades oficiais das UCs no filtro. |
| Cobertura | Capacidades Contempladas | Capacidades distintas com pelo menos uma aula em AulaCapacidade | — | Planejamento (não indica que a aula ocorreu). |
| Cobertura | Capacidades sem Cobertura | [Capacidades Previstas] − [Capacidades Contempladas] | — | Capacidades de UCs cujo plano de ensino ainda não foi elaborado. |
| Cobertura | % Cobertura Curricular | [Capacidades Contempladas] | [Capacidades Previstas] | Cobertura do planejamento sobre as capacidades oficiais. |
| Cobertura | Capacidades Trabalhadas | Capacidades de aulas com execução registrada | — | Execução (aula ocorreu). |
| Cobertura | Capacidades Avaliadas | Capacidades com critério de avaliação em CriterioCapacidade | — | Planejamento da avaliação. |
| Cobertura | Conhecimentos Previstos | Linhas de DimConhecimento | — | — |
| Cobertura | Conhecimentos Contemplados | Conhecimentos distintos com aula em AulaConhecimento | — | — |
| Cobertura | % Cobertura de Conhecimentos | [Conhecimentos Contemplados] | [Conhecimentos Previstos] | — |
| Cobertura | SAs Propostas | Linhas de DimSituacaoAprendizagem | — | SAs elaboradas (qualquer status de produção). |
| Cobertura | Atividades Planejadas | Linhas de FatoAtividades | — | — |
| Cobertura | Vínculo Capacidade | Marca ✓ quando a capacidade está associada à aula no contexto | — | Matriz de rastreabilidade e detalhe da aula. |
| Cobertura | Vínculo Conhecimento | Marca ✓ quando o conhecimento está associado à aula no contexto | — | — |
| Materiais | Materiais Previstos | Linhas de FatoMateriais com Aplicavel = "Sim" | — | — |
| Materiais | Materiais Produzidos | Materiais aplicáveis com status diferente de Não iniciado e Em elaboração | — | — |
| Materiais | Materiais Aprovados | Materiais aplicáveis com status Aprovado | — | — |
| Materiais | % Materiais Completos | [Materiais Aprovados] | [Materiais Previstos] | Completo = aprovado pelo responsável. |
| Materiais | Aulas com Material Completo | Aulas cujos materiais aplicáveis estão todos aprovados | — | — |
| Materiais | Aulas sem Material | Aulas com materiais previstos e nenhum produzido | — | — |
| Materiais | Materiais Pendentes de Revisão | Materiais Em revisão, Aguardando validação ou Necessita ajustes | — | Em branco quando não há nenhum (a tabela só lista os pendentes). |
| Validação | Diferença CH Planejada x Oficial | [Horas Planejadas] − [Horas Oficiais] | — | Deve ser zero por UC e por semestre; diferente de zero indica divergência de carga (regra R01). |
| Validação | UCs com Divergência de CH | UCs com Diferença CH Planejada x Oficial ≠ 0 | — | Deve ser zero. |
| Validação | Aulas Validadas | Aulas com registro vigente "Aprovado" em FatoValidacao | — | Só o responsável aprova (briefing, seção 15). Filtrada pelas aulas do contexto via TREATAS. |
| Validação | % Aulas Validadas | [Aulas Validadas] | [Aulas Planejadas] | — |
| Validação | Itens Aguardando Validação | Registros vigentes com status Aguardando validação | — | — |
| Validação | Itens com Ajustes | Registros vigentes com status Necessita ajustes | — | — |
| Validação | Última Revisão | Maior DataValidacao | — | "Nenhuma" enquanto não houver parecer registrado. |
| Validação | Status Vigente | Status do registro vigente de cada item | — | A tabela de validação mostra só os registros vigentes. |
| Validação | Aprovações sem Responsável | Registros com Status Aprovado e Responsavel ou DataValidacao vazios | — | Regra R08: deve ser zero. Aprovado só com responsável e data. |
| Validação | Execuções com Data Futura | Aulas com DataRealizada posterior à Data de Referência | — | Regra R09: deve ser zero. |
| Validação | UCs com Plano Aprovado | UCs com StatusPlanoEnsino = "Aprovado" | — | — |
| Aprendizagem | Registros de Avaliação | Linhas de FatoAvaliacoes | — | Desenvolvimento das capacidades pelos alunos. Zero até haver registros reais. |
| Aprendizagem | % Critérios Atingidos | Registros com Resultado "Atingiu" | Registros de avaliação | — |
| Aprendizagem | Recuperações | Registros com Recuperacao = "Sim" | — | — |

## Regras para evitar dupla contagem de horas

- Horas oficiais vêm só de `DimUnidadeCurricular[CargaHoraria]`.
- Horas planejadas vêm só de `FatoPlanejamentoAulas` (uma linha por encontro ou bloco não presencial).
- Horas ministradas vêm só de `FatoExecucaoAulas` (uma linha por aula).
- As tabelas de associação (`AulaCapacidade`, `AulaConhecimento`, `AulaSituacaoAprendizagem`, `AtividadeCapacidade`, `CriterioCapacidade`) não têm horas: uma aula com 5 capacidades não soma 5 vezes.
- As colunas de horas acumuladas do Excel não são carregadas; o acumulado é calculado por medida.