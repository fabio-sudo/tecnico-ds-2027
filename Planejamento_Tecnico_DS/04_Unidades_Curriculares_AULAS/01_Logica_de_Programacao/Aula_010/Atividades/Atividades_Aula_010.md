# Aula 10 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno (entrega da Etapa 1)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula10` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A contagem da largada: do `while` para o `for` | Individual, no caderno, no draw.io e no Visual Studio | 20 min (13 e 7 depois da demonstração) | E2 |
| AT02 | Jogo: o placar vivo | Equipes de 4, com cartões | 20 min | E3 |
| AT03 | Prática guiada: o campeonato | Individual, no Visual Studio, junto com o docente | 30 min | E4 |
| AT04 | O recorde do videogame | Individual, no caderno e no Visual Studio, junto com o docente | 25 min | E5 |
| AT05 | **Desafio da SA3:** a Etapa 1 do Monitor de Turno | Individual, no Visual Studio e no Terminal | 70 min | E6 |
| AT06 | Complementar: a disputa de pênaltis | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 70 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_AquecimentoComWhile`, `Exemplo_AquecimentoComFor`, `Exemplo_GolsDoCraque`, `Exemplo_SaltoEmDistancia` e `Exemplo_NotasDoSkate`: exemplos resolvidos do Material Teórico;
    - `AT01_ContagemDaLargada`, `AT03_Campeonato` e `AT04_RecordeDoVideogame`: os pontos de partida;
- pasta `Atividades/drawio`:
    - `Exemplo_Aquecimento.drawio` e `Exemplo_GolsDoCraque.drawio`: os fluxogramas dos exemplos;
    - `AT01_ContagemDaLargada.drawio`: as caixas da AT01, sem as setas.

Guias das ferramentas (pasta `../../Ferramentas`):

- draw.io: seção 14 (a seta que volta);
- Visual Studio: seções 10 (abrir um projeto pronto), 14 (o depurador) e 15 (encerrar um programa que nunca para);
- Git: seção 20 (o commit que fecha a Etapa 1).

**Casas decimais:** digite com **vírgula**, como `71,5`.

---

## AT01 — A contagem da largada

- **Contextualização:** no jogo de corrida, a tela mostra 5, 4, 3, 2, 1 e "LARGOU!". O programa sabe antes de começar quantos números vai mostrar.
- **Objetivo:** acompanhar uma contagem no papel, desenhar o fluxograma e reescrever o laço `while` com `for`.
- **Tempo estimado:** 20 min: 13 min para as partes A e B, e 7 min para a parte C, depois da demonstração do docente.
- **Recursos:** este caderno; draw.io, com o arquivo `AT01_ContagemDaLargada.drawio`; Visual Studio, com o projeto `AT01_ContagemDaLargada`; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** ter acompanhado o fluxograma do aquecimento.
- **Entregáveis:** a tabela; o arquivo `LOG\Aula10\AT01_ContagemDaLargada.drawio` com as setas; o projeto com o `for`.
- **Critérios de avaliação:** formativa, sem nota. A tabela mostra os cinco números e o momento em que o laço para. O programa com `for` mostra a mesma tela do programa com `while`.
- **Evidências esperadas:** a tabela preenchida; o fluxograma e o programa na tela.

**A regra da largada.** O programa guarda 5 em `segundo`. **Enquanto** `segundo` for maior ou igual a 1, ele mostra o número e tira 1. Depois, mostra `LARGOU!`.

**Parte A — No papel (5 min).** Preencha a tabela. A primeira linha está pronta.

| Pergunta: `segundo >= 1`? | `segundo` na hora da pergunta | Sim ou Não? | O que aparece na tela | `segundo` depois |
|---|---|---|---|---|
| 1ª | 5 | Sim | 5 | 4 |
| 2ª | | | | |
| 3ª | | | | |
| 4ª | | | | |
| 5ª | | | | |
| 6ª | | | | |

1. Quantos números aparecem? ______
2. Quantas vezes o programa fez a pergunta? ______
3. Quanto vale `segundo` quando aparece `LARGOU!`? ______

**Parte B — No draw.io (8 min).** Copie `AT01_ContagemDaLargada.drawio` para `LOG\Aula10` e abra no draw.io. As caixas já estão no lugar:

![As caixas da AT01, sem as setas](../img/at01_caixas_para_ligar.png)

1. Ligue as caixas com setas e escreva **Sim** e **Não** nas duas saídas do losango.
2. Desenhe a **seta que volta** (Guia do draw.io, seção 14). De qual caixa ela sai? ______________________
3. Salve. Siga com o dedo o caminho até `LARGOU!`. Ele combina com a sua tabela?

**Parte C — Do `while` para o `for` (7 min, depois da demonstração).** Abra o projeto `AT01_ContagemDaLargada` e execute. Ele usa `while`.

1. Marque no código as três peças e copie cada uma:

| Peça | No programa com `while` |
|---|---|
| O valor de antes | |
| A pergunta | |
| A mudança | |

2. Reescreva o laço com `for`, com as três peças na mesma linha. A contagem é para trás: qual é a mudança, `segundo++` ou `segundo--`? ______________
3. Execute. A tela ficou igual à do programa com `while`? ( ) Sim ( ) Não. O que mudou? ______________________

---

## AT02 — Jogo: o placar vivo

- **Contextualização:** a sua equipe vai ser o computador. Cada pessoa cuida de uma parte do programa dos gols do craque, e o placar muda a cada jogo.
- **Objetivo:** acompanhar um contador e um acumulador, volta por volta, e perceber o que muda quando uma linha do programa muda.
- **Tempo estimado:** 20 min (3 de abertura e regras, 5 rodadas de 3 min e 2 de fechamento).
- **Recursos:** 3 cartões por equipe, com os nomes `jogo`, `jogosComGol` e `total`; lápis e borracha, ou post-its, para trocar os números; os slides das rodadas; Material Teórico, seção 5.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação do contador e do acumulador.
- **Entregáveis:** a tabela de respostas da equipe, abaixo.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe acerta pelo menos 5 dos 8 pontos das rodadas 2 a 5 e explica quando o docente pede.
- **Evidências esperadas:** os cartões no fim de cada rodada; as explicações.

**Quem faz o quê:**

| Papel | O que faz |
|---|---|
| **Locutor** | Lê os gols de cada jogo, na ordem do slide |
| **Laço** | Cuida do cartão `jogo`: começa, pergunta "ainda repete?" e soma 1 no fim de cada volta |
| **Contador** | Cuida do cartão `jogosComGol` |
| **Acumulador** | Cuida do cartão `total` |

Em equipe de 3, o Locutor também é o Laço. Troquem de papel a cada rodada.

**Regras do jogo.**

1. Escrevam nos cartões o valor de antes de cada variável.
2. O Locutor lê os gols de um jogo. Cada um atualiza o seu cartão, seguindo **a linha do programa**, e não o que "parece certo".
3. Quando o Laço responder **Não**, a rodada acaba.
4. Ao sinal do docente, mostrem os cartões `jogosComGol` e `total`.
5. A rodada 1 é **treino**, sem pontos. Nas rodadas 2 a 5, cada cartão certo vale **1 ponto**.
6. Empate no fim: vence a equipe que responder primeiro, e certo, a pergunta de desempate do docente.

**O programa do jogo (rodada 1):**

```csharp
int jogosComGol = 0;
int total = 0;

