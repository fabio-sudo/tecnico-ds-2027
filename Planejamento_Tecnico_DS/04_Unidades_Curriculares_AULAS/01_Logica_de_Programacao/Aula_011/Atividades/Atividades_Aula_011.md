# Aula 11 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula11` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Os baús do jogo: posição e valor | Individual, no caderno | 12 min | E2 |
| AT02 | Jogo: o vetor humano | Equipes de 4, com cartões | 20 min | E3 |
| AT03 | Prática guiada: os gols jogo a jogo | Individual, no Visual Studio, junto com o docente | 40 min | E4 |
| AT04 | O ranking da rodada | Individual, no caderno e no Visual Studio, junto com o docente | 25 min | E5 |
| AT05 | **Desafio da SA3:** as leituras do turno num vetor | Individual, no Visual Studio e no Terminal | 70 min | E6 |
| AT06 | Complementar: o artilheiro do time | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 70 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_CamisasSemVetor`, `Exemplo_CamisasComVetor`, `Exemplo_PassosDaSemana`, `Exemplo_VoltasDaCorrida` e `Exemplo_PosicaoQueNaoExiste`: exemplos do Material Teórico;
    - `AT03_GolsJogoAJogo` e `AT04_RankingDaRodada`: os pontos de partida;
- pasta `Atividades/drawio`:
    - `Exemplo_PercorrerVetor.drawio`: o fluxograma do exemplo das camisas.

Guias das ferramentas (pasta `../../Ferramentas`):

- Visual Studio: seções 10 (abrir um projeto pronto), 14 (o depurador) e 16 (a posição que não existe);
- Git: seção 20 (o commit que fecha uma etapa: hoje, os mesmos comandos).

**Casas decimais:** digite com **vírgula**, como `72,5`.

---

## AT01 — Os baús do jogo

- **Contextualização:** no jogo de aventura, há uma fileira de 6 baús com moedas. O programa guarda tudo num vetor chamado `moedas`.
- **Objetivo:** separar posição de valor e acompanhar um laço que percorre o vetor.
- **Tempo estimado:** 12 min (Parte A 6, Parte B 3, Parte C 3).
- **Recursos:** este caderno; Material Teórico, seções 3 a 6.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30).
- **Requisitos:** ter acompanhado a explicação dos armários numerados.
- **Entregáveis:** as respostas, a fileira de baús e a tabela.
- **Critérios de avaliação:** formativa, sem nota. A posição 0 é a primeira, e a posição e o valor não são trocados.
- **Evidências esperadas:** as três partes preenchidas.

```csharp
int[] moedas = { 15, 8, 30, 8, 12, 20 };
```

![O vetor moedas: posições 0 a 5, com 15, 8, 30, 8, 12 e 20](img/at01_baus.png)

#### Parte A — Onde e quanto (6 min)

1. O que aparece na tela?

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(moedas[0]);` | |
| `Console.WriteLine(moedas[2]);` | |
| `Console.WriteLine(moedas.Length);` | |
| `Console.WriteLine(moedas[2] + 1);` | |
| `Console.WriteLine(moedas[2 + 1]);` | |

2. Em quais posições há 8 moedas? \_\_\_\_\_\_\_\_\_\_
3. Qual é a última posição? \_\_\_\_\_\_ E `moedas[6]`: existe? ( ) Sim ( ) Não

#### Parte B — Mudar os baús (3 min): o que há em cada baú depois destas três linhas?

```csharp
moedas[1] = 50;
moedas[4] = moedas[4] + 3;
moedas[0] = moedas[5];
```

![Os seis baús vazios, para preencher](img/at01_baus_vazios.png)

#### Parte C — Percorrer (3 min)

Volte aos valores **do começo**. O programa conta os baús com mais de 10 moedas. A primeira linha está pronta.

```csharp
for (int i = 0; i < moedas.Length; i++)
{
    if (moedas[i] > 10)
    {
        bausCheios = bausCheios + 1;
    }
}
```

| `i` | `moedas[i]` | Mais de 10? | `bausCheios` |
|---|---|---|---|
| antes | — | — | 0 |
| 0 | 15 | Sim | 1 |
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |

Com qual valor de `i` o laço para? \_\_\_\_\_\_

---

## AT02 — Jogo: o vetor humano

