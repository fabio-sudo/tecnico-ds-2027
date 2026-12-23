# Gabarito — Aula 11 (LOG-A011) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 23/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a011.py testar`).
>
> - Foram testados 64 programas (exemplos, pontos de partida, AT01, rodadas do jogo, passos da AT03, partes da AT05, soluções e versões com erro). 57 compilaram com 0 erros, e 8 deles param no meio de propósito; 7 não compilam de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `a5abae7`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — Os baús do jogo

**Parte A:**

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(moedas[0]);` | **15** |
| `Console.WriteLine(moedas[2]);` | **30** |
| `Console.WriteLine(moedas.Length);` | **6** |
| `Console.WriteLine(moedas[2] + 1);` | **31** |
| `Console.WriteLine(moedas[2 + 1]);` | **8** |

2. Há 8 moedas nas posições **1 e 3**.
3. A última posição é a **5**. `moedas[6]` **não existe**.

O erro mais provável é responder 8 para `moedas[2]`: o aluno contou a partir do 1. Peça que leia os números de cima dos baús.

**Parte B:**

![Os baús depois das três mudanças: 20, 50, 30, 8, 15 e 20](img/at01_baus_depois.png)

| Linha | O que muda |
|---|---|
| `moedas[1] = 50;` | A posição 1 passa de 8 para **50** |
| `moedas[4] = moedas[4] + 3;` | A posição 4 passa de 12 para **15** |
| `moedas[0] = moedas[5];` | A posição 0 passa de 15 para **20**. A posição 5 **continua** com 20: o programa copia, não tira |

**Parte C:**

| `i` | `moedas[i]` | Mais de 10? | `bausCheios` |
|---|---|---|---|
| antes | — | — | 0 |
| 0 | 15 | Sim | 1 |
| 1 | 8 | **Não** | **1** |
| 2 | 30 | **Sim** | **2** |
| 3 | 8 | **Não** | **2** |
| 4 | 12 | **Sim** | **3** |
| 5 | 20 | **Sim** | **4** |

O laço para com `i` valendo **6**: a resposta de `6 < 6` é Não.

---

## 2. AT02 — Jogo: o vetor humano

As rodadas estão nos slides 20 a 24, uma por slide. **A resposta não está no slide**: ela fica nas anotações, porque o PDF da apresentação vai para os alunos. Todas as respostas foram conferidas executando os programas.

| Rodada | O programa | Posições que levantam | Na tela |
|---|---|---|---|
| 1 (treino) | `pontos[0]` | **0** | **30** |
| 2 | `pontos[pontos.Length - 1]` | **3** | **20** |
| 3 | `pontos[1] = 25;` e `pontos[1] + pontos[2]` | **1 e 2** | **65** |
| 4 | `pontos[1] + 2` | **1** | **12** |
| 5 | `for` de `i = 1` até `i < 4`, somando | **1, 2 e 3** | **70** |

**O que cada rodada mostra:**

- **2 — a última posição.** `pontos.Length` é 4. A última posição é 4 - 1 = 3. Quem levanta o 4 não existe: é a primeira pista da exceção da AT03.
- **3 — guardar apaga o que havia.** O 10 da posição 1 vira 25. Quem responde 50 somou o 10 antigo com o 40.
- **4 — posição não é valor.** `pontos[1] + 2` é 10 + 2. Quem levanta a posição 3 e responde 20 leu `pontos[1 + 2]` (teste real: aparece 20).
- **5 — o `for` escolhe quem entra.** Começa em 1: a posição 0 fica de fora. Quem responde 100 somou todos.

**Pergunta de desempate.** "O que acontece com `Console.WriteLine(pontos[4]);`?" Resposta: a posição 4 não existe, e o programa para no meio (teste real: `IndexOutOfRangeException`).

---

## 3. AT03 — Os gols jogo a jogo

**Passo 1.** O total é **6**. O programa não sabe quantos gols foram no jogo 3: a variável `gols` nasce dentro do laço e recebe um valor novo a cada volta. **Nenhuma variável** guarda esse número depois do laço.

**Passo 2.** Começa em **0**, enquanto `i` for menor que **`gols.Length`**. O total continua 6.

**Passo 3.** Não precisou perguntar de novo, porque os gols **estão guardados** no vetor.

**Passo 4.** Porque a pessoa conta a partir do 1, e o vetor, a partir do 0: o jogo 3 está na posição 2.

**Passo 5:**

1. O programa parou no meio. No Visual Studio, aparece a janela da exceção.
2. `System.IndexOutOfRangeException`.
3. O programa procurou a posição **4** (5 - 1). Existem as posições **0, 1, 2 e 3**.
4. O `while` pergunta de novo enquanto `numero` for menor que **1** ou maior que **`gols.Length`**. Aceite o número 4 no lugar de `gols.Length`, mas pergunte: "e se o campeonato tiver 5 jogos?".

**Solução** (`Codigo/AT03_GolsJogoAJogo_solucao`):

```csharp
int[] gols = new int[4];   // 4 lugares, todos começando com 0
int total = 0;             // acumulador

