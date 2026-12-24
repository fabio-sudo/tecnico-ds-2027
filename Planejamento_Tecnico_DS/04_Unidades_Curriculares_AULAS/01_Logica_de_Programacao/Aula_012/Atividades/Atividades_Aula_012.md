# Aula 12 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula12` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | O mapa do jogo: linha e coluna | Individual, no caderno | 12 min | E2 |
| AT02 | Jogo: batalha naval | Dupla contra dupla, com a folha do jogo | 20 min | E3 |
| AT03 | Prática guiada: a tabela do campeonato | Individual, no Visual Studio, junto com o docente | 40 min | E4 |
| AT04 | O placar das fases | Individual, no caderno e no Visual Studio, junto com o docente | 25 min | E5 |
| AT05 | **Desafio da SA3:** a tabela das prensas (Etapa 2) | Individual, no Visual Studio e no Terminal | 70 min | E6 |
| AT06 | Complementar: a batalha naval no computador | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 70 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_CestasComVetores`, `Exemplo_CestasComMatriz`, `Exemplo_CestasComTotais`, `Exemplo_PassosDoGrupo` e `Exemplo_LinhaTrocada`: exemplos do Material Teórico;
    - `AT03_TabelaDoCampeonato` e `AT04_PlacarDasFases`: os pontos de partida;
- pasta `Atividades/drawio`:
    - `Exemplo_PercorrerMatriz.drawio`: o fluxograma dos dois laços;
- `Atividades/Folha_BatalhaNaval_AT02.pdf`: a folha do jogo, uma por dupla.

Guias das ferramentas (pasta `../../Ferramentas`):

- Visual Studio: seções 10 (abrir um projeto pronto), 16 (a posição que não existe) e 17 (a linha trocada com a coluna);
- Git: seção 20 (o commit que fecha uma etapa).

**Casas decimais:** no **teclado**, com o programa rodando, use **vírgula**: `72,5`. No **código**, use **ponto**: `72.5`.

---

## AT01 — O mapa do jogo

- **Contextualização:** no jogo de aventura, o chão da sala é dividido em quadrados. Cada quadrado esconde moedas. O programa guarda tudo numa matriz chamada `mapa`.
- **Objetivo:** achar um valor pela linha e pela coluna e acompanhar um laço dentro do outro.
- **Tempo estimado:** 12 min (Parte A 6, Parte B 3, Parte C 3).
- **Recursos:** este caderno; Material Teórico, seções 3 a 6.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30).
- **Requisitos:** ter acompanhado a explicação da tabela com linhas e colunas.
- **Entregáveis:** as respostas, o mapa preenchido e os totais.
- **Critérios de avaliação:** formativa, sem nota. A linha vem primeiro, e as duas contagens começam em 0.
- **Evidências esperadas:** as três partes preenchidas.

```csharp
int[,] mapa =
{
    { 5, 0, 8, 2 },
    { 1, 9, 6, 4 },
    { 7, 3, 12, 0 }
};
```

<img src="img/at01_mapa.png" alt="A matriz mapa, com 3 linhas e 4 colunas numeradas a partir do 0" width="300">

#### Parte A — Onde e quanto (6 min)

1. O que aparece na tela?

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(mapa[0, 2]);` | |
| `Console.WriteLine(mapa[2, 0]);` | |
| `Console.WriteLine(mapa[1, 3]);` | |
| `Console.WriteLine(mapa[1, 1] + 1);` | |
| `Console.WriteLine(mapa[1, 1 + 1]);` | |

2. O quadrado com 12 moedas é `mapa[`\_\_\_\_`, `\_\_\_\_`]`.
3. O último quadrado, embaixo e à direita, é `mapa[`\_\_\_\_`, `\_\_\_\_`]`. E `mapa[3, 0]`: existe? ( ) Sim ( ) Não

#### Parte B — Mudar o mapa (3 min): o que há em cada quadrado depois destas três linhas?

```csharp
mapa[0, 1] = 10;
mapa[2, 2] = mapa[2, 2] + 1;
mapa[1, 0] = mapa[0, 3];
```