for (int jogo = 1; jogo <= 4; jogo++)
{
    // ler os gols do jogo
    if (gols > 0)
    {
        jogosComGol = jogosComGol + 1;
    }

    total = total + gols;
}
```

**O que muda nas rodadas:**

| Rodada | Gols, em ordem | Mudança no programa |
|---|---|---|
| 1 (treino) | 2, 0, 3, 1 | Nenhuma |
| 2 | 1, 0, 0, 2 | A segunda linha é `int total = 10;` |
| 3 | 0, 0, 1, 0 | `jogosComGol = jogosComGol + 1;` saiu do `if`: acontece em toda volta |
| 4 | 2, 2, 2, 2 | A pergunta do laço é `jogo < 4` |
| 5 | 3, 1, 0, 2 | A última linha do laço é `total = gols;` |

**Tabela de respostas da equipe.** Equipe: ______________________________

| Rodada | 1 (treino) | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| `jogosComGol` no fim | | | | | |
| `total` no fim | | | | | |
| Pontos | — | | | | |

---

## AT03 — Prática guiada: o campeonato

- **Contextualização:** o time de futsal da escola (fictício) jogou 4 partidas. A torcida quer saber quantas vitórias houve, quantos gols o time fez e a média por jogo.
- **Objetivo:** transformar um programa que lê um jogo num programa que lê os 4 jogos, conta as vitórias, soma os gols e calcula a média.
- **Tempo estimado:** 30 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_Campeonato`; Material Teórico, seções 3 e 5 a 7.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29).
- **Requisitos:** projeto `AT03_Campeonato` copiado para `LOG\Aula10`.
- **Entregáveis:** o projeto com o laço, o contador, o acumulador e a média; as respostas.
- **Critérios de avaliação:** formativa, sem nota. Com os jogos do teste, o programa mostra o número certo de vitórias, de gols e a média.
- **Evidências esperadas:** o programa executando na tela; as respostas.

