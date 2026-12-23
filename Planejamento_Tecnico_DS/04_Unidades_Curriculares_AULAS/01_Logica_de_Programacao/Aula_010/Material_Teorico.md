# Aula 10 — Material teórico: contar e somar com o laço `for`

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas (entrega da Etapa 1)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As telas do console são as saídas reais, com os valores digitados.

## 1. Retomada

Na Aula 9 você aprendeu a repetir com o `while` e viu as três peças do laço: o **valor de antes**, a **pergunta** e a **mudança**. O seu Monitor de Turno já mostra um menu que volta até o usuário escolher Sair, mas as opções 1 e 2 ainda dizem "em construção".

Hoje você vai aprender:

- a repetir um **número certo de vezes** com o laço `for`;
- a **contar** e a **somar** durante a repetição;
- a achar o **maior** valor de uma sequência;
- a **recusar** um valor impossível e perguntar de novo, sem perder a conta.

No fim, as opções 1 e 2 funcionam: o programa registra as leituras da prensa P-07 e mostra a média, a máxima e a mínima. É a entrega da **Etapa 1**.

## 2. Sei antes quantas vezes?

Existem dois tipos de repetição:

| Situação | Sei antes quantas vezes? | Laço |
|---|---|---|
| Jogar enquanto houver vidas | Não | `while` |
| Pedir a senha até acertar | Não | `while` |
| Dar 5 voltas de aquecimento | **Sim, 5** | `for` |
| Ler os gols dos 4 jogos do campeonato | **Sim, 4** | `for` |

A pergunta para escolher é sempre a mesma: **"antes de começar, eu já sei quantas vezes vai repetir?"**. Se a resposta for Sim, use o `for`. Se for Não, use o `while`.

> O número não precisa estar escrito no programa. Se o usuário digitar quantas leituras vai fazer, o programa também sabe antes de começar.

## 3. O laço `for`

O professor de educação física pediu 5 voltas de aquecimento. Com o `while`, você já sabe fazer (projeto `Codigo_Fonte/Exemplo_AquecimentoComWhile`):

```csharp
int volta = 1;

while (volta <= 5)
{
    Console.WriteLine($"Volta {volta} de 5");
    volta = volta + 1;
}

Console.WriteLine("Aquecimento completo!");
```

As três peças estão em três lugares diferentes. O `for` junta as três **na mesma linha** (projeto `Codigo_Fonte/Exemplo_AquecimentoComFor`):

```csharp
for (int volta = 1; volta <= 5; volta++)
{
    Console.WriteLine($"Volta {volta} de 5");
}

Console.WriteLine("Aquecimento completo!");
```

Os dois programas mostram a mesma tela. Execução real:

```text
Volta 1 de 5
Volta 2 de 5
Volta 3 de 5
Volta 4 de 5
Volta 5 de 5
Aquecimento completo!
```

| Peça | No `while` | No `for` |
|---|---|---|
| 1. O valor de antes | `int volta = 1;` | `int volta = 1` |
| 2. A pergunta | `volta <= 5` | `volta <= 5` |
| 3. A mudança | `volta = volta + 1;` | `volta++` |

Três detalhes da escrita:

- as peças são separadas por **ponto e vírgula**, e não por vírgula;
- `volta++` é um jeito curto de escrever `volta = volta + 1`;
- depois do `)` **não** vai ponto e vírgula.

**A ordem em que as coisas acontecem.** O valor de antes acontece uma vez só. Depois, o programa repete: **pergunta**, faz o que está nas chaves, **soma 1** e pergunta de novo. No fluxograma, a seta que volta passa pela caixa "soma 1":

![O fluxograma do aquecimento: a pergunta, o passo que se repete, a caixa que soma 1 e a seta que volta](img/exemplo_aquecimento_diagrama.png)

**Leia em voz alta:** "para a volta começando em 1, enquanto for até 5, somando 1 a cada vez".

## 4. Contar para trás

A mudança também pode **diminuir**. É a contagem da largada, na AT01: começa em 5 e vai até 1.

- `volta++` soma 1;
- `volta--` tira 1.

Quando a contagem é para trás, a **pergunta também muda de lado**: em vez de `<=`, usa-se `>=`. Se você mudar só uma das duas, o programa não começa ou não para. Os dois testes reais, no programa do aquecimento:

