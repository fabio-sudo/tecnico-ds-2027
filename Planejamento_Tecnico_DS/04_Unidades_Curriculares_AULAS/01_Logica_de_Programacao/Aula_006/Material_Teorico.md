# Aula 6 — Material teórico: decisões com if/else, operadores lógicos e tabela-verdade

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapas 2 a 4)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026; as telas do console são as saídas reais, com os valores digitados.

## 1. Retomada

Na Aula 5, você classificou as leituras da prensa P-07 **no papel**, com perguntas de sim ou não feitas em ordem. Também deixou o programa da SA1 num repositório Git, com 3 commits.

Hoje, as perguntas viram **código C#**. Você vai aprender:

- a escrever uma pergunta que o computador responde com **verdadeiro** ou **falso**;
- a juntar duas perguntas com **E** e com **OU**;
- a usar o `if` e o `else` para o programa escolher o que fazer;
- a desenhar a decisão no fluxograma, com o **losango**.

No fim, o programa da SA2 vai dizer se a leitura da P-07 é **CRÍTICO** ou **NÃO CRÍTICO**. A faixa ATENÇÃO (a terceira) entra na Aula 7.

## 2. Perguntas que o computador responde: verdadeiro ou falso

Uma pergunta de sim ou não, no programa, é uma **condição**. O resultado de uma condição é um **valor lógico**: `true` (verdadeiro) ou `false` (falso). Em C#, o tipo desse valor é o `bool`.

Para montar a pergunta, comparamos dois valores com um **operador relacional**:

| Operador | Pergunta | Exemplo no jogo | Se `vidas` vale 3 |
|---|---|---|---|
| `>` | é maior que? | `vidas > 0` | `true` |
| `>=` | é maior ou igual a? | `vidas >= 3` | `true` (3 é igual a 3) |
| `<` | é menor que? | `vidas < 3` | `false` |
| `<=` | é menor ou igual a? | `vidas <= 1` | `false` |
| `==` | é igual a? | `vidas == 0` | `false` |
| `!=` | é diferente de? | `vidas != 0` | `true` |

**Dois cuidados:**

- **`=` não é `==`.** O `=` guarda um valor na variável (atribuição, Aula 4): `vidas = 3;`. O `==` **pergunta** se os valores são iguais: `vidas == 3`.
- **O limite.** `>= 85` **inclui** o 85. `> 85` **não inclui**. É no valor exato do limite que mais acontecem erros (Aula 5, seção 11).

## 3. Juntando perguntas: E, OU, NÃO

Muitas regras têm duas condições. Para juntá-las, usamos um **operador lógico**:

| Operador | Nome | O resultado é verdadeiro quando... | Exemplo |
|---|---|---|---|
| `&&` | E | as **duas** condições são verdadeiras | passa de fase quem tem `moedas >= 100 && energia > 0` |
| `\|\|` | OU | **pelo menos uma** das condições é verdadeira | é expulso quem tem `amarelos >= 2 \|\| vermelhos >= 1` |
| `!` | NÃO | a condição é falsa (inverte o resultado) | `!(vidas == 0)`: "não acabaram as vidas" |

**Como escolher entre E e OU?** Leia a regra em voz alta:

- "tem 100 moedas **e** ainda tem energia": as duas precisam acontecer → `&&`;
- "2 amarelos **ou** 1 vermelho": basta uma → `||`.

No teclado, a barra vertical `|` fica na tecla ao lado do `Z` (com **Shift**) na maioria dos teclados ABNT2. São **duas** barras: `||`.

## 4. A tabela-verdade

A **tabela-verdade** mostra o resultado de um operador lógico para todas as combinações possíveis. Com duas condições (A e B), são 4 linhas.

| A | B | A `&&` B (E) | A `\|\|` B (OU) |
|---|---|---|---|
| V | V | **V** | **V** |
| V | F | F | **V** |
| F | V | F | **V** |
| F | F | F | F |

| A | `!`A (NÃO) |
|---|---|
| V | F |
| F | V |

