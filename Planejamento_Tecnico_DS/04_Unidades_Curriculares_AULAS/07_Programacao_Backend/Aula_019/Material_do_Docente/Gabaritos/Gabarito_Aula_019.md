
# Gabarito — Aula 19 (BE-A019) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas são **reais**. Os projetos foram criados pelo modelo do .NET SDK 10.0.100, compilados e executados em 28/12/2026 (`_fontes/codigo_be_a019.py`). Nos exemplos, a porta é 5080. **Na sala, cada projeto tem a sua.**
>
> Os projetos prontos estão em `Codigo/`: `AT04_ApiDoCampeonato`, `AT05_ApiDaOficina`, `AT06_ApiDoCampeonato_com_partidas` e `AT07_CompleteOController_resolvido`.

---

## 1. AT01 — Cada um por si

**Parte 1.** Não há resposta errada. Estas são comuns, e todas são boas:

| O que a tela precisa | Método | Endereços que aparecem | O que volta |
|---|---|---|---|
| Todos os jogadores | `GET` | `/jogadores`, `/api/jogadores`, `/jogador` | 200 e a lista |
| Partida nova | `POST` | `/partidas`, `/partida`, `/novaPartida` | 201 e a partida |
| As de sábado | `GET` | `/partidas?dia=sabado`, `/partidas/sabado`, `/partidas?data=...` | 200 e a lista |

**Parte 2.** Quase nenhuma dupla fica igual nas três. Se uma ficou, compare com a dupla vizinha.

**Parte 3.** Não ia funcionar. A tela pede um endereço, a API atende outro, e volta 404. **Os dois estão certos, e nada funciona:** falta o combinado.

> **Apareceu verbo no endereço?** Não corrija agora. É a regra 2 da AT02, dez minutos depois.

<div style="break-before: page"></div>

## 2. AT02 — A tabela de rotas da oficina

É a **tabela da turma**, do slide 19. Está também em `Codigo/AT05_ApiDaOficina/ROTAS.md`.

| Para... | Método&nbsp;e&nbsp;endereço | Entra | A API faz | Sai |
|---|---|---|---|---|
| ver os equipamentos | `GET /api/equipamentos` | nada | lista todos | 200 e a lista |
| ver as ordens | `GET /api/ordens` | nada | lista todas | 200 e a lista |
| ver só as abertas | `GET /api/ordens?status=Aberta` | o status, no filtro | separa as que têm esse status | 200 e a lista, mesmo vazia |
| ver uma, a 12 | `GET /api/ordens/12` | o número, no caminho | procura pelo número | 200 e a ordem; 404 se não existe |
| abrir uma ordem | `POST /api/ordens` | o equipamento e o problema, no corpo | confere, dá o número e guarda como Aberta | 201 e a ordem criada; 400 se falta dado |
| corrigir a 12 inteira | `PUT /api/ordens/12` | o número, no caminho; a ordem inteira, no corpo | confere e troca os dados | 200 e a ordem; 400; 404 |
| concluir a 12 | `PATCH /api/ordens/12` | o número, no caminho; status, técnico e data, no corpo | só conclui se há técnico e data | 200 e a ordem; 400; 404 |
| apagar a 15 | `DELETE /api/ordens/15` | o número, no caminho | procura e tira da lista | 204, sem corpo; 404 se não existe |

**Nenhuma ordem aberta:** 200 e lista vazia. A pergunta foi respondida: "nenhuma".

**O que mais aparece:**

| A dupla escreveu | Vale? | O que perguntar |
|---|---|---|
| `GET /api/ordens/abertas` | Funciona. Na turma, é filtro | "E amanhã, as concluídas? Mais um endereço?" |
| `POST /api/ordens/12/concluir` | Muita API faz assim. Aqui, não | "Que palavra é um verbo? Quem diz a ação, no nosso combinado?" |
| `PUT` para concluir | Aceite, se vai a ordem inteira | "E se a tela esquecer um campo?" |
| Concluir só com `status`, no corpo | **Falta** | "Releia o supervisor: o que mais ele disse?" |
| O **número** no corpo do `POST` | **Falta** | "Quem dá o número: o operador ou o sistema?" |
| `DELETE` com 200 | Aceite | "Se volta 200, o que vem no corpo?" |
| 404 para a lista vazia | **Não** | "A pergunta foi respondida?" |

<div style="break-before: page"></div>

## 3. AT03 — O quadro do projeto

**Os três "pronto quando" em branco.** Aceite outras palavras, se der para **ver**:

| Cartão | Uma boa resposta |
|---|---|
| `GET /api/ordens/12` | volta a ordem 12, e um número que não existe dá 404 |
| `POST /api/ordens` | a ordem nova aparece na lista, e a sem equipamento dá 400 |
| `DELETE /api/ordens/15` | a ordem some da lista e volta 204 |

