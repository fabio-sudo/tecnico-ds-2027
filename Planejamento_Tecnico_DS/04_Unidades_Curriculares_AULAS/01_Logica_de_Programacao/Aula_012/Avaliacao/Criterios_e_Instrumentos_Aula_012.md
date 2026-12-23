# Aula 12 — Critérios e instrumentos de avaliação

**LOG-A012 · LOG-SA3 (entrega da Etapa 2) · Status de produção: Aguardando validação (v0.1, 23/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, no portfólio (Etapa 2)**, como está na linha LOG-A012 do plano de ensino aprovado. O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 12) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Retomado: os laços que percorrem o vetor e a matriz | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | **Conferido hoje**, na folha do portfólio | **Etapa 2 (Aula 12)** e entrega (Aula 16) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | — | Etapa 3 (Aula 14) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | — | Etapas 3 e 4 (Aulas 14 a 16) |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O quarto commit no repositório local, o da Etapa 2 | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Quarta observação, sem nível | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR02 é: "Armazena as leituras em vetor e a tabela máquina × hora em matriz e calcula média, máxima, mínima e totais corretamente nos dados de teste."

#### Onde cada parte do CR02 está no programa

| No critério | No Monitor de Turno | Item da lista |
|---|---|---|
| "Armazena as leituras em vetor" | Opções 1 a 3, desde a Aula 11 | V1 |
| "a tabela máquina × hora em matriz" | `double[,] tabela`, opção 4 | V2 |
| "média" | Opção 2 (das leituras) e opção 4 (de cada prensa) | V1 e V3 |
| "máxima, mínima" | Opção 2 | V1 |
| "totais" | Alertas por prensa, por hora e do turno | V3 e V4 |
| "nos dados de teste" | Os dois turnos da AT05, Parte E | V1, V3 e V4 |

