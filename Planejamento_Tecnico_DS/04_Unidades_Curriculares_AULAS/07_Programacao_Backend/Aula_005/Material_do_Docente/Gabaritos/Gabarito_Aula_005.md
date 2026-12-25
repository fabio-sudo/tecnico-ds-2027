# Gabarito — Aula 5 (BE-A005) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> - Os diagramas das respostas foram **gerados a partir do código C\#**, e o código foi compilado e executado em 25/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_be_a005.py` e `_fontes/drawio_be_a005.py`).
> - Foram testados 18 programas. 10 compilaram; 8 não compilam, de propósito.
> - O diagrama da AT03 também foi montado **na tela do draw.io**, passo a passo, e ficou igual ao código (`_fontes/capturas_be_a005.py`).
>
> Respostas prontas: pasta `drawio` (diagramas) e pasta `Codigo` (projeto da AT06).

---

## 1. AT01 — No código ou na página?

| Pergunta | Resposta | Quem responde |
|---|---|---|
| 1. O que a banda guarda? | `Nome` e `Estilo` | Os dois |
| 2. Os status de um show | `Marcado`, `NoPalco` e `Encerrado` | Os dois |
| 3. O nome ou a ficha? | A **ficha** inteira: `Banda: Banda` | Os dois |
| 4. O que o show sabe fazer | **Cinco** coisas: o construtor, `Comecar`, `Encerrar`, `DescreverStatus` e `Apresentar` | Os dois |
| 5. Encerrar sem começar | O programa **recusa**: `O show das ... está Marcado. Só um show No palco pode ser encerrado.` | **Só o código** |

**A frase.** O diagrama conta **o que existe**; o código conta **como funciona** (ou "o que acontece").

**Os tempos.** A expectativa é que a pessoa do diagrama chegue antes à pergunta 4. Se isso não acontecer numa dupla, não force: o festival tem só três arquivos. Pergunte: "e se fossem trinta?".

**Se a pessoa B responder "dá erro" na pergunta 5,** pergunte: "em que lugar do desenho está escrito isso?". Ela sabe pela aula passada, e não pelo diagrama.

## 2. AT02 — Monte o diagrama

Resposta: `drawio/AT02_GolEJogador_solucao.drawio`.

<img src="img/at02_solucao.png" alt="Gol: menos MinutoMaximo, int, igual a 120; mais Minuto, int; mais Autor, Jogador; Gol e Narrar. Seta de Gol para Jogador. Jogador: mais Nome, string; mais Gols, int; Jogador e MarcarGol" width="520">

| Tira que sobrou | O que está errado |
|---|---|
| `+ string: Nome` | A ordem está trocada: primeiro o nome, depois o tipo |
| `+ Autor: string` | O gol guarda a **ficha** de quem marcou: o tipo é `Jogador` |
| `- Narrar(): string` | O método é `public`: o sinal é `+` |
| `+ MarcarGol: int` | É um método: faltam os parênteses. E ele não responde nada |

**A seta.** Cada gol guarda **1 jogador**. Cada jogador pode estar em **nenhum, em um ou em vários gols**.

**O erro mais comum** é a seta ao contrário: "o jogador fez o gol". A frase é verdadeira na vida, mas o desenho responde a outra pergunta: **quem guarda quem?**

**O desenho da BE-NP1a.** A resposta depende do tema de cada um. Quem usou a classe `Filme`:

```text
Filme
- NotaMaxima: int = 10
+ Titulo: string
+ Minutos: int
+ Nota: int
+ Filme(titulo: string, minutos: int)
+ Avaliar(nota: int)
+ Apresentar(): string
```

## 3. AT03 — O quadro de missões no draw.io

Resposta: `drawio/AT03_QuadroDeMissoes_solucao.drawio`.

<img src="img/at03_solucao.png" alt="Missao: Nome, Heroi e Status; Missao, Iniciar, Concluir e DescreverStatus. Seta de Missao para Personagem. Personagem: Nome e Nivel; o construtor. Lista StatusDaMissao com três valores" width="540">

A tabela da Parte B:

| No código | No diagrama |
|---|---|
| `public string Nome { get; private set; }` | `+ Nome: string` |
| `public Personagem Heroi { get; private set; }` | `+ Heroi: Personagem` |
| `public StatusDaMissao Status { get; private set; }` | `+ Status: StatusDaMissao` |
| `public Missao(string nome, Personagem heroi)` | `+ Missao(nome: string, heroi: Personagem)` |
| `public void Iniciar()` | `+ Iniciar()` |
| `public void Concluir()` | `+ Concluir()` |
| `public string DescreverStatus()` | `+ DescreverStatus(): string` |

