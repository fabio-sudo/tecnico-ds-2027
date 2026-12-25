# Aula 1 — Material teórico: dos vetores soltos à ficha

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console são as reais.

## 1. De Lógica para o Back-End

Em Lógica você está construindo o Monitor de Turno: um programa que lê dados, faz contas e mostra o resultado. Tudo o que você aprendeu lá continua valendo: variável, `if`, `for`, vetor, `Console.WriteLine`, Visual Studio e Git.

**Back-end** é a parte do sistema que o usuário não vê: ela guarda os dados, confere as regras e responde aos pedidos. No aplicativo de um jogo, o que você vê na tela é o *front-end*. Quem sabe o seu nível, os seus itens e quem ganhou a partida é o *back-end*.

O caminho desta unidade:

| Quando | O que você constrói |
|---|---|
| Agora | Um programa de console, com os dados bem organizados |
| Depois | Uma API: o programa que responde a outros programas |
| Depois | O banco de dados: o que fica guardado quando o programa fecha |
| No fim | Um painel, com testes e segurança |

Hoje é o primeiro passo: **guardar junto o que pertence à mesma pessoa ou à mesma máquina**.

## 2. Três vetores, uma pessoa

Este é um time guardado do jeito que você já conhece: três vetores.

```csharp
string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
```

A Ana está na posição 0 dos três. **Só a posição liga uma coisa à outra.** Se alguém mexer em um vetor sozinho, a ligação se perde.

Foi o que aconteceu aqui: alguém organizou só os gols, do maior para o menor.

<img src="img/vetores_soltos.png" alt="Antes, cada linha é uma pessoa. Depois de organizar só os gols, Ana, Bia e Duda ficam com os gols errados" width="560">

#### A tela (execução real do projeto `Codigo_Fonte/Exemplo_SoOsGolsMudaram`)

```text
10 - Ana: 9 gols
4 - Bia: 7 gols
8 - Caio: 5 gols
11 - Duda: 3 gols
Total: 24 gols
```

Três coisas perigosas:

- o programa **não avisa**: para ele, está tudo certo;
- o **total continua 24**: quem confere só o total não percebe;
- a Duda, artilheira do time, virou a última. **O erro parece verdade.**

## 3. A ideia: uma ficha para cada um

No papel, ninguém guarda os nomes numa gaveta e os gols em outra. Usa uma **ficha**: tudo da Ana na ficha da Ana.

<img src="img/modelo_e_fichas.png" alt="À esquerda, a ficha em branco: a classe Jogador. À direita, duas fichas preenchidas: os objetos ana e bia" width="600">

Em programação, essas ideias têm nome:

| No papel | No código | Exemplo |
|---|---|---|
| O **modelo** da ficha, em branco | **Classe** | `Jogador` |
| Uma **ficha preenchida** | **Objeto** | `ana`, `bia` |
| Um **campo** da ficha | **Atributo** | `Nome`, `Camisa`, `Gols` |

Existe **um** modelo e **quantas fichas você quiser**.

**Programação orientada a objetos** é organizar o programa assim: em objetos, cada um cuidando dos seus dados. A partir da Aula 2, o objeto também vai *saber fazer* coisas.

> Você já preencheu fichas assim hoje: o perfil de um jogo, o cadastro numa rede social, a matrícula da escola. A tela em branco é a classe. O **seu** cadastro é um objeto.

## 4. Escrever o modelo: a classe

```csharp
class Jogador
{
    public string Nome = "";
    public int Camisa;
    public int Gols;
}
```

<img src="img/partes_da_classe.png" alt="As partes da classe: o nome, no singular e com maiúscula, e os atributos, cada um com o seu tipo" width="600">

- `class Jogador`: "este é o modelo da ficha Jogador". O nome fica **no singular** e começa com **maiúscula**.
- Cada linha de dentro é um **atributo**: o tipo, o nome e o ponto e vírgula.
- `public` quer dizer que o resto do programa pode usar aquele campo. Hoje escrevemos `public` em todos. Na Aula 3, a ficha aprende a se proteger.
- `= ""` faz o texto começar vazio. O número já começa com 0 sozinho.

A classe **não tem os dados de ninguém**. Ela só diz quais campos existem.

