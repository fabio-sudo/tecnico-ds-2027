# Gabarito — Aula 15 (BE-A015) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas e as telas abaixo são **reais**. O portal foi compilado e executado em 27/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_be_a015.py testar`). Os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta, e as páginas foram abertas no Microsoft Edge com o F12.
>
> - **Aceite outras palavras.** O que não pode faltar é **quem precisa agir**.
> - A hora de cada pedido, na janela preta, muda. O resto é igual.

---

## 1. AT01 — De quem é a vez?

| O balcão responde | Quem precisa agir | O que faz |
|---|---|---|
| "Já estou fazendo. Um minuto." | Ninguém ainda | Esperar |
| "Aqui está o seu lanche." | Ninguém | Comer |
| "Mudamos. Agora é na rua de trás." | O **cliente** | Vai ao outro endereço |
| "Faltou dizer o sabor do suco." | O **cliente** | Completa o pedido |
| "A chapa quebrou." | A **lanchonete** | Conserta. O cliente espera ou desiste |

**2.** Deu certo: **200, 201, 204**. Não deu: **400, 404, 405, 415**.

**3.** Os que deram certo começam com **2**. Os outros, com **4**.

**4.** **Eu** consertei, mudando o pedido. Guarde a resposta: é a regra do 4, que a AT02 vai confirmar.

**Vai aparecer:** "a cozinha, na primeira frase, porque ela está fazendo". Aceite. A ideia é que **ninguém precisa mudar nada**.

## 2. AT02 — Jogo dos códigos

#### Primeiro tempo: onde vai cada carta

| Começa com | Placa | Cartas |
|---|---|---|
| **1** | A conversa continua | 100, 101 |
| **2** | Ninguém precisa agir | 200, 201, 204, 206 |
| **3** | Quem pediu vai a outro lugar | 301, 302, 304 |
| **4** | Quem pediu muda o pedido | 400, 401, 403, 404 |
| **5** | Quem cuida do servidor resolve | 500, 503, 504 |

São 2 + 4 + 3 + 4 + 3 = **16 cartas**.

| A carta que dá discussão | O que dizem | Como fechar |
|---|---|---|
| **304** "use a cópia que você já tem" | "Ninguém precisa agir" | O que você quer está em outro lugar: no seu próprio computador |
| **100** "pode continuar mandando" | "Quem pediu" | A pessoa segue fazendo o que já fazia. A resposta final ainda vem |
| **403** "aqui, só juiz" | "O dono do servidor é que tem de liberar" | Pode acabar assim. Mas o servidor está funcionando bem. Do jeito que o pedido veio, não dá |
| **503** "volte daqui a pouco" | "Quem pediu: tem de voltar" | Voltar é esperar. Quem **resolve** a lotação é quem cuida do servidor |
| **504** "a loja não me respondeu" | "A loja" | O pedido estava bom. O problema é do lado de lá, e quem cuida de lá vai atrás |

Deixe a carta onde o grupo pôs e siga. **O número resolve** no passo 3: se três cartas da coluna começam com 3 e uma com 2, uma delas está no lugar errado.

#### O teste da regra

| Diga | De quem é a vez | O que quer dizer (só se perguntarem) |
|---|---|---|
| **202** | Ninguém | Recebi. Vou fazer mais tarde |
| **307** | Quem pediu: vai a outro lugar | Mudou só por enquanto |
| **410** | Quem pediu: muda o pedido | Existia e saiu para sempre |
| **429** | Quem pediu: muda o pedido | Você pediu vezes demais. Vá mais devagar |
| **502** | Quem cuida do servidor | O outro servidor me respondeu uma coisa sem sentido |

A regra: **o primeiro número diz de quem é a vez.**

#### A final: as dez rodadas

| | A situação | Família | Código | Quem age, e o que faz |
|---|---|---|---|---|
| 1 | A loja do jogo responde: "Compra registrada. É o pedido 512." | **2** | 201 | Ninguém |
| 2 | Você digita um endereço e vai parar em outro, sozinho | **3** | 301 | Quem pediu. O navegador foi por você |
| 3 | O aplicativo pede a escalação do time. Volta: "Falta dizer o ano." | **4** | 400 | Quem pediu: completa o pedido |
| 4 | No placar ao vivo, os gols aparecem sem ninguém apertar F5 | **1** | 101 | Ninguém: a conversa está aberta |
| 5 | O ranking mostra "Erro interno". As outras páginas funcionam | **5** | 500 | Quem cuida do servidor: procura o erro na janela dele |
| 6 | Você apaga um comentário. Ele some, e a resposta vem vazia | **2** | 204 | Ninguém |
| 7 | O aplicativo diz: "Entre na sua conta de novo." | **4** | 401 | Quem pediu: mostra o crachá |
| 8 | "Este endereço só aceita GET." E o pedido foi um POST | **4** | 405 | Quem pediu: troca o método |
| 9 | "O servidor está lotado. Volte em cinco minutos." | **5** | 503 | Quem cuida do servidor. Você espera |
| 10 | Um JSON perfeito volta com: "Não leio esse formato." | **4** | 415 | Quem pediu: troca a etiqueta `Content-Type` |