- **Contextualização:** a sua equipe vai ser um vetor. Cada pessoa é uma posição e guarda um valor.
- **Objetivo:** achar a posição que o programa chama e descobrir o que aparece na tela.
- **Tempo estimado:** 20 min (3 de abertura e regras, 5 rodadas de 3 min e 2 de fechamento).
- **Recursos:** a folha de cartões (`Cartoes_AT02.pdf`), uma por equipe, já recortada; lápis e borracha; os slides das rodadas; Material Teórico, seções 3, 4 e 6.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** AT01 corrigida.
- **Entregáveis:** a tabela de respostas da equipe, abaixo.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe faz pelo menos 5 dos 8 pontos das rodadas 2 a 5 e explica quando o docente pede.
- **Evidências esperadas:** quem levantou o cartão em cada rodada; a resposta da tela; as explicações.

#### Preparar

1. Cada pessoa pega um cartão **azul**: é a sua posição, 0, 1, 2 ou 3.
2. Fiquem lado a lado, em ordem, com a posição 0 à esquerda de quem olha.
3. Peguem os valores do programa:

```csharp
int[] pontos = { 30, 10, 40, 20 };
```

Em equipe de 3, uma pessoa cuida de duas posições. Troquem de posição a cada rodada.

#### Regras do jogo

1. **Toda rodada começa com os valores do programa**: 30, 10, 40 e 20.
2. Leiam o programa do slide. Quem for **chamado** pelo programa, para mostrar ou para mudar o valor, levanta o cartão azul ao sinal do docente.
3. Escrevam no cartão "nossa resposta" o que aparece na tela.
4. Vale **1 ponto** se levantaram as pessoas certas, e só elas. Vale **1 ponto** se a resposta da tela está certa.
5. A rodada 1 é **treino**, sem pontos.
6. Empate no fim: vence a equipe que responder primeiro, e certo, a pergunta de desempate do docente.

#### O que o programa faz em cada rodada

| Rodada | O programa |
|---|---|
| 1 (treino) | `Console.WriteLine(pontos[0]);` |
| 2 | `Console.WriteLine(pontos[pontos.Length - 1]);` |
| 3 | `pontos[1] = 25;` e depois `Console.WriteLine(pontos[1] + pontos[2]);` |
| 4 | `Console.WriteLine(pontos[1] + 2);` |
| 5 | Um `for` que soma: está no quadro abaixo |

#### O programa da rodada 5

```csharp
int total = 0;

for (int i = 1; i < 4; i++)
{
    total = total + pontos[i];
}

Console.WriteLine(total);
```

#### Tabela de respostas da equipe: ______________________________

| Rodada | Posições chamadas | O que aparece na tela | Pontos |
|---|---|---|---|
| 1 (treino) | | | — |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

---

## AT03 — Prática guiada: os gols jogo a jogo