| O que foi escrito | O que aconteceu |
|---|---|
| `for (int volta = 1; volta >= 5; volta++)` | Só apareceu `Aquecimento completo!`: a primeira resposta já foi Não |
| `for (int volta = 1; volta <= 5; volta--)` | Nunca parou: 1, 0, -1, -2... |

## 5. O contador e o acumulador

Num campeonato, duas perguntas são diferentes:

- **Em quantos jogos** o craque fez gol? Para responder, você **conta**: mais 1, mais 1.
- **Quantos gols** ele fez no total? Para responder, você **soma os valores**: mais 2, mais 3.

| Nome | O que faz | Linha |
|---|---|---|
| **Contador** | Soma sempre **1** | `jogosComGol = jogosComGol + 1;` |
| **Acumulador** | Soma o **valor** da vez | `total = total + gols;` |

A linha `total = total + gols;` se lê da direita para a esquerda: "pegue o total de agora, some os gols deste jogo e guarde de volta no total".

### Exemplo resolvido — Os gols do craque (projeto `Codigo_Fonte/Exemplo_GolsDoCraque`)

```csharp
int jogosComGol = 0;   // contador
int total = 0;         // acumulador

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.Write($"Gols no jogo {jogo}: ");
    int gols = Convert.ToInt32(Console.ReadLine());

    if (gols > 0)
    {
        jogosComGol = jogosComGol + 1;
    }

    total = total + gols;
}

Console.WriteLine($"Jogos com gol: {jogosComGol}");
Console.WriteLine($"Total de gols: {total}");
```

Execução real, com 2, 0, 3 e 1:

```text
Gols no jogo 1: 2
Gols no jogo 2: 0
Gols no jogo 3: 3
Gols no jogo 4: 1
Jogos com gol: 3
Total de gols: 6
```

O teste de mesa, jogo por jogo:

| `jogo` | `gols` | `gols > 0`? | `jogosComGol` | `total` |
|---|---|---|---|---|
| antes do laço | — | — | 0 | 0 |
| 1 | 2 | Sim | 1 | 2 |
| 2 | 0 | Não | 1 | 2 |
| 3 | 3 | Sim | 2 | 5 |
| 4 | 1 | Sim | 3 | 6 |

Repare: o contador está **dentro do `if`**, porque só conta quando houve gol. O acumulador está **fora do `if`**: somar 0 não muda o total.

![O fluxograma dos gols do craque](img/exemplo_gols_do_craque_diagrama.png)

## 6. A média

A média é o total dividido pela quantidade. Ela só pode ser calculada **depois** do laço, quando o total está completo.

Cuidado com a divisão de inteiros da Aula 4. Com 10 gols em 4 jogos (teste real):

| Linha | Resultado na tela com `:F1` |
|---|---|
| `double media = total / 4;` | 2,0 |
| `double media = total / 4.0;` | **2,5** |

Quando os dois números são inteiros, o C# joga fora a parte depois da vírgula. O `.0` avisa que a conta é com casas decimais. Se a soma já for `double`, como nas temperaturas, o problema não acontece.

## 7. Onde a variável nasce

A posição da linha decide se o programa **lembra** ou **começa de novo**.

| A variável... | Crie... | Exemplo |
|---|---|---|
| precisa ser **lembrada** de uma volta para a outra | **antes** do laço | `int total = 0;` |
| é **nova** em cada volta | **dentro** do laço | `int gols = ...` |

O que acontece quando se erra, em testes reais:

- `total = 0;` dentro do laço: o total é apagado a cada jogo. No campeonato da AT03, em vez de 10 gols, o programa mostrou **5**, que são só os do último jogo;
- `int total = 0;` dentro do laço: o programa não compila. Fora das chaves, a variável não existe: `CS0103: O nome "total" não existe no contexto atual`.

A variável do próprio `for` também só existe dentro do laço. Depois da chave `}`, `volta` e `jogo` não existem mais.

## 8. O maior valor

No salto em distância, o atleta tem 3 tentativas e vale a **melhor marca**. Você já sabe fazer isso de cabeça: guarda a melhor até agora e só troca quando aparece uma maior.

### Exemplo resolvido — A melhor marca (projeto `Codigo_Fonte/Exemplo_SaltoEmDistancia`)

