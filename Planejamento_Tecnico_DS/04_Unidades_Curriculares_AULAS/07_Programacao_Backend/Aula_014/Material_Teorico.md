# Aula 14 — Material teórico: ver, criar, trocar e apagar

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. A API deste material foi compilada e executada com o .NET SDK 10.0.100 em 27/12/2026. As telas são as reais: Postman 12.42.3, sem conta, Visual Studio 2026 e Microsoft Edge. O Postman só existe em inglês.

## 1. Ver não basta

Na Aula 13, todo pedido foi igual: `GET`, "quero ver". Dá para ler o placar, as ordens, a página.

Mas um campeonato muda todo dia. Chega jogador novo, alguém marca gol, alguém troca de time, alguém sai. Quem guarda tudo é o servidor, e **só ele mexe nos dados**. Então o cliente precisa saber pedir quatro coisas:

- **ver** o que existe;
- **criar** o que não existe;
- **trocar** o que mudou;
- **apagar** o que saiu.

No sistema da oficina é a mesma coisa: ver as ordens, abrir uma ordem, trocar o técnico, cancelar.

## 2. A secretaria e a API

Pense na secretaria de um campeonato. Ela tem um arquivo com uma ficha por jogador. Quem chega no balcão não abre o arquivo: entrega um papel com o pedido.

| No balcão | Na web | Quem faz |
|---|---|---|
| O que fazer: ver, criar, trocar, apagar | O **método** | Quem pede |
| Com quem: o arquivo inteiro, ou a ficha 2 | O **endereço** | Quem pede |
| Os dados que vão junto | O **corpo** | Quem pede |
| Procurar, conferir e mexer nas fichas | O **processamento** | O servidor |
| "Aqui está", "não temos essa ficha" | A **resposta**: código e corpo | O servidor |

> **O método diz o que fazer. O endereço diz com quem. O corpo leva os dados.**

Uma **API** é essa secretaria em forma de programa: um conjunto de endereços que outros programas usam para pedir. Ela não tem botões nem cores. Quem tem é o aplicativo, a página ou o jogo que conversa com ela.

## 3. Os seis métodos

<img src="img/seis_metodos.png" alt="Tabela dos seis métodos. GET, ver, não leva corpo, voltou 200. POST, criar, leva a ficha nova, voltou 201. PATCH, trocar um pedaço, leva só o que muda, voltou 200. PUT, trocar tudo, leva a ficha inteira, voltou 200. DELETE, apagar, não leva corpo, voltou 204. OPTIONS, perguntar o que pode, não leva corpo, voltou 204" width="600">

Repare na coluna "com quem":

- para **criar**, o pedido vai para a **lista**: `/api/jogadores`. A ficha ainda não tem número, e quem dá o número é o servidor;
- para **trocar** e **apagar**, o pedido vai para **uma ficha**: `/api/jogadores/5`. Sem o número, a secretaria não sabe em qual mexer.

> Os seis nomes são regras do HTTP, iguais no mundo todo. **O que** cada endereço aceita, e **qual** código devolve, quem programou a API decide, dentro dessas regras. Outra API pode responder a um `DELETE` com 200, por exemplo.

## 4. Postman: um cliente sem enfeite

Digite um endereço no navegador: ele faz um `GET`. Sempre. Não há onde escolher `POST` nem onde escrever um corpo.

<img src="img/tres_clientes.png" alt="Três clientes e uma API. O navegador: digitar um endereço só faz GET. O Postman: faz qualquer pedido, com botões. O arquivo Pedidos.http: faz e guarda, num arquivo de texto. Os três apontam para a API do campeonato, em localhost:5080. O servidor não sabe quem pediu: ele só lê o pedido" width="600">

O **Postman** é um cliente feito para quem programa. Ele mostra o pedido inteiro e a resposta inteira.

<img src="Atividades/img/tela_02_primeiro_pedido.png" alt="A janela do Postman com cinco marcas: 1, o método; 2, o endereço; 3, o botão Send; 4, o código da resposta; 5, o corpo da resposta" width="600">

| Marca | Em inglês | O que é |
|---|---|---|
| 1 | GET (a lista de métodos) | O que fazer |
| 2 | O endereço | Com quem |
| 3 | *Send* | Enviar |
| 4 | *Status*: 200 OK | O código da resposta |
| 5 | *Body* (o de baixo) | O corpo da resposta |

