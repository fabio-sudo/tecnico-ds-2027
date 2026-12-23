# Aula 12 — Material teórico: uma tabela com linhas e colunas

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As telas do console são as saídas reais.

## 1. Retomada

Na Aula 11, você guardou as leituras da prensa P-07 num **vetor**: uma fileira de lugares, com um nome só. A aula terminou com uma pergunta: **"e se forem três prensas, com quatro leituras cada uma?"**.

Isso já não é uma fileira. É uma **tabela**.

Hoje você vai aprender:

- a guardar uma tabela inteira com **um nome só**: a **matriz**;
- a achar cada valor com **dois números**: primeiro a linha, depois a coluna;
- a percorrer a tabela com **um laço dentro do outro**;
- a calcular o total de cada linha e o total de cada coluna.

No fim, o Monitor de Turno mostra a tabela das prensas, hora por hora, e você entrega a **Etapa 2** da SA3.

## 2. Um vetor para cada jogadora?

Três jogadoras de basquete (fictícias) disputaram quatro jogos. Com o que você já sabe, daria para criar um vetor para cada uma (projeto `Codigo_Fonte/Exemplo_CestasComVetores`):

```csharp
int[] ana = { 4, 9, 2, 7 };
int[] bia = { 6, 3, 8, 5 };
int[] lia = { 1, 10, 0, 12 };

for (int jogo = 0; jogo < 4; jogo++)
{
    Console.Write($"{ana[jogo],4}");
}

Console.WriteLine();
```

Falta repetir o mesmo laço para a Bia e, depois, para a Lia. São 3 vetores e 3 laços quase iguais. Com 10 jogadoras, seriam 10 de cada.

O laço não consegue passar de uma jogadora para a outra, porque cada vetor tem um **nome** diferente. É o mesmo problema das cinco camisas da Aula 11, agora um andar acima.

## 3. A matriz: uma tabela com linhas e colunas

A **matriz** é uma tabela com **um nome só**. Cada lugar é encontrado por dois números: a **linha** e a **coluna**.

<img src="img/matriz_cestas.png" alt="A matriz cestas: linhas 0 a 2, uma para cada jogadora; colunas 0 a 3, uma para cada jogo" width="430">

| Palavra | O que é | No desenho |
|---|---|---|
| Nome | Como o programa chama a tabela inteira | `cestas` |
| Linha | Vai de um lado ao outro. Aqui, uma para cada jogadora | 0, 1 e 2 |
| Coluna | Vai de cima para baixo. Aqui, uma para cada jogo | 0, 1, 2 e 3 |
| Valor | O que está guardado no cruzamento | `cestas[1, 2]` guarda 8 |

**As duas contagens começam em 0.** Com 3 linhas, a última é a 2. Com 4 colunas, a última é a 3.

Você decide o que é linha e o que é coluna. Escreva a decisão num comentário e não mude mais:

```csharp
// linha: jogadora (3); coluna: jogo (4)
```

> **Sobre a palavra "matriz".** Na Aula 11, avisamos que as páginas da Microsoft chamam também o vetor de "matriz". Aqui, **vetor** é uma fileira e **matriz** é uma tabela. Nas páginas da Microsoft, a nossa matriz aparece como "matriz multidimensional".

## 4. Primeiro a linha, depois a coluna

Dentro dos colchetes vão os dois números, separados por vírgula: **`nome[linha, coluna]`**. Leia `cestas[1, 2]` assim: "cestas, linha 1, coluna 2".

| No programa | O que acontece |
|---|---|
| `Console.WriteLine(cestas[1, 2]);` | Mostra o valor da linha 1, coluna 2: **8** |
| `Console.WriteLine(cestas[2, 1]);` | Linha 2, coluna 1: **10**. A ordem muda o lugar |
| `cestas[0, 3] = 9;` | Guarda 9 na linha 0, coluna 3. O 7 é apagado |
| `cestas[1, 0] + 1` | Pega o valor, que é 6, e soma 1: **7** |
| `cestas[1, 0 + 1]` | Faz a conta **dentro** dos colchetes e vai para a coluna 1: **3** |