<img src="img/at01_mapa_vazio.png" alt="O mapa vazio, para preencher" width="330">

#### Parte C — Somar cada linha (3 min)

Volte aos valores **do começo**. O programa soma as moedas de cada linha:

```csharp
for (int linha = 0; linha < 3; linha++)
{
    int total = 0;

    for (int coluna = 0; coluna < 4; coluna++)
    {
        total = total + mapa[linha, coluna];
    }

    Console.WriteLine($"Linha {linha}: {total} moedas");
}
```

1. Escreva o que aparece na tela:

| Linha | Os quatro valores | Total |
|---|---|---|
| 0 | 5 + 0 + 8 + 2 | |
| 1 | | |
| 2 | | |

2. A linha da soma, no laço de dentro, acontece \_\_\_\_\_\_ vezes. A mensagem aparece \_\_\_\_\_\_ vezes.

---

## AT02 — Jogo: batalha naval

- **Contextualização:** cada dupla esconde 6 navios num mapa. Para acertar os navios da outra dupla, é preciso falar o tiro **do jeito que o programa entende**.
- **Objetivo:** usar linha e coluna, na ordem certa, para achar um lugar da matriz.
- **Tempo estimado:** 20 min (3 para as regras e o mapa, 3 de treino, 12 de jogo e 2 de fechamento).
- **Recursos:** a folha do jogo (`Folha_BatalhaNaval_AT02.pdf`), uma por dupla; lápis e borracha; Material Teórico, seções 3 e 4.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30).
- **Requisitos:** AT01 corrigida.
- **Entregáveis:** a folha com o registro dos tiros.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A dupla escreve os tiros com a linha primeiro e não atira em lugar que não existe.
- **Evidências esperadas:** os tiros escritos como código; as respostas da outra dupla.

#### Preparar

1. Formem grupos de duas duplas. Sentem-se de frente, sem mostrar a folha.
2. No quadro **MEU MAPA**, escrevam **1** em 6 quadrados: são os navios. Cada navio ocupa um quadrado. Os outros valem 0.
3. O mapa é uma matriz de **4 linhas** (0 a 3) e **5 colunas** (0 a 4).

#### Regras do jogo

1. Na sua vez, a dupla **escreve** o tiro no registro e só depois fala: "mapa, dois, três" para `mapa[2, 3]`.
2. A outra dupla olha o próprio mapa e responde com o **valor**: 1 é navio, 0 é água.
3. Anotem a resposta no quadro **MEUS TIROS**, no lugar certo.
4. **Tiro em lugar que não existe**, como `mapa[4, 0]`, perde a vez. Num programa, seria a `IndexOutOfRangeException`.
5. As duplas se alternam. São **8 tiros** para cada uma. Vence quem acertar mais navios.
6. Se faltar gente, um trio joga como dupla.

#### Treino, com o mapa do slide

| Tiro | O que o mapa responde |
|---|---|
| `mapa[1, 3]` | |
| `mapa[3, 1]` | |
| `mapa[4, 2]` | |
| `mapa[3, 4]` | |

#### Depois do jogo (2 min)

1. Quantos navios há na linha 0 do **seu** mapa? \_\_\_\_\_\_ E na coluna 0? \_\_\_\_\_\_
2. Para o programa contar os navios da linha 0, o que muda a cada volta: a linha ou a coluna? \_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: a tabela do campeonato

- **Contextualização:** três turmas (fictícias) jogam o campeonato de futsal da escola. O programa mostra o total de gols de cada uma, mas cada turma tem um vetor e um laço só dela.
- **Objetivo:** trocar vários vetores por uma matriz, mostrar a tabela, somar cada linha e entender o erro da linha trocada com a coluna.
- **Tempo estimado:** 40 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_TabelaDoCampeonato`; Material Teórico, seções 5 a 8 e 11; Guia do Visual Studio, seção 17.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** projeto `AT03_TabelaDoCampeonato` copiado para `LOG\Aula12`.
- **Entregáveis:** o projeto com a tabela, os totais e a quarta turma; as respostas.
- **Critérios de avaliação:** formativa, sem nota. A tabela aparece alinhada, com os totais 6, 4 e 7.
- **Evidências esperadas:** o programa executando na tela; as respostas.

**Passo 1 — Um laço para cada turma (4 min).** Execute. Quantos vetores há no programa? \_\_\_\_\_\_ E quantos laços? \_\_\_\_\_\_ Com 10 turmas, seriam quantos? \_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 2 — A matriz (10 min). Apague tudo, menos o primeiro comentário, e escreva:

```csharp
// linha: time (3); coluna: rodada (4)

