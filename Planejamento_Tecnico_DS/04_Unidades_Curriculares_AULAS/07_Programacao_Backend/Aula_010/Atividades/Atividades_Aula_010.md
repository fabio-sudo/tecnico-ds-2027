# Aula 10 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula10` e salve nela os treinos de hoje. A oficina continua no repositório da **dupla**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: três perguntas, três foreach | Individual, no papel e no Visual Studio | 14 min | E1 |
| AT02 | Jogo: as cartas do campeonato | Em grupos de quatro, com 12 cartas | 14 min | E2 |
| AT03 | Prática guiada: as perguntas do campeonato | Individual, no Visual Studio, junto com o docente | 38 min | E3 |
| AT04 | Prática guiada: montes, mural e súmula | Individual, no Visual Studio, junto com o docente | 28 min | E4 |
| AT05 | **Desafio da SA2:** os cartões do supervisor | **Em dupla**, no Visual Studio e no GitHub | 76 min | E5 |
| AT06 | Complementar: a biblioteca de jogos | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com o código para completar | Em dupla, com o docente | 76 min | No lugar do enunciado da AT05, por indicação do docente |

Na última página está o **fechamento**: o semáforo da aula e da dupla (E6).

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT01_TresPerguntas`, `AT03_PerguntasDoCampeonato` e `AT06_BibliotecaDeJogos`, os pontos de partida; `Exemplo_QuemPassouDoLimite` e `Exemplo_SumulaDoJogo`, os exemplos da aula; e `AT05_BlocoParaCopiar.txt`;
- as 12 cartas da AT02 e os seis cartões da AT05, em papel.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto) e 23 (procurar no projeto);
- Git: seções 23 (o ciclo de todo dia) e 38 (`git pull`).

---

## AT01 — Retomada: três perguntas, três foreach

- **Contextualização:** o time Azul acabou o campeonato. O programa responde a três perguntas sobre os jogadores. **Não vale nota:** serve para ver como você lê um `foreach`.
- **Objetivo:** descobrir o que cada bloco pergunta e o que os três têm em comum.
- **Tempo estimado:** 14 min (papel 7, tela 3, conversa 4).
- **Recursos:** este caderno; o projeto `AT01_TresPerguntas`; Material Teórico, seção 1.
- **Conhecimentos envolvidos:** retomada de classe, lista, `foreach`, contador e acumulador; preparação da consulta na lista.
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 a 9 de Back-End.
- **Entregáveis:** as respostas abaixo.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a tabela preenchida e as três respostas.

Leia **sem executar**. O último número de cada linha é o de faltas; hoje ele não entra na conta.

```csharp
time.Add(new Jogador("Bia", "Azul", 7, 1));
time.Add(new Jogador("Caio", "Azul", 0, 0));
time.Add(new Jogador("Duda", "Azul", 2, 5));
time.Add(new Jogador("Rafa", "Azul", 4, 2));
```

<div style="break-before: page"></div>

```csharp
// Bloco A
foreach (Jogador jogador in time)
{
    if (jogador.Gols > 3)
    {
        Console.WriteLine($"A: {jogador.Nome}");
    }
}

// Bloco B
int b = 0;

foreach (Jogador jogador in time)
{
    if (jogador.Gols == 0)
    {
        b = b + 1;
    }
}

Console.WriteLine($"B: {b}");

// Bloco C
int c = 0;

foreach (Jogador jogador in time)
{
    c = c + jogador.Gols;
}

