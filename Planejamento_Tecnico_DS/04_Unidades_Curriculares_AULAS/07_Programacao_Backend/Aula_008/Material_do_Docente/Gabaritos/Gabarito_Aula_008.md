# Gabarito — Aula 8 (BE-A008) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a008.py testar`).
>
> - Foram testados 48 programas (exemplo, pontos de partida, passos das atividades, soluções, testes e versões com erro). 30 compilaram; 18 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `031811c`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (diagramas).

---

## 1. AT01 — O guerreiro e o mago

| Pergunta | Resposta |
|---|---|
| 1. O que se repete | Os dados `Nome` e `Vida`; as linhas `Nome = nome;` e `Vida = 100;`; o método `ReceberDano` (o nome e a primeira linha) |
| 2. Só do guerreiro | `Escudos` e `UsarEscudo` |
| 2. Só do mago | `Mana` e `LancarMagia` |
| 3. A vida | Bruna: **0**. Milo: **-30** |
| 4. O que está estranho | Vida negativa, na classe **Mago**: falta o `if (Vida < 0)` |
| 5. Quantos arquivos | **Dez**, um para cada tipo |

```text
Bruna: 0 de vida, 2 escudo(s)
Milo: -30 de vida, 60 de mana
```

**A pergunta 5 é a do dia.** Quem respondeu "um, se eu fizer direito" chegou antes à ideia de hoje: peça para guardar.

**O defeito é de propósito.** Se alguém já consertou o `Mago`, tudo bem: na AT03, o projeto começa com o defeito de novo.

## 2. AT02 — É um ou tem?

| | Frase | Resposta | Por quê |
|---|---|---|---|
| 1 | A guitarra ... instrumento | **É um** | Toda guitarra é um instrumento |
| 2 | A banda ... músicos | **Tem** | A banda guarda vários: é a lista da Aula 7 |
| 3 | A moto ... veículo | **É um** | Toda moto é um veículo |
| 4 | A moto ... motor | **Tem** | O motor é uma parte da moto |
| 5 | Todo animal ... gato | **Nenhum** | Está ao contrário: todo **gato** é um animal |
| 6 | A playlist ... músicas | **Tem** | Guarda vários |
| 7 | O mago ... personagem | **É um** | Todo mago é um personagem |
| 8 | O mago ... guerreiro | **Nenhum** | Os dois são personagens, e um não é o outro |
| 9 | A ordem de serviço ... serviços | **Tem** | É o losango cheio da oficina |
| 10 | O torno ... equipamento | **É um** | É a AT05 |

**Para fechar.**

- **A frase própria.** Serve qualquer uma que continue verdadeira com "todo" na frente. Exemplos: "todo goleiro é um jogador", "todo jogo de corrida é um jogo".
- **A frase 5 na ordem certa:** "Todo **gato** é um **animal**".
- **O mago e o guerreiro.** Um mago não é um tipo de guerreiro. O que os dois têm em comum mora em outra classe, o personagem.

**Respostas que também valem.** Peça o motivo:

- "A guitarra **tem** instrumento": não. "Um instrumento tem cordas" é outra frase.
- "O mago é um guerreiro **no meu jogo**, porque ele luta": se a regra do jogo diz que todo mago usa escudo, a frase é verdadeira **naquele** jogo. No nosso, o mago não tem escudo.

## 3. AT03 — Os personagens do jogo

Solução: `Codigo/AT03_OsPersonagens_solucao`. As classes derivadas ficam curtas:

```csharp
    public class Mago : Personagem
    {
        public int Mana { get; private set; }

        public Mago(string nome) : base(nome)
        {
            Mana = 80;
        }

        public void LancarMagia()
        {
            Mana = Mana - 20;
        }
    }
```

```csharp
    public class Arqueiro : Personagem
    {
        public int Flechas { get; private set; }

        public Arqueiro(string nome) : base(nome)
        {
            Flechas = 10;
        }

        public void Atirar()
        {
            Flechas = Flechas - 1;
        }
    }
```

| Passo | Resposta |
|---|---|
| 2 | A mensagem pede o **nome**: a base precisa dele para nascer. CS7036 |
| 4 | O Milo aparece com **0**. Ninguém consertou conta nenhuma no `Mago`: a regra certa veio da base |
| 5 | **Nenhuma** vez |
| 6 | Não: escolhe guerreiro, mago ou arqueiro. O erro é o **CS0144** |
| 8 | O `Mana` **não** aparece: nem todo personagem tem mana |

