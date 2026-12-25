# Aula 8 — Material teórico: herança e classe abstrata

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console, do Visual Studio e do draw.io são as reais.

## 1. Onde paramos: duas classes quase iguais

Um jogo tem guerreiros e magos. Alguém escreveu a classe `Guerreiro`, copiou, colou e mudou o nome para `Mago`. Depois, trocou o escudo pela mana.

<img src="img/duas_classes.png" alt="Lado a lado, as classes Guerreiro e Mago. Nome, Vida e ReceberDano aparecem marcados nas duas. Escudos e UsarEscudo são só do Guerreiro; Mana e LancarMagia, só do Mago" width="600">

Funcionou, até o dia em que a regra do dano mudou: **a vida não pode ficar abaixo de zero**. A pessoa consertou o `Guerreiro` e esqueceu o `Mago`:

```text
Bruna: 0 de vida, 2 escudo(s)
Milo: -30 de vida, 60 de mana
```

O código copiado tem este problema: cada mudança precisa ser feita em **todas** as cópias. Com dez tipos de personagem, são dez lugares para lembrar.

## 2. O que é igual mora num lugar só

A saída é escrever o que é igual **uma vez**, numa classe só para isso. As outras aproveitam:

<img src="img/o_comum_sobe.png" alt="Em cima, a classe base Personagem, com Nome, Vida e ReceberDano. Embaixo, ligadas a ela por um triângulo, Guerreiro, Mago e Arqueiro, cada uma só com o que é dela" width="620">

Isso se chama **herança**.

- **Classe base** é a que guarda o que é comum. Aqui, `Personagem`.
- **Classe derivada** é a que aproveita a base e acrescenta o que é dela. Aqui, `Guerreiro`, `Mago` e `Arqueiro`.

Muita gente diz "classe mãe" e "classe filha". É a mesma coisa.

## 3. O teste da frase: "é um"

Nem tudo o que é parecido deve herdar. Antes de escrever código, leia a frase em voz alta:

> **Todo** ______ **é um** ______ .

<img src="img/teste_da_frase.png" alt="Todo goleiro é um jogador: pode herdar. Todo jogador é um goleiro: ao contrário não vale. Todo time é um jogador: não; o time tem jogadores, é uma lista" width="620">

- A frase é verdade? A primeira classe pode herdar da segunda.
- A frase só é verdade **ao contrário**? Você trocou a base com a derivada.
- O certo seria dizer "**tem**"? Então não é herança. É um dado ou uma lista, como na Aula 7.

## 4. As duas peças da classe derivada

A classe base não tem nada de novo: é uma classe como as outras. A novidade está na derivada, em **dois lugares**:

```csharp
public class Guerreiro : Personagem                  // peça 1
{
    public int Escudos { get; private set; }

    public Guerreiro(string nome) : base(nome)       // peça 2
    {
        Escudos = 3;
    }
}
```

1. **Os dois-pontos depois do nome da classe.** Leia "Guerreiro **é um** Personagem".
2. **O `: base(...)` depois do construtor.** Leia "**passe o nome para a base**".

`Nome`, `Vida` e `ReceberDano` não aparecem em `Guerreiro`, mas são dele também. Execute este programa inteiro:

<!-- programa: guerreiro -->
```csharp
Guerreiro bruna = new Guerreiro("Bruna");
bruna.ReceberDano(130);
Console.WriteLine($"{bruna.Nome}: {bruna.Vida} de vida, {bruna.Escudos} escudo(s)");

class Personagem
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }

    public Personagem(string nome)
    {
        Nome = nome;
        Vida = 100;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
}

class Guerreiro : Personagem
{
    public int Escudos { get; private set; }

    public Guerreiro(string nome) : base(nome)
    {
        Escudos = 3;
    }
}
```

```text
Bruna: 0 de vida, 3 escudo(s)
```

## 5. O objeto nasce em duas etapas

Quando o programa faz `new Guerreiro("Bruna")`, os dois construtores trabalham, um de cada vez:

<img src="img/nasce_em_duas_etapas.png" alt="O construtor public Guerreiro(string nome) : base(nome). Primeiro, a parte da base: o construtor de Personagem preenche Nome e Vida. Depois, a parte da derivada: o construtor de Guerreiro preenche Escudos. O resultado é um objeto só" width="620">

No fim, existe **um objeto só**, com tudo dentro. Por isso, o construtor da derivada não repete `Nome = nome;`. Quem cuida do nome é a base.

## 6. Esqueci o `: base(...)`

É o erro mais comum de hoje:

