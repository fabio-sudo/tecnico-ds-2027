# Gabarito — Aula 12 (LOG-A012) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 23/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a012.py testar`).
>
> - Foram testados 55 programas (exemplos, pontos de partida, AT01, AT02, passos da AT03, partes da AT05, soluções e versões com erro). 48 compilaram com 0 erros, e 8 deles param no meio de propósito; 7 não compilam de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `88cb85a`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — O mapa do jogo

**Parte A:**

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(mapa[0, 2]);` | **8** |
| `Console.WriteLine(mapa[2, 0]);` | **7** |
| `Console.WriteLine(mapa[1, 3]);` | **4** |
| `Console.WriteLine(mapa[1, 1] + 1);` | **10** |
| `Console.WriteLine(mapa[1, 1 + 1]);` | **6** |

2. O 12 está em `mapa[2, 2]`.
3. O último quadrado é `mapa[2, 3]`, que vale 0. `mapa[3, 0]` **não existe**: as linhas vão de 0 a 2.

O erro mais provável é responder 7 na primeira linha e 8 na segunda: o aluno leu a coluna antes da linha. As duas primeiras perguntas usam os mesmos números, 0 e 2, para mostrar isso.

**Parte B:**

![O mapa depois das três mudanças](img/at01_mapa_depois.png)

| Linha do programa | O que muda |
|---|---|
| `mapa[0, 1] = 10;` | O 0 da linha 0, coluna 1 vira **10** |
| `mapa[2, 2] = mapa[2, 2] + 1;` | O 12 vira **13** |
| `mapa[1, 0] = mapa[0, 3];` | O 1 vira **2**. O quadrado `mapa[0, 3]` **continua** com 2: o programa copia, não tira |

**Parte C:**

| Linha | Os quatro valores | Total |
|---|---|---|
| 0 | 5 + 0 + 8 + 2 | **15** |
| 1 | **1 + 9 + 6 + 4** | **20** |
| 2 | **7 + 3 + 12 + 0** | **22** |

2. A soma acontece **12** vezes. A mensagem aparece **3** vezes.

---

## 2. AT02 — Jogo: batalha naval

**Treino, com o mapa do slide 21:**

![O mapa de treino, com os três tiros que existem](img/at02_mapa_de_treino.png)

| Tiro | O que o mapa responde |
|---|---|
| `mapa[1, 3]` | **1**: navio |
| `mapa[3, 1]` | **0**: água. São os mesmos números do primeiro tiro, na outra ordem |
| `mapa[4, 2]` | **Não existe**: as linhas vão de 0 a 3. Perde a vez (teste real: `IndexOutOfRangeException`) |
| `mapa[3, 4]` | **1**: navio, na última linha e na última coluna |

**Depois do jogo.** As respostas dependem do mapa de cada dupla. No mapa de treino, a linha 0 tem 1 navio, e a coluna 0, também 1. Para contar os navios da linha 0, a linha fica parada, e muda a **coluna**.

No mapa de treino, por linha são 1, 1, 2 e 2 navios; por coluna, 1, 1, 1, 1 e 2. As duas somas dão 6 (teste real).

---

## 3. AT03 — A tabela do campeonato

**Passo 1.** São **3** vetores e **3** laços. Com 10 turmas, seriam **10 vetores e 10 laços**.

**Passo 2:**

1. `nomes` é um vetor de **textos** (`string`). `gols` é uma **matriz**.
3. Aparecem **12** linhas. O nome muda **depois das 4 rodadas** da turma: o laço de dentro precisa terminar.

**Passo 3.** O `,5` reserva **5 espaços** para o número e encosta à direita. Assim, as colunas ficam alinhadas.

**Passo 4:**

- 4\. 1A tem **6**, 1B tem **4** e 1C tem **7**.
- 5\. Para voltar a **0** a cada turma. Se nascer antes dos dois laços, o total de uma turma soma com o da outra: 6, 10 e 17 (teste real).

**Passo 5:**

- 2\. Aparecem **3** valores: 2, 1 e 0. `time` vale **0**, e `rodada` vale **3**.
- 3\. O programa procurou `gols[3, 0]`. A **linha 3** não existe.
- 5\. No vetor, mais um nome: `"1D"`. Na matriz, uma vírgula depois da última linha e a linha nova: `{ 3, 3, 0, 1 }`. A variável **`times`** passa de 3 para 4. Nos laços: **nada**.
- 6\. O total da 1D é **7** (teste real).

**Solução** (`Codigo/AT03_TabelaDoCampeonato_solucao`):

```csharp
string[] nomes = { "1A", "1B", "1C" };
int[,] gols =
{
    { 2, 0, 3, 1 },
    { 1, 1, 0, 2 },
    { 0, 4, 1, 2 }
};
int times = 3;
int rodadas = 4;