Console.WriteLine($"C: {c}");
```

1. Preencha:

| Bloco | A pergunta, em português | O que aparece na tela |
|---|---|---|
| A | | |
| B | | |
| C | | |

2. Abra o projeto e execute. Você acertou? \_\_\_\_\_\_\_\_\_\_
3. Volte ao código. **Circule** só o que muda de um bloco para o outro. O que é igual nos três? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. O técnico pediu mais cinco perguntas. Quantos `foreach` você vai escrever? \_\_\_\_\_\_\_\_\_\_

> **Guarde esse número.** Na AT03, cada pergunta dessas cabe em uma linha.

<div style="break-before: page"></div>

## AT02 — Jogo: as cartas do campeonato

- **Contextualização:** três times, doze jogadores. Cada carta tem o nome, o time, os gols e as faltas. O docente dá uma ordem, e o grupo arruma as cartas na mesa.
- **Objetivo:** fazer com as mãos os cinco gestos que o programa vai fazer depois.
- **Tempo estimado:** 14 min (regras e cartas 2, cinco rodadas 10, placar 2).
- **Recursos:** as 12 cartas do grupo; Material Teórico, seção 2.
- **Conhecimentos envolvidos:** preparação da consulta na lista. **Capacidades desenvolvidas:** BE-CT01 (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** a tabela abaixo. **Evidências esperadas:** a mesa arrumada em cada rodada.
- **Critérios de avaliação:** formativa, sem nota. Os pontos são só do jogo.

**Regras**

1. Espalhem as 12 cartas na mesa, com o nome para cima.
2. O docente lê a ordem. O grupo arruma as cartas, escreve a resposta e levanta a mão. **Todo mundo mexe em carta.**
3. Resposta certa vale **1 ponto**. O primeiro grupo que acertar ganha **mais 1**.
4. Na rodada 2, usem só as cartas que ficaram da rodada 1. Nas outras, valem as 12.

| Rodada | A ordem | A nossa resposta | Pontos |
|---|---|---|---|
| 1 | **Separem** quem fez mais de 3 gols. | | |
| 2 | Ponham essas cartas **em fila**, de quem fez mais para quem fez menos. | | |
| 3 | **Contem** quem não fez nenhum gol. | | |
| 4 | **Somem** os gols das 12 cartas. | | |
| 5 | Façam **um monte para cada time** e somem os gols de cada monte. | | |

**Para fechar**

- Na rodada 1, alguma carta sumiu da mesa? \_\_\_\_\_\_\_\_\_\_ E alguma carta mudou? \_\_\_\_\_\_\_\_\_\_
- Que pergunta vocês fizeram para **cada** carta, na rodada 1? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Vocês fizeram a mesma pergunta para todas? \_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — Prática guiada: as perguntas do campeonato

- **Contextualização:** as mesmas 12 cartas estão numa lista, no programa. Os gestos da AT02 viram comandos.
- **Objetivo:** separar, contar, somar e pôr em fila sem escrever um `foreach` para cada conta.
- **Tempo estimado:** 38 min (separar 12, quebrar de propósito 6, contar e somar 8, pôr em fila 8, a sua pergunta 4).
- **Recursos:** o projeto `AT03_PerguntasDoCampeonato`; Material Teórico, seções 2 a 7.
- **Conhecimentos envolvidos:** consulta na lista (LINQ), base do 4.3.3 Anônima (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT01 e AT02.
- **Entregáveis:** o projeto em `BE\Aula10`, com as respostas na tela.
- **Critérios de avaliação:** formativa, sem nota. A tela dá os mesmos números da mesa.
- **Evidências esperadas:** a tela do passo 6.

Copie o projeto para `BE\Aula10`, abra e execute. Aparece só `Jogadores: 12`.

#### Separar (12 min)

**Passo 1 — Quem fez mais de 3 gols?** No fim do programa, escreva a pergunta e mostre a resposta:

```csharp
List<Jogador> artilheiros = campeonato.Where(jogador => jogador.Gols > 3).ToList();

Console.WriteLine();
Console.WriteLine("ARTILHEIROS");

foreach (Jogador jogador in artilheiros)
{
    Console.WriteLine($"{jogador.Nome,-8}{jogador.Gols} gols");
}
```

Leia a seta em voz alta: "para cada jogador, eu pergunto: fez mais de 3 gols?". Execute. São as mesmas cartas da rodada 1? \_\_\_\_\_\_\_\_\_\_

**Passo 2 — E a lista de antes?** Mostre `campeonato.Count` depois do `foreach`:

```csharp
Console.WriteLine($"Continuam na lista: {campeonato.Count}");
```

Antes de executar: quantos vão aparecer? \_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Quebre de propósito (6 min)

**Passo 3.** Faça uma mudança por vez, leia o erro e desfaça:

| Mudança no passo 1 | O que a mensagem diz, com as suas palavras |
|---|---|
| Apague só o `.ToList()` | |
| No `Where`, deixe só `jogador => jogador.Gols` | |

#### Contar e somar (8 min)

**Passo 4.** Duas perguntas que respondem com um **número**. Sem `ToList()`:

```csharp
int semGol = campeonato.Count(jogador => jogador.Gols == 0);
int gols = campeonato.Sum(jogador => jogador.Gols);