- **Não precisa de conta.** Na abertura: *Continue without an account* e, depois, *Open Lightweight API Client*. Sem conta, ele envia qualquer pedido e guarda o histórico neste computador. Só não guarda coleções.
- **O `http://` é opcional.** Escreveu `localhost:5080/api/jogadores`? Ele completa.
- **Aparecem dois *Body*.** O de cima é o que **vai** no pedido. O de baixo é o que **voltou**.

## 5. Onde vai o dado

O mesmo pedido pode levar dados em três lugares.

<img src="img/onde_vai_o_dado.png" alt="No caminho, diz com quem: GET /api/jogadores/2, a ficha 2 e só ela. Na query, filtra: GET /api/jogadores?time=Azul, as fichas do time Azul, depois da interrogação. No corpo, carrega: POST /api/jogadores mais a ficha em JSON, que não aparece no endereço. Query filtra, corpo carrega" width="600">

**No caminho.** O número faz parte do endereço: `/api/jogadores/2`. Diz de **qual** ficha se fala.

**Na query** (*query parameters*, parâmetros de consulta). Vem depois de uma interrogação, em pares `nome=valor`. Um segundo par entra com `&`:

| O que eu quero | O endereço |
|---|---|
| Todos | `/api/jogadores` |
| Só o time Azul | `/api/jogadores?time=Azul` |
| Os Alas do time Verde | `/api/jogadores?posicao=Ala&time=Verde` |

No Postman, a aba **Params** escreve isso por você. É o mesmo que acontece quando você filtra tênis por tamanho numa loja: olhe o endereço da página.

**No corpo** (*body parameters*). Vai dentro do pedido, em JSON, e não aparece no endereço. No Postman: **Body**, **raw** e, na lista ao lado, **JSON**.

```json
{
  "nome": "Nina",
  "time": "Roxo",
  "posicao": "Ala",
  "gols": 0
}
```

> **Query filtra. Corpo carrega.** Uma ficha inteira na query ficaria comprida, e o endereço de um pedido fica anotado em muitos lugares, como no histórico do navegador. Dado pessoal e senha **nunca** vão na query.

#### Filtro sem ninguém não é erro

`/api/jogadores/99` devolve **404**: você pediu **uma** ficha, e ela não existe.

`/api/jogadores?time=Amarelo` devolve **200**, com uma lista vazia, `[]`. Você pediu "os jogadores do Amarelo", e a resposta certa é "nenhum".

## 6. Trocar um pedaço ou trocar tudo

É a diferença que mais confunde, e a que mais estraga dados.

<img src="img/pedaco_ou_tudo.png" alt="A ficha 5 é da Iara, Roxo, Ala, 4 gols. À esquerda, PATCH com gols 5: mudam só os gols, e o resto ficou como estava. À direita, PUT com nome Iara e gols 5: time e posição ficaram vazios. O que não veio ficou vazio" width="600">

- **`PATCH`** quer dizer remendo: troca **só o que veio** no corpo.
- **`PUT`** quer dizer pôr: põe **esta ficha no lugar** da antiga. O que não veio se perde.

O servidor não errou ao apagar o time da Iara. Ele fez o que o `PUT` pede. Quem mandou a ficha pela metade foi o cliente.

| Situação | Método | Por quê |
|---|---|---|
| Marcou um gol | `PATCH` | Muda um campo |
| Mudou de time | `PATCH` | Muda um campo |
| A ficha estava toda errada | `PUT` | Troca tudo, e você tem todos os dados |

> Na hora do `PUT`, faça antes um `GET` da ficha, copie o corpo que voltou, mude o que precisa e mande **tudo** de volta.

## 7. Apagar, e perguntar o que pode

**`DELETE`** apaga a ficha do endereço. A resposta é **204**: "deu certo, e não tenho nada para mostrar". O corpo vem vazio, e isso é o esperado.

Mande de novo, e vem **404**: a ficha já não existe.

```json
{
  "erro": "Não temos a ficha 6."
}
```

