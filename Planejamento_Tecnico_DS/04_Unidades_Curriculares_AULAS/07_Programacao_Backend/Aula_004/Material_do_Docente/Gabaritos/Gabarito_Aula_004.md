# Gabarito — Aula 4 (BE-A004) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 25/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_be_a004.py testar`).
>
> - Foram testados 81 programas (exemplos, pontos de partida, demonstração, passos das atividades, soluções, casos de teste e versões com erro). 51 compilaram; 30 não compilam, de propósito.
> - **Os códigos dos commits (por exemplo, `4576bfb`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#).

---

## 1. AT01 — Quem joga no gol?

| Pergunta | Resposta |
|---|---|
| 1. Ler e gravar | Ler: **todo mundo**. Gravar: **só a própria ficha**. A palavra é `private`, em `private set` |
| 2. A tela | As cinco linhas abaixo |
| 3. Quantas no gol | De verdade, **2** (Ana e Caio). O programa diz **1** |
| 4. Por quê | O Caio foi escrito com `"gol"`, em minúscula. Para o programa, é outro texto. A linha é a do `new Jogador("Caio", ...)` |
| 5. A camisa 0 | O construtor **recusa**: `Camisa inválida: 0. Use de 1 a 99.` |
| 6. A posição "Batata" | É **aceita**. Ninguém confere a posição |

```text
1 - Ana: Gol
4 - Bia: Defesa
12 - Caio: gol
11 - Duda: Ataque
No gol: 1
```

**A pergunta 6 é a do dia.** O construtor confere o número, mas o texto passa. Se um aluno propuser `if (posicao != "Gol" && posicao != "Defesa"...)`, elogie: funciona. A lista fechada faz isso em menos linhas e avisa **antes** de executar.

## 2. AT02 — O quadro de missões

Os quatro cartões começam em **Disponível**.

| Nº | O pedido | Aceito? | O que acontece |
|---|---|---|---|
| 1 | Comece "Resgatar o gato" | Aceito | Gato vai para Em andamento |
| **2** | Termine "Abrir o portão" | **Recusado** | Hora errada: está Disponível, ninguém começou |
| 3 | Termine "Resgatar o gato" | Aceito | Gato vai para Concluída |
| **4** | Ponha "Achar o mapa" em "Quase pronta" | **Recusado** | O lugar não existe |
| 5 | Comece "Abrir o portão" | Aceito | Portão vai para Em andamento |
| **6** | Comece "Resgatar o gato" | **Recusado** | Hora errada: já está Concluída |
| 7 | Comece "Achar o mapa" | Aceito | Mapa vai para Em andamento |
| **8** | Ponha "Acordar o dragão" em "Cancelada" | **Recusado** | O lugar não existe |
| 9 | Termine "Abrir o portão" | Aceito | Portão vai para Concluída |
| 10 | Quantas missões estão em andamento? | Aceito | Lê **1** (o mapa). Nada muda |

**No fim:** gato e portão em **Concluída**, mapa em **Em andamento**, dragão em **Disponível**.

**Para fechar.** O lugar não existe: **4 e 8**. A hora está errada: **2 e 6**. O pedido 9 é igual ao 2. O que mudou foi o **lugar do cartão**: no 5, alguém começou.

**Se alguém disser que "Cancelada" deveria existir,** está certo: muitos sistemas têm. Quem decide é o dono do quadro, e a decisão vira **mais um valor na lista**.

## 3. AT03 — A lista fechada

Solução: `Codigo/AT03_ListaFechada_solucao`.

| Passo | Resposta |
|---|---|
| 1 | A Bia joga na posição **Batata**. O Visual Studio **não** reclamou |
| 2 | **Seis** erros: os quatro `new`, o `MudarPosicao` e o `if` |
| 3 | O `gol` minúsculo não está na lista. Quem tentar vê o erro antes de executar |
| 4 | CS0117: `"PosicaoEmCampo" não contém uma definição para "Batata"`. Apareceu **antes** de executar |
| 5 | Em **um** lugar: a lista. Na classe, nenhum |

**Passo 2, os seis erros:**

> CS1503, cinco vezes: `não é possível converter de "string" para "PosicaoEmCampo"`
>
> CS0019, no `if`: `O operador "==" não pode ser aplicado a operandos dos tipos "PosicaoEmCampo" e "string"`

**Quem trocou só a propriedade** vê três erros, dois deles **dentro da classe** (CS0029). Falta trocar o construtor e o `MudarPosicao`.

O programa no fim do passo 5:

```csharp
Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);
Jogador bia = new Jogador("Bia", 4, PosicaoEmCampo.Defesa);
Jogador caio = new Jogador("Caio", 12, PosicaoEmCampo.Gol);
Jogador duda = new Jogador("Duda", 11, PosicaoEmCampo.Ataque);
bia.MudarPosicao(PosicaoEmCampo.Lateral);

Jogador[] time = { ana, bia, caio, duda };
int noGol = 0;   // contador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());

    if (time[i].Posicao == PosicaoEmCampo.Gol)
    {
        noGol = noGol + 1;
    }
}

Console.WriteLine($"No gol: {noGol}");

enum PosicaoEmCampo
{
    Gol,
    Defesa,
    Meio,
    Ataque,
    Lateral
}

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public PosicaoEmCampo Posicao { get; private set; }

    public Jogador(string nome, int camisa, PosicaoEmCampo posicao)
    {
        if (camisa < 1 || camisa > CamisaMaxima)
        {
            throw new ArgumentException($"Camisa inválida: {camisa}. Use de 1 a {CamisaMaxima}.");
        }

        Nome = nome;
        Camisa = camisa;
        Posicao = posicao;
    }

    public void MudarPosicao(PosicaoEmCampo nova)
    {
        Posicao = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Posicao}";
    }
}
```

```text
1 - Ana: Gol
4 - Bia: Lateral
12 - Caio: Gol
11 - Duda: Ataque
No gol: 2
```

## 4. AT04 — O quadro de missões, no código e nas gavetas

**Parte A.**

1. "Abrir o portão". A linha é `portao.Concluir();`, sem um `Iniciar` antes.
2. O `Concluir` **não** confere.
3. Mostra o nome de quem faz a missão. O primeiro ponto vai da missão à ficha da pessoa; o segundo, da pessoa ao nome.

**Parte B.** O texto `Disponível` está no método `DescreverStatus`. O `Concluir`:

```csharp
    public void Concluir()
    {
        if (Status != StatusDaMissao.EmAndamento)
        {
            throw new InvalidOperationException($"{Nome} está {DescreverStatus()}. Só dá para concluir uma missão Em andamento.");
        }

        Status = StatusDaMissao.Concluida;
    }
```

```text
Resgatar o gato   Lia    Concluída
Abrir o portão    Theo   Disponível
Achar o mapa      Kai    Em andamento
```

**Parte C.** Solução: `Codigo/AT04_QuadroDeMissoes_solucao`. A mensagem do item 4 diz que falta uma **diretiva using** (CS0246). O `Missao.cs` precisa do `using` da gaveta **`Personagens`**.

O começo do `Program.cs`:

```csharp
using AT04_QuadroDeMissoes.Missoes;
using AT04_QuadroDeMissoes.Personagens;
```

`Missoes/StatusDaMissao.cs`:

```csharp
namespace AT04_QuadroDeMissoes.Missoes
{
    public enum StatusDaMissao
    {
        Disponivel,
        EmAndamento,
        Concluida
    }
}
```

O começo de `Missoes/Missao.cs`:

```csharp
using AT04_QuadroDeMissoes.Personagens;

namespace AT04_QuadroDeMissoes.Missoes
{
    public class Missao
    {
        public string Nome { get; private set; }
        public Personagem Heroi { get; private set; }
        public StatusDaMissao Status { get; private set; }
```

- O nome depois de `namespace` começa com o nome **do projeto**. Quem deu outro nome ao projeto terá outro começo. Está certo.
- A ordem dos dois `using` não importa.
- O `StatusDaMissao.cs` não precisa de `using`: a missão e a lista estão na **mesma** gaveta.

**Demonstração "O show numa página só".** O projeto `Demonstracao_ShowNumArquivoSo` tem tudo no `Program.cs`. A versão pronta é o `Exemplo_ShowOrganizado`, em `Codigo_Fonte`.

## 5. AT05 — A ordem de serviço

**Parte A:**

| Coluna da planilha | Nome na classe | Tipo |
|---|---|---|
| Ordem | `Numero` | `int` |
| Máquina | `Maquina` | `Maquina` (a classe) |
| Serviço | `Servico` | `string` |
| Status | `Status` | `StatusDaOrdem` (a lista) |
| Técnico | `Tecnico` | `string` |

1. A **ficha**. Com o nome só, a ordem não sabe o limite, o ano nem o status da máquina. E um nome pode ser digitado errado. Com a ficha, `ordem103.Maquina.UltimaLeitura` já funciona.
2. **Aberta, Em andamento, Concluída.** A planilha só mostra a primeira e a última. A do meio é a que faltava: é nela que alguém assume o serviço.
3. A ordem só sai de Aberta **com o nome do técnico**, e só vai para Concluída **depois** de Em andamento.

**O nome igual ao tipo.** Em `public Maquina Maquina { get; private set; }`, a primeira palavra é o tipo e a segunda é o nome do dado. O C\# aceita, e é comum quando só existe uma máquina na ordem.

**Parte B.** O que muda na classe `Maquina`, ainda no `Program.cs`:

```csharp
enum StatusDaMaquina
{
    Operando,
    EmManutencao
}
```

```csharp
    public void EnviarParaManutencao()
    {
        Status = StatusDaMaquina.EmManutencao;
    }

    public void VoltarAOperar()
    {
        Status = StatusDaMaquina.Operando;
    }

    public string DescreverStatus()
    {
        if (Status == StatusDaMaquina.EmManutencao)
        {
            return "Em manutenção";
        }
        else
        {
            return "Operando";
        }
    }
}
```

No programa: `{maquinas[i].DescreverStatus()}` na linha da tabela e `maquinas[i].Status == StatusDaMaquina.EmManutencao` no `if`. A tela é a da Aula 3:

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

**Parte C.** A linha é `using SA1_CadastroDaOficina.Maquinas;`.

**Parte D.** Solução: `Codigo/SA1_CadastroDaOficina_aula04`. O `Ordens/OrdemDeServico.cs` completo:

```csharp
using SA1_CadastroDaOficina.Maquinas;

namespace SA1_CadastroDaOficina.Ordens
{
    public class OrdemDeServico
    {
        public int Numero { get; private set; }
        public Maquina Maquina { get; private set; }
        public string Servico { get; private set; }
        public StatusDaOrdem Status { get; private set; }
        public string Tecnico { get; private set; }

        public OrdemDeServico(int numero, Maquina maquina, string servico)
        {
            Numero = numero;
            Maquina = maquina;
            Servico = servico;
            Status = StatusDaOrdem.Aberta;
            Tecnico = "";   // ninguém pegou ainda
        }

        public void Iniciar(string tecnico)
        {
            if (Status != StatusDaOrdem.Aberta)
            {
                throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Aberta pode ser iniciada.");
            }

            if (tecnico == "")
            {
                throw new ArgumentException($"Falta o técnico da ordem {Numero}. Diga quem vai fazer o serviço.");
            }

            Tecnico = tecnico;
            Status = StatusDaOrdem.EmAndamento;
        }

        public void Concluir()
        {
            if (Status != StatusDaOrdem.EmAndamento)
            {
                throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Em andamento pode ser concluída.");
            }

            Status = StatusDaOrdem.Concluida;
        }

        public string DescreverStatus()
        {
            if (Status == StatusDaOrdem.Aberta)
            {
                return "Aberta";
            }
            else if (Status == StatusDaOrdem.EmAndamento)
            {
                return "Em andamento";
            }
            else
            {
                return "Concluída";
            }
        }
    }
}
```

O começo do `Program.cs`:

```csharp
using SA1_CadastroDaOficina.Maquinas;
using SA1_CadastroDaOficina.Ordens;
```

```text
ORDENS DE SERVIÇO
Ordem  Máquina     Serviço                          Status         Técnico
101    PRENSA-02   Trocar o sensor de temperatura   Concluída      Carla Dias
102    PRENSA-05   Trocar a correia do motor        Em andamento   Davi Reis
103    PRENSA-08   Lubrificar as guias              Aberta
```

**A tabela de testes** (execução real):

| Caso | O que tentar | Espero | O que aconteceu |
|---|---|---|---|
| 10 | `ordem103.Status = StatusDaOrdem.Concluida;` | Recusa | **Não compila:** CS0272, com `OrdemDeServico.Status` |
| 11 | `ordem103.Concluir();` | Recusa | `A ordem 103 está Aberta. Só uma ordem Em andamento pode ser concluída.` |
| 12 | `ordem103.Iniciar("");` | Recusa | `Falta o técnico da ordem 103. Diga quem vai fazer o serviço.` |
| 13 | `ordem101.Iniciar("Davi Reis");` | Recusa | `A ordem 101 está Concluída. Só uma ordem Aberta pode ser iniciada.` |
| 14 | `ordem103.Iniciar("Carla Dias");` | **Aceita** | `Em andamento`, com `Carla Dias` |

- **A história da ordem 102:** casos **11 e 12**. No 11, a ordem pularia direto para Concluída. No 12, ficaria sem nome. O **10** também vale: é o atalho de quem grava direto no status.
- **O caso 13** protege quem fez. Se fosse aceito, o nome da Carla seria trocado pelo do Davi.
- **Três motivos, três sinais:** no 10, a porta não existe (não compila); no 12, o valor não serve (`ArgumentException`); no 11 e no 13, a hora está errada (`InvalidOperationException`).

**O Git** (execução real, com identidade fictícia):

```text
> git commit -m "Maquina: o status agora é uma lista fechada"
[main 4576bfb] Maquina: o status agora é uma lista fechada
 1 file changed, 25 insertions(+), 6 deletions(-)

> git commit -m "Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas"
[main 8f352a1] Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas
 3 files changed, 81 insertions(+), 75 deletions(-)
 create mode 100644 Maquinas/Maquina.cs
 create mode 100644 Maquinas/StatusDaMaquina.cs

> git commit -m "OrdemDeServico com status em lista fechada e técnico obrigatório"
[main 2de9746] OrdemDeServico com status em lista fechada e técnico obrigatório
 3 files changed, 94 insertions(+)
 create mode 100644 Ordens/OrdemDeServico.cs
 create mode 100644 Ordens/StatusDaOrdem.cs
> git log --oneline
2de9746 OrdemDeServico com status em lista fechada e técnico obrigatório
8f352a1 Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas
4576bfb Maquina: o status agora é uma lista fechada
9b13019 Maquina recusa limite e leitura fora da faixa do sensor
b8a3365 Maquina: só a própria classe grava os dados
e960864 Maquina registra leitura, calcula a situação e muda o status
4934ee1 Construtor da classe Maquina: nenhuma ficha nasce em branco
b11c7a0 Cadastro com a classe Maquina e três objetos
abb08ea Programa antigo da oficina: um vetor para cada coluna
```

No `git status` antes do segundo commit, a pasta nova aparece em **Untracked files**. É por isso que o comando é `git add .`, com o ponto. O envio foi testado com um repositório **neste computador**, e não com o GitHub.

**V1, respostas que atendem.** "Se a ordem guardasse só o nome, eu não conseguiria saber se a prensa está em manutenção." "Com a ficha, se a leitura da prensa mudar, a ordem já mostra a nova."

## 6. AT06 — A Lia em dois lugares

Solução: `Codigo/AT06_HeroiOcupado_solucao`.

1. A Lia está em **duas** missões ao mesmo tempo.
2. a 4. A lista e a classe `Personagem`:

```csharp
namespace AT06_HeroiOcupado.Personagens
{
    public enum StatusDoHeroi
    {
        Livre,
        EmMissao
    }
}

namespace AT06_HeroiOcupado.Personagens
{
    public class Personagem
    {
        public string Nome { get; private set; }
        public int Nivel { get; private set; }
        public StatusDoHeroi Status { get; private set; }

        public Personagem(string nome, int nivel)
        {
            Nome = nome;
            Nivel = nivel;
            Status = StatusDoHeroi.Livre;
        }

        public void SairEmMissao()
        {
            if (Status != StatusDoHeroi.Livre)
            {
                throw new InvalidOperationException($"{Nome} já está numa missão. Espere terminar.");
            }

            Status = StatusDoHeroi.EmMissao;
        }

        public void Voltar()
        {
            Status = StatusDoHeroi.Livre;
        }
    }
}
```

Em `Missao`, as duas linhas novas:

| Método | A linha nova | Onde |
|---|---|---|
| `Iniciar` | `Heroi.SairEmMissao();` | Depois da conferência, **antes** de mudar o status |
| `Concluir` | `Heroi.Voltar();` | Depois da conferência |

5. Tela final:

```text
Resgatar o gato: Concluída
Acordar o dragão: Em andamento
```

6. **Antes.** Na outra ordem, a pessoa recusa, mas a missão já ficou Em andamento, **sem ninguém nela**. A mensagem na tela é a mesma, e por isso o engano é difícil de ver.

## 7. Verificação do Material Teórico (seção 18)

1. `Laboratório: Trancada` (executado).
2. `Aberta`, `Fechada` e `Trancada`. Ela nasce **Aberta**.
3. Não compila: CS0272. É **antes** de executar.
4. Para, com `Laboratório está Trancada. Destranque primeiro.`
5. Para no `Trancar`, com `Laboratório está Aberta. Só dá para trancar uma porta Fechada.`
6. A **hora** estava errada. O aviso é `InvalidOperationException`.
7. `Laboratório: Fechada`. A porta foi destrancada **sem chave**. Falta uma conferência no `Fechar`.
8. `Destrancar`. Precisa conferir se a porta está **Trancada**. Uma resposta (testada):

```csharp
    public void Destrancar()
    {
        if (Status != StatusDaPorta.Trancada)
        {
            throw new InvalidOperationException($"{Lugar} está {Status}. Só dá para destrancar uma porta Trancada.");
        }

        Status = StatusDaPorta.Fechada;
    }
```

9. Porque os três nomes não têm acento nem espaço: o nome do código já é bom para a tela.
10. `namespace Escola.Portas`; `using Escola.Portas;`; `public`, na classe **e** na lista.

## 8. Versões com erro testadas (para reconhecer o sintoma)

### Não compilam: a lista

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `PosicaoEmCampo.Batata` | CS0117: `"PosicaoEmCampo" não contém uma definição para "Batata"` | "Está na lista?" |
| `PosicaoEmCampo.meio` | CS0117: `...não contém uma definição para "meio"` | "Como está escrito na lista?" |
| `MudarPosicao(Meio)` | CS0103: `O nome "Meio" não existe no contexto atual` | "De qual lista é esse Meio?" |
| `MudarPosicao("Meio")` | CS1503: `Argumento 1: não é possível converter de "string" para "PosicaoEmCampo"` | "Texto ou valor da lista?" |
| `Status = "Em manutencao";` | CS0029: `Não é possível converter implicitamente tipo "string" em "StatusDaMaquina"` | "O status ainda é um texto?" |
| `Posicao == "Gol"` | CS0019: `O operador "==" não pode ser aplicado a operandos dos tipos "PosicaoEmCampo" e "string"` | "Você compara lista com texto?" |
| `Gol;` na lista | CS1003: `Erro de sintaxe, "," esperado` | "Que sinal separa os valores?" |
| Esqueceu a vírgula | CS1003: `Erro de sintaxe, "," esperado` | "O que separa os dois?" |
| `Em andamento` na lista | CS1003: `Erro de sintaxe, "," esperado` | "Um nome pode ter espaço?" |
| `"Gol"` na lista | CS1001: `Identificador esperado` | "A lista tem textos ou nomes?" |
| A lista antes do programa | CS8803: `As instruções de nível superior precisam preceder as declarações de namespace e de tipo.` | "O que vem primeiro: o programa ou os moldes?" |
| Um `=` só no `if` | CS0029: `Não é possível converter implicitamente tipo "StatusDaMissao" em "bool"` | "Você quer guardar ou comparar?" |

### Não compilam: as fichas e as gavetas

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `new Missao("Abrir o portão", "Theo")` | CS1503: `Argumento 2: não é possível converter de "string" para "Personagem"` | "A missão quer o nome ou a ficha?" |
| `new OrdemDeServico(103, "PRENSA-08", ...)` | CS1503: `Argumento 2: não é possível converter de "string" para "SA1_CadastroDaOficina.Maquinas.Maquina"` | A mesma |
| Faltou um `using` no `Program.cs` | CS0246, seis vezes: `O nome do tipo ou do namespace "Personagem" não pode ser encontrado...` | "Em que gaveta está? Você abriu?" |
| Faltou o `using` no `Missao.cs` | CS0246, no `Missao.cs`: a mesma mensagem | "Em qual arquivo está o erro?" |
| `using` no meio do programa | CS1529: `Uma cláusula using deve preceder todos os outros elementos definidos no namespace...` | "Onde fica o `using`?" |
| `using AT04_QuadroDeMissoes.Missao;` | CS0234: `O nome de tipo ou namespace "Missao" não existe no namespace "AT04_QuadroDeMissoes"...` | "O nome da pasta ou o da classe?" |
| A classe sem `public` | CS0051 e CS0053: `Acessibilidade inconsistente...` | "As outras gavetas enxergam essa classe?" |
| A lista sem `public` | CS0053: `Acessibilidade inconsistente: tipo de propriedade "StatusDaOrdem" é menos acessível...` | A mesma |
| Copiou e não apagou do `Program.cs` | CS0051 e CS0053, no `Missao.cs` | "Quantas classes `Personagem` existem agora?" |
| Colou a classe dentro da classe vazia | CS0542: `"Personagem": nomes de membro não podem ser os mesmos do seu tipo delimitador` | "O que tinha no arquivo quando ele nasceu?" |
| `public class StatusDaOrdem`, com a lista dentro | CS1519: `Invalid token ',' in a member declaration` | "É uma classe ou uma lista?" |

O Visual Studio mostra em inglês a mensagem do CS1519. É assim mesmo.

### Compilam, mas o resultado está errado

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `{maquinas[i].Status}` na tabela | `EmManutencao` na tela | "Quem sabe o texto com acento?" |
| `{quadro[i].Heroi}` na tabela | `Personagem` no lugar do nome | "O que da ficha você quer mostrar?" |
| `==` no lugar de `!=` | `Resgatar o gato está Em andamento. Só dá para concluir uma missão Em andamento.` | "Leia a mensagem em voz alta. Faz sentido?" |
| Mudou o status antes de conferir | `Resgatar o gato está Concluída. Só dá para concluir uma missão Em andamento.` | "Quando a pergunta foi feita, onde a missão já estava?" |
| Esqueceu a conferência no `Concluir` da ordem | A ordem 103 fica `Concluída`, sem técnico | "Isso já aconteceu na planilha?" |
| Esqueceu `Tecnico = "";` | Funciona, com o aviso CS8618 | "Quanto vale o técnico antes de alguém pegar?" |
| Vírgula depois do último valor da lista | Funciona | Nenhuma: o C\# aceita |
| `;` depois da última chave da lista | Funciona | Nenhuma: não é necessário |
| Esqueceu de preencher o dado no construtor | Vale o **primeiro** da lista: `Pequeno` | "Quem disse que o copo é pequeno?" |

### Para a Aula 5 (não corrija hoje)

- **Não existe um desenho do sistema.** Quem abre o projeto precisa ler os arquivos para saber que a ordem guarda uma máquina. O diagrama de classes mostra isso numa página.
- **Uma máquina Em manutenção não sabe que tem uma ordem aberta,** e a ordem não muda o status da máquina. Se alguém perguntar, anote no quadro: é uma boa regra para o futuro. A AT06 mostra o caminho.