**Os jogos do teste:**

| Jogo | Nossos gols | Gols deles |
|---|---|---|
| 1 | 3 | 1 |
| 2 | 0 | 0 |
| 3 | 2 | 4 |
| 4 | 5 | 2 |

Antes de programar, faça a conta de cabeça: vitórias ______ · total dos nossos gols ______ · média por jogo ______

**Passo 1 — Um jogo só (4 min).** Execute com 3 e 1. O programa lê um jogo e termina. Quantas vezes ele precisa repetir? ______ Você sabe isso antes de começar? ( ) Sim ( ) Não. Qual laço usar? ______________

**Passo 2 — O `for` (8 min).** Coloque as leituras e o `if` dentro de um `for` que vai do jogo 1 ao jogo 4. Na primeira linha do bloco, mostre o número do jogo:

```csharp
for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.WriteLine($"--- Jogo {jogo} ---");
    // aqui: as linhas que leem os gols e o if
}
```

Execute com os quatro jogos. "Vitória!" aparece quantas vezes? ______

**Passo 3 — Contar e somar (8 min).**

1. **Antes** do laço, crie `vitorias` e `total`, começando com 0.
2. Dentro do `if`, conte a vitória.
3. Depois do `if`, ainda dentro do laço, some `nossos` ao `total`.
4. **Depois** do laço, mostre os dois valores.
5. Execute com os quatro jogos. Conferiu com a sua conta de cabeça? ( ) Sim ( ) Não

Qual é o contador? ______________ Qual é o acumulador? ______________

**Passo 4 — A média (5 min).** Depois do laço, calcule a média dos nossos gols por jogo e mostre com `:F1`. Primeiro, faça a conta com `/ 4` e execute: ______ Agora, com `/ 4.0`: ______ Por que mudou? ______________________

**Passo 5 — O erro de propósito (5 min).** Escreva `total = 0;` na primeira linha **dentro** do laço e execute com os quatro jogos.

1. Qual total apareceu? ______
2. De onde veio esse número? ______________________
3. Apague a linha e execute de novo. Deixe o programa certo e salve.

---

## AT04 — O recorde do videogame

- **Contextualização:** numa rodada de 5 partidas, o jogo guarda a maior pontuação e avisa quando alguém bate o recorde.
- **Objetivo:** guardar o maior valor de uma sequência, comparando um valor de cada vez.
- **Tempo estimado:** 25 min, fazendo junto com o docente.
- **Recursos:** este caderno; Visual Studio; projeto `AT04_RecordeDoVideogame`; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29).
- **Requisitos:** AT03 terminada; projeto `AT04_RecordeDoVideogame` copiado para `LOG\Aula10`.
- **Entregáveis:** a tabela; o projeto que mostra o recorde; a resposta da última pergunta.
- **Critérios de avaliação:** formativa, sem nota. O programa mostra o recorde certo nos dois testes.
- **Evidências esperadas:** a tabela; o programa executando.

**1. No papel (6 min).** Os pontos das partidas são **1200, 900, 2500, 1800 e 2100**. O recorde começa em 0.

| Partida | Pontos | `pontos > recorde`? | `recorde` depois |
|---|---|---|---|
| antes | — | — | 0 |
| 1 | 1200 | | |
| 2 | 900 | | |
| 3 | 2500 | | |
| 4 | 1800 | | |
| 5 | 2100 | | |