- **A lista:** `Disponivel`, `EmAndamento` e `Concluida`, sem acento e sem espaço, como no código.
- **Parte C, passo 1:** a `Missao`, que tem `Heroi: Personagem`.
- **Parte C, passo 3:** a seta foi junto.
- **Parte C, passo 4:** cada missão guarda **1 personagem**; cada personagem pode estar em **nenhuma, em uma ou em várias missões**.

**A lista não tem seta.** Se alguém ligar `Missao` a `StatusDaMissao`, não está errado na UML, mas não é o combinado da aula. Pergunte: "o tipo já não diz qual é a lista?".

## 4. AT04 — Ache os seis erros

Resposta: `drawio/AT04_FaseDoChefe_solucao.drawio`.

| Item | O que está no diagrama | O que o código diz |
|---|---|---|
| D1 | A lista se chama `StatusFase` | `StatusDaFase` |
| D2 | `+ Vida: string` | `Vida` é `int` |
| D3 | A `Fase` tem três métodos | Falta `+ Vencer()` |
| D4 | `+ VidaMaxima: int = 100` | É um `const` sem `public`: o sinal é `-` |
| D5 | `Fechada`, `Aberta`, `Vencida` | O primeiro valor é `Bloqueada` |
| D6 | A seta sai do `Chefe` | Quem guarda é a `Fase`: `Chefe: Chefe`. A seta sai da `Fase` |

<img src="img/at04_solucao.png" alt="O diagrama corrigido: seta de Fase para Chefe, Vencer na Fase, menos VidaMaxima, Vida int, lista StatusDaFase com Bloqueada, Aberta e Vencida" width="520">

**Os dois mais difíceis de ver:** D1 e D3. No D1, quem lê depressa vê "Status... Fase" e segue. No D3, o erro é uma **ausência**: só aparece para quem lê o código e procura no desenho, e não o contrário. É por isso que a conferência começa pelo código.

**Se alguém disser que `Status: StatusDaFase`, dentro da `Fase`, também está errado,** mostre que essa linha está certa: quem está errado é o nome da caixa da lista.

## 5. AT05 — O diagrama da oficina

Resposta: `drawio/AT05_Oficina_solucao.drawio` e `.png`. Ela mostra o projeto do gabarito da Aula 4. **O diagrama de cada aluno mostra o projeto dele.**

<img src="drawio/AT05_Oficina_solucao.png" alt="O diagrama da oficina: OrdemDeServico em cima, Maquina embaixo, a seta da ordem para a máquina e as listas StatusDaOrdem e StatusDaMaquina à direita" width="440">

| Parte | Resposta |
|---|---|
| A, passo 3 | `Maquina`: **6** dados, contando o `const`; **6** coisas que ela sabe fazer, contando o construtor |
| A, passo 4 | `- TemperaturaMaxima: int = 150` |
| B, passo 1 | `OrdemDeServico`: **5** dados; **4** coisas que ela sabe fazer, contando o construtor |
| B, passo 3 | `StatusDaOrdem`: `Aberta`, `EmAndamento`, `Concluida`. `StatusDaMaquina`: `Operando`, `EmManutencao` |
| C, passo 1 | Da `OrdemDeServico`, porque ela tem o dado `Maquina: Maquina` |
| C, passo 2 | Cada ordem guarda **1 máquina**; cada máquina pode estar em **nenhuma, em uma ou em várias ordens** |

**`Maquina: Maquina` é estranho, mas está certo.** O primeiro é o nome do dado; o segundo é o tipo. É igual ao código: `public Maquina Maquina`.

O roteiro de Git, testado:

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	Diagramas/

nothing added to commit but untracked files present (use "git add" to track)
> git commit -m "Diagrama de classes da oficina, versão 1"
[main ea2da1f] Diagrama de classes da oficina, versão 1
 2 files changed, 1 insertion(+)
 create mode 100644 Diagramas/Diagrama_de_Classes.drawio
 create mode 100644 Diagramas/Diagrama_de_Classes.png
```

O código do commit muda em cada computador. O número depois de `insertions` também pode mudar. O que importa é **2 files changed**: o `.drawio` **e** o `.png`.

**Decisões possíveis no registro** (todas aceitáveis, se explicadas): pôr o `const` em cima ou no fim dos dados; deixar as listas ao lado ou embaixo; a ordem dos métodos; pôr um título com a versão.

## 6. AT06 — Do diagrama para o código

Solução: `Codigo/AT06_ReservaDaQuadra_solucao`. A classe `Reserva`:

```csharp
    public class Reserva
    {
        const int UltimaHora = 22;

        public int Hora { get; private set; }
        public Quadra Quadra { get; private set; }
        public StatusDaReserva Status { get; private set; }

        public Reserva(int hora, Quadra quadra)
        {
            if (hora < 0 || hora > UltimaHora)
            {
                throw new ArgumentException($"Hora inválida: {hora}. Use de 0 a {UltimaHora}.");
            }

            Hora = hora;
            Quadra = quadra;
            Status = StatusDaReserva.Marcada;
        }

        public void Cancelar()
        {
            if (Status != StatusDaReserva.Marcada)
            {
                throw new InvalidOperationException($"A reserva das {Hora}h está {Status}. Só dá para cancelar uma reserva Marcada.");
            }

            Status = StatusDaReserva.Cancelada;
        }

        public string Apresentar()
        {
            return $"{Hora}h - {Quadra.Nome} ({Quadra.Esporte}): {Status}";
        }
    }