Console.WriteLine("     R1   R2   R3   R4   Total");

for (int time = 0; time < times; time++)
{
    int total = 0;   // acumulador: começa de novo a cada time

    Console.Write(nomes[time]);

    for (int rodada = 0; rodada < rodadas; rodada++)
    {
        Console.Write($"{gols[time, rodada],5}");
        total = total + gols[time, rodada];
    }

    Console.WriteLine($"{total,8}");
}
```

Saída real:

```text
     R1   R2   R3   R4   Total
1A    2    0    3    1       6
1B    1    1    0    2       4
1C    0    4    1    2       7
```

![A tabela do campeonato no editor do Visual Studio (linhas 1 a 27)](img/vs_campeonato_codigo.png)

---

## 4. AT04 — O placar das fases

**1. No papel:**

| | Fase 1 | Fase 2 | Fase 3 | Total do jogador |
|---|---|---|---|---|
| Bia | 300 | 450 | 200 | **950** |
| Leo | 250 | 500 | 400 | **1150** |
| **Soma da fase** | **550** | **950** | **600** | **2100** |

- Fica parado o número da **fase** (a coluna). O do jogador muda.
- **Sim.** 950 + 1150 = 2100 e 550 + 950 + 600 = 2100.

**2.** Na linha `int[,] pontos = new int[jogadores, fases];`. Todos os lugares começam com **0**.

**3. Solução** (`Codigo/AT04_PlacarDasFases_solucao`), no fim do programa:

```csharp
int totalGeral = 0;

Console.Write("Soma");

for (int fase = 0; fase < fases; fase++)
{
    int totalDaFase = 0;   // acumulador: começa de novo a cada fase

    for (int jogador = 0; jogador < jogadores; jogador++)
    {
        totalDaFase = totalDaFase + pontos[jogador, fase];
    }

    Console.Write($"{totalDaFase,6}");
    totalGeral = totalGeral + totalDaFase;
}

