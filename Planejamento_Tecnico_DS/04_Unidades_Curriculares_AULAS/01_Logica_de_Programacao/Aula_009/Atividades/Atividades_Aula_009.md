# Aula 9 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno (abertura do projeto)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula09` e salve nela os treinos de hoje. O projeto da SA3 fica fora dela, em `LOG\SA3_MonitorDeTurno`, porque vai ser usado até a Aula 16.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A senha da fase: a repetição no papel e no fluxograma | Individual, no caderno e no draw.io | 18 min (15 e 3 depois da demonstração) | E2 |
| AT02 | Jogo: quantas vezes? | Equipes de 4, com os dedos | 20 min | E3 |
| AT03 | Prática guiada: o narrador da partida | Individual, no Visual Studio, junto com o docente | 30 min | E4 |
| AT04 | Planejamento em grupo: o quadro do Monitor de Turno | Grupos de 4, com papel e post-it | 22 min | E5 |
| AT05 | **Desafio da SA3:** o menu que volta até Sair | Individual, no Visual Studio e no Terminal | 67 min | E6 |
| AT06 | Complementar: adivinhe a camisa do craque | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 67 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_Vidas` e `Exemplo_VoltasNaPista`: exemplos resolvidos do Material Teórico;
    - `AT01_SenhaDaFase`: o programa pronto da AT01, para conferir no fim;
    - `AT03_NarradorDaPartida`: o ponto de partida da AT03;
- pasta `Atividades/drawio`:
    - `Exemplo_Vidas.drawio` e `Exemplo_VoltasNaPista.drawio`: os fluxogramas dos exemplos;
    - `AT01_SenhaDaFase.drawio`: as caixas da AT01, sem as setas.

Guias das ferramentas (pasta `../../Ferramentas`):

- draw.io: seção 14 (a seta que volta);
- Visual Studio: seções 2 a 5 (criar um projeto), 10 (abrir um projeto pronto) e 15 (encerrar um programa que nunca para);
- Git: seção 19 (um repositório novo para o projeto da SA3).

---

## AT01 — A senha da fase

- **Contextualização:** num jogo, uma fase secreta só abre com a senha certa. Enquanto a senha estiver errada, o jogo pergunta de novo.
- **Objetivo:** acompanhar uma repetição no papel, volta por volta, e desenhar a seta que volta no fluxograma.
- **Tempo estimado:** 15 min, mais 3 min depois da demonstração do docente (parte C).
- **Recursos:** este caderno; draw.io, com o arquivo `AT01_SenhaDaFase.drawio`; Guia do draw.io, seção 14; Material Teórico, seções 2 e 3.
- **Conhecimentos envolvidos:** 1.2.3 Repetição; 3.5 Laços de repetição (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado o exemplo das vidas no fluxograma.
- **Entregáveis:** a tabela das voltas; o arquivo `LOG\Aula09\AT01_SenhaDaFase.drawio` com as setas.
- **Critérios de avaliação:** formativa, sem nota. A tabela traz a resposta certa de cada pergunta, e o fluxograma tem a seta que volta, saindo do último passo do Sim e chegando na pergunta.
- **Evidências esperadas:** a tabela preenchida; o fluxograma na tela.

**A regra da fase.** A senha certa é **2027**. O programa guarda 0 em `senha`. **Enquanto** `senha` for diferente de 2027, ele lê a senha de novo. Quando acertar, mostra `Fase liberada!`.

**Parte A — No papel (5 min).** O jogador digita, em ordem: **1234**, **2072** e **2027**. Preencha a tabela. Na primeira linha, `senha` ainda vale 0.

| Pergunta: `senha` é diferente de 2027? | `senha` na hora da pergunta | Sim ou Não? | O que o programa faz |
|---|---|---|---|
| 1ª | 0 | | |
| 2ª | | | |
| 3ª | | | |
| 4ª | | | |

1. Quantas vezes o programa leu a senha? ______
2. Quantas vezes ele fez a pergunta? ______
3. Quantas vezes apareceu `Fase liberada!`? ______

**Parte B — No draw.io (10 min).** Copie `AT01_SenhaDaFase.drawio` para `LOG\Aula09` e abra no draw.io. As caixas já estão no lugar:

![As caixas da AT01, sem as setas](../img/at01_caixas_para_ligar.png)

1. Ligue as caixas com setas (Guia do draw.io, seção 5).
2. Escreva **Sim** e **Não** nas duas saídas do losango.
3. Desenhe a **seta que volta** (Guia do draw.io, seção 14).
4. Salve. Siga com o dedo o caminho das senhas 1234, 2072 e 2027. Ele combina com a sua tabela?

**Parte C — Conferir (3 min, depois da demonstração).** Abra o projeto `AT01_SenhaDaFase` no Visual Studio e execute com 1234, 2072 e 2027. A tela combina com a sua tabela? ( ) Sim ( ) Não. O que mudou? ______________________

---

## AT02 — Jogo: quantas vezes?

- **Contextualização:** antes de o computador repetir, a sua equipe vai prever quantas vezes cada mensagem aparece.
- **Objetivo:** prever quantas voltas um laço `while` dá, inclusive nos casos em que ele não começa ou nunca para.
- **Tempo estimado:** 20 min (2 de abertura e regras, 7 rodadas de 2 min, 3 da pergunta bônus e 1 de fechamento).
- **Recursos:** os slides das rodadas; os programas abaixo; o placar no quadro; Material Teórico, seções 4 a 7.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição; 3.5.2 Condicional (while) (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** ter acompanhado a demonstração das vidas no Visual Studio.
- **Entregáveis:** a tabela de respostas da equipe, abaixo.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe acerta pelo menos 5 das 7 rodadas e explica quando o docente pede.
- **Evidências esperadas:** as respostas da equipe; as explicações em cada rodada.

**Regras do jogo.**

1. Formem equipes de 4.
2. Em cada rodada, o slide mostra um programa, os valores digitados e **uma mensagem**. A pergunta é sempre a mesma: **quantas vezes a mensagem aparece na tela?**
3. A equipe tem **30 segundos** para conversar. Ao sinal do docente, todas as equipes respondem **ao mesmo tempo**:
    - de **1 a 5**: a mão com esse número de dedos;
    - **0** (não aparece): o punho fechado;
    - **nunca para**: o dedo girando no ar.
4. Cada acerto vale **1 ponto**. O docente pede a uma equipe que explique, volta por volta.
5. A **pergunta bônus** vale 2 pontos.
6. Empate no fim: vence a equipe que explicar primeiro, e certo, a pergunta de desempate do docente.

**Programa A — rodadas 1 e 2: as vidas** (a mensagem é `A partida continua!`)

```csharp
int vidas = 3;