string[] nomes = { "1A", "1B", "1C" };
int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};
int times = 3;
int rodadas = 4;
```

1. `nomes` guarda textos e é um vetor de \_\_\_\_\_\_\_\_\_\_. `gols` guarda números inteiros e é uma \_\_\_\_\_\_\_\_\_\_.
2. Escreva os dois laços, um dentro do outro:

```csharp
for (int time = 0; time < times; time++)
{
    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.WriteLine($"{nomes[time]}, rodada {rodada + 1}: {gols[time, rodada]}");
    }
}
```

3. Execute. Quantas linhas apareceram? \_\_\_\_\_\_ Quando o nome da turma muda? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 3 — Em forma de tabela (8 min).** A tela deve ficar assim:

```text
     R1   R2   R3   R4
1A    2    0    3    1
1B    1    1    0    2
1C    0    4    1    2
```

1. Antes dos laços, escreva a linha do título, entre aspas, com os espaços.
2. Dentro do laço de fora, **antes** do de dentro, mostre o nome com `Console.Write(nomes[time]);`.
3. No laço de dentro, troque a mensagem por `Console.Write($"{gols[time, rodada],5}");`.
4. **Depois** do laço de dentro, mude de linha com `Console.WriteLine();`.

O que faz o `,5`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — O total de cada turma (8 min)

1. Crie `int total = 0;` dentro do laço de fora, antes do nome.
2. No laço de dentro, depois do `Console.Write`, some: `total = total + gols[time, rodada];`.
3. No lugar do `Console.WriteLine();`, mostre o total: `Console.WriteLine($"{total,8}");`.
4. No título, acrescente `Total`. Confira: 1A tem \_\_\_\_\_\_, 1B tem \_\_\_\_\_\_ e 1C tem \_\_\_\_\_\_.
5. Por que o `total` nasce dentro do laço de fora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 5 — O erro de propósito e mais uma turma (10 min)

1. No `Console.Write` do laço de dentro, troque a ordem: `gols[rodada, time]`. Execute com o botão verde.
2. Quantos valores apareceram antes de parar? \_\_\_\_\_\_ Na janela Locais, `time` vale \_\_\_\_\_\_ e `rodada` vale \_\_\_\_\_\_.
3. Então o programa procurou `gols[`\_\_\_\_`, `\_\_\_\_`]`. Qual dos dois números não existe? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Pare a depuração e desfaça a troca. Execute: a tabela voltou?
5. Entrou a turma 1D, com 3, 3, 0 e 1 gols. O que você precisa mudar no programa?
    - no vetor `nomes`: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - na matriz `gols`: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - na variável \_\_\_\_\_\_\_\_\_\_\_\_\_\_: de 3 para 4
    - nos laços: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Teste. O total da 1D é \_\_\_\_\_\_. Salve.

---

## AT04 — O placar das fases

- **Contextualização:** Bia e Leo jogam um jogo de 3 fases. O placar mostra o total de cada jogador. Falta saber em qual **fase** os dois juntos fizeram mais pontos.
- **Objetivo:** somar cada coluna da matriz, com os laços trocados de lugar.
- **Tempo estimado:** 25 min, fazendo junto com o docente.
- **Recursos:** este caderno; Visual Studio; projeto `AT04_PlacarDasFases`; Material Teórico, seções 8 e 9.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30).
- **Requisitos:** AT03 terminada; projeto `AT04_PlacarDasFases` copiado para `LOG\Aula12`.
- **Entregáveis:** a tabela no papel; o projeto com a linha `Soma`.
- **Critérios de avaliação:** formativa, sem nota. O programa acerta os dois testes, e o total geral confere pelos dois lados.
- **Evidências esperadas:** a tabela; o programa executando.

**1. No papel (6 min).** Some as linhas. Depois, some as colunas:

| | Fase 1 | Fase 2 | Fase 3 | Total do jogador |
|---|---|---|---|---|
| Bia | 300 | 450 | 200 | |
| Leo | 250 | 500 | 400 | |
| **Soma da fase** | | | | |

- Para somar a coluna da fase 1, qual número fica parado: o do jogador ou o da fase? \_\_\_\_\_\_\_\_\_\_\_\_
- O canto de baixo, à direita, pode ser calculado de dois jeitos. Os dois dão o mesmo resultado? ( ) Sim ( ) Não

**2. No Visual Studio (3 min).** Execute com os valores da tabela. Em qual linha do código a matriz é criada? Ela começa com qual valor em todos os lugares? \_\_\_\_\_\_

#### 3. O código (10 min). Escreva no fim do programa, depois do último laço:

1. Crie `int totalGeral = 0;` e mostre a palavra com `Console.Write("Soma");`.
2. Escreva o laço de fora. Você quer **um total por fase**, então o laço de fora é o da \_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. Dentro dele, crie `int totalDaFase = 0;`.
4. Escreva o laço de dentro, que passa pelos jogadores e soma: `totalDaFase = totalDaFase + pontos[`\_\_\_\_\_\_\_\_\_\_\_\_`, `\_\_\_\_\_\_\_\_\_\_\_\_`];`.
5. Depois do laço de dentro, mostre `totalDaFase` com 6 espaços e some no `totalGeral`.
6. Depois do laço de fora, mostre `totalGeral` com 8 espaços e mude de linha.

```text
        F1    F2    F3   Total
