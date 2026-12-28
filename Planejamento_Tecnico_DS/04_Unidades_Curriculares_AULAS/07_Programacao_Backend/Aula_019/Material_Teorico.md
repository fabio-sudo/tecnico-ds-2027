
# Aula 19 — Material teórico: o projeto e a primeira rota

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Os jogos deste material são **fictícios**. O código foi compilado e executado com o .NET SDK 10.0.100 em 28/12/2026. As telas são reais.

> **Duas frases resumem a aula:** *primeiro o combinado, depois o código.* E: *uma coisa, um controller.*

## 1. O mapa dos botões

Você já trocou de jogo e apertou o botão errado? Num jogo de futebol, aquele botão chuta. No outro, ele dá um carrinho.

Quem fez o jogo e quem joga precisam do mesmo **mapa de botões**. Sem ele, os dois estão certos, cada um do seu jeito, e nada funciona.

Com uma API é igual. Uma pessoa faz a tela, outra faz a API. O mapa dos botões delas é a **tabela de rotas**.

<img src="img/combinado.png" alt="Cada um por si: a tela pede GET /ordens, a API responde em /api/verOrdens, e o resultado é 404. Com o combinado: a tela pede GET /api/ordens, a API responde em /api/ordens, e o resultado é 200" width="520">

> **Rota** é um método e um endereço que a API atende. `GET /api/jogos` é uma rota. `POST /api/jogos` é outra.

<div style="break-before: page"></div>

## 2. Entra, a API faz, sai

Todo programa faz três coisas: recebe, trabalha e devolve. Uma rota também.

| A parte | A pergunta | Onde olhar |
|---|---|---|
| **Entra** | O que a API precisa receber? | No caminho, no filtro ou no corpo |
| **A API faz** | Que trabalho ela tem? | Comece com um verbo: lista, procura, confere, guarda, troca, tira |
| **Sai** | O que volta? | O código e o corpo, quando dá certo **e** quando dá errado |

<img src="img/linha_da_tabela.png" alt="Abrir uma ordem: POST /api/ordens. Entra: o equipamento e o problema, no corpo. A API faz: confere os dados, dá o número e guarda como Aberta. Sai: 201 e a ordem criada, ou 400 se falta um dado" width="540">

**Por que escrever o que sai quando dá errado?** Porque vai dar errado. Alguém vai pedir uma ordem que não existe. Se o combinado não diz o que volta, quem faz a tela descobre tarde.

<div style="break-before: page"></div>

## 3. Como montar uma tabela de rotas

Alguém conta o que precisa. Você transforma cada pedido numa linha. Veja com a coleção de jogos de uma pessoa:

> "Quero ver os meus jogos. Às vezes, só os de corrida. Quero abrir um e ver os detalhes. Quando ganho um jogo, ponho na lista. Quando troco com alguém, tiro."

1. **Ache a coisa.** Do que ela fala? De **jogos**. O endereço é `/api/jogos`.
2. **Ache a ação** e escolha o método. Ver é `GET`. Pôr é `POST`. Tirar é `DELETE`.
3. **É uma ou são algumas?** Uma: o número vai no caminho. Algumas: o filtro vai depois do `?`.
4. **Escreva o que sai**, também quando dá errado.

| Para... | Método e endereço | Entra | A API faz | Sai |
|---|---|---|---|---|
| ver os jogos | `GET /api/jogos` | nada | lista todos | 200 e a lista |
| ver os de corrida | `GET /api/jogos?estilo=Corrida` | o estilo, no filtro | separa os desse estilo | 200 e a lista, mesmo vazia |
| ver o jogo 2 | `GET /api/jogos/2` | o número, no caminho | procura pelo número | 200 e o jogo; 404 se não existe |
| pôr um jogo | `POST /api/jogos` | o nome e o estilo, no corpo | confere, dá o número e guarda | 201 e o jogo criado; 400 se falta o nome |
| tirar o jogo 2 | `DELETE /api/jogos/2` | o número, no caminho | procura e tira da lista | 204, sem corpo; 404 se não existe |

**Lista vazia não é erro.** "Não tenho nenhum de corrida" é uma resposta certa: 200 e `[]`. Já "o jogo 99" não existe: 404.

<div style="break-before: page"></div>

## 4. O quadro do projeto

