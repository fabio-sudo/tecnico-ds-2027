
# Aula 21 — Material teórico: receber e conferir

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Os jogos, os jogadores e as ordens deste material são **fictícios**. O código foi compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. As telas são reais.

> **Duas frases resumem a aula:** *peça só o que a pessoa sabe; o resto é com a API.* E: *certo, 201 e guardou; errado, 400 e nada mudou.*

## 1. Criar um personagem

Num jogo on-line, a tela de criação pergunta duas coisas: o **nome** e a **classe**. Você escreve, confirma e pronto. O jogo mostra o personagem completo: número 48213, nível 1, 100 moedas.

De onde vieram o número, o nível e as moedas? **Do jogo.** Ele não perguntou, porque isso não é com você. Imagine se perguntasse: todo mundo começava no nível 99.

E se você deixa o nome em branco? O jogo não cria nada. Ele avisa: "escreva um nome".

Uma API que recebe dados faz as mesmas três coisas: **pede só o necessário**, **completa o resto** e **recusa o que está errado**.

## 2. O formulário e a ficha

<img src="img/formulario_e_ficha.png" alt="A pessoa manda o NovoJogador, com nome Nina, time Roxo e posição Ala. A API dá o número e põe zero gols. O que ela guarda é o Jogador, com id 7, nome, time, posição e gols 0" width="410">

São duas classes, com dois trabalhos:

| | `NovoJogador` | `Jogador` |
|---|---|---|
| Para quê | Receber o que a pessoa escreveu | Ser o jogador do campeonato |
| Tem | Nome, time e posição | Tudo: id, nome, time, posição e gols |
| Quem enche | O .NET, com o corpo do pedido | A API, no construtor |

O `NovoJogador` é um **DTO**, a palavra que você viu na Aula 11: uma classe só com dados, feita para viajar.

<div style="break-before: page"></div>

A classe do formulário é pequena:

```csharp
public class NovoJogador
{
    public string Nome { get; set; } = "";
    public string Time { get; set; } = "";
    public string Posicao { get; set; } = "";
}
```

**Cadê o `private`?** Na Aula 3, você escreveu `{ get; private set; }` para ninguém mudar os gols por fora. Aqui é o contrário. O formulário chega **vazio**, e alguém de fora precisa preencher: o .NET, com o que veio no corpo. Com `private set`, ele não consegue, e os três dados ficam em branco.

O `= ""` diz como o dado começa: um texto vazio.

**E se o método recebesse o `Jogador` inteiro?** Testamos. A Rita mandou `"id": 1` e `"gols": 50` no corpo:

| O método recebe | O que a API guardou |
|---|---|
| `Jogador` | Rita, id **1**, **50** gols. Agora há duas pessoas com o número 1 |
| `NovoJogador` | Rita, id **7**, **0** gol |

No formulário não existe lugar para `id` nem para `gols`. O que vem a mais é ignorado.

## 3. O método que cria

<img src="img/inscrever_por_partes.png" alt="O método Inscrever com seis marcas: 1, HttpPost, este método cria; 2, NovoJogador novo, o corpo vira o formulário; 3, nasce o jogador, o número e os gols são da API; 4, Add, guarda na lista; 5, a senha anda; 6, Created, 201, o endereço dele e o jogador" width="560">

- **`[HttpPost]`** é a etiqueta de quem cria. O endereço é o mesmo da lista: `/api/jogadores`. O que muda é o método do pedido.
- **`NovoJogador novo`**: o .NET lê o JSON do corpo e enche o formulário. `"nome"` vai para `Nome`. Os nomes precisam ser iguais, sem acento. Maiúscula e minúscula, aqui, dão no mesmo.
- **A ordem do construtor importa.** `id`, `nome`, `time`, `posicao`, `gols`. Se você trocar nome com time, o programa compila, e nasce uma pessoa chamada "Roxo".

<div style="break-before: page"></div>

## 4. A resposta 201

Quem cria não responde 200. Responde **201**: "deu certo, **e nasceu uma coisa nova**". São três partes:

<img src="img/resposta_201.png" alt="A resposta: 201 Created, o código; Location /api/jogadores/7 e Content-Type application/json, as etiquetas; e o corpo, com id 7, Nina, Roxo, Ala e 0 gols" width="520">

Uma linha faz tudo:

```csharp
return Created($"/api/jogadores/{jogador.Id}", jogador);
```