Para lembrar:

- o **E** só dá V na primeira linha (as duas verdadeiras);
- o **OU** só dá F na última linha (as duas falsas).

**Exemplo com o futsal** (regra simplificada da escola fictícia): o jogador é expulso com 2 amarelos OU 1 vermelho.

| Amarelos ≥ 2? | Vermelhos ≥ 1? | Expulso? (OU) | Exemplo |
|---|---|---|---|
| V | V | V | 2 amarelos e 1 vermelho |
| V | F | V | 2 amarelos, nenhum vermelho |
| F | V | V | 0 amarelos e 1 vermelho |
| F | F | F | 1 amarelo, nenhum vermelho |

## 5. `if`: fazer algo só quando a condição é verdadeira

O `if` ("se") executa um bloco de comandos **só quando** a condição é verdadeira. Quando ela é falsa, o programa pula o bloco e continua. Essa é a **decisão simples**.

```csharp
if (energia <= 25)
{
    Console.WriteLine("Aviso: procure um item de cura!");
}
```

Como se lê:

- a condição fica **entre parênteses**, logo depois do `if`;
- os comandos que dependem da condição ficam **entre chaves** `{ }`;
- **não** há ponto e vírgula depois do `)` do `if`.

## 6. `if/else`: escolher um entre dois caminhos

O `else` ("senão") traz o caminho de quando a condição é **falsa**. O programa executa **um** dos dois blocos, nunca os dois. Essa é a **decisão composta**.

```csharp
if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
```

### Exemplo resolvido — A barra de energia (projeto `Codigo_Fonte/Exemplo_BarraDeEnergia`)

É a barra da Aula 5, agora em código. O programa tem os dois tipos de decisão: o aviso é um `if` simples; a cor da barra é um `if/else`.

```csharp
Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

// 1) if simples: o aviso só aparece quando a energia está baixa
if (energia <= 25)
{
    Console.WriteLine("Aviso: procure um item de cura!");
}

// 2) if/else: a barra fica vermelha OU verde, nunca as duas
if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}

Console.WriteLine("Fim da verificação.");
```

Duas execuções reais:

```text
Energia do personagem (0 a 100): 80
Barra: OK (verde)
Fim da verificação.
```

```text
Energia do personagem (0 a 100): 25
Aviso: procure um item de cura!
Barra: PERIGO (vermelha)
Fim da verificação.
```

Com 25, a condição `energia <= 25` é verdadeira (25 é "menor ou igual"). Com 26, ela é falsa e a barra fica verde. A mensagem "Fim da verificação." aparece **sempre**: ela está fora dos dois `if`.

Na Aula 5, a barra tinha uma terceira situação, FIM DE JOGO. Três caminhos pedem uma **decisão encadeada** (`else if`), que é o assunto da Aula 7.

## 7. Exemplo resolvido — Passa de fase? (`&&`)

Projeto `Codigo_Fonte/Exemplo_PassaDeFase`. Regra do jogo: passa de fase quem juntou **pelo menos 100 moedas E ainda tem energia**.

```csharp
Console.Write("Moedas juntadas: ");
int moedas = Convert.ToInt32(Console.ReadLine());
Console.Write("Energia: ");
int energia = Convert.ToInt32(Console.ReadLine());

if (moedas >= 100 && energia > 0)
{
    Console.WriteLine("PASSOU DE FASE!");
}
else
{
    Console.WriteLine("Ainda não: tente de novo.");
}
```

| Moedas | Energia | `moedas >= 100` | `energia > 0` | `&&` | Tela |
|---|---|---|---|---|---|
| 120 | 50 | V | V | V | PASSOU DE FASE! |
| 100 | 1 | V | V | V | PASSOU DE FASE! (os dois limites) |
| 99 | 80 | F | V | F | Ainda não: tente de novo. |
| 150 | 0 | V | F | F | Ainda não: tente de novo. |

Uma execução real:

```text
Moedas juntadas: 150
Energia: 0
Ainda não: tente de novo.
```