As mensagens dos passos 2 e 6:

- CS7036: `Não há nenhum argumento fornecido que corresponda ao parâmetro necessário 'nome' de 'Personagem.Personagem(string)'`
- CS0144: `Não é possível criar uma instância do tipo abstrato ou da interface 'Personagem'`

A tela do passo 7:

```text
Bruna: 0 de vida, 2 escudo(s)
Milo: 0 de vida, 60 de mana
Nina: 55 de vida, 9 flecha(s)
O GRUPO
- Bruna: 0 de vida
- Milo: 0 de vida
- Nina: 55 de vida
```

**O Milo continua com -30 no passo 4?** O aluno pôs as duas peças e **não apagou** a cópia antiga. O programa compila, com três avisos `CS0108`. No passo 7, o mesmo Milo aparece com **100** de vida na lista do grupo:

```text
Milo: -30 de vida, 60 de mana
- Milo: 100 de vida
```

O Milo ficou com **duas** vidas: a do `Mago`, que levou o dano, e a do `Personagem`, em que ninguém mexeu. É um ótimo exemplo para mostrar a todos.

## 4. AT04 — Os jogos escolares

#### Parte A

Solução: `Codigo/AT04_JogosEscolares_solucao`.

```csharp
    public class Corredor : Atleta
    {
        public int Metros { get; private set; }

        public Corredor(string nome, int metros) : base(nome)
        {
            Metros = metros;
        }
    }
```

```csharp
    public class Nadador : Atleta
    {
        public string Estilo { get; private set; }

        public Nadador(string nome, string estilo) : base(nome)
        {
            Estilo = estilo;
        }
    }
```

| Item | Resposta |
|---|---|
| 1 | O dado `Metros` |
| 2 | Passa o **nome** |
| 4 | Na classe **Atleta**. Usam o corredor e o nadador |

O projeto começa com **11** erros, de propósito: o programa usa o que as duas classes ainda não têm. Todos somem quando as duas ficam prontas.

#### Parte B

Solução: `drawio/AT04_JogosEscolares_solucao.drawio`.

<img src="img/at04_solucao.png" alt="Atleta, abstrata, com Corredor e Nadador ligados pelo triângulo; Delegacao com losango vazio para Atleta" width="560">

| Item | Resposta |
|---|---|
| 3 | De **Delegacao** para **Atleta** |
| 4 | "A delegação **tem** vários atletas" |
| 5 | O número responde "quantos?". A herança responde "o que é?". A Bia não guarda um atleta: ela **é** um |

**O triângulo ficou no `Corredor`?** Foi preso ao contrário. Leia em voz alta, de baixo para cima: "o atleta é um corredor". **Ctrl + Z** ou arraste as duas pontas.

## 5. AT05 — A oficina recebe os tornos

Soluções completas: `Codigo/Turno_X` (quem fez o cartão X) e `Codigo/Turno_Y` (cartão Y).

#### Parte A

**Item 1. A tabela.**

| Dado ou método | Todo equipamento | Só a prensa |
|---|---|---|
| `Nome` | X | |
| `Ano` | X | |
| `Status` | X | |
| `TemperaturaMaxima` e `LimiteDeTemperatura` | | X |
| `UltimaLeitura` e `RegistrarLeitura` | | X |
| `CalcularSituacao` | | X |
| `EnviarParaManutencao` e `VoltarAOperar` | X | |
| `DescreverStatus` | X | |

**Itens 3 e 6.** `Maquinas/Equipamento.cs`:

```csharp
namespace SA1_CadastroDaOficina.Maquinas
{
    public abstract class Equipamento
    {
        public string Nome { get; private set; }
        public StatusDaMaquina Status { get; private set; }
        public int Ano { get; private set; }

        public Equipamento(string nome, int ano)
        {
            Nome = nome;
            Ano = ano;
            Status = StatusDaMaquina.Operando;
        }

        // EnviarParaManutencao, VoltarAOperar e DescreverStatus: iguais aos da Aula 4
    }
}
```

**Item 4.** O que muda em `Maquinas/Prensa.cs`:

```csharp
    public class Prensa : Equipamento
    {
        const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

        public int LimiteDeTemperatura { get; private set; }   // em °C
        public int UltimaLeitura { get; private set; }         // em °C

        public Prensa(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > TemperaturaMaxima)
            {
                throw new ArgumentException($"Limite inválido na {nome}: {limite} °C. Use de 1 a {TemperaturaMaxima}.");
            }

            LimiteDeTemperatura = limite;
        }
```

- **Entre o item 3 e o 4, o projeto não compila,** e é esperado: o programa procura na `Prensa` o que acabou de sair dela.
- **Item 5.** A tela é a do fim da Aula 7, sem nenhuma diferença. Foi comparada nos dois cartões.
- **Item 6.** `abstract`.
- **O limite inválido.** O construtor da base trabalha **antes** da recusa. Não muda nada: se o `throw` acontece, o objeto não chega a existir para o programa.

#### Parte B

```csharp
        public Equipamento Equipamento { get; private set; }

        public OrdemDeServico(int numero, Equipamento equipamento)
        {
            Numero = numero;
            Equipamento = equipamento;
```

**O dado e o tipo com o mesmo nome?** Pode: `public Equipamento Equipamento`. O primeiro é o tipo; o segundo, o nome do dado. O C\# separa os dois.

**Item 3.** Só o título muda:

```text
Ordem  Equipamento Status         Técnico       Tempo
```

#### Parte C

**Item 2.** `Maquinas/Torno.cs`:

```csharp
namespace SA1_CadastroDaOficina.Maquinas
{
    public class Torno : Equipamento
    {
        const int RotacaoMaxima = 3000;   // em rpm: o que o contador consegue medir

        public int LimiteDeRotacao { get; private set; }   // em rpm
        public int UltimaRotacao { get; private set; }     // em rpm

        public Torno(string nome, int limite, int ano) : base(nome, ano)
        {
            if (limite < 1 || limite > RotacaoMaxima)
            {
                throw new ArgumentException($"Limite inválido no {nome}: {limite} rpm. Use de 1 a {RotacaoMaxima}.");
            }

            LimiteDeRotacao = limite;
        }

        public void RegistrarRotacao(int rotacao)
        {
            if (rotacao < 0 || rotacao > RotacaoMaxima)
            {
                throw new ArgumentException($"Rotação inválida no {Nome}: {rotacao} rpm. Use de 0 a {RotacaoMaxima}.");
            }

            UltimaRotacao = rotacao;
        }

        public string CalcularSituacao()
        {
            if (UltimaRotacao > LimiteDeRotacao)
            {
                return "ACIMA DO LIMITE";
            }
            else
            {
                return "Dentro do limite";
            }
        }
    }
}
```

**Itens 4 e 6.** No programa:

```csharp
Torno torno01 = new Torno("TORNO-01", 2000, 2025);
Torno torno02 = new Torno("TORNO-02", 1500, 2026);
torno01.RegistrarRotacao(1800);
torno02.RegistrarRotacao(1650);

List<Torno> tornos = new List<Torno>();
tornos.Add(torno01);
tornos.Add(torno02);
```

```csharp
OrdemDeServico ordem105 = new OrdemDeServico(105, torno02);
ordem105.AdicionarServico("Trocar a ferramenta de corte", 25);
```

**Nada** muda na `OrdemDeServico`. É o ponto alto da aula: ela aceitou um tipo que nem existia quando foi escrita.

**Item 7.** O cadastro do cartão Y, a parte de cima:

```text
CADASTRO DA OFICINA
Equipamento    Ano   Status
PRENSA-02     2015   Operando
PRENSA-05     2019   Em manutenção
PRENSA-08     2012   Em manutenção
PRENSA-12     2023   Operando
PRENSA-11     2021   Operando
TORNO-01      2025   Operando
TORNO-02      2026   Operando
Em manutenção: 2
```

A ordem nova, no fim das ordens, nos dois cartões:

```text
105    TORNO-02    Aberta                       25 min
       - Trocar a ferramenta de corte (25 min)
```

**Item 8: os testes.**

| Teste | Esperado | O que apareceu |
|---|---|---|
| T1 | Não compila | CS0144: `Não é possível criar uma instância do tipo abstrato ou da interface 'Equipamento'` |
| T2 | Recusa | `Rotação inválida no TORNO-01: 5000 rpm. Use de 0 a 3000.` |
| T3 | Não compila | CS1061: o `Torno` não tem `RegistrarLeitura` |
| T4 | Funciona | O TORNO-01 aparece `Em manutenção`, e o total vai a **3** |

