# Gabarito — Aula 9 (BE-A009) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a009.py testar`).
>
> - Foram testados 67 programas (exemplos, pontos de partida, passos das atividades, soluções, testes e versões com erro). 39 compilaram; 28 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `32c959c`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (diagramas).

---

## 1. AT01 — A fila de if

| | `Atacar()` | `Defender()` |
|---|---|---|
| Bruna | golpe de espada | levanta o escudo |
| Milo | bola de fogo | cria uma barreira de magia |
| Nina | flecha certeira | **cria uma barreira de magia** |

| Pergunta | Resposta |
|---|---|
| 2. O que está estranho | A Nina é arqueira e se defende com magia. Ela caiu no `else` do `Defender` |
| 3. O programa avisou? | **Não.** Compila e executa |
| 4. Em quantos métodos mexer | **Dois:** `Atacar` e `Defender`. Com dez ações, **dez** |
| 5. Quem deveria saber | O próprio **arqueiro** |

**A resposta 5 é a do dia.** Se ninguém disser "o arqueiro", não corrija: volte a ela no fim da AT02.

**O defeito é de propósito.** Quem escreveu o `Defender` se esqueceu de um tipo, e o `else` o engoliu calado. Não deixe consertar com mais um `else if`.

## 2. AT02 — O mesmo pedido

As respostas são livres. Alguns exemplos, para o caso de um grupo travar:

| Carta | Comece o trabalho! | Se proteja! | Comemore! |
|---|---|---|---|
| Goleira | Defendo dez chutes | Fecho o ângulo | Corro até a bandeirinha |
| Guitarrista | Afino as cordas | Ponho o protetor de ouvido | Faço um solo |
| Cozinheiro | Acendo o fogão | Uso a luva térmica | Bato na panela |
| Streamer | Ligo a câmera | Bloqueio o comentário ofensivo | Solto os confetes na tela |
| Bombeira | Confiro a mangueira | Visto o capacete | Toco a sirene |
| Motorista de ônibus | Ligo o motor | Ponho o cinto | Buzino duas vezes |
| Mágico | Embaralho as cartas | Sumo na fumaça | Tiro um coelho da cartola |

| Para fechar | Resposta |
|---|---|
| Quem fez o pedido precisou saber quem era quem? | **Não** |
| Entrou a carta inventada: o pedido mudou? O que mudou? | **Não.** Entrou uma resposta nova, e só |
| O que está diferente da AT01 | Lá, uma classe só sabia a resposta de todos. Aqui, **cada um sabe a sua** |

## 3. AT03 — Todos atacam, cada um do seu jeito

Solução: `Codigo/AT03_TodosAtacam_solucao`. Na `Personagem`, uma linha. Em cada derivada, um método:

```csharp
// Personagem
public abstract string Atacar();

// Mago
public override string Atacar()
{
    LancarMagia();
    return "bola de fogo, 45 de dano";
}

// Arqueiro
public override string Atacar()
{
    Atirar();
    return "flecha certeira, 20 de dano";
}
```

```csharp
    public class Curandeiro : Personagem
    {
        public Curandeiro(string nome) : base(nome)
        {
        }

        public override string Atacar()
        {
            return "não ataca: cura o grupo, 25 de vida";
        }
    }
```

| Passo | Resposta |
|---|---|
| 1 | O **Personagem**: CS1061. O `foreach` só pede o que a base promete |
| 2 | **Três**: Arqueiro, Guerreiro e Mago |
| 3 | **Dois** |
| 5 | **Nenhum** |
| 6 | **Nenhuma** linha, nem no `foreach` nem na `Personagem`. Mudaram só a criação da Lia e o `Add` |
| 7 | O aviso CS0114 manda **adicionar a palavra `override`**. O erro que vem junto é o CS0534 |
| 8 | **Não dá** para esquecer. O **Visual Studio** avisa, antes de o programa executar |

A tela do passo 6:

```text
O GRUPO ATACA
- Bruna: golpe de espada, 30 de dano
- Milo: bola de fogo, 45 de dano
- Nina: flecha certeira, 20 de dano
- Lia: não ataca: cura o grupo, 25 de vida
```

**No passo 6, o construtor vazio.** A `Curandeiro` não tem dado novo, e mesmo assim precisa do construtor, para passar o nome à base. Sem ele, aparece o CS7036 da Aula 8.