## 5. Onde a classe fica

Por enquanto, tudo fica no `Program.cs`, nesta ordem:

```text
1. o programa: criar as fichas, percorrer, mostrar
2. a classe, no fim do arquivo
```

Se a classe vier antes, o Visual Studio reclama (erro CS8803). A partir da Aula 4, cada classe ganha o seu próprio arquivo.

## 6. Criar a ficha: `new`

```csharp
Jogador ana = new Jogador();
```

Leia da direita para a esquerda:

- `new Jogador()`: pegue uma ficha **nova**, em branco, do modelo `Jogador`;
- `ana =`: chame essa ficha de `ana`;
- o `Jogador` do começo é o **tipo** da variável, como `int` ou `string`. A classe que você escreveu virou um tipo novo.

> **Só o `new` cria uma ficha.** Uma linha com `new`, uma ficha. Três linhas com `new`, três fichas.

## 7. O ponto escolhe o campo

```csharp
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;
```

<img src="img/codigo_preenche_a_ficha.png" alt="Cada linha do código preenche um campo da ficha da Ana" width="580">

`ana.Nome` se lê "**da ficha ana, o Nome**". O ponto vale para guardar e para ler:

```csharp
Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
```

```text
10 - Ana: 7 gols
```

### Exemplo resolvido — Duas fichas (projeto `Codigo_Fonte/Exemplo_DuasFichas`)

```csharp
Jogador ana = new Jogador();
ana.Nome = "Ana";
ana.Camisa = 10;
ana.Gols = 7;

Jogador bia = new Jogador();
bia.Nome = "Bia";
bia.Camisa = 4;
bia.Gols = 3;

ana.Gols = ana.Gols + 1;   // a Ana fez mais um gol

Console.WriteLine($"{ana.Camisa} - {ana.Nome}: {ana.Gols} gols");
Console.WriteLine($"{bia.Camisa} - {bia.Nome}: {bia.Gols} gols");
```

#### A tela (execução real)

```text
10 - Ana: 8 gols
4 - Bia: 3 gols
```

A classe foi escrita **uma vez** e usada **duas**. O gol da Ana não mexe na Bia: cada objeto tem os seus dados.

## 8. A ficha em branco e o campo novo

O que há numa ficha que ninguém preencheu? Projeto `Codigo_Fonte/Exemplo_FichaEmBranco`:

```csharp
Jogador novo = new Jogador();
Console.WriteLine($"Nome: [{novo.Nome}] Camisa: {novo.Camisa} Gols: {novo.Gols}");
```

```text
Nome: [] Camisa: 0 Gols: 0
```

O texto está vazio, e os números são 0. O programa **não sabe** se o 0 é de verdade ou se alguém esqueceu de preencher. Por isso confira a tela sempre que criar uma ficha.

**Precisa de um dado a mais?** Escreva o atributo **uma vez**, no modelo:

```csharp
public string Posicao = "";
```

Todas as fichas ganham o campo. Depois é só preencher.

## 9. Um vetor de fichas

O vetor continua útil. A diferença é o que ele guarda: antes, um dado solto; agora, **a ficha inteira**.

```csharp
Jogador[] time = { ana, bia, caio, duda };
```

<img src="img/vetor_de_fichas.png" alt="O vetor time tem quatro posições, e cada uma guarda uma ficha inteira" width="620">

O `for` é o de sempre. Primeiro a posição, depois o ponto:

```csharp
for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine($"{time[i].Camisa} - {time[i].Nome}: {time[i].Gols} gols");
}
```

`time[i].Nome` se lê "**da ficha que está na posição i, o Nome**".

#### A tela (execução real do projeto `Codigo_Fonte/Exemplo_TimeDeFichas`)

```text
10 - Ana: 7 gols
4 - Bia: 3 gols
8 - Caio: 5 gols
11 - Duda: 9 gols
```

O contador e o acumulador também continuam iguais:

```csharp
if (time[i].Gols >= 5)
{
    contador = contador + 1;
}
```

## 10. A ficha muda de lugar inteira

E se alguém organizar o time pelos gols agora? A ficha vai **inteira** para a posição nova.

<img src="img/troca_de_lugar.png" alt="Antes: Ana na posição 0 e Duda na 1. Depois da troca, as fichas mudam de lugar inteiras" width="580">

