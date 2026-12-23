# Aula 11 — Material teórico: guardar vários valores com um vetor

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As telas do console são as saídas reais, com os valores digitados.

## 1. Retomada

Na Aula 10, o seu Monitor de Turno registrou as leituras da prensa P-07 e mostrou a média, a máxima e a mínima. A aula terminou com uma pergunta: **"quais foram as leituras, uma por uma?"**.

O programa não sabe responder. Ele guardou só a soma, a maior e a menor. Cada leitura nova ocupou o lugar da anterior.

Hoje você vai aprender:

- a guardar vários valores com **um nome só**: o **vetor**;
- a achar cada valor pela **posição**, que começa em 0;
- a **percorrer** o vetor com o laço `for`, que você já conhece;
- a ler a mensagem do programa quando a posição **não existe**.

No fim, o Monitor de Turno mostra as leituras uma por uma e conta quantas vezes a temperatura entrou na faixa de alerta.

## 2. Uma variável para cada valor?

No vestiário do time há 5 armários, com uma camisa em cada um. Com o que você já sabe, daria para criar uma variável para cada armário (projeto `Codigo_Fonte/Exemplo_CamisasSemVetor`):

```csharp
int camisa0 = 10;
int camisa1 = 7;
int camisa2 = 9;
int camisa3 = 23;
int camisa4 = 5;

Console.WriteLine($"Armário 0: camisa {camisa0}");
Console.WriteLine($"Armário 1: camisa {camisa1}");
Console.WriteLine($"Armário 2: camisa {camisa2}");
Console.WriteLine($"Armário 3: camisa {camisa3}");
Console.WriteLine($"Armário 4: camisa {camisa4}");
```

Funciona, mas são 10 linhas para 5 camisas. Com 24 armários, seriam 48. E o laço `for` não ajuda, porque cada variável tem um nome diferente.

## 3. O vetor: uma fileira de armários numerados

O **vetor** é uma fileira de lugares com **um nome só**. Cada lugar tem um número, a **posição**, e guarda um **valor**.

![O vetor camisas: posições 0 a 4, com as camisas 10, 7, 9, 23 e 5](img/vetor_camisas.png)

| Palavra | O que é | No desenho |
|---|---|---|
| Nome | Como o programa chama a fileira inteira | `camisas` |
| Posição | O número do lugar, sempre entre **colchetes** `[ ]` | 0, 1, 2, 3 e 4 |
| Valor | O que está guardado no lugar | 10, 7, 9, 23 e 5 |
| Tamanho | Quantos lugares existem | 5 |

**A primeira posição é a 0.** Esta é a maior confusão deste assunto. Com 5 lugares, as posições são 0, 1, 2, 3 e 4. **A posição 5 não existe.**

Todos os lugares guardam o mesmo tipo de valor: num vetor de `int`, só números inteiros.

> **Atenção à palavra "matriz".** Nas páginas da Microsoft em português e em algumas mensagens do Visual Studio, o vetor aparece como "matriz", uma tradução de *array*. Neste curso, **vetor** é uma fileira. **Matriz** é uma tabela, com linhas e colunas: é o assunto da Aula 12.

## 4. Posição não é valor

A posição diz **onde**. O valor diz **o que está lá**. Leia `camisas[3]` assim: "camisas, posição 3".

| No programa | O que acontece |
|---|---|
| `Console.WriteLine(camisas[3]);` | Mostra o valor da posição 3: **23** |
| `camisas[1] = 8;` | Guarda 8 na posição 1. O 7 é apagado |
| `camisas[2] + 1` | Pega o valor da posição 2, que é 9, e soma 1: **10** |
| `camisas[2 + 1]` | Faz a conta **dentro** dos colchetes e vai para a posição 3: **23** |

O que está **dentro** dos colchetes mexe na **posição**. O que está **fora** mexe no **valor**.

## 5. Dois jeitos de criar um vetor

**Quando você já sabe os valores**, escreva-os entre chaves:

```csharp
int[] camisas = { 10, 7, 9, 23, 5 };
```

**Quando os valores ainda vão chegar**, por exemplo do teclado, diga só quantos lugares quer:

```csharp
int[] gols = new int[4];
```

A palavra `new` cria o vetor. Num vetor de números, todos os lugares começam com **0**:

![O vetor gols recém-criado: quatro lugares, todos com zero](img/vetor_vazio.png)

Repare nos colchetes: `int[]` quer dizer "vetor de inteiros"; `double[]`, "vetor de números com casas decimais".

O tamanho pode vir de uma variável, como em `new double[voltas]`. Depois de criado, o vetor **não muda de tamanho**. Se precisar de outro tamanho, crie outro vetor.

## 6. Percorrer o vetor com o `for`