**A demonstração do `virtual`** (os últimos 3 minutos). Na `Personagem`:

```csharp
public virtual string Defender()
{
    return "se protege com os braços";
}
```

Na `Guerreiro`, o `override` com `"levanta o escudo"`. A tela, com quatro personagens:

```text
O GRUPO SE DEFENDE
- Bruna: levanta o escudo
- Milo: se protege com os braços
- Nina: se protege com os braços
- Lia: se protege com os braços
```

## 4. AT04 — A sala do barril

#### Parte A

| | Os dois | Resposta | Por quê |
|---|---|---|---|
| 1 | O guerreiro e o mago | **É um** | Os dois são personagens |
| 2 | O celular e o violão | **Sabe** | Os dois sabem tocar música |
| 3 | O gato e o cachorro | **É um** | Os dois são animais |
| 4 | O pato e o avião | **Sabe** | Os dois sabem voar |
| 5 | A prensa e o torno | **É um** | Os dois são equipamentos |
| 6 | A prensa e o quadro de ferramentas | **Sabe** | Os dois sabem passar por inspeção |

**Respostas que também valem.** Peça o motivo. "O gato e o cachorro sabem comer" é verdade, mas eles têm muito mais em comum: são da mesma família. Quando as duas placas servem, a família é a ligação mais forte.

**"O celular e o violão são coisas."** Tudo é uma coisa. Uma base que serve para tudo não ajuda ninguém: o que a classe `Coisa` teria dentro?

#### Parte B

Solução: `Codigo/AT04_SalaDoBarril_solucao`. A pasta `Cenario` fica assim:

```csharp
    public interface IAtingivel
    {
        string Nome { get; }
        void ReceberDano(int pontos);
    }
```

```csharp
    public class Porta : IAtingivel
    {
        public string Nome { get; private set; }
        public string Estado { get; private set; }

        public Porta(string nome)
        {
            Nome = nome;
            Estado = "trancada";
        }

        public void ReceberDano(int pontos)
        {
            Estado = "arrombada";
        }
    }
```

| Item | Resposta |
|---|---|
| 1 | O **`Atacar`**: CS0534. Barril não ataca |
| 3 | A tela **não mudou**. A `Personagem` já tinha o `Nome` e o `ReceberDano`: o contrato já estava cumprido |
| 4 | `IAtingivel.Nome` e `IAtingivel.ReceberDano(int)`: dois CS0535 |
| 8 | **Não.** A lista só enxerga o que está no contrato, e barril não tem vida: CS1061 |

**O barril usa o mesmo desenho da porta:** nasce `"inteiro"` e fica `"em pedaços"`. O valor dos `pontos` não é usado, e está certo: o contrato entrega o número, e cada um faz o que quiser com ele.

A tela, no fim:

```text
A BOLA DE FOGO EXPLODE NA SALA
- Bruna levou 45 de dano
- Milo levou 45 de dano
- Barril de óleo levou 45 de dano
- Porta do castelo levou 45 de dano
Bruna: 55 de vida
Barril de óleo: em pedaços
Porta do castelo: arrombada
```

A última linha é o que falta para quem fez a `Porta`: `Console.WriteLine($"{porta.Nome}: {porta.Estado}");`.

O diagrama do projeto, para o seu uso:

<img src="../../img/diagrama_sala.png" alt="IAtingivel, com linhas tracejadas saindo de Personagem, Barril e Porta; Personagem com as derivadas ligadas pelo triângulo de linha cheia" width="560">

## 5. AT05 — Façam a sua inspeção

Soluções completas: `Codigo/Turno_X` (quem fez o cartão X) e `Codigo/Turno_Y` (cartão Y).

#### Parte A

**Item 2.** Na `Equipamento`:

```csharp
public abstract string Inspecionar();
```

Aparecem dois erros CS0534 e dois avisos CS0114, um de cada para a `Prensa` e para a `Torno`. Falta a palavra **`override`** nas duas.

**Item 3.** No programa:

```csharp
Console.WriteLine();
Console.WriteLine("INSPEÇÃO DO DIA");

foreach (Equipamento equipamento in equipamentos)
{
    Console.WriteLine($"{equipamento.Nome,-12}{equipamento.Inspecionar()}");
}
```

