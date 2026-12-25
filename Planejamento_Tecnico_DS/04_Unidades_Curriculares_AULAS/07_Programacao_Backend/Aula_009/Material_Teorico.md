# Aula 9 — Material teórico: polimorfismo e interface

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 25/12/2026. As telas do console e do Visual Studio são as reais.

## 1. Onde paramos: a lista não sabia pedir

Na Aula 8, a lista `equipamentos` guardava prensas e tornos juntos. Mas só mostrava o que todos têm: nome, ano e status. Para mostrar a situação, foram precisas **duas tabelas**, uma de cada tipo.

Muita gente resolve isso com um dado `Tipo` e uma **fila de `if`**: "se for guerreiro, faz assim; se for mago, faz assado; senão…". Funciona, até alguém ser esquecido:

<img src="img/fila_de_if.png" alt="Tabela com três colunas, guerreiro, mago e arqueiro, e duas linhas, Atacar e Defender. Em Defender, o arqueiro aparece em vermelho com cria uma barreira de magia: foi esquecido no else" width="600">

A Nina é arqueira e se defende com magia. O programa **não avisou**: ela caiu no `else`. E a fila se repete em cada ação. Com dez ações, quando chega um tipo novo, são dez filas para lembrar.

## 2. Um pedido, muitas respostas

Pense no treino do time. O técnico grita **"treinem!"** uma vez. O goleiro defende pênaltis, o atacante chuta a gol. O técnico não vai de um em um perguntar a posição e explicar o que fazer. **Cada um já sabe o seu.**

<img src="img/mesmo_pedido.png" alt="Um balão com Ataquem! e setas para Bruna, guerreira, golpe de espada; Milo, mago, bola de fogo; Nina, arqueira, flecha certeira; e Lia, curandeira, cura o grupo" width="600">

Isso se chama **polimorfismo**: o mesmo pedido, e cada objeto responde do seu jeito. A palavra vem do grego e quer dizer "muitas formas".

## 3. A base promete, a derivada responde

São **duas palavras**, uma em cada lado:

<img src="img/promessa_e_resposta.png" alt="Em cima, Personagem promete: public abstract string Atacar com ponto e vírgula, sem chaves, porque a base não sabe como. Embaixo, Guerreiro, Mago e Arqueiro respondem com public override string Atacar, cada um com o seu return" width="620">

1. Na base, **`abstract`**: "todo personagem ataca, mas eu não sei como". O método termina em **ponto e vírgula**, sem chaves.
2. Na derivada, **`override`**: "esta é a minha resposta". O método tem o mesmo nome, os mesmos parênteses e o mesmo tipo de resposta.

Execute este programa inteiro:

<!-- programa: ataque -->
```csharp
List<Personagem> grupo = new List<Personagem>();
grupo.Add(new Guerreiro("Bruna"));
grupo.Add(new Mago("Milo"));

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"{personagem.Nome}: {personagem.Atacar()}");
}

abstract class Personagem
{
    public string Nome { get; private set; }

    public Personagem(string nome)
    {
        Nome = nome;
    }

    public abstract string Atacar();
}

class Guerreiro : Personagem
{
    public Guerreiro(string nome) : base(nome)
    {
    }

    public override string Atacar()
    {
        return "golpe de espada, 30 de dano";
    }
}

class Mago : Personagem
{
    public int Mana { get; private set; }

    public Mago(string nome) : base(nome)
    {
        Mana = 60;
    }

    public override string Atacar()
    {
        Mana = Mana - 20;
        return "bola de fogo, 45 de dano";
    }
}
```

```text
Bruna: golpe de espada, 30 de dano
Milo: bola de fogo, 45 de dano
```

Repare no `foreach`: **nenhum `if`** pergunta o tipo. E o `Atacar` do mago ainda gasta mana, que só ele tem.

## 4. Quem escolhe a resposta é o objeto

Dentro do `foreach`, a variável é um `Personagem`. Como o programa sabe que é a bola de fogo?