Com 150 moedas e energia 0, uma condição é falsa. No **E**, isso basta para o resultado ser falso.

## 8. Exemplo resolvido — O jogador é expulso? (`||`)

Projeto `Codigo_Fonte/Exemplo_CartoesFutsal`. Regra (simplificada para o exemplo): é expulso quem recebeu **2 cartões amarelos OU 1 cartão vermelho**.

```csharp
Console.Write("Cartões amarelos: ");
int amarelos = Convert.ToInt32(Console.ReadLine());
Console.Write("Cartões vermelhos: ");
int vermelhos = Convert.ToInt32(Console.ReadLine());

if (amarelos >= 2 || vermelhos >= 1)
{
    Console.WriteLine("EXPULSO: o jogador sai da quadra.");
}
else
{
    Console.WriteLine("O jogador continua em quadra.");
}
```

Duas execuções reais:

```text
Cartões amarelos: 0
Cartões vermelhos: 1
EXPULSO: o jogador sai da quadra.
```

```text
Cartões amarelos: 1
Cartões vermelhos: 0
O jogador continua em quadra.
```

No **OU**, basta uma condição verdadeira: 1 vermelho já expulsa, mesmo sem amarelo.

## 9. A decisão no fluxograma: o losango

No fluxograma (Aulas 1 e 2), a decisão é o **losango**. Dentro dele vai a **pergunta**, terminada com `?`. Do losango saem **duas setas**, sempre com rótulo: **Sim** e **Não**. Os dois caminhos voltam a se juntar no passo seguinte.

![Os símbolos do fluxograma, agora com o losango da decisão](img/legenda_com_decisao.png)

O fluxograma do "Passa de fase?":

![Fluxograma do exemplo Passa de fase, com o losango e as saídas Sim e Não](img/exemplo_passa_de_fase_diagrama.png)

Compare com o código da seção 7:

- o losango é o `if`; a pergunta do losango é a condição entre parênteses;
- a seta **Sim** leva ao bloco do `if`; a seta **Não** leva ao bloco do `else`;
- o ponto onde as setas se juntam é o que vem **depois** do `if/else`.

Na barra de energia, o primeiro losango é um `if` simples: o caminho do **Não** não faz nada, só segue em frente.

![Fluxograma da barra de energia, com um if simples e um if/else](img/exemplo_barra_de_energia_diagrama.png)

Como desenhar no draw.io: Guia do draw.io, seção 12 (`../Ferramentas/Guia_drawio.pdf`).

## 10. Ler números com casas decimais: `Convert.ToDouble`

As leituras da P-07 têm casas decimais (72,5 °C; 6,8 mm/s). Na Aula 5, você escolheu o tipo `double` para elas. Para ler um `double` do teclado, usamos o `Convert.ToDouble`, do mesmo jeito que o `Convert.ToInt32` da Aula 4:

```csharp
Console.Write("Temperatura do óleo (°C): ");
double temperatura = Convert.ToDouble(Console.ReadLine());
```

**Atenção à vírgula.** No computador configurado em português:

| Onde | Como se escreve 84,9 |
|---|---|
| No código C# | `84.9` (com ponto) |
| Digitando no console | `84,9` (com vírgula) |
| Na tela, quando o programa mostra o número | `84,9` (com vírgula) |

Se você digitar `84.9` com **ponto** no console, o programa entende **849**. Teste real com o programa da SA2: com `84.9` digitado, a tela mostra `Faixa: CRÍTICO`, porque 849 é maior que 85. Com `84,9`, a tela mostra `Faixa: NÃO CRÍTICO`, que é o certo.

## 11. A SA2 hoje: CRÍTICO ou não

A regra das faixas da P-07 (LOG-SA2, seção 9; limites didáticos, **não são norma técnica**):

| Faixa | Quando |
|---|---|
| CRÍTICO | temperatura ≥ 85 °C **ou** vibração ≥ 11 mm/s |
| ATENÇÃO | temperatura ≥ 70 °C **ou** vibração ≥ 7 mm/s |
| NORMAL | nos demais casos |

