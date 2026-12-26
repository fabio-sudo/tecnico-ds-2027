# Gabarito — Aula 10 (BE-A010) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a010.py testar`).
>
> - Foram testados 60 programas (exemplos, pontos de partida, passos das atividades, soluções, testes e versões com erro). 43 compilaram; 17 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `f915fae`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C#).

---

## 1. AT01 — Três perguntas, três foreach

| Bloco | A pergunta, em português | O que aparece na tela |
|---|---|---|
| A | Quem fez mais de 3 gols? | `A: Bia` e `A: Rafa` |
| B | Quantos não fizeram gol? | `B: 1` |
| C | Quantos gols o time fez? | `C: 13` |

| Pergunta | Resposta |
|---|---|
| 3. O que é igual nos três | O `foreach` que passa por todos, um por vez. Muda a comparação e o que se faz com ela |
| 4. Quantos `foreach` para mais cinco perguntas | **Cinco**, desse jeito |

**Quem escreveu "conta" no bloco C** confundiu contador com acumulador (Aula 10 de Lógica). O B soma **1** por vez. O C soma **os gols** de cada um. A diferença volta hoje como `Count` e `Sum`.

## 2. AT02 — As cartas do campeonato

| Rodada | Resposta |
|---|---|
| 1. Separar | Bia, Rafa, Iara e Nina |
| 2. Em fila | Bia (7), Nina (6), Iara (5) e Rafa (4) |
| 3. Contar | **2:** Caio e Zeca |
| 4. Somar | **34** |
| 5. Montes | Azul **13**, Verde **9**, Laranja **12** |

| Para fechar | Resposta |
|---|---|
| Alguma carta sumiu? Alguma mudou? | **Não** e **não** |
| Que pergunta fizeram para cada carta | "Fez mais de 3 gols?" |
| A mesma para todas? | **Sim** |

**O erro que mais aparece na rodada 1** é incluir Lia e Gil, com 3 gols. "Mais de 3" não inclui o 3: é `>`, e não `>=`.

As doze cartas, para conferir:

| Azul | Verde | Laranja |
|---|---|---|
| Bia: 7 gols, 1 falta | Iara: 5 gols, 1 falta | Nina: 6 gols, 2 faltas |
| Caio: 0 gols, 0 faltas | Téo: 1 gol, 3 faltas | Otto: 2 gols, 4 faltas |
| Duda: 2 gols, 5 faltas | Lia: 3 gols, 0 faltas | Gil: 3 gols, 1 falta |
| Rafa: 4 gols, 2 faltas | Zeca: 0 gols, 2 faltas | Mel: 1 gol, 0 faltas |

## 3. AT03 — As perguntas do campeonato

Solução: `Codigo/AT03_PerguntasDoCampeonato_solucao`.

| Passo | Resposta |
|---|---|
| 1 | **Sim:** Bia, Rafa, Iara e Nina. Ainda sem fila: é a ordem em que entraram na lista |
| 2 | **12.** Perguntar não tira ninguém da lista. O `Where` fez uma lista nova |
| 3, linha 1 | CS0266: queria guardar um `IEnumerable` numa `List`. Com as palavras do aluno: "isso ainda não é uma lista" |
| 3, linha 2 | CS0029 e CS1662: `int` não vira `bool`. "Isso não é pergunta de sim ou não" |
| 4 | **Sim:** 2 e 34. O `Sum` quer saber **o que** somar, e não quem responde sim |
| 4, Verde | **3:** Iara, Téo e Lia |
| 5 | O ponto e vírgula fica só no **fim** (depois do `ToList()`) |

O que o aluno escreve sozinho:

```csharp
int verdes = campeonato.Count(jogador => jogador.Time == "Verde" && jogador.Gols > 0);

List<Jogador> faltosos = campeonato
    .Where(jogador => jogador.Faltas > 2)
    .OrderByDescending(jogador => jogador.Faltas)
    .ToList();
```

A tela do passo 6:

```text
Jogadores: 12

ARTILHEIROS
Bia     7 gols
Nina    6 gols
Iara    5 gols
Rafa    4 gols
Continuam na lista: 12

Sem gol: 2
Gols no campeonato: 34
Do time Verde, com gol: 3

MAIS DE DUAS FALTAS
Duda    5 faltas
Otto    4 faltas
Téo     3 faltas
```

**No passo 3, o erro do `ToList()` é longo.** Ensine a ler só duas palavras: `IEnumerable` e `List`. Foi o contrato da Aula 9: a consulta sabe entregar um por vez, mas não é uma lista.