A regra da Aula 11 continua: o que está **dentro** dos colchetes mexe no **lugar**; o que está **fora** mexe no **valor**.

## 5. Dois jeitos de criar uma matriz

**Quando você já sabe os valores**, escreva uma linha de cada vez, cada uma entre chaves:

```csharp
int[,] cestas =
{
    { 4, 9, 2, 7 },
    { 6, 3, 8, 5 },
    { 1, 10, 0, 12 }
};
```

- A vírgula dentro de `int[,]` avisa que são **dois** números: linha e coluna.
- Entre uma linha e outra há uma **vírgula**. Depois da última, não.
- Todas as linhas precisam ter a mesma quantidade de valores.

**Quando os valores ainda vão chegar**, diga só o tamanho: primeiro as linhas, depois as colunas.

```csharp
int[,] pontos = new int[2, 3];
```

<img src="img/matriz_vazia.png" alt="A matriz pontos recém-criada: duas linhas e três colunas, tudo com zero" width="270">

São 2 × 3 = **6 lugares**, todos com 0.

> **Números com casas decimais.** No **código**, a casa decimal é um **ponto**: `66.5`. Com vírgula, o C\# entende que são dois valores. No **teclado**, com o programa rodando, continue digitando com **vírgula**: `66,5`.

## 6. Percorrer a tabela: um laço dentro do outro

Para passar por uma **linha**, basta um laço: a linha fica parada e a coluna muda.

<img src="img/matriz_linha.png" alt="A linha 1 inteira pintada: a coluna muda de 0 a 3" width="340">

Para passar pela **tabela inteira**, esse laço precisa se repetir em cada linha. Por isso ele fica **dentro de outro laço**.

### Exemplo resolvido — As cestas, com matriz (projeto `Codigo_Fonte/Exemplo_CestasComMatriz`)

```csharp
for (int linha = 0; linha < 3; linha++)
{
    for (int coluna = 0; coluna < 4; coluna++)
    {
        Console.Write($"{cestas[linha, coluna],4}");
    }

    Console.WriteLine();
}
```

#### Execução real

```text
   4   9   2   7
   6   3   8   5
   1  10   0  12
```

- O laço **de fora** escolhe a linha. Ele dá 3 voltas.
- O laço **de dentro** passa pelas 4 colunas. Ele dá a volta **completa** para cada volta do laço de fora.
- No total, o `Console.Write` acontece 3 × 4 = **12 vezes**, e o `Console.WriteLine`, **3 vezes**.

É como o ponteiro dos minutos e o das horas: o dos minutos dá uma volta inteira, e só então o das horas passa para a próxima.

#### As primeiras voltas

| `linha` | `coluna` | `cestas[linha, coluna]` | O que acontece |
|---|---|---|---|
| 0 | 0 | 4 | Mostra 4 |
| 0 | 1 | 9 | Mostra 9 |
| 0 | 2 | 2 | Mostra 2 |
| 0 | 3 | 7 | Mostra 7 |
| 0 | 4 | — | A coluna acabou: muda de linha na tela |
| 1 | **0** | 6 | A linha mudou, e a coluna **voltou para o 0** |

![O fluxograma: o laço da linha por fora e o laço da coluna por dentro](img/exemplo_percorrer_matriz_diagrama.png)

Os dois laços precisam de **nomes diferentes**. Dê nomes que ajudem a leitura: `linha` e `coluna`, ou `jogadora` e `jogo`.

## 7. Mostrar em forma de tabela

| No programa | O que faz |
|---|---|
| `Console.Write(...)` | Escreve e **continua na mesma linha**. Você já usa nas perguntas |
| `Console.WriteLine()` | Vazio, só **muda de linha**. Fica **depois** do laço de dentro |
| `{cestas[linha, coluna],4}` | O `,4` reserva **4 espaços** e encosta o número à direita. É isso que alinha as colunas |
| `{temperatura,8:F1}` | As duas coisas juntas: 8 espaços e uma casa decimal |

Sem o `,4`, os números ficam grudados, e o 10 empurra os outros.

## 8. O total de cada linha