- **O T4.** Não escreveram: o método veio da `Equipamento`, por herança.
- **T1 e T3 são bons erros.** O programa nem chega a executar: o compilador recusou a ideia errada antes.
- **As linhas vão antes de `List<Equipamento> equipamentos`,** depois que os tornos foram criados.

#### Parte D

Solução: `drawio/AT05_Oficina_v3_solucao.drawio`.

<img src="drawio/AT05_Oficina_v3_solucao.png" alt="Diagrama da oficina, versão 3: Equipamento, abstrata, com Prensa e Torno ligadas pelo triângulo; OrdemDeServico com seta simples para Equipamento e losango cheio para Servico; Equipe com losango vazio para Tecnico" width="640">

| Caixa | Dados | Métodos |
|---|---|---|
| `Equipamento` | `Nome`, `Status`, `Ano` | o construtor (nome, ano), `EnviarParaManutencao`, `VoltarAOperar`, `DescreverStatus` |
| `Prensa` | `TemperaturaMaxima`, `LimiteDeTemperatura`, `UltimaLeitura` | o construtor (nome, limite, ano), `RegistrarLeitura`, `CalcularSituacao` |
| `Torno` | `RotacaoMaxima`, `LimiteDeRotacao`, `UltimaRotacao` | o construtor (nome, limite, ano), `RegistrarRotacao`, `CalcularSituacao` |

- **Item 5, as duas linhas da `OrdemDeServico`:** `+ Equipamento: Equipamento` e `+ OrdemDeServico(numero: int, equipamento: Equipamento)`.
- **Item 6.** A ponta do triângulo encosta em **Equipamento**.
- **A seta da ordem** já está presa na caixa de cima. A ordem não tem ligação com `Prensa` nem com `Torno`: ela não conhece os tipos.

#### O Git da dupla

A execução real, com duas pessoas fictícias, em duas pastas do mesmo computador. Depois do `git add .` da Pessoa 2:

```text
> git status --short
A  Maquinas/Equipamento.cs
R  Maquinas/Maquina.cs -> Maquinas/Prensa.cs
M  Ordens/OrdemDeServico.cs
M  Program.cs
```

O `R` é de *renamed*: o Git percebeu que é o mesmo arquivo com outro nome. Se aparecer `D` e `A` no lugar do `R`, também está certo: o arquivo mudou tanto que o Git o tratou como novo.

```text
> git log --oneline
1e71f57 Diagrama de classes, versão 3
44a0815 Os tornos entram no cadastro
031811c Prensa herda de Equipamento, e a ordem aceita qualquer equipamento
dc14f7e Diagrama de classes, versão 2
```

## 6. AT06 — A estante de jogos

Solução: `Codigo/AT06_EstanteDeJogos_solucao`.

- **Item 2.** `Titulo`, `HorasJogadas` e `Jogar`.
- **Item 3.** `Jogo`, por exemplo. "Todo jogo digital é um **jogo**." É `abstract`: na estante, todo jogo é digital ou em caixinha.
- **Item 6.** **Nenhuma** linha das classes que já existiam.

```csharp
    public abstract class Jogo
    {
        public string Titulo { get; private set; }
        public int HorasJogadas { get; private set; }

        public Jogo(string titulo)
        {
            Titulo = titulo;
        }

        public void Jogar(int horas)
        {
            HorasJogadas = HorasJogadas + horas;
        }
    }
```

```text
Corrida na Chuva: 5 h, ocupa 40 GB
Castelo de Papel: 4 h, está com Rafa
Horas na estante: 9
```

<img src="img/at06_solucao.png" alt="Diagrama da estante: Jogo, abstrata, com JogoDigital e JogoFisico ligados pelo triângulo" width="400">

## 7. AT07 — O que vai em cada lacuna

| Passo | Lacunas, na ordem |
|---|---|
| 2 | `abstract`; `nome`; `ano`; `Operando` |
| 3 | `Equipamento`; `nome`; `ano`; `limite` |
| 4 | `Equipamento`; `Equipamento` |
| 5 | `Equipamento`; `3000`; `base`; `RotacaoMaxima`; `UltimaRotacao`; `LimiteDeRotacao` |
| 6 | `2000`; `1500`; `1800`; `1650`; `torno02`; `torno02` |
| 7 | `Ano`; `UltimaLeitura`; `LimiteDeRotacao` |