**Desempate:** o código **471**. Ele não existe. De quem é a vez? De quem pediu: começa com 4. É o exemplo da própria regra do HTTP (RFC 9110, seção 15).

## 3. AT03 — Provocar cada família

| | O pedido | Família | Código | O que a resposta disse |
|---|---|---|---|---|
| 1 | A lista | 2 | **200** | As seis fichas |
| 2 | Criar sem o nome | 4 | **400** | "Falta o nome. Sem nome, não há ficha." |
| 3 | Criar a Gabi | 2 | **201** | A ficha **7** |
| 4 | Apagar a ficha 6 | 2 | **204** | Nada: o corpo vem vazio |
| 5 | A ficha 99 | 4 | **404** | "Não temos a ficha 99." |
| 6 | Apagar a lista | 4 | **405** | "Este endereço não aceita DELETE. Ele aceita: GET, POST." |
| 7 | A súmula | 4 | **401** | "Não sei quem está pedindo. Falta o crachá, na etiqueta Authorization." |
| 8 | A média do Amarelo | 5 | **500** | "O servidor teve um problema. Não foi o seu pedido..." |
| 9 | `/ranking` | 3 | **301** | A página que abre é `/artilharia` |
| 10 | `/ao-vivo`, linha `canal` | 1 | **101** | Um lance novo aparece a cada três segundos, sem F5 |

A janela preta, nessa ordem (com a ficha 7 criada no pedido 3):

```text
  1 13:42:23  GET /api/jogadores                  200     mostrou 6 de 6
  2 13:42:23  POST /api/jogadores                 400     nada mudou
  3 13:42:23  POST /api/jogadores                 201     criou a ficha 7
  4 13:42:23  DELETE /api/jogadores/6             204     apagou a ficha 6
  5 13:42:23  GET /api/jogadores/99               404     nada mudou
  7 13:42:23  DELETE /api/jogadores               405     nada mudou
  8 13:42:23  GET /api/sumula                     401     nada mudou
 14 13:42:23  GET /api/media?time=Amarelo         500     ERRO NOSSO: DivideByZeroException em Cadastro.cs, linha 69
 15 13:42:23  GET /ranking                        301     disse que mudou para /artilharia
 16 13:42:23  GET /artilharia                     200     montou a artilharia
 17 13:42:23  GET /ao-vivo/canal                  101     abriu a conversa ao vivo
```

**Conversem:**

1. **Em todos eles.** O 2, com o nome. O 5, com um número que exista. O 6, com o número de uma ficha. O 7, com o crachá, que aparece na AT04. "No 7, não" também serve: hoje ainda não sabemos o crachá.
2. **Não adianta.** A janela mostra o nome do erro, o arquivo e a linha: `DivideByZeroException em Cadastro.cs, linha 69`.
3. Quem pediu não precisa dele para nada. E o detalhe ajuda quem quer atacar: conta que linguagem é, que arquivo existe, onde o programa quebra.
4. **Dois.** O endereço virou `localhost:5080/artilharia`.

**Erros que você vai ver:**

| O que aparece | O que houve |
|---|---|
| 400 "O pedido chegou sem corpo. No Insomnia: aba Body, JSON." | Escreveu o corpo e o método ficou em outra aba, ou Body está em *No Body* |
| 415 já no pedido 2 | Em Body, escolheu *Plain Text* no lugar de *JSON*. É o item 4 da AT04: diga "guardem essa" |
| 400 "O JSON do corpo tem um erro perto da linha..." | Vírgula ou aspas. O Insomnia fecha a chave e as aspas sozinho, e sobra uma |
| Pedido 9 com **200** | Fez no Insomnia: ele segue o 301 sozinho. O 301 está na aba **Console**, à direita. No navegador, o F12 precisa estar aberto **antes** |
| O F12 não mostra o `canal` | Abriu o F12 depois da página. Aperte **F5** |
| 404 no pedido 4 | A ficha 6 já foi apagada numa tentativa anterior. Está certo: diga para ligar o portal de novo |
| *Couldn't connect to server*, com *Error* no lugar do código | A janela preta foi fechada. Sem servidor, não há código |