while (vidas > 0)
{
    Console.WriteLine("A partida continua!");
    Console.Write("Quantas vidas restaram? ");
    vidas = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("FIM DE JOGO");
```

**O que muda nas outras rodadas:**

| Rodada | Mudança no programa | Mensagem contada |
|---|---|---|
| 3 | A primeira linha é `int vidas = 0;` | `A partida continua!` |
| 4 | A pergunta é `while (vidas >= 0)` | `A partida continua!` |
| 5 | Outro programa: as voltas do treino (Programa B) | `Mais uma volta na pista!` |
| 6 | As linhas da pergunta e da leitura foram apagadas | `A partida continua!` |
| 7 | `Console.WriteLine("FIM DE JOGO");` foi para dentro das chaves, no fim | `FIM DE JOGO` |

#### Programa B — rodada 5: as voltas do treino

```csharp
int resposta = 1;

while (resposta == 1)
{
    Console.WriteLine("Mais uma volta na pista!");
    Console.Write("Continua o treino? (1 = sim, 0 = não): ");
    resposta = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Treino encerrado. Hora de alongar.");
```

**Tabela de respostas da equipe.** Equipe: ______________________________

| Rodada | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Quantas vezes? | | | | | | | |
| Acertou? | | | | | | | |

**Pergunta bônus.** No Programa A, escreva os valores que o jogador precisa digitar, em ordem, para a mensagem `A partida continua!` aparecer **exatamente 5 vezes**: ________________________________________

---

## AT03 — Prática guiada: o narrador da partida

- **Contextualização:** no campeonato de futsal da escola (fictício), o narrador digita cada lance, e o programa mostra a narração. A partida só acaba quando ele digita 0.
- **Objetivo:** transformar um programa que narra um lance só num programa que repete até o fim da partida, usando `while`; provocar, encerrar e corrigir um programa que nunca para.
- **Tempo estimado:** 30 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_NarradorDaPartida`; Guia do Visual Studio, seções 10 e 15; Material Teórico, seções 4 a 8.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição; 3.5.2 Condicional (while) (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** pasta `LOG\Aula09` criada; projeto `AT03_NarradorDaPartida` copiado para ela.
- **Entregáveis:** o projeto `LOG\Aula09\AT03_NarradorDaPartida` com o laço; a tabela de testes e as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa repete até o lance 0, e o aluno encerra e corrige o programa que nunca para.
- **Evidências esperadas:** o programa executando na tela; a tabela e as respostas.

**Passo 1 — Um lance só (5 min).** Abra o projeto e execute com o lance **1**. O programa narra o gol e termina. Uma partida tem um lance só? O que falta? ______________________

**Passo 2 — O `while` (10 min).** Coloque a leitura e as decisões dentro de um laço que repete **enquanto o lance for diferente de 0**:

```csharp
int lance = -1;   // ainda não houve nenhum lance

while (lance != 0)
{
    // aqui dentro: as linhas que leem o lance e o if / else if
}

Console.WriteLine("Fim da partida.");
```

- As linhas da leitura e do `if / else if` já existem. Escreva o `while` e a chave `{` **antes** delas e a chave `}` **depois** delas.
- O `Console.WriteLine("Fim da partida.");` fica **fora** do laço.

Teste e preencha:

| Teste | Digite, em ordem | Quantos gols são narrados? | "Fim da partida." aparece quantas vezes? | Conferiu? |
|---|---|---|---|---|
| 1 | 1, 2, 1, 0 | | | |
| 2 | 0 | | | |
| 3 | 7, 1, 0 | | | |

No teste 3, o que o programa mostra depois do 7? Por quê? ______________________

**Passo 3 — O programa que nunca para (10 min).** Agora, **de propósito**, vamos esquecer a leitura.

1. Ponha `//` na frente da linha `lance = Convert.ToInt32(Console.ReadLine());`. A linha vira comentário.
2. Execute. O que aparece? ______________________
3. **Encerre:** volte ao Visual Studio e clique em **Parar Depuração** (o quadrado vermelho), ou aperte **Shift + F5**. Se a janela do console continuar aberta, feche no **X**.
4. Por que ele não para? Complete: a variável ____________ nunca muda; ela vale sempre ______; então a pergunta `lance != 0` dá sempre ______.
5. **Corrija:** apague as duas barras `//`. Execute o teste 1 de novo.

**Passo 4 — As três peças (5 min).** Marque, no seu programa, e escreva a linha de cada peça:

| Peça do laço | Linha do meu programa |
|---|---|
| O valor de antes | |
| A pergunta | |
| A mudança, dentro do laço | |

---

## AT04 — Planejamento em grupo: o quadro do Monitor de Turno

- **Contextualização:** o supervisor da Metalúrgica Horizonte (fictícia) pediu o Monitor de Turno. É um projeto de 8 aulas. Antes de escrever código, a equipe combina o que vai ser feito e em que ordem.
- **Objetivo:** dividir o projeto em etapas, dividir a primeira etapa em tarefas pequenas e montar o quadro de acompanhamento.
- **Tempo estimado:** 22 min.
- **Recursos:** uma folha grande (cartolina ou duas folhas A4 coladas) por grupo; post-its ou papéis cortados, de duas cores; canetão; Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 1.2.3 Repetição (as tarefas do menu) (PC p. 29). O quadro é um recurso da SA3 (LOG-SA3, seção 12).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado a apresentação da SA3.
- **Entregáveis:** o quadro do grupo, com os nomes, na parede ou na mesa do docente; uma foto ou cópia da lista de tarefas, se o grupo quiser.
- **Critérios de avaliação:** formativa, sem nota. O quadro tem as 3 colunas, as 4 etapas em ordem e pelo menos 4 tarefas da Etapa 1, cada uma com verbo e "Pronto quando".
- **Evidências esperadas:** o quadro montado; a explicação do grupo.

**Combinado importante:** o quadro é do **grupo**. O programa é de **cada um**: cada aluno escreve o seu, no próprio computador e no próprio repositório.

**1. O que foi pedido (3 min).** Leiam juntos o pedido do supervisor:

> "Quero abrir o programa no fim do turno e escolher num menu. Quero registrar as leituras das prensas, ver um resumo do turno e sair quando terminar. Depois, quero ver as médias por máquina e por hora, ler o arquivo do coletor e gerar um relatório."

Sublinhem os **verbos**. Quais pedidos cabem na Etapa 1? ______________________

**2. As quatro etapas (5 min).** Escrevam **4 cartões de uma cor**, um para cada etapa: o nome, a aula da entrega e "Pronto quando...".

| Etapa | Aula da entrega | Pronto quando... (o grupo completa) |
|---|---|---|
| 1. Menu e entrada validada | 10 | |
| 2. Estatísticas: vetores e tabela máquina × hora | 12 | |
| 3. Ler o arquivo e gravar o relatório | 14 | |
| 4. Código limpo, README, GitHub e apresentação | 16 | |

**3. As tarefas de hoje (8 min).** Dividam o menu em **pelo menos 4 tarefas pequenas**, em **cartões da outra cor**. Regras:

- comecem com um **verbo**;
- uma tarefa em cada cartão;
- escrevam "Pronto quando...";
- coloquem na ordem em que vão fazer.

Um exemplo, para começar: **"Criar o projeto no Visual Studio. Pronto quando ele abre e executa."**

| Ordem | Tarefa (com verbo) | Pronto quando... |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

**4. O quadro (3 min).** Desenhem as três colunas na folha: **A fazer**, **Fazendo**, **Feito**. Coloquem todos os cartões em **A fazer**. Escrevam os nomes do grupo no alto.

**5. A regra do andamento (3 min).** Cada tarefa é feita por **todos**, cada um no seu programa. Por isso:

- quando o primeiro do grupo começar uma tarefa, o cartão vai para **Fazendo**;
- quem terminar **e testar** escreve as iniciais no cartão;
- quando as iniciais de **todos** estiverem no cartão, ele vai para **Feito**.

Quem termina antes ajuda um colega **com perguntas**, sem digitar no computador dele.

---

## AT05 — Desafio da SA3: o menu que volta até Sair

- **Contextualização:** é a primeira tarefa do projeto. O supervisor abre o Monitor de Turno, escolhe uma opção, vê a resposta e o menu aparece de novo, até ele escolher Sair.
- **Objetivo:** criar o projeto da SA3 com um menu que se repete com `while` e gravar a primeira versão num repositório próprio.
- **Tempo estimado:** 67 min (Parte A 10, Parte B 20, Parte C 17, Parte D 15 e 5 para a conferência e o quadro).
- **Recursos:** Visual Studio; Terminal; Material Teórico, seções 4 a 10; o seu programa da AT03; Guias do Visual Studio (seções 2 a 5) e do Git (seção 19); o quadro do grupo.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição; 3.5.2 Condicional (while) (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT03 terminada; quadro do grupo montado.
- **Entregáveis:** o projeto `LOG\SA3_MonitorDeTurno`, com 1 commit; a tabela de testes; o registro de decisões.
- **Critérios de avaliação:** formativa. Lista M1 a M6, abaixo. O resultado da Etapa 1 é visto na Aula 10.
- **Evidências esperadas:** o menu funcionando; o `git log --oneline` e o `git status`; o quadro atualizado.

**O que o programa faz.**

| O usuário digita | O programa mostra |
|---|---|
| 1 | `Registrar leitura: em construção.` e o menu de novo |
| 2 | `Resumo do turno: em construção.` e o menu de novo |
| 0 | `Turno encerrado. Até logo!` e termina |
| Qualquer outro número | `Opção inválida. Escolha 1, 2 ou 0.` e o menu de novo |

**A tela esperada** (execução real, com 1, 7 e 0):

```text
==============================================
  METALÚRGICA HORIZONTE
  Monitor de Turno - Linha de prensas
==============================================

1 - Registrar leitura
2 - Ver resumo do turno
0 - Sair
Opção: 1
Registrar leitura: em construção.

1 - Registrar leitura
2 - Ver resumo do turno
0 - Sair
Opção: 7
Opção inválida. Escolha 1, 2 ou 0.

1 - Registrar leitura
2 - Ver resumo do turno
0 - Sair
Opção: 0
Turno encerrado. Até logo!
```

**Parte A — O projeto novo (10 min).**

1. No Visual Studio, crie um **Aplicativo do Console** (Guia do Visual Studio, seções 2 a 5):
    - Nome do projeto: `SA3_MonitorDeTurno`;
    - Local: a pasta `LOG` (e **não** `LOG\Aula09`).
2. Apague o código que vem pronto. Escreva um comentário com o nome do projeto e o **seu nome**.
3. Mostre o cabeçalho (as quatro primeiras linhas da tela esperada). Execute.

**Parte B — O menu uma vez (20 min).** Ainda **sem** `while`:

1. Depois do cabeçalho, crie a variável `opcao` começando com -1, como o `lance` da AT03.
2. Mostre as três opções do menu.
3. Leia a opção em `opcao`.
4. Responda com `if`, `else if` e `else`, conforme a tabela.
5. Teste quatro vezes: com 1, 2, 0 e 7. O programa responde certo e termina.

**Parte C — O menu que volta (17 min).** Agora coloque o `while`:

1. O que se repete? O que acontece uma vez só? Marque antes de escrever:

| Linhas do programa | Uma vez, antes do laço | Em toda volta, dentro do laço |
|---|---|---|
| O cabeçalho | | |
| `int opcao = -1;` | | |
| Mostrar as opções do menu | | |
| Ler a opção | | |
| O `if / else if / else` | | |

2. Escreva o `while` com a pergunta certa e as chaves.
3. Teste e preencha:

| Teste | Digite, em ordem | O que deve acontecer | Aconteceu? |
|---|---|---|---|
| 1 | 0 | Despedida na primeira volta | |
| 2 | 1, 0 | Uma resposta "em construção", o menu de novo e a despedida | |
| 3 | 1, 2, 0 | Duas respostas, o menu três vezes e a despedida | |
| 4 | 7, 0 | O aviso de opção inválida, o menu de novo e a despedida | |
| 5 | -1, 0 | O aviso de opção inválida, o menu de novo e a despedida | |

> Se o programa não parar, encerre com **Parar Depuração** e procure a peça que falta (Material Teórico, seção 6).

**Parte D — O primeiro commit (15 min).** No Terminal, na pasta `LOG\SA3_MonitorDeTurno` (a de fora, que tem o arquivo `.slnx`), siga o Guia do Git, seção 19:

1. `git init`
2. `dotnet new gitignore`
3. `git config user.name "Seu Nome"` e `git config user.email "seu-email"` (o mesmo da Aula 5)
4. `git add .` e `git status`: confira que entram **4 arquivos**
5. `git commit -m "Menu do Monitor de Turno com while"`
6. `git log --oneline` e `git status`

**Registro de decisões.** Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**. Anote pelo menos uma vez:

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

**Confira antes de chamar o docente:**

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| M1 | O menu volta depois do 1, do 2 e da opção inválida, e as linhas do menu aparecem **uma vez só** no código. | | |
| M2 | O 0 mostra a despedida, sem "Opção inválida", e o programa termina. | | |
| M3 | O cabeçalho aparece uma vez só. | | |
| M4 | Sei mostrar no código o valor de antes, a pergunta e a mudança. | | |
| M5 | O repositório próprio tem 1 commit com mensagem que descreve o que foi feito, e o `git status` mostra `working tree clean`. | | |
| M6 | Minhas iniciais estão nos cartões das tarefas que terminei e testei. | | |

---

## AT06 — Complementar: adivinhe a camisa do craque

- **Contextualização:** um jogo rápido para a torcida: descobrir o número da camisa do craque. A cada palpite errado, o programa diz se o número é maior ou menor.
- **Objetivo:** usar uma decisão encadeada dentro de um laço cuja pergunta compara duas variáveis.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; o seu programa da AT03; Material Teórico, seções 5 e 8.
- **Conhecimentos envolvidos:** 3.5.2 Condicional (while) (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula09\AT06_CamisaDoCraque`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa dá a dica certa em cada palpite e termina quando o jogador acerta.
- **Evidências esperadas:** o programa executando; um colega jogando.

#### Enunciado

1. Crie o projeto `AT06_CamisaDoCraque` em `LOG\Aula09`. **Não** crie dentro da pasta da SA3.
2. Crie duas variáveis: `camisa`, com o número secreto (10), e `palpite`, começando com 0.
3. **Enquanto** o palpite for diferente da camisa: leia o palpite; se for menor que a camisa, mostre `É um número maior.`; se for maior, mostre `É um número menor.`.
4. Depois do laço, mostre `Acertou! É a camisa 10.`, usando a variável `camisa`.
5. Teste com 50, 5, 12 e 10. Depois, troque o número secreto e chame um colega para jogar.
6. **Perguntas:**
    - Por que nenhuma dica aparece quando o jogador acerta? ______________________
    - O que aconteceria se `palpite` começasse com 10? ______________________

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas do Terminal são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 67 min, no lugar do enunciado da AT05 (as tabelas são as mesmas).
- **Recursos:** as telas abaixo; o seu programa da AT03, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (M1 a M6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O projeto.** Crie o projeto `SA3_MonitorDeTurno` na pasta `LOG` (Guia do Visual Studio, seções 2 a 5). Escreva o cabeçalho com quatro `Console.WriteLine` e execute.

**Passo 2 — A forma do programa.** O programa completo tem esta forma. Copie os comentários para o seu `Program.cs`, no lugar certo:

```csharp
// (cabeçalho: já está pronto)

int opcao = -1;   // ainda não escolheu nenhuma opção

// mostrar as três opções do menu

// ler a opção, como na AT03

// if: a opção é 1?
// else if: a opção é 2?
// else if: a opção é 0?
// else: qualquer outro número
```

**Passo 3 — Um comentário de cada vez.** Troque cada comentário pelo código e **execute a cada troca**. Compare com a AT03: `lance` virou `opcao`. Teste com 1, 2, 0 e 7.

**Passo 4 — O laço.** Escreva `while (opcao != 0)` e a chave `{` logo abaixo de `int opcao = -1;`. Escreva a chave `}` depois do último bloco do programa. Leia em voz alta: "enquanto a opção for diferente de zero, mostrar o menu, ler e responder". Faça os testes 1 a 5 da Parte C.

**Passo 5 — O repositório.** No Terminal, na pasta `LOG\SA3_MonitorDeTurno`, crie o repositório e o `.gitignore`:

![git init, dotnet new gitignore e git status](../../Ferramentas/img/git_21_sa3_init_gitignore.png)

A faixa cinza cobre o caminho da pasta: no seu computador, aparece o caminho da **sua** pasta.

**Passo 6 — Preparar.** Diga quem é você (`git config`), prepare os arquivos (`git add .`) e confira os **4 arquivos** em verde:

![git config, git add e os 4 arquivos preparados](../../Ferramentas/img/git_22_sa3_config_add.png)

**Passo 7 — O commit.** Grave e confira:

![O primeiro commit da SA3, o histórico e o git status limpo](../../Ferramentas/img/git_23_sa3_primeiro_commit.png)

O código do commit (`4a7f7ac`) é diferente em cada computador.

---

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei dizer quantas vezes um laço `while` repete. | | | |
| 2. Sei desenhar a seta que volta no fluxograma. | | | |
| 3. Sei escrever um `while` com o valor de antes, a pergunta e a mudança. | | | |
| 4. Sei encerrar e corrigir um programa que nunca para. | | | |
| 5. Meu Monitor de Turno mostra o menu até Sair, e o repositório dele tem 1 commit. | | | |

Nome: ______________________________