Console.WriteLine();
Console.WriteLine($"Sem gol: {semGol}");
Console.WriteLine($"Gols no campeonato: {gols}");
```

Confere com as rodadas 3 e 4? \_\_\_\_\_\_\_\_\_\_ Depois da seta, no `Sum`, não há comparação. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Agora **sem olhar para cima**: quantos jogadores do time Verde fizeram pelo menos um gol? Guarde em `verdes`. Use `&&`. Deu \_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Pôr em fila (8 min)

**Passo 5.** Volte ao passo 1. A consulta cresceu, então cada gesto vai para uma linha:

```csharp
List<Jogador> artilheiros = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .ToList();
```

O ponto e vírgula fica só no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Execute: Bia, Nina, Iara e Rafa, nessa ordem.

**Passo 6 — Sozinho.** O juiz quer a lista `MAIS DE DUAS FALTAS`, de quem fez mais para quem fez menos:

```text
MAIS DE DUAS FALTAS
Duda    5 faltas
Otto    4 faltas
Téo     3 faltas
```

#### A sua pergunta (4 min)

**Passo 7.** Invente uma pergunta sobre o campeonato e responda com **uma** consulta. Troque com quem está ao lado e confiram na mesa, com as cartas.

A minha pergunta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT04 — Prática guiada: montes, mural e súmula

- **Contextualização:** faltam a rodada 5, um mural para a porta da quadra e a súmula do jogo.
- **Objetivo:** juntar em montes, copiar só o que interessa e ver uma classe dentro de outra.
- **Tempo estimado:** 28 min (Parte A 10, Parte B 12, Parte C 6).
- **Recursos:** o **seu** projeto da AT03; o projeto `Exemplo_SumulaDoJogo`; Material Teórico, seções 8 a 11.
- **Conhecimentos envolvidos:** 4.3.2 Interna; 4.3.3 Anônima (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com os montes e o mural.
- **Critérios de avaliação:** formativa, sem nota. O mural mostra só o que foi pedido.
- **Evidências esperadas:** a tela do passo 5.

#### Parte A — Um monte para cada time (10 min)

1. No fim do programa:

```csharp
Console.WriteLine();
Console.WriteLine("GOLS POR TIME");

foreach (var monte in campeonato.GroupBy(jogador => jogador.Time))
{
    Console.WriteLine($"{monte.Key,-10}{monte.Sum(jogador => jogador.Gols)} gols");
}
```

Confere com a rodada 5? \_\_\_\_\_\_\_\_\_\_ O que é o `Key`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Pare o mouse em cima de `var`. O Visual Studio mostra o tipo do monte. Por que ninguém escreve esse nome? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. **Sozinho:** na mesma linha, conte quantos do monte fizeram gol. O time Azul fica assim: `Azul      13 gols, 3 fizeram gol`.

<div style="break-before: page"></div>

#### Parte B — Só o que interessa (12 min)

O mural da quadra quer **nome e gols**. Time e faltas ficam de fora.

4. No fim do programa:

```csharp
var mural = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .Select(jogador => new { jogador.Nome, jogador.Gols })
    .ToList();

