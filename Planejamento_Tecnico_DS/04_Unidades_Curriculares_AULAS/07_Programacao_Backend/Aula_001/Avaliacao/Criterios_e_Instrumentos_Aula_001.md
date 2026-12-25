# Aula 1 — Critérios e instrumentos de avaliação

**BE-A001 · BE-SA1 (Etapa 1) · Status de produção: Aprovado (v0.1, 25/12/2026)**

Fundamentos:

- situação-problema (MSEP p. 116);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- avaliação diagnóstica no começo da unidade e mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA1 (`../../Situacoes_de_Aprendizagem/BE-SA1.md`, seções 14 a 18).

> A avaliação desta aula é **diagnóstica (retomada de Lógica) e formativa**, como está na linha BE-A001 do plano de ensino aprovado. Nenhum critério da SA1 é fechado hoje. O resultado de cada um é registrado na Aula 6. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA1 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 1) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA1-CR01 | Dicotômico | BE-CT01 | **Começa hoje:** a classe `Maquina`, só com os dados | Entrega (Aula 6) |
| BE-SA1-CR02 | Dicotômico | BE-CT01 | Não aparece: os dados ainda são públicos | Aula 3 e entrega (Aula 6) |
| BE-SA1-CR03 | Dicotômico | BE-CT02 | Não aparece | Aula 5 e entrega (Aula 6) |
| BE-SA1-CR04 | Gradual | BE-CT03 | Preparado: nomes de classe e de atributo. **Sem nível hoje** | Nível na Aula 6 |
| BE-SA1-CR05 | Gradual | BE-CS02 | Primeira observação: a tabela "De quem é este dado?". **Sem nível hoje** | Ao longo da SA1; nível na Aula 6 |

O texto do BE-SA1-CR01 é: "As classes Maquina e OrdemDeServico reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos." Hoje só a parte da `Maquina` com os dados e a troca dos vetores são possíveis. Os métodos chegam na Aula 2, e a `OrdemDeServico`, na Aula 4.

## 2. AT01 — Diagnóstico de entrada

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que a turma traz de Lógica: ler um vetor pela posição, percorrer com o `for`, acumular e filtrar com o `if`. |
| **Como será avaliado** | Individual, no papel, em 12 min. O aluno confere na tela e corrige com outra cor. O docente passa pelas mesas e recolhe as folhas. |
| **Instrumento** | A folha da AT01. **Sem nota e sem menção** (MSEP p. 125). |
| **Evidência esperada** | As respostas escritas **antes** de executar. |
| **Estratégia de feedback** | Imediato: a tela. Depois, a decisão da tabela abaixo. |
| **Recuperação** | As Aulas 10 e 11 de Lógica (`for` e vetores) são o material de retomada. |

**O que fazer com o resultado.** Conte com as mãos levantadas, depois da conferência:

| Se mais de um terço da turma errou... | Faça ainda hoje |
|---|---|
| a pergunta 2 (`nomes[2]`) | Na E3, numere as cartas de 0 a 3 na mesa antes da rodada A |
| a pergunta 3 (a linha inteira) | Refaça a terceira linha no quadro, trocando cada `[i]` por `[2]` |
| a pergunta 5 (o `if`) | Na AT04, Parte C, escreva o `if` no projetor, junto com a turma |
| as perguntas 1 e 4 | Faça o teste de mesa das duas primeiras voltas do `for` antes da E4 |

## 3. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | A classe, os atributos e os objetos (BE-CT01) e a separação dos dados por assunto (BE-CS02). |
| **Como será avaliado** | Durante a E6, quando o aluno chama, o docente confere no computador do aluno (cerca de 2 min por aluno). Quem não foi visto é conferido na E7 ou no início da Aula 2. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. |
| **Evidência esperada** | As tabelas da Parte A; a tela; o código; o `git log --oneline` e o `git status`. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é a primeira coisa da Aula 2 (BE-SA1, seção 18). |

**Procedimento de conferência.**