**A ordem.** Há mais de uma boa. O calendário da turma, do slide 24, é este:

| Aula | Cartões |
|---|---|
| 19 | O projeto no GitHub; `GET /api/equipamentos` |
| 20 | `GET /api/ordens`; `GET /api/ordens/12`; `GET /api/ordens?status=Aberta` |
| 21 | `POST /api/ordens` |
| 22 | `PUT` e `PATCH /api/ordens/12`; `DELETE /api/ordens/15` |
| 23 | As regras num lugar só |
| 24 | As ordens num banco de memória |
| 25 | A coleção de pedidos (feita na BE-NP2b); a documentação |

| Pode trocar | Não pode |
|---|---|
| Buscar uma e filtrar as abertas | Qualquer cartão de ordem antes de `GET /api/ordens`: não dá para conferir |
| Corrigir e apagar | A coleção antes das rotas: não há o que testar |
| | O banco antes de haver ordens |

**Um cartão depois de outro:** "`DELETE` depois de listar, porque preciso da lista para ver que sumiu". Qualquer motivo de verdade vale.

**"Pronto quando a rota funcionar":** ninguém consegue conferir. Funcionar é o quê? Falta o que se **vê**.

**Se atrasar:** trocar quem faz, trocar a ordem, fazer juntos ou pedir ajuda. "Fazer mais rápido" não é plano: pergunte como.

<div style="break-before: page"></div>

## 4. AT04 — A primeira rota do campeonato

**Parte B.** A porta é sorteada: aceite qualquer uma. O assunto é a **previsão do tempo**, com números inventados. Cada tela mostra uma lista diferente.

**Parte C.** O *controller* no fim da AT04:

```csharp
using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/times")]
    public class TimesController : ControllerBase
    {
        private List<Time> times = new List<Time>
        {
            new Time(1, "Azul", 7),
            new Time(2, "Verde", 4),
            new Time(3, "Laranja", 9),
            new Time(4, "Roxo", 1)
        };

        [HttpGet]
        public List<Time> Listar()
        {
            return times;
        }

        [HttpGet("lider")]
        public Time Lider()
        {
            return times.OrderByDescending(time => time.Pontos).First();
        }
    }
}
```

**1.** `Time.cs` é uma classe com construtor, como as da Aula 2.

**5.** Em `/api/times`. O palpite `/api/Listar` é o mais comum: o nome do método não entra no endereço.

**6.** Aparece, em **JSON**:

```json
[{"id":1,"nome":"Azul","pontos":7},{"id":2,"nome":"Verde","pontos":4},{"id":3,"nome":"Laranja","pontos":9},{"id":4,"nome":"Roxo","pontos":1}]
```

**7.** `[Route("api/times")]`: **2**. `[HttpGet]`: **1**. `return times;`: **3**.

<div style="break-before: page"></div>

**Parte D.**

**8.** `[HttpGet("lider")]` e `OrderByDescending`.

**9.** **Laranja**, com **9** pontos (com os times do arquivo).

```json
{"id":3,"nome":"Laranja","pontos":9}
```

**10.** **Um time só.** Vem entre chaves `{ }`, sem os colchetes `[ ]` da lista.

**Conversem.**

- Não está escrito inteiro em lugar nenhum. As duas linhas são o `[Route("api/times")]`, na classe, e o `[HttpGet("lider")]`, no método.
- O `app.MapControllers()`, no `Program.cs`. Ele procura todos os *controllers*.
- Não. Partida é outra coisa: vai para o `PartidasController`.

**O arquivo `.http`** fica assim, com a porta da pessoa:

```text
@ApiDoCampeonato_HostAddress = http://localhost:5080

GET {{ApiDoCampeonato_HostAddress}}/api/times
Accept: application/json

###

GET {{ApiDoCampeonato_HostAddress}}/api/times/lider
Accept: application/json

###
```

> **Sem testar:** o botão "Enviar solicitação" do Visual Studio não foi clicado na preparação. O teste da aula é no navegador. O arquivo fica guardado para as próximas aulas.

<div style="break-before: page"></div>

**Os erros mais comuns.** Todos foram provocados de propósito:

| O que aparece | O que houve | O que fazer |
|---|---|---|
| A pasta `Controllers` não veio | "Usar controles" ficou desmarcada | Criar de novo: 2 minutos |
| O projeto não compila, e fala em `Microsoft.AspNetCore.OpenApi` | O OpenAPI ficou marcado, e não há internet | Criar de novo, com a caixa desmarcada |
| `CS0246` em `WeatherForecast` | Apagou um dos dois arquivos do exemplo | Apagar o outro |
| 404 em `/api/times` | Classe sem `public`, ou o `[Route]` diferente | `public class TimesController`; comparar letra por letra |
| 404 só no líder | `private` no método, ou `"/lider"` com barra | `public`; tirar a barra. Com barra, o endereço vira `/lider` |
| O líder responde em `/api/times/api/times/lider` | Repetiu o endereço da classe no método | Só `"lider"` |
| Quem lidera é o Roxo | `OrderBy`: do menor para o maior | `OrderByDescending` |
| 500 e `AmbiguousMatchException` | Dois métodos com `[HttpGet]` iguais | O segundo precisa do pedaço `"lider"` |
| O servidor nem liga: `does not have an attribute route` | Falta o `[Route("...")]` na classe | Pôr embaixo de `[ApiController]` |
| `CS0050 ... Acessibilidade inconsistente` | `Time` sem `public` | `public class Time` |
| `CS0246 ... "Time"` | Falta o `using ApiDoCampeonato.Modelos;` | Escrever na primeira linha |
| `CS0246 ... "HttpGet"`, `"ApiController"` e outros, de uma vez | Falta o `using Microsoft.AspNetCore.Mvc;` | Uma linha resolve todos |
| `CS1003: Erro de sintaxe, "," esperado` | Falta a vírgula entre dois times | A linha está na mensagem |
| `CS0161` | Falta o `return` | `return times;` |

**Dois jeitos de funcionar por acaso:** sem o `[HttpGet]`, o método responde a qualquer pedido, até a `DELETE`. Sem o `: ControllerBase`, também funciona hoje; na Aula 20, vai fazer falta.

<div style="break-before: page"></div>

## 5. AT05 — A API da oficina nasce

**Parte A, 2.** Os quatro dados: `Id` (`int`), `Nome` (`string`), **`Tipo` (`string`)** e **`Ano` (`int`)**. Aceite outros nomes para os dois últimos, se os tipos estão certos. Só avise: o nome da propriedade é o nome que sai no JSON.

```csharp
namespace ApiDaOficina.Modelos
{
    // Um equipamento da oficina
    public class Equipamento
    {
        public int Id { get; private set; }
        public string Nome { get; private set; }
        public string Tipo { get; private set; }
        public int Ano { get; private set; }

        public Equipamento(int id, string nome, string tipo, int ano)
        {
            Id = id;
            Nome = nome;
            Tipo = tipo;
            Ano = ano;
        }
    }
}
```

**3.** O *controller*:

```csharp
using ApiDaOficina.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDaOficina.Controllers
{
    [ApiController]
    [Route("api/equipamentos")]
    public class EquipamentosController : ControllerBase
    {
        private List<Equipamento> equipamentos = new List<Equipamento>
        {
            new Equipamento(1, "PRENSA-02", "Prensa", 2015),
            new Equipamento(2, "PRENSA-05", "Prensa", 2019),
            new Equipamento(3, "PRENSA-08", "Prensa", 2012),
            new Equipamento(4, "PRENSA-11", "Prensa", 2021),
            new Equipamento(5, "TORNO-01", "Torno", 2025),
            new Equipamento(6, "TORNO-02", "Torno", 2026)
        };

        [HttpGet]
        public List<Equipamento> Listar()
        {
            return equipamentos;
        }
    }
}
```

**4.** Voltam **seis** máquinas:

```json
[{"id":1,"nome":"PRENSA-02","tipo":"Prensa","ano":2015},{"id":2,"nome":"PRENSA-05","tipo":"Prensa","ano":2019},{"id":3,"nome":"PRENSA-08","tipo":"Prensa","ano":2012},{"id":4,"nome":"PRENSA-11","tipo":"Prensa","ano":2021},{"id":5,"nome":"TORNO-01","tipo":"Torno","ano":2025},{"id":6,"nome":"TORNO-02","tipo":"Torno","ano":2026}]
```

| Também dá para mostrar | O que volta | Por quê |
|---|---|---|
| `GET /api/ordens` | 404 | Está **combinada**, e ainda não está pronta. É a Aula 20 |
| `GET /api/equipamentos/1` | 404 | Não está nem na tabela |

**Parte B.** Com o `.gitignore` antes do `git add`, o `git status` mostra dez arquivos, sem `bin` e `obj`. O modelo já traz o `README` que a dupla copiou; nenhum outro papel ainda.

**Parte C, 2.** O que costuma faltar no `README`: a **porta** (ficou `______`), o nome do arquivo para abrir, e que o navegador não abre sozinho. Tudo o que a Pessoa 1 teve vontade de **dizer** é o que falta **escrever**.

<div style="break-before: page"></div>

**Depois do `git pull`** da Pessoa 1, chegam **dois** arquivos: `QUADRO.md` e `ROTAS.md`. O Terminal mostra `Fast-forward` e `2 files changed`.

**Parte D.** Os dois cartões de hoje vão para FEITO. O `QUADRO.md` pronto está em `Codigo/AT05_ApiDaOficina`.