```csharp
double melhor = 0;   // o menor valor possível: qualquer salto ganha dele

for (int tentativa = 1; tentativa <= 3; tentativa++)
{
    Console.Write($"Distância da tentativa {tentativa}, em metros: ");
    double distancia = Convert.ToDouble(Console.ReadLine());

    if (distancia > melhor)
    {
        melhor = distancia;
    }
}

Console.WriteLine($"Melhor marca: {melhor:F2} m");
```

Execução real:

```text
Distância da tentativa 1, em metros: 4,82
Distância da tentativa 2, em metros: 5,31
Distância da tentativa 3, em metros: 5,1
Melhor marca: 5,31 m
```

| `tentativa` | `distancia` | `distancia > melhor`? | `melhor` |
|---|---|---|---|
| antes do laço | — | — | 0 |
| 1 | 4,82 | 4,82 > 0: Sim | 4,82 |
| 2 | 5,31 | 5,31 > 4,82: Sim | 5,31 |
| 3 | 5,1 | 5,1 > 5,31: Não | 5,31 |

**Por que `melhor` começa com 0?** Porque 0 é o menor valor possível, e o primeiro salto sempre ganha dele. Se começasse com 10, nenhum salto ganharia, e o programa mostraria 10 metros, uma marca que ninguém fez.

> **Para pensar.** E para guardar o **menor** valor? O que muda na pergunta? Com que valor a variável deve começar? Você vai decidir isso no desafio.

## 9. A leitura que insiste

Na Aula 7, o programa **recusava** um valor impossível e terminava. Agora ele pode fazer melhor: recusar e **perguntar de novo**, até vir um valor que faz sentido.

São dois laços, um dentro do outro:

- o `for` conta as leituras: sei antes quantas são;
- o `while` insiste na mesma leitura: não sei quantas vezes a pessoa vai errar.

### Exemplo resolvido — As notas do skate (projeto `Codigo_Fonte/Exemplo_NotasDoSkate`)

Três juízes dão notas de 0 a 10. Fora disso, o programa pergunta de novo ao mesmo juiz.

```csharp
double soma = 0;

for (int juiz = 1; juiz <= 3; juiz++)
{
    double nota = -1;   // nota nova: ainda não foi dada

    while (nota < 0 || nota > 10)
    {
        Console.Write($"Nota do juiz {juiz}, de 0 a 10: ");
        nota = Convert.ToDouble(Console.ReadLine());
    }

    soma = soma + nota;
}

double media = soma / 3;
Console.WriteLine($"Média da manobra: {media:F1}");
```

Execução real. O juiz 2 digita 12, que não existe:

```text
Nota do juiz 1, de 0 a 10: 8,5
Nota do juiz 2, de 0 a 10: 12
Nota do juiz 2, de 0 a 10: 9
Nota do juiz 3, de 0 a 10: 6,5
Média da manobra: 8,0
```

Três pontos para observar:

1. **`nota` nasce dentro do `for`, com -1.** O -1 não é uma nota: ele faz a primeira resposta do `while` ser Sim, e o programa pergunta pelo menos uma vez a cada juiz.
2. **A pergunta usa `||` (OU).** A nota é recusada se for menor que 0 **ou** maior que 10. Com `&&`, nenhum número é as duas coisas ao mesmo tempo, e o programa não perguntaria nada.
3. **A soma vem depois do `while`.** Só entra na conta a nota que foi aceita. O 12 ficou fora da média.

## 10. A Etapa 1 do Monitor de Turno

**O pedido.** O operador da prensa P-07 (empresa fictícia) quer digitar as temperaturas do turno e ver um resumo. O sensor mede de **0 a 150 °C**, a mesma faixa fictícia da Aula 7: fora disso, o valor é impossível.

| Opção | O que faz a partir de hoje |
|---|---|
| 1 - Registrar leituras | Pergunta quantas leituras são. Lê uma por uma, recusando o que estiver fora de 0 a 150 °C |
| 2 - Ver resumo do turno | Mostra a quantidade, a média, a máxima e a mínima. Se não houver leitura, avisa |
| 0 - Sair | Despede e termina, como na Aula 9 |

**As leituras não ficam guardadas uma a uma.** O programa guarda só a quantidade, a soma, a máxima e a mínima. Para guardar todas, você vai usar um **vetor**, na Aula 11.

**Registrar de novo é começar de novo.** Se o operador escolher a opção 1 outra vez, as contas voltam ao valor inicial antes das novas leituras.

