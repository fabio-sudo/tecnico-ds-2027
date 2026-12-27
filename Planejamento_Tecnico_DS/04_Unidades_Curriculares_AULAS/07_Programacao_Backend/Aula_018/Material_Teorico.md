# Aula 18 — Material teórico: o parecer e a prova de HTTP

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> A Metalúrgica Horizonte, os jogos, os estúdios e os times deste material são **fictícios**. Os *frameworks* são reais, e os dados deles foram lidos nas páginas oficiais em 27/12/2026. A API do campeonato é a da Aula 14.

> **Duas frases resumem a aula:** *fato, fonte, por isso.* E: *entra, faz, sai.*

## 1. O que é um parecer

Um amigo pergunta: "Que videogame eu compro?". Você responde com o seu gosto, e tudo bem.

Uma empresa pergunta: "Que *framework* a gente usa pelos próximos anos?". Aí o gosto não basta. Quem vai pagar precisa saber **por quê**, e precisa poder **conferir**.

> **Parecer técnico** é um texto curto que responde a uma pergunta, recomenda um caminho e mostra em que se baseou.

Ele não é propaganda. Um bom parecer também diz o que **não** foi encontrado e em que caso a resposta seria outra.

## 2. As seis partes

<img src="img/partes_do_parecer.png" alt="As seis partes do parecer: 1, a pergunta; 2, o caso, com os fatos de quem vai usar; 3, a comparação, todos pelos mesmos critérios e com a fonte; 4, a recomendação, um nome e as razões; 5, quando seria outro; 6, as fontes" width="490">

As partes 1, 2 e 3 preparam. A 4 responde. A 5 mostra o limite da resposta. A 6 deixa qualquer pessoa conferir.

<div style="break-before: page"></div>

## 3. Fato, fonte, por isso

A parte mais importante é a razão da escolha. Uma razão tem **três pedaços**:

<img src="img/fato_fonte_por_isso.png" alt="Fato: o que dá para conferir. Quatro pessoas jogam juntas no Gol de Rua. Fonte: onde está escrito. Manual do jogo, página 2. Por isso: o que muda no nosso caso. O campeonato é de duplas, por isso cabem duas por partida" width="600">

O que acontece quando falta um:

| Só tem... | Exemplo | O que falta |
|---|---|---|
| Opinião | "É o melhor. Todo mundo joga." | Os três |
| Fato | "Quatro pessoas jogam juntas." | De onde veio? E o que isso muda para nós? |
| Fato e fonte | "Quatro pessoas jogam juntas [1]." | O que isso muda para nós? |
| Os três | "Quatro pessoas jogam juntas [1]. O campeonato é de duplas, por isso cabem duas por partida." | Nada |

> **O teste do "e daí?".** Leia a razão em voz alta e pergunte "e daí?". Se a resposta já está no texto, a razão está completa.

<div style="break-before: page"></div>

## 4. Um parecer inteiro

#### Parecer: o jogo do campeonato

**1. A pergunta.** Entre três jogos, qual o campeonato de videogame da escola deve usar?

**2. O caso.** São 16 duplas, em mata-mata, numa tarde só: duas horas de jogo. A escola tem dois aparelhos do modelo Norte 2. Participam alunos a partir de 11 anos.

**3. A comparação.**

| Critério | Gol de Rua | Pista Zero | Caverna de Cristal |
|---|---|---|---|
| Quantas pessoas jogam juntas | 4 [1] | 2 [2] | 1 [3] |
| Quanto dura uma partida | 6 minutos [1] | 5 minutos [2] | Cerca de 40 minutos [3] |
| Classificação de idade | Livre [1] | Livre [2] | 10 anos [3] |
| Funciona no Norte 2 | Sim [1] | Sim [2] | Não informado na página que li [3] |

**4. A recomendação.** Recomendamos o **Gol de Rua**.

- Quatro pessoas jogam juntas [1]. O campeonato é de duplas, **por isso** cabem duas duplas em cada partida.
- Uma partida dura 6 minutos [1]. São 15 partidas e dois aparelhos, **por isso** o campeonato cabe na tarde.
- Ele funciona no Norte 2 [1]. A escola já tem dois, **por isso** não precisa comprar aparelho.