O nome, a camisa e os gols vão juntos, porque estão na mesma ficha. **O defeito da seção 2 não acontece mais.**

## 11. Ver a ficha por dentro

O depurador, que você usa desde a Aula 7 de Lógica, mostra a ficha aberta. Com o programa parado, na janela **Locais**, clique na setinha ao lado do nome do objeto.

<img src="img/vs_ficha_da_ana.png" alt="Janela Locais do Visual Studio: o objeto ana, do tipo Jogador, com Camisa 10, Gols 7 e Nome Ana" width="520">

1. `ana` é uma variável do tipo `Jogador`.
2. Dentro dela estão os três atributos, com os valores.

## 12. De quem é este dado?

Antes de escrever uma classe, decida **que dados ela guarda**. A pergunta é sempre a mesma: **"de quem é este dado?"**

Exemplo com um jogo de futebol:

| Dado | Do jogador | Da partida | Por quê |
|---|---|---|---|
| Número da camisa | X | | É da pessoa: vale em todas as partidas |
| Data do jogo | | X | É do jogo: a mesma para todo mundo |
| Estádio | | X | Mudou o jogo, mudou o estádio |
| Altura | X | | É da pessoa |

Dois testes rápidos:

- **Se eu apagar a ficha, o dado ainda faz sentido?** Sem a partida, a data do jogo não quer dizer nada. Então ela é da partida.
- **O mesmo nome pode ser de duas fichas.** O *status* do jogador é "titular" ou "reserva". O *status* da partida é "marcada" ou "encerrada". São dados diferentes, cada um na sua ficha.

## 13. A oficina

A oficina da Metalúrgica Horizonte tem o mesmo problema do time. Alguém organizou só a coluna dos limites:

<img src="Atividades/img/planilha_maquinas.png" alt="Planilha com três prensas: limites 70, 80 e 95, status Operando, Em manutenção e Operando" width="430">

A placa presa na máquina diz outra coisa. No desafio (AT05), você descobre quais limites estão errados e refaz o cadastro com uma classe `Maquina`.

**Os mesmos passos do time servem para a oficina:**

| No treino | Na oficina |
|---|---|
| `class Jogador` | `class Maquina` |
| `Nome`, `Camisa`, `Gols` | `Nome`, `LimiteDeTemperatura`, `Status` |
| `ana`, `bia`, `caio` | `prensa02`, `prensa05`, `prensa08` |
| `Jogador[] time` | `Maquina[] maquinas` |
| `time[i].Gols` | `maquinas[i].LimiteDeTemperatura` |

## 14. Que dados guardar sobre uma pessoa?

Criar um campo é fácil. Por isso é preciso pensar antes: **o programa precisa deste dado para funcionar?**

Na ficha de um time da escola, nome, camisa e gols fazem sentido. CPF, endereço e religião, não. Guardar o que não precisa é um risco para a pessoa e para quem guarda.

No Brasil, isso é lei. A **LGPD**, Lei Geral de Proteção de Dados (Lei nº 13.709/2018), pede que se use só o mínimo necessário para o objetivo: é o princípio da **necessidade** (art. 6º, III).

## 15. Erros comuns

Todos foram testados. A mensagem é a que aparece no Visual Studio.

| O que você fez | O que aparece | Como resolver |
|---|---|---|
| Executou só com a classe | CS5001: `Programa não contém um método "Main" estático adequado para um ponto de entrada` | Escreva pelo menos uma linha de programa acima da classe |
| Escreveu a classe no começo do arquivo | CS8803: `As instruções de nível superior precisam preceder as declarações de namespace e de tipo.` | Leve a classe para o fim |
| Esqueceu o `public` | CS0122: `"Jogador.Nome" é inacessível devido ao seu nível de proteção` | Escreva `public` antes do tipo |
| `Jogador ana;`, sem o `new` | CS0165: `Uso de variável local não atribuída "ana"` | `Jogador ana = new Jogador();` |
| `new Jogador;`, sem os parênteses | CS1526: `Uma expressão new requer uma lista de argumentos ou (), [] ou {}` | `new Jogador();` |
| `Jogador.Nome = "Ana";` | CS0120: `Uma referência de objeto é necessária para o campo...` | O dado é da ficha, e não do modelo: `ana.Nome` |
| `ana.nome`, com minúscula | CS1061: `‘Jogador’ não contém uma definição para "nome"...` | Escreva igual ao que está na classe: `ana.Nome` |
| `ana.Camisa = "10";` | CS0029: `Não é possível converter implicitamente tipo "string" em "int"` | Número não tem aspas: `ana.Camisa = 10;` |
| `public string Nome;`, sem o `= ""` | Aviso CS8618. O programa executa | Escreva `= ""` |
| `Console.WriteLine(ana);` | Aparece `Jogador`, e não os dados | Diga o campo: `ana.Nome` |