Quantas cestas fez cada jogadora? É o **acumulador** da Aula 10, com um cuidado: ele precisa **começar de novo a cada jogadora**.

### Exemplo resolvido — As cestas com os totais (projeto `Codigo_Fonte/Exemplo_CestasComTotais`)

```csharp
for (int jogadora = 0; jogadora < jogadoras; jogadora++)
{
    int total = 0;   // começa de novo a cada jogadora

    for (int jogo = 0; jogo < jogos; jogo++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"{nomes[jogadora]}: {total} cestas");
}
```

```text
Ana: 22 cestas
Bia: 22 cestas
Lia: 23 cestas
```

#### Cada linha tem o seu lugar

| Onde | O que fica ali | Quantas vezes acontece |
|---|---|---|
| Dentro do laço de fora, **antes** do de dentro | `int total = 0;` | 3: uma por jogadora |
| Dentro do laço **de dentro** | A soma | 12: uma por valor |
| Dentro do laço de fora, **depois** do de dentro | Mostrar o total | 3: uma por jogadora |

`nomes` é um **vetor** com os nomes, na mesma ordem das linhas. A posição 1 do vetor e a linha 1 da matriz são da mesma pessoa. `jogadoras` vale 3, e `jogos` vale 4: são variáveis com o tamanho da tabela, para o número não ficar espalhado pelo programa.

## 9. O total de cada coluna: os laços trocam de lugar

Quantas cestas o time fez em cada jogo? Agora a **coluna** fica parada, e a linha muda:

<img src="img/matriz_coluna.png" alt="A coluna 2 inteira pintada: a linha muda de 0 a 2" width="340">

Por isso o jogo passa para o laço **de fora**:

```csharp
for (int jogo = 0; jogo < jogos; jogo++)
{
    int total = 0;   // começa de novo a cada jogo

    for (int jogadora = 0; jogadora < jogadoras; jogadora++)
    {
        total = total + cestas[jogadora, jogo];
    }

    Console.WriteLine($"Jogo {jogo + 1}: {total} cestas");
}
```

```text
Jogo 1: 11 cestas
Jogo 2: 22 cestas
Jogo 3: 10 cestas
Jogo 4: 24 cestas
```

**O que mudou?** Só a ordem dos laços. Dentro dos colchetes continua `[jogadora, jogo]`: **primeiro a linha, depois a coluna, sempre**.

> **Regra para lembrar:** o que você quer **um por um** na resposta fica no laço de **fora**. "Um total por jogadora": jogadora fora. "Um total por jogo": jogo fora.

**Uma conferência grátis:** a soma das linhas é 22 + 22 + 23 = **67**. A soma das colunas é 11 + 22 + 10 + 24 = **67**. As duas passam pelos mesmos valores. Se não baterem, há um erro.

## 10. Média, contagem e total: os passos do grupo

Este exemplo junta tudo e serve de **modelo para o desafio de hoje**.

### Exemplo resolvido — Os passos do grupo (projeto `Codigo_Fonte/Exemplo_PassosDoGrupo`)

Três amigos usam relógio. A meta é de 8000 passos por dia. O programa mostra a tabela com a média e os dias na meta de cada pessoa. Embaixo, mostra quantas pessoas bateram a meta em cada dia.

```csharp
string[] nomes = { "Ana", "Bia", "Leo" };
int[,] passos =
{
    { 6000, 9500, 8000, 4500 },
    { 10200, 7800, 12000, 10000 },
    { 3000, 5000, 8100, 3900 }
};
int pessoas = 3;
int dias = 4;

Console.WriteLine("      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta");

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    double soma = 0;      // acumulador: começa de novo a cada pessoa
    int diasNaMeta = 0;   // contador: começa de novo a cada pessoa

    Console.Write($"{nomes[pessoa]} ");

    for (int dia = 0; dia < dias; dia++)
    {
        Console.Write($"{passos[pessoa, dia],7}");
        soma = soma + passos[pessoa, dia];

        if (passos[pessoa, dia] >= 8000)
        {
            diasNaMeta = diasNaMeta + 1;
        }
    }

    double media = soma / dias;
    Console.WriteLine($"{media,8:F0}{diasNaMeta,6}");
}
```