- O primeiro dado é o **endereço** de quem nasceu. Ele vai para a etiqueta `Location`, da Aula 15.
- O segundo é o que vai no **corpo**.
- O `$` deixa pôr o valor dentro do texto, como no `Console.WriteLine`. Sem ele, a etiqueta sai com as chaves: `/api/jogadores/{jogador.Id}`.

No Postman, a etiqueta fica na aba **Headers** da resposta:

<img src="img/postman_location.png" alt="O Postman com a resposta 201 Created e a aba Headers aberta: Content-Type application/json, Date, Server Kestrel e Location /api/jogadores/7" width="430">

<div style="break-before: page"></div>

## 5. A lista que esquece

Você inscreve a Nina, e volta **201**, com o id 7. Aí você pede a lista... e a Nina não está lá.

O motivo é uma regra do *framework*: **a cada pedido, a API cria um controller novo**. É como um balcão em que o atendente muda a cada cliente. Se cada um traz o próprio caderno, o que o primeiro escreveu vai embora com ele.

<img src="img/dois_cadernos.png" alt="Sem static, cada atendente traz o próprio caderno: o primeiro escreve 7, Nina; o segundo escreve 7, Otto; o terceiro só mostra os seis do começo. Com static, o caderno é um só e fica no balcão: 7, Nina; 8, Otto; e o terceiro mostra os oito" width="530">

**`static`** deixa o caderno no balcão. O campo não é mais de cada controller. É **um só**, da classe, e todos usam o mesmo:

```csharp
private static int proximoId = 7;

private static List<Jogador> jogadores = new List<Jogador>
```

São **dois** campos, e os dois precisam da palavra. Só na lista, todo mundo nasce com o número 7. Só no número, a senha anda, e ninguém é guardado.

**Por que uma senha, e não contar a lista?** Na próxima aula, a API aprende a apagar. Se o jogador 3 sair, sobram seis, e "contar mais um" daria de novo o 7. A senha do balcão nunca volta: número usado não se repete.

> **Isto é provisório.** A lista mora na memória. Fechou a janela preta, a Nina sumiu, e a lista volta aos seis do começo. Guardar de verdade é trabalho de um banco de dados, nas próximas etapas.

<div style="break-before: page"></div>

## 6. A regra em cima do dado

A API já cria. E aceita **qualquer coisa**. Mandamos um corpo sem o nome:

```json
{"id":9,"nome":"","time":"Roxo","posicao":"Ala","gols":0}
```

Código **201**. Existe agora uma pessoa sem nome no campeonato. Ninguém avisou.

O remédio é uma etiqueta em cima do dado:

<img src="img/regra_por_partes.png" alt="A etiqueta Required com ErrorMessage Escreva o nome do jogador, em cima do dado Nome. Required: obrigatório; sem o nome, vazio ou só com espaços, não passa. ErrorMessage: o aviso que a pessoa vai ler. get; set;: o .NET precisa do set para pôr o que veio no corpo. A resposta: 400 e a mensagem" width="520">

- Vale para o dado que **não veio**, para o texto **vazio** e para o texto **só com espaços**.
- No alto do arquivo, a regra precisa de `using System.ComponentModel.DataAnnotations;`.
- **A mensagem é para uma pessoa.** "Escreva o nome do jogador." diz o que fazer. "Erro no campo Nome" não diz.

## 7. Quem confere?

Você não escreve nenhum `if`. Quem confere é o **`[ApiController]`**, a etiqueta que está em cima da classe desde a Aula 19. Antes de chamar o método, ele olha o formulário:

<img src="img/certo_ou_errado.png" alt="POST /api/jogadores. Os dados estão certos? Não: 400, volta a mensagem, nada mudou na lista. Sim: 201, volta o jogador criado, tem um a mais na lista" width="430">

Com dado errado, o seu método **nem começa**. Por isso a lista não muda.

<div style="break-before: page"></div>

O corpo do 400 tem várias linhas. A que interessa é a **`errors`**. Quando faltam os três dados, vêm os três avisos de uma vez:

```json
"errors":{"Nome":["Escreva o nome do jogador."],"Time":["Escreva o time."],"Posicao":["Escreva a posição."]}
```

É essa parte que uma tela mostra embaixo de cada campo do formulário.

## 8. Um exemplo inteiro

A coleção de jogos das últimas aulas, agora com um lugar para guardar jogo novo. A pessoa escreve o nome e o estilo. As horas começam em zero.