for (int i = 0; i < gols.Length; i++)
{
    Console.Write($"Gols no jogo {i + 1}: ");
    gols[i] = Convert.ToInt32(Console.ReadLine());

    total = total + gols[i];
}

Console.WriteLine($"Total de gols: {total}");

for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}

int numero = 0;   // ainda não escolheu nenhum jogo

while (numero < 1 || numero > gols.Length)
{
    Console.Write("Qual jogo você quer ver? ");
    numero = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine($"Gols no jogo {numero}: {gols[numero - 1]}");
```

Saída real, com 2, 0, 3, 1 e, na consulta, 5, 0 e 3:

```text
Gols no jogo 1: 2
Gols no jogo 2: 0
Gols no jogo 3: 3
Gols no jogo 4: 1
Total de gols: 6
Jogo 1: 2
Jogo 2: 0
Jogo 3: 3
Jogo 4: 1
Qual jogo você quer ver? 5
Qual jogo você quer ver? 0
Qual jogo você quer ver? 3
Gols no jogo 3: 3
```

![Os gols jogo a jogo no editor do Visual Studio (linhas 1 a 27)](img/vs_gols_codigo.png)

**Os dois `for` usam `i`.** Pode: cada `i` só existe dentro do seu laço (Aula 10).

---

## 4. AT04 — O ranking da rodada

**1. No papel:**

| `i` | `pontos[i]` | `> recorde`? | `recorde` | `melhorPartida` | `>= 2000`? | `partidasBoas` |
|---|---|---|---|---|---|---|
| antes | — | — | 0 | 1 | — | 0 |
| 0 | 1200 | **Sim** | **1200** | **1** | **Não** | **0** |
| 1 | 900 | **Não** | **1200** | **1** | **Não** | **0** |
| 2 | 2500 | **Sim** | **2500** | **3** | **Sim** | **1** |
| 3 | 1800 | **Não** | **2500** | **3** | **Não** | **1** |
| 4 | 2100 | **Não** | **2500** | **3** | **Sim** | **2** |

Quando `i` vale 2, `melhorPartida` recebe **3**: é `i + 1`, o número das pessoas.

Na última linha, 2100 não é recorde, mas é partida boa. As duas perguntas são independentes: por isso são dois `if`, e não `if / else if`.

**2.** Falta dizer qual foi a melhor partida: o programa só mostra a lista.

**3. Solução** (`Codigo/AT04_RankingDaRodada_solucao`):

```csharp
int[] pontos = { 1200, 900, 2500, 1800, 2100 };
int recorde = 0;          // qualquer pontuação ganha dele
int melhorPartida = 1;    // até aparecer outra, a melhor é a primeira
int partidasBoas = 0;     // contador: 2000 pontos ou mais

for (int i = 0; i < pontos.Length; i++)
{
    Console.WriteLine($"Partida {i + 1}: {pontos[i]}");

    if (pontos[i] > recorde)
    {
        recorde = pontos[i];
        melhorPartida = i + 1;
    }

    if (pontos[i] >= 2000)
    {
        partidasBoas = partidasBoas + 1;
    }
}

Console.WriteLine($"Recorde: {recorde}, na partida {melhorPartida}");
Console.WriteLine($"Partidas com 2000 pontos ou mais: {partidasBoas}");
```

![O ranking no editor do Visual Studio](img/vs_ranking_codigo.png)

**4. Testes:**

| Teste | Recorde | Na partida | Partidas boas |
|---|---|---|---|
| 1 | **2500** | **3** | **2** |
| 2 | **3000** | **1** | **1** |
| 3 | **2000** | **2** | **2** |

O **teste 3** tem dois empates de propósito: 1999 não é partida boa, e 2000 é; o 2000 aparece nas partidas 2 e 4. Com `>`, fica a **primeira**, a 2. Com `>=`, ficaria a **última**, a 4 (teste real).

**5. Para pensar.** Porque a pergunta usa `pontos.Length`, e não o número 5. O tamanho muda junto com o vetor.

![Fluxograma do ranking da rodada](img/at04_fluxograma.png)

---

## 5. AT05 — As leituras do turno

**Parte B:**

- `new double[quantidade]` e `temperaturas[i]`.
- 3. Porque o vetor já tem nome e tipo: ele foi criado antes do menu. Aqui, ele só é **trocado** por outro, do tamanho certo. Com `double[]` de novo, não compila (`CS0136`).
- 5. **Depois** da chave que fecha a recusa. Assim só a temperatura aceita é guardada.

**Parte C.** Com ALERTA: as leituras **2 e 3**.

**Parte D:**

- 6. No `if` da máxima. Ela recebe **`i + 1`**.

**Solução** (`Codigo/SA3_MonitorDeTurno_aula11`), depois do cabeçalho:

```csharp
int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double[] temperaturas = new double[0];   // as leituras do turno: ainda não há nenhuma

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leituras");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("3 - Ver leituras do turno");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        quantidade = 0;   // registro novo: ainda não foi digitada

        while (quantidade < 1 || quantidade > 8)
        {
            Console.Write("Quantas leituras, de 1 a 8? ");
            quantidade = Convert.ToInt32(Console.ReadLine());
        }

        temperaturas = new double[quantidade];

        for (int i = 0; i < temperaturas.Length; i++)
        {
            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {i + 1}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }

            temperaturas[i] = temperatura;
        }

        Console.WriteLine("Leituras registradas.");
    }
    else if (opcao == 2)
    {
        if (quantidade <= 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            double soma = 0;          // acumulador
            double maxima = 0;        // o menor valor do sensor: qualquer leitura ganha
            double minima = 150;      // o maior valor do sensor: qualquer leitura ganha
            int leituraDaMaxima = 1;  // até aparecer outra, a maior é a primeira
            int alertas = 0;          // contador

            for (int i = 0; i < temperaturas.Length; i++)
            {
                soma = soma + temperaturas[i];

                if (temperaturas[i] > maxima)
                {
                    maxima = temperaturas[i];
                    leituraDaMaxima = i + 1;
                }

                if (temperaturas[i] < minima)
                {
                    minima = temperaturas[i];
                }

                if (temperaturas[i] >= 70)
                {
                    alertas = alertas + 1;
                }
            }

            double media = soma / quantidade;

            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
            Console.WriteLine($"Máxima: {maxima:F1} °C, na leitura {leituraDaMaxima}");
            Console.WriteLine($"Mínima: {minima:F1} °C");
            Console.WriteLine($"Alertas: {alertas}");
        }
    }
    else if (opcao == 3)
    {
        if (quantidade == 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            Console.WriteLine("LEITURAS DO TURNO - Prensa P-07");

            for (int i = 0; i < temperaturas.Length; i++)
            {
                if (temperaturas[i] >= 70)
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C - ALERTA");
                }
                else
                {
                    Console.WriteLine($"Leitura {i + 1}: {temperaturas[i]:F1} °C");
                }
            }
        }
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2, 3 ou 0.");
    }
}
```

O `quantidade <= 0` da opção 2 veio da Aula 10 e continua valendo. Na opção 3, `quantidade == 0` basta, porque a recusa não deixa passar número negativo. Aceite as duas formas nos dois lugares.

Fluxograma da opção 2, para mostrar no projetor se for útil (o aluno não precisa entregar):

![Fluxograma da opção 2, ver resumo do turno](img/at05_fluxograma.png)

**Parte E — os quatro testes**, na mesma execução:

| Teste | Opção 3, resultado real | Opção 2, resultado real |
|---|---|---|
| 1 | `Nenhuma leitura registrada.` | `Nenhuma leitura registrada.` |
| 2 | 68,0 · 72,5 - ALERTA · 91,0 - ALERTA · 64,5 | Leituras 4 · Média 74,0 · Máxima 91,0, na leitura 3 · Mínima 64,5 · Alertas 2 |
| 3 | 69,0 · 70,0 - ALERTA | Leituras 2 · Média 69,5 · Máxima 70,0, na leitura 2 · Mínima 69,0 · Alertas 1 |
| 4 | 50,0 | Leituras 1 · Média 50,0 · Máxima 50,0, na leitura 1 · Mínima 50,0 · Alertas 0 |

O **teste 3** mostra três erros de uma vez: a quantidade sem recusa, a recusa com `if` e o alerta com `>` no lugar de `>=`. O **teste 4** tem menos leituras que o 3: se sobrar uma leitura antiga na lista, o vetor não foi criado de novo.

**A pergunta da E6: "dois turnos com a mesma média podem ser diferentes?"** Podem. Um turno com 74, 74, 74 e 74 e o turno do teste 2 têm a mesma média, 74,0. No primeiro, todas as leituras são alerta; no segundo, só duas, mas uma chegou a 91. A lista mostra o que a média esconde.

**O commit.** Roteiro executado de verdade:

- o `git status` mostra `modified: SA3_MonitorDeTurno/Program.cs`;
- o commit responde `1 file changed, 67 insertions(+), 24 deletions(-)`. Os números mudam com o código do aluno. As linhas que saíram são as contas que mudaram de lugar;
- o `git log --oneline` mostra 3 commits, ou 4 para quem gravou o ajuste da Etapa 1 separado, e o `git status`, `working tree clean`.

---

## 6. AT06 — O artilheiro do time

Solução (`Codigo/AT06_ArtilheiroDoTime_solucao`):

```csharp
string[] jogadores = { "Ana", "Bia", "Caio", "Davi" };
int[] gols = { 3, 7, 5, 7 };
int maisGols = 0;
int posicao = 0;   // a posição do artilheiro no vetor