**Item 4.** A `Torno`, igual à `Prensa`, com `UltimaRotacao`, `LimiteDeRotacao` e `rpm`.

**Item 6.** O começo do programa, depois das leituras:

```csharp
List<Equipamento> equipamentos = new List<Equipamento>();
equipamentos.Add(prensa02);
equipamentos.Add(prensa05);
equipamentos.Add(prensa08);
equipamentos.Add(prensa11);
equipamentos.Add(prensa12);
equipamentos.Add(torno01);
equipamentos.Add(torno02);
```

**Quantas linhas tem o `Program.cs`?** Os números do nosso gabarito, nos dois cartões. Os da dupla podem variar um pouco:

| Momento | Linhas |
|---|---|
| Começo da aula | 166 |
| Fim do item 4, com o relatório e as duas tabelas antigas | 175 |
| Fim da Parte A | **144** |
| Fim da Parte C, já com o quadro e a segunda medida | 166 |

**O programa diminuiu e faz mais.** É o melhor argumento do dia para o código limpo.

No cartão Y, a PRENSA-12 aparece antes da PRENSA-11, porque entrou antes na lista:

```text
INSPEÇÃO DO DIA
PRENSA-02   Dentro do limite: 76 °C (até 80)
PRENSA-05   Dentro do limite: 31 °C (até 95)
PRENSA-08   ACIMA DO LIMITE: 90 °C (até 70)
PRENSA-12   Dentro do limite: 75 °C (até 75)
PRENSA-11   Dentro do limite: 85 °C (até 85)
TORNO-01    Dentro do limite: 1800 rpm (até 2000)
TORNO-02    ACIMA DO LIMITE: 1650 rpm (até 1500)
```

#### Parte B

**Item 2.** Não é verdade: o quadro não tem ano, não tem status e não vai para a manutenção. Ele **sabe** passar por inspeção.

**Itens 3 e 5.** A pasta `Inspecoes`:

```csharp
namespace SA1_CadastroDaOficina.Inspecoes
{
    public interface IInspecionavel
    {
        string Nome { get; }
        string Inspecionar();
    }
}
```

```csharp
namespace SA1_CadastroDaOficina.Inspecoes
{
    public class QuadroDeFerramentas : IInspecionavel
    {
        public string Nome { get; private set; }
        public int Ganchos { get; private set; }      // um para cada ferramenta
        public int Penduradas { get; private set; }   // as que estavam no lugar

        public QuadroDeFerramentas(string nome, int ganchos)
        {
            if (ganchos < 1)
            {
                throw new ArgumentException($"Quadro inválido, {nome}: {ganchos} ganchos. Use 1 ou mais.");
            }

            Nome = nome;
            Ganchos = ganchos;
        }

        public void RegistrarContagem(int penduradas)
        {
            if (penduradas < 0 || penduradas > Ganchos)
            {
                throw new ArgumentException($"Contagem inválida no {Nome}: {penduradas} ferramentas. Use de 0 a {Ganchos}.");
            }

            Penduradas = penduradas;
        }

        public string Inspecionar()
        {
            if (Penduradas < Ganchos)
            {
                return $"INCOMPLETO: {Penduradas} de {Ganchos} ferramentas";
            }
            else
            {
                return $"Completo: {Penduradas} de {Ganchos} ferramentas";
            }
        }
    }
}
```

**Item 4.** `using SA1_CadastroDaOficina.Inspecoes;` no alto e `public abstract class Equipamento : IInspecionavel`. **Nada mais:** o `Nome` e o `Inspecionar` já estavam lá. A promessa `abstract` cumpre o contrato, e quem responde continua sendo cada derivada.

**Itens 6 a 8.** No programa:

```csharp
QuadroDeFerramentas quadro01 = new QuadroDeFerramentas("QUADRO-01", 24);
quadro01.RegistrarContagem(22);

List<IInspecionavel> inspecoes = new List<IInspecionavel>();   // cabe quem sabe se inspecionar

foreach (Equipamento equipamento in equipamentos)
{
    inspecoes.Add(equipamento);
}

inspecoes.Add(quadro01);

Console.WriteLine();
Console.WriteLine("INSPEÇÃO DO DIA");

foreach (IInspecionavel item in inspecoes)
{
    Console.WriteLine($"{item.Nome,-12}{item.Inspecionar()}");
}
```