**O formulário**, em `Modelos\NovoJogo.cs`:

```csharp
using System.ComponentModel.DataAnnotations;

namespace Exemplo_ApiDeJogos.Modelos
{
    // O que a pessoa escreve para guardar um jogo na coleção
    public class NovoJogo
    {
        [Required(ErrorMessage = "Escreva o nome do jogo.")]
        public string Nome { get; set; } = "";

        [Required(ErrorMessage = "Escreva o estilo.")]
        public string Estilo { get; set; } = "";
    }
}
```

**Os dois campos**, no começo do controller:

```csharp
private static int proximoId = 4;

private static List<Jogo> jogos = new List<Jogo>
{
    new Jogo(1, "Pista Molhada", "Corrida", 42),
    new Jogo(2, "Vila dos Blocos", "Construção", 180),
    new Jogo(3, "Último Pênalti", "Futebol", 95)
};
```

<div style="break-before: page"></div>

**O método**, no fim do controller:

```csharp
[HttpPost]
public ActionResult<Jogo> Guardar(NovoJogo novo)
{
    Jogo jogo = new Jogo(proximoId, novo.Nome, novo.Estilo, 0);
    jogos.Add(jogo);
    proximoId++;

    return Created($"/api/jogos/{jogo.Id}", jogo);
}
```

O que cada pedido devolve:

| O pedido | Código | O corpo |
|---|---|---|
| `POST /api/jogos` com nome e estilo | 201 | `{"id":4,"nome":"Defesa Total","estilo":"Luta","horas":0}` |
| `POST /api/jogos` sem o estilo | 400 | O aviso: `"Estilo":["Escreva o estilo."]` |
| `GET /api/jogos/4` depois dos dois | 200 | `{"id":4,"nome":"Defesa Total","estilo":"Luta","horas":0}` |

## 9. E quando o dado é um número?

O `[Required]` funciona bem com texto. Com número, há uma armadilha. Um `int` que não veio não fica em branco: ele vale **0**. E zero é um número, então a regra passa.

Para número, use uma faixa:

```csharp
[Range(1950, 2027, ErrorMessage = "O ano vai de 1950 a 2027.")]
public int Ano { get; set; }
```

| O que veio | Sem a faixa | Com a faixa |
|---|---|---|
| O ano não veio | 201, com ano **0** | 400 |
| `"ano": 20224` | 201, com ano **20224** | 400 |
| `"ano": 2024` | 201 | 201 |

<div style="break-before: page"></div>

## 10. O pedido com corpo

Um `GET` só tem endereço. O `POST` leva um **corpo** e uma etiqueta que diz em que formato ele está: o **`Content-Type`**. Aqui é sempre `application/json`.

**No Postman:** escolha `POST` (1), escreva o endereço (2), abra **Body** (3), marque **raw** (4), troque *Text* por **JSON** (5), escreva o corpo e envie (6).

<img src="img/postman_post.png" alt="O Postman com seis marcas: 1, o método POST; 2, o endereço localhost:5080/api/jogadores; 3, a aba Body; 4, raw; 5, JSON; 6, o botão Send. No corpo, nome Nina, time Roxo e posição Ala" width="430">

**No arquivo `.http`:** a etiqueta fica logo embaixo do endereço. Depois vem **uma linha em branco** e, então, o corpo:

```text
### Guardar um jogo: 201 e o jogo
POST {{Exemplo_ApiDeJogos_HostAddress}}/api/jogos
Content-Type: application/json

{
    "nome": "Defesa Total",
    "estilo": "Luta"
}
```

## 11. Os códigos de hoje

<img src="img/codigos_de_hoje.png" alt="201, criei: o número novo e a etiqueta Location; guardou. 400, dado errado: falta algo ou o JSON está quebrado. 415, formato errado: não veio como application/json. 405, aqui não: o endereço existe, mas não aceita POST. Nos três últimos, não guardou nada" width="500">

O primeiro número continua dizendo de quem é a vez. No 400 e no 415, quem mandou corrige e manda de novo. O **405** no seu projeto costuma ter outro motivo: a janela preta aberta é a do programa **antigo**, sem o `[HttpPost]`.

<div style="break-before: page"></div>

## 12. Quando aparece um erro

**O programa liga, e a resposta é estranha:**