<img src="img/quem_escolhe.png" alt="personagem.Atacar(): à esquerda, a variável, do tipo Personagem, diz o que dá para pedir: Nome, Vida, ReceberDano e Atacar. À direita, o objeto, do tipo Mago, diz como fazer: o Atacar do Mago, bola de fogo" width="620">

- **A variável** diz o que dá para **pedir**. Por ela, não dá para ver a `Mana`.
- **O objeto** diz **como fazer**. Ele nasceu com `new Mago(...)` e continua sendo um mago, em qualquer lista.

## 5. A lista de erros vira lista de tarefas

O que acontece se a base prometer e ninguém responder? O programa não compila, e a mensagem diz **quem falta**:

<img src="img/vs_tres_devem.png" alt="Visual Studio: a linha public class Guerreiro, dois-pontos, Personagem está sublinhada e marcada com 1. Na Lista de Erros, marcados com 2, três CS0534: Arqueiro, Guerreiro e Mago não implementam membro abstrato herdado Personagem.Atacar()" width="620">

1. O `Guerreiro` está sublinhado: ele é um personagem e ainda não respondeu.
2. Três erros `CS0534`: "**não implementa membro abstrato herdado**". Implementar é escrever o método que foi prometido.

Compare com a fila de `if`. Lá, o esquecido passava calado. Aqui, o C\# **não deixa esquecer**. Escreva um `override`, e a lista diminui.

## 6. Chegou um tipo novo

A curandeira Lia entra no grupo. O que muda?

1. Uma classe nova, `Curandeiro : Personagem`, com o seu `Atacar`.
2. Uma linha no `Program.cs`, para criar a Lia e pôr na lista.

E o `foreach`? **Não muda.** A classe `Personagem`? **Não muda.** As outras? **Não mudam.** Código que já funcionava continua sem ninguém mexer nele.

## 7. Uma resposta para quem não tem a sua: `virtual`

Às vezes, quase todos respondem igual, e só um é diferente. A base pode dar a **resposta padrão**, com `virtual`:

```csharp
public virtual string Defender()          // na classe Personagem
{
    return "se protege com os braços";
}
```

Quem quiser outra escreve o `override`. Quem não quiser não escreve nada:

```text
O GRUPO SE DEFENDE
- Bruna: levanta o escudo
- Milo: se protege com os braços
- Nina: se protege com os braços
- Lia: se protege com os braços
```

| Na base | Tem corpo? | A derivada… |
|---|---|---|
| `abstract` | Não, termina em `;` | **deve** responder |
| `virtual` | Sim, é a resposta padrão | **pode** responder |

Na dúvida, use `abstract`: o C\# avisa quem faltou. Com `virtual`, o esquecido volta a passar calado.

## 8. É da família ou só sabe fazer?

A bola de fogo explode numa sala. Acerta os personagens e também um **barril**. O barril recebe dano, mas não ataca, não tem vida e não é um personagem. Se ele herdasse de `Personagem`, o C\# ia cobrar: *como o barril ataca?*

O barril não é da **família**. Ele só tem a mesma **habilidade**.

<img src="img/familia_ou_habilidade.png" alt="À esquerda, É UM, mesma família: Guerreiro, Mago e Arqueiro ligados por linha cheia à classe base Personagem. À direita, SABE, mesma habilidade: Personagem, Barril e Porta ligados por linha tracejada à interface IAtingivel" width="620">

Faça a pergunta: **o que junta os dois?**

- "São da mesma família": a frase "todo ___ **é um** ___" é verdade. Use a **classe base**.
- "Só sabem fazer a mesma coisa": a frase certa é "___ **sabe** ___". Use a **interface**.

## 9. A interface é um contrato

**Interface** é uma lista do que alguém sabe fazer, sem dizer como. Pense num contrato: quem assina se compromete.

<img src="img/contrato.png" alt="Folha de contrato IAtingivel com duas cláusulas: string Nome, um nome para mostrar; void ReceberDano, um jeito de receber dano. Embaixo: o contrato não diz como fazer, o como é de quem assina. Ao lado, as assinaturas: Personagem perde Vida; Barril fica em pedaços; Porta fica arrombada" width="600">

```csharp
public interface IAtingivel
{
    string Nome { get; }
    void ReceberDano(int pontos);
}
```

