# Aula 10 — Critérios e instrumentos de avaliação

**LOG-A010 · LOG-SA3 (entrega da Etapa 1) · Status de produção: Aguardando validação (v0.1, 23/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, no portfólio**. O plano de ensino aprovado traz, na linha LOG-A010, a evidência "Etapa 1 do projeto" e a avaliação "Formativa (portfólio, etapa 1)". O portfólio registra **o que já atende e o que ajustar** antes da próxima etapa. O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 10) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | **Primeira verificação**, no portfólio: o laço que valida a entrada e o laço que percorre as leituras | Etapa 1 (hoje) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | As contas de média, máxima e mínima, ainda sem vetor nem matriz | Etapa 2 (Aula 12) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | — | Etapa 3 (Aula 14) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | — | Etapas 3 e 4 (Aulas 14 a 16) |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O commit da Etapa 1 no repositório local | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Segunda observação, sem nível: o registro de decisões | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR01 é: "Usa laço de repetição para validar a entrada e para percorrer as leituras, sem repetir blocos de código." Hoje, percorrer as leituras é lê-las uma a uma com o `for`. A partir da Aula 11, é percorrer o vetor.

## 2. Lista P1 a P6 da AT05 (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | Os laços da Etapa 1 (LOG-CB03), os cálculos do resumo (LOG-CB06) e o commit da etapa (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 11. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. O resumo vai para a folha do portfólio (seção 3). |
| **Evidência esperada** | O programa executando os testes 1 a 5; o código; o `git log --oneline` e o `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "Digite dois valores impossíveis seguidos. O que aconteceu?"; "Com que valor a mínima começa? Alguma leitura ganha dele?". Por escrito, na folha do portfólio. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; os ajustes anotados no portfólio são feitos antes da Etapa 2 (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno, sem fechar o programa:

1. **Digite 2** (P3): aparece `Nenhuma leitura registrada.`.
2. **Digite 1, 2, 200, -5, 71,5 e 64,5** (P1 e P2): o programa pergunta a leitura 1 três vezes e a leitura 2 uma vez.
3. **Digite 2** (P2, P3 e P4): média 68,0, máxima 71,5, mínima 64,5.
4. **Digite 1, 1, 50 e 2** (P3 e P4): média, máxima e mínima 50,0. As contas do primeiro registro foram zeradas.
5. **Leia o código** (P1): a leitura da temperatura está escrita uma vez só.
6. **Pergunte** (P5): "Onde está o contador das leituras? E o acumulador? Com que valor cada um começa, e por quê?"
7. **No Terminal** (P6): `git log --oneline` com o commit da Etapa 1 e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| P1 | O menu volta até o 0, e a opção 1 lê todas as temperaturas com um `for` só, sem copiar a leitura. | | |
| P2 | Um valor fora de 0 a 150 é recusado: o programa pergunta a mesma leitura de novo, quantas vezes for preciso, e o valor não entra na conta. | | |
| P3 | A média está certa nos testes, e sem leituras aparece o aviso. | | |
| P4 | A máxima e a mínima estão certas nos testes, também no segundo registro. | | |
| P5 | O aluno aponta no código o contador, o acumulador e a comparação, e diz com que valor cada um começa. | | |
| P6 | O `git log` mostra o commit da Etapa 1, com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Do item para o critério.** O LOG-SA3-CR01 aparece como "atende" no portfólio quando **P1 e P2** estão em "sim". P3 e P4 preparam o LOG-SA3-CR02, e P6, o LOG-SA3-CR05: são anotados na folha, sem registro de critério hoje.

**Casos de dúvida** (proposta da v0.1, para validação):

- **A leitura foi copiada e colada várias vezes, sem laço:** P1 "ainda não". O critério pede "sem repetir blocos de código". Pergunte: "E se forem 24 leituras?".
- **As leituras são contadas com `while`, e não com `for`:** o LOG-SA3-CR01 atende, porque pede um laço de repetição. P1 fica "ainda não" até o aluno reescrever com `for`, como fez na AT01.
- **A recusa foi feita com `if`:** o primeiro valor impossível é recusado, mas o segundo entra na conta (teste real). P2 "ainda não". Por isso a conferência usa 200 **e** -5, seguidos.
- **O programa mostra uma mensagem a mais na recusa**, como "Valor impossível": atende P2. É até melhor para o operador.
- **A máxima começa com -1, ou a mínima com 999:** atende P4, se os testes dão certo e o aluno explica a escolha.
- **A máxima e a mínima começam com a primeira leitura:** atende P4. É outro jeito correto.
- **O texto da tela é diferente do pedido:** atende, se o resumo é claro e tem a unidade (°C). Peça o ajuste.
- **O aluno terminou só as partes A a C:** anote P1, P2 e P3. P4 fica "ainda não", com a parte D para o início da Aula 11.
- **Mais de 2 commits:** atende P6, se as mensagens descrevem a mudança.
- **O programa para com erro quando digitam uma letra** (`FormatException`): não conta contra nenhum item. É o comportamento esperado hoje.
- **O aluno digitou `71.5` e o programa recusou, ou digitou `7.5` e entrou 75:** não conta contra nenhum item. No Windows em português, a casa decimal é com vírgula. Peça que digite `71,5`.

## 3. O portfólio da SA3

Instrumento: a folha `Portfolio_SA3.md` (e PDF), **uma por aluno**, usada nas quatro etapas (LOG-SA3, seção 15; MSEP p. 128).

| Momento | Quem | O que faz |
|---|---|---|
| E7 de hoje, 5 min | Aluno | Preenche a parte de cima da Etapa 1: o commit, o que funciona e o que aprendeu |
| Depois da aula | Docente | Preenche a devolutiva da Etapa 1: o que já atende e o que ajustar antes da próxima etapa |
| Início da Aula 11 | Aluno | Lê a devolutiva, ajusta e marca quando terminou |
| Aulas 12, 14 e 16 | Os dois | Repetem o ciclo nas Etapas 2, 3 e 4 |

Regras:

- a folha fica com o docente entre as aulas, com as informações de cada aluno protegidas;
- a devolutiva é **individual**: não leia em voz alta nem mostre no projetor;
- escreva um ponto forte e **um** ajuste por vez, com o que fazer. Exemplo: "A mínima mostra 0,0. Confira o valor de antes na seção 8 do material".

## 4. AT02 — O jogo "o placar vivo" (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB03 e LOG-CB06: acompanhar um contador e um acumulador, volta por volta. |
| **Como será avaliado** | Em equipe. A rodada 1 é treino. Nas rodadas 2 a 5, cada cartão certo vale 1 ponto (8 no total). A cada rodada, uma equipe explica. |
| **Instrumento** | O placar do quadro e a tabela de respostas da equipe. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | Os cartões no fim da rodada e as explicações. |
| **Estratégia de feedback** | Imediato, depois de cada rodada. A resposta está nas anotações do slide e no Gabarito, seção 2. |
| **Recuperação** | Contínua: a ideia com mais erros é retomada na AT03. |

O docente anota só **quais rodadas** tiveram mais equipes erradas. A 3 mostra quem não olha onde a linha está; a 5 mostra quem confunde guardar com somar.

## 5. Autonomia (LOG-CS04): segunda observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível. A rubrica de 4 níveis é apresentada à turma antes de ser usada.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Usa o exemplo do skate para resolver a recusa, antes de chamar | AT05, Parte B | |
| Volta à resposta da AT04 para decidir a mínima | AT05, Parte D | |
| Testa no fim de cada parte, sem esperar o docente mandar | AT05 | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |

Quando um aluno chamar, a primeira pergunta é: "**Onde você já procurou?**".

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 3 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 11 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- escreveram o `for` da AT01 com `>=` e `segundo--`;
- chegaram a 2 vitórias, 10 gols e média 2,5 na AT03;
- fizeram a AT04 dar 2500 e 3000;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 3 da AT03, o docente refaz o contador e o acumulador no projetor antes do passo 4.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: P1 a P6 (quais "sim") | CR01 na Etapa 1 | O que ajustar antes da Etapa 2? | Usou a AT07? | Anotação LOG-CS04 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