A última linha da tela é uma conta por **dia**. Por isso, os laços trocam de lugar:

```csharp
int total = 0;

Console.Write("Meta");

for (int dia = 0; dia < dias; dia++)
{
    int pessoasNaMeta = 0;   // contador: começa de novo a cada dia

    for (int pessoa = 0; pessoa < pessoas; pessoa++)
    {
        if (passos[pessoa, dia] >= 8000)
        {
            pessoasNaMeta = pessoasNaMeta + 1;
        }
    }

    Console.Write($"{pessoasNaMeta,7}");
    total = total + pessoasNaMeta;
}

Console.WriteLine($"   Total: {total}");
```

#### Execução real

```text
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000   8100   3900    5000     1
Meta      1      1      3      1   Total: 6
```

Quatro pontos para observar:

1. **O nome aparece uma vez por linha**, antes do laço de dentro. A média e a contagem, também uma vez, depois dele.
2. **`soma` é `double`.** A divisão de dois `int` joga fora as casas decimais. Com `double`, a média sai certa.
3. **`soma / dias`**: a média da linha divide pela quantidade de **colunas**.
4. **O total confere dos dois lados:** 2 + 3 + 1 = 6 e 1 + 1 + 3 + 1 = 6.

## 11. A linha trocada com a coluna

O projeto `Codigo_Fonte/Exemplo_LinhaTrocada` erra de propósito: ele escreve `gols[rodada, time]`, quando a linha é o time.

```csharp
for (int time = 0; time < 3; time++)
{
    for (int rodada = 0; rodada < 4; rodada++)
    {
        Console.Write($"{gols[rodada, time],5}");
    }

    Console.WriteLine();
}
```

#### Três valores aparecem; depois, o programa para no meio

![O Visual Studio parado na linha 15, com a IndexOutOfRangeException, time valendo 0 e rodada valendo 3](../Ferramentas/img/vs_20_linha_trocada_com_coluna.png)

**Como investigar:** olhe a janela Locais. `gols` é `{int[3, 4]}`: 3 linhas e 4 colunas. O programa pediu `gols[rodada, time]`, que virou `gols[3, 0]`. A **linha 3** não existe. O passo a passo está no Guia do Visual Studio, seção 17.

> **Cuidado com a tabela quadrada.** Se a tabela tiver 3 linhas e 3 colunas, a troca **não** para o programa: todos os lugares existem. Ele mostra os valores no lugar errado, sem avisar. Por isso, confira sempre um valor da tela com o da tabela do código.

## 12. A tabela das prensas

**O pedido.** A supervisão da linha de estampagem (empresa fictícia) quer ver, numa tela só, as temperaturas de **três prensas** nas **quatro horas** do turno. Quer também saber em que **hora** houve mais alertas.

#### A tela esperada (execução real)

```text
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5    91,0    64,5    74,0        2
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       2       0   Total: 5
```

| O que | Decisão |
|---|---|
| Linha | A prensa: P-03, P-07 e P-09 (`maquina`) |
| Coluna | A hora: 1, 2, 3 e 4 (`hora`) |
| Tipo da matriz | `double[,]`, porque a temperatura tem casa decimal |
| Alerta | 70 °C ou mais, como na Aula 11 |
| De onde vêm os dados | Hoje, escritos no código, antes do menu. Na Aula 13, eles vêm do arquivo do coletor |
| Onde aparece | Opção nova do menu: **4 - Ver tabela das prensas** |

- As opções 1, 2 e 3 **não mudam**: elas continuam cuidando das leituras digitadas, no vetor.
- A linha da P-07 usa os mesmos números do teste 2 da Aula 11. Se você digitar as leituras na opção 1, a média da opção 2 tem de ser igual à da tabela: 74,0.

