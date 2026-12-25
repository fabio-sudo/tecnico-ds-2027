# Gabarito — Aula 7 (BE-A007) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a007.py testar`).
>
> - Foram testados 42 programas (exemplo, pontos de partida, passos das atividades, soluções, testes e versões com erro). 33 compilaram; 9 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `8997d75`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (diagramas).

---

## 1. AT01 — A mochila cheia

#### Parte A

| Pergunta | Resposta |
|---|---|
| 1. As linhas | **Cinco**. A última é `Itens: 3` |
| 2. A chave | O programa **para** naquela linha, antes de mostrar qualquer coisa |
| 3. O nome do erro | `IndexOutOfRangeException` |
| 4. Que linha muda | `new string[3]` vira `new string[4]`. Quando chegar o quinto, muda de novo |
| 5. Na oficina | Nos dois vetores: `Maquina[] maquinas = { ... }` e `OrdemDeServico[] ordens = { ... }` |

```text
Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
```

**A pergunta 4 é a do dia.** Aumentar o número funciona, e o problema volta no item seguinte. Quem escreveu "um vetor bem grande, de 100" também pensou bem: pergunte o que apareceria na tela nas 96 posições vazias.

#### Parte B

O programa, no fim do item 4 (`Codigo/AT01_MochilaCheia_solucao`):

```csharp
List<string> mochila = new List<string>();   // nasce vazia
mochila.Add("Poção");
mochila.Add("Escudo");
mochila.Add("Mapa");
mochila.Add("Chave");   // achou uma chave: cabe
```

```text
MOCHILA
- Poção
- Escudo
- Mapa
- Chave
Itens: 4
```

- **Item 5.** Na lista, mexeu em **um** lugar: as linhas de `Add`, uma para cada item. No vetor, mexeria em **dois**: o tamanho e as linhas dos itens.
- **Item 6.** `List<string>` é uma lista de **textos**. `List<Maquina>` é uma lista de **máquinas** (fichas de `Maquina`).

## 2. AT02 — E se o todo sumir?

| Carta | O todo | As partes | Resposta | Por quê |
|---|---|---|---|---|
| A | casa | cômodos | **Somem junto** ◆ | Não existe um quarto sem casa nenhuma |
| B | time | jogadores | **Continuam** ◇ | A pessoa existe sem o time e pode jogar em outro |
| C | partida | gols | **Somem junto** ◆ | Um gol é sempre de uma partida |
| D | playlist | músicas | **Continuam** ◇ | A música está em outras listas |
| E | grupo de mensagens | mensagens | **Somem junto** ◆ | A mensagem foi escrita naquele grupo |
| F | jogo de videogame | fases | **Somem junto** ◆ | A fase é um pedaço do jogo |
| G | turma da escola | alunos | **Continuam** ◇ | A turma se forma, e as pessoas seguem |
| H | grupo de mensagens | pessoas | **Continuam** ◇ | Apagar o grupo não apaga ninguém |
| I | mochila do personagem | itens | **Depende da regra** | Num jogo os itens caem no chão; em outro, somem |

**Para fechar.** E e H têm o mesmo todo e respostas diferentes. O tipo de ligação não é do todo: é de **cada par**, todo e parte. A mesma classe pode ter as duas.

**O nome de cada lado:** somem junto = **composição**, losango cheio; continuam = **agregação**, losango vazio.

**Respostas que também valem.** Peça o motivo e aceite, se a regra estiver dita:

- "Quando apago o grupo, as mensagens ficam no celular dos outros": é verdade em vários aplicativos. A pergunta é sobre **este** grupo, no nosso programa.
- "A música some da playlist": some da **lista**. A música continua no aplicativo.
- "Se a casa cai, os móveis sobram": sobram. Mas a carta fala dos cômodos.

## 3. AT03 — O time e o elenco

Solução: `Codigo/AT03_TimeDaEscola_solucao`. O `Times/Time.cs`:

```csharp
namespace AT03_TimeDaEscola.Times
{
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
            Elenco.Add(jogador);   // o jogador já existia
        }
    }
}
```

| Passo | Resposta |
|---|---|
| 7 | Em **dois** times. A ficha da Bia é uma só, e as duas listas mostram a mesma |
| 8 | A Bia **ainda existe**: aparece na seleção. A ligação é **agregação** |
| 9 | `NullReferenceException`. No Visual Studio: `Elenco.get retornou null` |