| O que aparece | O que houve | O que fazer |
|---|---|---|
| **405** no `POST` | Falta o `[HttpPost]`, ou o programa ligado é o antigo | Feche a janela preta e execute de novo |
| **415** | O corpo está em *Text* | Troque para **JSON**, na aba Body |
| **400** com `is invalid after a value` | O JSON está quebrado: falta vírgula ou aspas | O número em `LineNumber` conta a partir do 0: o 2 é a **terceira** linha. A vírgula falta no fim da linha de cima |
| **400** com todos os avisos, e os dados vieram certos | `private set` no formulário | `{ get; set; }` |
| **400** com o aviso de **um** dado que veio | O nome no JSON é diferente do nome na classe: `posição` e `Posicao` | O mesmo nome, sem acento |
| **201**, e a lista não tem o novo | Falta `static` na lista, ou falta o `Add` | Confira os dois |
| **201**, e todos com o id 7 | Falta `static` no número, ou falta o `++` | Confira os dois |
| **201** com os dados trocados | A ordem no construtor | Compare com a classe `Jogador` |
| **201** com tudo em branco | Falta o `[ApiController]` | A etiqueta em cima da classe |
| **500** com `AmbiguousMatchException` no `GET` | O método novo ficou com `[HttpGet]` | `[HttpPost]` |

**O programa não compila:**

| A mensagem | O que houve | O que fazer |
|---|---|---|
| `CS0246 ... "Required" não pode ser encontrado` | Falta o `using` no alto do formulário | `using System.ComponentModel.DataAnnotations;` |
| `CS0029 ... CreatedResult` | O método promete só um `Jogador` | `ActionResult<Jogador>` |
| `CS7036 ... parâmetro necessário 'gols'` | Falta um dado no construtor | São cinco: o último é o 0 |
| `CS1503 ... de "NovoJogador" para "Jogador"` | Você guardou o formulário na lista | `jogadores.Add(jogador)` |
| `CS1061 ... não contém uma definição para "Gols"` | Você procurou no formulário um dado que é da API | Escreva `0` |

## 13. O que a API ainda deixa passar

A regra confere se o dado **veio**. Não confere se ele faz **sentido**. Na API da oficina, estes dois pedidos dão 201:

- uma ordem para a `PRENSA-99`, máquina que a oficina não tem;
- a mesma ordem mandada duas vezes. Nascem duas, com números diferentes. É a regra da Aula 14: repetir o `POST` cria outra ficha.

Para isso não há etiqueta pronta. São **regras da oficina**, e elas ganham um lugar só delas na Aula 23. Por enquanto, saiba que o furo existe, e escreva no quadro do projeto.

## 14. Para ir além: outra forma de escrever o 201

Na internet, você vai encontrar `CreatedAtAction`. No lugar do endereço pronto, ele recebe o nome do método que busca e monta o endereço sozinho:

```csharp
return CreatedAtAction(nameof(Buscar), new { id = jogador.Id }, jogador);
```

Testamos: o código e o corpo são os mesmos. A etiqueta sai com o endereço completo, `http://localhost:5080/api/jogadores/7`.

<div style="break-before: page"></div>

## 15. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| DTO | O formulário: uma classe só com os dados que viajam |
| `[HttpPost]` | A etiqueta do método que cria |
| `static` | Um só para todos: o caderno que fica no balcão |
| `[Required]` | Obrigatório: não pode faltar, nem vir vazio |
| `ErrorMessage` | O aviso que volta no 400 |
| `[Range]` | A faixa que um número pode ter |
| `Created(...)` | Responde 201, com o endereço e o que nasceu |
| Validar | Conferir os dados antes de guardar |

## 16. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Por que o formulário não tem `id` nem `gols`?
2. A pessoa mandou `"gols": 50`. O que a API faz com isso?
3. Por que o formulário usa `{ get; set; }`, e não `{ get; private set; }`?
4. Voltou 201, mas o jogador não aparece na lista. Cite dois motivos possíveis.
5. O que acontece se só a lista for `static`, e o número não?
6. Você desligou a API e ligou de novo. Onde está a Nina?
7. O nome veio só com espaços. Passa pelo `[Required]`?
8. Quem confere a regra: o seu método ou o `[ApiController]`? Como a lista mostra isso?
9. O que há de errado na mensagem "Campo inválido"?
10. Voltou 415. O que você confere no Postman?
11. Uma API de filmes recebe a nota, de 1 a 5. Por que `[Required]` não basta?
12. A ordem da `PRENSA-99` deu 201. Isso é um defeito da validação? Quem vai resolver?
