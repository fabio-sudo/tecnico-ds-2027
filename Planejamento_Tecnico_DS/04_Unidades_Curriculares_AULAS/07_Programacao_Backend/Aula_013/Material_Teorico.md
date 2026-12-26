# Aula 13 — Material teórico: o caminho de um pedido

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026. As telas do navegador são as reais (Microsoft Edge, em português).

## 1. O programa sai da tela preta

No primeiro semestre, o sistema da oficina morava num computador só. Quem quisesse ver as ordens precisava ir até lá.

O placar de um jogo não é assim. Ele está num lugar, e milhares de pessoas olham ao mesmo tempo, cada uma do seu celular. Ninguém instalou o programa do placar. Todo mundo só **pediu** o placar.

Neste semestre, a oficina vai funcionar desse jeito. Antes de programar, é preciso entender uma coisa: **o que acontece quando alguém pede?**

## 2. A lanchonete e a web

<img src="img/lanchonete.png" alt="Em cima, na lanchonete: cliente, que pede e recebe; garçom, que leva o papel e traz a bandeja; cozinha, que prepara e onde ninguém entra. No meio, a seta do papel do pedido, na web a requisição, e a seta de volta da bandeja, na web a resposta. Embaixo, na web: navegador, rede e servidor" width="600">

| Na lanchonete | Na web | O que faz |
|---|---|---|
| Cliente | **Cliente**: o navegador, um aplicativo, um jogo | Pede e mostra o que recebeu |
| Papel do pedido | **Requisição** (o pedido) | Diz o que o cliente quer |
| Garçom | **Rede** | Leva e traz, sem mudar nada |
| Cozinha | **Servidor** | Recebe o pedido, prepara e responde |
| Lista da cozinha | **Os dados**: um arquivo ou um banco | Só o servidor mexe |
| Bandeja | **Resposta** | Traz o que foi pedido, ou o motivo de não trazer |

Duas regras da lanchonete valem para a web inteira:

- **O cliente não entra na cozinha.** Ele só vê o que vem na bandeja.
- **A cozinha não adivinha.** Sem pedido, ela não faz nada.

**Back-end** é o que fica do lado do servidor. **Front-end** é o que aparece do lado do cliente. É por isso que esta unidade se chama Programação Back-End.

> **Servidor é um programa.** A palavra também serve para o computador onde ele roda. Na aula, o servidor é a janela preta: um programa em C\#, no seu próprio computador.

## 3. O caminho de um pedido

<img src="img/caminho_do_pedido.png" alt="O caminho em seis passos. 1, você digita o endereço. 2, o navegador faz o pedido GET. 3, a rede leva até o servidor. 4, o programa lê os dados e monta. 5, a resposta volta com o código 200 e a página. 6, o navegador desenha a página; se falta estilo ou imagem, ele volta ao passo 2, sozinho" width="600">

1. **Você digita** o endereço e aperta Enter.
2. **O navegador faz o pedido.** Ele escreve algo como "quero `/`". Isso é a requisição.
3. **A rede leva** o pedido até o computador certo, e lá até o programa certo.
4. **O programa trabalha.** Lê os dados e monta a resposta. Aqui está o C\#.
5. **A resposta volta**, com um código e um conteúdo. O código `200` diz "deu certo".
6. **O navegador desenha** a página. Se ela precisa de uma imagem, ele volta ao passo 2 e pede.

Tudo isso leva menos tempo do que um piscar de olhos. Na aula, o servidor fica no mesmo computador, e por isso é ainda mais rápido.

## 4. O endereço, por partes

<img src="img/partes_do_endereco.png" alt="O endereço http://localhost:5080/api/jogos em quatro partes: http, as regras da conversa; localhost, qual computador; 5080, qual programa nele; /api/jogos, o que eu quero" width="600">

- **`http://`** diz as regras da conversa. Nos sites da internet, quase sempre é `https://`: a mesma conversa, só que embaralhada, para ninguém ler no caminho.
- **`localhost`** é um nome especial. Quer dizer **este computador aqui**. Num site da internet, no lugar dele vem o nome do site.
- **`:5080`** é a **porta**. Um computador pode ter vários programas esperando pedidos. A porta diz qual deles. O campeonato atende na 5080; a oficina, na 5090.
- **`/api/jogos`** é **o que eu quero** daquele programa. Uma barra sozinha, `/`, pede a página inicial.

