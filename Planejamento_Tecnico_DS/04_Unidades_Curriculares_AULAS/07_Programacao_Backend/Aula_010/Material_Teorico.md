# Aula 10 — Material teórico: perguntas para a lista

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console e do Visual Studio são as reais.

## 1. Onde paramos: um `foreach` para cada pergunta

A lista já guarda tudo: prensas, tornos, ordens. Mas, para cada pergunta, você escreveu um `foreach` novo. Olhe três deles, lado a lado:

<img src="img/tres_foreach.png" alt="Três blocos de código com o mesmo esqueleto de foreach. Em amarelo, só o que muda: jogador.Gols maior que 3 e WriteLine; jogador.Gols igual a 0 e b = b + 1; c = c + jogador.Gols" width="620">

O esqueleto se repete. O que muda é a **pergunta** e o que se faz com a resposta. Hoje, você escreve só a pergunta.

## 2. A mesma pergunta para cada um

Imagine as cartas dos jogadores na mesa. "Separe quem fez mais de 3 gols." Você olha uma carta, pergunta "fez mais de 3?", e ela vai para o lado ou fica. Depois, a próxima. É **a mesma pergunta**, uma carta por vez.

<img src="img/pergunta_a_cada_um.png" alt="Seis cartas: Bia, Caio, Duda, Rafa, Iara e Téo. Embaixo de cada uma, a pergunta Gols maior que 3. Bia, Rafa e Iara respondem sim e aparecem na lista nova. As outras ficam apagadas" width="600">

Em C\#, isso é o **`Where`** (em inglês, "onde"):

```csharp
List<Jogador> artilheiros = campeonato.Where(jogador => jogador.Gols > 3).ToList();
```

O `foreach`, o `if` e o `Add` continuam existindo, dentro do `Where`. Alguém já escreveu para você.

## 3. Como ler a seta

<img src="img/ler_a_seta.png" alt="jogador seta jogador.Gols maior que 3. Antes da seta: para cada jogador. Depois da seta: eu pergunto, fez mais de 3 gols? O nome antes da seta é você quem dá" width="520">

Leia em voz alta: **"para cada jogador, eu pergunto: fez mais de 3 gols?"**.

- **Antes da seta** (`=>`): o nome de cada item, um por vez. É o mesmo papel do `jogador` no `foreach (Jogador jogador in ...)`.
- **Depois da seta**: o que você quer saber dele.

Esse pedaço com a seta se chama **expressão lambda**. Muita gente usa uma letra só (`j => j.Gols > 3`). Funciona igual. Nesta turma, use o nome inteiro: quem lê depois agradece.

## 4. A resposta é uma lista nova

Execute este programa inteiro:

<!-- programa: lista_nova -->
```csharp
List<int> pontos = new List<int>();
pontos.Add(12);
pontos.Add(3);
pontos.Add(20);
pontos.Add(8);

List<int> altos = pontos.Where(ponto => ponto > 10).ToList();

foreach (int ponto in altos)
{
    Console.WriteLine(ponto);
}

Console.WriteLine($"Altos: {altos.Count}. No total: {pontos.Count}");
```

```text
12
20
Altos: 2. No total: 4
```

A lista `pontos` continua com quatro. **Perguntar não muda a lista.**

O **`ToList()`** fecha a resposta: "agora me dê uma lista". Sem ele, você tem só a pergunta escrita, e o C# não deixa guardar uma pergunta no lugar de uma lista:

<img src="img/vs_sem_tolist.png" alt="Visual Studio. 1: a linha campeonato.Where, sem o ToList, sublinhada em vermelho. 2: na Lista de Erros, CS0266, não é possível converter implicitamente tipo IEnumerable de Jogador em List de Jogador" width="620">

Em `1`, a linha sem o `ToList()`. Em `2`, a mensagem: `IEnumerable` é a pergunta; `List` é a lista.

> **Regra da aula:** a resposta é uma **lista**? Termine com `ToList()`. A resposta é um **número**? Não precisa.

## 5. Contar e somar

```csharp
int semGol = campeonato.Count(jogador => jogador.Gols == 0);
int gols = campeonato.Sum(jogador => jogador.Gols);
```

| Comando | A pergunta | Depois da seta |
|---|---|---|
| `Count` | "quantos respondem **sim**?" | uma comparação: `jogador.Gols == 0` |
| `Sum` | "quanto dá, somando **o que** de cada um?" | o dado: `jogador.Gols` |

Repare: `campeonato.Count`, sem parênteses, é a propriedade que você já usava, com o total da lista. `campeonato.Count(...)`, com a pergunta, conta só quem responde sim.

Dá para juntar duas perguntas com `&&`, como no `if`:

```csharp
int verdes = campeonato.Count(jogador => jogador.Time == "Verde" && jogador.Gols > 0);
```

## 6. Pôr em fila

```csharp
List<Jogador> fila = campeonato.OrderByDescending(jogador => jogador.Gols).ToList();
```

- **`OrderByDescending`**: do **maior** para o menor. É o de ranking.
- **`OrderBy`**: do **menor** para o maior. Com texto, é a ordem alfabética.

Depois da seta vai **o dado que decide a ordem**, sem comparação. A fila também é uma lista nova: a original fica na ordem em que estava.

## 7. Um gesto em cada linha

"Quem fez mais de 3 gols, do maior para o menor?" São dois gestos. Um recebe o que o outro entregou:

```csharp
List<Jogador> artilheiros = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .ToList();
```

- Com dois gestos ou mais, **um em cada linha**, começando pelo ponto.
- O ponto e vírgula fica **só no fim**.
- Leia de cima para baixo: "do campeonato, separe…, ponha em fila…, me dê a lista".

A ordem importa: primeiro separar, depois arrumar. É o que você fez com as cartas.

## 8. Fazer montes

"Quantos gols fez **cada** time?" Quando a pergunta tem a palavra **cada**, faça montes. É o **`GroupBy`** ("agrupe por"):

<img src="img/montes.png" alt="Três montes, com o título Key: Azul, Key: Verde e Key: Laranja. Em cada um, quatro cartas, a soma dos gols, 13, 9 e 12, e a contagem, 4 cartas" width="600">

```csharp
foreach (var monte in campeonato.GroupBy(jogador => jogador.Time))
{
    Console.WriteLine($"{monte.Key}: {monte.Sum(jogador => jogador.Gols)} gols");
}
```

- O `foreach` agora passa **de monte em monte**, não de jogador em jogador.
- **`monte.Key`** é o que as cartas do monte têm em comum: aqui, o nome do time.
- Cada monte aceita as mesmas perguntas: `monte.Sum(...)`, `monte.Count(...)`. Para contar o monte inteiro, `monte.Count()`, com os parênteses vazios.

**E o `var`?** O tipo do monte é `IGrouping<string, Jogador>`. O `var` diz ao C#: "você sabe o tipo, escreva por mim". O tipo existe e não muda depois.

> **Regra da aula:** `var` só quando o nome do tipo é comprido demais, como aqui, ou quando **não existe**, como na próxima seção. No resto, escreva o tipo: ele conta ao leitor o que tem na variável.

## 9. Só o que interessa: o tipo anônimo

O mural da quadra quer nome e gols. Time e faltas não interessam. Você **copia** só esses dois dados com o **`Select`** ("selecione"):

<img src="img/so_o_que_interessa.png" alt="À esquerda, a carta inteira do Jogador: Nome Bia, Time Azul, Gols 7, Faltas 1. Nome e Gols estão em amarelo. Uma seta com new, chaves, jogador.Nome, jogador.Gols leva à ficha sem nome de classe, com Nome Bia e Gols 7: tipo anônimo" width="600">

```csharp
var mural = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .Select(jogador => new { jogador.Nome, jogador.Gols })
    .ToList();
```

Olhe o `new`: **não tem nome de classe** depois dele. O C# cria na hora um tipo com dois dados, `Nome` e `Gols`. Como ninguém deu um nome a ele, chama-se **tipo anônimo**. E, sem nome, só dá para guardar com `var`.

Veja o caminho inteiro:

<img src="img/linha_de_montagem.png" alt="Cinco passos, de cima para baixo: campeonato, 12 cartas; Where separa quatro; OrderByDescending põe Bia, Nina, Iara e Rafa em fila; Select copia só nome e gols; ToList fecha a lista com 4 linhas" width="560">

Três cuidados:

1. **Conta precisa de nome.** `new { jogador.Nome, Saldo = jogador.Gols - jogador.Faltas }`. Sem o `Saldo =`, o C# não sabe como chamar o dado.
2. **O que não foi copiado não existe.** Pedir `linha.Time` não compila:

<img src="img/vs_mural_pede_time.png" alt="Lista de Erros do Visual Studio: CS1061, anonymous type string Nome, int Gols não contém uma definição para Time" width="620">

3. **É só para ler.** Ninguém muda o `Gols` de uma linha do mural. O tipo anônimo guarda dados e não faz nada: não tem métodos seus.

## 10. A classe de dentro

A súmula do jogo guarda cada gol: quem fez e em que minuto. Só a `Partida` precisa saber o que é um gol. Então a classe `Gol` pode morar **dentro** dela:

```csharp
public class Partida
{
    private List<Gol> gols = new List<Gol>();

    public void MarcarGol(string jogador, int minuto)
    {
        gols.Add(new Gol(jogador, minuto));
    }

    private class Gol   // a classe de dentro: só a Partida usa
    {
        public string Jogador { get; private set; }
        public int Minuto { get; private set; }

        public Gol(string jogador, int minuto)
        {
            Jogador = jogador;
            Minuto = minuto;
        }
    }
}
```

É uma **classe aninhada** (o Plano de Curso chama de classe **interna**). Com `private`, o resto do programa nem sabe que ela existe. Quem tenta usar de fora recebe o `CS0122`: "é inacessível devido ao seu nível de proteção".

O programa inteiro, com a tela, está em `Codigo_Fonte/Exemplo_SumulaDoJogo`:

```text
Azul x Verde
- 8 min, Bia
- 15 min, Iara
- 31 min, Bia
```

**Use pouco.** Se mais alguém precisar do `Gol`, ele ganha um arquivo só dele.

## 11. Três lugares para uma classe

<img src="img/tres_lugares.png" alt="Três quadros. Com nome, num arquivo só dela: o programa inteiro usa. De dentro, classe aninhada: só a classe de fora usa. Sem nome, tipo anônimo: só esta consulta usa" width="620">

A pergunta para decidir: **quem precisa usar?**

- O programa inteiro → classe com nome, num arquivo só dela. É o caso de quase todas.
- Só uma classe → aninhada, com `private`.
- Só esta consulta → tipo anônimo.

> **Em outras linguagens.** Java tem a **classe** anônima, que é diferente: uma classe sem nome, escrita na hora, que **faz** coisas e cumpre um contrato. O tipo anônimo do C\# só **guarda** dados. Você não precisa decorar; só não se assuste se ler sobre isso num livro de Java.

## 12. Do campeonato para a oficina

O projeto `Codigo_Fonte/Exemplo_QuemPassouDoLimite` faz a mesma pergunta dos dois jeitos, com `foreach` e com `Where`:

```csharp
List<Prensa> quentes = prensas.Where(prensa => prensa.Leitura > prensa.Limite).ToList();
List<Prensa> daPior = quentes.OrderByDescending(prensa => prensa.CalcularExcesso()).ToList();
```

```text
Com foreach: 3 acima do limite
Com LINQ: 3 acima do limite
- PRENSA-08: 20 °C acima
- PRENSA-02: 6 °C acima
- PRENSA-11: 3 °C acima
De antes de 2016: 2
```

Repare na segunda linha: depois da seta também pode ir um **método** do objeto.

| No campeonato | Na oficina |
|---|---|
| Separar quem fez mais de 3 gols | Separar as ordens que não foram concluídas |
| Do artilheiro para o último | Da ordem mais demorada para a mais rápida |
| Somar os gols | Somar os minutos que faltam |
| Contar quem não fez gol | Contar as ordens que ninguém pegou |
| Um monte para cada time | Um monte para cada técnico |
| O mural: nome e gols | O mural: número, máquina e minutos |