### O lugar vazio

O projeto `Codigo_Fonte/Exemplo_LugarVazio` tem um vetor com três lugares e só duas fichas. Ele mostra a Ana e a Bia e para:

```text
10 - Ana: 7 gols
4 - Bia: 3 gols
Unhandled exception. System.NullReferenceException: Object reference not set to an instance of an object.
```

<img src="img/vs_lugar_vazio.png" alt="Visual Studio parado na linha 19: a mensagem time[] era null, a linha destacada e a posição 2 do vetor com null" width="560">

1. O Visual Studio diz o que faltou: `time[]` **era `null`**.
2. O programa parou nesta linha.
3. Na janela **Locais**, a posição 2 do vetor está com `null`.

`null` quer dizer "**aqui não tem ficha**". Não dá para ler o nome de uma ficha que não existe. Crie a ficha que falta ou faça o vetor do tamanho certo.

## 16. Onde isso aparece na indústria

- **Cadastro de ativos:** cada máquina da fábrica tem uma ficha com nome, fabricante, limite e data de instalação. Trocar os dados de duas máquinas pode queimar um motor ou machucar alguém.
- **Peças e estoque:** cada peça tem código, descrição e quantidade. São os mesmos campos, com milhares de fichas.
- **Quase todo sistema começa assim:** antes de escrever a primeira tela, a equipe decide quais são as fichas e o que cada uma guarda.

## 17. Resumo e palavras novas

- Dado que é da mesma pessoa ou máquina fica na mesma ficha.
- A classe é o modelo; o objeto é a ficha preenchida.
- `new` cria uma ficha. O ponto escolhe o campo.
- Um vetor de fichas no lugar de vários vetores soltos.
- Campo novo: uma linha no modelo.

| Palavra | O que é |
|---|---|
| Classe | O modelo da ficha: diz quais campos existem |
| Objeto | Uma ficha criada com `new`, com os seus próprios valores |
| Atributo | Um campo da ficha: `Nome`, `Camisa`, `Gols` |
| `new` | Cria um objeto novo |
| `null` | Não há objeto ali |
| Programação orientada a objetos | Organizar o programa em objetos que cuidam dos seus dados |
| Back-end | A parte do sistema que guarda os dados, confere as regras e responde |

## 18. Verifique o que aprendeu

```csharp
Musica primeira = new Musica();
primeira.Titulo = "Aurora";
primeira.Minutos = 3;

Musica segunda = new Musica();
segunda.Titulo = "Maré Alta";
segunda.Minutos = 4;

primeira.Minutos = primeira.Minutos + 1;

Console.WriteLine($"{primeira.Titulo}: {primeira.Minutos} min");
Console.WriteLine($"{segunda.Titulo}: {segunda.Minutos} min");

class Musica
{
    public string Titulo = "";
    public int Minutos;
}
```

1. O que aparece na tela?
2. Qual é a classe? Quais são os objetos?
3. Quais são os atributos? De que tipo é cada um?
4. Quantas fichas foram criadas? Que palavra mostra isso?
5. Como você escreveria um vetor chamado `lista` com as duas músicas?
6. Dentro de um `for` com `i`, como se lê o título da música da posição `i` de `lista`?
7. Você quer guardar também o artista. O que escreve, e onde?
8. `Musica.Titulo = "Aurora";` não funciona. Por quê?
9. "Data da compra" e "nome do cliente": qual é do cliente e qual é da compra?
10. Por que é perigoso organizar só um dos vetores quando os dados estão em três?
