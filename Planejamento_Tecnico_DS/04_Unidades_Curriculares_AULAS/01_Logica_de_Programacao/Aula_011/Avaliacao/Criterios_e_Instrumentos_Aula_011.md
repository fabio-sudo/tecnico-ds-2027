# Aula 11 — Critérios e instrumentos de avaliação

**LOG-A011 · LOG-SA3 (primeira metade da Etapa 2) · Status de produção: Aguardando validação (v0.1, 23/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**. O plano de ensino aprovado traz, na linha LOG-A011, a evidência "Funções de estatística com vetores" e a avaliação "Formativa". As contas são feitas hoje direto no programa e viram métodos na Aula 14 (mudança autorizada pelo docente em 23/12/2026). O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 11) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | **Segunda verificação:** agora, percorrer as leituras é percorrer o vetor | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | **Preparação:** as leituras no vetor e as contas a partir dele. Falta a matriz | Etapa 2 (Aula 12) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | — | Etapa 3 (Aula 14) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | — | Etapas 3 e 4 (Aulas 14 a 16) |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O terceiro commit no repositório local | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Terceira observação, sem nível | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR02 é: "Armazena as leituras em vetor e a tabela máquina × hora em matriz e calcula média, máxima, mínima e totais corretamente nos dados de teste." Por isso ele **não** é registrado hoje: a matriz é da Aula 12.

## 2. Lista V1 a V6 da AT05 (formativa)