Num jogo de missões, você não faz tudo ao mesmo tempo. Há uma lista do que falta, a missão de agora e as que já acabaram. O quadro do projeto é isso. O nome mais usado é ***kanban***.

<img src="img/quadro.png" alt="O quadro com três colunas. A FAZER, na ordem em que vão. FAZENDO, um cartão por pessoa. FEITO, a outra pessoa conferiu" width="480">

Três regras fazem o quadro funcionar:

- **Um cartão por pessoa em FAZENDO.** Quem começa cinco coisas não termina nenhuma.
- **A ordem é a da necessidade.** Não dá para concluir uma ordem se ainda não dá para ver as ordens.
- **Cada cartão diz "Pronto quando..."** E o que está escrito tem de dar para **ver**.

| Fraco | Bom |
|---|---|
| Pronto quando funcionar | Pronto quando `GET /api/jogos` volta 200 e os três jogos |
| Pronto quando a busca estiver boa | Pronto quando o jogo 2 aparece, e o jogo 99 dá 404 |

**E se atrasar?** Acontece em todo projeto. O quadro mostra cedo. Aí a dupla decide: muda quem faz, muda a ordem ou pede ajuda. Isso é **replanejar**. Esconder o atraso é que é problema.

<div style="break-before: page"></div>

## 5. Criar o projeto de API

É o caminho da Aula 17, com outro modelo.

**1.** Em **Criar um projeto**, pesquise `API Web do ASP.NET Core` (1), escolha o modelo com esse nome (2) e clique em **Próximo** (3). O de baixo, que termina em *(native AOT)*, é outro.

<img src="img/vs_criar_modelo.png" alt="A janela Criar um novo projeto do Visual Studio, com três marcas: 1, a caixa de pesquisa; 2, o modelo API Web do ASP.NET Core; 3, o botão Próximo" width="480">

**2.** Dê o nome, escolha a pasta e **marque** "Colocar a solução e o projeto no mesmo diretório".

**3.** Em Informações adicionais, confira as três caixas:

<img src="img/vs_criar_opcoes.png" alt="A janela Informações adicionais, com três marcas: 1, Configurar para HTTPS, desmarcada; 2, Habilitar o suporte a OpenAPI, desmarcada; 3, Usar controles, marcada" width="330">

- **HTTPS desmarcado** (1): o cliente e o servidor estão no mesmo computador, como na Aula 17.
- **OpenAPI desmarcado** (2): é a documentação automática. Ela instala um pacote e fica para a Aula 25.
- **Usar controles marcado** (3): "controles" é como o Visual Studio traduziu ***controllers***.

<div style="break-before: page"></div>

**Pelo Terminal** é uma linha, com o mesmo resultado:

```text
dotnet new webapi --use-controllers --no-openapi --no-https -o ApiDeJogos
```

## 6. O que nasceu na pasta

O modelo traz um exemplo pronto: uma previsão do tempo inventada, com números sorteados. Ligue com **Ctrl + F5**. Neste modelo, o navegador **não** abre sozinho. Escreva o endereço, com a porta que a janela preta mostra:

<img src="img/nav_previsao.png" alt="O navegador em localhost:5080/weatherforecast, com uma lista em JSON: data, temperatura e uma palavra em inglês" width="440">

Funcionou? O projeto está bom. Agora apague o exemplo: `WeatherForecast.cs` e `Controllers/WeatherForecastController.cs`.

O `Program.cs` parece com o da Aula 17. Só que não há nenhum endereço nele:

| A linha | O que faz |
|---|---|
| `var builder = WebApplication.CreateBuilder(args);` | Prepara, como na Aula 17 |
| `builder.Services.AddControllers();` | "Este projeto usa *controllers*" |
| `var app = builder.Build();` | Monta, como na Aula 17 |
| `app.UseAuthorization();` | Lugar das permissões de quem pode entrar. Ainda não usamos |
| `app.MapControllers();` | **Procura** todos os *controllers* do projeto e liga os endereços deles |
| `app.Run();` | Liga e fica esperando |

Você não mexe no `Program.cs` para criar uma rota. O `MapControllers` acha sozinho.

<div style="break-before: page"></div>

## 7. Uma coisa, um controller

Na Aula 17, cada rota era uma linha no `Program.cs`. Com três rotas, ótimo. A API da oficina vai ter oito, com conferências e regras. Tudo num arquivo só vira uma mochila sem bolso.