## 13. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| O programa para com `IndexOutOfRangeException` (teste real) | Linha trocada com coluna, ou `<=` no lugar de `<` | `[linha, coluna]`. Compare os dois números com o tamanho, na janela Locais |
| O segundo total vem somado com o primeiro: 6, 10, 17 (teste real) | O `int total = 0;` ficou fora do laço de fora | Coloque dentro do laço de fora, antes do de dentro |
| Erro `CS0103`, "O nome "total" não existe no contexto atual" (teste real) | O `int total = 0;` ficou dentro do laço **de dentro** | Um laço para fora |
| Um valor embaixo do outro (teste real) | `Console.WriteLine` no laço de dentro | `Console.Write` |
| A tabela inteira numa linha só (teste real) | Falta o `Console.WriteLine();` depois do laço de dentro | Coloque entre as duas chaves que fecham |
| Erro `CS0022`, "Número incorreto de índices dentro de" `[]` (teste real) | `gols[time][rodada]`, ou um número só | `gols[time, rodada]` |
| Erro `CS0847`, "Inicializador de matriz de comprimento "4" é esperado" (teste real) | Uma linha da tabela tem valor a menos | Complete a linha |
| Erro `CS0847` com comprimento "8" (teste real) | Vírgula decimal no código: `61,0` virou dois valores | `61.0`, com ponto |
| Erro `CS0136` na linha do segundo `for` (teste real) | Os dois laços usam o mesmo nome | Um nome para cada laço |
| A média sai maior que todos os valores (teste real) | Dividiu pela quantidade de linhas | Divida pela quantidade de **colunas** |

## 14. Onde isso aparece na indústria

- **Painel de supervisão:** máquinas nas linhas, horas nas colunas. É a tela que a manutenção abre primeiro.
- **Comparar máquinas:** o total da **linha** mostra qual prensa pede atenção.
- **Comparar horários:** o total da **coluna** mostra em que hora o problema aparece em várias máquinas. Isso pode apontar para algo comum a todas, como o ar-condicionado da sala ou a troca de turno.
- **Planilhas:** o Excel é uma matriz. A célula B3 é "coluna B, linha 3": lá, a coluna vem primeiro.

## 15. Resumo e palavras novas

- A **matriz** é uma tabela com um nome só: `int[,]`.
- **Primeiro a linha, depois a coluna:** `nome[linha, coluna]`. As duas começam em 0.
- `{ {4, 9}, {6, 3} }` cria com os valores. `new int[2, 3]` cria com 2 linhas e 3 colunas, tudo com 0.
- Para percorrer: **um laço dentro do outro**. O de dentro dá a volta completa para cada volta do de fora.
- O total nasce **dentro do laço de fora**.
- Um total por linha: a linha fica fora. Um total por coluna: a coluna fica fora.
- A soma dos totais das linhas é igual à soma dos totais das colunas.

| Palavra | O que é |
|---|---|
| Matriz | Uma tabela com linhas e colunas e um nome só. Em inglês, *two-dimensional array* |
| Linha | O primeiro número dentro dos colchetes |
| Coluna | O segundo número dentro dos colchetes |
| Laço dentro do outro | Um `for` que se repete inteiro a cada volta de outro `for`. Também se chama laço aninhado |
| `,8` dentro das chaves | Reserva 8 espaços e encosta à direita |

## 16. Verifique o que aprendeu

Use esta matriz nas perguntas 1 a 6: `int[,] notas = { { 10, 20, 30 }, { 40, 50, 60 } };`

1. Quanto vale `notas[0, 2]`? E `notas[1, 0]`?
2. Quantas linhas e quantas colunas ela tem? Quantos lugares no total?
3. Escreva a linha que troca o 50 por 55.
4. Quanto dá `notas[0, 1] + 1`? E `notas[0, 1 + 1]`?
5. O que acontece com `Console.WriteLine(notas[2, 0]);`?
6. Escreva as duas primeiras linhas dos laços que percorrem a tabela inteira.
7. Quantos lugares tem `new int[5, 4]`? Que valor há em cada um?
8. Numa tabela de 3 linhas e 4 colunas, quantas vezes acontece o que está no laço de dentro? E o que está só no de fora?
9. Por que o `int total = 0;` fica dentro do laço de fora?
10. Você quer um total para cada **coluna**. Qual laço fica por fora?
