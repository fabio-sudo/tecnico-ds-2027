# Aula 16 — Material teórico: o endereço diz a coisa

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> A loja de jogos e o campeonato deste material são **fictícios**. As regras são reais e foram testadas na API da aula, com o .NET SDK 10.0.100 e o Insomnia 13.5.0, em 27/12/2026.

> **Duas frases resumem a aula:** *o endereço diz a coisa; o método diz a ação.* E: *o dado é o mesmo; só muda a roupa.*

## 1. Site para gente, serviço para programas

Você abre o placar no computador e vê uma página bonita. O aplicativo do celular mostra o mesmo placar, com outra cara. Os dois perguntaram ao **mesmo servidor**.

<img src="img/dois_formatos.png" alt="Um servidor no meio. À esquerda, ele manda HTML, para uma pessoa ver. À direita, ele manda JSON, para outro programa usar" width="500">

Quando o servidor responde para **um programa usar**, e não para uma pessoa ver, isso é um ***web service***: um serviço que um programa oferece a outros programas, pela rede.

| No seu dia | Quem pede | A quem |
|---|---|---|
| O aplicativo de entrega mostra o mapa | O aplicativo | O serviço de mapas |
| O jogo mostra o ranking mundial | O jogo | O servidor do ranking |
| A loja calcula o frete | O site da loja | O serviço da transportadora |

Uma **API** feita sobre HTTP, como a do campeonato, é o tipo de *web service* mais comum hoje.

## 2. REST: coisas e ações

**REST** é um **jeito de desenhar** os endereços e os pedidos de um serviço. Não é um programa, não se instala e não é uma linguagem. O nome apareceu no ano 2000, na tese de doutorado de Roy Fielding.

A ideia mais importante é separar duas perguntas:

1. **Que coisa é essa?** Um jogo, um time, uma ordem de serviço. Os livros chamam de **recurso**.
2. **O que eu quero fazer com ela?** Ver, criar, mudar, apagar.

> **O endereço diz a coisa. O método diz a ação.**

<img src="img/um_endereco_quatro_acoes.png" alt="Um endereço só, /jogadores/5, e quatro ações: GET, mostre a ficha 5; PATCH, mude um pedaço da ficha 5; PUT, troque a ficha 5 inteira; DELETE, apague a ficha 5" width="560">

Um endereço, quatro ações. Você não precisa de `/verFicha5`, `/mudarFicha5` e `/apagarFicha5`.

## 3. As peças de um endereço

<img src="img/pecas_do_endereco.png" alt="As peças de um pedido: GET é a ação, o método; /times é a coisa, no plural; /2 diz qual, o número dela; /jogadores são as coisas de dentro dela; ?posicao=Gol é o filtro, só alguns" width="600">

| Eu quero... | Escrevo assim | Na loja de jogos |
|---|---|---|
| Todos | a coisa, no plural | `/jogos` |
| **Um** só | mais uma barra e o número | `/jogos/7` |
| O que pertence a ele | mais uma barra e a outra coisa | `/jogos/7/comentarios` |
| **Só alguns** | mais `?`, o nome do dado e o valor | `/jogos?estilo=corrida` |

**Caminho ou filtro?** Pergunte: "se isso não existir, está faltando a coisa ou só não achei nenhuma?".

- `/jogos/999` não existe: falta **a coisa**. A resposta é **404**.
- `/jogos?estilo=pesca` não achou nenhum: a lista existe e veio **vazia**. A resposta é **200**, com `[]`.

O plural é um combinado que quase todo mundo segue. O REST não obriga. O que não pode é misturar: `/jogos` aqui e `/usuario` ali.

## 4. Antes e depois

Os endereços de uma loja de jogos, escritos por alguém com pressa. À direita, no estilo REST:

| O que faz | Assim não | Assim sim |
|---|---|---|
| Mostra os jogos | `GET /verJogos` | `GET /jogos` |
| Mostra o jogo 7 | `GET /jogo?n=7` | `GET /jogos/7` |
| Mostra os comentários do jogo 7 | `GET /comentariosDoJogo7` | `GET /jogos/7/comentarios` |
| Mostra os de corrida | `GET /procurarCorrida` | `GET /jogos?estilo=corrida` |
| Cadastra um jogo | `POST /cadastrarJogo` | `POST /jogos`, com o jogo no corpo |
| Muda o preço do jogo 7 | `GET /mudarPreco?n=7&preco=40` | `PATCH /jogos/7`, com `{ "preco": 40 }` |
| Tira o jogo 7 da loja | `GET /tirarJogo?n=7` | `DELETE /jogos/7` |

**O que melhorou?**