## 13. Código limpo: qual `foreach` sai e qual fica?

| O `foreach` serve para… | O que fazer |
|---|---|
| contar, somar, separar ou arrumar | Trocar pela pergunta: `Count`, `Sum`, `Where`, `OrderBy` |
| **fazer** algo com cada um: mostrar na tela, registrar, avisar | Deixar. É para isso que ele existe |

E três cuidados com a consulta:

- **Dê nome à resposta.** `pendentes` diz mais do que `lista2`.
- **Não repita a pergunta.** Três respostas precisam das ordens pendentes? Pergunte uma vez, guarde e use a lista três vezes.
- **Ficou difícil de ler em voz alta?** Quebre em duas consultas. Menos linhas não é o objetivo. Entender rápido é.

## 14. Outras perguntas prontas

Testadas com as 12 cartas do campeonato:

| Comando | A pergunta | Exemplo | Resposta |
|---|---|---|---|
| `Any` | Alguém…? | `campeonato.Any(jogador => jogador.Gols > 6)` | `True` |
| `All` | Todos…? | `campeonato.All(jogador => jogador.Faltas > 0)` | `False` |
| `Max` | Qual é o maior? | `campeonato.Max(jogador => jogador.Gols)` | `7` |
| `Average` | Qual é a média? | `campeonato.Average(jogador => jogador.Faltas)` | `1,75` |
| `First` | Quem é o primeiro? | `artilheiros.First().Nome`, com a fila da seção 7 | `Bia` |
| `Take` | Quem são os primeiros? | `artilheiros.Take(3).ToList()` | Bia, Nina e Iara |

**Cuidado com o `First`:** numa lista vazia, ele para o programa com `Sequence contains no elements`. Antes, pergunte se há alguém, com `Any()`.

Esse conjunto de comandos se chama **LINQ** (lê-se "linque").

## 15. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS0266`: não é possível converter `IEnumerable<...>` em `List<...>` | Faltou o `ToList()` | Feche a consulta com `.ToList()` |
| `CS0428`: não é possível converter o grupo de métodos `ToList` | Faltaram os parênteses | `.ToList()` |
| `CS0103`: o nome `Gols` não existe no contexto atual | Escrevi a pergunta sem dizer **de quem** | `jogador => jogador.Gols > 3` |
| `CS0029` e `CS1662`: `int` em `bool` | No `Where` ou no `Count`, faltou a comparação | `jogador.Gols > 3`, e não só `jogador.Gols` |
| `CS1022`: definição de namespace ou tipo, ou final do arquivo esperado | Pus ponto e vírgula no meio da consulta | Só um, no fim |
| `CS0272`: o acessador set é inacessível | Um `=` só, no lugar de `==` | `jogador.Gols == 0` |
| `CS0029`: `IEnumerable<...>` em `int` | Queria um número e usei `Where` | `Count` |
| `CS1061`: `IGrouping` não contém uma definição para `Time` | Pedi ao monte um dado da carta | `monte.Key` |
| `CS1503`: grupo de métodos em `object?` | Num monte, escrevi `Count` sem parênteses | `monte.Count()` |
| `CS0746`: declarador de membro de tipo anônimo inválido | Uma conta ou um método sem nome, dentro do `new { }` | `Minutos = ordem.CalcularMinutos()` |
| `CS1061`: `<anonymous type...>` não contém uma definição | Pedi um dado que não copiei | Ponha o dado no `Select` |
| `CS0825`: a palavra-chave contextual `var`… | Escrevi `List<var>` | Só `var` |

## 16. Onde isso aparece na indústria