1. **Olhe a Parte A no caderno** (V1). Peça: "me conte uma linha da segunda tabela". O aluno diz o dado, de quem é e por quê.
2. **Olhe a tela** (V2 e V4): 80, 95 e 70; anos 2015, 2019 e 2012; `Em manutenção: 1`.
3. **Role o código de cima a baixo** (V3): não há `string[]` nem `int[]`. Há três `new Maquina()` e um `Maquina[]`.
4. **Pergunte** (V5): "Aponte a classe. Agora aponte um objeto. Quantos existem?" E depois: "O supervisor quer guardar o fabricante. Onde você começa a mexer?"
5. **No Terminal** (V6): `git log --oneline` com dois commits e `git status` com `working tree clean`.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | Os três limites errados foram achados, e a tabela "De quem é este dado?" está preenchida com o porquê. | | |
| V2 | A classe `Maquina` tem os atributos pedidos, e os limites são os das placas: 80, 95 e 70. | | |
| V3 | O programa não tem mais os vetores paralelos. Há três `new Maquina()` e um vetor de máquinas. | | |
| V4 | A tela é igual à esperada, com o ano e a contagem. | | |
| V5 | O aluno explica a diferença entre a classe e o objeto e sabe em que lugar entra um dado novo. | | |
| V6 | O `git log --oneline` mostra dois commits com mensagens que dizem o que foi feito, e o `git status` mostra `working tree clean`. | | |

**Casos de dúvida** (propostas da v0.1, aprovadas em 25/12/2026):

- **Os nomes dos atributos são outros**, como `Limite` ou `Temperatura`: V2 atende, se o nome diz o que é. `Temperatura` pede uma pergunta: "é a de agora ou a máxima?".
- **O aluno criou os objetos direto no vetor**, com `maquinas[0] = new Maquina();`: está certo. V3 pede três fichas e um vetor, e não três variáveis.
- **O aluno copiou os limites da planilha:** V2 e V4 "ainda não". Pergunte: "de onde veio este 70?".
- **O ano ficou fora:** V4 "ainda não"; V2 e V3 podem atender.
- **O contador mostra 0:** compare o texto do `if` com o da ficha, letra por letra. É quase sempre o acento.
- **A tabela tem outro alinhamento:** V4 atende, se os dados estão certos.
- **O aluno corrigiu a planilha também:** elogie a intenção e pergunte se o supervisor sabe. O combinado é anotar o erro e avisar o dono do arquivo.
- **Um commit só, com tudo:** V6 "ainda não". O primeiro guarda o programa antigo, para comparar depois.
- **O aluno terminou só até a Parte C:** V1 e V2 podem atender. A Parte D fica para o começo da Aula 2.

**Exemplos de devolutiva em voz baixa, no computador do aluno:**

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Cada máquina está na própria ficha. Agora ninguém troca o limite sem ver." | "Conte para um colega onde entra um campo novo." |
| Limites da planilha | "A classe e o vetor estão certos." | "Compare a sua tela com as placas." |
| Vetores antigos ainda lá | "As três fichas estão completas." | "Quem ainda usa o vetor `limites`? Apague e veja quem reclama." |

## 4. AT02 — A dinâmica das cartas

A dinâmica de grupo serve para introduzir um assunto e precisa ter objetivo claro (MSEP p. 121). Aqui o objetivo é um só: sentir a diferença entre dado solto e ficha.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT01: explicar por que os dados andam juntos. BE-CS02: comparar a mesma ordem nas duas rodadas. |
| **Como será avaliado** | Em grupos de quatro. O docente passa pelas mesas e lê a tabela. |
| **Instrumento** | A tabela da AT02, no caderno. Sem nota. |
| **Evidência esperada** | Três linhas erradas na rodada A, nenhuma na B, e as duas frases do fim. |
| **Estratégia de feedback** | Imediato: o próprio grupo compara a mesa com a AT01. |
| **Recuperação** | Contínua: a ficha volta em papel na AT03 para quem precisar. |

## 5. Pensamento analítico (BE-CS02): primeira observação

**BE-CS02 — Demonstrar pensamento analítico** (PC p. 49). Critério gradual BE-SA1-CR05: "Pensamento analítico: separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Compara linha por linha antes de concluir | AT02 e AT05, Parte A | |
| Percebe que o total continua certo e mesmo assim há erro | AT02 | |
| Separa o status da máquina do status da ordem e diz por quê | AT05, Parte A | |
| Testa uma parte antes de seguir para a próxima | AT05, Partes C e D | |
| Escreve o que decidiu e por quê | AT05, registro de decisões | |

## 6. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 2 começa pela frase com mais vermelhos.

## 7. Observação das atividades de ensino (AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam certo, no passo 4 da AT03, que os gols da Bia não mudam;
- criaram a `bia` sem escrever a classe de novo;
- chegaram ao `Prontos para a missão: 2` na AT04;
- fizeram a AT06 e explicaram as duas linhas iguais.

Se menos da metade da turma terminar o passo 3 da AT03 no tempo, o docente cria a `bia` no projetor antes do passo 4.

## 8. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01: o que retomar | AT05: V1 a V6 (quais "sim") | Ajuste pedido | Usou a AT07? | Anotação BE-CS02 |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