for (int i = 0; i < gols.Length; i++)
{
    Console.WriteLine($"{jogadores[i]}: {gols[i]}");

    if (gols[i] > maisGols)
    {
        maisGols = gols[i];
        posicao = i;
    }
}

Console.WriteLine($"Artilharia: {jogadores[posicao]}, com {maisGols} gols");
```

Saída real:

```text
Ana: 3
Bia: 7
Caio: 5
Davi: 7
Artilharia: Bia, com 7 gols
```

**Perguntas:**

- Porque o número vai ser usado **dentro dos colchetes**, no vetor `jogadores`, e não mostrado para uma pessoa. Com `i + 1`, sairia o nome do jogador seguinte.
- A Bia aparece primeiro na lista, e o 7 do Davi não é **maior** que 7. Com `>=`, aparece o Davi (teste real).

---

## 7. Verificação do Material Teórico (seção 16)

1. `cestas[0]` vale **4**; `cestas[3]` vale **7**.
2. `cestas.Length` vale **4**; a última posição é a **3**.
3. `cestas[2] = 5;`
4. `cestas[1] + 1` dá **10**; `cestas[1 + 1]` dá **2**.
5. O programa para com `IndexOutOfRangeException`: a posição 4 não existe.
6. `for (int i = 0; i < cestas.Length; i++)`
7. **6** lugares, todos com **0**.
8. Porque a primeira posição é a 0, e as pessoas contam a partir do 1.
9. **3** dias (teste real): o dia com exatamente 8000 fica de fora.
10. Aparece a **volta 2**, com 90,0 s. **Duas** voltas aparecem com META, a 2 e a 3 (teste real). A 3 empata com a 2, e `<` não troca no empate.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

**O que não compila:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `gols = Convert.ToInt32(...)`, sem `[i]` | `CS0029: Não é possível converter implicitamente tipo "int" em "int[]"` | "Em qual lugar da fileira você quer guardar?" |
| `gols.Length()` | `CS1955: O membro não invocável "Array.Length" não pode ser usado como um método` | "O tamanho tem parênteses?" |
| `gols.length` | `CS1061: 'int[]' não contém uma definição para "length"` | "Como está escrito no exemplo? Olhe a primeira letra." |
| `int gols[4];` | `CS0650: Declarador de matriz incorreto` e `CS0270` | "Onde ficam os colchetes no exemplo?" |
| `int[] gols;` e usa em seguida | `CS0165: Uso de variável local não atribuída "gols"` | "O nome existe. E os lugares, foram criados?" |
| `double[] temperaturas = new double[quantidade];` dentro da opção 1 | `CS0136: Um local ou um parâmetro denominado "temperaturas" não pode ser declarado neste escopo` | "O vetor já tem nome?" |
| `double[] temperaturas;` antes do menu, sem criar | `CS0165`, na linha do `for` | "Com quantos lugares ele começa?" |

**No vetor dos gols:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `i <= gols.Length` | Pede o "jogo 5" e para com `IndexOutOfRangeException` quando o número é digitado | "Quantos lugares há? Qual é a última posição?" |
| `int i = 1` | Pergunta a partir do jogo 2. Na lista, o jogo 1 aparece com 0 | "Quem ficou de fora?" |
| `new int[3]` e o laço até 4 | Para com `IndexOutOfRangeException` na quarta leitura | "O tamanho do vetor e o do laço são iguais?" |
| `Console.WriteLine(gols);` | `System.Int32[]` | "Você quer a fileira inteira ou um lugar?" |
| `{i}` na mensagem | "Jogo 0" até "Jogo 3" | "Alguém joga o jogo zero?" |
| `gols[numero]`, sem tirar 1 | O jogo 2 mostra os gols do jogo 3; o jogo 4 para com a exceção | "O jogo 2 está em qual posição?" |
| Consulta sem recusa | Com 5 ou com 0, `IndexOutOfRangeException` | "Quais números a pessoa pode digitar?" |

**No Monitor de Turno:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Esqueceu `temperaturas = new double[quantidade];` | Não pergunta nenhuma temperatura e diz "Leituras registradas.". Resumo: Leituras 4, Média 0,0, Mínima 150,0 | "Quantos lugares tem o vetor vazio?" |
| Esqueceu `quantidade = 0;` no começo da opção 1 | No segundo registro, não pergunta quantas são: vai direto às temperaturas, com a quantidade antiga | "Quanto vale `quantidade` quando chega na pergunta do `while`?" |
| Criou o vetor sem recusar a quantidade | Com -3, para com `OverflowException` | "Existe vetor com -3 lugares?" |
| A recusa pergunta direto em `temperaturas[i]` | Não pergunta nenhuma temperatura: todas ficam 0,0 | "Que valor há no lugar antes de alguém digitar? Ele é impossível?" |
| `new double[quantidade]` **dentro** do `for` | Só a última leitura fica: 0,0; 0,0; 0,0; 64,5 | "Quantas vezes a fileira é criada?" |
| `temperaturas[i] > 70` | No teste 3, nenhum ALERTA e Alertas 0 | "Com 70 exatos, a P-07 já entrou em ATENÇÃO?" |
| O contador fora do `if` | Alertas 4, no teste 2 | "Em quais leituras esta linha acontece?" |
| `leituraDaMaxima = i;` | "na leitura 2", no teste 2, quando é a 3 | "Quem vai ler este número?" |
| `soma` criada antes do menu e não zerada | A opção 2, escolhida duas vezes, mostra Média 74,0 e depois 148,0 | "Escolha a opção 2 de novo. De onde veio este número?" |
| Sem o aviso na opção 3 | Só o título, sem nenhuma linha | "O que o operador entende quando vê isto?" |

**Três jeitos diferentes que dão certo (testes reais):**

- guardar em `temperaturas[i]` dentro do `while` da recusa: o valor errado é apagado pelo seguinte;
- perguntar direto em `temperaturas[i]`, com `temperaturas[i] = -1;` antes da recusa;
- `temperaturas.Max()` e `temperaturas.Average()`: dão a máxima e a média certas. Não foram ensinados: peça que o aluno explique a mesma conta com o `for` (Critérios, seção 2).

**Se o Visual Studio sugerir trocar as chaves por colchetes**, como `int[] camisas = [10, 7, 9, 23, 5];`, é só outro jeito de escrever, mais novo. O aluno pode ignorar.