- **Loja virtual.** "Tênis, até 200 reais, do mais barato para o mais caro" é um `Where` e um `OrderBy`.
- **Painel de fábrica.** Paradas por máquina, peças por turno: são montes, com contagem e soma.
- **Banco de dados.** No segundo semestre, a mesma consulta em C\# vai buscar os dados num banco de verdade. As palavras são quase iguais.
- **O contrato da Aula 9.** A `List` assina `IEnumerable`. O `Where` funciona com tudo o que assina esse contrato. Por isso não importa se a lista é de jogador, de prensa ou de ordem.

## 17. Resumo e palavras novas

- A seta faz **a mesma pergunta para cada item**.
- Perguntar não muda a lista.
- A resposta é uma lista? `ToList()` no fim.
- Um gesto em cada linha, e um ponto e vírgula só.
- A pergunta tem a palavra "cada"? Faça montes.
- `new { }` copia só o que interessa.
- Quem precisa usar a classe? Isso diz onde ela mora.

| O gesto | O comando | A resposta |
|---|---|---|
| Separar | `Where` | lista |
| Pôr em fila | `OrderBy`, `OrderByDescending` | lista |
| Copiar só o que interessa | `Select` | lista |
| Contar | `Count` | número |
| Somar | `Sum` | número |
| Fazer montes | `GroupBy` | montes, cada um com o seu `Key` |

| Palavra | O que quer dizer |
|---|---|
| Consulta | Uma pergunta para a lista, escrita no programa |
| Expressão lambda | O pedaço com a seta: "para cada um, eu quero saber…" |
| LINQ | O conjunto de comandos de consulta do C\# |
| Tipo anônimo | Dados juntos, criados com `new { }`, sem nome de classe |
| Classe aninhada (interna) | Classe escrita dentro de outra |

## 18. Verifique o que aprendeu

Leia o programa. É uma corrida de rua de 5 km, com duas equipes:

<!-- programa: corrida -->
```csharp
List<Corredor> corrida = new List<Corredor>();
corrida.Add(new Corredor("Bento", "Praça", 31));
corrida.Add(new Corredor("Alice", "Lago", 27));
corrida.Add(new Corredor("Ravi", "Praça", 24));
corrida.Add(new Corredor("Sofia", "Lago", 35));
corrida.Add(new Corredor("Enzo", "Praça", 29));

List<Corredor> rapidos = corrida
    .Where(corredor => corredor.Minutos < 30)
    .OrderBy(corredor => corredor.Minutos)
    .ToList();

foreach (Corredor corredor in rapidos)
{
    Console.WriteLine($"{corredor.Nome}: {corredor.Minutos} min");
}

foreach (var monte in corrida.GroupBy(corredor => corredor.Equipe))
{
    Console.WriteLine($"{monte.Key}: {monte.Count()} corredores, {monte.Sum(corredor => corredor.Minutos)} min");
}

var placa = rapidos
    .Select(corredor => new { corredor.Nome, Folga = 30 - corredor.Minutos })
    .ToList();

foreach (var linha in placa)
{
    Console.WriteLine($"{linha.Nome} chegou {linha.Folga} min antes da meia hora");
}

class Corredor
{
    public string Nome { get; private set; }
    public string Equipe { get; private set; }
    public int Minutos { get; private set; }

    public Corredor(string nome, string equipe, int minutos)
    {
        Nome = nome;
        Equipe = equipe;
        Minutos = minutos;
    }
}
```

1. O que aparece na tela?
2. Leia em voz alta a linha do `Where`. Escreva a frase.
3. Depois dessas consultas, quantos corredores tem a lista `corrida`?
4. Por que foi usado `OrderBy`, e não `OrderByDescending`?
5. Escreva a consulta: quantos corredores da equipe Lago terminaram?
6. Na consulta da pergunta 5, precisa de `ToList()`? Por quê?
7. Dá para mostrar `linha.Equipe` no último `foreach`? Por quê?
8. Por que `Folga` precisa do nome e do sinal de igual, e `corredor.Nome` não?
9. Um colega quer guardar a hora da largada e a da chegada de cada corredor, e só a classe `Corredor` vai usar isso. Onde a classe nova pode morar?
10. Um colega trocou o `foreach` que mostra os rápidos por outra consulta "para ter menos linhas". O que você diria?