Console.WriteLine($"{totalGeral,8}");
```

- 2\. O laço de fora é o da **fase**.
- 4\. `pontos[jogador, fase]`: primeiro a linha, depois a coluna, mesmo com os laços trocados.

**4. Testes** (resultados reais):

| Teste | Total de Bia | Total de Leo | Soma por fase | Total geral |
|---|---|---|---|---|
| 1 | 950 | 1150 | **550, 950 e 600** | **2100** |
| 2 | 300 | 0 | **100, 100 e 100** | **300** |

**5. Para pensar.** Mudou a **ordem dos laços**: o que estava por dentro passou para fora. O que está entre os colchetes não muda.

---

## 5. AT05 — A tabela das prensas

**Parte B.** `int[,]` vira **`double[,]`**; `dias` e `dia` viram **`horas` e `hora`**.

**Parte C:**

- 1\. Porque as temperaturas têm casa decimal. Além disso, a divisão de dois `int` joga fora as casas.
- 3\. Por **`horas`**: cada prensa tem 4 leituras. Com `maquinas`, a média da P-07 sairia 98,7, maior que a maior leitura (teste real).
- 5\. A soma é **296**, e a média, **74**.

**Parte D:**

- 1\. **1** alerta na hora 1: só a P-09, com 70,0.
- 2\. O laço de fora é o da **hora**.
- 4\. Dentro do laço de **fora**, o da hora.
- 7\. **Sim**: 0 + 2 + 3 = 5 e 1 + 2 + 2 + 0 = 5.

**Solução** (`Codigo/SA3_MonitorDeTurno_etapa2`). Antes do menu, depois do vetor `temperaturas`:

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

No menu, `Console.WriteLine("4 - Ver tabela das prensas");`. No último `else`, `Opção inválida. Escolha 1, 2, 3, 4 ou 0.`. A opção nova, antes do `else if (opcao == 0)`:

```csharp
    else if (opcao == 4)
    {
        Console.WriteLine("TABELA DO TURNO - temperatura em °C");
        Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas");

        for (int maquina = 0; maquina < maquinas; maquina++)
        {
            double soma = 0;   // acumulador: começa de novo a cada prensa
            int alertas = 0;   // contador: começa de novo a cada prensa

            Console.Write($"{prensas[maquina]}   ");

            for (int hora = 0; hora < horas; hora++)
            {
                Console.Write($"{tabela[maquina, hora],8:F1}");
                soma = soma + tabela[maquina, hora];

                if (tabela[maquina, hora] >= 70)
                {
                    alertas = alertas + 1;
                }
            }

            double media = soma / horas;
            Console.WriteLine($"{media,8:F1}{alertas,9}");
        }

        int totalDeAlertas = 0;

        Console.Write("Alertas");

        for (int hora = 0; hora < horas; hora++)
        {
            int alertasDaHora = 0;   // contador: começa de novo a cada hora

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                if (tabela[maquina, hora] >= 70)
                {
                    alertasDaHora = alertasDaHora + 1;
                }
            }

            Console.Write($"{alertasDaHora,8}");
            totalDeAlertas = totalDeAlertas + alertasDaHora;
        }

        Console.WriteLine($"   Total: {totalDeAlertas}");
    }
```

O resto do programa é o da Aula 11, sem mudança.

#### Fluxogramas das Partes C e D, para mostrar no projetor se for útil

![Fluxograma da Parte C: a soma e os alertas de cada prensa](img/at05_media_por_prensa.png)

![Fluxograma da Parte D: os alertas de cada hora, com os laços trocados](img/at05_alertas_por_hora.png)

**Parte E — os quatro testes** (resultados reais):

| Teste | O que aparece |
|---|---|
| 1 | Médias 63,6, 74,0 e 72,0 · Alertas 0, 2 e 3 · Por hora 1, 2, 2 e 0 · Total 5 |
| 2 | Opção 2: Leituras 4 · Média 74,0 · Máxima 91,0, na leitura 3 · Mínima 64,5 · Alertas 2. Com 7: `Opção inválida. Escolha 1, 2, 3, 4 ou 0.` |
| 3 | A mesma tabela, duas vezes |
| 4 | Médias 70,0, 65,0 e 69,5 · Alertas 4, 2 e 0 · Por hora 1, 1, 2 e 2 · Total 6 |

- O **teste 3** mostra o contador que nasce fora do laço: na segunda vez, os números crescem.
- O **teste 4** tem três armadilhas: a P-03 tem **70 exatos** (é alerta); a P-09 tem **69,5**, bem perto, sem nenhum alerta; e as prensas com mais alertas mudaram de lugar.
- A média da P-03 no teste 1 é 63,625. Na tela aparece **63,6**.

**A pergunta da E6: "o problema é da prensa ou da hora?"** A tabela mostra as duas coisas. A P-09 tem mais alertas (3) e chegou a 70 °C ou mais em três das quatro horas: é um problema da **prensa**. As horas 2 e 3 têm 2 alertas cada, nas mesmas duas prensas. A P-03 não passou de 66 °C em nenhuma hora. Com só quatro horas de dados, a conclusão é "verificar a P-09 primeiro", e não "a P-09 está com defeito".

**O commit.** Roteiro executado de verdade:

- o `git status` mostra `modified: SA3_MonitorDeTurno/Program.cs`;
- o commit responde `1 file changed, 63 insertions(+), 2 deletions(-)`. As duas linhas que saíram são o comentário do começo e a mensagem de opção inválida. Os números mudam com o código do aluno;
- o `git log --oneline` mostra 4 commits, ou mais para quem gravou ajustes separados, e o `git status`, `working tree clean`.

---

## 6. AT06 — A batalha naval no computador

Solução (`Codigo/AT06_BatalhaNaval_solucao`):

```csharp
int[,] mapa =
{
    { 0, 1, 0, 0, 0 },
    { 0, 0, 0, 1, 0 },
    { 1, 0, 0, 0, 1 },
    { 0, 0, 1, 0, 1 }
};
int acertos = 0;

