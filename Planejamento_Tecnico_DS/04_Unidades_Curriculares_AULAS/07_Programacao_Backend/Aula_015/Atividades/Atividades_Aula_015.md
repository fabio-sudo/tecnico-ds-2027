# Aula 15 — Caderno de atividades

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Pessoas, times e dados **fictícios**, criados para fins didáticos. Hoje **não se digita C\#**, a não ser na atividade complementar: o portal do campeonato vem pronto. O trabalho é provocar respostas e entender cada uma. Crie a pasta `BE\Aula15`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Aquecimento: de quem é a vez? | Individual | 12 min | E1 |
| AT02 | Jogo dos códigos | Grupo de três ou quatro | 30 + 20 min | E2 e E7 |
| AT03 | Provocar cada família | Em dupla | 40 min | E3 |
| AT04 | Mude uma etiqueta | Em dupla | 37 min | E4 |
| AT05 | Que tipo é este arquivo? | Em dupla | 28 min | E5 |
| AT06 | Meu quadro de consulta | Individual | 15 min | E6 |
| AT07 | Complementar: conserte o servidor | Individual | 20 min | Para quem terminar antes |
| AT08 | Apoio: a AT03 com pistas | Em dupla | 40 min | No lugar da AT03, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT03_PortalDoCampeonato`, usado da AT03 à AT08;
- em papel: o `Kit_do_Jogo_dos_Codigos_AT02`, um por grupo; o `Quadro_de_Consulta_AT06`, **um por pessoa**.

<div style="break-before: page"></div>

#### O quadro de consulta é seu, e cresce o dia todo

| Depois da... | Você preenche |
|---|---|
| AT02 | Parte 1: as cinco famílias |
| AT03 | Parte 2: os códigos que você provocou |
| AT04 | Parte 3: as etiquetas |
| AT05 | Parte 4: os tipos de mídia |

Na AT06 você termina e testa o quadro. Na **final do jogo**, ele é a única consulta permitida. **Ninguém precisa decorar código.** Quem programa consulta.

#### Os endereços do portal

Todos começam com `localhost:5080`.

| Endereço | O que é | Onde abrir |
|---|---|---|
| `/api/jogadores` e `/api/jogadores/2` | As fichas da Aula 14 | Insomnia |
| `/api/media?time=Azul` | A média de gols de um time | Insomnia |
| `/api/aviso` | O aviso da semana | Insomnia |
| `/api/sumula` | A súmula do jogo: só para a arbitragem | Insomnia |
| `/api/espelho` | Devolve as etiquetas do seu pedido | Insomnia e navegador |
| `/ranking`, `/ao-vivo` e `/arquivos` | Páginas | Navegador, com o F12 |

<div style="break-before: page"></div>

## AT01 — Aquecimento: de quem é a vez?

Nome: ______________________________________

- **Contextualização:** você pediu um lanche. A resposta do balcão diz se está tudo certo ou se **alguém precisa fazer alguma coisa**. Com um servidor é igual.
- **Objetivo:** dizer, a partir de uma resposta, quem precisa agir agora.
- **Tempo estimado:** 12 min (8 para responder, 4 para conferir).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 3.6 Códigos de status (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** as Aulas 13 e 14. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota. Cada frase tem uma pessoa e uma ação.
- **Evidências esperadas:** as duas tabelas.

**1.** Quem precisa agir **agora**: o **cliente**, a **lanchonete** ou **ninguém**? O que essa pessoa faz?

| O balcão responde | Quem precisa agir | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O&nbsp;que&nbsp;faz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| "Já estou fazendo. Um minuto." | | |
| "Aqui está o seu lanche." | | |
| "Mudamos. Agora é na rua de trás." | | |
| "Faltou dizer o sabor do suco." | | |
| "A chapa quebrou." | | |

**2.** Estes códigos apareceram na Aula 14. Ponha cada um no seu lugar.

**200 · 201 · 204 · 400 · 404 · 405 · 415**

| Deu certo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Não deu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| <br><br> | |

**3.** Olhe os números da primeira coluna. Depois, os da segunda. O que cada lado tem em comum?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4.** Na Aula 14, quando não deu, quem consertou: você ou quem fez a API? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — Jogo dos códigos

Grupo: ____________________________________________________________

- **Contextualização:** ninguém sabe de cor todos os códigos. Mas quem programa olha **um número** e já sabe para onde correr. O jogo mostra como.
- **Objetivo:** separar respostas de servidor por quem precisa agir e descobrir a regra do primeiro número.
- **Tempo estimado:** 30 min no primeiro tempo (preparar 5, separar 12, descobrir 5, testar 8) e 20 min na final.
- **Recursos:** o `Kit_do_Jogo_dos_Codigos_AT02` (3 folhas por grupo) e tesoura. Na final, o quadro de consulta de cada pessoa.
- **Conhecimentos envolvidos:** 3.6 Códigos de status; 3.6.1 a 3.6.5, das famílias 1XX a 5XX (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** esta folha, uma por grupo.
- **Critérios de avaliação:** formativa, sem nota. O grupo diz **por que** a carta foi para aquela placa.
- **Evidências esperadas:** a tabela da regra e o placar da final.

#### Primeiro tempo (E2)

1. Cinco placas na mesa. Dezesseis cartas embaralhadas. Cada pessoa tira uma e lê em voz alta.
2. O grupo decide: **quem precisa agir agora?** A carta vai para baixo da placa. O número fica para depois.
3. Todas na mesa? **Agora olhem os números de cada coluna** e completem as placas. Copiem aqui:

| Começa com | Quem precisa agir | Cartas que ficaram aqui&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| | A conversa continua | |
| | Ninguém: deu certo | |
| | Quem pediu, indo a outro lugar | |
| | Quem pediu, mudando o pedido | |
| | Quem cuida do servidor | |

4. **O teste da regra.** O docente vai dizer cinco códigos que não estão nas cartas. Digam de quem é a vez.

| Código | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|---|
| **De quem é a vez** | <br><br> | | | | |

A regra, com as palavras do grupo: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Preencha agora a parte 1 do seu quadro de consulta.**

<div style="break-before: page"></div>

#### A final (E7)

- **Dez rodadas.** O docente mostra uma situação. O grupo tem **30 segundos**.
- Ao sinal, uma pessoa do grupo mostra a família **com os dedos de uma mão**: de 1 a 5. Quem preferir escreve o número num papel.
- **1 ponto** pela família certa. **Mais 1** se o grupo sorteado disser **quem age e o que faz**.
- Só vale consultar o **quadro de consulta** de vocês. Material, celular e computador, não.

| Rodada | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Família** | | | | | | | | | | | |
| **Pontos** | | | | | | | | | | | |

<div style="break-before: page"></div>

## AT03 — Provocar cada família

Dupla: ______________________________ e ______________________________

- **Contextualização:** quem testa um sistema não espera o erro aparecer: vai atrás dele. Hoje vocês vão fazer o servidor dar **dez respostas diferentes**, de propósito.
- **Objetivo:** provocar as cinco famílias e dizer, em cada resposta, quem precisa agir.
- **Tempo estimado:** 40 min (preparar 5, pedidos 25, conferência 10).
- **Recursos:** o projeto `AT03_PortalDoCampeonato`; Visual Studio; Insomnia; navegador com o F12.
- **Conhecimentos envolvidos:** 3.6 e 3.6.1 a 3.6.5 Códigos de status (PC p. 49); 5.2.3 Insomnia (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT02. **Entregáveis:** esta tabela e a parte 2 do quadro de consulta.
- **Critérios de avaliação:** formativa. O palpite é escrito **antes** de enviar. As cinco famílias aparecem.
- **Evidências esperadas:** os dez códigos e as respostas das perguntas.

#### Preparar (5 min)

1. Copiem `AT03_PortalDoCampeonato` para `BE\Aula15`. Abram o `.csproj` no Visual Studio e executem com **Ctrl + F5**. A janela preta é o servidor: **não fechem**.
2. Abram o **Insomnia**. Ele faz o mesmo que o Postman, com outra cara. **Ninguém cria conta:** cliquem em *Continue* (1) e depois em *Use local Scratch Pad* (2). Apareceu um aviso? *Got It* ou *Not right now*.

<img src="img/tela_01_sem_conta.png" alt="Duas telas do Insomnia. Na primeira, o número 1 marca o botão Continue. Na segunda, abaixo dos botões de entrar com conta, o número 2 marca o botão Use local Scratch Pad" width="430">

<div style="break-before: page"></div>

3. Criem o primeiro pedido: **+ Create** (1) e **HTTP Request** (2).

<img src="img/tela_02_criar.png" alt="A coluna da esquerda do Insomnia, com o número 1 no botão Create e o número 2 na opção HTTP Request da lista que abriu" width="330">

4. O pedido fica à esquerda; a resposta, à direita. Escolham o método (1), escrevam o endereço (2) e cliquem em **Send** (3). Voltam o código (4), o corpo (5) e as etiquetas (6).

<img src="img/tela_03_pedido_e_resposta.png" alt="O Insomnia com o pedido à esquerda e a resposta à direita. Marcas: 1, o método GET; 2, o endereço localhost:5080/api/jogadores; 3, o botão Send; 4, o código 200 OK; 5, o corpo em JSON; 6, a aba Headers da resposta" width="620">

5. Um pedido leva corpo? Aba **Body** (1), cliquem em *No Body* (2) e escolham **JSON** (3).

<img src="img/tela_05_corpo.png" alt="A aba Body do Insomnia, com três marcas: 1, a aba Body; 2, a lista No Body; 3, a opção JSON" width="330">

<div style="break-before: page"></div>

#### Os dez pedidos (25 min)

Escrevam o palpite, de **1 a 5**, antes de cada envio. O número da família basta.

| | O pedido | Palpite | Código | O&nbsp;que&nbsp;a&nbsp;resposta&nbsp;disse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | `GET /api/jogadores` | | | |
| 2 | `POST /api/jogadores`, com a ficha **sem o nome** (abaixo) | | | |
| 3 | O mesmo pedido, **corrigido** por vocês. O nome é Gabi | | | |
| 4 | `DELETE /api/jogadores/6` | | | |
| 5 | `GET /api/jogadores/99` | | | |
| 6 | `DELETE /api/jogadores`, sem número | | | |
| 7 | `GET /api/sumula` | | | |
| 8 | `GET /api/media?time=Amarelo` | | | |

O corpo do pedido 2:

```csharp
{ "time": "Verde", "posicao": "Gol", "gols": 0 }
```

**Agora, no navegador.** Abram o **F12**, na aba **Rede**, e só depois digitem o endereço. Leiam a coluna **Status**.

| | O endereço | Palpite | Código | O&nbsp;que&nbsp;aconteceu&nbsp;na&nbsp;página&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 9 | `localhost:5080/ranking` | | | |
| 10 | `localhost:5080/ao-vivo`, na linha `canal` | | | |

<div style="break-before: page"></div>

#### Conversem (e escrevam)

1. Os pedidos 2, 5, 6 e 7 deram a mesma família. Em quais deles **vocês** conseguem resolver, mudando o pedido? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. No pedido 8, adianta mandar de novo? \_\_\_\_\_\_\_\_ Olhem a **janela preta**. O que ela mostra que a resposta não mostrou?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Por que o servidor escondeu esse detalhe de quem pediu?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. No item 9, quantos pedidos o navegador fez sozinho? \_\_\_\_\_\_\_\_ O que mudou na barra de endereço? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Preencham a parte 2 do quadro de consulta,** cada um no seu.

<div style="break-before: page"></div>

## AT04 — Mude uma etiqueta

Dupla: ______________________________ e ______________________________

- **Contextualização:** um pacote dos Correios tem o conteúdo e a **etiqueta**: de quem, para quem, "frágil". Todo pedido e toda resposta também têm etiquetas. O nome oficial é **cabeçalho** (*header*).
- **Objetivo:** ler as etiquetas que o programa manda sozinho e mudar **uma de cada vez** para ver o que ela faz.
- **Tempo estimado:** 37 min (Parte A 9, Parte B 18, conferência 10).
- **Recursos:** o portal ligado; Insomnia; navegador.
- **Conhecimentos envolvidos:** 3.4 Cabeçalhos HTTP; 3.4.1 Host, 3.4.2 Accept, 3.4.3 User-Agent, 3.4.4 Request Method, 3.4.5 Accept-Language, 3.4.6 Content-Type, 3.4.7 application/json e 3.4.8 Authorization (PC p. 49); 5.2.3 Insomnia (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT03. **Entregáveis:** as duas tabelas e a parte 3 do quadro de consulta.
- **Critérios de avaliação:** formativa, sem nota. A dupla muda uma etiqueta por vez e diz o que mudou na resposta.
- **Evidências esperadas:** as tabelas das Partes A e B.

#### Parte A — O espelho (9 min)

O endereço `/api/espelho` devolve as etiquetas do pedido que chegou. No Insomnia, antes: método **GET** e, em Body, **No Body**.

Peçam `localhost:5080/api/espelho` nos **dois** programas. Copiem só o começo dos textos compridos.

| Etiqueta | No navegador&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | No Insomnia&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| `Host` | | |
| `User-Agent` (só o começo e o fim) | | |
| `Accept` (só o primeiro) | | |
| `Accept-Language` (só o primeiro) | | |
| `Authorization` | | |

1. Vocês escreveram alguma dessas etiquetas? \_\_\_\_\_\_\_\_ Quem escreveu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Qual etiqueta diz **que programa** está pedindo? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E qual diz o **idioma** da pessoa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte B — Uma etiqueta por vez (18 min)

No Insomnia, do lado do **pedido**: aba **Headers** (1). Escrevam o nome da etiqueta (2) e, na mesma linha, o valor (3). A caixinha (4) **liga e desliga** a etiqueta, sem apagar.

<img src="img/tela_04_escrever_etiqueta.png" alt="A aba Headers do pedido no Insomnia, com quatro marcas: 1, a aba Headers; 2, o nome Accept-Language; 3, o valor es; 4, a caixinha que liga e desliga a etiqueta" width="330">

Mandem **sem** a etiqueta. Depois, **com** ela. **Desliguem antes de passar para a próxima.**

| | O&nbsp;pedido | A etiqueta | Sem&nbsp;ela,&nbsp;voltou...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Com&nbsp;ela,&nbsp;voltou...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | `GET /api/aviso` | `Accept-Language`: `en` | | |
| 2 | `GET /api/jogadores` | `Accept`: `text/csv` | | |
| 3 | `GET /api/sumula` | `Authorization`: `Bearer arbitragem-2027` | | |

O `arbitragem-2027` é o crachá da arbitragem. *Bearer* quer dizer "quem traz isto". Este crachá é de mentira. Um de verdade é **segredo**: não vai para o papel, para o chat nem para o Git.

**4. A etiqueta errada.** Método `POST`, em `/api/jogadores`. Em **Body**, escolham **Plain Text** e escrevam uma ficha certinha:

```csharp
{ "nome": "Rui", "time": "Roxo", "posicao": "Ala", "gols": 0 }
```

- Código: \_\_\_\_\_\_\_\_ O texto do corpo tem algum erro? \_\_\_\_\_\_\_\_
- Olhem a aba **Headers** do pedido. Quem escreveu o `Content-Type`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O que está escrito nele? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Troquem *Plain Text* por **JSON** e mandem de novo. Código: \_\_\_\_\_\_\_\_ O que mudou no pacote: o conteúdo ou a etiqueta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Para que serve cada uma (conferência, 10 min)

Liguem com um traço. Depois, **preencham a parte 3 do quadro**.

| Etiqueta | | Ela diz... |
|---|---|---|
| `Host` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | o que está dentro deste pacote |
| `User-Agent` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | quem sou eu (o crachá) |
| `Accept` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | em que idioma eu prefiro |
| `Accept-Language` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | com qual servidor eu quero falar |
| `Content-Type` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | em que formato eu quero receber |
| `Authorization` | • &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; • | que programa está pedindo |

<div style="break-before: page"></div>

## AT05 — Que tipo é este arquivo?

Dupla: ______________________________ e ______________________________

- **Contextualização:** o portal tem seis arquivos para baixar. O navegador mostra uns, toca outros e guarda outros na pasta Downloads. Como ele decide?
- **Objetivo:** achar o tipo de cada arquivo na etiqueta `Content-Type` e ver o que acontece quando ela está errada.
- **Tempo estimado:** 28 min (20 em dupla, 8 de conferência).
- **Recursos:** o portal ligado; navegador com o F12.
- **Conhecimentos envolvidos:** 3.4.6 Content-Type; 3.5 *Media types*; 3.5.1 application, 3.5.2 text, 3.5.3 video, 3.5.4 image e 3.5.5 vnd (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** a AT04. **Entregáveis:** a tabela e a parte 4 do quadro de consulta.
- **Critérios de avaliação:** formativa, sem nota. A dupla lê o tipo na etiqueta, e não no nome do arquivo.
- **Evidências esperadas:** os seis tipos e a resposta sobre o escudo trocado.

1. No navegador, abram o **F12**, na aba **Rede** (1), e depois `localhost:5080/arquivos`.
2. Para cada arquivo: cliquem no nome dele na página; na lista do F12, cliquem na linha dele (2), em **Cabeçalhos** (3), e procurem **Content-Type** (4). Para voltar, usem a seta do navegador.

<img src="img/tela_06_f12_tipo.png" alt="A página Arquivos com o F12 aberto. Marcas: 1, a aba Rede; 2, a linha do arquivo na lista; 3, a aba Cabeçalhos; 4, a linha Content-Type, com o valor text/html" width="600">

<div style="break-before: page"></div>

| Arquivo | O Content-Type&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | O&nbsp;navegador&nbsp;mostrou,<br>tocou ou baixou? |
|---|---|---|
| `regulamento.txt` | | |
| `regulamento.pdf` | | |
| `escudo.png` | | |
| `gol.mp4` | | |
| `tabela.xlsx` (copiem só até `vnd`) | | |
| `escudo-trocado.png` | | |

3. `escudo.png` e `escudo-trocado.png` são **o mesmo arquivo**, byte por byte. Por que um aparece e o outro vira uma sopa de letras?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. O tipo tem duas partes, separadas por uma barra. Em `image/png`, o que diz a primeira? \_\_\_\_\_\_\_\_\_\_\_\_\_\_ E a segunda? \_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. `vnd` vem de *vendor*, fabricante. De que programa é o formato da `tabela.xlsx`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Qual é o tipo do corpo das fichas, em `/api/jogadores`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Um site oferece um vídeo, e o navegador mostra letras estranhas. O vídeo está estragado? O que vocês olhariam primeiro?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Preencham a parte 4 do quadro de consulta.**

<div style="break-before: page"></div>

## AT06 — Meu quadro de consulta

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** todo mundo que programa para a web tem uma tabela destas por perto. A sua vai servir nas próximas aulas e na final de hoje.
- **Objetivo:** terminar o quadro e usá-lo para decidir de quem é a vez, inclusive com um código que não está nele.
- **Tempo estimado:** 15 min (terminar 7, usar 5, conferir 3).
- **Recursos:** o `Quadro_de_Consulta_AT06` e as suas folhas de hoje. Computador fechado.
- **Conhecimentos envolvidos:** 3.4 Cabeçalhos HTTP, 3.5 *Media types* e 3.6 Códigos de status, com os seus itens (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** as AT02 a AT05. **Entregáveis:** o quadro completo e esta folha.
- **Critérios de avaliação:** formativa. Lista Q1 a Q4, abaixo.
- **Evidências esperadas:** o **quadro de consulta: código, significado e quem precisa agir**.

**1. Termine o quadro.** Faltou algum? Olhe as folhas da AT03 à AT05. Confira:

| Item | Confira no seu quadro | Sim | Ainda não |
|---|---|---|---|
| Q1 | As cinco famílias dizem **quem precisa agir**. | | |
| Q2 | Os onze códigos têm o significado **com as minhas palavras**. | | |
| Q3 | As seis etiquetas dizem para que servem. | | |
| Q4 | Há um exemplo de cada um dos cinco tipos de mídia. | | |

**2. Use o quadro.** Sozinho, sem conversar.

| A situação | De&nbsp;quem&nbsp;é&nbsp;a&nbsp;vez? | O&nbsp;que&nbsp;ela&nbsp;faz&nbsp;primeiro?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| **a.** O aplicativo de ingressos mostra **503** | <br><br> | |
| **b.** O seu programa cria uma ficha e volta **422**. Este código não está no quadro | <br><br> | |
| **c.** Você abre um link antigo e o F12 mostra **301** | <br><br> | |

**d.** A página mostra um monte de símbolos no lugar da foto do time. O código é 200. Que etiqueta você olha primeiro, e o que espera encontrar nela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Complementar: conserte o servidor

- **Contextualização:** o 500 do pedido 8 tem dono: hoje, é você. A janela preta deixou uma pista.
- **Objetivo:** achar a linha do erro no código, entender o motivo e consertar.
- **Tempo estimado:** 20 min.
- **Recursos:** o projeto `AT03_PortalDoCampeonato`, no Visual Studio; Insomnia.
- **Conhecimentos envolvidos:** 3.6.5 5XX, erros do servidor (PC p. 49); 5.2.3 Insomnia (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT03. **Entregáveis:** as respostas e o portal consertado.
- **Critérios de avaliação:** sem nota. **Evidências esperadas:** o mesmo pedido, agora com 200.

1. Mande de novo `GET /api/media?time=Amarelo` e leia a **última linha da janela preta**. Copie:

O erro: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O arquivo: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ A linha: \_\_\_\_\_\_\_\_

2. Abra o arquivo no Visual Studio, na pasta `Jogadores`, e vá até a linha. O método é este:

<!-- programa: média -->
```csharp
public decimal Media(string? time)
{
    List<Jogador> jogadores = Listar(time, null);
    decimal gols = jogadores.Sum(jogador => jogador.Gols);
    return gols / jogadores.Count;
}
```

3. Quantos jogadores o Amarelo tem? \_\_\_\_\_\_ Então, que conta o programa tentou fazer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Conserte: se a lista estiver vazia, o método devolve 0 **antes** da conta. Feche a janela preta e execute com **Ctrl + F5**.
5. Mande o pedido de novo. Código: \_\_\_\_\_\_\_\_ Corpo: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. O pedido mudou? \_\_\_\_\_\_\_\_ Então quem precisava agir era \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. **Um passo a mais.** Na súmula, troque o crachá por `Bearer torcida-2027`. Código: \_\_\_\_\_\_\_\_ Qual é a diferença para o 401?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT08 — Apoio: a AT03 com pistas

Dupla: ______________________________ e ______________________________

- **Contextualização:** os mesmos dez pedidos da AT03, com respostas para escolher.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT03. **Tempo estimado:** 40 min, no lugar do enunciado da AT03.
- **Recursos:** os da AT03; as telas do "Preparar", na AT03.
- **Requisitos:** indicação do docente. **Entregáveis:** esta folha e a parte 2 do quadro. **Evidências esperadas:** as marcas.

Mandem o pedido, marquem o código e marquem **quem precisa agir**.

| | O pedido | O código que voltou | Quem precisa agir |
|---|---|---|---|
| 1 | `GET /api/jogadores` | ( ) 200 aqui está&nbsp;&nbsp; ( ) 404 | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 2 | `POST /api/jogadores`, em Body, JSON:<br>`{ "time": "Verde", "gols": 0 }` | ( ) 201 criado&nbsp;&nbsp; ( ) 400 falta um dado | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 3 | O mesmo, com o nome:<br>`{ "nome": "Gabi", "time": "Verde", "gols": 0 }` | ( ) 201 criado&nbsp;&nbsp; ( ) 400 falta um dado | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 4 | `DELETE /api/jogadores/6` | ( ) 204 pronto, sem corpo&nbsp;&nbsp; ( ) 500 | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 5 | `GET /api/jogadores/99` | ( ) 200&nbsp;&nbsp; ( ) 404 não temos | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 6 | `DELETE /api/jogadores` | ( ) 405 aqui não pode&nbsp;&nbsp; ( ) 204 | ( ) ninguém&nbsp;&nbsp; ( ) nós |
| 7 | `GET /api/sumula` | ( ) 401 quem é você?&nbsp;&nbsp; ( ) 200 | ( ) nós&nbsp;&nbsp; ( ) quem cuida do servidor |
| 8 | `GET /api/media?time=Amarelo` | ( ) 400&nbsp;&nbsp; ( ) 500 erro aqui dentro | ( ) nós&nbsp;&nbsp; ( ) quem cuida do servidor |

**No navegador,** com o **F12** aberto na aba **Rede**, antes de digitar o endereço:

| | O endereço | O código na coluna Status | O que aconteceu |
|---|---|---|---|
| 9 | `localhost:5080/ranking` | ( ) 301 mudou de lugar&nbsp;&nbsp; ( ) 404 | ( ) foi parar em `/artilharia`<br>( ) ficou em `/ranking` |
| 10 | `localhost:5080/ao-vivo`<br>linha `canal` | ( ) 101 conversa aberta&nbsp;&nbsp; ( ) 200 | ( ) os lances chegam sozinhos<br>( ) preciso apertar F5 |

Completem:

- Começou com **4**: quem precisa mudar alguma coisa somos \_\_\_\_\_\_\_\_\_\_\_\_ Começou com **5**: é quem cuida do \_\_\_\_\_\_\_\_\_\_\_\_
- No pedido 8, a **janela preta** mostrou o nome do erro e a linha. Por que a resposta não mostrou?&nbsp;&nbsp; ( ) o servidor esqueceu&nbsp;&nbsp; ( ) esse detalhe é só para quem cuida do servidor

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 3 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| olho o primeiro número do código e digo de quem é a vez | | | |
| sei a diferença entre um erro 4 e um erro 5 | | | |
| digo para que servem `Accept`, `Content-Type` e `Authorization` | | | |
| acho o tipo de um arquivo no F12 | | | |

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) o corpo da resposta&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

A pesquisa BE-NP2a:&nbsp;&nbsp;&nbsp; ( ) já comecei&nbsp;&nbsp;&nbsp; ( ) ainda não comecei&nbsp;&nbsp;&nbsp; ( ) travei em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 16:** hoje a mesma lista de fichas voltou de dois jeitos, em JSON e em planilha, só porque a etiqueta mudou. E se o outro sistema só entender um terceiro formato? **Em casa:** a pesquisa BE-NP2a, para a Aula 17.
