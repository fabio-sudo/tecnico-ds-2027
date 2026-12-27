# Aula 15 — Material teórico: de quem é a vez?

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Pessoas, times e dados **fictícios**, criados para fins didáticos. O portal deste material foi compilado e executado com o .NET SDK 10.0.100 em 27/12/2026. As telas são as reais: Insomnia 13.5.0, sem conta, e Microsoft Edge. O Insomnia só existe em inglês.

> **Você não precisa decorar nada desta aula.** Quem programa consulta. Leia uma vez para entender e monte o seu quadro de consulta.

## 1. A resposta diz de quem é a vez

Você pediu um lanche. O balcão pode responder:

- "Já estou fazendo." Espere.
- "Aqui está." Pronto, ninguém precisa fazer nada.
- "Mudamos: agora é na rua de trás." **Você** vai até lá.
- "Faltou dizer o sabor do suco." **Você** refaz o pedido.
- "A chapa quebrou." **A lanchonete** conserta. Pedir de novo, do mesmo jeito, não resolve.

Um servidor responde com as mesmas cinco ideias. Só que, em vez de uma frase, ele começa com um número de três algarismos: o **código de status**.

> **O primeiro número do código diz de quem é a vez.**

## 2. As cinco famílias

<img src="img/cinco_familias.png" alt="As cinco famílias de código. 1: continua, a vez não é de ninguém ainda, exemplo 101. 2: deu certo, ninguém precisa agir, exemplos 200, 201 e 204. 3: está em outro lugar, quem pediu vai até lá, exemplo 301. 4: o pedido tem um problema, quem pediu muda o pedido, exemplos 400, 401 e 404. 5: o servidor tem um problema, quem cuida do servidor resolve, exemplos 500 e 503" width="600">

Os livros escrevem **1XX, 2XX, 3XX, 4XX e 5XX**: o XX quer dizer "qualquer número". Em português, os nomes são: informação, sucesso, redirecionamento, erro do cliente e erro do servidor.

**E se aparecer um código que eu nunca vi?** A regra do HTTP já pensou nisso: um programa que não conhece o código 471 deve tratá-lo como um **400**. O primeiro número basta para saber o que fazer. O resto é detalhe, e detalhe se consulta.

## 3. Os que dão certo: 1, 2 e 3

#### 1XX: a conversa continua

É raro ver um. O **101** aparece quando o navegador e o servidor combinam de **deixar a conversa aberta**. É assim que chega o lance do jogo, a mensagem do bate-papo e a posição do outro jogador sem ninguém apertar F5.

#### 2XX: deu certo

| Código | O servidor diz | Quando |
|---|---|---|
| **200** | Aqui está | O mais comum |
| **201** | Pronto, criei | Depois de um `POST` que criou algo. A etiqueta `Location` traz o endereço do que nasceu |
| **204** | Pronto, e não tenho nada para mostrar | Depois de um `DELETE`. O corpo vem vazio, e isso é o esperado |
| **206** | Aqui está só um pedaço | Vídeos: o navegador vai buscando aos poucos |

#### 3XX: está em outro lugar

| Código | O servidor diz | O navegador faz |
|---|---|---|
| **301** | Mudou para sempre | Vai sozinho ao endereço novo |
| **302** | Hoje está ali | Vai sozinho, mas o endereço antigo continua valendo |
| **304** | Não mudou nada | Usa a cópia que já tinha guardado |

O endereço novo vem numa etiqueta chamada `Location`. É por isso que você digita `/ranking` e vai parar em `/artilharia`: o navegador fez **dois** pedidos.

```text
 15 13:42:23  GET /ranking                        301     disse que mudou para /artilharia
 16 13:42:23  GET /artilharia                     200     montou a artilharia
```

## 4. Quando a vez é de quem pediu: 4XX

O servidor está bem. O **pedido** é que não serve do jeito que veio.