**Percorrer** é passar por todas as posições, uma de cada vez. É o laço `for` da Aula 10, com três cuidados:

| Peça do `for` | Na Aula 10 | Para percorrer um vetor |
|---|---|---|
| 1. O valor de antes | `int volta = 1` | `int i = 0`, porque a primeira posição é a 0 |
| 2. A pergunta | `volta <= 5` | `i < camisas.Length`: **menor**, e não "menor ou igual" |
| 3. A mudança | `volta++` | `i++` |

- `i` é o nome que os programadores costumam dar à variável da posição.
- `camisas.Length` é o tamanho do vetor: 5. *Length* quer dizer "comprimento", em inglês. Ele se escreve com L maiúsculo e sem parênteses.

### Exemplo resolvido — As camisas, com vetor (projeto `Codigo_Fonte/Exemplo_CamisasComVetor`)

```csharp
int[] camisas = { 10, 7, 9, 23, 5 };

for (int i = 0; i < camisas.Length; i++)
{
    Console.WriteLine($"Armário {i}: camisa {camisas[i]}");
}
```

#### Execução real

```text
Armário 0: camisa 10
Armário 1: camisa 7
Armário 2: camisa 9
Armário 3: camisa 23
Armário 4: camisa 5
```

As 10 linhas viraram 5. Com 24 armários, continuariam sendo 5: só o vetor cresceria.

A cada volta, `i` muda, e `camisas[i]` aponta para o próximo armário:

| `i` | `i < 5`? | `camisas[i]` | O que aparece |
|---|---|---|---|
| 0 | Sim | 10 | Armário 0: camisa 10 |
| 1 | Sim | 7 | Armário 1: camisa 7 |
| 2 | Sim | 9 | Armário 2: camisa 9 |
| 3 | Sim | 23 | Armário 3: camisa 23 |
| 4 | Sim | 5 | Armário 4: camisa 5 |
| 5 | **Não** | — | O laço para |

![O fluxograma que percorre o vetor: i começa em 0, a pergunta i menor que 5, mostrar camisas[i], somar 1](img/exemplo_percorrer_vetor_diagrama.png)

**Por que `<`, e não `<=`?** Com `<=`, o laço tentaria a posição 5, que não existe.

## 7. O computador conta do 0; as pessoas, do 1

Ninguém diz "jogo zero". Para o programa, os gols do primeiro jogo estão na posição 0. Para a torcida, é o jogo 1:

![O vetor gols: a posição 0 é o jogo 1, a posição 3 é o jogo 4](img/vetor_gols.png)

#### Por isso há duas contas, uma para cada lado

| Situação | Conta | Exemplo |
|---|---|---|
| Mostrar para a pessoa | posição **+ 1** | `$"Jogo {i + 1}: {gols[i]}"` |
| A pessoa digitou o número do jogo | número **- 1** | `gols[numero - 1]` |

Dentro dos colchetes fica sempre a posição do computador. Na mensagem, o número das pessoas.

## 8. Contar com o vetor

Com os valores guardados, o programa responde a várias perguntas sem pedir nada de novo. O contador é o mesmo da Aula 10.

### Exemplo resolvido — Os passos da semana (projeto `Codigo_Fonte/Exemplo_PassosDaSemana`)

O relógio guardou os passos de 7 dias. A meta é de 8000 passos. Em quantos dias ela foi batida?

```csharp
int[] passos = { 8200, 5400, 10150, 7900, 8000, 12300, 4600 };
int diasNaMeta = 0;   // contador

for (int i = 0; i < passos.Length; i++)
{
    if (passos[i] >= 8000)
    {
        diasNaMeta = diasNaMeta + 1;
    }
}

Console.WriteLine($"Dias na meta: {diasNaMeta} de {passos.Length}");
```

Execução real:

```text
Dias na meta: 4 de 7
```

Os dias que contaram têm 8200, 10150, 8000 e 12300 passos. O dia com **exatamente 8000** entrou, porque a pergunta usa `>=`. Com `>`, seriam 3.

## 9. Ler, guardar, mostrar e procurar

Este exemplo junta tudo e serve de **modelo para o desafio de hoje**.

### Exemplo resolvido — As voltas da corrida (projeto `Codigo_Fonte/Exemplo_VoltasDaCorrida`)

O piloto digita o tempo de cada volta. O programa mostra a lista, marca com META as voltas de até 90 segundos e diz qual foi a melhor.

```csharp
Console.Write("Quantas voltas? ");
int voltas = Convert.ToInt32(Console.ReadLine());

double[] tempos = new double[voltas];   // um lugar para cada volta

for (int i = 0; i < tempos.Length; i++)
{
    Console.Write($"Tempo da volta {i + 1}, em segundos: ");
    tempos[i] = Convert.ToDouble(Console.ReadLine());
}

double melhor = 999;    // qualquer tempo ganha dele
int melhorVolta = 1;    // até aparecer outra, a melhor é a primeira

Console.WriteLine();

for (int i = 0; i < tempos.Length; i++)
{
    if (tempos[i] <= 90)
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s - META");
    }
    else
    {
        Console.WriteLine($"Volta {i + 1}: {tempos[i]:F1} s");
    }

    if (tempos[i] < melhor)
    {
        melhor = tempos[i];
        melhorVolta = i + 1;
    }
}

Console.WriteLine($"Melhor volta: {melhorVolta}, com {melhor:F1} s");
```

#### Execução real, com 3 voltas

```text
Quantas voltas? 3
Tempo da volta 1, em segundos: 95,2
Tempo da volta 2, em segundos: 88,7
Tempo da volta 3, em segundos: 91,4

Volta 1: 95,2 s
Volta 2: 88,7 s - META
Volta 3: 91,4 s
Melhor volta: 2, com 88,7 s
```

#### O segundo laço, volta por volta

| `i` | `tempos[i]` | `<= 90`? | `< melhor`? | `melhor` | `melhorVolta` |
|---|---|---|---|---|---|
| antes | — | — | — | 999 | 1 |
| 0 | 95,2 | Não | Sim | 95,2 | 1 |
| 1 | 88,7 | **Sim: META** | Sim | 88,7 | 2 |
| 2 | 91,4 | Não | Não | 88,7 | 2 |

Três pontos para observar:

1. **São dois laços, um depois do outro.** O primeiro lê e guarda. O segundo usa o que foi guardado. Entre um e outro, nada se perde.
2. **O programa guarda o valor e a posição.** `melhor` guarda o tempo; `melhorVolta` guarda qual foi a volta. As duas linhas ficam dentro do mesmo `if`.
3. **Na corrida, o melhor é o menor tempo.** Por isso a pergunta usa `<`, e `melhor` começa com um valor alto. No Monitor de Turno, você procura a **maior** temperatura.

## 10. A posição que não existe

O que acontece quando o programa procura um lugar que não está na fileira? O projeto `Codigo_Fonte/Exemplo_PosicaoQueNaoExiste` faz isso de propósito: ele usa `<=` no lugar de `<`.

```csharp
int[] gols = { 2, 0, 3, 1 };

for (int i = 0; i <= gols.Length; i++)
{
    Console.WriteLine($"Jogo {i + 1}: {gols[i]}");
}
```

#### Os quatro jogos aparecem; depois, o programa para no meio

![O Visual Studio parado na linha 8, com a mensagem System.IndexOutOfRangeException e a variável i valendo 4](../Ferramentas/img/vs_19_posicao_que_nao_existe.png)

A mensagem está em inglês, mas é curta:

| Na mensagem | O que quer dizer |
|---|---|
| `IndexOutOfRangeException` | "índice fora da faixa": *index* é outro nome para a posição |
| `Index was outside the bounds of the array.` | "A posição estava fora dos limites do vetor." |

**Como investigar:** veja a linha marcada e o valor de `i`. Na imagem, `i` vale **4**, e o vetor tem 4 lugares, com posições de 0 a 3. O passo a passo está no Guia do Visual Studio, seção 16.

As três causas mais comuns:

- `<=` no lugar de `<` na pergunta do `for`;
- a pessoa digitou o número 4, e o programa usou `gols[numero]`, sem tirar 1;
- a pessoa digitou um número que não existe, como 5 ou 0, e o programa não recusou.

Para a terceira causa, use a recusa que você já conhece da Aula 10: um `while` que pergunta de novo.

## 11. As leituras do turno

**O pedido.** O operador da prensa P-07 (empresa fictícia) quer ver as leituras do turno uma por uma e saber quantas entraram na faixa de alerta.

| Opção | O que faz a partir de hoje |
|---|---|
| 1 - Registrar leituras | Pergunta quantas são, **de 1 a 8**. Lê uma por uma, recusa o que estiver fora de 0 a 150 °C e **guarda todas no vetor** |
| 2 - Ver resumo do turno | Percorre o vetor e mostra a quantidade, a média, a máxima **e em qual leitura ela aconteceu**, a mínima e os **alertas** |
| 3 - Ver leituras do turno | **Nova.** Mostra as leituras uma por uma e marca as que são alerta |
| 0 - Sair | Despede e termina |

- **De 1 a 8:** uma leitura por hora, num turno fictício de 8 horas.
- **Alerta:** temperatura de **70 °C ou mais**. É a faixa em que a P-07 entra em ATENÇÃO, na regra fictícia da Aula 7.