## 11. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| Erro `CS1002`, "; esperado" (teste real) | Vírgulas no lugar de ponto e vírgula dentro do `for` | `for (int volta = 1; volta <= 5; volta++)` |
| Aviso `CS0642` e erro `CS0103`, "O nome "volta" não existe no contexto atual" (teste real) | Ponto e vírgula depois do `)` do `for` | Apague esse `;` |
| O laço não faz nenhuma volta (teste real) | A pergunta está para o lado errado: `volta >= 5` | Para contar para a frente, `<=` |
| O laço nunca para (teste real) | `volta--` numa contagem para a frente | Encerre com Parar Depuração e troque por `volta++` |
| O programa pergunta uma vez a menos (teste real) | `<` no lugar de `<=` | Começando em 1, use `<=` |
| O programa pergunta uma vez a mais e mostra "Temperatura 0" (teste real) | A contagem começou em 0 | Comece em 1 |
| O segundo valor impossível seguido é aceito (teste real) | A recusa foi escrita com `if`, que pergunta de novo uma vez só | Troque o `if` da recusa por `while` |
| O total é só o valor da última volta (teste real) | O total é zerado dentro do laço | Crie o total antes do laço |
| O total aparece em toda volta (teste real) | O `Console.WriteLine` do total ficou dentro das chaves | Leve a linha para depois da `}` |
| A média aparece como `NaN` (teste real) | O programa dividiu 0 por 0: não havia leituras. `NaN` quer dizer "não é um número" | Pergunte antes se há leituras |
| `71.5` é recusado, e `7.5` vira 75 (teste real) | No Windows em português, a casa decimal é com **vírgula** | Digite `71,5` |

## 12. Onde isso aparece na indústria

- **Contadores de produção:** a máquina soma 1 a cada peça. É um contador.
- **Medidores de energia e de água:** somam o consumo de cada período. São acumuladores.
- **Relatórios de turno:** mostram a média, a máxima e a mínima de uma medida. A máxima indica se a máquina chegou perto do limite; a média sozinha pode esconder isso.
- **Telas que só aceitam valores possíveis:** um valor impossível que entra na conta estraga o relatório inteiro.

## 13. Resumo

- Sei antes quantas vezes? **Sim:** `for`. **Não:** `while`.
- O `for` junta as três peças numa linha: `for (valor de antes; pergunta; mudança)`.
- `x++` soma 1; `x--` tira 1.
- O **contador** soma 1. O **acumulador** soma o valor.
- O que precisa ser lembrado nasce **antes** do laço. O que é novo em cada volta nasce **dentro**.
- A média é calculada **depois** do laço. Com inteiros, use `.0`.
- Para o maior valor, comece com o menor possível e troque quando aparecer um maior.
- Um `while` dentro do `for` repete a mesma leitura até o valor fazer sentido.

## 14. Palavras novas

| Palavra | O que é |
|---|---|
| `for` | O laço usado quando se sabe antes quantas vezes repetir |
| `x++` e `x--` | Somar 1 e tirar 1 |
| Contador | A variável que soma 1 cada vez que algo acontece |
| Acumulador | A variável que soma os valores, um por um |
| Máxima e mínima | O maior e o menor valor de um conjunto de leituras |
| Validar a entrada | Conferir se o valor digitado é possível antes de usar |
| `NaN` | "Não é um número": o resultado de dividir 0 por 0 com `double` |

## 15. Verifique o que aprendeu

1. Para cada caso, `for` ou `while`? (a) ler as notas de 3 juízes; (b) perguntar o palpite até acertar; (c) mostrar os meses do ano.
2. Quantas voltas dá `for (int jogo = 1; jogo < 4; jogo++)`?
3. Escreva a primeira linha de um `for` que conta de 10 até 1.
4. No exemplo dos gols do craque, qual variável é o contador e qual é o acumulador?
5. Se os gols forem 0, 5, 0 e 0, quanto valem `jogosComGol` e `total` no fim?
6. Por que a média é calculada depois do laço?
7. O que aparece se o `total` for zerado dentro do laço?
8. No salto em distância, o que acontece se `melhor` começar com 10?
9. Nas notas do skate, por que `nota` começa com -1, e não com 0?
10. O juiz 2 digitou 12 e depois 9. Quantas vezes o programa perguntou no total, com 3 juízes? Qual desses números ficou fora da média?
