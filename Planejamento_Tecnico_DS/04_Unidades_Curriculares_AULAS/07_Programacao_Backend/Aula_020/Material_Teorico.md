
# Aula 20 — Material teórico: listar e buscar

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Os jogos, os jogadores e as ordens deste material são **fictícios**. O código foi compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. As telas são reais.

> **Duas frases resumem a aula:** *uma: achou ou 404. Algumas: a lista, mesmo vazia.* E: *teste o certo e teste o errado.*

## 1. Abrir um jogo ou filtrar a loja

Numa loja de jogos, você faz duas coisas diferentes:

- clica num jogo e abre a página **dele**;
- marca "corrida" e vê **os que combinam**.

Na primeira, você quer **uma** coisa, e a loja sabe qual pelo número. Na segunda, você quer **algumas**, e a loja separa por uma característica.

E quando não dá certo? Se o jogo saiu da loja, a página diz "não encontrado". Se não há nenhum de corrida, a loja não diz que deu erro: ela mostra zero resultados. Uma API responde do mesmo jeito.

## 2. Uma ou algumas

<img src="img/uma_ou_algumas.png" alt="Uma: /api/jogadores/3, com o número no caminho. Achou: 200 e o jogador. Não achou: 404. Algumas: /api/jogadores?time=Azul, com o filtro depois do ponto de interrogação. Achou: 200 e a lista. Não achou: 200 e a lista vazia" width="520">

**Por que a lista vazia não é 404?** Porque a pergunta teve resposta. "Quais jogadores são do Amarelo?" "Nenhum." O endereço existe, a lista existe, e ela está vazia. Já "me dê o jogador 99" não tem resposta possível: essa pessoa não existe.

<div style="break-before: page"></div>

## 3. O número que vem no endereço

`/api/jogadores/3`, `/api/jogadores/4`, `/api/jogadores/5`... Ninguém vai escrever um método para cada número. Você escreve **um** e deixa um lugar vago:

<img src="img/do_endereco_ao_metodo.png" alt="O pedido GET /api/jogadores/3: o número vem no fim. A etiqueta HttpGet com id entre chaves guarda o lugar dele. O método Buscar(int id): o mesmo nome recebe o 3. A busca jogador.Id == id: quem tem o número 3?" width="520">

- **As chaves guardam o lugar.** `[HttpGet("{id}")]` quer dizer: "aqui vem alguma coisa, e eu chamo essa coisa de `id`".
- **O método recebe com o mesmo nome.** `Buscar(int id)`. Com nomes diferentes, o programa compila, o número não chega, e **todo** pedido dá 404.
- **O tipo confere sozinho.** O `id` é `int`. Quem pede `/api/jogadores/abc` recebe **400**, e o seu método nem é chamado.

> Sem as chaves, `[HttpGet("id")]` atende só o endereço `/api/jogadores/id`, com essas duas letras.

## 4. Procurar uma

Na Aula 10, você usou o `First`: ele pega o primeiro da lista. E avisou: se não há ninguém, o programa para. Numa API, isso não serve. Pedir um número que não existe é **comum**, e o servidor não pode cair por isso.

O `FirstOrDefault` procura e aceita não achar:

| O comando | Achou | Não achou |
|---|---|---|
| `First(...)` | devolve o primeiro que combina | para o pedido com erro: **500** |
| `FirstOrDefault(...)` | devolve o primeiro que combina | devolve **`null`** |

> **`null`** quer dizer "nada", "ninguém". Não é zero, e não é um texto vazio. É a caixa sem nada dentro.

<div style="break-before: page"></div>

Com ele, o método inteiro fica assim:

<img src="img/buscar_por_partes.png" alt="O método Buscar com seis marcas: 1, o número vem no endereço; 2, ActionResult, devolve um código e, se achou, o jogador; 3, FirstOrDefault, o primeiro que combina, ou null; 4, não achou ninguém?; 5, NotFound, 404; 6, Ok, 200 e o jogador" width="560">

- **`ActionResult<Jogador>`** diz: "eu devolvo um código e, quando dá certo, um jogador". Sem ele, o método só sabe devolver jogador, e o `NotFound()` não cabe.
- **`NotFound()` e `Ok(...)`** vêm prontos, por herança, do `ControllerBase`. É o presente prometido na Aula 19.
- **O `return` acaba o método.** Quem entra no `if` não chega na última linha.

## 5. A interrogação