<img src="img/vs_sem_base.png" alt="Visual Studio: a linha public class Guerreiro : Personagem está marcada com 1; o construtor, sem base, com 2; e na Lista de Erros, o CS7036, com 3" width="620">

1. A classe disse que é um `Personagem`.
2. O construtor não passou nada para a base.
3. A mensagem pede: "Não há nenhum argumento fornecido que corresponda ao parâmetro necessário **'nome'** de **'Personagem.Personagem(string)'**".

Em outras palavras: *para nascer, um Personagem precisa de um nome. Quem vai dar?* A resposta é `: base(nome)`.

## 7. Ninguém é só "personagem": `abstract`

No jogo, você escolhe guerreiro, mago ou arqueiro. Ninguém escolhe "personagem". Mas o C\# deixaria fazer isto:

```csharp
Personagem alguem = new Personagem("Alguém");
```

Uma palavra na classe base fecha essa porta:

```csharp
public abstract class Personagem
```

Agora o programa não compila:

<img src="img/vs_abstrata.png" alt="Visual Studio: a linha com new Personagem está sublinhada e marcada com 1. Na Lista de Erros, o CS0144: não é possível criar uma instância do tipo abstrato, com 2" width="620">

**Classe abstrata** é a que existe só para servir de base. Ela pode ter dados, construtor e métodos, como qualquer outra. Só não pode ser criada com `new`.

Como decidir? Pergunte: "**dá para comprar, ver ou escolher um que seja só isto?**". Só "personagem", só "atleta", só "equipamento": não dá. Então a classe é `abstract`.

## 8. A derivada usa, mas não mexe direto

Os dados da base continuam protegidos com `private set`. Só a classe `Personagem` grava em `Vida`. Se o `Mago` tentar, o erro é o mesmo da Aula 3, `CS0272`:

```csharp
Vida = Vida + 10;     // dentro do Mago: não compila
ReceberDano(5);       // dentro do Mago: funciona
```

A derivada **lê** os dados da base e **pede** pelos métodos dela. Se o jogo precisa de cura, o método `Curar` nasce na base, com a regra junto, e serve para todos.

## 9. Uma lista que cabe todos

Todo guerreiro é um personagem. Por isso, uma lista de `Personagem` aceita guerreiros, magos e arqueiros. Na oficina, é igual: a lista de `Equipamento` aceita prensas e tornos.

<img src="img/lista_cabe_todos.png" alt="A lista equipamentos guarda PRENSA-02, PRENSA-05, TORNO-01 e TORNO-02. Nome, Ano e Status estão marcados em todos. Temperatura e Rotação estão apagadas: a lista não enxerga o que é só de um tipo" width="620">

Dentro do `foreach`, só aparece o que **todos** têm:

```csharp
foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome}: {equipamento.DescreverStatus()}");
}
```

Quer a temperatura? Ela é só da prensa: use a lista das prensas. Na **Aula 9**, você vai fazer cada um responder do seu jeito, na mesma lista.

## 10. O triângulo no diagrama

A herança tem um sinal próprio, o **triângulo vazio**:

<img src="img/diagrama_personagens.png" alt="Diagrama: Personagem, com a palavra abstract entre chaves embaixo do nome. Guerreiro, Mago e Arqueiro embaixo, com linhas que sobem e se juntam num triângulo vazio encostado em Personagem" width="560">

- O triângulo encosta na **base**. A linha sai da **derivada**. Leia de baixo para cima: "o Guerreiro **é um** Personagem".
- **Não tem número** nas pontas. A pergunta não é "quantos?", é "o que é?".
- A classe abstrata leva **`{abstract}`** embaixo do nome.
- Na caixa da derivada, não repita o que é da base. O triângulo já conta.

Com este, você conhece os quatro sinais que ligam as classes:

<img src="img/quatro_sinais.png" alt="Herança, triângulo vazio: é um. Associação, seta simples: guarda um. Agregação, losango vazio: guarda vários que já existiam. Composição, losango cheio: guarda vários e cria cada um" width="620">

## 11. Prender o triângulo no draw.io

Clique na ligação. Aparecem duas bolinhas azuis, uma em cada ponta:

<img src="Atividades/img/tela_01_triangulo_escolhido.png" alt="Ligação escolhida no draw.io: a bolinha perto do triângulo está marcada com 1, e a da outra ponta, com 2" width="380">

1. Arraste a bolinha **do triângulo** até o nome da classe **base**. A caixa fica com a borda azul. Solte.
2. Arraste a **outra** bolinha até o nome da classe **derivada**. Solte.