Bia    300   450   200     950
Leo    250   500   400    1150
Soma   550   950   600    2100
```

#### 4. Teste (4 min)

| Teste | Bia | Leo | Soma por fase | Total geral | Conferiu? |
|---|---|---|---|---|---|
| 1 | 300, 450, 200 | 250, 500, 400 | | | |
| 2 | 100, 100, 100 | 0, 0, 0 | | | |

**5. Para pensar (2 min).** Nos dois pares de laços, dentro dos colchetes está escrito `[jogador, fase]`. O que mudou, então, de um par para o outro? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT05 — Desafio da SA3: a tabela das prensas (Etapa 2)

- **Contextualização:** a supervisão da linha de estampagem quer ver, numa tela só, as temperaturas de três prensas em quatro horas. Quer saber qual prensa e qual hora tiveram mais alertas, a partir de 70 °C.
- **Objetivo:** guardar a tabela máquina × hora numa matriz e mostrar a média e os alertas de cada prensa, os alertas de cada hora e o total. **Com isso, você entrega a Etapa 2.**
- **Tempo estimado:** 70 min (Parte A 8, Parte B 16, Parte C 16, Parte D 14, Parte E 8 e 8 para a conferência e o portfólio).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; a folha do portfólio da SA3; Visual Studio; Terminal; Material Teórico, seções 7 a 13; o projeto `Exemplo_PassosDoGrupo`; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30); 3.6 Vetores (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30); LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** as leituras no vetor (AT05 da Aula 11) funcionando. Se a sua não está pronta, peça ao docente o ponto de partida.
- **Entregáveis:** o projeto com a opção 4 e 4 commits; a tabela de testes; o registro de decisões; a parte do aluno na Etapa 2 do portfólio.
- **Critérios de avaliação:** formativa, no portfólio. Lista V1 a V6, abaixo. O docente confere o critério CR02 da SA3.
- **Evidências esperadas:** o programa executando os quatro testes; o `git log --oneline` e o `git status`; a folha do portfólio.

#### A tela esperada (execução real)

```text
Opção: 4
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5    91,0    64,5    74,0        2
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       2       0   Total: 5
```

> **Uma parte de cada vez.** Execute e teste no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — O ponto de partida (8 min)

1. Abra o seu Monitor. Execute com 1, 4 leituras (68; 72,5; 91; 64,5), 2, 3 e 0. A média é 74,0, e aparecem 2 alertas?
2. Se o docente anotou algum ajuste na Aula 11, faça agora.
3. No Terminal, na pasta do projeto, digite `git status`. Se aparecer `modified`, grave antes de continuar: `git add .` e `git commit -m "Ajuste das leituras em vetor"`.

#### Parte B — A tabela na tela (16 min)

Use o exemplo dos passos do grupo como modelo:

| No exemplo dos passos | No Monitor de Turno |
|---|---|
| `nomes`: os nomes das linhas | `prensas` |
| `passos` | `tabela` |
| `int[,]` | \_\_\_\_\_\_\_\_\_\_\_\_, porque a temperatura tem casa decimal |
| `pessoas` e `pessoa` | `maquinas` e `maquina` |
| `dias` e `dia` | \_\_\_\_\_\_\_\_\_\_\_\_ e \_\_\_\_\_\_\_\_\_\_\_\_ |

1. **Antes** do `while` do menu, depois do vetor `temperaturas`, escreva os dados do turno. Atenção ao **ponto** nas casas decimais:

```csharp
// A tabela do turno: linha = prensa (3); coluna = hora (4)
string[] prensas = { "P-03", "P-07", "P-09" };
double[,] tabela =
{
    { 61.0, 63.5, 66.0, 64.0 },
    { 68.0, 72.5, 91.0, 64.5 },
    { 70.0, 75.5, 73.0, 69.5 }
};
int maquinas = 3;
int horas = 4;
```

2. No menu, escreva a linha `4 - Ver tabela das prensas`, entre a 3 e a 0. Troque a mensagem de opção inválida para `Escolha 1, 2, 3, 4 ou 0.`.
3. Crie o `else if (opcao == 4)` antes do `else if (opcao == 0)`. Dentro dele, mostre o título e a linha das horas.
4. Escreva os dois laços. O de fora é o da prensa. Antes do laço de dentro, mostre o nome da prensa e **três espaços**: `Console.Write($"{prensas[maquina]}   ");`.
5. No laço de dentro, mostre a temperatura com 8 espaços e uma casa decimal: `{tabela[maquina, hora],8:F1}`.
6. Depois do laço de dentro, mude de linha. Execute: aparecem as 12 temperaturas, alinhadas?

#### Parte C — Média e alertas de cada prensa (16 min)

1. Dentro do laço de fora, antes do nome, crie `double soma = 0;` e `int alertas = 0;`. Por que `soma` não pode ser `int`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. No laço de dentro, some a temperatura. Depois, conte o alerta com um `if`: 70 ou mais.
3. Depois do laço de dentro, calcule a média. A soma é dividida por `maquinas` ou por `horas`? \_\_\_\_\_\_\_\_\_\_\_\_
4. No lugar do `Console.WriteLine();`, mostre a média, com `,8:F1`, e os alertas, com `,9`. Acrescente `Média` e `Alertas` no título.
5. Confira com a calculadora a linha da P-07: 68 + 72,5 + 91 + 64,5 = \_\_\_\_\_\_\_\_. Dividido por 4 = \_\_\_\_\_\_\_\_.

#### Parte D — Alertas de cada hora (14 min)

1. No papel, conte os alertas da hora 1: olhe só a **coluna** da hora 1. Quantos valores são 70 ou mais? \_\_\_\_\_\_
2. Você quer **um número por hora**. O laço de fora é o da \_\_\_\_\_\_\_\_\_\_.
3. Depois do último laço da Parte C, crie `int totalDeAlertas = 0;` e mostre a palavra com `Console.Write("Alertas");`.
4. Escreva os dois laços, agora com a hora por fora. O contador `alertasDaHora` nasce dentro do laço de \_\_\_\_\_\_\_\_\_\_.
5. Mostre `alertasDaHora` com 8 espaços e some no `totalDeAlertas`.
6. No fim, depois de todos os laços, mostre três espaços, a palavra `Total:` e o total.
7. A soma da **coluna** Alertas (0 + 2 + 3) é igual à soma da **linha** Alertas? ( ) Sim ( ) Não

#### Parte E — Testar e gravar (8 min)

| Teste | O que fazer | O que precisa aparecer | Aconteceu? |
|---|---|---|---|
| 1 | Abrir o programa e escolher 4 | A tela esperada, com o total 5 | |
| 2 | 1, com 68; 72,5; 91; 64,5. Depois 2, depois 7 | Média 74,0, máxima 91,0 na leitura 3, mínima 64,5, alertas 2: iguais aos da linha P-07. Com 7, `Escolha 1, 2, 3, 4 ou 0.` | |
| 3 | 4 e, em seguida, 4 de novo | A mesma tabela, com os mesmos números. Nada se acumula | |
| 4 | Trocar os valores no código pelos do **turno B**, abaixo, e escolher 4 | Médias 70,0, 65,0 e 69,5. Alertas 4, 2 e 0. Por hora: 1, 1, 2 e 2. Total 6 | |

#### Turno B, para o teste 4

```csharp
    { 70.0, 70.0, 70.0, 70.0 },
    { 50.0, 60.0, 70.0, 80.0 },
    { 69.5, 69.5, 69.5, 69.5 }