Hoje ela aparece em três lugares, sempre com o mesmo recado:

<img src="img/interrogacao.png" alt="string? time: o filtro pode não vir. Jogador? achado: pode não achar ninguém. string? Tecnico: a ordem aberta ainda não tem técnico. A interrogação avisa: aqui pode vir null, que quer dizer nada" width="540">

Quando você escreve `Jogador? achado`, o Visual Studio fica de olho: se você usar o `achado` sem conferir antes, ele avisa. É por isso que depois vem o `if`.

> Não confunda com o `?` do endereço. Em `/api/jogadores?time=Azul`, ele separa o caminho do filtro. É o mesmo sinal, com outro trabalho.

<div style="break-before: page"></div>

## 6. O 404 é trabalho seu

O servidor não adivinha que o jogador não existe. Se você esquecer o `if`, o método faz `Ok(null)`: "está tudo certo, e aqui está... nada". O que volta é **204 No Content**, sem corpo:

| O pedido | Com o `if` | Sem o `if` |
|---|---|---|
| `/api/jogadores/3` | 200 e o jogador | 200 e o jogador |
| `/api/jogadores/99` | **404** | **204**, sem corpo |

Repare no perigo: o programa compila, o 3 funciona, nenhum erro aparece. Só descobre quem pede o 99. Por isso: **teste o certo e teste o errado.**

**Há dois 404 diferentes.** O corpo conta qual é:

<img src="img/dois_404.png" alt="404 sem corpo, em GET /api/jogador/3: ninguém atende esse endereço; confira o endereço e a etiqueta do método. 404 com corpo, em GET /api/jogadores/99, com o título Not Found: o método atendeu e não achou; foi o seu return NotFound, está funcionando" width="520">

Guarde essa pista. Quando aparecer um 404 que você não esperava, a primeira coisa a olhar é o corpo.

<div style="break-before: page"></div>

## 7. Separar algumas

O `Listar` da Aula 19 devolvia tudo. Se alguém mandava `?time=Azul`, ele nem olhava. Para ler o filtro, basta o método receber uma variável com o **mesmo nome** que vem depois do `?`:

<img src="img/listar_por_partes.png" alt="O método Listar com cinco marcas: 1, o endereço é o da classe; 2, string? time, o filtro vem depois do ponto de interrogação; 3, não veio filtro?; 4, a lista inteira; 5, Where, só os que combinam" width="560">

O `Where` e o `ToList` são os da Aula 10. Se ninguém combina, o `Where` devolve uma lista vazia, sozinho. Você não precisa de outro `if`.

**Um `[HttpGet]` só.** Não crie um método para a lista inteira e outro para o filtro: os dois teriam o mesmo endereço, e o servidor não saberia qual chamar.

Os dois métodos, lado a lado:

<img src="img/dois_caminhos.png" alt="Buscar uma: procura pelo número. Achou? Não: 404. Sim: 200 e o jogador. Listar algumas: olha o que veio depois do ponto de interrogação. Veio filtro? Não: 200 e a lista inteira. Sim: 200 e os que combinam" width="500">

<div style="break-before: page"></div>

## 8. Um exemplo inteiro

A coleção de jogos da Aula 19, agora com busca e filtro:

```csharp
using Exemplo_ApiDeJogos.Modelos;
using Microsoft.AspNetCore.Mvc;

namespace Exemplo_ApiDeJogos.Controllers
{
    [ApiController]
    [Route("api/jogos")]
    public class JogosController : ControllerBase
    {
        private List<Jogo> jogos = new List<Jogo>
        {
            new Jogo(1, "Pista Molhada", "Corrida", 42),
            new Jogo(2, "Vila dos Blocos", "Construção", 180),
            new Jogo(3, "Último Pênalti", "Futebol", 95)
        };

        [HttpGet]
        public List<Jogo> Listar(string? estilo)
        {
            if (estilo == null)
            {
                return jogos;
            }

            return jogos.Where(jogo => jogo.Estilo == estilo).ToList();
        }

        [HttpGet("{id}")]
        public ActionResult<Jogo> Buscar(int id)
        {
            Jogo? achado = jogos.FirstOrDefault(jogo => jogo.Id == id);

            if (achado == null)
            {
                return NotFound();
            }

            return Ok(achado);
        }
    }
}
```

<div style="break-before: page"></div>

O que cada pedido devolve:

| O pedido | Código | O corpo |
|---|---|---|
| `/api/jogos/2` | 200 | `{"id":2,"nome":"Vila dos Blocos","estilo":"Construção","horas":180}` |
| `/api/jogos/99` | 404 | O aviso com `"title":"Not Found"` |
| `/api/jogos?estilo=Futebol` | 200 | `[{"id":3,"nome":"Último Pênalti","estilo":"Futebol","horas":95}]` |
| `/api/jogos?estilo=Xadrez` | 200 | `[]` |

Repare no Futebol: veio **um** jogo só, e mesmo assim entre `[ ]`. Filtro sempre devolve lista.

**Dois silêncios que enganam:**

- `?estilo=futebol`, com minúscula, devolve lista **vazia**. Para o `==`, `futebol` e `Futebol` são textos diferentes.
- `?estlo=Futebol`, com o nome errado, devolve **todos**. A API não conhece `estlo`, então não veio filtro nenhum.

Nos dois casos, o código é 200. Quem confere só o código não percebe. Olhe o corpo.

## 9. O status só aceita três palavras

No campeonato, o time é um texto: pode vir qualquer coisa. Na oficina, o status da ordem é um `enum`, como na SA1. Ele só aceita `Aberta`, `EmAndamento` e `Concluida`.

Isso muda a resposta. Quando o método recebe `StatusDaOrdem? status`, o *framework* confere a palavra **antes** de chamar o seu método:

| O pedido | Código | Por quê |
|---|---|---|
| `?status=Aberta` | 200 | É uma das três |
| `?status=aberta` | 200 | Aqui, maiúscula e minúscula dão no mesmo |
| `?status=Banana` | **400** | Não é nenhuma das três: `The value 'Banana' is not valid.` |

**Lista vazia ou 400?** Pergunte: *a API sabe que isso não existe?* Time qualquer pode existir amanhã: lista vazia. Status `Banana` nunca vai existir: 400, "não entendi o pedido".

No arquivo do `enum` há a linha `[JsonConverter(typeof(JsonStringEnumConverter))]`. É o mesmo conversor da Aula 11. Sem ele, o JSON mostraria `"status": 0` no lugar de `"status": "Aberta"`.

<div style="break-before: page"></div>

## 10. Os códigos de hoje

<img src="img/codigos_de_hoje.png" alt="200, está aqui: a ordem ou a lista, mesmo vazia. 404, não existe: essa ordem não há, ou esse endereço. 400, não entendi: abc não é número, Banana não é status. 500, eu tropecei: erro no código da API. O 200 é tudo certo; o 404 e o 400 são a vez de quem pediu; o 500 é a nossa vez" width="540">

Continua valendo a frase da Aula 15: o primeiro número diz de quem é a vez. Um 404 e um 400 podem ser respostas **certas** da sua API. Um 500 nunca é.

## 11. Teste o certo e teste o errado

No treino de um jogo de luta, você não ensaia só o golpe que acerta. Ensaia também a defesa, para quando ele erra. Com a API é igual: para cada rota, um pedido que acha e um que **não** acha.

Eles ficam guardados no arquivo `.http` do projeto. A linha do `###` diz o que se espera:

```text
@Exemplo_ApiDeJogos_HostAddress = http://localhost:5080

### O 2: 200 e o jogo
GET {{Exemplo_ApiDeJogos_HostAddress}}/api/jogos/2
Accept: application/json

### O 99 não existe: 404
GET {{Exemplo_ApiDeJogos_HostAddress}}/api/jogos/99
Accept: application/json
```

- O nome entre `{{ }}` é a variável da primeira linha. Mudou a porta? Mude num lugar só.
- Para enviar, clique em **Enviar solicitação**, em cima do pedido, com a API ligada. Ou copie o endereço para o Postman.
- O arquivo vai para o GitHub junto com o código. Na próxima aula, você confere tudo de novo em um minuto.

<div style="break-before: page"></div>

## 12. Quando aparece um erro

**O programa liga, e a resposta é estranha:**