Quantas vezes o recorde foi batido? ______

**2. No Visual Studio (4 min).** Abra o projeto e execute com os mesmos pontos. O que falta no fim? ______________________

**3. O código (8 min).**

1. Antes do laço, crie `recorde` começando com 0.
2. Dentro do laço, depois da leitura, escreva a pergunta da tabela num `if`.
3. Dentro do `if`: guarde os pontos em `recorde` e mostre `Novo recorde!`.
4. Depois do laço, mostre `Recorde da rodada:` e o valor.

**4. Teste (4 min).**

| Teste | Digite, em ordem | Quantas vezes aparece "Novo recorde!"? | Recorde da rodada | Conferiu? |
|---|---|---|---|---|
| 1 | 1200, 900, 2500, 1800, 2100 | | | |
| 2 | 3000, 100, 200, 300, 400 | | | |

**5. Para pensar (3 min).** E se o jogo guardasse a **pior** partida? O que mudaria na pergunta do `if`? Com que valor a variável deveria começar? ____________________________________________

Guarde essa resposta: ela vai ser útil na AT05.

---

## AT05 — Desafio da SA3: a Etapa 1 do Monitor de Turno

- **Contextualização:** o operador da prensa P-07 quer digitar as temperaturas do turno e ver um resumo. O sensor mede de 0 a 150 °C: um valor fora disso não pode entrar na conta.
- **Objetivo:** completar as opções 1 e 2 do menu e gravar a versão que fecha a Etapa 1.
- **Tempo estimado:** 70 min (Parte A 8, Parte B 20, Parte C 15, Parte D 14, Parte E 8 e 5 para a conferência).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; Visual Studio; Terminal; Material Teórico, seções 5 a 11; o projeto `Exemplo_NotasDoSkate`; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29).
- **Requisitos:** o menu da Aula 9 funcionando. Se o seu não está pronto, peça ao docente o ponto de partida.
- **Entregáveis:** o projeto com a Etapa 1 e 2 commits; a tabela de testes; o registro de decisões; a folha do portfólio.
- **Critérios de avaliação:** formativa, no portfólio. Lista P1 a P6, abaixo.
- **Evidências esperadas:** o programa executando os cinco testes; o `git log --oneline` e o `git status`.

**A tela esperada** (execução real, com 2 leituras e dois valores recusados):

```text
1 - Registrar leituras
2 - Ver resumo do turno
0 - Sair
Opção: 1
Quantas leituras? 2
Temperatura 1, de 0 a 150 °C: 200
Temperatura 1, de 0 a 150 °C: -5
Temperatura 1, de 0 a 150 °C: 71,5
Temperatura 2, de 0 a 150 °C: 64,5
Leituras registradas.

1 - Registrar leituras
2 - Ver resumo do turno
0 - Sair
Opção: 2
RESUMO DO TURNO - Prensa P-07
Leituras: 2
Média: 68,0 °C
Máxima: 71,5 °C
Mínima: 64,5 °C
```

> **Uma parte de cada vez.** Execute e teste no fim de cada parte. Só passe para a próxima quando a atual funcionar.

**Parte A — O ponto de partida (8 min).**

1. Abra o seu projeto `SA3_MonitorDeTurno`. Execute com 1, 2 e 0: o menu volta e o 0 termina?
2. No Terminal, na pasta do projeto, digite `git status`. Precisa aparecer `working tree clean`.
3. No menu, troque o texto da opção 1 por `1 - Registrar leituras`, porque agora serão várias.

**Parte B — Ler as temperaturas, com recusa (20 min).** Troque a mensagem "em construção" da opção 1:

1. Antes do `while` do menu, crie `quantidade`, começando com 0.
2. Dentro da opção 1, pergunte `Quantas leituras?` e guarde a resposta em `quantidade`.
3. Repita a leitura da temperatura `quantidade` vezes. Você sabe antes quantas são: qual laço usar?
4. Cada temperatura fora de 0 a 150 é recusada, e o programa pergunta **a mesma leitura** de novo. Use o exemplo do skate como modelo:

| No exemplo do skate | No Monitor de Turno |
|---|---|
| `juiz`, de 1 a 3 | `leitura`, de 1 até `quantidade` |
| `nota`, de 0 a 10 | `temperatura`, de 0 a ______ |

5. Depois do laço, mostre `Leituras registradas.`.
6. Teste com 2 leituras, digitando 200, -5, 71,5 e 64,5. O 200 e o -5 foram recusados? A leitura 1 foi perguntada de novo, até vir um valor possível?

**Parte C — A soma e a média (15 min).**

1. Crie o acumulador `soma`. Ele precisa ser lembrado até a opção 2: ele nasce antes ou dentro do `while` do menu? ______________
2. No começo da opção 1, volte `soma` para 0. Por quê? ______________________
3. Some cada temperatura **aceita**. A linha fica antes ou depois do laço que recusa? ______________
4. Na opção 2, se não houver nenhuma leitura, mostre `Nenhuma leitura registrada.`. Se houver, calcule a média e mostre o título, a quantidade e a média com `:F1`.
5. Teste: opção 2 antes de registrar; depois as mesmas 2 leituras da Parte B e a opção 2. A média é **68,0**?

**Parte D — A máxima e a mínima (14 min).**

1. A **máxima** é igual ao recorde da AT04. Com que valor ela começa? ______
2. A **mínima** é com você. Volte à última pergunta da AT04. Como fica o `if`? ______________________ Com que valor ela começa, se o sensor vai de 0 a 150? ______
3. No começo da opção 1, volte as duas para o valor inicial.
4. Na opção 2, mostre as duas com `:F1`.

**Parte E — Testar e gravar (8 min).** Faça os cinco testes **em ordem, sem fechar o programa**:

| Teste | O que fazer | O que deve aparecer na opção 2 | Aconteceu? |
|---|---|---|---|
| 1 | Abrir o programa e escolher 2 | `Nenhuma leitura registrada.` | |
| 2 | Registrar 3 leituras: 60, 75, 90 | Média 75,0 · Máxima 90,0 · Mínima 60,0 | |
| 3 | Registrar 2 leituras, digitando 200, -5, 71,5 e 64,5 | Média 68,0 · Máxima 71,5 · Mínima 64,5 | |
| 4 | Registrar 1 leitura: 50 | Média 50,0 · Máxima 50,0 · Mínima 50,0 | |
| 5 | Registrar 0 leituras | `Nenhuma leitura registrada.` | |

Tudo certo? Grave a versão (Guia do Git, seção 20):

1. `git status`
2. `git add .`
3. `git commit -m "Etapa 1: leituras com recusa e resumo do turno"`
4. `git log --oneline` e `git status`

**Registro de decisões.** Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**. Anote pelo menos uma vez:

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

**Confira antes de chamar o docente (5 min):**

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| P1 | O menu volta até o 0, e a opção 1 lê todas as temperaturas com **um `for` só**, sem copiar a leitura. | | |
| P2 | Um valor fora de 0 a 150 é recusado: o programa pergunta a mesma leitura de novo, e o valor não entra na conta. | | |
| P3 | A média está certa nos testes, e sem leituras aparece o aviso. | | |
| P4 | A máxima e a mínima estão certas nos testes. | | |
| P5 | Sei apontar no código o contador, o acumulador e a comparação, e dizer com que valor cada um começa. | | |
| P6 | O commit da Etapa 1 está gravado: o `git log` mostra 2 commits, e o `git status` mostra `working tree clean`. | | |

---

## AT06 — Complementar: a disputa de pênaltis