```

A tela:

```text
18h - Quadra coberta (futsal): Cancelada
20h - Quadra de areia (vôlei): Marcada
```

**Pergunta 5.** O diagrama não contou **as regras**: que a hora vai de 0 a 22, que a reserva nasce Marcada e que só uma Marcada pode ser cancelada. Também não contou o texto da tela.

**Erros testados:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Copiou a ordem do diagrama: `public Nome string` | CS1519: `Invalid token 'string' in a member declaration` | "No C\#, o que vem primeiro?" |
| Copiou o sinal: `+ string Nome` | CS1519: `Invalid token '+' in a member declaration` | "Que palavra do C\# faz o papel do +?" |
| Copiou os dois-pontos: `public Nome: string` | CS1519: `Invalid token ':' in a member declaration` | "Os dois-pontos são de qual linguagem?" |
| Esqueceu um método do diagrama | CS1061: `‘Reserva’ não contém uma definição para "Apresentar"...` | "Quantos métodos há no desenho? E no código?" |
| Mudou o nome: `CancelarReserva` | CS1061: `‘Reserva’ não contém uma definição para "Cancelar"...` | "Como está escrito no diagrama?" |
| Faltou o `using` no `Reserva.cs` | CS0246: `O nome do tipo ou do namespace "Quadra" não pode ser encontrado...` | "Em que gaveta mora a `Quadra`?" |

O Visual Studio mostra em inglês a mensagem do CS1519. É assim mesmo.

## 7. AT07 — A oficina para completar

A resposta é a mesma da AT05. Não pode sobrar nenhum traço. O primeiro traço da `Maquina` é um **sinal** (`-`), e não um nome.

## 8. Verificação do Material Teórico (seção 18)

O código da biblioteca foi executado para conferir as respostas.

1. **Duas** classes (`Emprestimo` e `Livro`) e **uma** lista (`StatusDoEmprestimo`).
2. O prazo, o livro, o leitor e o status. A outra ficha é o `Livro`.
3. `DiasDePrazo`. O sinal é `-`.
4. `Apresentar`. A resposta é do tipo `string`.
5. `public string Leitor { get; private set; }`
6. `public void Devolver()`. Não há tipo depois dos parênteses: ele não responde nada.
7. Cada empréstimo guarda **1 livro**. Cada livro pode estar em **nenhum, em um ou em vários empréstimos**.
8. O diagrama **não responde**. Só o código diz se há uma recusa. (No código testado não há: o segundo `Devolver` passa sem aviso.)
9. Uma linha nova na caixa `Livro`: `+ Autor: string`. O construtor também muda: `+ Livro(titulo: string, autor: string, paginas: int)`.
10. Passou a dizer que **o livro guarda o empréstimo**. A linha `+ Livro: Livro`, dentro de `Emprestimo`, mostra o contrário.

## 9. O que costuma dar errado no draw.io

Situações reproduzidas na tela em 25/12/2026:

| O que o aluno vê | O que aconteceu | O que fazer |
|---|---|---|
| Apertou **Enter** e a linha não quebrou | No nosso arquivo, o **Enter** termina a edição | **Ctrl + Enter** cria a linha nova |
| A linha nova ficou fora da caixa | Arrastou a linha com o mouse | **Ctrl + Z**. A caixa se move pelo **nome** |
| O `0..*` ficou grudado no `1` | Prendeu primeiro o começo da seta, com a seta na vertical | Arrastar o número. Da próxima vez, prender primeiro a ponta |
| A palavra «enumeration» sumiu | Digitou com tudo selecionado | **Ctrl + Z**. Dois cliques no nome e mais dois só na palavra |
| O fim da linha não aparece | O texto é maior que a caixa | Clicar no nome e arrastar a bolinha azul da direita |
| Apagou uma linha sem querer | **Delete** com a linha escolhida | **Ctrl + Z** ou o botão **Desfazer** do aviso |

## 10. Para a Aula 6 (não corrija hoje)

- **O diagrama e o código precisam andar juntos na entrega.** Se o aluno mudar uma classe na Aula 6, muda o diagrama, exporta o PNG e grava os dois.
- **Os casos 1 a 14 das duas tabelas de testes** voltam na entrega. Peça para trazerem as folhas.