<img src="img/erros_do_pedido.png" alt="Seis erros do pedido. 400, não entendi o pedido: corrija o corpo. 401, não sei quem é você: mostre o crachá. 403, sei quem é você e não pode: peça a quem pode. 404, não temos isso: confira o endereço. 405, aqui não se faz isso: troque o método. 415, não leio esse formato: troque a etiqueta" width="600">

> **Mandar o mesmo pedido de novo não adianta.** Alguma coisa nele precisa mudar.

Uma boa API explica **o que** mudar, no corpo da resposta:

```json
{
  "erro": "Falta o nome. Sem nome, não há ficha."
}
```

**"Erro do cliente" não quer dizer "a pessoa errou".** Cliente é o **programa** que pediu. Se um link do site aponta para uma página que não existe, a pessoa recebe 404 sem ter culpa nenhuma. Quem escreveu o link é que precisa consertar.

## 5. Quando a vez é de quem cuida do servidor: 5XX

O pedido estava bom, e o servidor falhou.

| Código | O servidor diz |
|---|---|
| **500** | Deu um erro aqui dentro |
| **503** | Estou lotado ou em manutenção. Tente mais tarde |
| **504** | Perguntei para outro servidor, e ele não respondeu a tempo |

No nosso portal, pedir a média de gols do time Amarelo dá 500. O pedido está certo. Mas o Amarelo não tem jogadores, e o programa tentou **dividir por zero**.

Olhe o que aparece para quem pediu:

```json
{
  "erro": "O servidor teve um problema. Não foi o seu pedido: quem cuida do portal já foi avisado."
}
```

E, na mesma hora, na janela do servidor:

```text
 14 13:42:23  GET /api/media?time=Amarelo         500     ERRO NOSSO: DivideByZeroException em Cadastro.cs, linha 69
```

**São dois recados para duas pessoas.** Quem cuida do servidor precisa do nome do erro e da linha. Quem pediu não precisa. E mostrar é perigoso: esses detalhes ajudam quem quer atacar o sistema. A regra da profissão: **o detalhe fica no servidor; para fora vai só um aviso educado.**

> **Um 500 é sempre um convite para quem programou.** Se um pedido esquisito derruba o programa, faltou um `if`.

## 6. Insomnia: outro cliente

O **Insomnia** faz o mesmo que o Postman. Na indústria você vai encontrar os dois. Quem entende o pedido usa qualquer um.

<img src="Atividades/img/tela_03_pedido_e_resposta.png" alt="O Insomnia com o pedido à esquerda e a resposta à direita. Marcas: 1, o método; 2, o endereço; 3, Send; 4, o código; 5, o corpo da resposta; 6, a aba Headers da resposta" width="620">

| O que eu quero | No Postman | No Insomnia |
|---|---|---|
| Entrar sem conta | *Continue without an account* e *Open Lightweight API Client* | *Continue* e *Use local Scratch Pad* |
| Um pedido novo | O botão **+** | **+ Create** e *HTTP Request* |
| Escrever um corpo em JSON | Body, raw, JSON | Body, **JSON** |
| Ver o corpo que voltou | Body, embaixo | **Preview**, à direita |
| Ver as etiquetas que voltaram | Headers, embaixo | **Headers**, à direita |

- O *Scratch Pad* (bloco de rascunho) guarda os pedidos **só neste computador**, e não na nuvem. Funciona sem internet.
- O Insomnia **segue o 301 sozinho** e mostra só o 200 final. Para ver o 301, abra a aba **Console**, à direita, ou use o F12 do navegador.

## 7. As etiquetas: cabeçalhos HTTP

Um pacote do correio tem duas partes: o que está **dentro** e o que está escrito **na etiqueta**. Quem carrega o pacote lê a etiqueta. Não precisa abrir.

<img src="img/etiquetas.png" alt="Um pedido e uma resposta, cada um com três partes. Pedido: a primeira linha, POST /api/jogadores; as etiquetas Host, User-Agent, Accept e Content-Type; e o corpo em JSON. Resposta: a primeira linha, 201 Created; as etiquetas Content-Type, Location e Server; e o corpo. A etiqueta fala do pacote, ela não é o conteúdo" width="600">