- O nome começa com **I** maiúsculo, de interface. É o costume de quem usa C\#.
- **Não tem `public`** nas linhas de dentro: o contrato já é público.
- **Não tem chaves** nos métodos: só ponto e vírgula.
- Só `{ get; }` no dado. O contrato pede para **ler** o nome. Gravar é problema de cada um.

Para criar o arquivo no Visual Studio, use **Adicionar > Classe**, com o nome `IAtingivel.cs`, e troque a palavra `class` por `interface`.

## 10. Assinar e cumprir

A classe assina o contrato com **dois-pontos**, o mesmo sinal da herança. Se só assinar, o C\# cobra:

<img src="img/vs_contrato_vazio.png" alt="Visual Studio: a linha public class Barril, dois-pontos, IAtingivel está marcada com 1. Na Lista de Erros, marcados com 2, dois CS0535: Barril não implementa membro de interface IAtingivel.Nome e IAtingivel.ReceberDano(int)" width="620">

1. O barril assinou.
2. Faltam as duas cláusulas: `Nome` e `ReceberDano`.

Agora ele cumpre, do jeito dele:

```csharp
public class Barril : IAtingivel
{
    public string Nome { get; private set; }
    public string Estado { get; private set; }

    public Barril(string nome)
    {
        Nome = nome;
        Estado = "inteiro";
    }

    public void ReceberDano(int pontos)
    {
        Estado = "em pedaços";
    }
}
```

Repare: **não tem `override`**. O `override` troca uma resposta que veio da base. A interface não tem resposta nenhuma para trocar. Basta escrever o método com `public`.

E a classe `Personagem`? Já tinha `Nome` e `ReceberDano`. Ela só **assina**, e nada mais muda:

```csharp
public abstract class Personagem : IAtingivel
```

Uma lista de `IAtingivel` aceita todos os que assinaram: guerreiros, magos, barris e portas.

## 11. Classe abstrata ou interface?

| | Classe abstrata | Interface |
|---|---|---|
| A frase | todo ___ **é um** ___ | ___ **sabe** ___ |
| O que junta | a mesma família | a mesma habilidade |
| O que entrega pronto | dados, construtor e métodos | nada: só a lista do que é preciso ter |
| Quantas por classe | **uma** | quantas precisar |
| Quem não responde | `CS0534` | `CS0535` |
| Dá para fazer `new`? | Não | Não |

As duas podem trabalhar juntas. A base vem **primeiro**, e as interfaces, depois da vírgula:

```csharp
class Cachorro : Animal, ILavavel
```

## 12. Um exemplo inteiro: na tomada

O projeto `Codigo_Fonte/Exemplo_NaTomada` tem um celular, um patinete elétrico e um controle de videogame. Não são da mesma família, mas todos recarregam.

<img src="img/diagrama_tomada.png" alt="Diagrama: a interface IRecarregavel, com Nome e CalcularMinutos. Celular, Patinete e Controle, embaixo, com linhas tracejadas que se juntam num triângulo vazio encostado na interface" width="560">

```csharp
foreach (IRecarregavel aparelho in naTomada)
{
    Console.WriteLine($"- {aparelho.Nome}: faltam {aparelho.CalcularMinutos()} min");
}
```

```text
NA TOMADA
- Celular da Bia: faltam 45 min
- Patinete do Téo: faltam 200 min
- Controle do videogame: faltam 90 min
```

O patinete demora 4 minutos para cada 1%. O controle nem tem o dado `Bateria`: responde sempre 90. **A conta é de cada um. O pedido é igual.**

Há também o `Exemplo_TreinoDoTime`, com a classe abstrata `Jogador` e o método `Treinar`.

## 13. Três sinais novos no diagrama

<img src="img/tres_sinais_novos.png" alt="Interface: caixa com a palavra interface entre aspas angulares em cima do nome. Assinar o contrato: linha tracejada com triângulo vazio na interface. Método abstrato: em itálico, na caixa da base" width="620">