Console.WriteLine();
Console.WriteLine("MURAL DA QUADRA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Nome}: {linha.Gols}");
}
```

O `new` ficou sem o nome da classe. Quantos arquivos `.cs` você criou para isso? \_\_\_\_\_\_\_\_\_\_

Na linha do `foreach`, tente mostrar também `linha.Time`. O que a mensagem diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Desfaça.

5. O mural agora quer o **saldo**: gols menos faltas. Uma conta precisa de nome: `Saldo = jogador.Gols - jogador.Faltas`. Troque no `Select` e no `foreach`:

```text
MURAL DA QUADRA
Bia: 6
Nina: 4
Iara: 4
Rafa: 2
```

#### Parte C — A classe de dentro (6 min)

6. Abra o `Exemplo_SumulaDoJogo` e execute. Procure a classe `Gol`. Em que arquivo ela está? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. No fim do `Program.cs`, escreva `Partida.Gol gol = new Partida.Gol("Bia", 12);` e execute. O que a mensagem diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Desfaça.
8. Complete, com o docente:

| Classe | Onde está escrita | Quem pode usar |
|---|---|---|
| Com nome (`Jogador`) | num arquivo só dela | |
| Aninhada (`Gol`) | | |
| Tipo anônimo (a linha do mural) | | |

<div style="break-before: page"></div>

## AT05 — Desafio da SA2: os cartões do supervisor

- **Contextualização:** chegaram mais cinco ordens na Horizonte. O supervisor não quer ler a lista inteira: ele mandou **cinco cartões**, cada um com uma pergunta.
- **Objetivo:** responder a cada cartão com uma consulta na lista de ordens, e trocar uma pergunta com outra dupla.
- **Tempo estimado:** 76 min (preparação 8, Parte A 12, Parte B 22, Parte C 22, Parte D 12).
- **Recursos:** o repositório da dupla; Visual Studio; Terminal; `AT05_BlocoParaCopiar.txt`; os seis cartões; as suas AT03 e AT04, abertas ao lado; Material Teórico, seções 3 a 13.
- **Conhecimentos envolvidos:** 4.3.3 Anônima (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT03 e AT04; a oficina da Aula 9.
- **Entregáveis:** o repositório da dupla com quatro commits novos e os cartões respondidos.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V8, no fim da atividade.
- **Evidências esperadas:** as cinco respostas na tela; a pergunta da outra dupla respondida; os commits das duas pessoas.

> **Hoje os papéis invertem de novo.** A **Pessoa 2** digita as Partes A e C. A **Pessoa 1** digita as Partes B e D. Quem não digita lê o cartão, confere a resposta e pergunta. Executem a cada passo e só avancem quando funcionar.

#### Preparação (8 min)

1. **As duas pessoas**, cada uma no seu computador: `git pull`. Abram o projeto e executem. É a tela do fim da Aula 9? \_\_\_\_\_\_\_\_\_\_
2. O diagrama versão 4 ficou pronto? Se não, combinem quem termina e quando.
3. Espalhem os cinco cartões na mesa. Ao lado de cada um, digam o gesto da AT02: separar, pôr em fila, contar, somar, fazer montes ou copiar só o que interessa. Não escrevam código ainda.

| Cartão | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Gesto | | | | | |

<div style="break-before: page"></div>

#### Parte A — Menos linhas, a mesma tela (12 min · digita a Pessoa 2)

Antes de perguntar coisa nova, limpem o que já existe. Guardem a tela: ela **não pode mudar**.

1. No `Program.cs`, o contador `emManutencao` usa um `if` dentro do `foreach` do cadastro. Apaguem o contador e o `if` e contem numa linha só, **antes** do `Console.WriteLine` que mostra `Em manutenção`:

```csharp
int emManutencao = equipamentos.Count(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao);
```

2. Na classe `OrdemDeServico`, o método `CalcularMinutos` tem um acumulador e um `foreach`. Troquem os dois por **uma** linha, com `Sum`. O `return` fica.
3. Executem. A tela é a mesma? \_\_\_\_\_\_\_\_\_\_ Quantas linhas saíram, somando os dois arquivos? \_\_\_\_\_\_\_\_\_\_
4. **Pessoa 2** grava e envia. Depois, avisa: "enviei".

```powershell
git add .
git commit -m "Contagem e soma sem foreach"
git push
```

<div style="break-before: page"></div>

#### Parte B — Cartões 1, 2 e 3 (22 min · digita a Pessoa 1)

1. **Pessoa 1**, no seu computador: `git pull`. Abram `AT05_BlocoParaCopiar.txt` e colem as cinco ordens novas logo abaixo de `ordens.Add(ordem105);`. Executem: agora são dez ordens.
2. **Antes de programar**, respondam o cartão 1 olhando a tela, a lápis, no próprio cartão. É o gabarito de vocês.
3. **Cartão 1.** No **fim** do programa, escrevam o título e a consulta. Guardem a resposta na lista `pendentes`: ela serve para os cartões 2 e 3. Cada linha mostra o número, a máquina e o status:

```csharp
Console.WriteLine();
Console.WriteLine("1. O QUE AINDA NÃO FOI CONCLUÍDO?");
```

```csharp
Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.DescreverStatus()}");
```

O status que **não** queremos é `StatusDaOrdem.Concluida`. Qual é o sinal de "diferente"? \_\_\_\_\_\_\_\_\_\_ Quantas linhas apareceram? \_\_\_\_\_\_\_\_\_\_

4. **Cartão 2.** Ponham a lista `pendentes` em fila, da mais demorada para a mais rápida. O tempo de cada ordem vem do método `CalcularMinutos()`. Qual é a primeira? \_\_\_\_\_\_\_\_\_\_ E a última? \_\_\_\_\_\_\_\_\_\_
5. **Cartão 3.** São **dois números**, tirados da lista `pendentes`: os minutos que faltam e quantas ordens ninguém pegou. Ordem sem técnico tem `Tecnico` igual a `""`. Mostrem numa linha só:

```text
3. QUANTO TRABALHO FALTA?
310 min. Sem técnico: 4 ordens
```

> Esses números são do cartão **X**. No cartão **Y**: `325 min. Sem técnico: 3 ordens`.

6. **Pessoa 1** grava e envia, com a mensagem `Perguntas 1 a 3 do supervisor`.

<div style="break-before: page"></div>

#### Parte C — Cartões 4 e 5 (22 min · digita a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Executem.
2. **Cartão 4.** Façam um monte para cada técnico, com **todas** as ordens. Cada linha mostra o nome, quantas ordens e quantos minutos. Para contar o monte inteiro, os parênteses ficam vazios: `monte.Count()`.
3. Executem. Apareceu um monte **sem nome**. Quem são? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O supervisor não pediu esses. Que gesto vem **antes** de fazer os montes? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Consertem.

```text
4. QUANTO CADA TÉCNICO PEGOU?
Carla Dias    3 ordens, 195 min
Davi Reis     3 ordens, 135 min
```

> No cartão **Y**: Carla Dias, 3 ordens e 125 min; Davi Reis, 4 ordens e 180 min.

4. **Cartão 5.** O mural vai para a porta da oficina: das ordens que ninguém pegou, só o número, a máquina e os minutos. Façam o `mural` com `Where`, `Select` e `ToList`, um em cada linha. Dentro do `new { }`, dois dados precisam de nome:

| No mural | De onde vem | Precisa de nome? |
|---|---|---|
| `Numero` | `ordem.Numero` | não |
| `Maquina` | `ordem.Equipamento.Nome` | sim: `Maquina = ...` |
| `Minutos` | `ordem.CalcularMinutos()` | sim: `Minutos = ...` |

```text
5. O MURAL DA OFICINA
103  PRENSA-08   20 min
105  TORNO-02    25 min
109  PRENSA-11   15 min
110  TORNO-02    70 min
```

> No cartão **Y**, a 103 não aparece: a Carla já pegou.

5. **T1.** Logo depois de `ordens.Add(ordem110);`, ponham `ordem109.Iniciar(carla.Nome);`. **Antes de executar**, marquem quais respostas mudam: 1 ( ) &nbsp; 2 ( ) &nbsp; 3 ( ) &nbsp; 4 ( ) &nbsp; 5 ( ). Executem e confiram. Vocês mexeram em alguma consulta? \_\_\_\_\_\_\_\_\_\_ Apaguem a linha.
6. **Pessoa 2** grava e envia, com a mensagem `Perguntas 4 e 5 do supervisor`.

<div style="break-before: page"></div>

#### Parte D — A pergunta da outra dupla (12 min · digita a Pessoa 1)

1. No cartão em branco, escrevam **uma pergunta** sobre as ordens ou os equipamentos. Regra: a resposta tem que estar nos dados que o programa já tem. Resolvam na mão, atrás do cartão.
2. Troquem de cartão com a dupla ao lado. **Pessoa 1**: `git pull`. Respondam à pergunta que chegou com uma consulta, no fim do programa.
3. As duas duplas conferem juntas. Deu diferente? Antes de dizer que está errado, perguntem: "como vocês leram a pergunta?".

- A pergunta que chegou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Os gestos que usamos: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. **Pessoa 1** grava e envia, com a mensagem `A pergunta da outra dupla`. **Pessoa 2**: `git pull`.

#### Confiram antes de chamar o docente

| | A gente conferiu | Sim |
|---|---|---|
| V1 | A Parte A tirou o contador e o acumulador, e a tela não mudou | |
| V2 | Cartão 1: a lista `pendentes` vem de um `Where`, e a resposta confere com a que foi feita a lápis | |
| V3 | Cartão 2: a fila começa pela ordem mais demorada | |
| V4 | Cartão 3: os dois números saem da lista `pendentes`, com `Sum` e `Count` | |
| V5 | Cartão 4: um monte por técnico, sem o monte de quem não tem nome | |
| V6 | Cartão 5: o mural usa `new { }`, e nenhuma classe nova foi criada | |
| V7 | A pergunta da outra dupla foi respondida, e as duas duplas conferiram | |
| V8 | O `git log --oneline` mostra os quatro commits de hoje, e as **duas** pessoas digitaram | |

**Terminou?** Tem um **cartão extra** com o docente. Ou saiam da conta do GitHub (Guia do Git, seção 27) e façam a AT06.

<div style="break-before: page"></div>

## AT06 — Complementar: a biblioteca de jogos

- **Contextualização:** a biblioteca do videogame tem oito jogos (títulos inventados). Cada um tem o título, o gênero, as horas jogadas e se já foi zerado.
- **Objetivo:** escolher sozinho o gesto certo para cada pergunta.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_BibliotecaDeJogos`; Material Teórico, seções 3 a 9 e 14.
- **Conhecimentos envolvidos:** 4.3.3 Anônima (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (clean code) (PC p. 48).
- **Requisitos:** AT05.
- **Entregáveis:** o projeto com as quatro respostas.
- **Critérios de avaliação:** formativa, sem nota. Uma consulta para cada pergunta.
- **Evidências esperadas:** a tela do programa.

Copie o projeto para `BE\Aula10` e responda, uma pergunta por vez:

1. **Falta zerar:** que jogos ainda não chegaram ao fim? Mostre só os títulos.
2. **Horas jogadas:** quantas horas, no total?
3. **Horas por gênero:** um monte para cada gênero, com a soma das horas.
4. **Os três mais jogados:** só o título e as horas, do maior para o menor. Para ficar com os três primeiros, use `.Take(3)` antes do `ToList()`.

```text
OS TRÊS MAIS JOGADOS
Placar Final: 65 h
Reino de Barro: 42 h
Rali do Sertão: 33 h
```

5. **Quer mais um?** Qual gênero tem mais horas? Primeiro, responda olhando a tela da pergunta 3: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Depois, pense: que gesto falta para o programa responder sozinho? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com o código para completar

- **Contextualização:** se a dupla travou na AT05, siga este roteiro com o docente. As telas são as da AT05.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 76 min, no lugar do enunciado da AT05. A preparação, os cartões, as telas e a lista de conferência são os mesmos.
- **Recursos:** a AT05, para as telas; os cartões; as suas AT03 e AT04, abertas ao lado.
- **Conhecimentos envolvidos:** os da AT05. **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente. **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V8). **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — Menos linhas (Parte A)

