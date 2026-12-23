# Aula 8 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapa 7: entrega)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula08` e salve nela os projetos de treino de hoje. O trabalho da SA2 continua no repositório, em `LOG\Aula04\SA1_FechamentoTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Prática guiada: a parada nos boxes | Individual, no Visual Studio, junto com o docente | 12 min | E2 |
| AT02 | Jogo: detetive do código | Equipes de 4, com os dedos | 18 min | E2 |
| AT03 | Correção comentada do teste de mesa | Dupla, no papel | 17 min | E3 |
| AT04 | O que falta no meu trabalho? | Individual, no computador | 13 min | E3 |
| AT05 | **Prova prática da SA2:** a entrega do classificador da P-07 | Individual, no computador e no papel | 100 min | E4 |
| AT06 | Complementar: a parada diz o que fazer | Individual, no Visual Studio | 15 min | Para quem entregar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 100 min | No lugar do enunciado da AT05, por indicação do docente |

A autoavaliação da SA2 é uma folha separada, preenchida na E5 (`Autoavaliacao_SA2.md`).

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_ControleDoVideogame`: exemplo resolvido da revisão (Material Teórico, seção 3);
    - `AT01_ParadaNosBoxes`: o ponto de partida da AT01;
- pasta `Atividades/drawio`: `Exemplo_ControleDoVideogame.drawio`, o fluxograma do exemplo.

Guias das ferramentas (pasta `../../Ferramentas`), os mesmos da Aula 7: draw.io, seção 13; Visual Studio, seções 10, 13 e 14; Git, seção 18.

---

## AT01 — Prática guiada: a parada nos boxes

- **Contextualização:** num jogo de corrida (fictício), o painel mostra o desgaste dos pneus e o combustível, de 0 a 100. A equipe quer um aviso para o piloto: quando parar nos boxes.
- **Objetivo:** completar uma decisão com recusa e três situações, colocando as perguntas na ordem certa e usando o operador lógico adequado.
- **Tempo estimado:** 12 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT01_ParadaNosBoxes`; Material Teórico, seções 2 e 3.
- **Conhecimentos envolvidos:** 3.4 Condicionais (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB02 — Utilizar tomada de decisão para elaboração do algoritmo; LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas; LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29).
- **Requisitos:** ter acompanhado o exemplo do controle do videogame; pasta `LOG\Aula08` criada, com o projeto copiado.
- **Entregáveis:** o projeto `LOG\Aula08\AT01_ParadaNosBoxes` completo; a tabela de testes.
- **Critérios de avaliação:** formativa, sem nota. O programa compila sem erros e dá o aviso certo nos 7 casos.
- **Evidências esperadas:** o programa executando na tela; a tabela preenchida.

**A regra do jogo:**

| Quando | O painel mostra |
|---|---|
| desgaste ou combustível fora de 0 a 100 | `Leitura inválida: confira o painel.` |
| desgaste ≥ 90 **ou** combustível ≤ 5 | `BOX AGORA` |
| desgaste ≥ 70 **ou** combustível ≤ 20 | `PREPARE A PARADA` |
| nos outros casos | `SIGA NA PISTA` |

**Enunciado.**

1. Abra `LOG\Aula08\AT01_ParadaNosBoxes`. O programa já lê os dois valores, já recusa a leitura inválida e já tem o `else`.
2. Execute com desgaste **95** e combustível **3**. Aparece `SIGA NA PISTA`: faltam as duas perguntas.
3. No lugar do comentário `// Escreva aqui os dois else if: BOX AGORA e PREPARE A PARADA.`, escreva os dois `else if`. Antes, decida: qual vem primeiro?
4. **Antes de executar**, escreva na tabela o aviso certo pela regra. Depois execute.

| Caso | Desgaste | Combustível | Pela regra | Apareceu |
|---|---|---|---|---|
| 1 | 69 | 21 | | |
| 2 | 70 | 50 | | |
| 3 | 40 | 20 | | |
| 4 | 89 | 6 | | |
| 5 | 90 | 50 | | |
| 6 | 40 | 5 | | |
| 7 | 101 | 50 | | |

**Pergunta.** Por que o desgaste usa `>=` e o combustível usa `<=`? ______________________________________

---

## AT02 — Jogo: detetive do código

