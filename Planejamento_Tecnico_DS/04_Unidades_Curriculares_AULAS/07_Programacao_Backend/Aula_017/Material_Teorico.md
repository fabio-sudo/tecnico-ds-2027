# Aula 17 — Material teórico: o seu primeiro servidor

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> O jogo de corrida deste material é **fictício**. O código foi compilado e executado com o .NET SDK 10.0.100 em 27/12/2026. As telas são reais.

> **Duas frases resumem a aula:** *o framework cuida do pedido; você cuida da resposta.* E: *cria, roda, instala.*

## 1. O ginásio já existe

Imagine montar um campeonato de futsal do zero. Construir o ginásio, pintar a quadra, comprar o placar, contratar o juiz, escrever as regras. Só depois, jogar.

Ninguém faz isso. O ginásio já existe. O time leva os jogadores, escolhe a tática e joga.

Um servidor web também tem uma parte igual para todo mundo: ficar esperando pedidos, ler o método e o endereço, responder 404, escrever as etiquetas. Quem já fez isso bem feito, e deixou pronto, foi o ***framework***.

| No ginásio | No servidor |
|---|---|
| Quadra, placar, juiz e regras | O *framework*: espera, lê, encontra a linha e embala a resposta |
| Jogadores e tática | Você: escolhe os endereços e o que cada um responde |

> **Framework** é uma base pronta para construir programas. Ele faz a parte que se repete, e você escreve a parte que é **sua**.

O *framework* deste curso é o **ASP.NET Core**, da plataforma .NET. Ele é gratuito, de código aberto e funciona em Windows, Linux e macOS.

## 2. O que você precisa ter no computador

| Peça | Para que serve | Como conferir |
|---|---|---|
| .NET SDK 10 | Compila e executa. O ASP.NET Core vem junto | `dotnet --version`, no Terminal |
| Visual Studio 2026, com a parte de web | Escrever o código e criar o projeto | O modelo **ASP.NET Core Vazio** aparece na lista |
| Navegador | Fazer os pedidos `GET` | Abre junto com o servidor |
| Insomnia | Fazer os outros pedidos e ler as etiquetas | Abre sem conta, em *Use local Scratch Pad* |
| Git | Guardar as versões | `git --version`, no Terminal |

Essa preparação tem nome: **ambiente de desenvolvimento**. Um técnico confere o ambiente **antes** de começar, e não no meio do trabalho.

<div style="break-before: page"></div>

## 3. Criar o projeto

**1.** No Visual Studio, **Criar um projeto**. Pesquise `ASP.NET Core Vazio` (1), escolha o modelo (2) e clique em **Próximo** (3).

<img src="img/vs_criar_modelo.png" alt="A janela Criar um novo projeto do Visual Studio, com três marcas: 1, a caixa de pesquisa; 2, o modelo ASP.NET Core Vazio; 3, o botão Próximo" width="520">

"Vazio" não quer dizer que falta alguma coisa. Quer dizer que ele traz só o mínimo, e você põe o resto. Existem modelos com páginas e telas prontas; para aprender, o vazio é melhor: **dá para entender todas as linhas**.

**2.** Dê o nome (1), escolha a pasta (2) e marque a caixa "mesmo diretório" (3).

<img src="img/vs_criar_nome.png" alt="A janela Configurar seu novo projeto, com três marcas: 1, Nome do projeto; 2, o botão de escolher o Local; 3, a caixa Colocar a solução e o projeto no mesmo diretório" width="400">

<div style="break-before: page"></div>

**3.** Escolha o .NET 10 (1) e **desmarque** o HTTPS (2).

<img src="img/vs_criar_sem_https.png" alt="A janela Informações adicionais, com duas marcas: 1, Estrutura .NET 10.0; 2, a caixa Configurar para HTTPS, desmarcada" width="400">

> **Por que sem HTTPS?** O HTTPS embaralha a conversa, para ninguém ler no caminho. Num site publicado, ele é indispensável. Aqui, o cliente e o servidor estão no **mesmo computador**, e o HTTPS pediria um certificado que atrapalha o começo.

**Pelo Terminal** é uma linha só, com o mesmo resultado:

```text
dotnet new web --no-https -o MeuJogoDeCorrida
```

## 4. O que nasceu na pasta

| Arquivo | O que é | Você mexe? |
|---|---|---|
| `Program.cs` | O programa. São as quatro linhas da próxima seção | **Sim** |
| `.csproj` | A ficha do projeto, em XML: a versão do .NET e os pacotes | Quase nunca, à mão |
| `Properties/launchSettings.json` | Como ligar no seu computador. **A porta está aqui** | Só para trocar a porta |
| `appsettings.json` | Configurações do servidor | Ainda não |
| `bin` e `obj` | O que o compilador produz | Nunca. Nem vão para o Git |