No `Program.cs`, apaguem `int emManutencao = 0;` e o `if` de dentro do `foreach`. Antes da linha que mostra `Em manutenção`:

```csharp
int emManutencao = equipamentos.____________(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao);
```

Na `OrdemDeServico`, o método inteiro fica assim:

```csharp
public int CalcularMinutos()
{
    return Servicos.____________(servico => servico.____________);
}
```

Executem, gravem e enviem.

#### Passo 2 — Cartão 1 (Parte B, itens 1 a 3)

Colem o bloco das cinco ordens. No fim do programa:

```csharp
Console.WriteLine();
Console.WriteLine("1. O QUE AINDA NÃO FOI CONCLUÍDO?");

List<OrdemDeServico> pendentes = ordens.____________(ordem => ordem.Status != StatusDaOrdem.____________).ToList();

foreach (OrdemDeServico ordem in ____________)
{
    Console.WriteLine($"{ordem.Numero}  {ordem.Equipamento.Nome,-12}{ordem.DescreverStatus()}");
}
```

#### Passo 3 — Cartão 2 (Parte B, item 4)

```csharp
List<OrdemDeServico> fila = ____________.OrderByDescending(ordem => ordem.____________()).ToList();
```

O título e o `foreach` são parecidos com os do cartão 1. No lugar do status, mostrem `{ordem.CalcularMinutos()} min`.