| O que aparece | O que houve | O que fazer |
|---|---|---|
| `bin` e `obj` no `git status` | O `gitignore` veio depois do `add` | `dotnet new gitignore`, `git rm -r --cached bin obj` e `git add .` |
| O `clone` diz que o repositório não existe | O convite não foi aceito, ou a conta aberta no computador é outra | Aceitar em `github.com/notifications`; Guia do Git, seções 27 e 28 |
| O `push` é recusado, e fala em `fetch first` | O outro enviou antes | `git pull --no-edit` e depois `git push`. O Git junta os dois |
| O mesmo aviso, no **primeiro** `push` | O repositório foi criado com README, no site | Criar outro, **vazio**, e trocar o endereço: `git remote set-url origin` (Guia do Git, seção 28) |
| A tabela do `ROTAS.md` sai quebrada no site | Apagou uma barra vertical | Cada linha tem sete barras |
| `address already in use` | A API já está ligada neste computador | Fechar a outra janela preta |

<div style="break-before: page"></div>

## 6. AT06 — As partidas

**1.** `GET /api/partidas`: 200 e a lista. `GET /api/partidas/empates`: 200 e a lista, mesmo vazia.

```csharp
using ApiDoCampeonato.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace ApiDoCampeonato.Controllers
{
    [ApiController]
    [Route("api/partidas")]
    public class PartidasController : ControllerBase
    {
        private List<Partida> partidas = new List<Partida>
        {
            new Partida(1, "Azul", 3, "Verde", 1),
            new Partida(2, "Laranja", 2, "Roxo", 0),
            new Partida(3, "Verde", 2, "Laranja", 2)
        };

        [HttpGet]
        public List<Partida> Listar()
        {
            return partidas;
        }

        [HttpGet("empates")]
        public List<Partida> Empates()
        {
            return partidas.Where(partida => partida.GolsDaCasa == partida.GolsDoVisitante).ToList();
        }
    }
}
```

**5.** Sim: `/api/times` e `/api/times/lider` continuam iguais.

**6.** O `Program.cs` e o `TimesController`. É a vantagem de separar.

**Pense.** Os dois funcionam. Com `?resultado=empate`, amanhã entram `vitoria-da-casa` e outros **sem** endereço novo. Por isso a oficina usa filtro para o status. O filtro é programado na Aula 20.

<div style="break-before: page"></div>

## 7. AT07 — Complete o controller

| | A certa | O que a outra faz |
|---|---|---|
| 1 | **2ª**: `[Route("api/times")]` | O endereço tem verbo: `/api/verTimes`. Em `/api/times`, 404 |
| 2 | **1ª**: `[HttpGet]` | Com `[HttpPost]`, o navegador recebe 405 |
| 3 | **1ª**: `[HttpGet("lider")]` | Com a barra, o endereço é `/lider`, e `/api/times/lider` dá 404 |
| 4 | **2ª**: `OrderByDescending` | Mostra o Roxo, que tem **menos** pontos |

- **Sem escolher nada no item 1,** o servidor nem liga: `does not have an attribute route`. É o aviso da folha.
- **Só com o item 1 escolhido,** `/api/times` já responde. Sem o atributo, o método atende **qualquer** pedido. Escolher o item 2 é o que diz "só o `GET`".

**A rota do lanterna:** `[HttpGet("lanterna")]` e o método com `OrderBy`. Volta o **Roxo**, com 1 ponto.

**Completem:** classe; método. `PartidasController`. Janela preta.

## 8. Fechamento

**Só os tornos:** `GET`, `/api/equipamentos?tipo=Torno`. O nome do filtro pode ser outro, como `tipo=torno` ou `categoria=Torno`.

| A pessoa escreveu | O que ela já sabe | O que falta |
|---|---|---|
| `/api/equipamentos/torno` | A coisa e o método | Algumas: filtro, depois do `?` |
| `/api/tornos` | O plural e o `/api` | Torno é um **tipo** de equipamento |
| `GET /api/verTornos` | O método | O verbo já está no `GET` |

## 9. Material Teórico — Confira o que você aprendeu

1. Porque quem faz a tela e quem faz a API precisam usar o mesmo endereço. Mudar no papel é rápido.
2. `GET /api/jogos?estilo=Futebol`.
3. 200, com a lista vazia: `[]`.
4. 404.
5. Ninguém consegue conferir só olhando. Falta dizer o que aparece.
6. "Usar controles".
7. Não. O `MapControllers` acha sozinho.
8. `GET /api/partidas/hoje`.
9. A classe é `public`? O método é `public`? O `[Route]` está igual? Há barra no começo do `[HttpGet("...")]`? Duas bastam.
10. Existe. Falta um método para aquele pedido.
11. Três: um para cada coisa.
12. Diz a quem vai usar a API o que ela responde, e guarda o histórico das mudanças.