## 5. HTTP: as regras da conversa

**HTTP** é o combinado que diz como se escreve um pedido e como se escreve uma resposta. É um **protocolo**: um conjunto de regras que os dois lados seguem. No futebol também é assim: o apito vale o mesmo em qualquer campo, e times que nunca se viram conseguem jogar.

Por causa dessas regras, um navegador feito por uma empresa conversa com um servidor feito por outra, escrito em qualquer linguagem.

**O pedido** leva, no mínimo:

- um **método**, que diz a ação. O `GET` quer dizer "quero ver";
- **o que** se quer: `/`, `/api/jogos`, `/ordens/108`.

**A resposta** traz, no mínimo:

- um **código**, que diz como foi. `200` é "deu certo". `404` é "não temos isso";
- quase sempre, um **conteúdo**: a página, a imagem, o JSON.

Veja os pedidos chegando na janela do servidor, com o método, o que foi pedido e o código da resposta:

<img src="img/janela_do_servidor.png" alt="A janela preta com o título SERVIDOR DO CAMPEONATO, o endereço localhost:5080 e seis linhas: GET barra, verde.svg, estilo.css, laranja.svg, azul.svg e roxo.svg, todas com resposta 200" width="560">

Existem outros métodos, para criar, trocar e apagar: é o assunto da Aula 14. E outros códigos: Aula 15.

> **Para saber mais.** O HTTP não tem memória: cada pedido chega ao servidor como se fosse o primeiro. Os livros chamam isso de protocolo **sem estado** (*stateless*). Quando um site lembra de você, é porque o pedido levou alguma identificação junto. Isso volta mais para a frente no curso, no assunto segurança.

## 6. Uma página, vários pedidos

Você digita **um** endereço. O servidor recebe **seis** pedidos. Por quê?

<img src="img/varios_pedidos.png" alt="A página do campeonato e os seis pedidos que ela fez: GET barra traz a página, com textos e placares; estilo.css traz as cores e os tamanhos; e quatro pedidos trazem os escudos azul, verde, laranja e roxo" width="600">

O primeiro pedido traz a página: os textos, os placares e **a lista do que falta**. Dentro dela está escrito "aqui vai a imagem `/escudos/azul.svg`". O navegador lê, percebe que não tem essa imagem e pede. É o combo da lanchonete: um papel para cada coisa.

A **ordem** dos pedidos pode mudar. O navegador pede várias coisas quase ao mesmo tempo, e elas chegam em qualquer ordem.

## 7. O F12: a conversa à vista

Todo navegador traz as **Ferramentas do desenvolvedor**. Aperte **F12**.

<img src="img/tela_seis_pedidos.png" alt="O navegador com a página do campeonato e o F12 aberto na aba Rede, com seis linhas: localhost, estilo.css, verde.svg, roxo.svg, azul.svg e laranja.svg, todas com status 200" width="600">

| Aba | Mostra | Serve para |
|---|---|---|
| **Rede** | Cada pedido, com o código da resposta e o tempo | Descobrir o que foi pedido e o que voltou |
| **Elementos** | A página que está na tela, em HTML | Ver e experimentar mudanças, só na sua tela |

Na aba Rede, clique num pedido. Em **Cabeçalhos** aparecem o endereço, o método e o código. Em **Resposta** aparece o que chegou, do jeito que chegou.

> **A lista está vazia?** O F12 só anota o que passa **depois** que ele foi aberto. Aperte **F5**.

> **As abas aparecem só com o desenho?** Quando falta espaço, o nome some. A Rede é a do desenho de sinal de Wi-Fi. Alargue o painel ou passe o mouse por cima.

## 8. "Não temos" não é "ninguém respondeu"

<img src="img/quem_respondeu.png" alt="À esquerda, o servidor respondeu não temos: pedi /ranking, a lista do servidor mostra o pedido, o F12 mostra 404 e quem escreveu a página foi o servidor. À direita, ninguém respondeu: desliguei e apertei F5, não há lista, o F12 não mostra código nenhum e quem escreveu a página foi o navegador" width="600">

Você ficou sem o que queria nas duas vezes. Mas são problemas diferentes, e quem conserta também é diferente.