<div style="break-before: page"></div>

#### Passo 4 — Cartão 3 (Parte B, item 5)

```csharp
int minutosQueFaltam = pendentes.____________(ordem => ordem.CalcularMinutos());
int semTecnico = pendentes.____________(ordem => ordem.Tecnico == "");

Console.WriteLine();
Console.WriteLine("3. QUANTO TRABALHO FALTA?");
Console.WriteLine($"{____________} min. Sem técnico: {____________} ordens");
```

Gravem e enviem.

#### Passo 5 — Cartão 4 (Parte C, itens 2 e 3)

Primeiro **sem** o `Where`, para ver o monte sem nome. Depois, completem:

```csharp
foreach (var monte in ordens.Where(ordem => ordem.Tecnico != "").____________(ordem => ordem.____________))
{
    Console.WriteLine($"{monte.____________,-14}{monte.Count()} ordens, {monte.Sum(ordem => ordem.CalcularMinutos())} min");
}
```

#### Passo 6 — Cartão 5 (Parte C, item 4)

```csharp
var mural = ordens
    .Where(ordem => ordem.Tecnico == ________)
    .Select(ordem => ____________ { ordem.Numero, Maquina = ordem.Equipamento.____________,
                                    Minutos = ordem.CalcularMinutos() })
    .____________();

Console.WriteLine();
Console.WriteLine("5. O MURAL DA OFICINA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Numero}  {linha.____________,-12}{linha.____________} min");
}
```

