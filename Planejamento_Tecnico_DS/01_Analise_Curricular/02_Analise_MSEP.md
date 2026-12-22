# Análise das exigências pedagógicas da MSEP

**Documento:** *Metodologia SENAI de Educação Profissional* (SENAI/DN, 2019), capítulo 3, "Prática Pedagógica". Cito a página impressa, que é a página do PDF menos 1.
**Situação:** aguardando validação. Esta análise separa o que a MSEP **exige ou orienta** de como o projeto **propõe** aplicar.

## 1. Níveis de planejamento (3.2.1, p. 108-113)

A MSEP organiza o planejamento em cascata: **Plano de Curso → Plano de Ensino da UC → Situações de Aprendizagem → Planos de Aula** (3.2.1.1, p. 109-111).

- **Plano de Curso (3.2.1.2, p. 112).** É o documento oficial e não é alterado pelo docente.
- **Plano de Ensino (3.2.1.3, p. 112).** Cada UC tem o seu, elaborado pelo docente a partir da ementa.
- **Situações de Aprendizagem (3.2.1.4, p. 113).** São o centro do planejamento. O Plano de Curso as chama de "fio condutor" (PC p. 27).

**Como o projeto aplica:**

- A pasta `04_Unidades_Curriculares_AULAS/<UC>/` segue os mesmos níveis: `Plano_de_Ensino/`, `Situacoes_de_Aprendizagem/` e `Aula_nnn/`.
- Nenhuma capacidade, conhecimento ou carga horária do Plano de Curso é alterada. As propostas da equipe ficam marcadas como "Proposta".

## 2. Estratégias de aprendizagem desafiadoras (3.2.1.4, p. 113-120)

A MSEP define quatro estratégias desafiadoras e diz que toda SA deve se apoiar em uma delas:

| Estratégia | Páginas | O que caracteriza | Uso proposto |
|---|---|---|---|
| Situação-problema | p. 116 | Problema do mundo do trabalho, sem solução única pronta, que mobiliza as capacidades da UC | LOG-SA1 e LOG-SA2; SAs de SO, RED e BD |
| Estudo de caso | p. 116-117 | Caso real ou realista **já resolvido**, que os alunos analisam, criticam e comparam com alternativas | LOG-SA4; casos de falha em TST |
| Projeto | p. 118 | Produto com etapas, prazos e entregas parciais | LOG-SA3; BE, FE, MOB; Projeto Integrador |
| Pesquisa aplicada | p. 114-115 | Investigação orientada que gera uma resposta técnica a uma necessidade | Comparação de tecnologias (BD relacional × não relacional, React × Angular) |

O **projeto integrador** (p. 119-120) integra capacidades de várias UCs em um produto. Ele não substitui as SAs de cada UC. O projeto aplica isso em `05_Projeto_Integrador`: o sistema evolui pelas UCs, mas também há desafios independentes, conforme o briefing.

**Componentes obrigatórios de uma SA** (p. 113 e Etapa 2 c, p. 138):

- **Contextualização.** Situação profissional verossímil, ligada ao perfil (p. 138).
- **Desafio.** O que o aluno deve fazer, com o resultado esperado.
- **Capacidades e conhecimentos** selecionados da ementa.
- **Critérios e instrumentos** de avaliação.

O briefing amplia esses componentes para 18 campos. Todos os 18 estão em cada SA de LOG.

## 3. Estratégias de ensino (p. 120-125)

O catálogo da MSEP inclui:

- exposição dialogada;
- atividade prática;
- trabalho em grupo;
- dinâmica de grupo;
- visita técnica;
- ensaio tecnológico;
- *workshop*;
- seminário;
- painel temático;
- gameficação;
- sala de aula invertida;
- *design thinking*.

O projeto registra, para cada aula, a estratégia de ensino ao lado da estratégia desafiadora da SA. As duas não se confundem: a estratégia de ensino organiza a aula, e a estratégia desafiadora organiza a SA.

## 4. Avaliação da aprendizagem (p. 125-133 e 153-158)

### 4.1 Funções (p. 125)

| Função | Para que serve | No projeto |
|---|---|---|
| Diagnóstica | Conhecer o que a turma já sabe, no início | Aula 1 de cada UC |
| Formativa | Acompanhar e corrigir o rumo durante a SA | Todas as aulas, com devolutiva |
| Somativa | Verificar se as capacidades foram desenvolvidas ao fim da SA | Aula de entrega de cada SA |

### 4.2 Instrumentos (p. 126-129)

A MSEP lista:

- fichas de observação;
- relatórios;
- portfólios;
- provas objetivas;
- provas de respostas construídas;
- provas práticas;
- autoavaliação.

