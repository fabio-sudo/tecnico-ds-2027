# Aula 13 — Critérios e instrumentos de avaliação

**LOG-A013 · LOG-SA3 (começo da Etapa 3) · Status de produção: Aguardando validação (v0.1, 24/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha LOG-A013 do plano de ensino aprovado. O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 13) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Retomado: o laço que percorre as linhas do arquivo | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | **Ajuste** de quem ficou com "ainda não" | Etapa 2 (Aula 12) e entrega (Aula 16) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | **Preparado hoje**: a leitura e o arquivo ausente | Etapa 3 (Aula 14) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | — | Etapas 3 e 4 (Aulas 14 a 16) |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | O quinto commit no repositório local | Etapa 4 (Aulas 15 e 16) |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Quinta observação, sem nível | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR03 é: "Lê o CSV fornecido e grava o relatório; trata arquivo ausente e linha inválida sem encerrar o programa de forma abrupta."

#### O que do CR03 fica pronto hoje

| No critério | Hoje | Na Aula 14 |
|---|---|---|
| "Lê o CSV fornecido" | **Sim**: itens V1, V2 e V3 | — |
| "grava o relatório" | — | Escrita do arquivo |
| "trata arquivo ausente" | **Sim**: item V4 | — |
| "trata ... linha inválida" | — | Linha com texto no lugar do número |

Por isso, hoje **não** se marca "atende" no CR03. A folha do portfólio só recebe a Etapa 3 na Aula 14.

## 2. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A leitura e a conversão dos dados (LOG-CB12), a solução do problema "de quem é esta linha?" e do arquivo ausente (LOG-CB09), o uso do ambiente (LOG-CB13) e o commit (LOG-CB14, retomada). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido no início da Aula 14. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | O programa executando os testes 1 a 4; o arquivo no projeto; o código; o `git log --oneline` e o `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "O número da tela é igual ao do arquivo?"; "O que acontece se o coletor estiver desligado?". |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é terminado no início da Aula 14, antes do relatório (LOG-SA3, seção 18). |

**Procedimento de conferência.** No computador do aluno:

1. **Olhe o Gerenciador de Soluções** (V1): o `leituras_turno.csv` está no projeto. Clique nele: **Copiar sempre**. No código, o nome aparece uma vez só.
2. **Execute e digite 4** (V2 e V3): `12 leituras`; médias 63,6, 74,0 e 72,0; total 5.
3. **Digite 4 outra vez** (V3): nada mudou, nada se acumulou.
4. **Copie o arquivo do turno B por cima e execute** (V3): médias 70,0, 65,0 e 69,5; total 6. O programa não mudou.
5. **Peça que o aluno troque o nome na variável e execute** (V4): o aviso e, embaixo, o menu. Com 1 e 2, o resumo da P-07 continua certo. Depois, ele desfaz.
6. **Pergunte** (V5): "Mostre `linhas` e mostre `campos`. Qual é a diferença? Por que `hora - 1`? E se tirar o `InvariantCulture`?"
7. **No Terminal** (V6): `git log --oneline` com pelo menos 5 commits e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | O arquivo está no projeto, com **Copiar sempre**, e o nome dele aparece uma vez só no código, numa variável. | | |
| V2 | A opção 4 lê o arquivo e mostra a quantidade de leituras, sem contar o cabeçalho. | | |
| V3 | A tabela está certa nos dois turnos, só com a troca do arquivo. Não há temperatura escrita no código. | | |
| V4 | Sem o arquivo, o programa avisa e volta ao menu. As opções 1, 2 e 3 continuam funcionando. | | |
| V5 | O aluno mostra a diferença entre `linhas` e `campos`, explica o `hora - 1` e diz por que a temperatura precisa do `CultureInfo.InvariantCulture`. | | |
| V6 | O `git log` mostra o commit de hoje, com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Do item para o critério.** V2, V3 e V4 são a primeira metade do LOG-SA3-CR03. V1 mostra o uso do ambiente (LOG-CB13). V5 mostra se o aluno entendeu o que escreveu e entra na devolutiva. V6 prepara o LOG-SA3-CR05.

**Casos de dúvida** (proposta da v0.1, para validação):

