# Aula 7 — Material teórico: objetos que se juntam

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console, do Visual Studio e do draw.io são as reais.

## 1. Onde paramos: a mochila cheia

Na SA1, as fichas ficavam num vetor: `Maquina[] maquinas = { ... }`. O vetor tem um limite: o tamanho é decidido no começo e não muda.

Pense na mochila de um personagem. Ela tem três lugares, e os três estão ocupados. Ele acha uma chave:

```csharp
mochila[3] = "Chave";
```

O programa para, com uma mensagem que você já conhece da Aula 11 de Lógica:

```text
Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
```

Dá para aumentar o vetor no código, de 3 para 4. E quando chegar o quinto item? E o sexto? **Quem guarda coisas que chegam aos poucos precisa de algo que cresça.**

## 2. A lista que cresce

<img src="img/vetor_e_lista.png" alt="Em cima, o vetor de três lugares, com Poção, Escudo e Mapa: a Chave não cabe. Embaixo, a lista com Poção, Escudo e Mapa: a Chave entra no fim, com Add" width="620">

Em C\#, ela se chama `List`. Entre `<` e `>`, você diz **o que** ela guarda. Leia `List<string>` como "lista de textos":

<!-- programa: mochila -->
```csharp
List<string> mochila = new List<string>();   // nasce vazia
mochila.Add("Poção");
mochila.Add("Escudo");
mochila.Add("Mapa");
mochila.Add("Chave");

foreach (string item in mochila)
{
    Console.WriteLine($"- {item}");
}

Console.WriteLine($"Itens: {mochila.Count}");
```

```text
- Poção
- Escudo
- Mapa
- Chave
Itens: 4
```

São quatro trocas:

| Com o vetor | Com a lista | O que mudou |
|---|---|---|
| `new string[3]` | `new List<string>()` | A lista nasce **vazia**, sem tamanho |
| `mochila[0] = "Poção";` | `mochila.Add("Poção");` | `Add` põe **no fim** |
| `mochila.Length` | `mochila.Count` | Quantos itens tem **agora** |
| `for (int i = 0; ...)` | `foreach (string item in mochila)` | Um de cada vez, sem contar posição |

> **Duas listas com nomes parecidos.** A **lista fechada** (`enum`, Aula 4) diz quais valores existem, e ninguém acrescenta nada quando o programa está rodando. A **lista que cresce** (`List`) guarda objetos e recebe mais um a cada `Add`.

## 3. Para cada item

Leia o `foreach` em voz alta: "**para cada** item **da** mochila, mostre o item".

- `string` é o tipo do que está na lista.
- `item` é o nome que **você** escolhe para o item da vez.
- `mochila` é a lista.

Quando a lista guarda fichas, a leitura é a mesma: `foreach (Jogador jogador in elenco)` é "para cada jogador do elenco".

E o `for`? Continua existindo. Use quando você precisa do **número** da posição. Para passar por todos, o `foreach` tem menos coisas para errar.

## 4. A posição que não existe

A lista também tem posições, e a primeira é a zero: `mochila[1]` é o Escudo. Se você pedir uma que não existe, o programa para:

<img src="img/vs_lista_cheia.png" alt="Visual Studio parado na linha 17, em mochila[4], marcada com 1. A mensagem ArgumentOutOfRangeException está marcada com 2. Na janela Locais, a mochila tem Count igual a 4, marcada com 3" width="640">

1. A linha pede a posição 4.
2. A mensagem diz que o número saiu da faixa.
3. Na janela **Locais**, a mochila tem `Count = 4`: as posições vão de **0 a 3**.

## 5. Um objeto que guarda vários

Um time tem um elenco. O elenco é uma lista de fichas de `Jogador`, e ela mora **dentro** da classe `Time`:

```csharp
public class Time
{
    public string Nome { get; private set; }
    public List<Jogador> Elenco { get; private set; }

    public Time(string nome)
    {
        Nome = nome;
        Elenco = new List<Jogador>();   // nasce vazia
    }

    public void Convocar(Jogador jogador)
    {
        Elenco.Add(jogador);
    }
}
```