- **Contextualização:** cada time bate 5 pênaltis. O programa registra as cobranças e mostra o aproveitamento.
- **Objetivo:** usar um `while` dentro de um `for` para aceitar só duas respostas, contar os gols e calcular o percentual.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; Material Teórico, seções 5, 6 e 9.
- **Conhecimentos envolvidos:** 3.5 Laços de repetição (PC p. 29); 3.5.1 Contador (for) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB03 — Criar estruturas de repetição para executar um conjunto de instruções várias vezes (PC p. 29); LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula10\AT06_DisputaDePenaltis`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa só aceita 1 e 0 e mostra o aproveitamento certo.
- **Evidências esperadas:** o programa executando.

#### Enunciado

1. Crie o projeto `AT06_DisputaDePenaltis` em `LOG\Aula10`. **Não** crie dentro da pasta da SA3.
2. Repita 5 cobranças. Em cada uma, pergunte `1 = gol, 0 = perdeu`.
3. Se a resposta não for 1 nem 0, pergunte **a mesma cobrança** de novo.
4. Conte os gols. No fim, mostre `Gols: 3 de 5` e o aproveitamento com `:F1`.
5. Teste com 1, 0, 7, 1, 1 e 0. Devem aparecer 3 gols e 60,0 %.
6. **Perguntas:**
    - A pergunta da recusa usa `||` ou `&&`? Por quê? ______________________
    - Por que é preciso multiplicar por `100.0`, e não por `100`? ______________________

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas do Terminal são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 70 min, no lugar do enunciado da AT05 (as tabelas de teste e de conferência são as mesmas).
- **Recursos:** as telas abaixo; o projeto `Exemplo_NotasDoSkate`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (P1 a P6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O começo.** Faça a Parte A da AT05.

**Passo 2 — A forma da opção 1.** Dentro do `if (opcao == 1)`, apague a mensagem "em construção" e copie estes comentários:

```csharp
// perguntar quantas leituras e guardar em quantidade

// for: leitura de 1 até quantidade
// {
//     temperatura nova, começando com -1
//     while: enquanto a temperatura for impossível
//     {
//         perguntar e ler a temperatura
//     }
// }

// mostrar "Leituras registradas."
```

Lembre de criar `int quantidade = 0;` antes do `while` do menu.

**Passo 3 — Um comentário de cada vez.** Abra o exemplo do skate ao lado. Troque cada comentário pelo código e **execute a cada troca**. Com 2 leituras, digitando 200, -5, 71,5 e 64,5, a tela deve ficar assim:

```text
Opção: 1
Quantas leituras? 2
Temperatura 1, de 0 a 150 °C: 200
Temperatura 1, de 0 a 150 °C: -5
Temperatura 1, de 0 a 150 °C: 71,5
Temperatura 2, de 0 a 150 °C: 64,5
Leituras registradas.
```

**Passo 4 — A soma e a média.** São quatro linhas, em quatro lugares:

| Linha | Onde fica |
|---|---|
| Criar `soma` com 0 | Antes do `while` do menu, junto com `quantidade` |
| Voltar `soma` para 0 | No começo da opção 1 |
| Somar a temperatura | Dentro do `for`, **depois** da chave que fecha o `while` da recusa |
| Calcular a média | Na opção 2, dentro do `else`: só quando há leituras |

Com as mesmas leituras, a opção 2 deve mostrar:

```text
RESUMO DO TURNO - Prensa P-07
Leituras: 2
Média: 68,0 °C
```

**Passo 5 — A máxima e a mínima.** Abra a sua AT04 ao lado. `recorde` vira `maxima`, e `pontos` vira `temperatura`. Para a mínima, use a sua resposta da pergunta 5 da AT04 e confira com o docente antes de escrever.

**Passo 6 — O que mudou?** Faça os testes 1 a 5 da Parte E. Depois, no Terminal, na pasta do projeto, veja que o Git percebeu a mudança:

![git status mostrando Program.cs modificado e git add](../../Ferramentas/img/git_24_sa3_etapa1_modificado.png)

A faixa cinza cobre o caminho da pasta: no seu computador, aparece o caminho da **sua** pasta.

**Passo 7 — O commit da Etapa 1.** Grave e confira os 2 commits:

![O commit da Etapa 1, o histórico com 2 commits e o git status limpo](../../Ferramentas/img/git_25_sa3_etapa1_commit.png)

Os códigos dos commits são diferentes em cada computador.

---

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei escolher entre `for` e `while`. | | | |
| 2. Sei escrever um `for` com as três peças na mesma linha. | | | |
| 3. Sei a diferença entre um contador e um acumulador. | | | |
| 4. Sei achar o maior e o menor valor de uma sequência. | | | |
| 5. Meu Monitor de Turno registra as leituras e mostra o resumo, com o commit da Etapa 1. | | | |

Nome: ______________________________