## 8. Os erros testados

| Situação | O que aparece |
|---|---|
| Faltou `: base(nome, ano)` no `Torno` | CS7036: `Não há nenhum argumento fornecido que corresponda ao parâmetro necessário 'nome' de 'Equipamento.Equipamento(string, int)'` |
| `Nome = nome;` ficou no construtor da derivada | CS0272: `o acessador set é inacessível` |
| Só o `ReceberDano` ficou no `Mago` | CS0272, na linha que grava a `Vida`, e o aviso CS0108 |
| A cópia antiga ficou inteira no `Mago` | Compila, com três avisos CS0108. O Milo tem -30 no `Mago` e 100 na lista do grupo |
| O dado `Nome` ficou nas duas classes, na oficina | Compila, com os avisos CS0108 e CS8618. Na tabela PRENSAS, os nomes somem |
| Faltou `: Equipamento` no `Torno` | CS1503, CS1061, CS1729 e CS0103. O primeiro da lista já conta: `não é possível converter de "...Torno" para "...Equipamento"` |
| A `OrdemDeServico` ainda pede uma `Prensa` | CS1503, na ordem 105 |
| `base(ano, nome)`, com a ordem trocada | CS1503, duas vezes: de `"int"` para `"string"` e de `"string"` para `"int"` |
| `abstract` na classe `Torno` | CS0144, nos dois `new Torno` |
| A base sem construtor | CS1729: `"Personagem" não contém um construtor que aceita 1 argumentos` |
| `Vida = Vida + 10;` dentro do `Mago` | CS0272 |
| Recortou o `DescreverStatus` e não colou na base | CS1061: a `Prensa` não tem `DescreverStatus` |
| `equipamento.CalcularSituacao()` na lista geral | CS1061. **É a pergunta da Aula 9** |

**Se alguém perguntar:**

- **Uma classe pode herdar de duas?** Em C\#, não: CS1721, `Classe "Mago" não pode ter várias classes base`. Na Aula 9 entra a interface, e dela pode ter mais de uma.
- **A derivada pode ter derivada?** Pode. `Cavaleiro : Guerreiro` funciona, com o nome indo de um para o outro. Quanto mais andares, mais difícil de entender: na nossa oficina, um andar basta.
- **E se eu quiser que a derivada mexa na `Vida`?** Existe o `protected set`, que abre a porta só para as derivadas. Foi testado e funciona. O nosso jeito é pedir pelo método: a regra continua num lugar só.
- **`Personagem milo = new Mago("Milo");` funciona?** Compila, e aí o programa só enxerga o que todo personagem tem: `milo.Mana` dá CS1061. É o que acontece dentro da lista.
- **O torno pode herdar da prensa?** Compila, com um aviso, e o torno ganha um limite de temperatura. A frase diz que está errado: "todo torno é uma prensa".

## 9. Material Teórico, seção 18 — Verifique o que aprendeu

1. A tela:

```text
Faísca: 45 km
Van da turma: 80 km
Garagem: 125 km
```

2. A base é `Veiculo`. As derivadas são `Moto` e `Van`.
3. O construtor da `Veiculo`. A `Van` só passa o modelo, com `: base(modelo)`.
4. **Uma** vez. **Duas** classes usam: a moto e a van.
5. **Não** compila: `Veiculo` é `abstract` (CS0144).
6. **Não.** A lista é de `Veiculo`, e nem todo veículo tem `Lugares`: só o que é comum aparece.
7. Não compila: CS7036, pedindo o `modelo`.
8. Uma resposta:

```csharp
class Bicicleta : Veiculo
{
    public int Marchas { get; private set; }

    public Bicicleta(string modelo, int marchas) : base(modelo)
    {
        Marchas = marchas;
    }
}
```

9. `Veiculo` em cima, com `{abstract}` embaixo do nome. Um triângulo vazio encostado nele, com as linhas saindo da `Moto` e da `Van`.
10. **Não.** "Todo passageiro é uma van" é falso. A van **tem** passageiros, que continuam existindo sem ela: agregação, losango **vazio** do lado da `Van`.