O `foreach` que enche a lista ainda diz `Equipamento`, e está certo: é a lista dos equipamentos que ele percorre.

**Item 9: os testes.**

| Teste | Esperado | O que apareceu |
|---|---|---|
| T1 | Recusa | `Contagem inválida no QUADRO-01: 30 ferramentas. Use de 0 a 24.` |
| T2 | Não compila | CS1503: `não é possível converter de "...QuadroDeFerramentas" para "...Equipamento"` |
| T3 | Não compila | CS1061: `QuadroDeFerramentas` não tem `EnviarParaManutencao` |
| T4 (Parte C) | Muda | `TORNO-01    ACIMA DO LIMITE: 1800 rpm (até 2000), ferramenta 90% gasta (até 80)` |

**T2 e T3 são bons erros.** O quadro ficou fora da família, e o compilador não deixa ninguém tratá-lo como máquina.

#### Parte C

**Itens 1 a 3.** Depois de colar os blocos, muda só o `Inspecionar`. Na `Prensa`:

```csharp
public override string Inspecionar()
{
    string medidas = $"{UltimaLeitura} °C (até {LimiteDeTemperatura}), {UltimaVibracao} mm/s (até {LimiteDeVibracao})";

    if (UltimaLeitura > LimiteDeTemperatura || UltimaVibracao > LimiteDeVibracao)
    {
        return $"ACIMA DO LIMITE: {medidas}";
    }
    else
    {
        return $"Dentro do limite: {medidas}";
    }
}
```

Na `Torno`, a linha da medida e o `if`:

```csharp
string medidas = $"{UltimaRotacao} rpm (até {LimiteDeRotacao}), ferramenta {Desgaste}% gasta (até {DesgasteMaximo})";

if (UltimaRotacao > LimiteDeRotacao || Desgaste > DesgasteMaximo)
```

O nosso gabarito trocou `medida` por `medidas`, porque agora são duas. Manter `medida` também está certo.

**Item 4.** A PRENSA-11 passa para `ACIMA DO LIMITE`. A temperatura está no limite, 85 de 85, e passa. A vibração, não.

**Item 5.** **Zero, zero e zero.** Nem o `foreach`, nem a `Equipamento`, nem a `IInspecionavel`.

A tela do fim, no cartão X:

```text
INSPEÇÃO DO DIA
PRENSA-02   Dentro do limite: 76 °C (até 80), 4 mm/s (até 7)
PRENSA-05   Dentro do limite: 31 °C (até 95), 2 mm/s (até 7)
PRENSA-08   ACIMA DO LIMITE: 90 °C (até 70), 6 mm/s (até 7)
PRENSA-11   ACIMA DO LIMITE: 85 °C (até 85), 9 mm/s (até 7)
PRENSA-12   Dentro do limite: 75 °C (até 75), 3 mm/s (até 7)
TORNO-01    Dentro do limite: 1800 rpm (até 2000), ferramenta 35% gasta (até 80)
TORNO-02    ACIMA DO LIMITE: 1650 rpm (até 1500), ferramenta 60% gasta (até 80)
QUADRO-01   INCOMPLETO: 22 de 24 ferramentas
```

#### Parte D

Solução: `drawio/AT05_Oficina_v4_solucao.drawio`.

<img src="drawio/AT05_Oficina_v4_solucao.png" alt="Diagrama da oficina, versão 4: IInspecionavel em verde, com linhas tracejadas saindo de Equipamento e de QuadroDeFerramentas; Equipamento, abstrata, com Prensa e Torno; OrdemDeServico, Servico, Equipe e Tecnico como na versão 3" width="640">

| Caixa | Dados | Métodos |
|---|---|---|
| `IInspecionavel` (verde, `«interface»`) | `+ Nome: string` | `+ Inspecionar(): string` |
| `QuadroDeFerramentas` | `Nome`, `Ganchos`, `Penduradas` | o construtor (nome, ganchos), `RegistrarContagem`, `Inspecionar` |
| `Equipamento` | os que já estavam | os que já estavam, mais *`Inspecionar`*, em itálico |