**5. Quando seria outro.** Se fossem oito pessoas, duas a duas, recomendaríamos o Pista Zero, porque a corrida é para duas pessoas e dura 5 minutos [2].

**6. As fontes.** Lidas em 27/12/2026.

- [1] Estúdio Rua. *Manual do Gol de Rua*, p. 2.
- [2] Zero Jogos. *Manual do Pista Zero*, p. 3.
- [3] Cristal Jogos. *Página do jogo Caverna de Cristal*.

> **Repare:** nenhuma linha diz "é o mais divertido". Pode até ser. Mas não dá para conferir, e o campeonato não perguntou isso.

<div style="break-before: page"></div>

## 5. Comparar do jeito justo

- **Os mesmos critérios para todos.** Se você olha o preço de um e o tempo de partida do outro, não comparou nada.
- **O critério nasce do caso.** A Horizonte tem servidores Windows. Por isso "funciona em Windows" entra na tabela. Numa empresa com servidores Linux, a linha seria outra.
- **Não achou? Escreva "não informado nas páginas que li"** e o número delas. É um dado honesto. Inventar não é.
- **Um dado contra também entra.** Se o preferido perde num critério, diga. O parecer fica mais forte, e não mais fraco.

## 6. Mudou o caso, muda a escolha

<img src="img/mudou_o_caso.png" alt="Três casos, com os mesmos jogos. Dezesseis duplas numa tarde: Gol de Rua. Oito pessoas, duas a duas: Pista Zero. Uma pessoa, nas férias: Caverna de Cristal. Mudou o caso, mudou a escolha" width="580">

Por isso o parecer tem a parte 5. Ela mostra que você entendeu a **razão** da escolha, e não só decorou um nome. Uma boa frase para começar:

> **Se** ... mudasse, eu recomendaria ..., **porque** ...

<div style="break-before: page"></div>

## 7. Completo ou enxuto

Os *frameworks* não são todos do mesmo tipo.

<img src="img/completo_ou_enxuto.png" alt="De um lado, o enxuto: a quadra aberta, você leva a rede e a bola. Do outro, o completo: o clube, com rede, bola e juiz, e com as regras da casa. ASP.NET Core e Spring Boot: dá para começar pequeno e somar peças. Django, Laravel e Rails: trazem quase tudo e um jeito recomendado de fazer. Nenhum lado é melhor, o caso é que decide" width="580">

| | Completo | Enxuto |
|---|---|---|
| **Bom quando** | O sistema precisa de muita coisa comum, e a equipe quer um caminho já traçado | O sistema é pequeno, ou a equipe quer escolher cada peça |
| **O custo** | Você aprende e segue o jeito dele | Você escolhe, junta e mantém as peças |

O ASP.NET Core da Aula 17 começou com **quatro linhas**. É o lado enxuto. Ele também tem modelos com páginas e telas prontas: aí ele anda para o outro lado.

## 8. Como anotar uma página da internet

Cinco coisas, sempre as mesmas:

| Nº | Quem fez | Página | Endereço | Lida em |
|---|---|---|---|---|
| [1] | Microsoft | Visão geral do ASP.NET Core | `learn.microsoft.com/pt-br/aspnet/core/overview` | 27/12/2026 |

- **O número** vai no texto, logo depois do dado: "C\# [1]".
- **O dia** importa porque a página muda. O dado de hoje pode não valer em um ano.
- **Página oficial** é a de **quem faz** o *framework*. Um vídeo ou um blog pode ajudar a entender. O dado, você confere na fonte.
- **Assistente de IA não é fonte.** Ele pode explicar e traduzir, e também pode errar. O que ele disser só entra depois que você achar na página oficial.

<div style="break-before: page"></div>

## 9. O painel: falar em um minuto

Num **painel temático**, várias pessoas falam do mesmo assunto, cada uma por um lado. Um moderador dá a palavra e marca o tempo.

- **Quem fala** escolhe **uma** razão e diz os três pedaços. Um minuto é curto: leia menos e olhe mais.
- **Quem ouve** procura o que falta. Uma boa pergunta: "de onde veio esse dado?" ou "e se o caso fosse outro?".
- **Discordar é da ideia, e não da pessoa.** "O seu dado é de que versão?" ajuda. "Nada a ver" não ajuda.
- **Mudar de ideia por causa de um fato é um acerto.** O parecer pode ser corrigido até o fim do painel.