- **Contextualização:** o craque do time de futsal da escola (fictício) jogou 4 partidas. O programa soma os gols, mas esquece quantos foram em cada jogo.
- **Objetivo:** guardar os gols num vetor, mostrar um por um, consultar um jogo e entender o erro da posição que não existe.
- **Tempo estimado:** 40 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_GolsJogoAJogo`; Material Teórico, seções 5 a 7 e 10; Guia do Visual Studio, seção 16.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** projeto `AT03_GolsJogoAJogo` copiado para `LOG\Aula11`.
- **Entregáveis:** o projeto com o vetor, a lista e a consulta com recusa; as respostas.
- **Critérios de avaliação:** formativa, sem nota. Com 2, 0, 3 e 1, o programa mostra a lista certa e responde à consulta de qualquer jogo, de 1 a 4.
- **Evidências esperadas:** o programa executando na tela; as respostas.

**Passo 1 — O programa que esquece (4 min).** Execute com 2, 0, 3 e 1. O total é \_\_\_\_\_\_. Agora responda **só olhando o programa**, sem subir a tela: quantos gols foram no jogo 3? Em qual variável esse número está guardado? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 2 — O vetor (12 min). Na primeira linha do programa, crie 4 lugares:

```csharp
int[] gols = new int[4];   // 4 lugares, todos começando com 0
```

1. Troque a linha do `for` para percorrer o vetor: começa em \_\_\_\_\_\_, enquanto `i` for menor que \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, somando 1.
2. Na leitura, guarde no lugar certo: `gols[i] = Convert.ToInt32(Console.ReadLine());`. O `int` do começo da linha sai: o vetor já foi criado.
3. Na mensagem, mostre o número que a pessoa entende: `{i + 1}`.
4. Na soma, use `gols[i]`.
5. Execute com 2, 0, 3 e 1. O total continua o mesmo? ( ) Sim ( ) Não

**Passo 3 — Um por um (8 min).** Depois do total, escreva **outro** laço que mostra a lista. A tela deve ficar assim:

```text
Total de gols: 6
Jogo 1: 2
Jogo 2: 0
Jogo 3: 3
Jogo 4: 1
```

O programa precisou perguntar os gols de novo? ( ) Sim ( ) Não. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 4 — Consultar um jogo (6 min).** No fim, pergunte qual jogo a pessoa quer ver e mostre os gols dele:

```csharp
Console.Write("Qual jogo você quer ver? ");
int numero = Convert.ToInt32(Console.ReadLine());

Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");
```

Teste com o jogo 3. Por que `numero - 1`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 5 — O erro de propósito (10 min)

1. Execute com o botão verde e peça o jogo **5**. O que aconteceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Copie o nome da exceção: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Que posição o programa procurou? \_\_\_\_\_\_ Quais existem? \_\_\_\_\_\_\_\_\_\_\_\_
4. Pare a depuração. Troque as duas linhas da pergunta por uma recusa, como na Aula 10:
    - `numero` nasce antes, com 0;
    - o `while` pergunta de novo enquanto `numero` for menor que \_\_\_\_\_\_ **ou** maior que \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
5. Teste com 5, depois 0, depois 3. Salve.

---

## AT04 — O ranking da rodada

- **Contextualização:** na Aula 10, o jogo mostrou o recorde. Agora o jogador quer saber **em qual partida** ele aconteceu e quantas partidas foram boas.
- **Objetivo:** percorrer um vetor guardando o maior valor, a posição dele e uma contagem.
- **Tempo estimado:** 25 min, fazendo junto com o docente.
- **Recursos:** este caderno; Visual Studio; projeto `AT04_RankingDaRodada`; Material Teórico, seções 8 e 9.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** AT03 terminada; projeto `AT04_RankingDaRodada` copiado para `LOG\Aula11`.
- **Entregáveis:** a tabela; o projeto com o recorde, a partida e a contagem.
- **Critérios de avaliação:** formativa, sem nota. O programa acerta os três testes.
- **Evidências esperadas:** a tabela; o programa executando.

**1. No papel (7 min).** Partida boa é a que tem **2000 pontos ou mais**.

| `i` | `pontos[i]` | `> recorde`? | `recorde` | `melhorPartida` | `>= 2000`? | `partidasBoas` |
|---|---|---|---|---|---|---|
| antes | — | — | 0 | 1 | — | 0 |
| 0 | 1200 | | | | | |
| 1 | 900 | | | | | |
| 2 | 2500 | | | | | |
| 3 | 1800 | | | | | |
| 4 | 2100 | | | | | |

Quando `i` vale 2, qual número vai para `melhorPartida`? \_\_\_\_\_\_

**2. No Visual Studio (3 min).** Abra o projeto e execute. Os pontos já estão no vetor: nada é digitado. O que falta no fim? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### 3. O código (9 min)

1. Antes do laço, crie `recorde`, `melhorPartida` e `partidasBoas`, com os valores da linha "antes" da tabela.
2. Dentro do laço, depois da mensagem, escreva o `if` do recorde. Dentro dele vão **duas** linhas: o recorde e a partida.
3. Depois desse `if`, ainda no laço, escreva o `if` das partidas boas.
4. Depois do laço, mostre:

```text
Recorde: 2500, na partida 3
Partidas com 2000 pontos ou mais: 2
```

**4. Teste (4 min).** Mude os valores entre as chaves do vetor e execute de novo. Você **não** precisa mexer no `for`.

| Teste | Valores no vetor | Recorde | Na partida | Partidas boas | Conferiu? |
|---|---|---|---|---|---|
| 1 | `{ 1200, 900, 2500, 1800, 2100 }` | | | | |
| 2 | `{ 3000, 100, 200 }` | | | | |
| 3 | `{ 1999, 2000, 500, 2000, 700, 100 }` | | | | |

**5. Para pensar (2 min).** O teste 2 tem 3 partidas, e o teste 3 tem 6. Por que o `for` funcionou sem mudar nada? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT05 — Desafio da SA3: as leituras do turno num vetor

- **Contextualização:** o operador da prensa P-07 quer ver as leituras do turno uma por uma e saber quantas entraram na faixa de alerta, a partir de 70 °C.
- **Objetivo:** guardar as leituras num vetor, criar a opção 3 do menu e fazer as contas do resumo a partir do vetor.
- **Tempo estimado:** 70 min (Parte A 6, Parte B 20, Parte C 14, Parte D 17, Parte E 8 e 5 para a conferência).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; a folha do portfólio com a devolutiva da Etapa 1; Visual Studio; Terminal; Material Teórico, seções 9 a 12; o projeto `Exemplo_VoltasDaCorrida`; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30); 3.5 Laços de repetição (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** a Etapa 1 funcionando. Se a sua não está pronta, peça ao docente o ponto de partida.
- **Entregáveis:** o projeto com o vetor e 3 commits; a tabela de testes; o registro de decisões.
- **Critérios de avaliação:** formativa. Lista V1 a V6, abaixo.
- **Evidências esperadas:** o programa executando os quatro testes; o `git log --oneline` e o `git status`.

#### As telas esperadas (execução real, com 4 leituras)

```text
Opção: 3
LEITURAS DO TURNO - Prensa P-07
Leitura 1: 68,0 °C
Leitura 2: 72,5 °C - ALERTA
Leitura 3: 91,0 °C - ALERTA
Leitura 4: 64,5 °C
```

```text
Opção: 2
RESUMO DO TURNO - Prensa P-07
Leituras: 4
Média: 74,0 °C
Máxima: 91,0 °C, na leitura 3
Mínima: 64,5 °C
Alertas: 2
```

> **Uma parte de cada vez.** Execute e teste no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — O ponto de partida (6 min)

1. Faça o ajuste que o docente anotou no seu portfólio. Mostre a ele: ele dá o visto.
2. Execute com 1, 2 leituras (71,5 e 64,5), 2 e 0. A média é 68,0?
3. No Terminal, na pasta do projeto, digite `git status`. Se aparecer `modified`, grave o ajuste antes de continuar: `git add .` e `git commit -m "Ajuste da Etapa 1"`.

#### Parte B — Guardar as leituras (20 min)

Use o exemplo das voltas da corrida como modelo:

| No exemplo da corrida | No Monitor de Turno |
|---|---|
| `voltas` | `quantidade` |
| `tempos` | `temperaturas` |
| `new double[voltas]` | `new double[`\_\_\_\_\_\_\_\_\_\_\_\_\_\_`]` |
| `tempos[i]` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

1. **Antes** do `while` do menu, junto com `quantidade`, crie o vetor vazio: `double[] temperaturas = new double[0];`.
2. No começo da opção 1, volte `quantidade` para 0. Depois, coloque a pergunta "Quantas leituras, de 1 a 8?" dentro de um `while` que recusa o que for menor que 1 **ou** maior que 8.
3. Logo depois da recusa, crie o vetor do tamanho certo: `temperaturas = new double[quantidade];`. Por que esta linha não começa com `double[]`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Mude o `for` para percorrer o vetor, começando em 0. Na mensagem, troque `{leitura}` por `{i + 1}`.
5. Guarde a temperatura **aceita** no vetor. A linha fica antes ou depois da chave que fecha o `while` da recusa? \_\_\_\_\_\_\_\_\_\_\_\_
6. Teste com 4 leituras: 68; 72,5; 91; 64,5. A opção 2 ainda mostra a média 74,0? Se sim, nada quebrou, e agora as leituras estão guardadas.

#### Parte C — Ver as leituras (14 min)

1. No menu, escreva a linha `3 - Ver leituras do turno`, entre a 2 e a 0. Troque a mensagem de opção inválida para `Escolha 1, 2, 3 ou 0.`.
2. Crie o `else if (opcao == 3)` antes do `else if (opcao == 0)`.
3. Sem leituras, mostre `Nenhuma leitura registrada.`, como na opção 2.
4. Com leituras, mostre o título e percorra o vetor. Para cada leitura:
    - se for alerta, 70 °C ou mais, mostre com ` - ALERTA` no fim;
    - se não for, mostre só o número e a temperatura.
5. Teste com as mesmas 4 leituras. Quais aparecem com ALERTA? \_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — O resumo a partir do vetor (17 min)

Até agora, as contas são feitas na opção 1, durante a leitura. Com o vetor, elas podem ficar na opção 2, **onde são usadas**.

1. Recorte da opção 1 a soma, os dois `if` e as linhas que voltam as contas para o começo. Apague `soma`, `maxima` e `minima` de antes do menu.
2. Na opção 2, dentro do `else`, crie as três de novo, com os mesmos valores de antes: 0, 0 e 150.
3. Logo depois, escreva um `for` que percorre o vetor. Cole dentro dele a soma e os dois `if`, e troque `temperatura` por `temperaturas[i]`.
4. Execute. A média continua 74,0? Só continue se der certo.
5. Crie o contador `alertas` e conte as leituras de 70 °C ou mais.
6. Crie `leituraDaMaxima`, começando com 1. Em que `if` ela muda? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Qual número ela recebe? \_\_\_\_\_\_\_\_\_\_
7. Mostre na tela: `na leitura 3`, ao lado da máxima, e `Alertas: 2`, na última linha.

#### Parte E — Testar e gravar (8 min)

Faça os quatro testes **em ordem, sem fechar o programa**. Em cada um, olhe a opção 3 e depois a opção 2:

| Teste | O que fazer | Opção 3 | Opção 2 | Aconteceu? |
|---|---|---|---|---|
| 1 | Abrir o programa, sem registrar | `Nenhuma leitura registrada.` | `Nenhuma leitura registrada.` | |
| 2 | 4 leituras: 68; 72,5; 91; 64,5 | ALERTA nas leituras 2 e 3 | Média 74,0 · Máxima 91,0, na leitura 3 · Mínima 64,5 · Alertas 2 | |
| 3 | Na quantidade, digite 0, depois 9, depois 2. Nas leituras: 200; -5; 69; 70 | ALERTA só na leitura 2 | Média 69,5 · Máxima 70,0, na leitura 2 · Mínima 69,0 · Alertas 1 | |
| 4 | 1 leitura: 50 | Nenhum ALERTA | Média, máxima e mínima 50,0 · na leitura 1 · Alertas 0 | |

Tudo certo? Grave a versão (Guia do Git, seção 20):

1. `git status`
2. `git add .`
3. `git commit -m "Leituras do turno em vetor, com lista e alertas"`
4. `git log --oneline` e `git status`

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma vez)

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Confira antes de chamar o docente (5 min)

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Um `for` só guarda todas as temperaturas aceitas no vetor. As recusadas não entram. | | |
| V2 | A opção 3 mostra todas as leituras, numeradas a partir de 1. Sem leituras, aparece o aviso. | | |
| V3 | Os alertas estão certos na lista e na contagem, também com 70 °C. | | |
| V4 | A média, a máxima, a mínima e a leitura da máxima estão certas, e as contas são feitas na opção 2, percorrendo o vetor. | | |
| V5 | Sei mostrar no código a posição e o valor, dizer a primeira e a última posição e explicar o `i + 1`. | | |
| V6 | O commit de hoje está gravado: o `git log` mostra pelo menos 3 commits, e o `git status` mostra `working tree clean`. | | |

---

## AT06 — Complementar: o artilheiro do time

- **Contextualização:** o time tem quatro jogadores (fictícios). Um vetor guarda os nomes; outro, os gols. **A mesma posição é da mesma pessoa.**
- **Objetivo:** usar dois vetores que andam juntos e achar um nome a partir de uma posição.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; Material Teórico, seções 6 e 9; a sua AT04.
- **Conhecimentos envolvidos:** 3.6 Vetores (PC p. 30); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula11\AT06_ArtilheiroDoTime`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa mostra os quatro jogadores e o artilheiro.
- **Evidências esperadas:** o programa executando.