<img src="../img/tela_05_console_301.png" alt="A aba Console do Insomnia no pedido /ranking: o pedido GET /ranking, a resposta 301 Moved Permanently e a etiqueta Location com /artilharia" width="560">

## 4. AT04 — Mude uma etiqueta

#### Parte A

| Etiqueta | No navegador | No Insomnia |
|---|---|---|
| `Host` | `localhost:5080` | `localhost:5080` |
| `User-Agent` | `Mozilla/5.0 (Windows... Edg/159.0.0.0` | `insomnia/13.5.0` |
| `Accept` | `text/html` | `*/*` (qualquer um serve) |
| `Accept-Language` | `pt-BR` | (não veio) |
| `Authorization` | (não veio) | (não veio) |

1. **Não. O programa** escreveu: o navegador, num caso; o Insomnia, no outro.
2. **`User-Agent`** e **`Accept-Language`**.

- O número da versão muda com o tempo. No Chrome não aparece o `Edg` do fim.
- **"Por que o Edge diz *Mozilla*?"** Costume antigo: cada navegador novo copiou a etiqueta dos anteriores para não ser barrado pelos sites. Ninguém tira mais.

#### Parte B

| | Sem ela | Com ela |
|---|---|---|
| 1. `Accept-Language: en` | "Os jogos de sábado começam às 9h." | "The Saturday games start at 9 am." |
| 2. `Accept: text/csv` | As fichas em JSON | A mesma lista em linhas e colunas. O Insomnia desenha uma tabela |
| 3. `Authorization` | **401** | **200** e a súmula: Azul 3 x 1 Verde |

**4.** Código **415**. O texto não tem erro nenhum. Quem escreveu o `Content-Type` foi **o Insomnia**, quando escolhemos o tipo do corpo. Está escrito `text/plain`. Com JSON: **201**. Mudou **a etiqueta**.

**Ligar com um traço:** `Host` → com qual servidor · `User-Agent` → que programa · `Accept` → em que formato quero receber · `Accept-Language` → idioma · `Content-Type` → o que está dentro · `Authorization` → quem sou eu.

| O que aparece | O que houve |
|---|---|
| 401 "Não conheço este crachá." | Falta a palavra `Bearer`, o espaço, ou há letra trocada |
| O aviso continua em português com `en` | A etiqueta foi escrita, mas a caixinha está desligada. Ou foi para a aba *Params* |
| A lista continua em planilha | O `Accept` da linha 2 ficou ligado |
| `Accept` aparece duas vezes na lista | Uma é a automática, `*/*`. A que você escreve vale mais |

## 5. AT05 — Que tipo é este arquivo?

| Arquivo | Content-Type | O navegador |
|---|---|---|
| `regulamento.txt` | `text/plain; charset=utf-8` | Mostrou |
| `regulamento.pdf` | `application/pdf` | Mostrou |
| `escudo.png` | `image/png` | Mostrou |
| `gol.mp4` | `video/mp4` | Tocou |
| `tabela.xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` | Baixou |
| `escudo-trocado.png` | `text/plain` | Mostrou símbolos |

3. A etiqueta é diferente. O navegador acreditou nela: num, desenhou; no outro, tentou ler como texto.
4. A **família** (é uma imagem) e o **formato** (png).
5. Do **Excel**, da Microsoft.
6. `application/json; charset=utf-8`.
7. Provavelmente não está estragado. Primeiro, o **`Content-Type`** da resposta.

- **`charset=utf-8`** diz como as letras foram gravadas. Sem isso, os acentos podem virar símbolos.
- **O vídeo aparece duas vezes, com 200 e 206.** O navegador pede o vídeo em pedaços. É a carta 206 do jogo.
- **`favicon.ico` com 204** é o navegador procurando o desenhinho da aba. O portal responde "não tenho".
- **O PDF baixou em vez de abrir?** Depende da configuração do navegador. O tipo é o mesmo.

## 6. AT06 — Quadro de consulta

**Um quadro bem preenchido.** As palavras são de cada pessoa:

| Código | O que significa | Quem age, e o que faz |
|---|---|---|
| 101 | A conversa fica aberta | Ninguém |
| 200 | Aqui está | Ninguém |
| 201 | Criei | Ninguém |
| 204 | Pronto, sem nada para mostrar | Ninguém |
| 301 | Mudou de endereço para sempre | Quem pediu vai ao endereço novo |
| 400 | Não entendi o pedido | Quem pediu corrige o corpo |
| 401 | Não sei quem é você | Quem pediu mostra o crachá |
| 404 | Não temos isso | Quem pediu confere o endereço |
| 405 | Aqui esse método não serve | Quem pediu troca o método |
| 415 | Não leio esse formato | Quem pediu troca a etiqueta |
| 500 | Deu erro aqui dentro | Quem cuida do servidor conserta |

**2. Use o quadro.**

| | De quem é a vez | O que faz primeiro |
|---|---|---|
| **a.** 503 | De quem cuida do servidor | Vê por que lotou. O usuário espera e tenta mais tarde |
| **b.** 422 | De quem pediu: **o meu programa** | Lê o corpo da resposta e corrige os dados |
| **c.** 301 | De quem pediu | O navegador já foi. Quem tem o link antigo troca pelo novo |

**d.** O `Content-Type`. Espero encontrar `text/plain`, ou outro tipo que não é imagem. O certo seria `image/png` ou parecido.

| O que aparece | O que quer dizer | O que fazer |
|---|---|---|
| 422: "não sei, não está no quadro" | Ainda procura o número, e não a família | "Com que número começa? Olhe a parte 1." |
| 503: "eu tento trocar a senha" | Acha que todo erro é de quem pede | Volte à chapa quebrada |
| 422: "o usuário errou" | Confunde cliente com pessoa | "Quem montou o pedido?" |
| Significado copiado do Material Teórico | Não passou pela cabeça | "Me conta com um exemplo de jogo." |

## 7. AT07 — Conserte o servidor

**1.** Erro: `DivideByZeroException`. Arquivo: `Cadastro.cs`. Linha: **69**.

**3.** **Nenhum.** O programa tentou fazer **0 ÷ 0**.

**4.** Um jeito:

<!-- programa: média consertada -->
```csharp
if (jogadores.Count == 0)
{
    return 0;
}
```

O arquivo inteiro está em `Codigo/Cadastro_consertado.cs`.

**5.** **200**, com:

```json
{
  "time": "Amarelo",
  "media": 0
}
```

**6.** O pedido é o mesmo. Quem precisava agir era **quem cuida do servidor**.

**7.** **403**. No 401, o servidor não sabe quem é. No 403, ele sabe, e essa pessoa não pode ver.

- **Se alguém disser que o certo é 404, e não média 0:** ótima conversa. "Um time sem jogadores tem média zero ou não tem média?" As duas respostas servem, desde que o servidor **decida** em vez de quebrar.
- **O Visual Studio não deixa editar, ou o programa não muda?** A janela preta continua aberta. Feche e execute de novo.

## 8. AT08 — Apoio

| Pedido | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Código | 200 | 400 | 201 | 204 | 404 | 405 | 401 | 500 |
| Quem age | ninguém | nós | ninguém | ninguém | nós | nós | nós | quem cuida do servidor |

**9:** 301, foi parar em `/artilharia`. **10:** 101, os lances chegam sozinhos.

Com 4, somos **nós** · Com 5, é quem cuida do **servidor** · O detalhe é **só para quem cuida do servidor**.

## 9. Material Teórico, seção 14

1. 1: ninguém ainda, a conversa segue · 2: ninguém · 3: quem pediu, indo a outro endereço · 4: quem pediu, mudando o pedido · 5: quem cuida do servidor.
2. De quem pediu. (Quer dizer "você pediu vezes demais".)
3. Não. 204 é "pronto, e não tenho nada para mostrar".
4. Não. O pedido está bom; o servidor está lotado. Esperar.
5. 401: não sei quem é você. 403: sei quem é, e você não pode.
6. Quem pediu não precisa, e o detalhe ajuda quem quer atacar.
7. O primeiro endereço respondeu com um 3XX, e o navegador foi sozinho ao novo.
8. `Accept`.
9. O `Content-Type`: ele precisa dizer `application/json`.
10. `video`: é um vídeo. `mp4`: o formato dele.
11. Provavelmente não. O `Content-Type` está errado.
12. Quem traz o crachá entra. Qualquer pessoa do grupo pode se passar por ela. É preciso trocar o crachá.