- **O aluno guardou os valores contando as linhas, e não procurando o nome:** a tabela sai certa nos dois turnos, porque os dois arquivos estão em ordem. Atende V3 hoje. Peça que troque duas linhas do arquivo de lugar e olhe a tela: é o ajuste para a Aula 14.
- **O aluno usou `Replace` para trocar o ponto por vírgula:** funciona no Windows em português (teste real). Atende V3. Explique que, num computador com outro idioma, daria errado.
- **O aluno trocou o ponto por vírgula dentro do arquivo:** V3 "ainda não". O arquivo é do coletor, e o próximo virá com ponto.
- **O arquivo foi copiado à mão para a pasta `bin`:** V1 "ainda não". Funciona, mas a troca do turno não chega ao programa.
- **O caminho completo do arquivo está no código:** V1 "ainda não". Só funciona naquele computador.
- **A leitura foi feita uma vez só, antes do menu:** atende V2 e V3, se os dois turnos estão certos. Sem o arquivo, o programa precisa avisar e mostrar o menu do mesmo jeito.
- **O aluno usou `try/catch` para o arquivo que falta:** atende V4, se o programa avisa e volta ao menu. Peça que explique.
- **O aluno terminou só as partes A a C:** anote V1, V2 e V3. V4 fica "ainda não", com a Parte D no início da Aula 14.
- **O programa para com uma linha inválida no arquivo:** não conta contra nenhum item hoje. É o assunto da Aula 14.

## 3. O portfólio da SA3: o ajuste da Etapa 2

A folha é a mesma da Aula 10: `../../Aula_010/Avaliacao/Portfolio_SA3.md` (e PDF). **Hoje não há etapa nova para preencher.**

| Momento | Quem | O que faz |
|---|---|---|
| E1 | Docente e aluno | A folha volta com a devolutiva da Etapa 2, e o aluno lê |
| E6, Parte A | Aluno | Faz o ajuste pedido, se houver, e grava um commit |
| E6, na conferência | Docente | Confere o ajuste, preenche "Ajuste feito em" e, se for o caso, muda o CR02 para "atende" |
| Fim da aula | Docente | Recolhe as folhas |

A devolutiva é **individual**: não leia em voz alta nem mostre no projetor.

## 4. AT02 — O bingo do CSV (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB12: achar o valor pela linha e pelo campo, com as duas contagens a partir do 0, e perceber quando o lugar não existe. |
| **Como será avaliado** | Em dupla. O docente passa pelas mesas e olha o registro das chamadas. |
| **Instrumento** | A cartela. O resultado é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | As 16 chamadas registradas; `PARE` nas chamadas 8 e 11; `gols` na chamada 5. |
| **Estratégia de feedback** | Imediato: quando uma dupla grita "CSV!", a turma confere as três chamadas no arquivo. |
| **Recuperação** | Contínua: a mesma contagem volta na AT03, com a tela do computador. |

O docente anota só **quantas duplas** erraram a chamada 5 (o cabeçalho). Se forem mais da metade, numere as linhas do arquivo no quadro, a partir do 0, antes da AT03.

## 5. Autonomia (LOG-CS04): quinta observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Lê o nome da exceção e o texto entre aspas antes de pedir ajuda | AT03, Passo 5; AT04, Parte C | |
| Procura a mensagem na tabela de erros do Material Teórico | AT05 | |
| Usa o exemplo dos passos do arquivo para montar a leitura, antes de chamar | AT05, Parte C | |
| Faz sozinho o ajuste pedido na devolutiva | AT05, Parte A | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |

Quando um aluno chamar, a primeira pergunta é: "**O que a mensagem diz? Onde você já procurou?**".

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 14 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam 5 para `linhas.Length` e 3030 para `campos[1] + campos[1]` na AT01;
- chegaram ao placar do arquivo, com 950 e 1150, na AT03;
- corrigiram os tempos para 13,4 s e viram o aviso do arquivo ausente na AT04;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 3 da AT03, o docente refaz o corte da linha no projetor antes do passo 4.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | Ajuste da Etapa 2 feito? | AT05: V1 a V6 (quais "sim") | O que falta para a Aula 14 | Usou a AT07? | Anotação LOG-CS04 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