Todo pedido e toda resposta têm:

1. **a primeira linha:** no pedido, o método e o endereço; na resposta, o código;
2. **os cabeçalhos** (*headers*): uma etiqueta por linha, com `Nome: valor`;
3. **o corpo:** os dados, quando existem.

O programa cliente escreve as etiquetas sozinho. Você só mexe quando quer algo diferente.

| Etiqueta | O que ela diz | Exemplo |
|---|---|---|
| `Host` | Com qual servidor eu quero falar | `localhost:5080` |
| `User-Agent` | Que programa está pedindo | `insomnia/13.5.0` |
| `Accept` | Em que formato eu quero receber | `text/csv` |
| `Accept-Language` | Em que idioma eu prefiro | `pt-BR` |
| `Content-Type` | O que está dentro deste pacote | `application/json` |
| `Authorization` | Quem sou eu: o crachá | `Bearer arbitragem-2027` |

O **método** (*Request Method*, no F12 em português "Método de solicitação") aparece junto delas nas ferramentas. Na verdade ele viaja na primeira linha.

> **Mudar a etiqueta muda a resposta.** O endereço `/api/aviso` é um só. Com `Accept-Language: en`, ele responde em inglês:

```json
{
  "idioma": "en",
  "aviso": "The Saturday games start at 9 am."
}
```

É por isso que um site aberto no celular de um amigo pode aparecer em outro idioma: o navegador dele manda outra etiqueta.

## 8. Accept e Content-Type: não confunda

<img src="img/dois_lados.png" alt="Accept é o que eu quero receber: Accept text/csv, me mande como planilha; só vai no pedido. Content-Type é o que está aqui dentro: Content-Type application/json, o corpo deste pacote é JSON; vai em todo pacote que tem corpo, no pedido e na resposta. Accept é um desejo, Content-Type é uma informação" width="600">

Pedir `/api/jogadores` com `Accept: text/csv` traz a mesma lista, agora como planilha:

```text
ficha;nome;time;posicao;gols
1;Bia;Azul;Ala;3
2;Caio;Azul;Pivô;5
```

**Accept é um pedido, não uma ordem.** Se o servidor não souber fazer aquele formato, ele decide: manda outro ou responde com um código 4. O nosso portal manda JSON.

**Content-Type errado estraga um pacote bom.** Uma ficha perfeita, em JSON, com a etiqueta `text/plain`, volta com **415**:

```json
{
  "erro": "O corpo não chegou como JSON. Confira a etiqueta Content-Type: ela deve dizer application/json."
}
```

## 9. Os tipos de mídia

O valor do `Content-Type` é um **tipo de mídia** (*media type*). Tem duas partes:

<img src="img/tipos_de_midia.png" alt="O tipo image/png: antes da barra, a família; depois, o formato. Cinco famílias: text, texto que dá para ler, como text/plain, text/html e text/csv; image, como image/png; video, como video/mp4; application, dado ou arquivo de um programa, como application/json e application/pdf; application/vnd, de um fabricante, como as planilhas do Excel" width="600">