- **`«interface»`** em cima do nome. A caixa pronta é verde.
- **Linha tracejada com triângulo vazio.** O triângulo encosta na **interface**. Leia da classe para a interface: "o quadro **sabe** se inspecionar". Também não tem número.
- **Método abstrato em itálico.** Clique **uma vez** na linha do método e tecle **Ctrl + I**.

As peças estão em `Atividades/drawio/Pecas_Interface.drawio`. Prender a linha é igual à Aula 8: primeiro o triângulo na interface, depois a outra ponta na classe.

## 14. Do jogo para a oficina

| No jogo | Na oficina |
|---|---|
| "Ataquem!" | "Façam a sua inspeção!" |
| `Personagem` promete `Atacar` | `Equipamento` promete `Inspecionar` |
| `Guerreiro` e `Mago` respondem | `Prensa` e `Torno` respondem |
| O barril recebe dano, mas não é personagem | O quadro de ferramentas passa por inspeção, mas não é equipamento |
| `IAtingivel` | `IInspecionavel` |
| Chegou a curandeira: o `foreach` não mudou | Chegou uma medida nova: o relatório não mudou |

Com a interface, o relatório da manhã tem **um `foreach` só**, para tudo o que passa por inspeção:

<img src="img/lista_da_inspecao.png" alt="A lista inspecoes, de IInspecionavel, guarda PRENSA-02, TORNO-02 e QUADRO-01. Em todos, Nome e Inspecionar estão marcados: é só o que a lista enxerga. Cada um responde com a sua medida" width="600">

A prensa responde com a temperatura, o torno com a rotação e o quadro com a contagem das ferramentas.

## 15. Código limpo: qual `if` sai e qual fica?

Polimorfismo não acaba com o `if`. Ele acaba com **um tipo** de `if`:

| O `if` pergunta… | Exemplo | O que fazer |
|---|---|---|
| **"que tipo você é?"** | `if (Tipo == "mago")` | Trocar: cada tipo responde no seu `override` |
| **"passou do limite?"** | `if (UltimaLeitura > LimiteDeTemperatura)` | Deixar: é uma regra, e mora na classe dona do dado |

Um sinal de alerta: a mesma fila de `if` aparece em **mais de um lugar**. Outro: para receber um tipo novo, você precisa **procurar** onde mexer.

## 16. Erros comuns

| O que aparece | Por quê | O que fazer |
|---|---|---|
| `CS1061`: `Personagem` não contém uma definição para `Atacar` | Pedi pela lista algo que a base não prometeu | `public abstract string Atacar();` na base |
| `CS0534`: não implementa membro abstrato herdado | A derivada não respondeu, ou errei o nome do método | Escreva o `override` com o mesmo nome |
| Aviso `CS0114` junto com `CS0534` | O método está lá, mas falta a palavra `override` | `public override string Atacar()` |
| `CS0115`: não encontrado nenhum método adequado para substituição | Escrevi `override` com o nome errado, ou num método que veio de interface | Confira o nome; na interface, apague o `override` |
| `CS0500`: não pode declarar um corpo | Pus chaves no método abstrato | Só ponto e vírgula |
| `CS0513`: é abstrato, mas está contido no tipo não abstrato | A classe base ficou sem `abstract` | `public abstract class ...` |
| `CS0508`: tipo de retorno deve ser `string` | A resposta é de outro tipo | O mesmo tipo da base |
| `CS0535`: não implementa membro de interface | Assinei e não escrevi tudo | Escreva o que a mensagem diz |
| `CS0737`: ... pois não é público | Faltou `public` no método que cumpre o contrato | `public void ReceberDano(...)` |
| `CS1503`: não é possível converter de `Barril` para `IAtingivel` | A classe tem o método, mas **não assinou** | `: IAtingivel` depois do nome da classe |
| `CS0246`: `IInspecionavel` não pode ser encontrado | A interface está em outra pasta | `using SA1_CadastroDaOficina.Inspecoes;` |

> **Hoje, o aviso `CS0114` é importante.** Com `virtual`, o programa compila só com o aviso, e responde o padrão no lugar da resposta que você escreveu.

## 17. Onde isso aparece na indústria