## 2. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | O vetor e a matriz (LOG-CB10), as contas (LOG-CB06), os tipos de dados (LOG-CB12) e o commit (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 13. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, e a folha do portfólio (MSEP p. 128). |
| **Evidência esperada** | O programa executando os testes 1 a 4; o código; o `git log --oneline` e o `git status`; a parte do aluno na folha. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "O total da P-07 é 2 na linha. E o total da tabela, dá igual pelos dois lados?"; "Quantas voltas dá o laço de dentro antes de a prensa mudar?". Depois, por escrito, na folha. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é o ajuste da Etapa 2, feito no início da Aula 13 (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno, sem fechar o programa:

1. **Digite 4** (V2, V3 e V4): a tabela alinhada. Médias 63,6, 74,0 e 72,0. Alertas 0, 2 e 3. Por hora: 1, 2, 2 e 0. Total 5.
2. **Digite 1, 4, 68, 72,5, 91 e 64,5** e, depois, **2** (V1): média 74,0; máxima 91,0, na leitura 3; mínima 64,5; alertas 2. São os mesmos números da linha P-07.
3. **Digite 4 outra vez** (V3 e V4): nada mudou, nada se acumulou.
4. **Peça que o aluno troque a linha da P-03** por `{ 70.0, 70.0, 70.0, 70.0 }` e execute (V3 e V4): média 70,0; 4 alertas; por hora, 2, 3, 3 e 1; total 9. Depois, ele desfaz.
5. **Leia o código** (V2): a matriz nasce uma vez, antes do menu.
6. **Pergunte** (V5): "Onde está o 91? Qual número é a linha? Qual laço dá a volta completa primeiro? Por que o contador nasce aqui, e não lá em cima?"
7. **No Terminal** (V6): `git log --oneline` com pelo menos 4 commits e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | As leituras digitadas continuam no vetor, e a média, a máxima, a mínima e os alertas da opção 2 estão certos. | | |
| V2 | A tabela das três prensas está numa matriz `double[,]`, criada antes do menu, e aparece alinhada na opção 4. | | |
| V3 | A média e os alertas de cada prensa estão certos nos dois turnos. | | |
| V4 | Os alertas de cada hora e o total estão certos nos dois turnos. O total confere pelos dois lados. | | |
| V5 | O aluno mostra no código a linha e a coluna, diz qual laço dá a volta completa e explica por que o contador nasce dentro do laço de fora. | | |
| V6 | O `git log` mostra o commit da Etapa 2, com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Do item para o critério.** O LOG-SA3-CR02 fica como **"atende"** quando **V1, V2, V3 e V4** estão em "sim". Se um deles faltar, fica "ainda não", e o que falta é o ajuste pedido na folha. V5 mostra se o aluno entendeu o que escreveu: não muda o CR02, mas entra na devolutiva. V6 prepara o LOG-SA3-CR05.

**Casos de dúvida** (proposta da v0.1, para validação):

- **As contas estão certas, mas a tabela sai desalinhada:** atende V2, se cada prensa está na sua linha e dá para ler. Peça o ajuste do `,8`.
- **O aluno usou três vetores e três laços, e a tela está certa:** V2 "ainda não". O critério pede a matriz.
- **O aluno usou `int[,]`, sem casas decimais:** V2 "ainda não", porque os dados de teste têm casas decimais.
- **A matriz foi criada dentro da opção 4:** funciona (teste real). Atende V2, se o aluno explica que ela é criada de novo a cada vez. Peça que leve para antes do menu: na Aula 13, os dados chegam de um arquivo, uma vez só.
- **O total sai pela soma das linhas, e não das colunas:** atende V4, se os alertas de cada hora também estão certos.
- **O aluno contou os alertas por hora com um vetor `int[4]`, no mesmo par de laços:** está certo e é uma boa solução. Atende V4.
- **O aluno usou `GetLength(0)` e `GetLength(1)`:** está certo (teste real). Peça que explique o que é o 0 e o que é o 1.
- **O aluno terminou só as partes A a C:** anote V1, V2 e V3. V4 fica "ainda não", com a Parte D como ajuste, no início da Aula 13.
- **O aluno esqueceu de voltar os dados do primeiro turno depois do teste 4:** não conta contra nenhum item, se os números da tela batem com os dados do código. Peça que volte os dados e grave outro commit.
- **As contas da opção 2 ainda são feitas na opção 1** (pendência da Aula 11): atende V1, se os números estão certos. Continua como ajuste até a Aula 13.

## 3. O portfólio da SA3: a Etapa 2

A folha é a mesma da Aula 10: `../../Aula_010/Avaliacao/Portfolio_SA3.md` (e PDF), frente e verso, uma por aluno. **Não há folha nova.**

| Momento | Quem | O que faz |
|---|---|---|
| E6, no fim da AT05 | Aluno | Preenche a parte dele na Etapa 2: a mensagem do commit, o que já funciona e o que aprendeu |
| E6 ou E7 | Docente | Marca o CR02: "atende" ou "ainda não" |
| Fim da aula | Docente | Recolhe as folhas |
| Até a Aula 13 | Docente | Escreve **um** ponto forte e **um** ajuste |
| Aula 13, E1 | Docente e aluno | A folha volta, e o aluno lê a devolutiva |

#### Exemplos de devolutiva (para adaptar, sem copiar)

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Os alertas batem pelos dois lados, e você soube explicar por quê." | "Dê nomes que expliquem: `c` virou contador do quê?" |
| Falta a Parte D | "A média de cada prensa está certa, com a casa decimal." | "Faça os alertas de cada hora: a hora vai para o laço de fora." |
| Os números se acumulam | "A tabela está alinhada e fácil de ler." | "Olhe os alertas da P-09. Onde o contador volta para 0?" |

A devolutiva é **individual**: não leia em voz alta nem mostre no projetor.

## 4. AT02 — O jogo de batalha naval (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB10: usar a linha e a coluna, na ordem certa, com as contagens a partir do 0. |
| **Como será avaliado** | Em dupla. O docente passa pelos grupos e olha o registro dos tiros. |
| **Instrumento** | A folha do jogo. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | Os tiros escritos como código, como `mapa[2, 3]`; o valor anotado no lugar certo do quadro MEUS TIROS. |
| **Estratégia de feedback** | Imediato: a própria outra dupla mostra o erro, quando responde. O docente entra só se as duas duplas trocarem a ordem. |
| **Recuperação** | Contínua: a ordem linha e coluna volta na AT03, com o erro de propósito. |

O docente anota só **quantas duplas** precisaram ser lembradas da ordem. Se forem mais da metade, repita o desenho da tabela antes da AT03.

## 5. Autonomia (LOG-CS04): quarta observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Lê os valores das variáveis na janela Locais antes de pedir ajuda | AT03, Passo 5 | |
| Usa o exemplo dos passos do grupo para montar a tabela, antes de chamar | AT05, Partes B e C | |
| Confere o total pelos dois lados sem que o docente peça | AT05, Parte D | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |
| Escreve no portfólio o que aprendeu com as próprias palavras | Folha da SA3, Etapa 2 | |

Quando um aluno chamar, a primeira pergunta é: "**O que a mensagem diz? Onde você já procurou?**".

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 13 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam 8 e 7 nas duas primeiras linhas da Parte A da AT01;
- chegaram à tabela com os totais 6, 4 e 7 na AT03;
- fizeram a AT04 dar 550, 950, 600 e 2100;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 2 da AT03, o docente refaz os dois laços no projetor antes do passo 3.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT05: V1 a V6 (quais "sim") | CR02 | Ajuste pedido | Usou a AT07? | Anotação LOG-CS04 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