> **Apagar não pergunta "tem certeza?".** Quem faz essa pergunta é a tela do aplicativo. O servidor obedece ao pedido. Por isso os sistemas de verdade conferem **quem** está pedindo, assunto de segurança que volta mais para a frente.

**`OPTIONS`** não mexe em nada: pergunta o que aquele endereço aceita. A resposta vem num cabeçalho chamado **Allow**, na aba *Headers*:

| Endereço | Allow |
|---|---|
| `/api/jogadores` | GET, POST, OPTIONS |
| `/api/jogadores/1` | GET, PUT, PATCH, DELETE, OPTIONS |

A lista não aceita `DELETE`. Foi uma escolha de quem programou: um pedido só apagaria o campeonato inteiro.

## 8. Deu errado? Leia o corpo

Um erro também é uma resposta. A nossa API explica o motivo, em português:

```json
{
  "erro": "O JSON do corpo tem um erro perto da linha 3. Confira chaves, aspas e vírgulas."
}
```

| Código | Quer dizer | O que costuma ser |
|---|---|---|
| **404** | Não temos isso | Número errado, ou um `s` a menos no endereço |
| **400** | Não entendi o seu pedido | Vírgula, aspas, chave a mais, falta o nome |
| **405** | Este endereço não aceita esse método | `POST` numa ficha, `DELETE` na lista |
| **415** | O corpo não veio num formato que eu leio | Em *raw*, ficou *Text* no lugar de *JSON* |

Os códigos que começam com **4** têm algo em comum. Descubra o quê antes da Aula 15.

**O filtro foi ignorado?** `?tme=Azul` devolve os seis jogadores, com 200. A API não conhece `tme` e não reclama. Confira a escrita do nome.

## 9. Entrada, processamento e saída

Você já usou essas três palavras em Lógica. Aqui elas descrevem **um pedido**:

<img src="img/entrada_processamento_saida.png" alt="A ficha 2 marcou mais um gol. Entrada, o que o pedido leva: método PATCH, endereço /api/jogadores/2 e corpo com gols 6. Processamento, o que o servidor faz: acha a ficha 2, confere que 6 é um número e troca só os gols. Saída, o que volta: código 200 e a ficha 2, já com 6 gols" width="600">

| | Em Lógica | Numa API |
|---|---|---|
| **Entrada** | O que a pessoa digita | Método, endereço e corpo |
| **Processamento** | As contas e os `if` | Procurar, conferir e mexer nos dados |
| **Saída** | O `Console.WriteLine` | Código e corpo |

**Definir** isso no papel vem **antes** de programar. Quem escreve a tabela de entrada, processamento e saída descobre as perguntas a tempo: "e se a ficha não existir?", "e se os gols vierem negativos?".

## 10. Guardar os pedidos num arquivo

O Postman é ótimo para experimentar. Mas quem entra na equipe amanhã não vê o que você fez. Um arquivo **`.http`** guarda os pedidos como texto, junto do projeto, e vai para o Git.

<img src="Atividades/img/tela_06_arquivo_http.png" alt="O arquivo Pedidos.http no Visual Studio, com quatro marcas: 1, a linha arroba api; 2, o link Enviar solicitação; 3, o método e o endereço; 4, o corpo em JSON" width="560">

```http
@api = http://localhost:5080/api/jogadores

### Quem joga no Verde?
GET {{api}}?time=Verde

### Chegou gente nova
POST {{api}}
Content-Type: application/json

{
  "nome": "Nina",
  "time": "Roxo",
  "posicao": "Ala",
  "gols": 0
}
```

- `###` separa um pedido do outro. O que vem na mesma linha é o título.
- `@api = ...` guarda um valor. `{{api}}` usa.
- `Content-Type: application/json` avisa que o corpo é JSON. No Postman, quem escreve isso é a escolha **JSON**.
- Entre essa linha e o corpo vai **uma linha em branco**. Sem ela, o corpo não é reconhecido.
- No Visual Studio, clique em **Enviar solicitação**, em cima do pedido. A API precisa estar ligada.

Isso é um começo de **documentação de API**: quem lê o arquivo sabe o que dá para pedir, e como.

## 11. E se eu mandar duas vezes?

O Wi-Fi caiu no meio do clique. O pedido chegou? Na dúvida, muita gente manda de novo.