- **Item 4.** O triângulo encosta na **IInspecionavel**. Assinaram a **Equipamento** e a **QuadroDeFerramentas**.
- **`Prensa` e `Torno` não têm linha tracejada.** Elas assinam por herança: a base já assinou.

#### O Git da dupla

A execução real, com duas pessoas fictícias, em duas pastas do mesmo computador. O commit da Parte A:

```text
> git commit -m "Cada equipamento faz a sua inspeção"
[main 32c959c] Cada equipamento faz a sua inspeção
 4 files changed, 24 insertions(+), 40 deletions(-)
```

Vinte e quatro linhas entraram e quarenta saíram. Mostre: **apagar também é um commit**.

```text
> git log --oneline
fa67cf9 Diagrama de classes, versão 4
f8b686a A inspeção confere duas medidas
640417d O quadro de ferramentas entra na inspeção
32c959c Cada equipamento faz a sua inspeção
41513f5 Diagrama de classes, versão 3
```

## 6. AT06 — A playlist misturada

Solução: `Codigo/AT06_PlaylistMisturada_solucao`.

- **Item 2.** **Quatro** classes: a base `Faixa` e uma para cada tipo. `Musica` toca do começo ao fim, `Podcast` continua de onde parou, `Audio` toca acelerado.
- **Item 3.** **Não.** A classe já diz o que cada um é.
- **Item 5.** A palavra é **`virtual`**. Só o `Audio` escreve o `override`.

```csharp
    public abstract class Faixa
    {
        public string Titulo { get; private set; }

        public Faixa(string titulo)
        {
            Titulo = titulo;
        }

        public abstract string Tocar();
    }
```

O extra do item 5, com `faixa.Baixar()` no fim da linha:

```text
Chuva no telhado: toca do começo ao fim, baixada
Histórias do vestiário: continua de onde parou, baixada
Recado da Nina: toca acelerado, não dá para baixar
```

<img src="img/at06_solucao.png" alt="Diagrama da playlist: Faixa, abstrata, com Musica, Podcast e Audio ligados pelo triângulo" width="420">

## 7. AT07 — O que vai em cada lacuna

| Passo | Lacunas, na ordem |
|---|---|
| 1 | `abstract`; `override` |
| 2 | `Equipamento`; `equipamentos`; `Inspecionar` |
| 3 | `UltimaRotacao`; `LimiteDeRotacao`; `medida` |
| 4 | `interface`; `Nome`; `string`; `IInspecionavel` |
| 5 | `IInspecionavel`; `1`; `ganchos`; `Ganchos`; `Ganchos` |
| 6 | `24`; `22`; `IInspecionavel`; `IInspecionavel`; `equipamento`; `quadro01`; `inspecoes` |
| 7 | `UltimaVibracao`; `LimiteDeVibracao`; `Desgaste`; `DesgasteMaximo` |
| 8 | `Inspecionar`; `Ganchos`; `RegistrarContagem`; `Inspecionar` |

## 8. BE-NP1b — O que esperar

Não há uma resposta única. O exemplo `Codigo/NP1b_CadaUmDoSeuJeito_exemplo` mostra o tamanho certo: três classes curtas, um dado próprio em cada uma, e a classe `Personagem` igual à do ponto de partida.

```text
HORA DE AGIR
- Gil faz o solo e quebra uma baqueta: sobram 3
- Mel canta Chuva no telhado e chama a plateia
- Zeca confere os 12 cabos do palco

ENERGIA QUE SOBROU
- Gil: 60
- Mel: 70
- Zeca: 90
```

| O que o aluno pode dizer na meia página | Está bom porque |
|---|---|
| "Nome, energia e gastar energia são de todos. Estão na `Personagem`" | Separou o comum |
| "As baquetas são só do baterista" | Separou o próprio |
| "O `foreach` só pede `Agir`. Quem sabe agir é cada um" | Explicou o polimorfismo sem a palavra |
| "Para um DJ, eu crio uma classe e uma linha no programa. Não mexo nas outras" | Entendeu para que serve |

- **O teste do roteiro.** Apagar o `Agir` de um tipo dá **CS0534**.
- **O objeto que também age, sem ser personagem.** O sinal é a **interface**, com o `Nome` e o `Agir`.
- **Se o aluno mudou a `Personagem`,** pergunte o que faltava nela. Às vezes ele achou algo comum de verdade, e isso merece elogio. O item N4 fica "ainda não", e o motivo vai na devolutiva.