| O que aparece | O que houve | O que fazer |
|---|---|---|
| **404 sem corpo** no `/3` | Faltam as chaves: `[HttpGet("id")]` | `[HttpGet("{id}")]` |
| **404 com corpo** em **todo** número | O nome na etiqueta é diferente do nome no método | O mesmo nome nos dois |
| **204** no `/99` | Falta o `if` do `null` | `if (achado == null) { return NotFound(); }` |
| **500** e `Sequence contains no matching element` | `First` no lugar de `FirstOrDefault` | Troque |
| **500** e `AmbiguousMatchException` | Dois métodos com o mesmo `[HttpGet]` | Um método só, com o filtro dentro |
| **400** e `The time field is required.` na lista | Falta a interrogação no filtro | `string? time` |
| O filtro devolve **todos** | O nome no endereço não é igual ao do método | Compare letra por letra |
| O filtro devolve **ninguém** | Maiúscula ou acento diferente | Copie a palavra dos dados |

**O programa não compila:**

| A mensagem | O que houve | O que fazer |
|---|---|---|
| `CS0103: O nome "NotFound" não existe` | Falta o `: ControllerBase` na classe | `public class JogadoresController : ControllerBase` |
| `CS0029 ... NotFoundResult` | O método promete só um `Jogador` | `ActionResult<Jogador>` |
| `CS0428: Não é possível converter o grupo de métodos` | Faltam os parênteses | `NotFound()` |
| `CS0272 ... o acessador set é inacessível` | Um `=` só, no lugar de dois | `jogador.Id == id` |
| `CS0266 ... IEnumerable` | Falta o `.ToList()`, ou há um `Where` no lugar do `FirstOrDefault` | Confira qual dos dois é |
| `CS0246 ... "StatusDaOrdem" não pode ser encontrado` | O arquivo não foi copiado para `Modelos` | Copie os dois arquivos |
| Aviso `CS8600`: possível valor nulo | Falta a interrogação | `Jogador? achado` |

<div style="break-before: page"></div>

## 13. Dois no mesmo projeto

No jogo em dupla, os dois veem o mesmo mapa. No Git, cada pessoa tem a **sua cópia** do projeto, e as cópias só se encontram no GitHub.

- **Vai começar a digitar?** `git pull`, para trazer o que a outra pessoa fez.
- **Terminou uma parte?** `git add .`, `git commit` e `git push`, para levar o que você fez.

Quando as duas enviam quase juntas, a segunda recebe `rejected` e a dica `fetch first`. Ninguém perdeu nada. O GitHub só está dizendo: "chegou coisa nova antes de você; traga primeiro". Faça `git pull --no-edit` e, depois, `git push`.

**Combinem quem mexe em qual arquivo.** Cada pessoa num arquivo diferente, e o Git junta tudo sozinho.

## 14. Para ir além: `lider` ou `{id}`?

O `TimesController` da Aula 19 tem `[HttpGet("lider")]`. E se ele ganhar também um `[HttpGet("{id}")]`? Quem atende `/api/times/lider`: o método do líder, ou o da busca, com `id` valendo "lider"?

Testamos. `/api/times/lider` devolve o líder, e `/api/times/2` devolve o time 2. A palavra escrita por extenso ganha do lugar vago.

## 15. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| `{id}` na etiqueta | O lugar vago do endereço, com um nome |
| `null` | Nada, ninguém: a caixa sem nada dentro |
| `?` depois do tipo | "Aqui pode vir `null`" |
| `FirstOrDefault` | O primeiro que combina; se não há, `null` |
| `ActionResult<Jogador>` | Um código e, quando dá certo, um jogador |
| `NotFound()` | Responde 404 |
| `Ok(...)` | Responde 200, com o que está entre os parênteses |
| *Query parameter* | O filtro que vem depois do `?` do endereço |

<div style="break-before: page"></div>

## 16. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Pediram o jogo 99, que não existe. Que código volta?
2. Pediram os jogos de xadrez, e não há nenhum. Que código volta? E que corpo?
3. Por que as duas respostas são diferentes?
4. A etiqueta é `[HttpGet("{numero}")]`, e o método é `Buscar(int id)`. O que acontece?
5. O que o `FirstOrDefault` devolve quando ninguém combina?
6. Alguém esqueceu o `if (achado == null)`. Que código volta quando pedem o 99? Por que isso engana?
7. O que a interrogação diz em `string? time`?
8. Voltou 404, e o corpo está vazio. Foi o seu `NotFound()`?
9. `?time=azul` devolveu lista vazia. O que você confere?
10. `?status=Banana` deu 400, e `?time=Amarelo` deu 200. Explique.
11. Para que serve pedir o 99 depois que o 3 já funcionou?
12. O `git push` respondeu `rejected`. O que houve, e o que você faz?