**No passo 7,** qualquer pergunta com resposta nos dados vale. Algumas, para quem travar: "quem não fez falta?" (Caio, Lia e Mel); "quantas faltas, no total?" (21); "quem é do time Laranja, em ordem alfabética?" (Gil, Mel, Nina e Otto).

## 4. AT04 — Montes, mural e súmula

Solução das Partes A e B: `Codigo/AT04_MontesEMural_solucao`.

| Item | Resposta |
|---|---|
| 1 | **Sim.** O `Key` é o que as cartas do monte têm em comum: o nome do time |
| 2 | O nome é comprido e difícil de ler: `IGrouping<string, Jogador>` |
| 3 | `{monte.Count(jogador => jogador.Gols > 0)} fizeram gol` |
| 4 | **Nenhum** arquivo. Pedir `linha.Time` dá CS1061: o tipo anônimo tem só `Nome` e `Gols` |
| 6 | Dentro de `Partida.cs` |
| 7 | CS0122: `"Partida.Gol" é inacessível devido ao seu nível de proteção` |

O mural, no item 5:

```csharp
var mural = campeonato
    .Where(jogador => jogador.Gols > 3)
    .OrderByDescending(jogador => jogador.Gols)
    .Select(jogador => new { jogador.Nome, Saldo = jogador.Gols - jogador.Faltas })
    .ToList();
```

A tela, do `GOLS POR TIME` para baixo:

```text
GOLS POR TIME
Azul      13 gols, 3 fizeram gol
Verde     9 gols, 3 fizeram gol
Laranja   12 gols, 4 fizeram gol

MURAL DA QUADRA
Bia: 6
Nina: 4
Iara: 4
Rafa: 2
```

| Classe | Onde está escrita | Quem pode usar |
|---|---|---|
| Com nome (`Jogador`) | num arquivo só dela | O programa inteiro |
| Aninhada (`Gol`) | dentro da `Partida` | Só a `Partida` |
| Tipo anônimo (a linha do mural) | dentro da consulta, no `new { }` | Só aquela consulta e o que ela preencheu |

**A fila do mural é por gols, e não por saldo.** Nina e Iara empatam em 4, e tudo bem. Quem quiser a fila pelo saldo põe o `OrderByDescending` **depois** do `Select`, com `linha => linha.Saldo`.

## 5. AT05 — Os cartões do supervisor

Soluções completas: `Codigo/Turno_X` (quem fez o cartão X) e `Codigo/Turno_Y` (cartão Y).

#### Preparação

| Cartão | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Gesto | separar | pôr em fila (as que já separou) | somar e contar | fazer montes, e em cada um contar e somar | separar e copiar só o que interessa |

#### Parte A

```csharp
int emManutencao = equipamentos.Count(equipamento => equipamento.Status == StatusDaMaquina.EmManutencao);
```

```csharp
public int CalcularMinutos()
{
    return Servicos.Sum(servico => servico.Minutos);
}
```

A tela é a mesma. No nosso gabarito saíram **12 linhas**: 5 do `Program.cs` (de 165 para 160) e 7 da `OrdemDeServico` (de 86 para 79). O número da dupla pode variar um pouco.

**O `foreach` do cadastro fica.** Ele mostra as máquinas na tela, e isso ainda é trabalho dele.

#### Parte B

```csharp
List<OrdemDeServico> pendentes = ordens.Where(ordem => ordem.Status != StatusDaOrdem.Concluida).ToList();
```

O sinal é **`!=`**. No cartão X aparecem **7** linhas; no Y, **8**:

| Cartão X | Cartão Y |
|---|---|
| `103  PRENSA-08   Aberta` | `102  PRENSA-05   Em andamento` |
| `104  PRENSA-11   Em andamento` | `103  PRENSA-08   Em andamento` |
| `105  TORNO-02    Aberta` | `104  PRENSA-12   Em andamento` |
| `107  PRENSA-08   Em andamento` | `105  TORNO-02    Aberta` |
| `108  PRENSA-02   Em andamento` | `107  PRENSA-08   Em andamento` |
| `109  PRENSA-11   Aberta` | `108  PRENSA-02   Em andamento` |
| `110  TORNO-02    Aberta` | `109  PRENSA-11   Aberta` |
| | `110  TORNO-02    Aberta` |

O cartão 2:

```csharp
List<OrdemDeServico> fila = pendentes.OrderByDescending(ordem => ordem.CalcularMinutos()).ToList();
```