#### Enunciado

1. Crie o projeto `AT06_ArtilheiroDoTime` em `LOG\Aula11`. **Não** crie dentro da pasta da SA3.
2. Comece com os dois vetores:

```csharp
string[] jogadores = { "Ana", "Bia", "Caio", "Davi" };
int[] gols = { 3, 7, 5, 7 };
```

3. Com **um** `for`, mostre cada nome com os seus gols: `Ana: 3`.
4. No mesmo laço, guarde o maior número de gols e a **posição** dele, sem somar 1.
5. No fim, mostre `Artilharia: Bia, com 7 gols`. Use a posição guardada para pegar o nome no vetor `jogadores`.
6. **Perguntas:**
    - Por que aqui a posição é guardada sem somar 1? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - Bia e Davi têm 7 gols. Por que apareceu a Bia? E se a pergunta usar `>=`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 70 min, no lugar do enunciado da AT05 (as tabelas de teste e de conferência são as mesmas).
- **Recursos:** as telas abaixo; o projeto `Exemplo_VoltasDaCorrida`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O começo.** Faça a Parte A da AT05.

#### Passo 2 — Guardar: cinco mudanças, em cinco lugares

| Mudança | Onde fica |
|---|---|
| Criar o vetor vazio | Antes do `while` do menu, junto com `quantidade` |
| Voltar `quantidade` para 0 e colocar a pergunta dentro de um `while` | No começo da opção 1 |
| Criar o vetor do tamanho certo | Depois da chave que fecha a recusa da quantidade |
| Trocar a linha do `for` e o `{leitura}` da mensagem | O laço que já existe |
| Guardar a temperatura na posição `i` | Dentro do `for`, **depois** da chave que fecha a recusa da temperatura |