- **`vnd`** vem de *vendor*, fabricante. É um formato que pertence a uma empresa. O da planilha do Excel é tão comprido que ninguém decora: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`.
- A lista oficial, com todos os tipos, é pública e fica no site da **IANA**. Está nas referências.
- Há outras famílias, como `audio` e `font`. Funcionam do mesmo jeito.

#### Quem manda é a etiqueta, e não o nome do arquivo

<img src="img/etiqueta_trocada.png" alt="O mesmo arquivo, escudo.png, com duas etiquetas. Com Content-Type image/png, o navegador desenha o escudo. Com Content-Type text/plain, o navegador tenta ler como texto e aparece uma sopa de símbolos" width="600">

Os dois arquivos do portal são **iguais, byte por byte**. O navegador olha o `Content-Type` e decide:

| O tipo | O navegador |
|---|---|
| `text/…`, `image/…`, `application/pdf` | Mostra |
| `video/…` | Toca |
| Um tipo que ele não sabe abrir, como o `vnd` da planilha | Baixa |

> **Para saber mais.** Alguns navegadores tentam adivinhar o tipo quando a etiqueta falta ou parece errada. O nosso portal manda uma etiqueta a mais, `X-Content-Type-Options: nosniff`, que quer dizer "não adivinhe". Adivinhar já foi usado em ataques.

## 10. O crachá

A súmula do jogo é só da arbitragem. Sem crachá:

```json
{
  "erro": "Não sei quem está pedindo. Falta o crachá, na etiqueta Authorization."
}
```

Com um crachá que existe, mas é da torcida, o código é outro:

```json
{
  "erro": "Sei quem você é: torcida. Mas a súmula é só da arbitragem."
}
```

| Código | A portaria diz | O que fazer |
|---|---|---|
| **401** | Não sei quem é você | Mostrar um crachá que ela conheça |
| **403** | Sei quem é você, e você não pode entrar | Outro crachá igual não resolve: é preciso ter permissão |

*Bearer* quer dizer "quem traz isto". Quem estiver com o crachá entra, mesmo que não seja o dono. Por isso ele é **segredo**, como uma senha: não vai para o endereço, para o chat nem para o Git. O das nossas atividades é de mentira.

## 11. O formulário de um site também faz isso

Quando você se cadastra num site, ninguém abre o Insomnia. Mas o pedido existe:

- o botão **Enviar** faz um `POST`;
- os campos vão no **corpo**;
- o navegador escreve o `Content-Type`. Num formulário simples, o tipo é `application/x-www-form-urlencoded`;
- a resposta costuma ser um **3XX**, que leva você para a página de "cadastro feito".

Abra o F12, na aba Rede, da próxima vez que usar um formulário de teste. Você já sabe ler tudo o que aparece ali.

## 12. Como investigar, em quatro passos

1. **Voltou algum código?** Não: o servidor está desligado ou o endereço dele está errado. Ninguém respondeu.
2. **Qual é o primeiro número?** Ele diz de quem é a vez.
3. **O que diz o corpo?** Uma boa API explica.
4. **O que dizem as etiquetas?** Formato, idioma, crachá.

Na indústria, é a diferença entre dizer "não funcionou" e dizer "**mandei este pedido, com este corpo, e voltou 415**". A segunda frase se resolve em um minuto.

## 13. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| Código de status | O número de três algarismos que resume a resposta |
| Família, ou classe | O primeiro número: diz de quem é a vez |
| Cabeçalho (*header*) | Uma etiqueta do pedido ou da resposta: `Nome: valor` |
| Redirecionamento | "Está em outro endereço, vá até lá" |
| Tipo de mídia (*media type*) | O nome do formato: família, barra, formato |
| `vnd` (*vendor*) | Formato que pertence a um fabricante |
| *Bearer* | "Quem traz isto": o crachá que vai em `Authorization` |
| Insomnia | Um cliente para escrever qualquer pedido, parecido com o Postman |

## 14. Confira o que você aprendeu

Tente com o seu quadro de consulta. Depois, procure a seção.

1. Escreva as cinco famílias e quem precisa agir em cada uma.
2. Apareceu um **429**, que você nunca viu. De quem é a vez?
3. Você apagou uma foto e voltou 204, com o corpo vazio. Deu errado?
4. O jogo mostra 503 na noite do lançamento. Adianta trocar a sua senha? O que fazer?
5. Qual é a diferença entre 401 e 403?
6. Por que o servidor não mostra a linha do erro para quem fez o pedido?
7. O navegador fez dois pedidos, e você digitou um endereço só. O que aconteceu?
8. Você quer a lista em planilha. Qual etiqueta escreve: `Accept` ou `Content-Type`?
9. Voltou 415, e o seu JSON está perfeito. O que você confere?
10. O que quer dizer cada parte de `video/mp4`?
11. Uma foto aparece como uma sopa de símbolos. O arquivo está estragado?
12. Um colega colou o crachá de verdade no grupo da turma, para pedir ajuda. Qual é o problema?