<img src="img/uma_coisa_um_controller.png" alt="De um lado, todas as rotas no Program.cs: com 8 rotas, ninguém acha nada. Do outro, TimesController, só o que é de time; PartidasController, só o que é de partida; JogadoresController, só o que é de jogador" width="450">

> **Controller** é a classe que recebe os pedidos de **uma** coisa e devolve as respostas. O nome é a coisa, no plural, mais a palavra `Controller`. Não tem nada a ver com o controle do videogame.

É a mesma ideia da SA1: cada classe cuida de um assunto.

## 8. O controller por partes

<img src="img/controller_por_partes.png" alt="O código do TimesController com seis marcas: 1, ApiController, é um controller de API; 2, Route, o endereço desta coisa; 3, o nome da classe; 4, os dados, por enquanto uma lista; 5, HttpGet, o método do pedido; 6, return, a resposta" width="470">

O que está entre colchetes, como `[HttpGet]`, chama-se **atributo**. É uma etiqueta que você cola na classe ou no método. O *framework* lê a etiqueta e sabe o que fazer. (Não confunda com os atributos da classe, que são os dados dela.)

`: ControllerBase` é herança, como na Aula 6. A sua classe ganha pronto o que todo *controller* precisa. Na Aula 20, você usa o primeiro presente: responder 404.

<div style="break-before: page"></div>

#### Um exemplo inteiro

