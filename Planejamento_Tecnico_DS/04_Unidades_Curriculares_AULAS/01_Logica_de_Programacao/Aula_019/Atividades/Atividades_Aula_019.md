# Aula 19 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Pessoas, times, empresa e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula19` e copie para ela os arquivos de hoje. **O repositório do trio continua onde está**, em `LOG\Aula18`: não copie para outro lugar.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Duas ideias para a mesma falta: provocar e resolver um conflito | Individual, no Terminal e no Bloco de Notas | 32 min | E2 |
| AT02 | Quem fica? Decidir sem computador | Em trios, com as cartas | 16 min | E3 |
| AT03 | Três pedidos, e um conflito marcado | Em trios, cada um no seu computador | 29 min | E4 |
| AT04 | **Desafio:** resolver o conflito do trio | Cada um resolve; depois, o trio compara | 38 min | E5 |
| AT05 | O rascunho do parecer técnico | Individual, dentro do repositório do trio | 32 min | E7 |
| AT06 | Complementar: o conflito que o Git não vê | Individual | 20 min | Para quem terminar a AT04 antes do tempo |
| AT07 | Apoio: a AT04 em passos menores | Individual, com o docente | O mesmo da AT04 | Junto com ela, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`: `AT01_DuasIdeias`, `Pedidos`, `parecer` e `pedido_extra_AT06.txt`;
- `Atividades/Cartas_Quem_Fica.pdf`: os 6 conflitos da AT02;
- `Atividades/Lista_da_Mesclagem.pdf`: fica na mesa a aula toda.

**O trio** é o mesmo da Aula 18, com os mesmos números:

| | Nome | Pedido de hoje |
|---|---|---|
| **Pessoa 1** | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | 1, da manutenção |
| **Pessoa 2** | | 2, da operação |
| **Pessoa 3** | | 3, da supervisão |

---

## AT01 — Duas ideias para a mesma falta

- **Contextualização:** o plano de jogo da final diz `Falta: Nina chuta direto`. No mesmo dia, duas pessoas têm uma ideia para essa linha. Você vai fazer o papel das duas.
- **Objetivo:** provocar um conflito, ler as três marcas, resolver e gravar. Depois, desistir de outro.
- **Tempo estimado:** 32 min (Parte A 12, Parte B 12, Parte C 8).
- **Recursos:** Terminal; Bloco de Notas; pasta `AT01_DuasIdeias`; `Lista_da_Mesclagem.pdf`; Material Teórico, seções 2 a 5 e 10; Guia do Git, seções 41, 42 e 45.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** pasta `AT01_DuasIdeias` copiada para `LOG\Aula19`.
- **Entregáveis:** as respostas das três partes.
- **Critérios de avaliação:** formativa, sem nota. O aluno diz de quem é cada lado do conflito e grava o arquivo sem as marcas.
- **Evidências esperadas:** o histórico com o desenho das duas linhas, no fim da Parte B.

#### Parte A — Provoque (12 min)

1. Abra o Terminal na pasta `AT01_DuasIdeias` e crie o repositório:

```text
git init
git branch -M main
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
git add .
git commit -m "Plano de jogo da final"
```

2. **A ideia da Lia.** Crie a *branch*: `git switch -c ideia-da-lia`. No Bloco de Notas, complete a linha da falta. Salve, **feche** e grave com `Falta no canto esquerdo`:

```text
Falta: Nina chuta direto, no canto esquerdo
```

3. **A outra ideia.** Volte com `git switch main`. Abra o arquivo de novo: a linha está como no começo? ( ) Sim ( ) Não. Complete com a outra ideia, salve, **feche** e grave com `Falta por cima da barreira`:

```text
Falta: Nina chuta direto, por cima da barreira
```

4. **O seu palpite.** O Git vai juntar as duas ideias sozinho? ( ) Sim ( ) Não
5. Junte: `git merge ideia-da-lia`. Que palavra em maiúsculas apareceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Digite `git status`. Que arquivo está em `both modified`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Veja o arquivo: `type plano_de_jogo.txt`. Complete a tabela:

| No arquivo | De quem é a ideia |
|---|---|
| O que está **em cima** da divisória `=======` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| O que está **embaixo** da divisória | |

> **Não se assuste.** O Git escreveu a pergunta dentro do arquivo. Nada foi perdido.

#### Parte B — Resolva (12 min)

1. **Leia.** As duas ideias podem valer ao mesmo tempo? ( ) Sim ( ) Não
2. **Escreva.** Abra o arquivo no Bloco de Notas. Deixe **uma** linha de falta, com as duas ideias. Apague as três marcas. Salve e feche.
3. **Confira.** `type plano_de_jogo.txt`: o arquivo tem 5 linhas, e nenhuma marca? ( ) Sim ( ) Não
4. **Grave:**

```text
git add .
git status
git commit -m "Junta as duas ideias da falta"
```

5. O `git status` disse `All conflicts fixed but you are still merging`. O que ainda faltava? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Veja o desenho: `git log --oneline --graph`. Quantas linhas se encontram no último commit? \_\_\_\_\_\_
7. Os commits da Lia e da `main` continuam no histórico? ( ) Sim ( ) Não. Por que isso importa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — Desista sem perder nada (8 min)

O Caio quer a Bia na lateral. Na `main`, alguém já pôs o Davi.

1. Crie `ideia-do-caio`, troque `Lateral: Leo` por `Lateral: Bia`, salve, feche e grave `Bia na lateral`.
2. Volte para a `main`, troque `Lateral: Leo` por `Lateral: Davi`, salve, feche e grave `Davi na lateral`.
3. Junte: `git merge ideia-do-caio`. Deu conflito? ( ) Sim ( ) Não
4. Dá para escrever uma linha que atenda aos dois? ( ) Sim ( ) Não. Quem deveria decidir? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Essa pessoa não está na sala. Desista: `git merge --abort`.
6. Confira com `git status` e `type plano_de_jogo.txt`. Quem está na lateral da `main`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. A ideia do Caio foi perdida? Onde ela está? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT02 — Quem fica?

- **Contextualização:** seis conflitos de verdade, de jogos, times e programas. Nenhum precisa de computador: precisa de leitura.
- **Objetivo:** decidir o que fazer com os dois lados, e saber quando a decisão não é sua.
- **Tempo estimado:** 16 min (Parte A 9, Parte B 7).
- **Recursos:** as cartas; `Lista_da_Mesclagem.pdf`; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30); LOG-CS03 — Demonstrar inteligência emocional (PC p. 30).
- **Requisitos:** AT01 feita.
- **Entregáveis:** as duas tabelas.
- **Critérios de avaliação:** formativa, sem nota. O trio dá um motivo para cada decisão e reconhece quando precisa perguntar.
- **Evidências esperadas:** as linhas escritas na Parte B.

#### Parte A — Três montes (9 min)

Cada pessoa pega duas cartas e lê em voz alta: como era antes, o que cada lado escreveu e por quê. O trio decide o monte:

| Monte | Quando | Cartas |
|---|---|---|
| **Os dois cabem** | Dá para escrever uma versão que atende aos dois | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| **Só um vale** | Um lado já resolve tudo, ou o outro ficou velho | |
| **Precisa perguntar** | Os dois fazem sentido e se contradizem | |

Na carta que precisa de pergunta, a quem vocês perguntariam, e o quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Escrevam como fica (7 min)

Uma linha para cada carta. Na que precisa de pergunta, deixem em branco. **Sem as marcas.**

| Carta | Como fica |
|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | |
| 3 | |
| 4 | |
| 5 | |
| 6 | |

Na carta 4, um programa com 25 pontos e 1 de vantagem termina o set? ( ) Sim ( ) Não. Quem ficaria sem resposta se vocês escolhessem só um dos lados? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT03 — Três pedidos, e um conflito marcado

- **Contextualização:** o Monitor do Trio agradou, e três áreas da Metalúrgica Horizonte fizeram pedidos no mesmo dia. Dois deles vão se encontrar.
- **Objetivo:** atender ao seu pedido numa *branch*, abrir o *pull request* e ver o conflito aparecer no site.
- **Tempo estimado:** 29 min (Parte A 5, Parte B 10, Parte C 6, Parte D 8).
- **Recursos:** Visual Studio; Terminal; navegador; `Pedidos/pedido_1.txt`, `pedido_2.txt` ou `pedido_3.txt`; Guia do Git, seções 30, 32 a 34, 37 e 44.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos; 7.2 Pull Requests (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** o repositório `monitor-do-trio`, com as três melhorias da Aula 18 na `main`.
- **Entregáveis:** três *pull requests*: dois juntados e um em conflito.
- **Critérios de avaliação:** formativa. Quem ainda não atingiu o **LOG-SA4-CR01** na Aula 18 tem aqui uma nova oportunidade.
- **Evidências esperadas:** a tela do *pull request* em conflito.

#### Parte A — Leiam os três pedidos (5 min · em trio)

Cada pessoa lê o seu arquivo em voz alta. Completem juntos:

| Pedido | Quem pediu e por quê | Arquivo | Em que lugar |
|---|---|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | | | |
| 3 | | | |

**O palpite do trio:** que dois pedidos vão dar conflito? \_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Cada um atende ao seu (10 min · individual)

1. Comece do mais novo: `git switch main` e `git pull`.
2. Crie a *branch* que está no seu arquivo: `git switch -c NOME-DA-BRANCH`.
3. Faça a mudança, **exatamente no lugar indicado**. Pessoas 1 e 2: no Visual Studio. Pessoa 3: no Bloco de Notas.
4. Pessoas 1 e 2: executem (Ctrl + F5) e confiram a linha que o arquivo indica. Pessoa 3: confira o texto da tabela com o arquivo.
5. Grave e envie:

```text
git add .
git commit -m "A MENSAGEM DO SEU ARQUIVO"
git push -u origin NOME-DA-BRANCH
```

6. No site, abra o *pull request*, com as três partes da descrição.

#### Parte C — Revisem (6 min)

Pessoa 1 revisa a 2; a 2 revisa a 3; a 3 revisa a 1. Leia a descrição e a aba **Files changed**, deixe **um** comentário com Vi, Por quê e Sugestão, ou diga o que está bom, e responda ao que recebeu.

O pedido que revisei faz o que promete? ( ) Sim ( ) Não. Ele tem algum erro? ( ) Sim ( ) Não

#### Parte D — Juntem dois e olhem o terceiro (8 min · os três na mesma tela)

1. Juntem o pedido **1** e depois o pedido **3**. **Não juntem o 2.**
2. Abram o *pull request* do pedido **2**. Se a página não mudou, apertem F5. Que aviso apareceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. O botão **Merge pull request** está ligado? ( ) Sim ( ) Não. Que arquivo está em conflito? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. O pedido 3 também foi juntado depois. Por que ele não deu conflito? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. **Quem errou?** ( ) A pessoa 1 ( ) A pessoa 2 ( ) As duas ( ) Ninguém. Expliquem:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **Parem aqui.** Não cliquem em **Resolve conflicts**. Depois do intervalo, vocês resolvem no computador, onde dá para executar.

---

<div style="break-before: page"></div>

## AT04 — Desafio: resolver o conflito do trio

- **Contextualização:** a manutenção quer a palavra `OBSERVAR`. A operação quer `OK` no lugar de `normal`. Os dois pedidos estão certos, e o Git parou. A tabela que a supervisão pôs no README diz o que a fábrica espera das duas palavras juntas.
- **Objetivo:** resolver o conflito sem perder nenhum dos dois pedidos, com o programa compilando e passando nos casos de teste.
- **Tempo estimado:** 38 min (Parte A 8, Parte B 14, Parte C 6, Parte D 10).
- **Recursos:** Visual Studio; Terminal; navegador; `Lista_da_Mesclagem.pdf`; Material Teórico, seções 6 a 9; Guia do Git, seções 41 a 44.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos (PC p. 30). Retomado: 3.4 Condicionais (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** AT03 terminada: pedidos 1 e 3 juntados, pedido 2 em conflito.
- **Entregáveis:** um commit de mesclagem **de cada pessoa**, enviado; o *pull request* do pedido 2 juntado.
- **Critérios de avaliação:** **LOG-SA4-CR02**, registrado hoje: "Resolve o conflito de mesclagem preservando as duas alterações corretas e o programa volta a compilar e passar nos casos de teste."
- **Evidências esperadas:** o commit de mesclagem, os casos de teste preenchidos e a tela do programa.

**Os três resolvem o mesmo conflito**, cada um no seu computador e na sua *branch*. Depois, vocês comparam. A resolução da pessoa 2 é a que entra na `main`.

<img src="../img/cada_um_resolve.png" alt="As pessoas 1 e 3 criam resolucao-1 e resolucao-3 a partir da palavra-ok. A pessoa 2 fica na palavra-ok. As três trazem a main com git merge main, e só a da pessoa 2 entra na main" width="560">

#### Parte A — Abram o conflito nos três computadores (8 min)

1. Todos: `git switch main` e `git pull`.
2. Vão para a *branch* do pedido 2:

| Pessoa | Digite |
|---|---|
| **2** | `git switch palavra-ok` |
| **1** | `git switch palavra-ok` e depois `git switch -c resolucao-1` |
| **3** | `git switch palavra-ok` e depois `git switch -c resolucao-3` |

3. Todos: `git merge main`. Apareceu `CONFLICT`? ( ) Sim ( ) Não. Se não apareceu, chamem o docente.
4. **Combinado do trio: ninguém digita `git push` até os três terem visto o `CONFLICT`.** Conferido: ( ) 1 ( ) 2 ( ) 3
5. No Visual Studio, abra `Program.cs`. Se ele perguntar, aceite recarregar. Ache as marcas.

| | O que diz o código | De qual pedido é |
|---|---|---|
| Em cima (`HEAD`) | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Embaixo (`main`) | | |

#### Parte B — Resolva (14 min · individual)

1. **Antes de mexer**, use a tabela do `README.md` e preencha a coluna "Deve ser":

| Caso | Temperatura | Deve ser | Apareceu |
|---|---|---|---|
| P-03, hora 1 | 62,0 °C | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| P-03, hora 4 | 66,0 °C | | |
| P-07, hora 2 | 69,5 °C | | |
| P-09, hora 3 | 70,0 °C | | |
| P-07, hora 4 | 74,5 °C | | |

2. Escreva o final do método `Classificar` com os **dois** pedidos. Apague as três marcas. Salve.
3. Compile (Ctrl + Shift + B). Erros: \_\_\_\_ Avisos: \_\_\_\_. **Um aviso novo aqui quer dizer alguma coisa.** Clique nele e leia.
4. Execute (Ctrl + F5) e preencha a coluna "Apareceu". As duas colunas são iguais? ( ) Sim ( ) Não
5. A tela ainda termina com `Alertas no turno: 4`? ( ) Sim ( ) Não

> **Deu diferente?** Leia o método de cima para baixo com o valor 69,5, linha por linha, como no teste de mesa. Em que `return` ele sai?

#### Parte C — Grave e envie (6 min · individual)

1. Confira a Lista da Mesclagem, parte 3.
2. Grave:

```text
git add .
git status
git commit -m "Junta a main: OBSERVAR e OK"
```

3. Envie. Pessoa 2: `git push`. Pessoas 1 e 3: `git push -u origin resolucao-1` ou `resolucao-3`.
4. Veja o desenho: `git log --oneline --graph -6`. O código do meu commit de mesclagem: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — Comparem e juntem (10 min · em trio)

1. Ponham as três telas lado a lado, no método `Classificar`. As três resoluções são iguais? ( ) Sim ( ) Não. O que é diferente?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. As diferentes também passam nos cinco casos? ( ) Sim ( ) Não. Se só a da pessoa 2 falhar, ela corrige antes de juntar.
3. No site, no *pull request* do pedido 2, o aviso mudou para: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Juntem: **Merge pull request**, **Confirm merge** e **Delete branch**.
5. Todos: `git switch main`, `git pull` e executem. Os três computadores mostram `OK`, `OBSERVAR` e `ALERTA`? ( ) Sim ( ) Não

---

<div style="break-before: page"></div>

## AT05 — O rascunho do parecer técnico

- **Contextualização:** a direção da Metalúrgica Horizonte espera um parecer do trio: o que aconteceu, o que fazer e que serviço usar. Ele fica pronto na **Aula 20**. Hoje começa o texto, com as partes que vocês já podem escrever.
- **Objetivo:** escrever uma parte do parecer, só com fatos, e enviar numa *branch*.
- **Tempo estimado:** 32 min (Parte A 5, Parte B 20, Parte C 7).
- **Recursos:** Bloco de Notas; Terminal; pasta `parecer`; o Quadro de análise da Aula 17; `Caso_A_Semana_Perdida.pdf`; o repositório do trio.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos; 7 Versionamento em nuvem (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** o Quadro de análise do trio, da Aula 17.
- **Entregáveis:** uma parte do rascunho por pessoa, na nuvem.
- **Critérios de avaliação:** formativa. O critério do parecer, **LOG-SA4-CR03**, só é registrado na Aula 20.
- **Evidências esperadas:** as três *branches* `parecer-1`, `parecer-2` e `parecer-3` no site.

#### Parte A — Quem escreve o quê (5 min · em trio)

| Pessoa | Arquivo | De onde vêm os fatos |
|---|---|---|
| 1 | `1_o_que_aconteceu.md` | Quadro de análise, partes 1 e 2 |
| 2 | `2_o_que_a_empresa_mudou.md` | Quadro de análise, parte 3, e o caso, seções 4 e 5 |
| 3 | `3_o_que_nos_vivemos.md` | Os *pull requests* do trio e este caderno |

Um arquivo por pessoa. Vai dar conflito na hora de juntar? ( ) Sim ( ) Não. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Escreva (20 min · individual)

1. `git switch main`, `git pull` e `git switch -c parecer-1` (ou `-2`, ou `-3`).
2. Na pasta do repositório, crie a pasta `parecer` e copie para ela **só o seu** arquivo.
3. Abra no Bloco de Notas e escreva de 6 a 10 linhas. Troque as reticências e apague as linhas entre parênteses.

| Um bom parecer | Um parecer fraco |
|---|---|
| "Na sexta-feira, três correções sumiram do programa da linha." | "Deu problema no programa." |
| "Juntamos 6 *pull requests* e resolvemos 1 conflito." | "O GitHub é muito bom." |
| "Não havia um lugar único para a versão que vale." | "A culpa foi de quem copiou." |

4. Leia em voz baixa. Há alguma frase que o trio **não** consegue provar? Corte ou procure o fato.

#### Parte C — Grave e envie (7 min · individual)

```text
git add .
git commit -m "Rascunho do parecer: parte 1"
git push -u origin parecer-1
```

Troque o número pelo seu. **Não abra o *pull request* hoje:** a revisão do texto é na Aula 20.

O que ainda falta na minha parte: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT06 — Complementar: o conflito que o Git não vê

- **Contextualização:** duas mudanças em linhas distantes. O Git junta sem reclamar. O programa não compila.
- **Objetivo:** descobrir por que é preciso compilar e executar **depois de toda junção**, mesmo sem conflito.
- **Tempo estimado:** 20 min.
- **Recursos:** Visual Studio; Terminal; `pedido_extra_AT06.txt`.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos (PC p. 30). Retomado: 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** AT04 terminada, com a `main` atualizada.
- **Entregáveis:** a *branch* `treino-juncao` compilando, **só no seu computador**.
- **Critérios de avaliação:** formativa, sem nota. O aluno explica por que o Git não viu o problema.
- **Evidências esperadas:** a tela com `Leituras para observar: 4`.

**Nada desta atividade vai para a nuvem.** Não digite `git push`.

1. A partir da `main`, crie `nome-do-limite`. Troque o nome `TemperaturaDeObservacao` por `LimiteDeObservacao`, **nos dois lugares** em que aparece. Execute e grave: `Renomeia o limite de observar`.
2. Volte para a `main` e crie `conta-observar`. Siga o `pedido_extra_AT06.txt`. Execute e grave: `Conta as leituras para observar`.
3. As duas *branches* funcionam separadas? ( ) Sim ( ) Não
4. Volte para a `main` e crie `treino-juncao`. Junte as duas:

```text
git merge nome-do-limite
git merge --no-edit conta-observar
```

5. Apareceu `CONFLICT`? ( ) Sim ( ) Não. Agora compile. O que o Visual Studio diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Por que o Git não avisou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Corrija, execute e grave.

---

<div style="break-before: page"></div>

## AT07 — Apoio: a AT04 em passos menores

- **Contextualização:** é o mesmo desafio da AT04, com um passo por vez e a resposta esperada ao lado.
- **Objetivo:** resolver o conflito sem se perder entre o Terminal, o Visual Studio e o site.
- **Tempo estimado:** o mesmo da AT04.
- **Recursos:** os mesmos; Guia do Git, seções 41 a 46.
- **Conhecimentos envolvidos:** 7.3 Resolução de conflitos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento; LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** AT03 terminada.
- **Entregáveis:** os mesmos.
- **Critérios de avaliação:** os mesmos. O apoio não diminui o que o aluno atinge.
- **Evidências esperadas:** a tabela com os passos marcados e o commit de mesclagem.

A minha *branch* de hoje é: ( ) `palavra-ok`, pessoa 2 ( ) `resolucao-1` ( ) `resolucao-3`. Escreva esse nome onde estiver `BRANCH`. **VS** é o Visual Studio.

| Passo | Onde | Faça | Deve aparecer | Feito |
|---|---|---|---|---|
| 1 | Terminal | `git switch main` e `git pull` | `Fast-forward` | ( ) |
| 2 | Terminal | `git switch palavra-ok` | `Switched to` | ( ) |
| 3 | Terminal | Só pessoas 1 e 3: `git switch -c BRANCH` | `new branch` | ( ) |
| 4 | Terminal | `git merge main` | `CONFLICT` | ( ) |
| 5 | VS | Abra `Program.cs`. Com Ctrl + F, procure `<<<<` | A primeira marca | ( ) |
| 6 | Papel | Que palavra o lado de cima quer? E o de baixo? | Uma palavra por lado | ( ) |
| 7 | VS | Apague **só** as três linhas das marcas | Nenhuma marca | ( ) |
| 8 | VS | Leia o que sobrou, de cima para baixo. Ponha as perguntas na ordem: primeiro 70, depois 66 e, por último, a palavra para o resto | Três `return`, um para cada palavra do README | ( ) |
| 9 | VS | Ctrl + Shift + B | 0 erros e 0 avisos | ( ) |
| 10 | VS | Ctrl + F5, e os cinco casos | As três palavras | ( ) |
| 11 | Terminal | `git add .` e `git status` | `All conflicts fixed` | ( ) |
| 12 | Terminal | `git commit -m "Junta a main: OBSERVAR e OK"` | A *branch* entre colchetes | ( ) |
| 13 | Terminal | Pessoa 2: `git push`. As outras: `git push -u origin BRANCH` | A *branch* no fim | ( ) |

Travou? Digite `git status`. Quer recomeçar? `git merge --abort`, antes do passo 12, e volte ao passo 4.

---

<div style="break-before: page"></div>

## Confira a sua resolução

Nome: ______________________________ Commit de mesclagem: ____________

É o critério **LOG-SA4-CR02**. Marque o que você já fez. A última coluna é do docente.

| A minha resolução... | Eu | Docente |
|---|---|---|
| 1. não tem nenhuma das três marcas, e compila sem erros e sem avisos | ( ) | ( ) |
| 2. mostra `OBSERVAR`, o pedido da manutenção | ( ) | ( ) |
| 3. mostra `OK`, o pedido da operação | ( ) | ( ) |
| 4. passa nos cinco casos de teste | ( ) | ( ) |
| 5. está num commit de mesclagem meu, com mensagem, enviado para a nuvem | ( ) | ( ) |

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei explicar por que um conflito acontece. | | | |
| 2. Sei ler as três marcas e dizer de quem é cada lado. | | | |
| 3. Sei resolver sem perder o trabalho de ninguém. | | | |
| 4. Sei conferir com os casos de teste antes de gravar. | | | |
| 5. Sei conversar sobre um conflito sem procurar culpado. | | | |

Hoje, no conflito do trio, uma coisa que ajudou a decidir: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