A tela do passo 7:

```text
Escola: 3 no elenco
- Bia (atacante) - fora, com lesão
- Caio (goleiro)
- Lia (meia)
Seleção da cidade: 2 no elenco
- Bia (atacante) - fora, com lesão
- Nina (zagueira)
```

A tela do passo 8:

```text
Seleção da cidade: 2 no elenco
- Bia (atacante) - fora, com lesão
- Nina (zagueira)
```

**Onde fica o `bia.Machucar();`.** Em qualquer linha antes do laço que mostra os times. Depois das convocações, a surpresa é maior: a lesão aparece em listas que já estavam prontas.

## 4. AT04 — A partida e os gols

#### Parte A

Solução: `Codigo/AT04_Campeonato_solucao`. O `Partidas/Partida.cs`:

```csharp
using AT04_Campeonato.Times;

namespace AT04_Campeonato.Partidas
{
    public class Partida
    {
        public string Nome { get; private set; }
        public List<Gol> Gols { get; private set; }

        public Partida(string nome)
        {
            Nome = nome;
            Gols = new List<Gol>();   // nasce vazia
        }

        public void RegistrarGol(int minuto, Jogador autor)
        {
            Gols.Add(new Gol(minuto, autor));   // o gol nasce aqui dentro
        }
    }
}
```

```text
Escola: 3 no elenco
Escola x Bairro
- 12 min: Bia
- 35 min: Lia
- 41 min: Bia
Gols: 3
```

**Item 4.** Quem recusou foi o **gol**, no construtor. A partida só pediu o `new`:

```text
Unhandled exception. System.ArgumentException: Minuto inválido: 200. Use de 1 a 120.
```

**Item 5.**

| Classe | A linha do `Add` | O que chega nos parênteses do método | Onde está o `new` da parte |
|---|---|---|---|
| `Time` | `Elenco.Add(jogador);` | A **ficha pronta** do jogador | No **programa**, antes |
| `Partida` | `Gols.Add(new Gol(minuto, autor));` | Os **dados**: o minuto e o autor | **Dentro** da classe `Partida` |

#### Parte B

Solução: `drawio/AT04_Campeonato_solucao.drawio`.

<img src="img/at04_solucao.png" alt="Time com losango vazio para Jogador; Partida com losango cheio para Gol; Gol com seta simples para Jogador" width="560">

| Item | Resposta |
|---|---|
| 2 | De **Partida** para **Gol** |
| 3 | De **Gol** para **Jogador**: cada gol guarda um autor |
| 5 | "O time tem vários jogadores, e um jogador pode estar em vários times" |

**O losango ficou na `Gol`?** A ligação foi presa ao contrário. O losango vai na caixa em que está escrito `List<...>`.

## 5. AT05 — A ordem com serviços e a equipe com técnicos

Soluções completas: `Codigo/Turno_X` (quem fez o cartão X) e `Codigo/Turno_Y` (cartão Y).

#### Parte A

Aparecem **cinco** máquinas. Para mais uma, são **duas** linhas obrigatórias, criar e `Add`, e uma para a leitura. Nenhum tamanho muda, e o laço também não.

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Em manutenção
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
PRENSA-11     85 °C   2021     85 °C   Dentro do limite   Operando
PRENSA-12     75 °C   2023     75 °C   Dentro do limite   Operando
Em manutenção: 2
```

No cartão Y, a PRENSA-02 está Operando, a PRENSA-05 está Em manutenção, e a PRENSA-12 vem antes da PRENSA-11. A ordem na tela é a ordem dos `Add`.

#### Parte B

**Item 1.** Os serviços **não** continuam. É **composição**, e o `new Servico` fica **dentro** da `OrdemDeServico`.

`Ordens/Servico.cs`:

```csharp
namespace SA1_CadastroDaOficina.Ordens
{
    public class Servico
    {
        public string Descricao { get; private set; }
        public int Minutos { get; private set; }   // tempo previsto

