# Aula 14 — Critérios e instrumentos de avaliação

**LOG-A014 · LOG-SA3 (entrega da Etapa 3) · Status de produção: Aguardando validação (v0.1, 24/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, no portfólio (Etapa 3)**, como está na linha LOG-A014 do plano de ensino aprovado. O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 14) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Retomado: os laços que montam o relatório | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | Retomado: a média, agora com uma leitura a menos | Etapa 2 (Aula 12) e entrega (Aula 16) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | **Conferido hoje**, na folha do portfólio | **Etapa 3 (Aula 14)** e entrega (Aula 16) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | Preparado: constante, métodos e revisão em pares. **Sem nível hoje** | Nível na Aula 16 |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O sexto commit no repositório local, o da Etapa 3 | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Sexta observação, sem nível | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR03 é: "Lê o CSV fornecido e grava o relatório; trata arquivo ausente e linha inválida sem encerrar o programa de forma abrupta."

#### Onde cada parte do CR03 está no programa

| No critério | No Monitor de Turno | Item da lista |
|---|---|---|
| "Lê o CSV fornecido" | `File.ReadAllLines` e `Split`, desde a Aula 13 | V1 |
| "grava o relatório" | `File.WriteAllLines(arquivoDoRelatorio, relatorio)` | V3 |
| "trata arquivo ausente" | `if (File.Exists(arquivo))`, desde a Aula 13 | V4 |
| "e linha inválida" | `if (double.TryParse(...))`, com o aviso e a contagem no `else` | V1 e V3 |
| "sem encerrar o programa de forma abrupta" | O menu aparece de novo depois de cada caso | V1 e V4 |