| Item | Descrição |
|---|---|
| **O que será avaliado** | O vetor das leituras (LOG-CB10), o laço que o percorre (LOG-CB03) e o commit (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 12. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | O programa executando os testes 1 a 4; o código; o `git log --oneline` e o `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "Com 70 exatos, é alerta?"; "Registre de novo com outra quantidade. O programa perguntou quantas são?". |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é a primeira tarefa da Aula 12, antes da matriz (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno, sem fechar o programa:

1. **Digite 3** (V2): aparece `Nenhuma leitura registrada.`.
2. **Digite 1, 4, 68, 72,5, 91 e 64,5** (V1). Depois, **3** (V2 e V3): quatro linhas, numeradas de 1 a 4, com ALERTA na 2 e na 3.
3. **Digite 2** (V3 e V4): média 74,0; máxima 91,0, na leitura 3; mínima 64,5; alertas 2.
4. **Digite 1, 0, 9, 2, 200, -5, 69 e 70** (V1). Depois, **3** e **2** (V2 a V4): duas leituras; ALERTA só na 2; média 69,5; máxima 70,0, na leitura 2; alertas 1.
5. **Leia o código** (V1 e V4): um `for` só para registrar, e as contas dentro da opção 2.
6. **Pergunte** (V5): "Qual é a posição da leitura 3? E o valor? Qual é a última posição? Por que está escrito `i + 1`?"
7. **No Terminal** (V6): `git log --oneline` com pelo menos 3 commits e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | Um `for` só guarda todas as temperaturas aceitas no vetor. As recusadas não entram. | | |
| V2 | A opção 3 mostra todas as leituras, numeradas a partir de 1, também no segundo registro. Sem leituras, aparece o aviso. | | |
| V3 | Os alertas estão certos na lista e na contagem, também com 70 °C. | | |
| V4 | A média, a máxima, a mínima e a leitura da máxima estão certas, e as contas são feitas na opção 2, percorrendo o vetor. | | |
| V5 | O aluno mostra no código a posição e o valor, diz a primeira e a última posição e explica o `i + 1`. | | |
| V6 | O `git log` mostra o commit de hoje, com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Do item para o critério.** O LOG-SA3-CR01 continua como "atende" quando **V1 e V2** estão em "sim". V3 e V4 preparam o LOG-SA3-CR02, e V6, o LOG-SA3-CR05: ficam anotados, sem registro de critério hoje.

**Casos de dúvida** (proposta da v0.1, para validação):

- **As contas estão certas, mas ainda são feitas na opção 1:** V4 "ainda não". O critério da Etapa 2 pede calcular a partir do que está guardado. É um ajuste pequeno, e precisa estar pronto antes da Aula 13, quando as leituras passam a vir de um arquivo.
- **O aluno guarda no vetor dentro do `while` da recusa:** o resultado dá certo (teste real), porque a próxima leitura da mesma posição apaga a errada. Atende V1. Pergunte o que acontece com o 200 e peça que explique.
- **O aluno pergunta direto em `temperaturas[i]`, sem a variável `temperatura`:** atende V1, se ele volta a posição para -1 antes da recusa. Sem isso, o programa não pergunta nada, porque o vetor começa com 0 (teste real).
- **O aluno usou `foreach`, `List` ou métodos prontos, como `Max()`:** as contas podem estar certas, mas V5 só atende se ele explicar a mesma conta com o `for`. Peça que mostre na AT04.
- **A máxima se repete, e aparece a segunda leitura em que ela aconteceu** (`>=` no lugar de `>`): atende V4, se o aluno explica a escolha.
- **O alerta usa duas palavras, ATENÇÃO e CRÍTICO, com os limites 70 e 85:** atende V3, se a contagem está certa. É mais do que foi pedido.
- **O texto da tela é diferente do pedido:** atende, se a lista é clara e tem a unidade (°C). Peça o ajuste.
- **O aluno terminou só as partes A a C:** anote V1, V2 e a lista de V3. V4 fica "ainda não", com a parte D para o início da Aula 12.
- **O programa para com erro quando digitam uma letra** (`FormatException`): não conta contra nenhum item. É o comportamento esperado hoje; o tratamento é da Aula 14.

## 3. O portfólio da SA3: o ajuste da Etapa 1

A folha `../Aula_010/Avaliacao/Portfolio_SA3.md` continua a mesma. **Não há registro novo hoje.**

| Momento | Quem | O que faz |
|---|---|---|
| E1, 5 min | Docente | Devolve a folha, com a devolutiva da Etapa 1 |
| E1 | Aluno | Lê em silêncio e escolhe como fazer o ajuste |
| AT05, Parte A | Aluno | Faz o ajuste e mostra |
| AT05, Parte A | Docente | Escreve a data e dá o visto na linha "Ajuste feito em" |
| Fim da aula | Docente | Recolhe as folhas: elas voltam na Aula 12 |

- Quem recebeu "ainda não" no CR01 e fez o ajuste: anote na folha que o critério passou a atender.
- A devolutiva é **individual**: não leia em voz alta nem mostre no projetor.

## 4. AT02 — O jogo "o vetor humano" (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB10: achar a posição e o valor. LOG-CB03: acompanhar um `for` que percorre parte do vetor. |
| **Como será avaliado** | Em equipe. A rodada 1 é treino. Nas rodadas 2 a 5, são 2 pontos: um para as posições levantadas e um para a resposta da tela (8 no total). A cada rodada, uma equipe explica. |
| **Instrumento** | O placar do quadro e a tabela de respostas da equipe. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | Quem levantou o cartão; a resposta da tela; as explicações. |
| **Estratégia de feedback** | Imediato, depois de cada rodada. A resposta está nas anotações do slide e no Gabarito, seção 2. |
| **Recuperação** | Contínua: a ideia com mais erros é retomada na AT03. |

O docente anota só **quais rodadas** tiveram mais equipes erradas. A 2 mostra quem ainda conta a partir do 1; a 4, quem confunde posição com valor; a 5, quem não olha onde o `for` começa e termina.

## 5. Autonomia (LOG-CS04): terceira observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Lê a devolutiva e faz o ajuste sem precisar que o docente explique de novo | AT05, Parte A | |
| Usa o exemplo da corrida para guardar as leituras, antes de chamar | AT05, Parte B | |
| Lê a mensagem do Visual Studio antes de pedir ajuda | AT03 e AT05 | |
| Testa antes e depois de levar as contas para a opção 2 | AT05, Parte D | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |

Quando um aluno chamar, a primeira pergunta é: "**O que a mensagem diz? Onde você já procurou?**".

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 12 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam 31 e 8 nas duas últimas linhas da Parte A da AT01;
- chegaram à lista e à consulta certas na AT03;
- fizeram a AT04 dar 3000 na partida 1 e 2000 na partida 2;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 2 da AT03, o docente refaz o vetor no projetor antes do passo 3.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | Ajuste da Etapa 1 feito? | AT05: V1 a V6 (quais "sim") | O que terminar antes da matriz? | Usou a AT07? | Anotação LOG-CS04 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