        public Servico(string descricao, int minutos)
        {
            if (minutos < 1)
            {
                throw new ArgumentException($"Tempo inválido no serviço {descricao}: {minutos} min. Use 1 ou mais.");
            }

            Descricao = descricao;
            Minutos = minutos;
        }
    }
}
```

O que muda em `Ordens/OrdemDeServico.cs`:

```csharp
        public List<Servico> Servicos { get; private set; }

        public OrdemDeServico(int numero, Maquina maquina)
        {
            Numero = numero;
            Maquina = maquina;
            Servicos = new List<Servico>();   // nasce vazia
            Status = StatusDaOrdem.Aberta;
            Tecnico = "";   // ninguém pegou ainda
        }

        public void AdicionarServico(string descricao, int minutos)
        {
            if (Status == StatusDaOrdem.Concluida)
            {
                throw new InvalidOperationException($"A ordem {Numero} está Concluída. Não dá para adicionar um serviço.");
            }

            Servicos.Add(new Servico(descricao, minutos));   // o serviço nasce aqui dentro
        }

        public int CalcularMinutos()
        {
            int total = 0;   // acumulador

            foreach (Servico servico in Servicos)
            {
                total = total + servico.Minutos;
            }

            return total;
        }
```

As ordens do cartão Y:

```text
ORDENS DE SERVIÇO
Ordem  Máquina     Status         Técnico       Tempo
101    PRENSA-02   Concluída      Carla Dias    55 min
       - Trocar o sensor de temperatura (40 min)
       - Testar a leitura do sensor (15 min)
102    PRENSA-05   Em andamento   Davi Reis     60 min
       - Trocar a correia do motor (60 min)
103    PRENSA-08   Em andamento   Carla Dias    20 min
       - Lubrificar as guias (20 min)
104    PRENSA-12   Em andamento   Davi Reis     45 min
       - Trocar a mangueira de óleo (45 min)
```

**Item 5: a lista de tarefas.** Depois de mudar o construtor, aparecem quatro `CS1729`, um para cada `new OrdemDeServico`, e um `CS1061`, na linha que mostrava `ordens[i].Servico`. Todos somem quando a dupla corrige os quatro `new` e cola o Bloco 2.

**Item 7: os testes.**

| Teste | Esperado | O que apareceu |
|---|---|---|
| T1 | Recusa | `A ordem 101 está Concluída. Não dá para adicionar um serviço.` |
| T2 | Recusa | `Tempo inválido no serviço Limpar o painel: 0 min. Use 1 ou mais.` |
| T3 | Aceita: a ordem está Em andamento | Aparece mais um serviço, e o tempo da 104 vai a **100 min** (cartão X) ou **55 min** (cartão Y) |

O T1 é `InvalidOperationException` (a hora está errada); o T2, `ArgumentException` (o valor não serve). Quem recusa o T2 é o **serviço**, no construtor.

**Onde pôr as linhas de teste.** Antes de `List<OrdemDeServico> ordens`, os `Iniciar` e `Concluir` já aconteceram. Quem testa logo depois de criar a ordem 101 vê o serviço ser **aceito**: ela ainda está Aberta. Está certo.

#### Parte C

**Item 2.** Os técnicos **continuam**. É **agregação**, e o método recebe **a ficha pronta** do técnico.

`Equipes/Tecnico.cs`:

```csharp
namespace SA1_CadastroDaOficina.Equipes
{
    public class Tecnico
    {
        public string Nome { get; private set; }
        public string Telefone { get; private set; }

        public Tecnico(string nome, string telefone)
        {
            Nome = nome;
            Telefone = telefone;
        }
    }
}
```

`Equipes/Equipe.cs`:

```csharp
namespace SA1_CadastroDaOficina.Equipes
{
    public class Equipe
    {
        public string Nome { get; private set; }
        public List<Tecnico> Tecnicos { get; private set; }

        public Equipe(string nome)
        {
            Nome = nome;
            Tecnicos = new List<Tecnico>();   // nasce vazia
        }

        public void Incluir(Tecnico tecnico)
        {
            Tecnicos.Add(tecnico);   // o técnico já existia
        }
    }
}
```

No programa:

```csharp
Tecnico carla = new Tecnico("Carla Dias", "ramal 31");
Tecnico davi = new Tecnico("Davi Reis", "ramal 32");

Equipe manha = new Equipe("Manutenção da manhã");
manha.Incluir(carla);
manha.Incluir(davi);

Equipe plantao = new Equipe("Plantão de sábado");
plantao.Incluir(carla);