A coleção de jogos tem uma classe só com dados, `Modelos/Jogo.cs`, e o *controller*:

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
        public List<Jogo> Listar()
        {
            return jogos;
        }

        [HttpGet("mais-jogado")]
        public Jogo MaisJogado()
        {
            return jogos.OrderByDescending(jogo => jogo.Horas).First();
        }
    }
}
```

`GET /api/jogos` devolve a lista:

<img src="img/nav_jogos.png" alt="O navegador em /api/jogos, com três jogos em JSON, entre colchetes" width="440">

`GET /api/jogos/mais-jogado` devolve **um** jogo:

```text
{"id":2,"nome":"Vila dos Blocos","estilo":"Construção","horas":180}
```

Repare nas chaves: `[ ]` é uma lista, `{ }` é uma coisa só.

<div style="break-before: page"></div>

#### O endereço é uma soma

<img src="img/endereco_montado.png" alt="Na classe, Route api/times. No método, HttpGet lider. Somados, formam GET /api/times/lider. O HttpGet sozinho, sem parênteses, atende o endereço da classe" width="500">

- **Não ponha a barra** antes do pedaço. `[HttpGet("/lider")]`, com barra, quer dizer "comece do zero": o endereço vira `/lider`, sem `/api/times`.
- **Não repita** o endereço da classe. `[HttpGet("api/times/lider")]` viraria `/api/times/api/times/lider`.
- **O nome do método não entra no endereço.** `Listar` e `Lider` são para quem lê o código. O que vale é o atributo.

## 9. Do pedido ao método

<img src="img/do_pedido_ao_metodo.png" alt="1, o pedido GET /api/times/lider chega na porta 5080. 2, o MapControllers, no Program.cs, procura quem atende. 3, a classe TimesController é dona de /api/times. 4, o método Lider procura o time. 5, a resposta sai com 200, em JSON" width="560">

| O que chegou | O que volta | Por quê |
|---|---|---|
| `GET /api/jogos` | 200 e a lista | Há um método para esse endereço |
| `GET /api/jogo` | **404** | Falta o `s`. Nenhum *controller* tem esse endereço |
| `POST /api/jogos` | **405** | O endereço existe, mas ainda não há método para o `POST` |
| `GET /api/JOGOS` | 200 e a lista | No endereço, maiúscula e minúscula dão no mesmo. Use sempre minúscula |

**Onde ficam os dados?** Por enquanto, numa lista dentro do *controller*. Ela é criada de novo a cada pedido. Para mostrar, está bom. Para **guardar** o que chega, não serve: é o assunto das Aulas 21 e 24.

<div style="break-before: page"></div>

## 10. Quando aparece um erro

| O que aparece | O que houve | O que fazer |
|---|---|---|
| **404** em toda rota da classe | A classe está sem `public`, ou o `[Route]` está diferente do que você digitou | `public class TimesController`. Compare letra por letra |
| **404** só numa rota | O método está sem `public`, ou há barra dentro do `[HttpGet("...")]` | `public` no método. Tire a barra do começo |
| **405** | O endereço existe, mas para outro método | Confira o atributo: `[HttpGet]` atende `GET` |
| **500** e `AmbiguousMatchException` | Dois métodos com o mesmo `[HttpGet]` | Um deles precisa de um pedaço a mais no endereço |
| O servidor nem liga: `does not have an attribute route` | Falta o `[Route("...")]` na classe | Ponha o endereço, embaixo de `[ApiController]` |
| `CS0050: Acessibilidade inconsistente` | A classe do modelo está sem `public` | `public class Time` |
| `CS0246 ... "Time" não pode ser encontrado` | Falta o `using` da pasta `Modelos` | `using ApiDoCampeonato.Modelos;` |
| `CS0246 ... "HttpGet" não pode ser encontrado` | Falta o `using` dos *controllers* | `using Microsoft.AspNetCore.Mvc;` |
| `CS0161: nem todos os caminhos de código retornam um valor` | Falta o `return` | `return times;` |
| *address already in use* | Outra janela preta já usa a porta | Feche a outra |

**Cuidado com o silêncio.** Um método `public` sem `[HttpGet]` funciona, e responde a **qualquer** método, até ao `DELETE`. Sem erro na tela, ninguém percebe. Escreva sempre o atributo.

<div style="break-before: page"></div>

## 11. A pasta e os papéis do projeto

<img src="img/pastas.png" alt="A pasta ApiDaOficina: Controllers, quem atende os pedidos; Modelos, o que a API guarda; Properties, a porta do servidor; Program.cs, liga o servidor; ApiDaOficina.http, os pedidos guardados; README, ROTAS e QUADRO, os papéis do projeto" width="520">

Três papéis moram **junto** do código, no mesmo repositório:

| O arquivo | Para quem | O que diz |
|---|---|---|
| `README.md` | Quem acabou de chegar | O que é e como executar |
| `ROTAS.md` | Quem vai usar a API | O combinado: entra, faz, sai |
| `QUADRO.md` | A dupla | Quem faz o quê, e o que já está pronto |

Por que no repositório, e não numa conversa? Porque assim eles têm **histórico**. O Git conta quando a rota mudou e quem mudou.

**Mudou o combinado? Mude a tabela antes do código.** Uma tabela que mente é pior do que nenhuma.

## 12. Para ir além: a etiqueta que copia o nome

No exemplo da previsão do tempo, o endereço da classe estava assim: `[Route("[controller]")]`. O colchete de dentro quer dizer "use o nome da classe, sem a palavra Controller". Por isso o endereço era `/weatherforecast`.

É prático, mas tem um preço: quem muda o nome da classe muda o endereço, e a tela para de funcionar. Neste projeto, escrevemos o endereço por extenso. **O combinado não muda sem querer.**

<div style="break-before: page"></div>

## 13. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| Rota | Um método e um endereço que a API atende |
| Tabela de rotas | O combinado entre quem faz e quem usa a API |
| *Controller* | A classe que recebe os pedidos de uma coisa |
| Atributo `[...]` | A etiqueta que o *framework* lê: `[Route]`, `[HttpGet]` |
| `MapControllers` | A linha que procura os *controllers* e liga os endereços |
| Modelo | A classe com os dados de uma coisa: `Time`, `Equipamento` |
| *Kanban* | O quadro com A fazer, Fazendo e Feito |
| "Pronto quando..." | O que dá para ver quando a tarefa acabou |
| Replanejar | Mudar o plano às claras, quando algo atrasa |

## 14. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Por que a tabela de rotas vem antes do código?
2. Uma pessoa quer só os jogos de futebol. Escreva a rota.
3. Ela pediu os de xadrez, e não há nenhum. Que código volta? E que corpo?
4. Ela pediu o jogo 99, que não existe. Que código volta?
5. O que está errado em "Pronto quando a rota estiver boa"?
6. Que caixa do Visual Studio traz os *controllers* para o projeto?
7. Você criou uma classe nova em `Controllers`. Precisa mexer no `Program.cs`?
8. A classe tem `[Route("api/partidas")]`, e o método, `[HttpGet("hoje")]`. Qual é o endereço?
9. O endereço está certo, e mesmo assim volta 404. Diga duas coisas para conferir.
10. Voltou 405. O endereço existe?
11. A API vai ter jogadores, times e partidas. Quantos *controllers*?
12. Para que serve o `ROTAS.md` dentro do repositório?