| Fila | Cartão X | Cartão Y |
|---|---|---|
| 1ª | **104**, 90 min | **110**, 70 min |
| 2ª | 110, 70 min | 102, 60 min |
| 3ª | 107, 50 min | 107, 50 min |
| 4ª | 108, 40 min | 104, 45 min |
| 5ª | 105, 25 min | 108, 40 min |
| 6ª | 103, 20 min | 105, 25 min |
| 7ª | **109**, 15 min | 103, 20 min |
| 8ª | | **109**, 15 min |

O cartão 3:

```csharp
int minutosQueFaltam = pendentes.Sum(ordem => ordem.CalcularMinutos());
int semTecnico = pendentes.Count(ordem => ordem.Tecnico == "");
```

| | Cartão X | Cartão Y |
|---|---|---|
| Minutos que faltam | 310 | 325 |
| Sem técnico | 4 (103, 105, 109 e 110) | 3 (105, 109 e 110) |

**Quem consultou `ordens` no lugar de `pendentes`** acerta o "sem técnico" e erra os minutos. O número certo por acaso esconde o descuido: pergunte de que lista ele veio.

#### Parte C

O cartão 4, na primeira execução, mostra um monte sem nome. São as **ordens sem técnico**: no X, `4 ordens, 130 min`; no Y, `3 ordens, 110 min`. O gesto que vem antes é **separar**:

```csharp
foreach (var monte in ordens.Where(ordem => ordem.Tecnico != "").GroupBy(ordem => ordem.Tecnico))
{
    Console.WriteLine($"{monte.Key,-14}{monte.Count()} ordens, {monte.Sum(ordem => ordem.CalcularMinutos())} min");
}
```

O cartão 5:

```csharp
var mural = ordens
    .Where(ordem => ordem.Tecnico == "")
    .Select(ordem => new { ordem.Numero, Maquina = ordem.Equipamento.Nome, Minutos = ordem.CalcularMinutos() })
    .ToList();

Console.WriteLine();
Console.WriteLine("5. O MURAL DA OFICINA");

foreach (var linha in mural)
{
    Console.WriteLine($"{linha.Numero}  {linha.Maquina,-12}{linha.Minutos} min");
}
```

As respostas dos dois cartões:

| | Cartão X | Cartão Y |
|---|---|---|
| Carla Dias | 3 ordens, 195 min | 3 ordens, 125 min |
| Davi Reis | 3 ordens, 135 min | 4 ordens, 180 min |
| Mural | 103 (20), 105 (25), 109 (15) e 110 (70) | 105 (25), 109 (15) e 110 (70) |

**`Maquina` tem nome porque** o último pedaço de `ordem.Equipamento.Nome` é `Nome`. Sem o `Maquina =`, compila, mas o dado se chama `Nome`, e ninguém sabe de quem. O `Minutos` é diferente: sem o nome, **não compila** (CS0746), porque é um método.

**T1.** Mudam **1, 3, 4 e 5**. O cartão 2 não muda: a 109 já estava na fila e continua com 15 minutos.

| Cartão | Antes | Depois do T1, no X | Depois do T1, no Y |
|---|---|---|---|
| 1 | 109 `Aberta` | 109 `Em andamento` | igual ao X |
| 3 | sem técnico: 4 (X) e 3 (Y) | 3 | 2 |
| 4 | Carla com 3 ordens | 4 ordens, 210 min | 4 ordens, 140 min |
| 5 | a 109 está no mural | a 109 saiu | a 109 saiu |

**Nenhuma consulta foi mexida.** O dado mudou, e as respostas mudaram sozinhas. É o melhor argumento do dia.

#### Parte D

A resposta depende da pergunta. Um exemplo, com "quantas ordens tem cada máquina?":

```csharp
foreach (var monte in ordens.GroupBy(ordem => ordem.Equipamento.Nome))
{
    Console.WriteLine($"{monte.Key,-12}{monte.Count()}");
}
```

```text
PRENSA-02   2
PRENSA-05   1
PRENSA-08   2
PRENSA-11   2
TORNO-02    2
TORNO-01    1
```

Essa é a tela do cartão X. Perguntas que cabem nos dados: qual é a ordem mais rápida; quantas ordens são de torno; que máquinas são de antes de 2016; quantos minutos o Davi já concluiu. Perguntas que **não** cabem: quanto custa cada ordem; em que dia ela chegou. Devolva o cartão: "onde está esse dado?".

#### O cartão extra