List<Equipe> equipes = new List<Equipe>();
equipes.Add(manha);
equipes.Add(plantao);
```

- **Item 7.** Em **um** lugar do código, e a tela muda nas **duas** equipes. É a resposta da pergunta da Aula 6: "A Carla trocou de número. Em quantos lugares você muda?".
- **Item 8, T4.** Não compila, CS0272: `A propriedade ou o indexador "Tecnico.Telefone" não pode ser usado neste contexto porque o acessador set é inacessível`. Quem quiser trocar o ramal pelo programa escreve um método `TrocarTelefone`. Não é pedido hoje.
- **O dado `Tecnico` da ordem continua um texto.** `ordem101.Iniciar(carla.Nome)` guarda o nome que veio da ficha. Uma dupla pode perguntar por que a ordem não guarda a ficha inteira: é uma boa ideia. Uma ordem Aberta ainda não tem técnico, e o C\# pede para tratar esse "ainda não tem". Anote no quadro das ideias.

#### Parte D

Solução: `drawio/AT05_Oficina_v2_solucao.drawio`.

<img src="drawio/AT05_Oficina_v2_solucao.png" alt="Diagrama da oficina, versão 2: OrdemDeServico com losango cheio para Servico e seta simples para Maquina; Equipe com losango vazio para Tecnico; e as duas listas fechadas" width="640">

**Item 3, as quatro mudanças na `OrdemDeServico`:**

| Antes | Depois |
|---|---|
| `+ Servico: string` | `+ Servicos: List<Servico>` |
| `+ OrdemDeServico(numero: int, maquina: Maquina, servico: string)` | `+ OrdemDeServico(numero: int, maquina: Maquina)` |
| — | `+ AdicionarServico(descricao: string, minutos: int)` |
| — | `+ CalcularMinutos(): int` |

**Item 4.** O losango fica do lado de quem **guarda a lista**: o cheio na `OrdemDeServico`, o vazio na `Equipe`.

**A equipe e a ordem não têm ligação** no desenho: nenhuma guarda a outra. A ordem sabe só o **nome** do técnico, que é um texto.

#### O Git da dupla

A execução real, com duas pessoas fictícias, em duas pastas do mesmo computador:

```text
> git log --oneline
0753762 Diagrama de classes, versão 2
f5bd68e A equipe guarda os seus técnicos
8997d75 A ordem tem vários serviços, com o tempo de cada um
4093a90 Versão entregue da SA1
```

```text
> git shortlog -sn HEAD
     2	Ana Souza
     2	Beto Lima
```

No repositório de verdade, a Pessoa 1 tem um número **maior**: os commits da SA1 são dela. O que importa hoje é a Pessoa 2 aparecer.

Quem esquece o `git pull` vê isto, e não perdeu nada:

```text
 ! [rejected]        main -> main (fetch first)
```

`git pull --no-edit` e, depois, `git push`. O `--no-edit` aceita a mensagem pronta da junção. Sem ele, o Git pode abrir o Vim, um editor dentro do Terminal: para sair, aperte **Esc**, digite `:wq` e tecle **Enter**. O histórico ganha um commit `Merge branch 'main'...`, e está certo.

## 6. AT06 — As séries para assistir

Solução: `Codigo/AT06_SeriesParaAssistir_solucao`. No começo, o projeto mostra **15** erros, de propósito: o programa usa o que as duas classes ainda não têm.

- **Item 2.** A `Serie`: o losango cheio diz que o episódio nasce dentro dela. A `ListaParaAssistir` recebe a série pronta.
- **Item 4.** Em **duas** listas: a série é a mesma ficha.

`Series/Serie.cs` e `Listas/ListaParaAssistir.cs`, só as partes que o diagrama pede:

```csharp
        public void LancarEpisodio(string titulo, int minutos)
        {
            Episodios.Add(new Episodio(titulo, minutos));   // o episódio nasce aqui dentro
        }
```

```csharp
        public void Guardar(Serie serie)
        {
            Series.Add(serie);   // a série já existia
        }
```

**Item 5, o tempo da lista inteira.** É o mesmo acumulador, um andar acima:

```csharp
        public int CalcularMinutos()
        {
            int total = 0;

            foreach (Serie serie in Series)
            {
                total = total + serie.CalcularMinutos();
            }

            return total;
        }