## 2. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A leitura e a escrita de arquivo e o tratamento da linha com defeito (LOG-CB12, LOG-CB09), o código limpo (LOG-CB11) e o commit (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). A Parte F, com a turma em revisão, é o melhor momento. Quem não foi visto é conferido na E7 ou no início da Aula 15. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, e a folha do portfólio (MSEP p. 128). |
| **Evidência esperada** | O programa executando os cinco testes; o `relatorio_turno.txt` aberto; o código; a ficha da revisão em pares; o `git log --oneline` e o `git status`; a parte do aluno na folha. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "A média da P-07 está entre o menor e o maior valor dela?"; "O que a supervisão vai pensar do 0,0?"; "Se o limite mudar para 75, em quantos lugares você mexe?". Depois, por escrito, na folha. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é o ajuste da Etapa 3, feito no início da Aula 15 (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno, com o arquivo do turno com defeito:

1. **Digite 4** (V1 e V2): aparece `Linha 9 ignorada: P-07;3;ERRO;11.6`. Médias 63,6, **68,3** e 72,0. Alertas 0, 1 e 3. Por hora: 1, 2, 1 e 0. Total 4. O menu volta.
2. **Digite 4 outra vez** (V1 e V3): os mesmos números. As ignoradas continuam 1, e não 2.
3. **Abra o arquivo** em `bin\Debug\net10.0` (V3): 7 linhas, iguais às da tela. A última diz `Linhas ignoradas: 1`.
4. **Digite `a`** (V4): "Opção inválida", e o menu volta.
5. **Mude o nome do CSV no código e execute** (V4): o aviso, e o menu volta. Depois, o aluno desfaz.
6. **Leia o código** (V5): o `70` aparece uma vez, na constante. `CalcularMedia` e `ContarAlertas` estão no fim do programa.
7. **Pergunte** (V5): "O que o `CalcularMedia` recebe? O que devolve? Por que ele divide por `validas`, e não por `horas`?"
8. **No Terminal** (V6): `git log --oneline` com pelo menos 6 commits e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | Com o arquivo com defeito, o programa avisa qual linha ignorou, conta e segue até o fim. | | |
| V2 | A média da P-07 é 68,3, e as outras médias e os alertas estão certos nos três turnos. | | |
| V3 | O `relatorio_turno.txt` é gravado com as mesmas 7 linhas da tela e diz quantas linhas foram ignoradas. | | |
| V4 | Sem o arquivo do coletor, ou com uma letra no menu, o programa avisa e volta ao menu. | | |
| V5 | O `70` está numa constante, `CalcularMedia` e `ContarAlertas` são métodos, e o aluno explica o que cada um recebe e devolve. | | |
| V6 | A ficha da revisão está preenchida, o `git log` mostra o commit da Etapa 3, com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Do item para o critério.** O LOG-SA3-CR03 fica como **"atende"** quando **V1, V3 e V4** estão em "sim". Se um deles faltar, fica "ainda não", e o que falta é o ajuste pedido na folha.

- **V2** não muda o CR03, que não fala da conta. Mas uma média errada no relatório engana quem lê: é o **primeiro** ajuste a pedir. Se continuar errada, conta para o LOG-SA3-CR02 na entrega final (Aula 16).
- **V5** prepara o LOG-SA3-CR04, e **V6**, o LOG-SA3-CR05.

**Casos de dúvida** (proposta da v0.1, para validação):

- **O programa avisa a linha, mas não conta as ignoradas no relatório:** V1 atende, se há o aviso na tela. V3 "ainda não": o relatório precisa dizer que faltou uma leitura.
- **O aluno usou `try/catch` em vez do `TryParse`:** funciona e atende V1, se o programa avisa a linha certa e segue. Peça que explique o que o `catch` faz.
- **O aluno marcou o lugar vazio com outro valor, como `-1`, ou usou um segundo vetor de contagem:** está certo, se a média é 68,3 e a tabela não mostra um número que parece leitura.
- **O aluno contou as válidas dentro do laço que lê, e não no método:** atende V2, se os três turnos estão certos.
- **O relatório tem uma linha em branco ou o título diferente:** atende V3, se os números são os mesmos da tela.
- **O arquivo tem só a última linha:** V3 "ainda não". A gravação está dentro do laço.
- **O programa grava, mas o aluno não acha o arquivo:** atende V3. Mostre a seção 20 do Guia do Visual Studio.
- **O relatório foi gravado em outro lugar, com o caminho completo:** atende V3 neste computador. Peça que troque pelo nome simples: em outro computador, a pasta não existe.
- **A letra digitada numa temperatura, na opção 1, encerra o programa:** é o esperado hoje. Não conta contra V4. É uma melhoria da Etapa 4.
- **O aluno criou os métodos, mas não sabe explicar o que recebem e devolvem:** V5 "ainda não". Refaça a pergunta com a carta de um método da AT02.
- **O aluno terminou só as Partes A e B:** V1 e V4 podem estar em "sim". V3 fica "ainda não", com a Parte D como ajuste, no início da Aula 15.

## 3. O portfólio da SA3: a Etapa 3

A folha é a mesma da Aula 10: `../../Aula_010/Avaliacao/Portfolio_SA3.md` (e PDF), frente e verso, uma por aluno. **Não há folha nova.**

| Momento | Quem | O que faz |
|---|---|---|
| E6, no fim da AT05 | Aluno | Preenche a parte dele na Etapa 3: a mensagem do commit, o que já funciona e o que aprendeu |
| E6 ou E7 | Docente | Marca o CR03: "atende" ou "ainda não" |
| Fim da aula | Docente | Recolhe as folhas |
| Até a Aula 15 | Docente | Escreve **um** ponto forte e **um** ajuste |
| Aula 15, E1 | Docente e aluno | A folha volta, e o aluno lê a devolutiva |

#### Exemplos de devolutiva (para adaptar, sem copiar)

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "O relatório diz o que faltou. Quem lê pode confiar nele." | "Seu método mostra e grava. Separe: cada método com uma tarefa." |
| Média 51,2 | "O programa não para mais com a linha com defeito." | "Olhe a média da P-07. Por quantas leituras você dividiu?" |
| Falta gravar | "As contas estão em métodos com nomes claros." | "Grave o relatório: o vetor já está pronto, falta uma linha." |

A devolutiva é **individual**: não leia em voz alta nem mostre no projetor.

## 4. Código limpo (LOG-CB11): o que olhar hoje para o LOG-SA3-CR04

O nível do CR04 é registrado **na Aula 16**, com a rubrica de 4 níveis prevista na SA3. Hoje, o docente só anota o que vê, para orientar a Etapa 4.

| A regra, no critério | O que olhar no Monitor | Anotação (aluno) |
|---|---|---|
| "nomes significativos" | As variáveis da opção 4 e os métodos dizem o que são? | |
| "métodos curtos com uma responsabilidade" | `CalcularMedia`, `ContarAlertas` e `MostrarLinhas` fazem uma tarefa cada um? | |
| "sem números mágicos" | O `70` aparece só na constante? | |

**A revisão em pares** (AT05, Parte F) é uma atividade de aprendizagem, e não de avaliação: a ficha é escrita por um colega, no caderno do dono do código. **Ela não vira nota nem muda o que o docente registra.** O docente confere só se foi feita (V6) e se os comentários são sobre o código.

## 5. AT02 — O jogo da caixa misteriosa (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB11: dar um nome com verbo, que diga o que o método faz. LOG-CB09: testar valores para descobrir uma regra. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e olha o registro das rodadas. |
| **Instrumento** | O registro da AT02, no caderno. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | As chamadas com valores diferentes, a regra escrita e o nome proposto. |
| **Estratégia de feedback** | Imediato: a dupla dona da caixa mostra a carta. O docente entra só se as duas duplas discordarem do nome. |
| **Recuperação** | Contínua: o nome e a chamada do método voltam na AT03, com o docente. |

O docente anota só **quantos grupos** propuseram nomes sem verbo. Se forem mais da metade, volte ao slide 22 antes da AT03.

## 6. Autonomia (LOG-CS04): sexta observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Executa depois de cada mudança, sem que o docente peça | AT03, passos 2 a 4 | |
| Abre o exemplo dos passos e compara com o próprio código, antes de chamar | AT05, Partes B a D | |
| Desconfia da média 51,2 sozinho | AT05, Parte B | |
| Lê a sugestão do colega, decide e sabe dizer por quê | AT05, Parte F | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |

Quando um aluno chamar, a primeira pergunta é: "**O que a mensagem diz? Onde você já procurou?**".

## 7. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 15 começa pela frase com mais vermelhos.

## 8. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam que nada aparece na tela na Parte A da AT01;
- chegaram ao placar com o método na AT03, com a tela igual à do começo;
- fizeram a AT04 chegar à média de 13,6 s;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 4 da AT03, o docente refaz o método no projetor antes do passo 5.

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: V1 a V6 (quais "sim") | CR03 | Ajuste pedido | Usou a AT07? | Anotação CR04 | Anotação LOG-CS04 |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |
