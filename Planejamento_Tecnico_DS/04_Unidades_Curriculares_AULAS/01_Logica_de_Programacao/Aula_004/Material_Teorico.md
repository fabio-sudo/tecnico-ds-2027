# Aula 4 — Variáveis, tipos e cálculos do turno

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Situação de aprendizagem 1 — Fechamento do turno na linha de estampagem (entrega)

> A Metalúrgica Horizonte, as pessoas e os números deste material são **fictícios**, criados para fins didáticos.

**Nesta aula você vai:**

- guardar valores em **variáveis** e escolher o **tipo** certo (`int`, `double`, `string`);
- usar **constantes** para valores que não mudam;
- fazer contas com os **operadores aritméticos**, sem cair na armadilha da divisão de inteiros;
- **ler números do teclado** e mostrar o resultado na tela;
- **testar** o programa com casos de teste;
- entregar o programa do fechamento do turno (prova prática da SA1).

---

## 1. Retomando a Aula 3

Na Aula 3, o seu programa só **mostrava mensagens**. Cada `Console.WriteLine` escrevia uma linha na tela, sempre a mesma.

Hoje o programa passa a **guardar números, fazer contas e responder** ao que for digitado. É o que falta para o fechamento do turno: o líder digita os números da ficha e o programa mostra os indicadores.

No fim do programa da Aula 3 ficou guardado o plano, o pseudocódigo da Aula 2:

```text
// leia pecas_produzidas
// leia pecas_refugadas
// pecas_boas <- pecas_produzidas - pecas_refugadas
```

Cada `leia` e cada `<-` desse plano vira uma linha de C# hoje.

## 2. O que é uma variável

Uma **variável** é um espaço na memória do computador com um **nome**, onde o programa guarda um valor. O valor pode **mudar** enquanto o programa roda.

Pense no canto da tela de um jogo: "Vidas: 3", "Moedas: 0". Quando você pega uma moeda, o número muda. O jogo guarda esses números em variáveis.

Para usar uma variável em C#, você a **declara**: escreve o **tipo**, o **nome** e, de preferência, o **valor inicial**.

```csharp
int vidas = 3;
```

| Pedaço | O que é |
|---|---|
| `int` | O **tipo**: que valor a variável guarda (aqui, número inteiro) |
| `vidas` | O **nome** da variável |
| `=` | A **atribuição**: guarda o valor da direita na variável da esquerda |
| `3` | O **valor** guardado |
| `;` | Fim da instrução |

## 3. Tipos de dados

O tipo diz **que valor** a variável pode guardar. Nesta aula você usa três:

| Tipo | Guarda | Exemplos de valor | Exemplos de uso |
|---|---|---|---|
| `int` | Número inteiro | `3`, `0`, `900`, `-5` | Vidas, gols, peças produzidas, minutos |
| `double` | Número com casas decimais | `42.5`, `3.0`, `120.4` | Tempo em segundos, média, percentual, horas |
| `string` | Texto | `"Raio"`, `"Turno A"` | Nome do personagem, nome do time |

**Atenção ao ponto e à vírgula.** No código, o número decimal se escreve com **ponto**: `42.5`. Na tela, o computador configurado em português mostra com **vírgula**: `42,5`.

Escolher o tipo errado dá erro. Um `int` não guarda casas decimais, e um texto entre aspas não cabe num `int` (veja a seção 11).

## 4. Constantes

Alguns valores **não mudam** durante o programa: uma volta na pista tem sempre 400 metros, e a meta da linha é sempre a mesma no turno. Para esses valores, use uma **constante**: escreva `const` antes do tipo.

```csharp
const int MetrosPorVolta = 400;
```

Se alguém tentar mudar uma constante depois (`MetrosPorVolta = 500;`), o programa **não compila**. Assim, ninguém troca um valor fixo por engano.

## 5. Nomes de variáveis e constantes

**Regras do C#** (se não seguir, dá erro):

- só letras, números e `_`; **sem espaço**;
- não pode começar com número;
- não pode ser uma palavra do C#, como `int` ou `double`;
- maiúsculas e minúsculas contam: `gols` e `Gols` são nomes diferentes.

**Costume dos programadores C#** (recomendado):

- nomes que dizem o que guardam: `pecasProduzidas`, e não `x` ou `pp`;
- variável começa com minúscula e cada palavra nova começa com maiúscula: `pecasProduzidas`, `minutosParada` (estilo chamado *camelCase*);
- constante começa com maiúscula: `MetaPorHora`;
- sem acento: o C# aceita, mas `pecas` evita problemas com teclados e outros programas.

## 6. Atribuição: guardar um novo valor

O sinal `=` em C# **não** quer dizer "igual" como na matemática. Ele quer dizer "**guarde** o valor da direita na variável da esquerda".

```csharp
moedas = moedas + 10;
```

Leia assim: "pegue o valor atual de `moedas`, some 10 e guarde o resultado em `moedas`". Se `moedas` valia 0, passa a valer 10.

### Exemplo 1 — A ficha do personagem no jogo

Projeto `Codigo_Fonte/Exemplo_FichaPersonagem`. O código no Visual Studio:

![Código da ficha do personagem](img/exemplo_personagem_codigo.png)

O que aparece ao executar:

![Execução da ficha do personagem](img/exemplo_personagem_execucao.png)

Repare:

- a constante `VidasIniciais` dá o valor inicial de `vidas`;
- depois das atribuições das linhas 14 a 16, as mesmas variáveis mostram valores novos;
- o `$` antes das aspas e as chaves `{vidas}` colocam o valor da variável no meio do texto (seção 9);
- no código está `42.5`; na tela aparece `42,5`.

## 7. Operadores aritméticos

| Operador | Conta | Exemplo | Resultado |
|---|---|---|---|
| `+` | Soma | `20 + 25` | `45` |
| `-` | Subtração | `900 - 27` | `873` |
| `*` | Multiplicação | `10 * 400` | `4000` |
| `/` | Divisão | `4000 / 1000.0` | `4.0` (um `double`) |
| `%` | Resto da divisão | `10 % 3` | `1` |

**Ordem das contas.** Como na matemática, `*` e `/` são feitos **antes** de `+` e `-`. Para mudar a ordem, use **parênteses**.

```csharp
int a = 2 + 3 * 4;      // 14: primeiro 3 * 4, depois soma 2
int b = (2 + 3) * 4;    // 20: os parênteses vêm primeiro
```

## 8. A armadilha da divisão de inteiros

Quando os **dois** números de uma divisão são `int`, o resultado também é `int`: as casas decimais são **cortadas**, sem arredondar e sem aviso.

```csharp
int total = 61;
int media = total / 3;          // 20, e não 20,33
```

Para ter casas decimais, **um dos números da divisão precisa ter casas decimais**. O jeito mais simples é escrever o número fixo com `.0`:

```csharp
double media = total / 3.0;     // 20,333...
```

**Percentual.** Faça a multiplicação por `100.0` **antes** de dividir:

```csharp
double aproveitamento = gols * 100.0 / chutes;
```

Se você escrever `gols / chutes * 100`, a divisão de inteiros acontece primeiro e o resultado vira **0** sempre que houver menos gols que chutes.

### Exemplo 2 — A média de pontos no basquete

Projeto `Codigo_Fonte/Exemplo_MediaBasquete`:

![Código da média no basquete](img/exemplo_basquete_codigo.png)

Resultado (saída real do programa):

```text
Total de pontos: 61
Média com int / int: 20
Média com 3.0: 20,3
```

A mesma conta deu 20 e 20,3. O que mudou foi só o `3.0`.

## 9. Mostrar números na tela

Com `$` antes das aspas, o que estiver entre **chaves** é trocado pelo valor:

```csharp
Console.WriteLine($"Gols: {gols}");
```

Para mostrar um `double` com **uma casa decimal**, escreva `:F1` dentro das chaves:

```csharp
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
```

| Valor guardado | `{valor}` | `{valor:F1}` | `{valor:F2}` |
|---|---|---|---|
| 20.333333 | 20,333333333333332 | 20,3 | 20,33 |
| 25.0 | 25 | 25,0 | 25,00 |

> **Curiosidade:** quando o número está exatamente no meio, como 92,25, o `F1` do .NET mostra 92,2 (ele arredonda o meio para o número par). A calculadora mostra 92,25. As duas estão certas: só a forma de mostrar é diferente.

## 10. Ler números do teclado

Para o programa perguntar e ler um número, use duas linhas:

```csharp
Console.Write("Voltas na pista: ");
int voltas = Convert.ToInt32(Console.ReadLine());
```

| Pedaço | O que faz |
|---|---|
| `Console.Write("...")` | Mostra a pergunta **sem pular de linha**: o número digitado aparece logo depois |
| `Console.ReadLine()` | Espera a pessoa digitar e apertar **Enter**; devolve o que foi digitado, como texto |
| `Convert.ToInt32(...)` | Transforma o texto digitado (`"10"`) em número inteiro (`10`) |
| `int voltas =` | Guarda o número na variável `voltas` |

Digite **só o número inteiro**, sem ponto e sem vírgula (`1000`, e não `1.000`). Se digitar letra, vírgula ou só apertar Enter, o programa para com um erro (seção 11).

**Entrada, processamento e saída.** É a sequência que você conhece desde a Aula 1: primeiro o programa **lê** tudo, depois **calcula**, depois **mostra**.

### Exemplo 3 — O treino de corrida na pista

Projeto `Codigo_Fonte/Exemplo_TreinoCorrida`:

![Código do treino de corrida](img/exemplo_corrida_codigo.png)

Execução com 10 voltas em 20 minutos (os números depois dos dois-pontos são digitados; saída real do programa):

```text
Voltas na pista: 10
Minutos de treino: 20
Distância: 4000 metros (4,0 km)
Velocidade média: 12,0 km/h
```

Repare na linha 14: `minutos / 60.0` transforma minutos em horas **com** casas decimais. Com `/ 60`, 20 minutos virariam 0 hora.

## 11. Testar o programa

Um programa que compila **pode estar errado**. Para saber se a conta está certa, o programador faz **casos de teste**: escolhe as entradas, calcula à mão o resultado **esperado** e compara com o resultado **obtido** do programa.

| Caso | Entradas | Esperado (à mão) | Obtido (programa) | Confere? |
|---|---|---|---|---|
| A | 10 voltas, 20 min | 4000 m; 12,0 km/h | 4000 m; 12,0 km/h | Sim |
| B | 12 voltas, 30 min | 4800 m; 9,6 km/h | 4800 m; 9,6 km/h | Sim |

**Um caso só não basta.** Um erro pode aparecer em um caso e se esconder em outro. Por isso a ficha do turno tem três casos.

## 12. Erros comuns com variáveis e tipos

Mensagens reais do Visual Studio e do .NET 10 (conferidas em 18/12/2026):

| Código | Mensagem | O que aconteceu |
|---|---|---|
| CS0266 | Não é possível converter implicitamente tipo "double" em "int" | Guardou uma conta com casas decimais num `int`. Use `double` |
| CS0029 | Não é possível converter implicitamente tipo "string" em "int" | Guardou texto num `int`: `int gols = "3";` ou faltou o `Convert.ToInt32` |
| CS0103 | O nome "Gols" não existe no contexto atual | Nome escrito diferente da declaração (maiúscula ou letra trocada) |
| CS0165 | Uso de variável local não atribuída "vidas" | Usou a variável antes de guardar um valor nela |
| CS0128 | Uma variável de local ou função denominada 'pontos' já está definida neste escopo | Declarou a mesma variável duas vezes. Na segunda vez, tire o tipo: `pontos = 20;` |
| CS0131 | O lado esquerdo de uma atribuição deve ser uma variável, uma propriedade ou um indexador | Tentou mudar uma constante |
| FormatException | The input string 'abc' was not in a correct format. | Erro **na execução**: digitou letra, ponto, vírgula ou nada. Execute de novo e digite só o número |

Exemplo do CS0266 no Visual Studio: o sublinhado vermelho e o indicador "1" erro embaixo do editor.

![Erro de tipo no editor](img/erro_tipo_codigo.png)

**Erro que não aparece na Lista de Erros.** A divisão de inteiros (seção 8) e uma fórmula escrita na ordem errada **compilam**, mas dão resultado errado. Só o **teste** encontra esse tipo de erro.

