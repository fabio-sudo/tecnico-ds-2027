# Aula 9 — Critérios e instrumentos de avaliação

**LOG-A009 · LOG-SA3 (abertura e início da etapa 1) · Status de produção: Aguardando validação (v0.1, 22/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> Esta aula tem avaliação **formativa**. O plano de ensino aprovado traz, na linha LOG-A009, a evidência "Quadro de etapas e menu funcionando" e a avaliação "Formativa". Nenhum critério da SA3 recebe registro de "atende" ou "não atende" hoje. A Etapa 1 entra no portfólio na Aula 10. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 9) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | O menu que volta, com um `while` só, sem copiar o bloco | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | — | Etapa 2 (Aula 12) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | — | Etapa 3 (Aula 14) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | — | Etapas 3 e 4 (Aulas 14 a 16) |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O repositório local, com o primeiro commit | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Primeira observação, sem nível: o registro de decisões | Ao longo da SA3; nível na Aula 16 |

As aulas das etapas são as da LOG-SA3, seção 13. A divisão da última coluna é proposta desta equipe, para validação.

## 2. Lista M1 a M6 da AT05 (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | O laço `while` no menu (LOG-CB03), a decisão do que fica dentro e fora dele (LOG-CB09) e o repositório do projeto (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Na E7, o `git log --oneline` de quem ainda não foi visto. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, sem registro de resultado na SA3. |
| **Evidência esperada** | O programa executando os testes 1 a 5; o código; as saídas do `git log --oneline` e do `git status`; as iniciais nos cartões do grupo. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "O que precisa acontecer de novo depois do 1?"; "Qual linha muda a `opcao`?". |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) para quem travou; a revisão desta tarefa antes da Etapa 1, no início da Aula 10 (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno:

1. **Execute e digite 1, 7 e 0** (M1, M2 e M3): uma resposta "em construção", o aviso de opção inválida, a despedida. O menu aparece três vezes; o cabeçalho, uma.
2. **Leia o código** (M1): as linhas do menu aparecem uma vez só, dentro do `while`.
3. **Pergunte** (M4): "O que faz este laço parar? Mostre as três peças."
4. **No Terminal**, na pasta do projeto (M5): `git log --oneline` com 1 commit e `git status` com `working tree clean`.
5. **No quadro do grupo** (M6): as iniciais do aluno.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| M1 | O menu volta depois do 1, do 2 e da opção inválida, e as linhas do menu aparecem uma vez só no código. | | |
| M2 | O 0 mostra a despedida, sem "Opção inválida", e o programa termina. | | |
| M3 | O cabeçalho aparece uma vez só. | | |
| M4 | O aluno mostra no código o valor de antes, a pergunta e a mudança, e diz o que faz o laço parar. | | |
| M5 | O repositório próprio, em `LOG\SA3_MonitorDeTurno`, tem 1 commit com mensagem que descreve o que foi feito, sem `bin`, `obj` nem `.vs`, e o `git status` mostra `working tree clean`. | | |
| M6 | As iniciais do aluno estão nos cartões das tarefas que ele terminou e testou. | | |

**Casos de dúvida** (proposta da v0.1, para validação):

- **O menu foi copiado e colado várias vezes, sem `while`:** M1 "ainda não", mesmo que a tela pareça certa. O LOG-SA3-CR01 pede "sem repetir blocos de código". Pergunte: "E se o usuário escolher 1 dez vezes?".
- **O 0 mostra "Opção inválida" e o programa termina** (teste real): M2 "ainda não". Falta a pergunta do 0 antes do `else`.
- **O aluno usou um valor de antes diferente de -1**, como 9: atende, se o valor não for 0. Se o valor for 1 ou 2, também funciona, porque a leitura vem antes da resposta. Peça que explique a escolha.
- **O aluno usou `do ... while` ou `while (true)` com `break`**, vistos na internet: M1 atende se o menu funciona e o aluno explica o laço (M4). Peça também a versão com `while (opcao != 0)`, que é a da turma.
- **O texto é diferente do pedido** ("Opcao errada", sem acento): atende M1 e M2 se a resposta é clara. Peça o ajuste, porque o supervisor vai ler essa tela.
- **O repositório foi criado dentro da pasta da SA1, da `LOG` ou da `Aula09`:** M5 "ainda não". Ajude o aluno a mover o projeto e a criar o repositório no lugar certo. Não apague pastas sem olhar o que há dentro.
- **Mais de 1 commit:** atende M5, se as mensagens descrevem a mudança.
- **O programa para com erro quando digitam uma letra** (`FormatException`): não conta contra nenhum item. É o comportamento esperado hoje.

## 3. AT02 — O jogo "quantas vezes?" (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB03: prever quantas voltas um laço dá, inclusive zero e "nunca para". |
| **Como será avaliado** | Em equipe, por rodadas. A cada rodada, uma equipe explica, volta por volta. |
| **Instrumento** | O placar do quadro e a tabela de respostas da equipe. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | As respostas com os dedos e as explicações. |
| **Estratégia de feedback** | Imediato, depois de cada rodada. A resposta está nas anotações do slide e no Gabarito, seção 2. |
| **Recuperação** | Contínua: a ideia com mais erros é retomada na AT03. |

O docente anota só **quais rodadas** tiveram mais equipes erradas. A 3 (zero vezes) e a 4 (`>=`) mostram quem não olha a primeira pergunta; a 6 (nunca para) mostra quem não procura a mudança.

## 4. AT04 — O quadro do grupo

Conferência rápida do quadro, ao fim da E5 (1 min por grupo). É do **grupo** e não gera registro individual.

| Item | O quadro... | Sim | Ainda não |
|---|---|---|---|
| Q1 | tem as três colunas, A fazer, Fazendo e Feito, e os nomes do grupo. | | |
| Q2 | tem as 4 etapas em ordem, com a aula da entrega. | | |
| Q3 | tem pelo menos 4 tarefas do menu, cada uma com um verbo. | | |
| Q4 | cada tarefa diz "Pronto quando...", com algo que se possa testar. | | |

Se faltar algo, devolva com uma pergunta ("como vocês vão saber que isto está pronto?"). O quadro volta a ser usado em todas as aulas até a 16 (LOG-SA3, seção 17).

## 5. Autonomia (LOG-CS04): primeira observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível. A rubrica de 4 níveis é apresentada à turma antes de ser usada.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Lê a mensagem de erro antes de chamar | AT03 e AT05 | |
| Procura no material ou no guia e diz onde procurou | AT05, registro de decisões | |
| Ajuda o colega com perguntas, sem digitar por ele | AT05 | |

Quando um aluno chamar, a primeira pergunta é: "**Onde você já procurou?**". Se ele ainda não procurou, indique a seção e volte em 3 minutos.

## 6. Devolutiva da SA2 (E1)

- Instrumento: a folha `Devolutiva_SA2.md` (e PDF), uma por aluno, preenchida **antes da aula** com o registro da SA2 (Critérios da Aula 8, seção 5). Ela vai junto com a autoavaliação da SA2, já comentada.
- O resultado é **individual**: entregue dobrado, na mão do aluno. Não leia resultados em voz alta nem mostre no projetor.
- Quem não atende algum critério faz a recuperação do compressor de ar (`../../Aula_008/Avaliacao/Recuperacao_SA2_Compressor.md`). A data depende da escola (PEN-04).

## 7. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 3 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 10 começa pela frase com mais vermelhos.

## 8. Observação das atividades de ensino (AT01, AT03, AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- acertaram a tabela da AT01 (4 perguntas e 3 leituras) e desenharam a seta que volta até a pergunta;
- encerraram e corrigiram o programa que nunca para, na AT03;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 2 da AT03, o docente refaz o `while` no projetor antes do passo 3.

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: M1 a M6 (quantos "sim") | O que falta para a Etapa 1? | Usou a AT07? | Anotação LOG-CS04 |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
