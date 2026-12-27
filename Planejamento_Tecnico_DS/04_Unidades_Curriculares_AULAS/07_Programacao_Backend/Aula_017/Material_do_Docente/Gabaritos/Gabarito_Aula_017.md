# Gabarito — Aula 17 (BE-A017) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas e as telas abaixo são **reais**. Os projetos foram criados pelo modelo do .NET SDK 10.0.100, compilados e executados em 27/12/2026 (`_fontes/codigo_be_a017.py`). Nos exemplos, a porta é 5080. **Na sala, cada projeto tem a sua.**
>
> Os projetos prontos estão em `Codigo/`, um para cada momento: AT03, AT04, AT05, AT06 (exemplo), AT07 e AT08.

---

## 1. AT01 — As três fichas na mesa

Os dados para conferir estão no **Gabarito da Aula 14, seção 9**, lidos em 27/12/2026. **Abra as páginas de novo antes da aula:** o Django e o Rails devem ter mudado de versão até agosto de 2027. Vale o que a página diz no dia da leitura.

**Lado a lado**, com os cinco. Cada dupla tem três:

| | ASP.NET Core | Django | Laravel | Spring Boot | Rails |
|---|---|---|---|---|---|
| Linguagem | C\# | Python | PHP | Java | Ruby |
| Suporte | .NET 10: até 14/11/2028 | 5.2 LTS: até abril de 2028 | 13: segurança até 17/03/2028 | Pelo menos 13 meses por versão; **a página não mostra datas** | 8.1: segurança até 10/10/2027 |
| Windows | Sim | Tem guia oficial | Tem os passos | **Não informado** nas páginas lidas | O guia recomenda o WSL |
| API em JSON | *Minimal APIs* | `JsonResponse` | Tem uma seção para isso | Confira no dia | Modo `--api` |

**O voto provisório não tem resposta certa.** Tem justificativa boa e justificativa fraca:

| O que aparece | Pergunte |
|---|---|
| "ASP.NET Core, porque é o do curso" | "E para a **Horizonte**, que fato pesa?" (a equipe já programa em C\#; os servidores são Windows) |
| "Django, porque Python é mais fácil" | "Mais fácil para quem? Quem vai manter o sistema?" |
| "O mais popular" | "Que linha do quadro diz isso?" |
| Não quer votar | "Qual você **descartaria**? Por quê?" |

**Não diga qual é o melhor hoje.** A recomendação é o trabalho da Aula 18 (BE-SA3-CR03).

## 2. AT02 — Quem cuida disso?

| Já vem pronto | É com você |
|---|---|
| Ficar esperando os pedidos, sem parar | Escolher os endereços do site |
| Separar o método e o endereço de cada pedido | Decidir quem joga no time |
| Responder 404 quando o endereço não existe | Escrever a frase de boas-vindas |
| Transformar uma lista do C\# em JSON | Dizer que o jogo terminou 3 a 1 |
| Escrever a etiqueta `Content-Type` na resposta | Decidir o que cada endereço devolve |
| Atender duas pessoas ao mesmo tempo | |
| Avisar 405 quando o método está errado | |

São **sete e cinco**. Não diga isso antes. O *framework* cuida do **pedido**. Você cuida da **resposta**.

| O cartão que divide | A pergunta que resolve |
|---|---|
| "Responder 404..." | "A loja de jogos também precisa disso? O 404 dela é diferente?" |
| "Transformar uma lista em JSON" | "Na Aula 11, quem chamou o conversor?" (eu) Hoje, ninguém chama. Prometa a prova para a AT04 |
| "Decidir o que cada endereço devolve" | "O *framework* sabe o placar?" |

## 3. AT03 — O primeiro servidor

**Parte A.** Qualquer número que comece com **10**. Na preparação, foi `10.0.100`.

**Parte C.** Aparece `Hello World!`. A porta é sorteada: aceite qualquer uma.

**Parte D.** Aceite outras palavras:

| Linha | A ideia |
|---|---|
| `WebApplication.CreateBuilder(args)` | **Prepara**: separa as ferramentas do servidor |
| `builder.Build()` | **Monta** o servidor |
| `app.MapGet("/", ...)` | **Combina**: quando pedirem este endereço, responda isto |
| `app.Run()` | **Liga** e fica esperando |

**Parte E.** O `Program.cs`, no fim:

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/", () => "Este é o site do Time Azul.");
app.MapGet("/placar", () => "Azul 3 x 1 Verde");

app.Run();
```

**5.** O navegador diz que não conseguiu conectar. Sem janela preta, não há servidor.

| O que aparece | O que houve | O que fazer |
|---|---|---|
| O modelo "ASP.NET Core Vazio" não está na lista | Falta a parte de web no Visual Studio, ou o filtro está em outra linguagem | "Limpar tudo" nos filtros. Se não aparecer, Terminal: `dotnet new web --no-https -o MeuPrimeiroServidor` |
| O navegador avisa "conexão não é particular", ou o endereço começa com `https` | O HTTPS ficou marcado | Na janela preta, use o endereço que começa com `http:`. Ou crie de novo; são 2 minutos |
| `Program.cs(4,53): error CS1002: ; esperado` | Faltou o `;` | O número entre parênteses é linha e coluna |
| `CS1503 ... não é possível converter de "string" para "Microsoft.AspNetCore.Http.RequestDelegate"` | Faltou o `() =>` | "O combinado é **fazer** isto, e não **ser** isto" |
| `/placar` dá 404 | A linha está **depois** do `app.Run()`; ou o servidor é o antigo | Suba a linha. Feche e ligue de novo |
| Erro 500 e `AmbiguousMatchException` na janela | Dois `MapGet` com o mesmo endereço | O Visual Studio avisa antes: `ASP0022` |
| `address already in use` | Outra janela preta usa a mesma porta | Feche a outra |
| "O arquivo é bloqueado por: MeuPrimeiroServidor" | Compilou com o servidor ligado | Feche a janela preta |
| Apareceu a frase antiga | Não ligou de novo, ou não salvou | Ctrl + S, feche, Ctrl + F5 |

> **No Visual Studio, o segundo Ctrl + F5 pode funcionar com a janela aberta.** No teste de 27/12/2026, ele trocou o servidor antigo pelo novo sozinho. No Terminal, não troca: o arquivo fica bloqueado. **Fechar sempre** serve para os dois.

## 4. AT04 — Os endereços do time

**Parte B.**

```csharp
app.MapGet("/jogadores", () => elenco);
app.MapGet("/artilheiro", () => elenco.OrderByDescending(jogador => jogador.Gols).First());
```

**4.** A previsão mais comum é "vai aparecer `List<Jogador>`" ou "vai dar erro". Guarde as duas para a conferência.

**5.** A lista, em **JSON**:

```json
[{"nome":"Lia","posicao":"Gol","gols":0},{"nome":"Bia","posicao":"Pivô","gols":5},{"nome":"Caio","posicao":"Ala","gols":3}]
```

O `/artilheiro` devolve um objeto só, sem colchetes:

```json
{"nome":"Bia","posicao":"Pivô","gols":5}
```

**Parte C.**

| | O pedido | O que voltou | Quem cuidou |
|---|---|---|---|
| 1 | `GET /xyz` | **404** | *Framework* |
| 2 | `POST /placar` | **405** | *Framework* |
| 3 | `GET /placar` | `text/plain; charset=utf-8` | *Framework* |
| 4 | `GET /jogadores` | `application/json; charset=utf-8` | *Framework* |
| 5 | O nome do primeiro dado | `nome`, com minúscula | *Framework* |
| 6 | Quem está na lista | Os jogadores que a pessoa escreveu | **Eu** |

<img src="../img/tela_03_metodo_errado.png" alt="O Insomnia com o pedido POST localhost:5080/placar e a resposta 405 Method Not Allowed" width="520">

- Para o 404: **nenhuma** linha.
- Numa loja de jogos mudariam a lista, a classe e as linhas do `MapGet`. Ficariam iguais as linhas do `CreateBuilder`, do `Build` e do `Run`.

| O que aparece | O que houve |
|---|---|
| `CS0246 ... "Jogador" não pode ser encontrado` | O `Jogador.cs` foi copiado para outra pasta |
| `/jogadores` mostra a palavra `elenco` | Pôs aspas |
| `/Placar`, com maiúscula, também funciona | Está certo: o ASP.NET Core não separa maiúscula de minúscula no endereço |
| O 404 do Insomnia vem com o corpo vazio | Está certo. Nas APIs das Aulas 15 e 16, alguém **escreveu** a mensagem. Aqui, ninguém escreveu |
| O navegador mostra uma caixa "Estilos de formatação" | É do navegador. Marcada, ela só arruma o JSON na tela |

## 5. AT05 — A peça de fora

**Parte A.** Quem fez: **Humanizer** (projeto da .NET Foundation e de colaboradores). Versão: **3.0.10**. Licença: **MIT** (uso livre, também em produto vendido, com o aviso do autor). Lido em 27/12/2026.

> **Já há uma versão mais nova na página?** Deve haver. Mantenha a 3.0.10 no comando: é a que foi testada, e a sala inteira vê a mesma coisa. É para isso que serve o `--version`.

**Parte B.** A data de três dias atrás e a hora zerada, como `24/12/2026 00:00:00`.

**Parte C.** `Humanizer.Core.pt-BR` e `3.0.10`. Vieram **dois** pacotes. O que não foi pedido é o `Humanizer.Core`. Ele veio porque o pacote em português **precisa** dele: é uma dependência.

<img src="../../img/terminal_lista.png" alt="O Terminal com dotnet list package --include-transitive: um pacote de nível superior, Humanizer.Core.pt-BR, e um transitivo, Humanizer.Core, os dois na versão 3.0.10" width="520">

**Parte D.**

| | Aparece |
|---|---|
| Com `-3` | `Último jogo: 3 dias atrás` |
| Com `-1` | `Último jogo: ontem` |
| Com `-400` | `Último jogo: um ano atrás` |
| `/narrador` | `Azul três, Verde um!` |

```csharp
app.MapGet("/ultimo-jogo", () => $"Último jogo: {ultimoJogo.Humanize()}");
app.MapGet("/narrador", () => $"Azul {3.ToWords()}, Verde {1.ToWords()}!");
```

**Conversem.** O pacote é instalado **no projeto**, e não no computador: outro projeto precisa instalar de novo · O `.csproj` diz o nome e a versão · `Humanize()`: **eu chamei** · `() => "..."`: o ***framework*** chama.

| O que aparece | O que houve | O que fazer |
|---|---|---|
| "Não foi possível localizar um projeto..." | O Terminal está na pasta errada | Abra na pasta que tem o `.csproj` |
| `Não há versões disponíveis do pacote 'Humanizer.Core.ptBR'` | Nome errado | Letra por letra. Boa hora para lembrar: nome parecido pode ser de **outra pessoa** |
| `NU1301: Não é possível carregar o índice de serviço...` | Sem internet, ou a rede bloqueia o NuGet | Plano B, com a pasta `Pacotes` |
| `CS0246 ... "Humanizer"` | Tem o `using`, falta o pacote **neste** projeto | Instale |
| `CS1061 ... não contém uma definição para "Humanize"` | Tem o pacote, falta o `using` | Primeira linha |
| `Último jogo: 3 days ago` | O Windows está em inglês | As duas linhas do Plano B, seção 3 |
| Alguém pôs um número positivo: `5` vira `em 4 dias` | A conta parte da hora de agora, e o dia 5 começa à meia-noite | Curiosidade. Não precisa explicar para todos |

## 6. AT06 — Do zero, sem ajuda

O tema é livre. O exemplo em `Codigo/AT06_exemplo_MeuJogoDeCorrida` é o mesmo do Material Teórico: **quem entregar igual a ele não mostrou autonomia**. Peça para trocar o tema.

| Item | Aceite | Não aceite ainda |
|---|---|---|
| V2 | Criado pelo Visual Studio ou pelo Terminal | Cópia da pasta da AT03 com outro nome |
| V3 | `/` responde, com a janela preta **deste** projeto | A página aberta desde antes, com o servidor desligado. Peça para atualizar |
| V4 | Lista de textos, de números ou de objetos | Um texto que **parece** JSON, entre aspas |
| V5 | O pacote no `.csproj` **e** em uso num endereço | Só instalado, ou só o `using` |
| V6 | Consultou caderno, projeto anterior, material, Guia | Colega, docente ou assistente de IA deu o comando ou o código |

**BE-SA3-CR02 é "sim" com V2, V3, V5 e V6 marcados pelo docente.** V1 e V4 ajudam na conversa e não decidem. Como registrar está em `Avaliacao/Criterios_e_Instrumentos_Aula_017.md`, seção 3.

**Git.** `git status` responde *nothing to commit, working tree clean*. `bin` e `obj` ficam de fora: o `dotnet new gitignore` cuida disso.

| O que aparece no Git | O que fazer |
|---|---|
| `Author identity unknown` | `git config user.name` e `user.email`, só neste projeto, como na Aula 1 |
| Avisos sobre LF e CRLF | Pode seguir |
| `bin` e `obj` no commit | O `gitignore` foi criado depois do `git add`. `git rm -r --cached bin obj` e outro commit |

## 7. AT07 — Uma linha, e ele entrega arquivos

**3.** A página do Time Azul, com o escudo, o placar e a tabela.

<img src="../img/nav_time_html.png" alt="O navegador em localhost:5080/time.html, com o escudo, o título Time Azul, o placar Azul 3 x 1 Verde e a tabela de jogadores" width="380">

**4.** Quatro arquivos. **Nenhum** `MapGet`.

**5.** Seis pedidos: a página, o estilo, o escudo, o JavaScript, `/placar` e `/jogadores`. Os dois últimos vão para endereços da pessoa. Pode aparecer mais um, `favicon.ico`, com 404: é o navegador procurando um ícone para a aba.

**6.** Mudou, sem mexer no HTML. A página pede os dados ao servidor.

**7.** `image/png`. O *framework*.

| O que aparece | O que houve |
|---|---|
| `/time.html` dá 404 | A pasta não se chama `wwwroot`, ou está fora da pasta do projeto, ou faltou ligar de novo |
| A página fica em "Procurando o placar..." | Falta o `/placar` ou o `/jogadores` no projeto |

## 8. AT08 — Apoio

| Item | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Opção certa | 1ª | 2ª | 1ª | 2ª |
| O que aparece | `Este é o site do Time Azul.` | `Azul 3 x 1 Verde` | A lista em JSON | A ficha da Bia, com 5 gols |
| Se escolheu a outra | **404**: o endereço e a resposta estão trocados | **405**: o navegador manda `GET`, e a linha espera `POST` | A palavra `elenco` | A ficha da Lia, com **0** gols: a ordem é do menor para o maior |

`/tecnico`: `app.MapGet("/tecnico", () => "Rui");`, com qualquer nome inventado.

O primeiro espaço é o **endereço**; o segundo, a **resposta** · Sem aspas, é a **lista** · Fecho a **janela preta**.

## 9. Material Teórico, seção 14

1. Três destas: esperar os pedidos, ler o método e o endereço, responder 404 e 405, transformar em JSON, escrever o `Content-Type`, atender várias pessoas.
2. A do `MapGet`.
3. Só roda quando o servidor desliga. Um `MapGet` ali não funciona.
4. `app.MapGet("/campeao", () => "Time Azul");`
5. Falta o `() =>`.
6. O *framework*.
7. **404**: para o servidor, são dois endereços diferentes.
8. O que ele faz, quem fez, qual versão, qual licença.
9. Pelo `.csproj`.
10. Um pacote de que o projeto, ou outro pacote, precisa.
11. No `Humanize()`.
12. Desligar e ligar o servidor de novo.