```

Terminou o teste 4? **Volte os valores do primeiro turno** e execute mais uma vez. Depois, grave a versão (Guia do Git, seção 20):

1. `git status`
2. `git add .`
3. `git commit -m "Etapa 2: tabela das prensas com média e alertas"`
4. `git log --oneline` e `git status`

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma vez)

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Confira antes de chamar o docente (8 min, com o portfólio)

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | As leituras digitadas continuam no vetor, e a média, a máxima, a mínima e os alertas da opção 2 estão certos. | | |
| V2 | A tabela das três prensas está numa matriz `double[,]`, criada antes do menu, e aparece alinhada na opção 4. | | |
| V3 | A média e os alertas de cada prensa estão certos nos dois turnos. | | |
| V4 | Os alertas de cada hora e o total estão certos nos dois turnos. O total confere pelos dois lados. | | |
| V5 | Sei mostrar no código a linha e a coluna, dizer qual laço dá a volta completa e explicar por que o contador nasce dentro do laço de fora. | | |
| V6 | O commit da Etapa 2 está gravado: o `git log` mostra pelo menos 4 commits, e o `git status` mostra `working tree clean`. | | |

**Portfólio.** Na folha da SA3, preencha a parte do **aluno** na **Etapa 2**: a mensagem do commit, o que já funciona e o que você aprendeu. Entregue a folha ao docente.

---

## AT06 — Complementar: a batalha naval no computador

- **Contextualização:** o jogo da AT02 agora é contra o computador. O mapa está escrito no código, e o jogador tem 5 tiros.
- **Objetivo:** usar uma linha e uma coluna digitadas para olhar e mudar a matriz, recusando o que não existe.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; Material Teórico, seções 4 e 11; a recusa da Aula 10.
- **Conhecimentos envolvidos:** 3.7 Matrizes (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB10 — Utilizar vetores e matrizes na elaboração do programa (PC p. 30).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula12\AT06_BatalhaNaval`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa faz os 5 tiros, recusa o que está fora do mapa e conta os acertos.
- **Evidências esperadas:** o programa executando.