Hoje, o programa responde **uma** pergunta: a leitura é CRÍTICA? Isso é uma decisão composta (`if/else`), com duas condições ligadas por **OU**:

- temperatura ≥ 85 → em C#, `temperatura >= 85`;
- vibração ≥ 11 → em C#, `vibracao >= 11`;
- basta um dos sensores passar do limite → `||`.

Hoje você vai cumprir três etapas da SA2 (LOG-SA2, seção 13):

| Etapa | O que é | Onde fica |
|---|---|---|
| 2 | Decompor a regra em condições e montar a tabela-verdade | No caderno (AT05, Parte A) |
| 3 | Desenhar o fluxograma com decisões | `SA2_Fluxograma_P07.drawio`, na pasta do repositório da SA1, com um commit (AT05, Parte B) |
| 4 | Implementar a classificação com `if/else` e operadores lógicos | O projeto `SA2_AlertaP07`, na mesma solução da SA1, com outro commit (AT05, Parte C) |

Ao final, o repositório terá **5 commits**: os 3 da Aula 5 e os 2 de hoje. O critério LOG-SA2-CR05 pede pelo menos 4 no fim da SA2.

Na Aula 7, o programa ganha a faixa ATENÇÃO (decisão encadeada), passa a recusar leituras inválidas e é conferido com o teste de mesa e o depurador.

## 12. Dois projetos na mesma solução

Na Aula 5, você versionou a **pasta da solução** `LOG\Aula04\SA1_FechamentoTurno` (a do arquivo `.slnx`). Hoje, o programa da SA2 entra **nessa mesma solução**, como um **segundo projeto**. Assim, o mesmo repositório guarda a SA1 e a SA2, e cada etapa vira um commit.

No Terminal, na pasta da solução (com o Visual Studio **fechado**):

```text
dotnet new console -n SA2_AlertaP07
dotnet sln add SA2_AlertaP07
```

- o primeiro comando cria a pasta `SA2_AlertaP07` com um projeto console novo;
- o segundo coloca esse projeto na solução (o arquivo `.slnx`).

No Visual Studio, a solução passa a mostrar **dois projetos** no Gerenciador de Soluções. O projeto em **negrito** é o **projeto de inicialização**: é ele que roda quando você aperta o botão verde (ou F5). Para rodar a SA2, escolha `SA2_AlertaP07` na lista da barra de ferramentas (Guia do Visual Studio, seção 13).

![A barra de ferramentas e o Gerenciador de Soluções com o projeto SA2_AlertaP07 como projeto de inicialização](../Ferramentas/img/vs_12_projeto_de_inicializacao.png)

## 13. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| Erro CS0029 "Não é possível converter implicitamente tipo "int" em "bool"" na linha do `if` | Usou `=` (atribuição) no lugar de `==` (comparação) | Troque por `==` |
| Aviso CS0642 "Instrução empty possivelmente incorreta", e o bloco do `if` roda **sempre** (teste real: com energia 80, o aviso apareceu) | Ponto e vírgula depois do `)`: `if (energia <= 25);` | Apague o `;` depois do `)` |
| Erro CS8641 "'else' não pode iniciar uma instrução" | Ponto e vírgula depois do `)` de um `if` que tem `else`, ou uma chave `}` faltando antes do `else` | Apague o `;` ou coloque a `}` que falta (conte as chaves `{` e `}`) |
| Só a primeira linha depende do `if` | Esqueceu as chaves `{ }` | Coloque o bloco entre chaves, sempre |
| O valor do limite sai errado (85 dá NÃO CRÍTICO) | Usou `>` no lugar de `>=` | O limite é "maior **ou igual**": `>=` |
| Uma leitura com só um sensor alto sai NÃO CRÍTICO | Usou `&&` no lugar de `\|\|` | "Basta um sensor": `\|\|` |
| 84,9 sai CRÍTICO | Digitou `84.9` com ponto no console | Digite com vírgula: `84,9` |
| `FormatException: The input string '1,5' was not in a correct format.` | Digitou letra, nada, ou um decimal num `Convert.ToInt32` (que só aceita inteiro) | Execute de novo e digite só o número inteiro |
| O botão verde roda a SA1, e não a SA2 | O projeto de inicialização ainda é `SA1_FechamentoTurno` | Escolha `SA2_AlertaP07` na lista da barra de ferramentas |