<img src="img/duas_vezes.png" alt="O que acontece ao repetir. POST, criar a Nina: criou a ficha 7 e a ficha 8, duas Ninas. PATCH, gols 6 na ficha 2: ficou com 6 e continua com 6. PUT, a ficha 3 inteira: ficou certa e continua certa. DELETE, a ficha 4: apagou, 204, e depois não temos, 404; só uma foi apagada" width="600">

Repetir o **`POST`** cria outra ficha. É por isso que uma loja desliga o botão "Comprar" depois do primeiro toque.

> **Para saber mais.** Quando repetir dá no mesmo que mandar uma vez, os livros dizem que o método é **idempotente**. `GET`, `PUT`, `DELETE` e `OPTIONS` são. `POST`, não. O `PATCH` **depende** do que ele pede: "ponha 6 gols" pode repetir; "some 1 gol" não pode.

## 12. Antes da pesquisa: o que é um framework

A pesquisa em casa (BE-NP2a) compara frameworks. Vale combinar o que é isso.

**Definição.** Um **framework** é uma base pronta para construir programas. Um framework back-end já sabe receber pedidos, descobrir qual parte do seu código atende cada endereço, ler o corpo, devolver JSON e conversar com o banco de dados. Você escreve só o que é **do seu sistema**.

**Framework não é biblioteca.** A `System.Text.Json` é uma biblioteca: **você chama** quando quer. Com o framework é ao contrário: chega um pedido, e **ele chama o seu código**. É como a diferença entre comprar uma bola e entrar num campeonato. A bola você usa quando quiser. O campeonato já tem tabela, juiz e horário: você joga dentro das regras dele.

**Tipos.** Duas perguntas ajudam a separar:

| Pergunta | De um lado | Do outro |
|---|---|---|
| Quanto já vem pronto? | **Completo**: traz quase tudo (banco, segurança, páginas) | **Enxuto**: traz o mínimo, e você escolhe o resto |
| Quanto ele decide por você? | **Com opinião**: há um jeito recomendado de fazer | **Sem opinião**: cada equipe organiza como quiser |

Nenhum lado é o certo. Completo ajuda a começar; enxuto dá mais liberdade. O que decide é **para quem** é o sistema.

Os cinco da nossa pesquisa são de back-end:

| Framework | Linguagem |
|---|---|
| ASP.NET Core | C\# |
| Django | Python |
| Laravel | PHP |
| Spring Boot | Java |
| Rails (Ruby on Rails) | Ruby |

## 13. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| API | Endereços que um programa oferece para outros programas usarem |
| Método HTTP | O que fazer: `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `OPTIONS` |
| Corpo (*body*) | Os dados que vão dentro do pedido, ou que voltam na resposta |
| *Query parameters* | Os pares `nome=valor` depois da interrogação. Filtram |
| *Body parameters* | Os dados que vão no corpo. Carregam |
| Postman | Um cliente para escrever qualquer pedido e ler a resposta inteira |
| Arquivo `.http` | Pedidos guardados como texto, junto do projeto |
| Allow | O cabeçalho que diz quais métodos o endereço aceita |
| Framework | Uma base pronta que chama o seu código |

## 14. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Escreva os seis métodos e, ao lado, o que cada um pede.
2. Por que o `POST` vai para `/api/jogadores`, e não para `/api/jogadores/7`?
3. Numa API de jogos, alguém quer ver só os de corrida. O dado vai no caminho, na query ou no corpo? Escreva o endereço.
4. O Caio trocou de time. `PATCH` ou `PUT`? O que vai no corpo?
5. Uma pessoa mandou `PUT` só com o nome e os gols, e o time sumiu. De quem foi o erro?
6. Voltou 204, e o corpo está vazio. Deu errado?
7. `/api/jogadores/99` deu 404, e `?time=Amarelo` deu 200 com `[]`. Explique a diferença.
8. O Postman respondeu 415. O que você confere primeiro?
9. Escreva a entrada, o processamento e a saída de "a ficha 4 saiu do campeonato".
10. Você clicou em "Enviar pedido" num aplicativo de lanches, a tela travou, e você clicou de novo. Que método provavelmente foi usado? Que problema pode ter acontecido?
11. Qual é a diferença entre uma biblioteca e um framework?