#### Enunciado

1. Crie o projeto `AT06_BatalhaNaval` em `LOG\Aula12`. **Não** crie dentro da pasta da SA3.
2. Comece com o mapa:

```csharp
int[,] mapa =
{
    { 0, 1, 0, 0, 0 },
    { 0, 0, 0, 1, 0 },
    { 1, 0, 0, 0, 1 },
    { 0, 0, 1, 0, 1 }
};
```

3. Com um `for` de 5 tiros, peça a linha, de 0 a 3, e a coluna, de 0 a 4. Recuse o que estiver fora, com um `while` para cada uma.
4. Se o lugar tiver 1, mostre `Acertou!`, conte o acerto e coloque 0 naquele lugar: o navio afundou. Se tiver 0, mostre `Água.`.
5. No fim, mostre `Acertos: 3 em 5 tiros`.
6. **Teste:** (1, 3), (3, 1), (2, 4), (1, 3) de novo e (0, 1). São 3 acertos. No terceiro tiro, digite antes 4 e -1 na linha, e 5 na coluna: o programa precisa perguntar de novo.
7. **Perguntas:**
    - Por que o tiro repetido em (1, 3) deu água? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - Neste programa não há um laço dentro do outro para percorrer o mapa. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 70 min, no lugar do enunciado da AT05 (as tabelas de teste e de conferência são as mesmas).
