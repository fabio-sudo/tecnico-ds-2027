# Aula 19 — Critérios e instrumentos de avaliação

**LOG-A019 · LOG-SA4 (aula 3 de 4) · Status de produção: Aguardando validação (v0.1, 24/12/2026)**

Fundamentos:

- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA4 (`../../Situacoes_de_Aprendizagem/LOG-SA4.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha LOG-A019 do plano de ensino aprovado. O **LOG-SA4-CR02 é registrado hoje**, porque a evidência, o commit de mesclagem, nasce hoje. Quem não atingir refaz na Aula 20. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA4 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 19) | Quando é fechado |
|---|---|---|---|---|
| LOG-SA4-CR01 | Dicotômico | LOG-CB14 | Nova oportunidade para quem não atingiu na Aula 18, no *pull request* da AT03 | Aula 20 |
| LOG-SA4-CR02 | Dicotômico | LOG-CB14, LOG-CB13 | **Registrado**, com a lista M1 a M5 | Hoje; quem faltou refaz na Aula 20 |
| LOG-SA4-CR03 | Dicotômico | LOG-CB09 | Não é registrado. O rascunho do parecer começa (AT05) | Parecer, na Aula 20 |
| LOG-SA4-CR04 | Gradual | LOG-CB11 | Não é o foco. A revisão da AT03 vale só para quem ainda não tem amostra | Aula 20, com a melhor revisão das Aulas 18 a 20 |
| LOG-SA4-CR05 | Gradual | LOG-CS03 | **Terceira observação**, sem nível | Ao longo da SA4; nível no fechamento |

## 2. LOG-SA4-CR02 — A lista da mesclagem

"Resolve o conflito de mesclagem preservando as duas alterações corretas e o programa volta a compilar e passar nos casos de teste."

| Item | Descrição |
|---|---|
| **O que será avaliado** | A resolução do conflito (LOG-CB14) e a conferência no Visual Studio (LOG-CB13). |
| **Como será avaliado** | **Cada pessoa resolve o mesmo conflito**, na sua *branch*: `palavra-ok`, `resolucao-1` ou `resolucao-3`. O docente abre, no site, o commit de mesclagem de cada uma. Cerca de 2 min por aluno, depois da aula. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. A mesma lista está na última folha do caderno, e o aluno se confere antes. |
| **Evidência esperada** | O commit de mesclagem da pessoa, enviado; a tabela dos cinco casos, no caderno. Sem internet, o `git log --oneline --graph` na tela do aluno. |
| **Estratégia de feedback** | Durante a aula, uma pergunta: "de quem é o lado de cima?"; "com 69,5, em que `return` ele sai?"; "o que esse aviso quer dizer?". Depois da aula, um comentário do docente no commit, com um ponto forte e um passo para a próxima vez. |
| **Recuperação** | Contínua: refazer com os quatro passos ao lado. Na *branch* em que resolveu errado, corrigir, executar e gravar um commit novo. Na Aula 20, o conflito da cantina, com a AT07 como roteiro (LOG-SA4, seção 18). |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| M1 | Não sobrou nenhuma marca, e o programa compila sem erros e sem avisos. | | |
| M2 | O pedido da manutenção está lá: `OBSERVAR`, de 66 °C até menos de 70 °C. | | |
| M3 | O pedido da operação está lá: `OK`, abaixo de 66 °C. | | |
| M4 | Os cinco casos de teste passam: 62,0; 66,0; 69,5; 70,0; 74,5. | | |
| M5 | Há um commit de mesclagem do aluno, com mensagem, enviado para a nuvem. | | |

**Do item para o critério.** Atende o LOG-SA4-CR02 quem tem os **cinco** itens em "sim". O critério é dicotômico: não há meio atendimento.

**Casos de dúvida** (proposta da v0.1, aguardando validação):

- **Resolveu errado, percebeu no teste e corrigiu num segundo commit:** atende. Perceber é o que se quer.
- **Copiou a resolução do colega:** peça que explique, no próprio código, o que acontece com 69,5. Se explicar, atende. Se não, refaz com outro conflito, o da cantina.
- **Recebeu o conflito já resolvido** (`Already up to date`): não há commit de mesclagem do aluno, M5 "ainda não". O Gabarito, seção 4, mostra como abrir o conflito de novo.
- **Resolveu no editor do site:** M5 "sim", se o commit é do aluno. M4 só vale depois de trazer e executar.
- **Usou `else if` ou guardou as palavras em constantes:** atende, se os cinco casos passam.
- **Mudou o texto `OBSERVAR` para outra palavra, como `ATENÇÃO`:** M2 "ainda não". A palavra foi pedida pela manutenção. Pergunte: "quem lê a tela combinou essa palavra com vocês?".
- **A mensagem do commit é a que o Git propõe** (`Merge branch 'main' into ...`): M5 "sim". Sugira uma mensagem que diga o que ficou.
- **Compila com um aviso:** M1 "ainda não". Neste caso, o aviso sempre aponta uma mudança que se perdeu.

## 3. LOG-SA4-CR01 — Nova oportunidade

Para quem ficou com algum item P1 a P5 em "ainda não" na Aula 18: use a mesma lista (`../../Aula_018/Avaliacao/Criterios_e_Instrumentos_Aula_018.md`, seção 2) no *pull request* da AT03. Vale o melhor dos dois.

## 4. Inteligência emocional (LOG-CS03): terceira observação

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30). Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."

Instrumento: ficha de observação (MSEP p. 127). Hoje, o docente **anota o que observa**, sem atribuir nível. É a aula em que a segunda metade do critério, "trata o conflito sem atribuir culpa", mais aparece.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Responde "ninguém" à pergunta "quem errou?", com motivo | AT03, Parte D | |
| Pergunta o que o outro queria antes de escolher um lado | AT04, Partes B e D | |
| Defende a sua solução com o caso de teste, e não com "eu acho" | AT04, Parte D | |
| Aceita que entre na `main` a solução de outra pessoa | AT04, Parte D | |
| Reconhece quando a decisão não é sua | AT01, Parte C; AT02 | |

Se a conversa virar "foi você", a pergunta é: "**o que cada um queria com a sua mudança?**". Se o assunto continuar, converse em particular e siga a orientação da equipe pedagógica (PEN-13).

## 5. Autoavaliação (E8)

Instrumentos: a lista "Confira a sua resolução" e o "Semáforo da aula", na última folha do caderno (MSEP p. 129). Sem nota. O docente recolhe, conta os vermelhos de cada frase e lê a última linha: o que ajudou a decidir. A Aula 20 começa pela frase com mais vermelhos.

## 6. Observação das atividades de ensino (AT01, AT02 e AT05)

Formativa, sem registro individual. O docente anota só **quantos**:

- alunos disseram certo de quem é o lado de cima, no passo 7 da AT01;
- trios puseram a carta 2 no monte "precisa perguntar" sem ajuda;
- trios previram que os pedidos 1 e 2 dariam conflito, na AT03;
- partes do parecer têm só fatos, na AT05.

Se menos da metade acertar o passo 7 da AT01, leia as três marcas com a turma no projetor antes da AT03.

## 7. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola. **Não anote senhas.**

#### Por trio

| Trio | Pedidos 1, 2 e 3 juntados? | A `main` passa nos cinco casos? | Partes do parecer enviadas (0 a 3) | O que retomar na Aula 20 |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

#### Por aluno

| Aluno | Trio e número | Commit de mesclagem | M1 a M5 (quais "sim") | CR02 (A ou N) | CR01 (se refez) | Usou a AT07? | Anotação LOG-CS03 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