| Primeiro, o triângulo na base | Depois, a outra ponta na derivada |
|---|---|
| <img src="Atividades/img/tela_02_prender_na_base.png" alt="A ponta do triângulo sobre a caixa Atleta, com a borda azul" width="300"> | <img src="Atividades/img/tela_03_prender_na_filha.png" alt="A outra ponta sobre a caixa Corredor, com a borda azul" width="300"> |

O draw.io escolhe o caminho da linha. Quando a segunda derivada é presa, as duas linhas se encontram no mesmo triângulo.

As peças prontas estão em `Atividades/drawio/Pecas_Heranca.drawio`: a caixa com `{abstract}` e o triângulo.

## 12. Um exemplo inteiro: a rede social

O projeto `Codigo_Fonte/Exemplo_RedeSocial` tem fotos e vídeos. Os dois são publicações: têm autor e recebem curtidas.

<img src="img/diagrama_rede.png" alt="Diagrama: Publicacao, abstrata, com Autor, Curtidas e Curtir. Foto, com Legenda, e Video, com Segundos, ligadas a ela pelo triângulo" width="460">

```csharp
public class Video : Publicacao
{
    public int Segundos { get; private set; }

    public Video(string autor, int segundos) : base(autor)
    {
        if (segundos < 1)
        {
            throw new ArgumentException($"Duração inválida: {segundos} s. Use 1 ou mais.");
        }

        Segundos = segundos;
    }
}
```

Repare na divisão do trabalho: o autor vai para a base, e a duração, que é só do vídeo, é conferida aqui. O programa mostra:

```text
Duda: foto "Treino de sábado"
Rafa: vídeo de 12 s
MURAL
- Duda: 2 curtida(s)
- Rafa: 1 curtida(s)
```

O método `Curtir` foi escrito **uma vez** e serve para os dois.

## 13. Do jogo para a oficina

| No jogo | Nos jogos escolares | Na oficina |
|---|---|---|
| `Personagem`, abstrata | `Atleta`, abstrata | `Equipamento`, abstrata |
| `Guerreiro` e `Mago` | `Corredor` e `Nadador` | `Prensa` e `Torno` |
| Comum: nome e vida | Comum: nome e medalhas | Comum: nome, ano e status |
| `ReceberDano` serve para todos | `GanharMedalha` serve para todos | `EnviarParaManutencao` serve para todos |
| Só do mago: a mana | Só do nadador: o estilo | Só do torno: a rotação |

A classe `Maquina`, da SA1, era uma **prensa** com um nome geral demais: todo dado dela falava de temperatura. Enquanto só havia prensas, ninguém percebeu.

E a ordem de serviço? Ela não quer saber se é prensa ou torno. Ela guarda um **`Equipamento`**. Quando chegar um tipo novo, a classe `OrdemDeServico` não muda.

## 14. Mudar um programa que já funciona

Trocar a organização sem mudar o que aparece na tela se chama **refatorar**. O segredo é o passo pequeno: **mude uma coisa, execute, confira a tela**. Se quebrou, foi a última coisa que você fez.

- **Trocar um nome:** use **Ctrl + R, Ctrl + R** (Guia do Visual Studio, seção 21). O nome muda em todos os arquivos. Se for o nome de uma classe, o arquivo muda junto.
- **Mudar de lugar:** recorte com **Ctrl + X** e cole na outra classe. Copiar deixa duas cópias, e aí começa tudo de novo.
- **Voltar atrás:** **Ctrl + Z** desfaz, e o commit da aula passada está no Git.

O Git percebe quando um arquivo só mudou de nome. Depois do `git add .`, o `git status --short` mostra `R`, de *renamed*:

```text
A  Maquinas/Equipamento.cs
R  Maquinas/Maquina.cs -> Maquinas/Prensa.cs
```

## 15. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS7036`: não há nenhum argumento fornecido que corresponda ao parâmetro necessário `'nome'` | O construtor da derivada não passa nada para a base | Depois dos parênteses: `: base(nome)` |
| `CS0272`: não pode ser usado neste contexto porque o acessador set é inacessível | Deixei na derivada uma linha que grava num dado da base, como `Nome = nome;` | Apague: quem grava é a base |
| `CS0144`: não é possível criar uma instância do tipo abstrato | Fiz `new` da classe base | Crie uma derivada: `new Prensa(...)` |
| `CS1503`: não é possível converter de `Torno` para `Equipamento` | Esqueci `: Equipamento` depois do nome da classe | `public class Torno : Equipamento` |
| `CS1503`: não é possível converter de `int` para `string`, na linha do `base` | Troquei a ordem dentro do `base(...)` | Siga a ordem do construtor da base |
| `CS1729`: a base não contém um construtor que aceita 1 argumento | A classe base ficou sem construtor | Escreva o construtor da base |
| `CS1061`: `Equipamento` não contém uma definição para `CalcularSituacao` | Pedi, pela lista geral, algo que só um tipo tem | Use a lista daquele tipo |