for (int tiro = 1; tiro <= 5; tiro++)
{
    int linha = -1;    // ainda não escolheu
    int coluna = -1;   // ainda não escolheu

    while (linha < 0 || linha > 3)
    {
        Console.Write($"Tiro {tiro}, linha de 0 a 3: ");
        linha = Convert.ToInt32(Console.ReadLine());
    }

    while (coluna < 0 || coluna > 4)
    {
        Console.Write($"Tiro {tiro}, coluna de 0 a 4: ");
        coluna = Convert.ToInt32(Console.ReadLine());
    }

    if (mapa[linha, coluna] == 1)
    {
        Console.WriteLine("Acertou!");
        acertos = acertos + 1;
        mapa[linha, coluna] = 0;   // o navio afundou
    }
    else
    {
        Console.WriteLine("Água.");
    }
}

Console.WriteLine($"Acertos: {acertos} em 5 tiros");
```

Saída real do teste do enunciado, a partir do terceiro tiro:

```text
Tiro 3, linha de 0 a 3: 4
Tiro 3, linha de 0 a 3: -1
Tiro 3, linha de 0 a 3: 2
Tiro 3, coluna de 0 a 4: 5
Tiro 3, coluna de 0 a 4: 4
Acertou!
Tiro 4, linha de 0 a 3: 1
Tiro 4, coluna de 0 a 4: 3
Água.
Tiro 5, linha de 0 a 3: 0
Tiro 5, coluna de 0 a 4: 1
Acertou!
Acertos: 3 em 5 tiros
```

**Perguntas:**

- Porque, no primeiro acerto, o programa colocou **0** naquele lugar: o navio já afundou.
- Porque ele não precisa passar por todos os lugares: a pessoa diz **qual** lugar quer olhar. O laço serve para repetir o tiro, e não para percorrer o mapa.

---

## 7. Verificação do Material Teórico (seção 16)

1. `notas[0, 2]` vale **30**; `notas[1, 0]` vale **40**.
2. **2** linhas e **3** colunas: **6** lugares.
3. `notas[1, 1] = 55;`
4. `notas[0, 1] + 1` dá **21**; `notas[0, 1 + 1]` dá **30**.
5. O programa para com `IndexOutOfRangeException`: a linha 2 não existe.
6. `for (int linha = 0; linha < 2; linha++)` e, dentro, `for (int coluna = 0; coluna < 3; coluna++)`.
7. **20** lugares, todos com **0**.
8. **12** vezes no de dentro. **3** vezes no de fora.
9. Para começar de novo, em 0, a cada linha.
10. O da **coluna**.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

**O que não compila:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `gols[time][rodada]` | `CS0022: Número incorreto de índices dentro de []` | "Quantos colchetes há no exemplo?" |
| `gols[rodada]`, com um número só | `CS0022`, na linha da soma | "Na tabela, basta dizer a coluna?" |
| `int[] gols`, sem a vírgula | `CS0623`, em cada linha da tabela, e `CS0022` nas linhas que usam `gols` | "Uma fileira ou uma tabela? O que avisa que são dois números?" |
| Uma linha da tabela com 3 valores, e as outras com 4 | `CS0847: Inicializador de matriz de comprimento "4" é esperado` | "Todas as linhas têm a mesma quantidade?" |
| `61,0` no código, com vírgula, numa linha só | `CS0847`, pedindo comprimento "8", nas **outras** linhas | "Quantos valores o computador contou nesta linha?" |
| Os dois laços com o mesmo nome | `CS0136: Um local ou um parâmetro denominado "linha" não pode ser declarado neste escopo` | "Quem é a linha e quem é a coluna?" |
| `int total = 0;` dentro do laço de dentro | `CS0103: O nome "total" não existe no contexto atual`, na linha que mostra | "Entre quais chaves o total existe?" |

**Na tabela:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `gols[rodada, time]` | 2, 1, 0, e para com `IndexOutOfRangeException` | "Troque os nomes pelos números. Essa linha existe?" |
| A mesma troca, numa tabela 3 × 3 | **Não para**: mostra os valores no lugar errado | "Qual é o segundo número da primeira linha no código? E na tela?" |
| `rodada <= rodadas` | A primeira linha inteira, e para | "Qual é a última coluna?" |
| `rodada < gols.Length` | A primeira linha inteira, e para. `gols.Length` é 12: o total de lugares | "`Length` conta o quê, numa tabela?" |
| Faltou uma linha na tabela, e `times` continuou 3 | Duas turmas certas; na terceira, só o nome, e para | "Quantas linhas há na tabela? E em `times`?" |
| `linha++` no laço de dentro | 4, 6, 1, e para | "Qual variável precisa andar neste laço?" |
| `Console.WriteLine` no laço de dentro | Um valor embaixo do outro | "O que faz o `Line` no nome?" |
| Faltou o `Console.WriteLine();` | Tudo numa linha só | "Em que momento a tela precisa descer?" |
| `int total = 0;` antes dos dois laços | 6, 10 e 17 | "De onde veio o 10 da 1B?" |

**No Monitor de Turno:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `soma / maquinas` | Médias 84,8, 98,7 e 96,0, maiores que qualquer leitura da prensa | "A P-07 passou de 91 em alguma hora?" |
| `soma` e `alertas` antes do laço de fora | Médias 63,6, 137,6 e 209,6; alertas 0, 2 e 5 | "O que havia na soma quando a P-07 começou?" |
| `> 70` no lugar de `>=` | A P-09 fica com 2 alertas. O total da linha de baixo continua 5: não confere | "Some a coluna Alertas. Deu 5?" |
| `alertasDaHora` antes do laço de fora | 1, 3, 5, 5 e total 14 | "Quantas prensas há? Pode haver 5 alertas numa hora?" |
| Parte D sem trocar os laços | Só três números: 0, 2 e 3, os mesmos da coluna Alertas | "Quantas horas há? Quantos números apareceram?" |
| `int soma` no exemplo dos passos, com 4501 no lugar de 4500 | 7000,00, quando a média é 7000,25 | "O que acontece quando um inteiro é dividido por outro?" |

**Três jeitos diferentes que dão certo (testes reais):**

- criar a matriz **dentro** da opção 4: a tabela sai igual. O programa refaz a tabela a cada vez que a opção é escolhida;
- `gols.GetLength(0)` para as linhas e `gols.GetLength(1)` para as colunas, no lugar das variáveis;
- somar as colunas num vetor (`totais[fase]`), no mesmo par de laços das linhas, e mostrar depois com um laço só.

**Se o Visual Studio sugerir trocar as chaves por colchetes**, o aluno pode ignorar. Na matriz, use as chaves.