- **Dá para adivinhar.** Quem conhece `/jogos` já sabe pedir `/usuarios`.
- **Não precisa de um endereço por jogo.** `/comentariosDoJogo7` obriga a criar outro para o 8.
- **O código da resposta diz a verdade.** Se o jogo 999 não existe, volta 404, e o programa entende sem ler o texto.

## 5. Por que um GET nunca apaga

Tudo que você digita na barra do navegador, e todo link que você clica, é um **GET**. A regra do HTTP diz que o GET é **seguro**: quem pede só quer ver.

Muitos programas confiam nisso e fazem GET **sozinhos**:

- o buscador, que abre todos os links de um site para montar a busca;
- o aplicativo de mensagens, que abre o link para mostrar a miniatura;
- o navegador, que às vezes carrega a página antes do seu clique.

Se existir um endereço como `GET /tirarJogo?n=7`, basta **um** desses programas passar por ele. O jogo some, e ninguém clicou em nada.

> **GET mostra. Quem muda alguma coisa é POST, PUT, PATCH ou DELETE.**

<div style="break-before: page"></div>

## 6. O mesmo dado, em duas roupas

Você pede uma *coisa*. Ela pode vir em mais de um formato. Quem diz a preferência é a etiqueta `Accept`, da Aula 15.

<img src="img/duas_roupas_do_jogo.png" alt="O mesmo jogo em JSON e em XML, com as mesmas cores para os mesmos dados: número 7, título Corrida Turbo, preço 50, disponível, e dois aparelhos, PC e celular. O dado é o mesmo, só muda a roupa" width="600">

Procure cada cor dos dois lados. Nenhum dado sumiu.

## 7. JSON: o que você já sabe, com nome

Você lê JSON desde a Aula 11. As regras dele:

| Para escrever | Fica assim | Exemplo |
|---|---|---|
| Um objeto | entre chaves, com `"nome": valor` | `{ "preco": 50 }` |
| Uma lista | entre colchetes, com vírgulas | `["PC", "celular"]` |
| Um texto | entre aspas **duplas** | `"Corrida Turbo"` |
| Um número | sem aspas, com **ponto** nos decimais | `49.90` |
| Sim ou não | `true` ou `false`, sem aspas | `true` |
| Nada | `null` | `null` |

Os três erros mais comuns: a **vírgula** que sobra depois do último item, aspas que não fecham e **comentário**, que o JSON não aceita.

## 8. XML: tags que abrem e fecham

O XML é mais velho que o JSON e continua muito usado. Se você já viu HTML, vai reconhecer as **tags**. A diferença: no HTML, os nomes das tags já existem (`<h1>`, `<p>`). No XML, **quem inventa os nomes é você**.

<img src="img/partes_do_xml.png" alt="As partes de um XML. 1, a primeira linha diz que é XML e pode faltar. 2, a tag de fora, jogo, abraça tudo e só existe uma. 3, id=7 é um atributo, um dado dentro da própria tag. 4, titulo é uma tag com o seu valor: abre, valor, fecha com a barra" width="600">

#### As quatro regras

<img src="img/quatro_regras.png" alt="As quatro regras do XML, com um exemplo que não vale e um que vale. 1, uma tag de fora abraça tudo. 2, tag que abre, fecha. 3, maiúscula e minúscula são diferentes. 4, os sinais &amp; e &lt; têm escrita própria" width="560">

Mais quatro detalhes, para consulta:

- **Quem abre por último fecha primeiro.** `<jogo><titulo>...</titulo></jogo>` vale. Cruzar as tags, não.
- O valor de um **atributo** vai sempre entre aspas: `id="7"`.
- O nome de uma tag não tem espaço e não começa com número.
- Uma tag vazia pode abrir e fechar de uma vez: `<comentarios />`.

#### Formatação

O **recuo** e as quebras de linha são para gente ler. O programa entende igual se tudo vier numa linha só. Comentário no XML existe, e se escreve assim: `<!-- preço de lançamento -->`.

#### Tag ou atributo?

`<jogo id="7">` e `<jogo><id>7</id></jogo>` guardam o mesmo número. As duas formas valem. Um costume bom: **atributo** para identificar, **tag** para o resto. O importante é que quem escreve e quem lê combinem.

## 9. Tipos de dados: quem sabe que é número?

No JSON, `50` é número e `"50"` é texto: as aspas contam.

No XML, `<preco>50</preco>` é só **texto dentro de uma tag**. O XML não sabe que 50 é número. `<preco>caro</preco>` segue as quatro regras, e o XML não reclama. Quem reclama é o **programa** que lê e tenta fazer conta.

> **Um arquivo pode estar bem escrito e, mesmo assim, trazer um dado errado.**

> **Para saber mais.** Quando duas empresas trocam XML, elas costumam combinar os tipos num segundo arquivo, chamado **esquema** (*XML Schema*). Nele está escrito, por exemplo, que `preco` tem de ser um número inteiro. O Portal da Nota Fiscal Eletrônica publica os esquemas que toda empresa segue para emitir nota.