## 9. Os erros testados

| Situação | O que aparece |
|---|---|
| Faltou `override` no `Guerreiro` | CS0534 e o aviso CS0114, que diz a palavra que falta |
| Digitou `Atakar` | CS0115: `não encontrado nenhum método adequado para substituição`, e o CS0534 |
| Chaves no método `abstract` | CS0500: `não pode declarar um corpo` |
| Esqueceu o ponto e vírgula da promessa | CS1002: `; esperado` |
| Promessa numa classe sem `abstract` | CS0513: `é abstrato, mas está contido no tipo não abstrato` |
| A resposta é um número, e a promessa, um texto | CS0508: `tipo de retorno deve ser "string"` |
| Assinou o contrato e não escreveu nada | CS0535, um para cada item |
| `override` no método que cumpre a interface | CS0115 |
| Faltou `public` no método que cumpre a interface | CS0737: `pois não é público` |
| Escreveu tudo, mas não assinou | CS1503, na linha do `Add` |
| `new IAtingivel()` | CS0144, o mesmo da classe abstrata |
| `private set` dentro da interface | CS0442 e vários CS0277 |
| `: IAtingivel, Personagem`, com a ordem trocada | CS1722: `Classe base "Personagem" deve vir antes de quaisquer interfaces` |
| Faltou o `using` da pasta `Inspecoes` | CS0246, várias vezes. O primeiro já conta |
| `alvo.Vida`, na sala | CS1061 |

**Se alguém perguntar:**

- **Pus chaves vazias no método da interface, e compilou.** É verdade: `void ReceberDano(int pontos) { }` vira uma resposta padrão que não faz nada. O C\# aceita, e quem esquecer de escrever o método não é avisado. Use ponto e vírgula.
- **Com `virtual`, esqueci o `override`, e compilou.** Também é verdade. Aparece só o aviso CS0114, e a Bruna responde "se protege com os braços": o programa usou o padrão. Por isso, na dúvida, `abstract`.
- **Dá para usar a resposta da base e acrescentar?** Dá: `return base.Defender() + " e levanta o escudo";`. Foi testado.
- **Uma classe pode assinar dois contratos?** Pode, com vírgula: `Barril : IAtingivel, IEmpurravel`. Foi testado. Base, só uma.
- **Por que não pôr tudo na classe base?** Porque o barril ganharia vida, ataque e nome de herói. A base dá coisas prontas. A interface só cobra.
- **O `is` não resolve?** Existe, e `if (item is Prensa)` compila. É a fila de `if` de volta, com outra roupa. O pedido do supervisor muda toda semana: cada mudança teria de achar todas as filas.

## 10. Material Teórico, seção 19 — Verifique o que aprendeu

1. A tela:

```text
Thor diz au au
Mia diz miau
Thor: água morna e xampu
Fusca: jato de água e cera
```

2. O `Falar`. Responderam o `Cachorro` e o `Gato`.
3. `Falar` troca uma promessa da **base**. `Lavar` cumpre um **contrato**: não havia resposta para trocar.
4. Não compila: CS0534, `"Gato" não implementa membro abstrato herdado "Animal.Falar()"`.
5. **Não.** A `Gato` não assinou o `ILavavel` (CS1503).
6. **Não.** A lista é de `ILavavel`, e o contrato só tem `Nome` e `Lavar` (CS1061).
7. **Não.** "Todo carro **é um** animal" é falso. O carro só **sabe** tomar banho, como o cachorro: é interface.
8. Uma resposta. No primeiro `foreach`, **nada** muda:

```csharp
class Papagaio : Animal
{
    public Papagaio(string nome) : base(nome)
    {
    }

    public override string Falar()
    {
        return "loro quer biscoito";
    }
}
```

9. `Animal`, com `{abstract}`, e as linhas cheias saindo de `Cachorro` e `Gato`, com o triângulo nela. `ILavavel`, com `«interface»`, e as linhas tracejadas saindo de `Cachorro` e `Carro`, com o triângulo nela.
10. Duas destas: a fila se repete em cada ação; um tipo esquecido passa calado; para incluir um tipo, é preciso mexer em código que já funcionava; uma classe só fica sabendo de todos os bichos.