- **Recursos:** as telas abaixo; o projeto `Exemplo_PassosDoGrupo`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O começo.** Faça a Parte A da AT05.

#### Passo 2 — A tabela na tela: quatro mudanças, em quatro lugares

| Mudança | Onde fica |
|---|---|
| Os nomes, a matriz e os dois tamanhos | Antes do `while` do menu, depois do vetor `temperaturas` |
| A linha `4 - Ver tabela das prensas` | No menu, entre a 3 e a 0 |
| `Escolha 1, 2, 3, 4 ou 0.` | No último `else` |
| A opção 4 | Num `else if` novo, antes do `else if (opcao == 0)` |

Copie estes comentários para dentro da opção 4 e troque um de cada vez pelo código:

```csharp
// mostrar o título
// mostrar a linha das horas
// for: para cada maquina
// {
//     Write: o nome da prensa e três espaços
//     for: para cada hora
//     {
//         Write: a temperatura, com ,8:F1
//     }
//     WriteLine: mudar de linha
// }
```

A tela no fim deste passo:

```text
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4
P-03       61,0    63,5    66,0    64,0
P-07       68,0    72,5    91,0    64,5
P-09       70,0    75,5    73,0    69,5
```

A linha das horas começa com **9 espaços**. Entre uma hora e outra há 2 espaços.

#### Passo 3 — A média e os alertas: três lugares do mesmo laço

| Onde | O que colocar |
|---|---|
| Dentro do laço de fora, antes do nome da prensa | `soma` e `alertas` começando com 0 |
| Dentro do laço de dentro, depois do `Write` | A soma e o `if` do alerta |
| Depois do laço de dentro, no lugar do `WriteLine();` | A conta da média e a linha que mostra a média e os alertas |

No exemplo dos passos, essas três partes estão no primeiro par de laços. `diasNaMeta` vira `alertas`.

#### Passo 4 — Os alertas de cada hora

Abra o exemplo dos passos no **segundo** par de laços, o que começa em `int total = 0;`, e troque os nomes:

| No exemplo | No Monitor |
|---|---|
| `total` | `totalDeAlertas` |
| `"Meta"` | `"Alertas"` |
| `dia` e `dias` | `hora` e `horas` |
| `pessoasNaMeta` | `alertasDaHora` |
| `pessoa` e `pessoas` | `maquina` e `maquinas` |
| `passos[pessoa, dia] >= 8000` | `tabela[maquina, hora] >= 70` |
| `,7` | `,8` |

**Passo 5 — Testar e gravar.** Faça os testes da Parte E. Depois, no Terminal, na pasta do projeto, grave o commit. A resposta de uma execução real:

```text
> git add .
> git commit -m "Etapa 2: tabela das prensas com média e alertas"
[master 88cb85a] Etapa 2: tabela das prensas com média e alertas
 1 file changed, 63 insertions(+), 2 deletions(-)
> git log --oneline
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos dos commits e os números de linhas são diferentes em cada computador.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei achar um valor na tabela: primeiro a linha, depois a coluna. | | | |
| 2. Sei mostrar uma matriz inteira, com um laço dentro do outro. | | | |
| 3. Sei calcular o total de cada linha. | | | |
| 4. Sei calcular o total de cada coluna, trocando os laços de lugar. | | | |
| 5. Meu Monitor de Turno mostra a tabela das prensas, com a Etapa 2 gravada no Git. | | | |