## 13. Do pseudocódigo ao C#

| Pseudocódigo (Aula 2) | C# (Aula 4) |
|---|---|
| `leia voltas` | `Console.Write("Voltas: ");` e `int voltas = Convert.ToInt32(Console.ReadLine());` |
| `metros <- voltas * 400` | `int metros = voltas * MetrosPorVolta;` |
| `km <- metros / 1000` | `double km = metros / 1000.0;` |
| `escreva km` | `Console.WriteLine($"Distância: {km:F1} km");` |

## 14. Onde isso aparece na indústria

No chão de fábrica, os números do turno viram decisões: comprar matéria-prima, chamar a manutenção, ajustar a meta. Uma conta errada, como a divisão de inteiros que transforma 3 % de refugo em 0 %, esconde um problema da linha. Por isso as empresas exigem que todo programa seja **testado** com casos conhecidos antes de ser usado, e que os valores fixos (meta, duração do turno) fiquem em **constantes** com nome, fáceis de achar e de conferir.

## 15. Resumo

- **Variável**: espaço com nome que guarda um valor que pode mudar. Declare com tipo, nome e valor: `int vidas = 3;`.
- **Tipos**: `int` (inteiro), `double` (com casas decimais), `string` (texto).
- **Constante**: valor que não muda: `const int MetaPorHora = 120;`.
- **Atribuição** (`=`): guarda o valor da direita na variável da esquerda.
- **Divisão de inteiros** corta as casas decimais. Use `.0` e multiplique por `100.0` antes de dividir.
- **Ler do teclado**: `Console.Write` com a pergunta e `Convert.ToInt32(Console.ReadLine())`.
- **Mostrar**: `$"... {valor} ..."` e `{valor:F1}` para uma casa decimal.
- **Testar** com casos: entrada, esperado, obtido.

## 16. Palavras novas

| Palavra | Significado |
|---|---|
| Variável | Espaço na memória, com nome, que guarda um valor que pode mudar |
| Declarar | Criar a variável, dizendo o tipo e o nome |
| Tipo de dado | Que tipo de valor a variável guarda: inteiro, decimal, texto |
| `int` | Tipo para números inteiros |
| `double` | Tipo para números com casas decimais |
| `string` | Tipo para texto |
| Constante | Valor com nome que não muda durante o programa (`const`) |
| Atribuição | Guardar um valor numa variável, com `=` |
| Operador aritmético | Sinal de conta: `+`, `-`, `*`, `/`, `%` |
| Interpolação | Colocar valores no texto com `$` e chaves |
| Caso de teste | Entradas com o resultado esperado, para conferir o programa |

## 17. Verifique o que aprendeu

Responda no caderno. A correção é feita com o docente.

1. Qual tipo você usaria para: (a) o número de gols de uma partida; (b) a altura de um jogador, 1,82 m; (c) o nome do time?
2. O que o programa mostra? `int a = 7; int b = 2; Console.WriteLine(a / b);`. E com `a / 2.0`?
3. Por que `gols / chutes * 100` dá 0 com 3 gols em 12 chutes? Como corrigir?
4. Para que servem as duas linhas `Console.Write("Idade: ");` e `int idade = Convert.ToInt32(Console.ReadLine());`?

## Para saber mais

- PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. Referência básica da UC (Plano de Curso, p. 31).
- MICROSOFT LEARN. *Instruções de declaração – variáveis locais e constantes*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/statements/declarations>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Tipos internos*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/built-in-types>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *A palavra-chave const*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/keywords/const>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Operadores aritméticos*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/arithmetic-operators>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Trabalhar com números – tutorial introdutório*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/tour-of-csharp/tutorials/numbers-in-csharp>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Nomes de identificador – regras e convenções*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/fundamentals/coding-style/identifier-names>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Console.ReadLine Método*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/api/system.console.readline>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Convert.ToInt32 Método*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/api/system.convert.toint32>. Acesso em: 18 dez. 2026.
- Guia do Visual Studio desta unidade: `../Ferramentas/Guia_Visual_Studio.pdf`.