Façam o T1, gravem e enviem.

#### Passo 7 — A pergunta da outra dupla (Parte D)

Escolham a frase que combina com a pergunta que chegou e copiem a forma:

| A pergunta diz… | A forma |
|---|---|
| "quais…" | `lista.Where(item => ...).ToList()` |
| "quantos…" | `lista.Count(item => ...)` |
| "quanto dá, no total…" | `lista.Sum(item => ...)` |
| "do maior para o menor…" | `lista.OrderByDescending(item => ...).ToList()` |
| "para cada…" | `lista.GroupBy(item => ...)` |

<div style="break-before: page"></div>

## Fechamento — O semáforo da aula e da dupla

Nome: ______________________________    Trabalhei com: ______________________________

**Individual.** Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei escolher o gesto certo para uma pergunta: separar, contar, somar, pôr em fila ou fazer montes. | | | |
| 2. Sei escrever a consulta com a seta e explicar a pergunta em voz alta. | | | |
| 3. Sei copiar só o que interessa, com `new { }`, e dizer quem pode usar uma classe com nome, uma aninhada e um tipo anônimo. | | | |

Agora, a dupla. São as mesmas frases das últimas aulas. Marque **sempre**, **às vezes** ou **ainda não**:

| Frase | Sempre | Às vezes | Ainda não |
|---|---|---|---|
| 4. Digitei a minha parte e expliquei o que fazia. | | | |
| 5. Li e perguntei enquanto a outra pessoa digitava, sem tomar o teclado. | | | |
| 6. Quando a gente discordou, os dois falaram antes de decidir. | | | |

- Uma coisa que a outra pessoa fez hoje e que ajudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

- Na próxima aula, eu vou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Lembrete:** a BE-NP1b, do roteiro da Aula 9, é para trazer pronta na Aula 11.