| O que aconteceu | O que isso prova | O que olhar primeiro |
|---|---|---|
| Veio um **código**, mesmo que seja 404 | O servidor está ligado e **respondeu** | O endereço que você digitou |
| **Nenhum código** | O pedido **não teve resposta** | O servidor está ligado? A porta está certa? |

No Edge, a página "Hum... Não consigo chegar a esta página" é do navegador. O servidor nem soube do pedido.

## 9. A cópia e a verdade

Você abre o F12, troca o `2` por `9`, e o Azul ganha de 9 a 1. O campeonato mudou?

<img src="img/copia_e_verdade.png" alt="À esquerda, mudei no navegador: o jogos.json do servidor continua com 2, o meu navegador mostra 9 a 1 e o do colega 2 a 1; F5 volta a 2 a 1. À direita, mudei no servidor: o jogos.json tem 5, e os dois navegadores mostram 5 a 1 depois do F5" width="600">

O navegador trabalha com uma **cópia**. Riscar o seu cardápio não muda o preço da lanchonete. O que vale para todo mundo está no servidor.

Disso nasce a regra mais importante do back-end: **o servidor não confia no que vem do navegador.** Se alguém pudesse mandar "a conta deu R$ 2" e o servidor aceitasse, a lanchonete quebrava. Quem confere o preço, o status e a permissão é sempre o servidor.

#### Os mesmos dados, dois formatos

<img src="img/dois_formatos.png" alt="O servidor no centro. GET barra devolve HTML, para uma pessoa ver. GET /api/jogos devolve JSON, para outro programa usar. Os placares são os mesmos" width="600">

O servidor lê o mesmo arquivo e responde de dois jeitos. O **HTML** vira uma página, para uma pessoa. O **JSON** vai para outro programa: um aplicativo, um painel, um jogo.

```json
[
  {
    "Casa": "Azul",
    "GolsCasa": 2,
    "Visitante": "Verde",
    "GolsVisitante": 1
  },
```

É o JSON que você conhece da Aula 11. Um endereço que responde em JSON para outros programas é parte de uma **API**. Na próxima situação de aprendizagem, você constrói a da oficina.

## 10. O ambiente de desenvolvimento web

**Definição.** É o conjunto do que se usa para **construir e testar** um sistema que funciona pela web:

- um **editor**, onde se escreve o código (o Visual Studio);
- um **servidor local**, que roda no próprio computador (a janela preta, em `localhost`);
- um **navegador**, para pedir e para ver (com o F12).

Os três estão no seu computador. Ninguém de fora vê o que você está testando.

**Características** de um programa back-end nesse ambiente:

| | Característica | Na aula, você viu |
|---|---|---|
| 1 | **Roda no servidor.** O código não vai para o navegador | A aba Resposta não tem nenhuma palavra do C\# |
| 2 | **Só trabalha quando alguém pede** | Sem F5, nenhuma linha nova na janela preta |
| 3 | **Atende muita gente com os mesmos dados** | Mudou o `jogos.json`, mudou para todos |
| 4 | **Guarda os dados e confere tudo** | O 9 a 1 do F12 não chegou ao arquivo |
| 5 | **Responde num formato combinado** | HTML para pessoas, JSON para programas |

Compare com o programa de console da SA2: ele também tinha classes, listas e JSON. Mas atendia uma pessoa por vez, na frente daquele computador, e parava quando ela fechava a janela.

## 11. De onde isso veio

<img src="img/linha_do_tempo.png" alt="Linha do tempo. 1990, nasce a web, páginas prontas. 1993, livre para todos. 1995, a página montada na hora por um programa. 1997, as regras por escrito. 2005, o que se repete já vem pronto, com um framework. 2016, o nosso candidato, C\# responde a sites, aplicativos e jogos" width="600">

- **1990.** No CERN, um laboratório de física na Europa, Tim Berners-Lee põe para funcionar o primeiro servidor e o primeiro navegador. A ideia era simples: cientistas de vários países lendo os mesmos textos.
- **1993.** O CERN libera o código da web, sem cobrar nada. Qualquer pessoa pode ter um servidor.
- **1995.** O código do PHP é aberto ao público. Ele tinha nascido um ano antes, para contar as visitas de um currículo. Agora a página não precisa estar pronta: **um programa monta na hora**.
- **1997.** Sai a primeira versão padronizada do HTTP, a 1.1.
- **2005.** O Django, em Python, abre o seu código. É um **framework**: traz pronto o que quase todo site precisa, e quem programa cuida do que é só seu.
- **2016.** A Microsoft lança o ASP.NET Core 1.0, de código aberto, para Windows, Linux e macOS.