#### Compila, mas o resultado está errado

| O que aparece | Por quê | O que fazer |
|---|---|---|
| Aviso `CS0108`, "oculta o membro herdado", e o nome das prensas em branco na tela | O dado `Nome` ficou nas **duas** classes. A base preenche o dela; o da prensa fica vazio | Apague o repetido da derivada |
| Três avisos `CS0108`, e o Milo continua com **-30** | As duas peças entraram, mas a cópia antiga ficou inteira no `Mago` | Apague da derivada tudo o que já está na base |

> **Hoje, leia os avisos amarelos.** O programa roda com eles, mas o `CS0108` quase sempre é sobra de código copiado.

## 16. Onde isso aparece na indústria

Você já usa herança desde a Aula 3. O `ArgumentException` e o `InvalidOperationException`, que os seus métodos lançam, são derivados de `Exception`: todo erro do C\# **é uma** `Exception` e tem uma mensagem.

Na segunda metade do ano, cada página do site vai herdar de uma classe do ASP.NET Core. O que toda página sabe fazer já vem pronto, e você escreve só o que é da sua.

**Cuidado com o exagero.** Herança serve quando a frase "é um" é verdade e continua verdade amanhã. Só para aproveitar duas linhas de código, não compensa.

## 17. Resumo e palavras novas

- O que é igual mora na **classe base**. A **classe derivada** só escreve o que é dela.
- Teste a frase: "todo ___ **é um** ___".
- Duas peças na derivada: `: Base` depois do nome da classe e `: base(...)` depois do construtor.
- `abstract`: a classe serve só de base, e ninguém faz `new` dela.
- Uma lista da base aceita todas as derivadas, e enxerga só o que é comum.
- No diagrama, o **triângulo vazio** encosta na base. Sem número.

| Palavra | O que quer dizer |
|---|---|
| Herança | Uma classe aproveita os dados e os métodos de outra |
| Classe base | A que guarda o que é comum |
| Classe derivada | A que herda e acrescenta o que é dela |
| `: base(...)` | Passa os dados para o construtor da base |
| Classe abstrata (`abstract`) | Serve só de base: não se cria com `new` |
| Refatorar | Melhorar a organização sem mudar o que o programa faz |

## 18. Verifique o que aprendeu

Leia o programa da garagem:

<!-- programa: garagem -->
```csharp
Moto faisca = new Moto("Faísca", 160);
Van turma = new Van("Van da turma", 12);

faisca.Rodar(30);
faisca.Rodar(15);
turma.Rodar(80);

List<Veiculo> garagem = new List<Veiculo>();
garagem.Add(faisca);
garagem.Add(turma);

int total = 0;

foreach (Veiculo veiculo in garagem)
{
    Console.WriteLine($"{veiculo.Modelo}: {veiculo.Km} km");
    total = total + veiculo.Km;
}

Console.WriteLine($"Garagem: {total} km");

abstract class Veiculo
{
    public string Modelo { get; private set; }
    public int Km { get; private set; }

    public Veiculo(string modelo)
    {
        Modelo = modelo;
    }

    public void Rodar(int km)
    {
        Km = Km + km;
    }
}

class Moto : Veiculo
{
    public int Cilindradas { get; private set; }

    public Moto(string modelo, int cilindradas) : base(modelo)
    {
        Cilindradas = cilindradas;
    }
}

class Van : Veiculo
{
    public int Lugares { get; private set; }

    public Van(string modelo, int lugares) : base(modelo)
    {
        Lugares = lugares;
    }
}
```

1. O que aparece na tela?
2. Qual é a classe base? Quais são as derivadas?
3. Quem preenche o `Modelo` da van: o construtor da `Van` ou o da `Veiculo`?
4. O método `Rodar` foi escrito quantas vezes? Quantas classes usam?
5. A linha `Veiculo carro = new Veiculo("Carro");` compila? Por quê?
6. Dentro do `foreach`, dá para mostrar `veiculo.Lugares`? Por quê?
7. O que acontece se alguém apagar o `: base(modelo)` da `Moto`?
8. Escreva a classe `Bicicleta`, que também é um veículo e tem o número de marchas.
9. Desenhe as três caixas, só com os nomes, com os triângulos e o `{abstract}` no lugar certo.
10. A van leva passageiros. `Passageiro` deve herdar de `Van`? Faça o teste da frase e diga que sinal vai no diagrama.