Todo instrumento deve ter **validade, fidedignidade e viabilidade**. No projeto, cada SA indica os seus instrumentos e as evidências que eles produzem.

### 4.3 Critérios (p. 129-133)

**Atributos de um critério:** mensuração, objetividade, granularidade e transparência.

**Processo e produto.** O critério pode avaliar o processo ou o produto.

**Tipos de critério:**

| Tipo | Como funciona | Instrumento |
|---|---|---|
| Dicotômico | Atende ou não atende | Escala de cotejo / lista de verificação |
| Gradual | Níveis de desempenho, de preferência em número par, de 3 a 5 | Rubrica |

**No projeto:**

- Os critérios técnicos são, na maioria, dicotômicos e ligados a capacidades identificadas, como LOG-CB04.
- As capacidades socioemocionais e a qualidade de código usam rubricas de 4 níveis.
- Cada critério tem um código (ex.: LOG-SA2-CR03) e entra na matriz de rastreabilidade e no Power BI (`DimCriterio`, `CriterioCapacidade`).

### 4.4 Menção, recuperação e devolutiva (p. 153-158)

A MSEP mostra como transformar o desempenho nos critérios em menção ou nota (p. 154-157):

- No critério gradual, o nível 1 vale zero e o nível mais alto vale o máximo.
- A soma dos pesos fecha o máximo da escala.

**Pendência.** Os limites de aprovação dependem do **Regimento** da rede, e o Plano de Curso remete ao Regimento Comum (RE 20/22) e à Proposta Pedagógica da unidade (PC p. 69). Como esses documentos não foram recebidos, o projeto **não define nota mínima nem frequência mínima** (DIV-07 e PEN-04).

**Recuperação e devolutiva (p. 157-158).** A devolutiva é contínua. A recuperação pode ser:

- **contínua:** ao longo das aulas;
- **paralela:** atividades específicas para quem não atingiu os critérios.

Cada SA de LOG prevê as duas.

## 5. Elaboração do Plano de Ensino (3.2.1.5, p. 133-147)

| Etapa | Itens | Páginas | Onde está no projeto |
|---|---|---|---|
| 1. Análise prévia | a) Plano de Curso; b) UC; c) perfil da turma | p. 136 | Plano de LOG, Etapa 1. O perfil da turma está pendente (PEN-07) e vem do diagnóstico da aula 1 |
| 2. Estruturação | a) capacidades e conhecimentos; b) estratégia desafiadora | p. 137 | Tabela das SAs no plano de LOG |
| | c) contextualização e desafio | p. 138 | Campos 9 e 10 de cada SA |
| | d) estratégias de ensino | p. 139 | Coluna "Estratégias de ensino" da tabela de aulas |
| | e) recursos e ambientes | p. 140 | Campo 12 de cada SA; ambiente da ementa (PC p. 30) |
| | f) critérios de avaliação | p. 141 | Campo 14 de cada SA |
| | g) instrumentos; h) planos de aula | p. 142 | Campo 15; tabela de aulas e, depois, `Aula_nnn/Plano_de_Aula.md` |
| 3. Validação | Validação pelas coordenações técnica e pedagógica | p. 144 | `08_Validacao_Pedagogica`; status "Aguardando validação" |

O exemplo da MSEP (p. 144-147) mostra o plano de aula com capacidades, conhecimentos, estratégias, recursos e avaliação. A MSEP aceita planos de aula por aula ou por conjunto de aulas (p. 147). O briefing pede **um plano por aula**, com as seções A a I.

## 6. Execução (3.2.2, p. 150-158)

- **Apresentar o plano à turma** no início da UC (3.2.2.1, p. 150). Isso entra na aula 1 de LOG.
- **Ajustar o planejamento** às características da turma e de cada aluno (3.2.2.2, p. 151), com base no diagnóstico.
- **Executar as SAs** com o docente como mediador (3.2.2.3, p. 152). As orientações ao docente de cada SA trazem perguntas de mediação.
- **Registrar a avaliação** (3.2.2.4, p. 153). Isso vai para `FatoAvaliacoes` no Power BI, quando houver dados reais.

## 7. Exigências da MSEP que o projeto verifica a cada entrega

1. A capacidade citada existe na ementa, com página. Conferido por script.
2. A SA tem estratégia desafiadora, contextualização, desafio, critérios e instrumentos.
3. Os critérios estão ligados a capacidades e são do tipo dicotômico ou gradual.
4. As funções diagnóstica, formativa e somativa estão previstas, e a recuperação também.
5. Nenhuma aula recebe "Aprovado" sem a validação das coordenações.
6. As capacidades socioemocionais da ementa são trabalhadas e avaliadas com rubrica.