Repare na mudança: de **páginas prontas** para **páginas montadas na hora**; depois, para **dados** que vários programas usam; e, no caminho, ferramentas que poupam o trabalho repetido. É entre essas ferramentas que a Horizonte vai escolher.

## 12. Uma pergunta que dá para pesquisar

"Qual é o melhor framework?" não tem resposta. É como perguntar qual é a melhor chuteira. Melhor **para quem**?

<img src="img/boa_pergunta.png" alt="A pergunta em três partes. As opções: entre chuteira de campo, de society e de futsal. Para quem e onde: qual é a melhor para o time da escola, que treina na quadra. Os critérios: considerando preço, aderência e durabilidade" width="600">

1. **As opções.** O que está sendo comparado.
2. **Para quem e onde.** Os fatos de quem vai usar.
3. **Os critérios.** O que será olhado em **todas** as opções, do mesmo jeito.

Um critério bom nasce de um fato. "O time treina na quadra" → então importa "serve para piso liso?". Se você não acha o fato, talvez o critério seja só gosto.

#### De quem eu acredito?

| Tipo de fonte | Serve para |
|---|---|
| **Documentação oficial** de cada ferramenta | Afirmar no parecer. Anote o endereço e a data em que você leu |
| Página da empresa que **vende ou mantém** a ferramenta | Afirmar datas e recursos. Para "é a melhor", procure outra opinião |
| Vídeo, blog, fórum | Começar e entender. Depois, confirme na fonte oficial |
| Assistente de **inteligência artificial** | Começar e entender. Ele pode errar e não garante a fonte. Confirme sempre |
| Opinião sem explicação | Não usar |

## 13. Autonomia não é fazer tudo sozinho

É saber **por onde começar** quando trava. A regra dos três:

1. **O material** — o caderno e este texto.
2. **A tela** — a janela do servidor e o F12 contam o que aconteceu.
3. **Uma pessoa** da turma.

Depois disso, chame o docente e conte o que já tentou. "Não funciona" não ajuda ninguém. "Pedi `/ordem/108`, veio 404, e a janela preta mostrou o pedido" quase se resolve sozinho: faltou um `s`.

## 14. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| Cliente | Quem pede. O navegador é um deles |
| Servidor | O programa que recebe pedidos e responde |
| Requisição (*request*) | O pedido |
| Resposta (*response*) | O que o servidor devolve: código e conteúdo |
| HTTP | As regras da conversa entre os dois |
| Método | A ação do pedido. `GET`: quero ver |
| Código de status | O número que diz como foi: 200, 404... |
| `localhost` | Este computador aqui |
| Porta | O número que diz qual programa atende |
| Framework | Uma base pronta, com o que quase todo sistema precisa |

## 15. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Diga os seis passos entre digitar o endereço e ver a página.
2. Uma loja virtual mostra 20 fotos de tênis, com uma folha de estilo. Quantos pedidos, no mínimo, a página faz?
3. Alguém digitou `localhost:5080/jogos` e recebeu 404. O servidor está ligado? Como você sabe?
4. Outra pessoa recebeu "Hum... Não consigo chegar a esta página". O que ela confere primeiro?
5. No jogo *on-line*, alguém mudou no próprio celular o número de moedas de 10 para 10.000. Na loja do jogo, a compra foi recusada. Por quê?
6. O que é trabalho do navegador, e o que é do servidor: somar os pontos da tabela do campeonato; aumentar a letra; guardar o resultado do jogo; desenhar o escudo?
7. Para que serve o número depois dos dois-pontos no endereço?
8. Por que o servidor responde em JSON, se a página em HTML já mostra tudo?
9. Escreva as três partes de uma boa pergunta de pesquisa, para escolher um *videogame* para a sala de convivência da escola.
10. Um vídeo diz que o framework X "é usado por todo mundo". Isso pode entrar no parecer? O que falta?