São sempre **três peças**:

1. **o dado**, com o tipo `List<...>`;
2. **a linha do construtor** que cria a lista vazia;
3. **o método** que põe alguém nela.

O nome da lista fica no plural ou é uma palavra que já fala de vários: `Gols`, `Servicos`, `Elenco`.

No programa, para mostrar o elenco:

```csharp
Console.WriteLine($"{escola.Nome}: {escola.Elenco.Count} no elenco");

foreach (Jogador jogador in escola.Elenco)
{
    Console.WriteLine($"- {jogador.Apresentar()}");
}
```

## 6. Esqueci de criar a lista

É o erro mais comum de hoje. Sem a peça 2, a lista **não existe**. O dado está lá, mas vale `null`: "aqui não tem ficha".

<img src="img/vs_lista_sem_new.png" alt="Visual Studio parado na linha 15 do arquivo Time.cs, em Elenco.Add(jogador), marcada com 1. Na janela da exceção, a frase Elenco.get retornou null está marcada com 2" width="600">

1. O programa para na linha do `Add`.
2. A mensagem diz quem está vazio: `Elenco.get retornou null`.

O conserto não é na linha 15. É no **construtor**: `Elenco = new List<Jogador>();`.

O Visual Studio avisa antes: o aviso `CS8618`, em amarelo, diz que `Elenco` precisa ter um valor quando o construtor termina.

## 7. A mesma ficha em duas listas

A Bia joga na escola e na seleção da cidade. Isso não cria outra Bia:

<img src="img/mesma_ficha.png" alt="Dois times à esquerda, Escola e Seleção da cidade. Quatro fichas à direita: Caio, Lia, Bia e Nina. As setas dos dois times chegam à mesma ficha da Bia, que está com lesão. O que muda nela, os dois times veem" width="620">

A lista guarda **a ficha**, não uma cópia. É a ideia da Aula 1: duas variáveis podem mostrar o mesmo objeto. Se a Bia se machuca, os dois times veem.

## 8. A pergunta que separa: e se o todo sumir?

O time guarda jogadores. A partida guarda gols. As duas classes têm uma lista, mas a ligação é diferente. Para descobrir, **apague o todo** e olhe as partes:

<img src="img/apagou_o_todo.png" alt="Agregação, com o losango vazio: o time acabou, e Bia, Caio e Lia continuam. Composição, com o losango cheio: a partida foi apagada, e os gols somem junto" width="620">

- **Agregação:** as partes já existiam e **continuam** sem o todo. O time acabou, e a Bia segue jogando na seleção.
- **Composição:** as partes nasceram com o todo e **somem junto**. Não existe "gol aos 12 minutos" sem dizer de qual partida.

> **E quando dá para pensar dos dois jeitos?** Numa mochila de jogo, os itens somem com ela? Em alguns jogos caem no chão; em outros, somem. Então a resposta é: **qual é a regra do seu programa?** Escolha uma, escreva e siga a mesma em todo o código.

## 9. No código: quem faz o `new`

<img src="img/quem_faz_o_new.png" alt="Agregação: no método Convocar, a linha Elenco.Add(jogador); o objeto chega pronto pelos parênteses. Composição: no método RegistrarGol, a linha Gols.Add(new Gol(minuto, autor)); o new fica dentro, e a parte nasce com o todo" width="620">

| | Agregação | Composição |
|---|---|---|
| O que chega nos parênteses | **O objeto pronto** | **Os dados** para criar a parte |
| Onde está o `new` da parte | No programa, antes | **Dentro** da classe do todo |
| Quem mais pode guardar a parte | Outros todos também | Só este |

Num programa, "sumir junto" acontece sozinho: quando ninguém mais guarda o todo, ninguém mais alcança as partes que só ele conhecia.

## 10. No diagrama: o losango

A seta é a mesma da Aula 5: sai de quem **guarda** e aponta para quem **é guardado**. Quando quem guarda tem uma **lista**, a seta ganha um losango no começo:

<img src="img/onde_fica_o_losango.png" alt="Caixa Partida, com Gols, List de Gol, ligada à caixa Gol. O losango cheio está na borda da Partida, marcado com 1. Os números são 1 perto da Partida e 0..* perto do Gol, marcado com 2" width="600">

| Peça | Nome | Quando usar | Como ler |
|---|---|---|---|
| Seta simples | **Associação** | Guarda **um** objeto | Cada gol guarda 1 jogador |
| Losango **vazio** | **Agregação** | Guarda uma lista; as partes **já existiam** | O time tem vários jogadores, e um jogador pode estar em vários times |
| Losango **cheio** | **Composição** | Guarda uma lista; as partes **nascem dentro** | A partida tem vários gols, e cada gol é de **1** partida |

Uma dica para não trocar: **cheio** é o que está preso por dentro; **vazio** é o que está solto.

O tipo da lista aparece na caixa do mesmo jeito que no código: `+ Gols: List<Gol>`.

## 11. Exemplo resolvido: o grupo da turma

O projeto `Codigo_Fonte/Exemplo_GrupoDaTurma` tem as duas ligações numa classe só. O grupo de mensagens tem **pessoas** e tem **mensagens**. Apagou o grupo: as pessoas continuam; as mensagens, não.

<img src="img/diagrama_grupo.png" alt="Diagrama: Grupo com losango vazio para Pessoa e losango cheio para Mensagem. Uma seta simples sobe de Mensagem para Pessoa" width="560">

```csharp
public class Grupo
{
    public string Nome { get; private set; }
    public List<Pessoa> Pessoas { get; private set; }
    public List<Mensagem> Mensagens { get; private set; }

    public Grupo(string nome)
    {
        Nome = nome;
        Pessoas = new List<Pessoa>();
        Mensagens = new List<Mensagem>();
    }

    public void Entrar(Pessoa pessoa)
    {
        Pessoas.Add(pessoa);   // agregação: a pessoa chega pronta
    }

    public void Enviar(Pessoa autor, string texto)
    {
        Mensagens.Add(new Mensagem(autor, texto));   // composição: a mensagem nasce aqui
    }
}
```

A tela:

```text
Turma de DS: 2 pessoa(s), 2 mensagem(ns)
- Duda: Alguém fez o diagrama?
- Rafa: Fiz, mando já.
Futebol de sábado: 1 pessoa(s), 0 mensagem(ns)
```

Como decidir, em quatro perguntas:

1. **Quem guarda?** O `Grupo`. As setas saem dele.
2. **Guarda um ou vários?** Vários, nos dois casos: há losango.
3. **Se o grupo sumir, a parte continua?** A pessoa, sim: losango vazio. A mensagem, não: losango cheio.
4. **O código concorda?** `Entrar` recebe a pessoa pronta. `Enviar` recebe o autor e o texto, e faz o `new` lá dentro.

E a seta simples, da `Mensagem` para a `Pessoa`? Cada mensagem guarda **um** autor.

## 12. A porta dos fundos da lista

O `private set` impede trocar a lista por outra. Mas ele **não** impede pôr coisas nela. Esta linha, no programa, compila e executa:

```csharp
ordem101.Servicos.Add(new Servico("Pintar a grade", 30));
```

A ordem 101 está Concluída e deveria recusar. Só que a recusa mora no método `AdicionarServico`, e a linha passou por fora dele.

**O combinado da turma:** o `Add` da lista de uma classe só aparece **dentro** dessa classe. De fora, peça pelo método. Para conferir, procure `Servicos.Add` no projeto (**Ctrl + Shift + F**): ele aparece uma vez só, em `OrdemDeServico.cs`.

As listas que são do próprio programa, como `maquinas` e `ordens`, usam `Add` no `Program.cs`. Elas não são de nenhuma classe.

## 13. No draw.io: prender a ligação

O arquivo de início já traz as ligações soltas na página. Clique numa delas: aparecem as bolinhas azuis. Prenda **primeiro a ponta (1)** e **depois o losango (2)**.