```

"Sexta à noite" tem 87 + 38 = **125 min**.

## 7. AT07 — O que vai em cada lacuna

| Passo | Lacunas, na ordem |
|---|---|
| 1 | `Maquina`; `prensa05` |
| 2 | `Minutos`; `1`; `descricao` |
| 3, tabela | `Servico`; `List<Servico>` |
| 3, `AdicionarServico` | `Concluida`; `Servico` |
| 3, `CalcularMinutos` | `Servicos`; `Minutos` |
| 4, tabela | `Tecnico`; `new List<Tecnico>()`; `Tecnico`; `tecnico` |
| 4, programa | `Davi Reis`; `ramal 32`; `davi`; `Equipes` |
| 5 | `int`; `Tecnico`; `Telefone` |

## 8. Os erros testados

| Situação | O que aparece |
|---|---|
| `maquinas.Length` numa lista | CS1061: `não contém uma definição para "Length"` |
| `List<string> mochila = { "Poção", ... };` | CS0622: `Só é possível usar expressões de inicializador de matriz para atribuir a tipos de matriz. Tente usar uma expressão new.` |
| Faltou `Elenco = new List<Jogador>();` | Aviso CS8618 e, ao executar, `NullReferenceException`, na linha do `Add` |
| `new List<Jogador>()` **dentro** do `Convocar` | Compila. Cada time mostra **1**: o último convocado |
| `escola.Convocar("Caio");` | CS1503: `não é possível converter de "string" para "AT03_TimeDaEscola.Times.Jogador"` |
| `new OrdemDeServico(...)` com três dados | CS1729: `"OrdemDeServico" não contém um construtor que aceita 3 argumentos` |
| Faltou `using SA1_CadastroDaOficina.Equipes;` | CS0246, doze vezes: `O nome do tipo ou do namespace "Tecnico" não pode ser encontrado` |
| `ordem101.Servicos.Add(new Servico(...))`, no programa | **Compila e aceita**, mesmo com a ordem Concluída. É a porta dos fundos (Material Teórico, seção 12): a 101 vai a 85 min |
| `mochila.Count()`, com parênteses | Compila e funciona igual. Aceite; o nosso jeito é sem parênteses |
| `foreach (Jogador jogador in time)` | CS1579: `A instrução foreach não pode operar em variáveis do tipo 'Time'` |
| `escola.Elenco = new List<Jogador>();`, no programa | CS0272: `o acessador set é inacessível` |
| O mesmo jogador convocado duas vezes | Compila. A Lia aparece duas vezes, e o time conta **4** |

**Se alguém perguntar:**

- **Dá para tirar um item?** Dá: `mochila.Remove("Poção");`. A lista encolhe, e o `Count` cai para 3. O `Remove` tira o primeiro igual que encontrar.
- **Dá para pegar um só, pela posição?** Dá: `mochila[1]` é o Escudo.
- **E um gol fora da partida?** O programa consegue criar `new Gol(12, bia)` solto. O C\# não proíbe. A composição é um **combinado do projeto**: quem cria o gol é a partida.

## 9. Material Teórico, seção 18 — Verifique o que aprendeu

1. A tela:

```text
A maré alta: 2 capítulo(s), 32 páginas
Bola na rede: 1 capítulo(s), 15 páginas
```

2. Duas listas: `Capitulos`, no livro, guarda capítulos; `Livros`, na estante, guarda livros.
3. Os livros **continuam**: vão para outra estante. Os capítulos continuam **com os livros**.
4. **Agregação.** `Livros.Add(livro);`: o livro chega pronto.
5. **Composição.** `Capitulos.Add(new Capitulo(titulo, paginas));`: o capítulo nasce dentro do livro.
6. `Estante` com losango **vazio** para `Livro`; `Livro` com losango **cheio** para `Capitulo`. Os losangos ficam na `Estante` e no `Livro`.
7. O programa compila, com o aviso CS8618, e para em `Livros.Add(livro);`, dentro do `Colocar`, com `NullReferenceException`.
8. Responde **0**. O `foreach` de uma lista vazia não repete nenhuma vez, e o programa não para.
9. **Compila.** A turma combinou de pedir pelo método `EscreverCapitulo`: se um dia houver uma regra, ela mora lá, e ninguém passa por fora.
10. Falta a classe `Autor`, com `Nome` e `Pais`. O livro guarda **um** autor: **seta simples**, do `Livro` para o `Autor`.