## 10. Revisão para a prova: entra, faz, sai

Todo pedido a uma API tem três momentos:

<img src="img/entra_faz_sai.png" alt="Entra: o que você mandou, POST em /api/jogadores com a ficha da Gabi. Faz: a API conferiu o nome, deu o número 7 e guardou na lista. Sai: 201 Created e a ficha com o número 7" width="600">

> **"Faz" não é "sai".** "Guardou na lista" é o que aconteceu **dentro** da API. "201" é o que ela **contou** para você.

<div style="break-before: page"></div>

Na API do campeonato (as respostas são reais):

| O que você quer | Entra | Faz | Sai |
|---|---|---|---|
| Ver só o time Azul | `GET /api/jogadores?time=Azul` | Procura quem é do Azul. Não muda nada | **200** e a lista com 2 fichas |
| Cadastrar a Gabi | `POST /api/jogadores`, com a ficha dela, em JSON | Confere, dá um número e guarda | **201** e a ficha, com o número 7 |
| Mudar só os gols da ficha 2 | `PATCH /api/jogadores/2`, com `{ "gols": 6 }` | Acha a ficha e troca só os gols | **200** e a ficha inteira |
| Trocar a ficha 5 inteira | `PUT /api/jogadores/5`, com **todos** os campos | Põe a ficha nova no lugar da antiga | **200** e a ficha nova |
| Tirar a ficha 3 | `DELETE /api/jogadores/3` | Acha a ficha e tira da lista | **204**, sem corpo |
| Ver a ficha 99 | `GET /api/jogadores/99` | Procura e não acha. Não muda nada | **404** e um aviso |

**Se der errado,** leia a mensagem e olhe o primeiro número:

| Começa com | De quem é a vez |
|---|---|
| **2** | De ninguém: deu certo |
| **4** | De **quem pediu**: confira o método, o endereço e o corpo |
| **5** | De **quem cuida do servidor** |

Três descuidos comuns: acento no nome do campo, vírgula que falta no JSON e número entre aspas.

#### Site ou *web service*?

Os dois usam HTTP. **HTTP** é o combinado que diz como se escreve um pedido e como se escreve uma resposta.

- Um **site** responde uma página, para uma **pessoa** ver.
- Um ***web service*** responde dados, para outro **programa** usar. A API do campeonato é um.

O mesmo servidor pode ter os dois: uma página na entrada e uma API ao lado.

<div style="break-before: page"></div>

## 11. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| Parecer técnico | Texto curto que recomenda um caminho e mostra em que se baseou |
| Critério | O que você olha, igual para todos, na hora de comparar |
| Argumento | Uma razão completa: fato, fonte, por isso |
| Fonte | Onde está escrito, para qualquer um conferir |
| Painel temático | Conversa com tempo marcado: cada um fala de um lado do mesmo assunto |
| Moderador | Quem dá a palavra, marca o tempo e resume |
| Comprovante | O registro do que você pediu, na ordem em que pediu |

## 12. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Quais são os três pedaços de uma razão?
2. "O Laravel é muito usado." O que falta nessa frase?
3. Complete: "O .NET 10 recebe correções até 14/11/2028 [2]. A Horizonte ... Por isso, ..."
4. Por que os critérios têm de ser os mesmos para todos?
5. Você procurou em duas páginas oficiais e não achou o dado. O que escreve?
6. Para que serve a parte "quando seria outro"?
7. O que é um *framework* enxuto? Dê uma vantagem e um custo.
8. Um assistente de IA disse até quando vai o suporte. O que você faz antes de usar esse dado?
9. Você mandou `PATCH /api/jogadores/2` com `{ "gols": 6 }`. O que entra, o que a API faz e o que sai?
10. Qual é a diferença entre mandar `PATCH` e `PUT`?
11. O `DELETE` deu certo, e não voltou nada no corpo. Está errado?
12. Voltou 404. De quem é a vez?
13. O site do campeonato e a API do campeonato usam HTTP. Qual deles é um *web service*, e por quê?

## 13. O que vem na SA4

Na próxima aula começa o projeto maior do semestre: a **API de ordens de serviço** da Horizonte. A sala de esportes da prova veio pronta. A API da oficina, quem escreve é você.