<img src="Atividades/img/tela_01_peca_escolhida.png" alt="A ligação de agregação escolhida, com as bolinhas azuis. A ponta está marcada com 1, e o losango, com 2" width="380">

1. Arraste a bolinha da **ponta** até o nome da classe que **é guardada**. A borda fica azul: solte.

<img src="Atividades/img/tela_02_prender_ponta.png" alt="A ponta da ligação arrastada até a caixa Jogador, que está com a borda azul" width="470">

2. Arraste a bolinha do **losango** até o nome da classe que **guarda a lista**. Solte.

<img src="Atividades/img/tela_03_prender_losango.png" alt="O losango arrastado até a caixa Time, com a borda azul. A ligação já está entre Time e Jogador" width="470">

**Teste:** arraste a caixa pelo nome. A ligação foi junto? Está presa. Um número ficou em cima do texto? Clique nele e arraste.

Quer pôr uma ligação num diagrama seu? Abra `Pecas_Ligacoes.drawio`, clique na peça, **Ctrl + C**, volte ao seu diagrama e **Ctrl + V**.

## 14. Duas pessoas, um repositório

Na SA2, a dupla usa **um** repositório só. Uma pessoa convida a outra (Guia do Git, seção 26), e a outra traz a cópia com `git clone` (seção 25). Depois, é sempre este ciclo:

<img src="img/ciclo_da_dupla.png" alt="Pessoa 1: git pull, programe, add e commit, git push. Só depois do push, a Pessoa 2 começa: git pull, programe, add e commit, git push" width="620">

- **Comece com `git pull`.** Ele traz o que a outra pessoa enviou.
- **Um de cada vez.** Enquanto uma pessoa digita, a outra lê, confere e pergunta. Na metade do trabalho, vocês trocam.
- **Avise quando enviar.** "Enviei" quer dizer: pode puxar.

Esqueceu o `git pull`? O `git push` é recusado, com `[rejected]` e `(fetch first)`. Não perdeu nada: faça `git pull --no-edit` e depois `git push`.

## 15. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS1061`: não contém uma definição para `"Length"` | `Length` é do vetor | Na lista é `Count` |
| `CS0622`: só é possível usar expressões de inicializador de matriz... | Criei a lista com `{ a, b }`, como o vetor | `new List<...>()` e um `Add` para cada |
| `NullReferenceException`, na linha do `Add` | A lista não foi criada | No construtor: `Elenco = new List<Jogador>();` |
| `CS1503`: não é possível converter de `string` para `Jogador` | Passei o nome, e a lista guarda a ficha | Passe o objeto: `escola.Convocar(caio);` |
| `CS1729`: não contém um construtor que aceita 3 argumentos | Mudei o construtor, e o programa ainda usa o antigo | Corrija cada `new` da lista de erros |
| `CS0246`: o nome `Tecnico` não pode ser encontrado | A classe está em outra gaveta | Na primeira linha: `using ...Equipes;` |
| `CS1579`: a instrução `foreach` não pode operar em variáveis do tipo `Time` | Pedi para passar pelo time, não pela lista dele | `in time.Elenco` |
| `ArgumentOutOfRangeException` | Pedi uma posição que não existe | As posições vão de 0 até `Count` menos 1 |

#### Compila, mas o resultado está errado

| O que aparece na tela | Por quê | O que fazer |
|---|---|---|
| O elenco tem sempre **1**: o último | O `new List` está dentro do `Convocar`: a lista recomeça a cada vez | Leve essa linha para o construtor |
| A mesma pessoa aparece duas vezes | Houve dois `Add` da mesma ficha | A lista aceita repetido. Se a regra proíbe, a classe precisa recusar |
| O serviço novo não aparece na ordem | Criei o objeto, mas ninguém pôs na lista | Peça pelo método: `AdicionarServico(...)` |

## 16. Onde isso aparece na indústria