- **Pagamento numa loja.** Pix, cartão e boleto são pagos de jeitos diferentes. A tela de compra só pede "pagar". Quando chega uma forma nova, a tela não muda.
- **O próprio C\#.** A `List` assina um contrato chamado `IEnumerable`. O `foreach` funciona com tudo o que assina esse contrato.
- **As páginas do site**, na segunda metade do ano. O ASP.NET Core recebe o pedido, e cada página responde do seu jeito.

**Cuidado com o exagero.** Interface com um só assinante, e sem outro à vista, é papel a mais. Espere aparecer o segundo.

## 18. Resumo e palavras novas

- **Polimorfismo:** um pedido só, e cada objeto responde do seu jeito.
- Na base, `abstract` promete. Na derivada, `override` responde.
- A variável diz o que dá para pedir. O objeto diz como fazer.
- `virtual` é a resposta padrão: responde quem quiser.
- Mesma família: **classe base**. Mesma habilidade: **interface**.
- A interface é um contrato. Assinou, tem que cumprir, com `public` e sem `override`.
- No diagrama: `«interface»`, linha tracejada com triângulo vazio e método abstrato em itálico.

| Palavra | O que quer dizer |
|---|---|
| Polimorfismo | O mesmo pedido, com muitas formas de responder |
| Método abstrato | Promessa da base, sem corpo |
| `override` | A resposta da derivada, no lugar da que veio da base |
| `virtual` | Método da base com resposta padrão, que pode ser trocada |
| Interface | Contrato: o que é preciso saber fazer, sem dizer como |
| Implementar | Escrever o que a base ou a interface pediu |

## 19. Verifique o que aprendeu

Leia o programa. De manhã, o pet shop e o lava-rápido funcionam no mesmo galpão:

<!-- programa: galpao -->
```csharp
Cachorro thor = new Cachorro("Thor");
Gato mia = new Gato("Mia");
Carro fusca = new Carro("Fusca");

List<Animal> animais = new List<Animal>();
animais.Add(thor);
animais.Add(mia);

foreach (Animal animal in animais)
{
    Console.WriteLine($"{animal.Nome} diz {animal.Falar()}");
}

List<ILavavel> banho = new List<ILavavel>();
banho.Add(thor);
banho.Add(fusca);

foreach (ILavavel item in banho)
{
    Console.WriteLine($"{item.Nome}: {item.Lavar()}");
}

interface ILavavel
{
    string Nome { get; }
    string Lavar();
}

abstract class Animal
{
    public string Nome { get; private set; }

    public Animal(string nome)
    {
        Nome = nome;
    }

    public abstract string Falar();
}

class Cachorro : Animal, ILavavel
{
    public Cachorro(string nome) : base(nome)
    {
    }

    public override string Falar()
    {
        return "au au";
    }

    public string Lavar()
    {
        return "água morna e xampu";
    }
}

class Gato : Animal
{
    public Gato(string nome) : base(nome)
    {
    }

    public override string Falar()
    {
        return "miau";
    }
}

class Carro : ILavavel
{
    public string Nome { get; private set; }

    public Carro(string nome)
    {
        Nome = nome;
    }

    public string Lavar()
    {
        return "jato de água e cera";
    }
}
```

1. O que aparece na tela?
2. Qual método foi prometido pela base? Quem respondeu?
3. Por que `Falar` tem `override` e `Lavar` não tem?
4. O que acontece se alguém apagar o método `Falar` do `Gato`?
5. A linha `banho.Add(mia);` compila? Por quê?
6. No segundo `foreach`, dá para mostrar `item.Falar()`? Por quê?
7. O carro deveria herdar de `Animal`, já que também toma banho? Responda com as frases "é um" e "sabe".
8. Escreva a classe `Papagaio`, que é um animal e fala "loro quer biscoito". O que muda no primeiro `foreach`?
9. Desenhe as cinco caixas, só com os nomes. Ponha `«interface»`, `{abstract}`, as linhas cheias e as tracejadas.
10. Um colega propôs um dado `Tipo` em `Animal` e uma fila de `if` no `Falar`. Escreva duas razões para não fazer assim.