Solução: `Codigo/Cartao_Extra`. **Pergunta: quem precisa de atenção hoje?** A lista é a `inspecoes`, da Aula 9.

O texto do `Inspecionar` não serve para perguntar: procurar a palavra "ACIMA" dentro de uma frase é frágil. O contrato ganha uma segunda promessa, que responde sim ou não:

```csharp
public interface IInspecionavel
{
    string Nome { get; }
    string Inspecionar();
    bool PrecisaDeAtencao();
}
```

A `Equipamento` repassa a promessa com `public abstract bool PrecisaDeAtencao();`. `Prensa`, `Torno` e `QuadroDeFerramentas` respondem com a comparação que já estava no `if`, e o `if` passa a chamar o método. No programa:

```csharp
List<IInspecionavel> atencao = inspecoes.Where(item => item.PrecisaDeAtencao()).ToList();
```

```text
QUEM PRECISA DE ATENÇÃO HOJE?
PRENSA-08   ACIMA DO LIMITE: 90 °C (até 70), 6 mm/s (até 7)
PRENSA-11   ACIMA DO LIMITE: 85 °C (até 85), 9 mm/s (até 7)
TORNO-02    ACIMA DO LIMITE: 1650 rpm (até 1500), ferramenta 60% gasta (até 80)
QUADRO-01   INCOMPLETO: 22 de 24 ferramentas
```

Quem fizer o extra muda a `IInspecionavel`. O diagrama precisa do método novo: anotem para atualizar até a Aula 12.

#### O Git da dupla

A execução real, com duas pessoas fictícias, em duas pastas do mesmo computador. O commit da Parte A:

```text
> git commit -m "Contagem e soma sem foreach"
[main f915fae] Contagem e soma sem foreach
 2 files changed, 4 insertions(+), 15 deletions(-)
```

```text
> git log --oneline
9890c87 A pergunta da outra dupla
8b57414 Perguntas 4 e 5 do supervisor
3123a98 Perguntas 1 a 3 do supervisor
f915fae Contagem e soma sem foreach
30f9046 Diagrama de classes, versão 4
```

## 6. AT06 — A biblioteca de jogos

Solução: `Codigo/AT06_BibliotecaDeJogos_solucao`.

```csharp
List<Jogo> porZerar = biblioteca.Where(jogo => jogo.Zerado == false).ToList();

int horas = biblioteca.Sum(jogo => jogo.Horas);

var podio = biblioteca
    .OrderByDescending(jogo => jogo.Horas)
    .Select(jogo => new { jogo.Titulo, jogo.Horas })
    .Take(3)
    .ToList();
```

```text
FALTA ZERAR
- Placar Final
- Curva Molhada
- Torre dos Ecos
- Farol Azul

Horas jogadas: 206

HORAS POR GÊNERO
aventura       72 h
esporte        77 h
corrida        51 h
quebra-cabeça  6 h

OS TRÊS MAIS JOGADOS
Placar Final: 65 h
Reino de Barro: 42 h
Rali do Sertão: 33 h
```

- **Item 1.** `!jogo.Zerado` também está certo.
- **Item 5.** **Esporte**, com 77 horas. Falta pôr os **montes em fila** e ficar com o primeiro. Dá para fazer: veja o placar em ordem, na seção 8.

## 7. AT07 — O que vai em cada lacuna

| Passo | Lacunas, na ordem |
|---|---|
| 1 | `Count`; `Sum`; `Minutos` |
| 2 | `Where`; `Concluida`; `pendentes` |
| 3 | `pendentes`; `CalcularMinutos` |
| 4 | `Sum`; `Count`; `minutosQueFaltam`; `semTecnico` |
| 5 | `GroupBy`; `Tecnico`; `Key` |
| 6 | `""`; `new`; `Nome`; `ToList`; `Maquina`; `Minutos` |

## 8. Os erros testados e as perguntas que podem surgir