Quase todo sistema tem um todo com partes: pedido e itens, nota e produtos, ordem de serviço e serviços. Decidir **quem é dono de quem** muda o que acontece quando alguém clica em "Excluir". Num bom sistema de manutenção, excluir uma equipe não apaga a ficha das pessoas; excluir uma ordem leva junto os serviços dela.

Na segunda metade do ano, essas ligações viram tabelas de um banco de dados. A pergunta será a mesma.

## 17. Resumo e palavras novas

- `List<Tipo>` cresce: `Add` põe no fim, `Count` diz quantos, `foreach` passa por todos.
- Uma classe que guarda vários tem três peças: o **dado**, a lista criada no **construtor** e o **método** que faz o `Add`.
- **Agregação** (losango vazio): o objeto chega pronto e continua sem o todo.
- **Composição** (losango cheio): o `new` fica dentro, e a parte some com o todo.
- O losango fica do lado de quem **guarda a lista**.
- O `Add` da lista de uma classe só aparece dentro dela.

| Palavra | O que quer dizer |
|---|---|
| Lista (`List`) | Guarda vários objetos do mesmo tipo e cresce |
| `Add` | Põe mais um no fim da lista |
| `Count` | Quantos a lista tem agora |
| `foreach` | Repete uma vez para cada item |
| Todo e parte | Quem guarda a lista e quem está nela |
| Agregação | O todo reúne partes que já existiam |
| Composição | O todo cria as suas partes, e elas somem com ele |

## 18. Verifique o que aprendeu

Leia o programa da biblioteca:

<!-- programa: biblioteca -->
```csharp
Livro mare = new Livro("A maré alta");
mare.EscreverCapitulo("O farol", 12);
mare.EscreverCapitulo("O barco", 20);

Livro bola = new Livro("Bola na rede");
bola.EscreverCapitulo("O treino", 15);

Estante entrada = new Estante("Entrada");
entrada.Colocar(mare);
entrada.Colocar(bola);

foreach (Livro livro in entrada.Livros)
{
    Console.WriteLine($"{livro.Titulo}: {livro.Capitulos.Count} capítulo(s), {livro.ContarPaginas()} páginas");
}

class Capitulo
{
    public string Titulo { get; private set; }
    public int Paginas { get; private set; }

    public Capitulo(string titulo, int paginas)
    {
        Titulo = titulo;
        Paginas = paginas;
    }
}

class Livro
{
    public string Titulo { get; private set; }
    public List<Capitulo> Capitulos { get; private set; }

    public Livro(string titulo)
    {
        Titulo = titulo;
        Capitulos = new List<Capitulo>();
    }

    public void EscreverCapitulo(string titulo, int paginas)
    {
        Capitulos.Add(new Capitulo(titulo, paginas));
    }

    public int ContarPaginas()
    {
        int total = 0;

        foreach (Capitulo capitulo in Capitulos)
        {
            total = total + capitulo.Paginas;
        }

        return total;
    }
}

class Estante
{
    public string Nome { get; private set; }
    public List<Livro> Livros { get; private set; }

    public Estante(string nome)
    {
        Nome = nome;
        Livros = new List<Livro>();
    }

    public void Colocar(Livro livro)
    {
        Livros.Add(livro);
    }
}
```

1. O que aparece na tela?
2. Quais são as listas deste programa? O que cada uma guarda?
3. A estante quebrou e foi jogada fora. O que acontece com os livros? E com os capítulos?
4. Entre `Estante` e `Livro`: agregação ou composição? Que linha do código mostra isso?
5. Entre `Livro` e `Capitulo`: agregação ou composição? Que linha mostra?
6. Desenhe as três caixas, só com os nomes, e as duas ligações com o losango certo.
7. O que acontece se a linha `Livros = new List<Livro>();` for apagada? Em que linha o programa para?
8. E se um livro não tiver nenhum capítulo? O que o `ContarPaginas` responde? O programa para?
9. A linha `mare.Capitulos.Add(new Capitulo("Extra", 5));`, no programa, compila? Por que a turma combinou de não escrever assim?
10. A biblioteca quer que cada livro guarde **um** autor, com nome e país. Que classe falta? Que seta vai no diagrama?