Execute a cada mudança. Com 4 leituras, a opção 1 deve ficar assim:

```text
Opção: 1
Quantas leituras, de 1 a 8? 4
Temperatura 1, de 0 a 150 °C: 68
Temperatura 2, de 0 a 150 °C: 72,5
Temperatura 3, de 0 a 150 °C: 91
Temperatura 4, de 0 a 150 °C: 64,5
Leituras registradas.
```

**Passo 3 — A opção 3.** Copie estes comentários para dentro do `else if (opcao == 3)` e troque um de cada vez pelo código:

```csharp
// se quantidade for 0: mostrar "Nenhuma leitura registrada."
// senão:
// {
//     mostrar o título
//     for: percorrer o vetor
//     {
//         se temperaturas[i] for 70 ou mais: mostrar com " - ALERTA"
//         senão: mostrar sem
//     }
// }
```

A linha da mensagem tem três partes: `Leitura`, o número para as pessoas e a temperatura com `:F1`.

#### Passo 4 — O resumo: o que sai de onde e vai para onde

| O que | Sai de | Vai para |
|---|---|---|
| Criar `soma`, `maxima` e `minima` | Antes do menu | A opção 2, dentro do `else`, antes do `for` novo |
| A soma e os dois `if` | O `for` da opção 1 | O `for` novo da opção 2, com `temperaturas[i]` |
| `soma = 0;`, `maxima = 0;` e `minima = 150;` | O começo da opção 1 | Apagar: as contas já nascem zeradas na opção 2 |

Execute. A média, a máxima e a mínima precisam continuar iguais. Só depois acrescente `alertas` e `leituraDaMaxima`. A sua AT04 tem as duas: `partidasBoas` vira `alertas`, e `melhorPartida` vira `leituraDaMaxima`.

**Passo 5 — Testar e gravar.** Faça os testes da Parte E. Depois, no Terminal, na pasta do projeto, grave o commit. A resposta de uma execução real:

```text
> git add .
> git commit -m "Leituras do turno em vetor, com lista e alertas"
[master a5abae7] Leituras do turno em vetor, com lista e alertas
 1 file changed, 67 insertions(+), 24 deletions(-)
> git log --oneline
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos dos commits e os números de linhas são diferentes em cada computador.

---

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei achar um valor pela posição e sei que a primeira é a 0. | | | |
| 2. Sei percorrer um vetor com `for`, do começo ao fim. | | | |
| 3. Sei o que fazer quando o programa para com `IndexOutOfRangeException`. | | | |
| 4. Sei achar o maior valor do vetor e dizer em que posição ele está. | | | |
| 5. Meu Monitor de Turno guarda as leituras, mostra uma por uma e conta os alertas, com o commit de hoje. | | | |

Nome: ______________________________