| Situação | O que aparece |
|---|---|
| Faltou o `ToList()` | CS0266, com `IEnumerable` e `List` |
| `.ToList;`, sem parênteses | CS0428: `Você pretendia invocar o método?` |
| `Where(Gols > 3)`, sem a seta | CS0103: `O nome "Gols" não existe no contexto atual` |
| `j => jogador.Gols > 3` | CS0103: `O nome "jogador" não existe no contexto atual` |
| `Where(jogador => jogador.Gols)` | CS0029 e CS1662 |
| `Sum(jogador => jogador.Gols > 0)` | CS0029: `"bool" em "long?"`, e CS1662 |
| Ponto e vírgula no meio da consulta | CS1022: `Definição de namespace ou tipo, ou final do arquivo esperado`, na linha **de baixo** |
| `jogador.Gols = 0`, com um sinal só | CS0272: `o acessador set é inacessível`. O `private set` da Aula 3 protegeu |
| `int semGol = campeonato.Where(...)` | CS0029: `IEnumerable` em `int` |
| `monte.Time` | CS1061, com `IGrouping<string, Jogador>` |
| `{monte.Count}`, sem parênteses | CS1503: `grupo de métodos` em `object?` |
| Conta ou método sem nome no `new { }` | CS0746 |
| `linha.Time` no mural | CS1061, com `<anonymous type: string Nome, int Gols>` |
| `linha.Gols = 10;` no mural | CS0200: `não pode ser atribuído, pois é somente leitura` |
| `List<var>` | CS0825 |
| `new Partida.Gol(...)` | CS0122, duas vezes |
| `First()` numa lista vazia | Compila e **para** na execução: `Sequence contains no elements` |

**Se alguém perguntar:**

- **Posso usar uma letra só, `j => j.Gols > 3`?** Compila e dá a mesma tela. Está em quase todo exemplo da internet. Aqui, o nome inteiro ajuda quem lê.
- **O `ToList()` é só para o compilador?** Não. Sem ele, a pergunta fica guardada e é **refeita cada vez** que alguém usa. Foi testado: a consulta sem `ToList()`, feita antes de um `Add`, passou a contar 5; a que tinha `ToList()` continuou com 4. Com a lista fechada, a resposta é uma foto daquele momento.
- **E se der empate na fila?** Fica a ordem em que entraram: Lia e Gil têm 3 gols, e a Lia vem antes. Para desempatar pelas faltas, existe o `ThenBy`: `.OrderByDescending(jogador => jogador.Gols).ThenBy(jogador => jogador.Faltas)`.
- **Dá para pôr os montes em fila?** Dá, com um `Select` no meio:

```csharp
var placar = campeonato
    .GroupBy(jogador => jogador.Time)
    .Select(monte => new { Time = monte.Key, Gols = monte.Sum(jogador => jogador.Gols) })
    .OrderByDescending(linha => linha.Gols)
    .ToList();
```

```text
PLACAR
Azul: 13
Laranja: 12
Verde: 9
```

- **Por que não usar `var` em tudo?** Compila. Mas `var pendentes = ...` não conta ao leitor o que tem dentro. Regra da turma: `var` só quando o nome é comprido demais ou não existe.
- **A classe de dentro pode ser `public`?** Pode, e então de fora se escreve `new Partida.Gol("Bia", 12)`. Foi testado. Se todo mundo vai usar, um arquivo só dela é mais fácil de achar.
- **`internal` é classe interna?** Não. Em C#, `internal` diz que a classe pode ser usada no projeto inteiro e não fora dele. A classe "interna" do Plano de Curso (4.3.2) é a que fica **dentro** de outra: em C#, tipo **aninhado**.
- **Cadê a classe anônima do Plano de Curso (4.3.3)?** O C\# tem o **tipo** anônimo, que só guarda dados. A classe anônima que cumpre um contrato é do Java.
- **Isso é mais rápido que o `foreach`?** Com dez ordens, não dá para notar. O ganho é na leitura.

## 9. Material Teórico, seção 18 — Verifique o que aprendeu

1. A tela:

```text
Ravi: 24 min
Alice: 27 min
Enzo: 29 min
Praça: 3 corredores, 84 min
Lago: 2 corredores, 62 min
Ravi chegou 6 min antes da meia hora
Alice chegou 3 min antes da meia hora
Enzo chegou 1 min antes da meia hora
```

2. "Para cada corredor, eu pergunto: fez em menos de 30 minutos?".
3. **Cinco.** Perguntar não muda a lista.
4. Em corrida, o melhor tempo é o **menor**.
5. `int doLago = corrida.Count(corredor => corredor.Equipe == "Lago");` Dá 2.
6. **Não.** A resposta é um número.
7. **Não.** A equipe não foi copiada no `Select` (CS1061).
8. `Folga` é uma **conta**, e conta não tem nome. `corredor.Nome` já tem: `Nome`.
9. **Dentro** da `Corredor`, como classe aninhada, com `private`.
10. O `foreach` que **mostra** na tela está no lugar certo. Consulta serve para perguntar. Menos linhas não é o objetivo: entender rápido é.