<div style="break-before: page"></div>

## 5. As quatro linhas

<img src="img/quatro_linhas.png" alt="As quatro linhas do servidor. 1, WebApplication.CreateBuilder: prepara, separa as ferramentas. 2, builder.Build: monta, o servidor fica pronto. 3, app.MapGet: combina este endereço com esta resposta. 4, app.Run: liga e fica esperando pedidos" width="600">

A linha 3, peça por peça:

| A peça | O que diz |
|---|---|
| `app` | O servidor que você montou |
| `.MapGet` | "Quando chegar um `GET`..." |
| `"/"` | "...neste endereço..." |
| `() =>` | "...faça isto." É uma expressão lambda, como na Aula 10. Os parênteses estão vazios porque esta resposta não precisa de nenhum dado |
| `"Hello World!"` | O que volta no corpo |

- **Por que `var`?** O nome do tipo é comprido, e o lado direito já diz o que é.
- **O que é `args`?** São textos que alguém pode passar ao ligar o programa. Aqui, fica como está.
- **`builder` e `app` são só nomes.** Nas APIs prontas das Aulas 13 a 16, eles se chamavam `preparo` e `servidor`.

**A ordem importa.** Os endereços vão **entre** o `Build` e o `Run`. O `app.Run()` liga e **fica esperando**: o que estiver embaixo dele só roda quando o servidor desliga.

## 6. Ligar, ver e desligar

**Ctrl + F5** abre duas janelas: o navegador e a janela preta.

<img src="img/janela_do_servidor.png" alt="A janela do servidor, com uma marca na linha Now listening on: http://localhost:5080" width="520">

- *Now listening on* quer dizer "estou ouvindo em". O número no fim é a **porta** (1). Ela é sorteada na criação do projeto.
- *Press Ctrl+C to shut down*: Ctrl + C ali, ou fechar a janela, **desliga** o servidor. O site sai do ar.
- **Mudou o código?** O servidor ligado continua com o programa antigo. Desligue, salve e ligue de novo.

## 7. Do pedido à resposta

<img src="img/do_pedido_a_resposta.png" alt="O cliente manda GET /placar. Dentro do framework: 1, recebe e lê o pedido; 2, acha a linha do GET /placar; 3, o seu código devolve Azul 3 x 1 Verde; 4, embala com 200, a etiqueta e o corpo. O framework cuida do pedido, você cuida da resposta" width="580">

O passo 3 é seu. Os outros, você ganha:

| Se você devolver... | O *framework* manda | A etiqueta `Content-Type` |
|---|---|---|
| Um texto | O texto, como está | `text/plain; charset=utf-8` |
| Uma lista ou um objeto | O mesmo dado, em **JSON** | `application/json; charset=utf-8` |

E quando o pedido não combina com nenhuma linha:

- o endereço não existe: **404**;
- o endereço existe, mas o método é outro: **405**.

**Uma mudança de letra.** No C\#, a propriedade se chama `Nome`. No JSON, ela sai como `nome`. É o costume do JSON, e o *framework* já segue.

<div style="break-before: page"></div>

## 8. Um exemplo inteiro

O site de um jogo de corrida:

```csharp
using Humanizer;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

List<string> pistas = new List<string> { "Praia", "Cidade", "Montanha" };
DateTime ultimaCorrida = DateTime.Today.AddDays(-1);

app.MapGet("/", () => "Este é o site do meu jogo de corrida.");
app.MapGet("/recorde", () => "Meu recorde é 1 minuto e 52 segundos.");
app.MapGet("/pistas", () => pistas);
app.MapGet("/ultima-corrida", () => $"Última corrida: {ultimaCorrida.Humanize()}.");

app.Run();
```

<img src="img/nav_pistas.png" alt="O navegador em localhost:5080/pistas, com a lista em JSON: Praia, Cidade, Montanha" width="440">

<img src="img/nav_ultima_corrida.png" alt="O navegador em localhost:5080/ultima-corrida, com o texto Última corrida: ontem" width="440">

`DateTime` é o tipo do C# que guarda dia e hora. `Today` é hoje. `AddDays(-1)` volta um dia. O `Humanize()` não é do C#: ele veio num pacote.

<div style="break-before: page"></div>

## 9. Um pacote: a peça de fora

Um **pacote** é código que outra pessoa escreveu, testou e deixou pronto. O **NuGet** é o serviço que guarda e entrega os pacotes do .NET.

**Antes de instalar, quatro perguntas:** o que ele faz, e eu preciso disso? Quem fez? Qual é a versão? Qual é a licença? As respostas ficam na página do pacote, em `www.nuget.org`.

No Terminal, **na pasta que tem o `.csproj`**:

| O que fazer | O comando |
|---|---|
| Instalar | `dotnet add package Humanizer.Core.pt-BR --version 3.0.10` |
| Ver todos os pacotes do projeto | `dotnet list package --include-transitive` |
| Tirar | `dotnet remove package Humanizer.Core.pt-BR` |

O projeto **anota** o que você instalou. Está no `.csproj`:

<img src="img/vs_pacote_no_csproj.png" alt="O arquivo .csproj no Visual Studio, com a linha PackageReference, o nome Humanizer.Core.pt-BR e a versão 3.0.10" width="480">

Por isso ninguém manda os pacotes junto com o projeto. Quem recebe abre, e o .NET lê essa linha e baixa a **mesma versão**. Ela é a lista de compras do projeto.

#### Um traz o outro

<img src="img/um_pacote_vieram_dois.png" alt="O seu projeto pede Humanizer.Core.pt-BR, que precisa de Humanizer.Core. Você escreveu um nome, e o NuGet trouxe dois. O pacote de que outro precisa se chama dependência" width="560">

O pacote em português precisa do pacote principal. Este é uma **dependência** dele. O NuGet resolve isso sozinho. É cômodo, e é um motivo para escolher bem: ao instalar um pacote, você confia em **todos** os que vêm com ele.

## 10. Biblioteca ou framework?

<img src="img/quem_chama_quem.png" alt="Biblioteca, a bola: o seu código chama a biblioteca. Framework, o campeonato: o framework chama o seu código" width="540">

Hoje você usou os dois no mesmo arquivo:

- `ultimaCorrida.Humanize()`: **você chama**, na hora que quer. O Humanizer é uma **biblioteca**.
- `() => pistas`: você **não** chama. Você deixa combinado, e o ASP.NET Core chama quando chega um pedido. Ele é um **framework**.

## 11. Quando aparece um erro

| O que aparece | O que houve | O que fazer |
|---|---|---|
| `CS1002: ; esperado` | Falta o ponto e vírgula no fim da linha | Olhe o número da linha na mensagem |
| `CS1503 ... não é possível converter de "string"...` | Falta o `() =>` antes da resposta | `app.MapGet("/placar", () => "...");` |
| `CS0246 ... "Humanizer" não pode ser encontrado` | Tem o `using`, falta o pacote | Instale **neste** projeto |
| `CS1061 ... não contém uma definição para "Humanize"` | Tem o pacote, falta o `using` | `using Humanizer;` na primeira linha |
| **404** num endereço que você escreveu | O endereço está diferente, a linha está depois do `app.Run()` ou o servidor é o antigo | Compare letra por letra. Ligue de novo |
| *address already in use* | Outra janela preta já usa a porta | Feche a outra |
| "O arquivo é bloqueado por..." | Tentou compilar com o servidor ligado | Feche a janela preta |
| O navegador não conecta | O servidor está desligado | Ctrl + F5 |

## 12. Para ir além: páginas e imagens

Texto e dados você já entrega. Para entregar **arquivos** (uma página, um estilo, uma imagem), ponha tudo numa pasta chamada `wwwroot`, dentro do projeto, e escreva **uma** linha antes do `app.Run()`:

```csharp
app.MapStaticAssets();
```

Cada arquivo ganha um endereço com o nome dele, e a etiqueta certa.

## 13. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| ASP.NET Core | O *framework* do .NET para fazer sites e APIs |
| Ambiente de desenvolvimento | Tudo o que o computador precisa ter para você programar |
| Modelo de projeto | O ponto de partida que o Visual Studio oferece |
| `MapGet` | "Quando chegar um GET neste endereço, faça isto" |
| Porta | O número que diz qual programa, naquele computador, atende o pedido |
| Pacote | Código pronto, feito por outra pessoa, que o projeto usa |
| NuGet | O serviço que guarda e entrega os pacotes do .NET |
| Dependência | O pacote de que o seu projeto, ou outro pacote, precisa |
| Licença | O que o autor deixa você fazer com o código dele |

## 14. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. O que o *framework* faz que você não precisa escrever? Diga três coisas.
2. Das quatro linhas, qual muda de um site para outro?
3. O que acontece com uma linha escrita depois do `app.Run()`?
4. Escreva a linha que faz `/campeao` responder "Time Azul".
5. Ache o erro: `app.MapGet("/campeao", "Time Azul");`
6. Você devolveu uma lista e voltou JSON. Quem transformou?
7. Alguém pediu `/campeão`, com til, e o endereço que você escreveu não tem. Que código volta?
8. Que quatro perguntas você faz antes de instalar um pacote?
9. Seu colega recebeu o projeto sem os pacotes. Como o computador dele sabe o que baixar?
10. O que é uma dependência?
11. `Humanize()` e `() => pistas`: em qual dos dois **você** chama?
12. Mudou a frase no código, e o navegador mostra a antiga. O que faltou?