## 14. Onde isso aparece na indústria

Quase todo sistema de uma fábrica toma decisões a partir de leituras:

- **alarmes de máquina**: se a temperatura ou a vibração passa do limite, o sistema avisa a manutenção (é a SA2);
- **qualidade**: se a medida da peça está fora da tolerância, a peça vai para a inspeção;
- **segurança**: uma prensa só desce se a porta de proteção está fechada **E** o operador apertou os dois botões.

Nos três casos, escolher entre **E** e **OU** muda o comportamento da máquina. Um **OU** trocado por **E** num alarme faz o sistema avisar só quando os dois sensores estão ruins, e deixa passar um problema real. Por isso a regra é conferida com a tabela-verdade e com casos de teste nos valores-limite.

## 15. Resumo

- Uma **condição** é uma pergunta que o programa responde com `true` ou `false` (tipo `bool`).
- Os **operadores relacionais** comparam: `>`, `>=`, `<`, `<=`, `==`, `!=`.
- Os **operadores lógicos** juntam condições: `&&` (E, as duas), `||` (OU, pelo menos uma), `!` (NÃO).
- A **tabela-verdade** mostra todas as combinações: o E só é V com as duas V; o OU só é F com as duas F.
- O **`if`** executa um bloco só quando a condição é verdadeira (decisão **simples**).
- O **`if/else`** escolhe um entre dois blocos (decisão **composta**).
- No fluxograma, a decisão é o **losango**, com as saídas **Sim** e **Não** rotuladas.
- O `Convert.ToDouble` lê números com casas decimais; no console, digite com **vírgula**.

## 16. Palavras novas

| Palavra | O que é |
|---|---|
| Condição | Pergunta que o programa responde com verdadeiro ou falso |
| `bool` | Tipo de dado que guarda `true` ou `false` |
| Operador relacional | Compara dois valores: `>`, `>=`, `<`, `<=`, `==`, `!=` |
| Operador lógico | Junta ou inverte condições: `&&`, `\|\|`, `!` |
| Tabela-verdade | Tabela com o resultado de uma expressão lógica para todas as combinações |
| `if` | "Se": executa um bloco quando a condição é verdadeira |
| `else` | "Senão": o bloco de quando a condição é falsa |
| Decisão simples | Só o `if`, sem `else` |
| Decisão composta | `if` com `else`: um entre dois caminhos |
| Losango | Símbolo da decisão no fluxograma, com saídas Sim e Não |
| Projeto de inicialização | O projeto da solução que roda quando se aperta o botão verde |

## 17. Verifique o que aprendeu

1. Com `vidas = 0`, qual é o resultado de `vidas > 0`? E de `vidas == 0`?
2. Qual é a diferença entre `pontos = 21` e `pontos == 21`?
3. Complete: no `&&`, o resultado só é verdadeiro quando ________; no `||`, só é falso quando ________.
4. Com `moedas = 100` e `energia = 0`, o jogador passa de fase (seção 7)? Por quê?
5. Com `amarelos = 1` e `vermelhos = 0`, o jogador é expulso (seção 8)? Por quê?
6. No programa da barra de energia, com energia 26, quais mensagens aparecem?
7. No fluxograma, o que é escrito nas duas setas que saem do losango?
8. Escreva a condição em C# da faixa CRÍTICO da P-07.
9. Por que, na faixa CRÍTICO, o operador é `||` e não `&&`? Use a leitura 5 (85,0 °C e 2,0 mm/s) para explicar.
10. Ao testar a leitura 4, um colega digitou `84.9` e o programa disse CRÍTICO. O que aconteceu?