- **Contextualização:** alguém mexeu no programa do controle do videogame. O slide mostra o código e uma leitura. A sua equipe descobre se há defeito e qual é.
- **Objetivo:** reconhecer, lendo o código, os quatro defeitos mais comuns das decisões encadeadas.
- **Tempo estimado:** 18 min (2 para as regras, 7 rodadas de cerca de 1 min e meio e 5 para o bônus e o fechamento).
- **Recursos:** os slides das rodadas; a regra e as opções abaixo; o placar no quadro; Material Teórico, seções 3 e 4.
- **Conhecimentos envolvidos:** 3.4 Condicionais (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas; LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição; LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado o exemplo do controle do videogame.
- **Entregáveis:** a tabela de respostas da equipe.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe acerta pelo menos 5 das 7 rodadas e aponta a linha do defeito quando o docente pede.
- **Evidências esperadas:** as respostas da equipe; as explicações na conferência.

**A regra certa do controle**, na ordem:

1. bateria ou sinal fora de 0 a 100: `Leitura inválida: confira o controle.`
2. bateria ≤ 5 **ou** sinal ≤ 10: `SEM JOGO: carregue ou chegue mais perto.`
3. bateria ≤ 20 **ou** sinal ≤ 40: `ALERTA: salve o jogo.`
4. nos outros casos: `PRONTO: pode jogar.`

**As cinco respostas possíveis (número de dedos):**

| Dedos | O que há no programa |
|---|---|
| 1 | As perguntas estão na **ordem** trocada |
| 2 | Tem `&&` no lugar de `\|\|` |
| 3 | Faltou o **igual** (`<` no lugar de `<=`) |
| 4 | A **recusa** está no lugar errado |
| 5 | **Não há defeito** |

**Como jogar.**

1. Formem equipes de 4.
2. O slide mostra o programa, uma leitura e o que apareceu na tela. A equipe tem **30 segundos** para ler o código.
3. Ao sinal do docente, todas as equipes levantam **ao mesmo tempo** a mão com o número de dedos da resposta.
4. Cada acerto vale **1 ponto**. O docente pede a uma equipe que aponte a linha.
5. A **pergunta bônus** é respondida por escrito e vale 2 pontos.

**Tabela de respostas.** Equipe: ______________________________

| Rodada | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Dedos (1 a 5) | | | | | | | |
| Acertou? | | | | | | | |

**Pergunta bônus.** Nas rodadas 1 e 2, os dois programas erram a mesma leitura (bateria 3, sinal 80) do mesmo jeito. Escreva **outra leitura** em que um acerta e o outro erra: bateria ______, sinal ______.

---

## AT03 — Correção comentada do teste de mesa

- **Contextualização:** o docente devolve a folha da Parte B da Aula 7, já corrigida. Antes da prova, você e um colega conferem o que ficou errado e treinam mais cinco leituras.
- **Objetivo:** corrigir o teste de mesa da P-07 e explicar qual pergunta decide cada leitura.
- **Tempo estimado:** 17 min (6 para a folha devolvida, 8 para as leituras novas e 3 para a conferência).
- **Recursos:** a folha da Aula 7 devolvida; esta tabela; lápis. **Sem computador.**
- **Conhecimentos envolvidos:** 3.4 Condicionais (PC p. 29). O teste de mesa é uma técnica de verificação, ligada à LOG-CB09 (LOG-SA2, seções 11, 13 e 16).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição; LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** a folha da Aula 7. Quem faltou na Aula 7 faz só a tabela nova.
- **Entregáveis:** a folha da Aula 7 corrigida, a lápis ou com outra cor; a tabela nova.
- **Critérios de avaliação:** formativa, sem nota. A dupla acerta pelo menos 4 das 5 leituras novas e explica qual sensor decidiu cada uma.
- **Evidências esperadas:** as duas tabelas; a explicação de um para o outro.

**Enunciado.**

1. Troquem as folhas da Aula 7. Para cada linha errada, **quem acertou explica** ao colega qual pergunta foi respondida errado. O dono da folha corrige.
2. Preencham a tabela nova, um de cada vez, falando em voz alta: "Inválida? Não. CRÍTICO? ...". Depois do primeiro **Sim**, as perguntas seguintes ficam com `—`.

| Linha | Temperatura (°C) | Vibração (mm/s) | 1. Inválida? | 2. CRÍTICO? | 3. ATENÇÃO? | Faixa | Que sensor decidiu? |
|---|---|---|---|---|---|---|---|
| D1 | 70,0 | 6,9 | | | | | |
| D2 | 84,9 | 11,0 | | | | | |
| D3 | 0,0 | 0,1 | | | | | |
| D4 | 150,1 | 3,0 | | | | | |
| D5 | 69,9 | 10,9 | | | | | |

---

## AT04 — O que falta no meu trabalho?

- **Contextualização:** antes de entregar um programa, a equipe confere uma lista. Hoje, você confere o seu trabalho da SA2 e anota o que vai terminar na prova.
- **Objetivo:** descobrir o que já está pronto e o que falta no repositório da SA2, com o Terminal e uma execução rápida.
- **Tempo estimado:** 13 min.
- **Recursos:** computador; Terminal; Visual Studio; o seu repositório; Material Teórico, seção 6; Guia do Git, seção 18.
- **Conhecimentos envolvidos:** 6.2 Comandos iniciais (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** o repositório `LOG\Aula04\SA1_FechamentoTurno`.
- **Entregáveis:** a lista preenchida. Ela é o seu plano para a prova.
- **Critérios de avaliação:** formativa, sem nota. A lista mostra o que está de verdade no repositório.
- **Evidências esperadas:** a lista preenchida; o `git status` e o `git log --oneline` na tela.

**Enunciado.** **Não mude nada ainda**: só confira e marque.

| Confira | Como | Está pronto? | O que falta |
|---|---|---|---|
| 1. O programa tem as três faixas | Execute com 72,0 e 3,0: deve aparecer ATENÇÃO | ( ) Sim ( ) Não | |
| 2. O programa recusa leitura inválida | Execute com 200 e 3,0 | ( ) Sim ( ) Não | |
| 3. O fluxograma tem três losangos, na ordem do código | Abra o `SA2_Fluxograma_P07.drawio` no draw.io | ( ) Sim ( ) Não | |
| 4. O relato do defeito está completo | A folha da Parte D da Aula 7, devolvida | ( ) Sim ( ) Não | |
| 5. Tudo está gravado no Git | `git status`: deve aparecer `working tree clean` | ( ) Sim ( ) Não | |
| 6. O histórico tem 8 commits | `git log --oneline` | ( ) Sim ( ) Não | |

> Encontrou `working tree clean`, mas com menos de 8 commits? Não apague nem refaça commits antigos. O critério pede **pelo menos 4** commits com mensagens que descrevem a mudança. Em caso de dúvida, chame o docente.

---

## AT05 — Prova prática da SA2: a entrega do classificador da P-07

- **Contextualização:** a manutenção da Metalúrgica Horizonte vai receber hoje o alerta da prensa P-07. Antes de aceitar, o supervisor (o docente) testa o programa com uma bateria de casos e pede que você explique como ele decide. Os limites são didáticos, não são norma técnica.
- **Objetivo:** entregar o classificador da P-07 completo, testado, explicado e versionado.
- **Tempo estimado:** 100 min (Parte A 45, Parte B 20, Parte C 20, Parte D 15). A conversa com o docente, de cerca de 4 min, acontece dentro desse tempo.
- **Recursos:** o seu repositório; o caderno das aulas; o Material Teórico; os exemplos; os guias das ferramentas; Visual Studio, draw.io e Terminal. **Não vale** consultar colegas, conversar por mensagem nem pedir o código a um assistente de inteligência artificial.
- **Conhecimentos envolvidos:** 3.4 Condicionais (PC p. 29); 6.2 Comandos iniciais (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB02 — Utilizar tomada de decisão para elaboração do algoritmo; LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas; LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição; LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CS02 — Demonstrar pensamento analítico (PC p. 30).
- **Requisitos:** a lista da AT04 preenchida.
- **Entregáveis:** o repositório com o commit `Versão entregue da SA2`; as folhas das Partes B e C; o relato do defeito, se ainda faltava.
- **Critérios de avaliação:** **somativa**, pelos critérios CR01 a CR06 da SA2, no fim desta atividade.
- **Evidências esperadas:** o programa executando a bateria do docente; o fluxograma; o relato do defeito; o `git log --oneline`; a explicação escrita e falada.

**O que você já fez vale.** Se o fluxograma e o relato do defeito da Aula 7 estão completos, **não refaça**: passe para a próxima parte.

**A regra da P-07**, na ordem em que o programa pergunta:

| Ordem | Quando | O programa mostra |
|---|---|---|
| 1 | temperatura fora de 0 a 150 °C **ou** vibração fora de 0 a 50 mm/s | `Leitura inválida: confira o sensor.` |
| 2 | temperatura ≥ 85 °C **ou** vibração ≥ 11 mm/s | `Faixa: CRÍTICO` |
| 3 | temperatura ≥ 70 °C **ou** vibração ≥ 7 mm/s | `Faixa: ATENÇÃO` |
| — | nos outros casos | `Faixa: NORMAL` |

### Parte A — Termine o que falta (45 min)

Siga a sua lista da AT04. A cada item terminado, grave um commit com uma mensagem que diga **o que mudou**.

1. **Programa:** as três faixas e a recusa, no projeto `SA2_AlertaP07`.
2. **Fluxograma:** três losangos na ordem do código, com Sim e Não em todas as saídas, no arquivo `SA2_Fluxograma_P07.drawio`.
3. **Relato do defeito:** se não fez na Aula 7, faça agora a Parte D da AT05 da Aula 7, com o projeto `SA2_VersaoAntiga_P07`.

### Parte B — Teste antes de entregar (20 min)

Escreva primeiro a faixa **pela regra**. Só depois execute e escreva o que apareceu. Se não conferir, corrija o programa e execute de novo **todos** os casos.

Nome: ______________________________

| Caso | Temperatura (°C) | Vibração (mm/s) | Pela regra | Apareceu | Confere? |
|---|---|---|---|---|---|
| P1 | 30,0 | 1,5 | | | |
| P2 | 69,5 | 6,5 | | | |
| P3 | 70,0 | 4,0 | | | |
| P4 | 50,0 | 7,0 | | | |
| P5 | 85,0 | 5,0 | | | |
| P6 | 58,0 | 11,0 | | | |
| P7 | -1,0 | 3,0 | | | |
| P8 | 90,0 | 51,0 | | | |

### Parte C — Explique o seu programa (20 min)

Nome: ______________________________

1. **Separe a regra.** Escreva as perguntas que o programa faz, na ordem. Para cada uma, diga quantas comparações ela tem.

    ________________________________________________________________________

    ________________________________________________________________________

2. **A ordem.** Com 90,0 °C e 12,5 mm/s, as perguntas do CRÍTICO e da ATENÇÃO dariam **Sim**. O que apareceria se a da ATENÇÃO viesse primeiro? Por que isso seria um problema na fábrica?

    ________________________________________________________________________

    ________________________________________________________________________

3. **A recusa.** Por que a leitura inválida é a primeira pergunta? Use o caso P8 na explicação.

    ________________________________________________________________________

    ________________________________________________________________________

Durante a prova, o docente passa no seu computador e conversa com você sobre essas respostas. A conversa e o texto contam juntos.

### Parte D — Entregue (15 min)

1. No topo do `Program.cs` da SA2, acrescente uma linha de comentário com o seu nome: `// Autor(a): ... Entrega da SA2 (Aula 8).`
2. Salve (**Ctrl + S**) e execute uma última vez, com o caso P5.
3. No Terminal, na pasta da solução:

```text
git status
git add .
git commit -m "Versão entregue da SA2"
git log --oneline
git status
```

4. Confira: o primeiro commit da lista é `Versão entregue da SA2`, e o último `git status` mostra `nothing to commit, working tree clean`.
5. Chame o docente e deixe as folhas das Partes B e C na mesa.

**Critérios da prova** (os da LOG-SA2, seção 14):

| Critério | Capacidades | Atende quando... |
|---|---|---|
| CR01 | LOG-CB02, LOG-CB08 | Classifica corretamente todos os casos da bateria, inclusive os valores-limite 70 °C, 85 °C, 7 mm/s e 11 mm/s. |
| CR02 | LOG-CB07 | Combina as condições de temperatura e vibração com o operador lógico adequado (qualquer um dos sensores aciona a faixa). |
| CR03 | LOG-CB04 | O fluxograma usa o símbolo de decisão com saídas rotuladas e corresponde à ordem dos testes no código. |
| CR04 | LOG-CB13 | Usa ponto de interrupção e inspeção de variáveis para localizar o defeito da versão fornecida e registra a linha e a causa. |
| CR05 | LOG-CB14 | O repositório local tem pelo menos quatro commits cujas mensagens descrevem a mudança feita. |
| CR06 | LOG-CS02 | Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis). |

---

## AT06 — Complementar: a parada diz o que fazer

- **Contextualização:** o piloto gostou do aviso `BOX AGORA`, mas quer saber **o que fazer** na parada: trocar os pneus, abastecer ou as duas coisas.
- **Objetivo:** usar o `&&` numa decisão encadeada e escolher a posição da pergunta mais restrita.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; o seu programa da AT01; Material Teórico, seção 2.
- **Conhecimentos envolvidos:** 3.4 Condicionais (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas; LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29).
- **Requisitos:** a AT05 entregue ao docente.
- **Entregáveis:** o projeto `LOG\Aula08\AT06_ParadaComMotivo`; a resposta da pergunta.
- **Critérios de avaliação:** formativa, sem nota. O programa dá a mensagem certa nos 5 casos, e a resposta explica a posição do `&&`.
- **Evidências esperadas:** o programa executando os casos.

**Enunciado.** **Não altere o repositório entregue.**

1. Crie o projeto `AT06_ParadaComMotivo` em `LOG\Aula08` e copie para ele o código da sua AT01.
2. Troque a pergunta do `BOX AGORA` por **três** perguntas, que mostram:
    - `BOX AGORA: trocar os pneus e abastecer`, quando os **dois** estão ruins;
    - `BOX AGORA: trocar os pneus`, quando só o desgaste está ruim;
    - `BOX AGORA: abastecer`, quando só o combustível está ruim.
3. Teste:

| Desgaste | Combustível | Pela regra | Apareceu |
|---|---|---|---|
| 95 | 3 | | |
| 95 | 50 | | |
| 40 | 5 | | |
| 70 | 50 | | |
| 101 | 50 | | |

4. **Pergunta.** Se a pergunta com `&&` fosse a última das três, o que apareceria com 95 e 3? Por quê? ____________________________

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na prova, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 100 min, no lugar do enunciado da AT05. As tabelas e as perguntas das Partes B e C são as mesmas.
- **Recursos:** as telas abaixo; os mesmos da AT05.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** **somativa**, pelos mesmos critérios CR01 a CR06. O docente anota no registro que você usou o roteiro.
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Veja onde você parou.** No Terminal, na pasta `LOG\Aula04\SA1_FechamentoTurno`, digite `git log --oneline`. Compare com os commits abaixo e comece pelo primeiro que falta:

| Se o último commit é... | Comece pelo... |
|---|---|
| `Classifica a leitura da P-07 em CRÍTICO ou não` | Passo 2 |
| `Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL` | Passo 3 |
| `Recusa leituras fora da faixa do sensor` | Passo 4 |
| `Fluxograma com as três faixas e a recusa` | Passo 5 |

**Passo 2 — As três faixas.** Troque o `else` do NÃO CRÍTICO por um `else if` (a pergunta da ATENÇÃO) e um `else` (NORMAL). O modelo é o `Exemplo_ControleDoVideogame`. Teste 72,0 e 3,0. Grave o commit:

![O commit das três faixas](../../Ferramentas/img/git_18_commit_tres_faixas.png)

**Passo 3 — A recusa.** Escreva a recusa **antes** do CRÍTICO, que passa a ser `else if`. São 4 comparações ligadas por `||`: duas da temperatura e duas da vibração. Teste 200 e 3,0. Grave o commit:

![O commit da recusa](../../Ferramentas/img/git_19_commit_recusa.png)

**Passo 4 — O fluxograma.** Três losangos, um embaixo do outro, cada um na seta **Não** do anterior (Guia do draw.io, seção 13). Salve com o mesmo nome e grave o commit:

![O commit do fluxograma e o histórico com 8 commits](../../Ferramentas/img/git_20_commit_fluxograma_e_historico.png)

**Passo 5 — O relato do defeito, se faltou.** No projeto `SA2_VersaoAntiga_P07`, marque o ponto de interrupção na linha 15 e inicie com F5. Digite a leitura que sai errada e compare as variáveis da janela **Locais** com a regra:

![O ponto de interrupção na linha 15 da versão antiga](../../Aula_007/img/vs_p07_ponto_de_interrupcao.png)

**Passo 6 — Partes B e C.** Preencha a tabela e responda às três perguntas da AT05. Nas perguntas 2 e 3, pense em qual pergunta dá o **primeiro Sim**.

**Passo 7 — A entrega.** Faça a Parte D da AT05. O fim do Terminal deve ficar assim (os códigos do começo da linha serão outros):

```text
> git log --oneline
cea9577 Versão entregue da SA2
7d68cbe Fluxograma com as três faixas e a recusa
1a2a49e Recusa leituras fora da faixa do sensor
c6e0bcd Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL
f88d748 Classifica a leitura da P-07 em CRÍTICO ou não
29e8ebe Fluxograma da faixa CRÍTICO da P-07
3d7e135 Mostra as horas efetivas
d0c38cc Acrescenta o nome da autora no cabeçalho
14977e1 Versão entregue da SA1
> git status
On branch master
nothing to commit, working tree clean
```