**O vetor nasce antes do menu.** As opções 1, 2 e 3 usam as mesmas leituras. Pela regra da Aula 10, o que precisa ser lembrado nasce **antes** do laço. Mas, antes de registrar, ainda não se sabe o tamanho. A solução é começar com um vetor sem nenhum lugar e trocá-lo por outro quando a quantidade chegar:

```csharp
double[] temperaturas = new double[0];   // antes do menu: ainda não há leituras
```

```csharp
temperaturas = new double[quantidade];   // na opção 1: agora se sabe quantas são
```

Repare que a segunda linha **não** repete o `double[]` do começo: o vetor já tem nome.

## 12. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| O programa para com `IndexOutOfRangeException` (teste real) | Posição que não existe: `<=` no lugar de `<`, ou número digitado sem recusa | Use `i < gols.Length`. Recuse o número impossível |
| O primeiro valor fica 0, e falta uma pergunta (teste real) | O laço começou em `i = 1` e pulou a posição 0 | Comece em 0 |
| Aparece "Jogo 0" (teste real) | A mensagem mostrou `{i}` | Mostre `{i + 1}` |
| Aparece `System.Int32[]` (teste real) | O programa mostrou o vetor inteiro, `gols`, e não um lugar | Percorra com o `for` e mostre `gols[i]` |
| Erro `CS0029`, "Não é possível converter implicitamente tipo "int" em "int[]"" (teste real) | Faltaram os colchetes: `gols = ...` | `gols[i] = ...` |
| Erro `CS1061`, não contém uma definição para "length" (teste real) | L minúsculo | `gols.Length` |
| Erro `CS1955`, não pode ser usado como um método (teste real) | Parênteses depois de `Length` | `gols.Length`, sem `()` |
| Erro `CS0650`, "Declarador de matriz incorreto" (teste real) | `int gols[4];`, a forma de outras linguagens | `int[] gols = new int[4];` |
| Erro `CS0165`, "Uso de variável local não atribuída" (teste real) | `int[] gols;`: o nome existe, mas o vetor não foi criado | Crie com `new int[4]` |
| Erro `CS0136` no Monitor de Turno (teste real) | `double[]` foi escrito de novo dentro da opção 1 | Só `temperaturas = new double[quantidade];` |

## 13. Onde isso aparece na indústria

- **Históricos de sensores:** cada leitura entra numa lista, e o gráfico do painel mostra uma por uma.
- **Contagem de alarmes:** o sistema percorre as leituras do turno e conta quantas passaram do limite.
- **Rastreabilidade:** saber **em qual** leitura aconteceu o pico ajuda a manutenção a descobrir o que houve naquela hora.

## 14. Resumo

- O **vetor** guarda vários valores do mesmo tipo, com um nome só.
- A **posição** fica entre colchetes e começa em **0**. Com 5 lugares, a última é a 4.
- `{ 10, 7, 9 }` cria com os valores. `new int[3]` cria com 3 lugares, todos com 0.
- Para percorrer: `for (int i = 0; i < nome.Length; i++)`.
- Dentro dos colchetes, a posição do computador. Na mensagem, `i + 1`.
- Para saber qual foi o maior **e onde**, guarde o valor e a posição no mesmo `if`.
- `IndexOutOfRangeException` quer dizer que a posição não existe.

## 15. Palavras novas

| Palavra | O que é |
|---|---|
| Vetor | Uma fileira de lugares com um nome só. Em inglês, *array* |
| Posição ou índice (*index*) | O número do lugar, entre colchetes. Começa em 0 |
| Valor | O que está guardado no lugar |
| `Length` | O tamanho do vetor |
| `new` | A palavra que cria o vetor |
| Percorrer | Passar por todas as posições, uma de cada vez |
| Exceção | A mensagem do programa quando acontece algo que ele não consegue fazer. Se ninguém trata, ele para |

## 16. Verifique o que aprendeu

Use este vetor nas perguntas 1 a 6: `int[] cestas = { 4, 9, 2, 7 };`

1. Quanto vale `cestas[0]`? E `cestas[3]`?
2. Quanto vale `cestas.Length`? Qual é a última posição?
3. Escreva a linha que troca o 2 por 5.
4. Quanto dá `cestas[1] + 1`? E `cestas[1 + 1]`?
5. O que acontece com `Console.WriteLine(cestas[4]);`?
6. Escreva a primeira linha do `for` que percorre o vetor inteiro.
7. Quantos lugares tem `new int[6]`? Que valor há em cada um?
8. Por que a mensagem mostra `i + 1`, e não `i`?
9. No exemplo dos passos, quantos dias contariam se a pergunta fosse `passos[i] > 8000`?
10. Na corrida, com os tempos 92, 90 e 90, qual volta aparece como melhor? Quantas aparecem com META?