## 10. JSON ou XML?

Nenhum é o melhor. Depende de **quem vai ler**.

| | JSON | XML |
|---|---|---|
| Tamanho | Menor: o nome aparece uma vez | Maior: o nome aparece ao abrir e ao fechar |
| Tipos | Número, texto, sim ou não | Tudo é texto. Os tipos ficam no esquema |
| Listas | Têm escrita própria: `[ ]` | Tags repetidas dentro de uma tag |
| Comentário | Não tem | Tem |
| Onde você encontra | Aplicativos, sites e APIs novas | Nota fiscal eletrônica, sistemas antigos, arquivos de configuração e de documentos |

Você já usa XML e não sabia:

- o **`.csproj`** do seu projeto é XML. Dê dois cliques no nome do projeto, no Visual Studio, e veja;
- a planilha do Excel, que na Aula 15 tinha aquele tipo comprido: `...openxmlformats...`. Olhe o meio do nome.

**Na prática, quem escolhe quase nunca é você.** O outro sistema já existe e fala uma língua. A pergunta útil é: "que formato ele recebe?".

## 11. SOAP: a ação dentro da carta

Antes de o REST ficar comum, muitos serviços usavam **SOAP**. Você ainda vai encontrar alguns.

<img src="img/rest_e_soap.png" alt="REST: cada coisa tem o seu endereço, a ação está no método, o corpo só vai quando precisa. SOAP: um endereço só, POST /servico, e uma carta em XML com Envelope, a ação BuscarTime e o número 1. A ação está dentro da carta" width="600">

- No SOAP, todo pedido leva um **envelope** em XML. O endereço é sempre o mesmo, e o método quase sempre é `POST`.
- Quem quer saber o que o pedido faz precisa **abrir a carta**.
- Ele tem regras mais rígidas, com contrato escrito. Por isso, muitas empresas ainda confiam nele.

Neste curso, você só precisa **reconhecer** um SOAP quando encontrar. Nós vamos construir em REST.

## 12. Consulta rápida

| Quero... | O pedido |
|---|---|
| Ver todos | `GET /jogos` |
| Ver um | `GET /jogos/7` |
| Ver só alguns | `GET /jogos?estilo=corrida` |
| Criar | `POST /jogos`, com corpo |
| Mudar um pedaço | `PATCH /jogos/7`, com corpo |
| Trocar inteiro | `PUT /jogos/7`, com corpo |
| Apagar | `DELETE /jogos/7` |
| Receber em XML | o mesmo pedido, com `Accept: application/xml` |
| Mandar em XML | o corpo em XML, com `Content-Type: application/xml` |

**Como conferir um endereço em três perguntas:** tem alguma **ação** escrita nele? Se tem, tire. A coisa está no **plural**? O **método** combina com o que ele faz?

## 13. Palavras novas

| Palavra | Com as nossas palavras |
|---|---|
| *Web service* | Um serviço que um programa oferece a outros programas, pela rede |
| REST | Um jeito de desenhar serviços: endereços para as coisas, métodos para as ações |
| Recurso | A coisa que tem endereço: um jogo, um time, uma ordem |
| Rota | Um método mais um endereço: `GET /jogos` |
| XML | Um formato de texto com tags que abrem e fecham |
| Tag | O nome entre `<` e `>` que marca um dado |
| Atributo | Um dado escrito dentro da própria tag: `id="7"` |
| Tag de fora, ou raiz | A que abraça todas as outras |
| Esquema (*XML Schema*) | O combinado, por escrito, de quais tags e tipos valem |
| SOAP | Um jeito mais antigo: a ação vai dentro de um envelope em XML |

## 14. Confira o que você aprendeu

Tente sem olhar. Depois, procure a seção.

1. Qual é a diferença entre um site e um *web service*?
2. O que está errado em `GET /apagarComentario?n=3`? São duas coisas.
3. Reescreva o pedido da pergunta 2.
4. Como você pede os comentários do jogo 7? E só os jogos de luta?
5. `/jogos/999` e `/jogos?estilo=pesca`: por que um dá 404 e o outro, 200?
6. Por que `/comentariosDoJogo7` é uma ideia ruim, mesmo funcionando?
7. Que etiqueta muda a "roupa" da resposta?
8. Ache o erro: `<jogo><titulo>Corrida Turbo</Titulo></jogo>`.
9. Ache o erro: `<titulo>Luta & Magia</titulo>`.
10. `<preco>caro</preco>` é um XML bem escrito? O programa vai gostar?
11. Um banco só recebe XML. Você prefere JSON. O que você faz?
12. No SOAP, onde está escrita a ação? E no REST?
