# Gabarito — Aula 14 (BE-A014) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas e as telas abaixo são **reais**. A API foi compilada e executada em 27/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_be_a014.py testar`). Os pedidos das AT03, AT04 e AT05 foram enviados de duas formas: por programa e pelo Postman 12.42.3, sem conta.
>
> - O arquivo `Pedidos.http` foi aberto no Visual Studio 2026, que reconheceu os pedidos e mostrou o *Enviar solicitação* em cima de cada um. Os mesmos pedidos, lidos do arquivo, deram os códigos desta folha.
> - **Não foi testado:** o clique em *Enviar solicitação* dentro do Visual Studio. Faça uma vez na preparação (Guia do Docente, seção 3).
> - Os dados dos frameworks (seção 9) foram lidos nas páginas oficiais em 27/12/2026. **Confira de novo na semana da aula:** versões e datas mudam.

---

## 1. AT01 — Do objeto ao JSON

**1.** `nina`: Nina, Roxo, **3**. `davi`: Davi, Azul, **1**.

```text
Nina, Roxo, 3
Davi, Azul, 1
```

**2.** Uma forma. Quebra de linha e espaços não importam; vírgula, aspas e chaves importam:

```csharp
{ "nome": "Nina", "time": "Roxo", "gols": 3 }
```

**3.** Certo: **C**. No **A**, falta a vírgula depois de `"Davi"`. No **B**, falta `"Azul"` entre aspas.

| O que aparece | O que quer dizer | O que fazer |
|---|---|---|
| `davi` com 3 ou 4 gols | Pensa que o gol é da classe, e não do objeto | Dois quadrados no quadro (Aula 1) |
| `"gols": "3"` | Põe aspas em tudo | "Dá para somar um texto?" A API aceita `"4"`, mas o certo é sem aspas |
| Aspas só no valor: `nome: "Nina"` | Confunde com C# | No JSON, o nome do campo também leva aspas |
| Vírgula depois do último | Escreve como lista de compras | A vírgula **separa**: depois do último não há nada |

## 2. AT02 — A secretaria do campeonato

O kit tem **quatro** fichas (Bia, Caio, Duda e Enzo), e não seis.

| Cartão | O que a secretaria fez | O que respondeu |
|---|---|---|
| 1. Ver o arquivo | Mostrou as quatro. Nada mudou | "Aqui está" |
| 2. Ver só o time Azul | Separou Bia e Caio. Nada mudou | "Aqui está", com duas fichas |
| 3. Criar: Nina | Preencheu a ficha **5** | "Pronto: criei a ficha 5" |
| 4. Trocar um pedaço: ficha 2 | Riscou o 5 e escreveu 6 nos gols do Caio | "Aqui está", com a ficha do Caio |
| 5. Trocar tudo: ficha 3 | Rasgou a antiga e fez outra: Duda, Laranja, **posição vazia**, 2 gols | "Aqui está", com a ficha nova |
| 6. Apagar a ficha 4 | Tirou a ficha do Enzo | "Pronto, e não tenho nada para mostrar" |
| 7. Apagar a ficha 4 | Procurou e não achou | "Não temos essa ficha" |
| 8. Perguntar o que pode | Leu o quadro "O que dá para fazer" | "Ver e criar" |

1. **A posição.** O erro foi de quem escreveu o cartão: a secretaria fez o que foi pedido.
2. **O pedido é igual; o arquivo mudou.** Depois do cartão 6, a ficha 4 não existia mais.
3. **3, 4 e 5.** Ver, apagar e perguntar só precisam dizer **com quem**.

**Vai aparecer:** alguém da secretaria "ajuda" e escreve *Fixo* na ficha 3, porque estava na antiga. É o melhor momento da atividade: "o cartão dizia para trocar tudo. Quem mandou guardar a posição?". Um servidor não adivinha.

**Os nomes certos:** Ver → `GET` · Criar → `POST` · Trocar um pedaço → `PATCH` · Trocar tudo → `PUT` · Apagar → `DELETE` · Perguntar o que pode → `OPTIONS`.

## 3. AT03 — Ver, no Postman

| | O pedido | Código | O que voltou |
|---|---|---|---|
| 1 | A lista | 200 | **6** fichas |
| 2 | A ficha 2 | 200 | **Caio**, Azul, Pivô, 5 gols |
| 3 | A ficha 99 | **404** | "Não temos a ficha 99." |
| 4 | `?time=Azul` | 200 | **2**: Bia e Caio |
| 5 | `?posicao=Ala` | 200 | **3**: Bia, Iara e Léo |
| 6 | `?posicao=Ala&time=Verde` | 200 | **1**: Léo |
| 7 | `?time=Amarelo` | **200** | **0**: veio `[]` |

- `?` separa o endereço do filtro; `&` separa um filtro do outro. No item 6, a ordem dos dois não importa.
- **Item 3 e item 7.** No 3 pedimos **uma** ficha, que não existe. No 7 perguntamos **quem** joga no Amarelo, e a resposta é "ninguém". A pergunta estava certa.
- **8.** Funcionou. O navegador usa **`GET`**.

**Erros que você vai ver:**

| O que aparece | O que houve |
|---|---|
| 200 com as **seis** fichas no item 4 | O nome do filtro saiu errado (`tme`, `times`). A API ignora o que não conhece |
| `?time&=Azul` no endereço, e as seis fichas | `time` e `Azul` ficaram em **linhas diferentes** do Params |
| O filtro antigo volta sozinho | O clique caiu na lista de sugestões do endereço. **Esc** antes de clicar nas abas |
| 404 "Não temos o endereço /api/jogador." | Faltou o `s` |
| *Could not send request*, com `ECONNREFUSED` e **sem código** | A janela preta foi fechada. É a rodada 4 da lanchonete |
| `?time=Azul` no item 5 também | Não desmarcou o filtro anterior: vieram os Alas do Azul, só a Bia |

A janela do servidor ajuda a conferir de longe:

```text
  1 09:31:50  GET /api/jogadores                        200     mostrou 6 de 6
  2 09:31:50  GET /api/jogadores/2                      200     mostrou a ficha 2
  3 09:31:50  GET /api/jogadores/99                     404     nada mudou
  4 09:31:50  GET /api/jogadores?time=Azul              200     mostrou 2 de 6
  5 09:31:50  GET /api/jogadores?posicao=Ala            200     mostrou 3 de 6
  6 09:31:50  GET /api/jogadores?posicao=Ala&time=Verde 200     mostrou 1 de 6
  7 09:31:50  GET /api/jogadores?time=Amarelo           200     mostrou 0 de 6
```

## 4. AT04 — Criar, trocar e apagar

#### Parte A

Código **201** · Ficha **7** · Quem escolheu foi **o servidor** · A Gabi apareceu depois do F5.

```json
{
  "id": 7,
  "nome": "Gabi",
  "time": "Verde",
  "posicao": "Gol",
  "gols": 0
}
```

**Voltou 8 ou 9?** A dupla clicou mais de uma vez em Send: há duas Gabis. Está certo, e é o assunto da AT07. Na artilharia dá para ver.

**A Gabi veio com 0 gols, mas a dupla escreveu `"gol": 3`?** A API não conhece `gol` e não reclama quando os outros campos estão certos. Mostre: ela só lê o que combinou.

#### Parte B

| | Código | Como ficou |
|---|---|---|
| 1. `PATCH` na 1, com `{ "gols": 4 }` | 200 | Bia, Azul, Ala, **4** |
| 2. `PUT` na 5, com a ficha inteira | 200 | Iara, **Azul**, **Fixo**, 4 |
| 3. `PUT` na 5, com nome e gols | 200 | Iara, **vazio**, **vazio**, 5 |

4. **Ficaram vazios.** O `PUT` põe a ficha nova no lugar da antiga, e a nova veio sem time e sem posição. Na artilharia aparece "(vazio)".
5. O cartão **5**.
6. `PATCH` troca **só o que veio** (um pedaço). `PUT` troca **a ficha inteira**.
7. Os dois servem. Com `PUT`: a ficha inteira. Com `PATCH`: `{ "time": "Azul", "posicao": "Fixo" }`. **Aceite os dois** e pergunte qual manda menos dados.

> Na linha 3 veio **200**. A turma estranha: "deu certo, mas estragou". É a lição: o código diz que o **pedido** foi atendido, e não que a **ideia** era boa.

#### Parte C

| | Código | No corpo |
|---|---|---|
| 1. `DELETE` na 6 | **204** | Nada |
| 2. `DELETE` na 6, de novo | **404** | "Não temos a ficha 6." |
| 3. `GET` na 6 | **404** | "Não temos a ficha 6." |

4. A ficha não existe mais: não há o que mostrar.
5. Na lista: **GET, POST, OPTIONS**. Na ficha 1: **GET, PUT, PATCH, DELETE, OPTIONS**.
6. Um pedido só apagaria o campeonato inteiro, sem perguntar nada.

**Onde foi o dado:** o 5, no **caminho**; o Azul, na **query**; a ficha da Gabi, no **corpo**.

**As mensagens de erro, como a API escreve:**

| Código | Mensagem |
|---|---|
| 415 | O corpo não chegou como JSON. No Postman: Body, raw e, na lista ao lado, JSON. |
| 400 | O pedido chegou sem corpo. No Postman: Body, raw e JSON. |
| 400 | Falta o nome. Sem nome, não há ficha. |
| 400 | O valor do campo gols não serve. Os gols são um número inteiro, sem aspas; os outros campos são textos, com aspas. |
| 400 | O JSON do corpo tem um erro perto da linha 3. Confira chaves, aspas e vírgulas. |
| 400 | O corpo não tem nenhum campo da ficha: nome, time, posicao ou gols. |
| 400 | Os gols não podem ser menores que zero. |
| 405 | Este endereço não aceita DELETE. Ele aceita: GET, OPTIONS, POST. |

"Perto da linha 3" quer dizer: olhe a linha 3 **e a de cima**. Quem esqueceu a vírgula esqueceu na 2.

**As telas do Postman, para conferir de relance** (capturas de 27/12/2026):

| Pedido | Pedido |
|---|---|
| AT03, item 4: só o time Azul<br><img src="../img/tela_02_filtro.png" alt="GET com o filtro time igual a Azul: 200 e as fichas da Bia e do Caio" width="300"> | Parte A: criar a Gabi<br><img src="../img/tela_04_post.png" alt="POST com a ficha da Gabi: 201 Created e a ficha 7" width="300"> |
| Parte B, 1: um pedaço<br><img src="../img/tela_05_patch.png" alt="PATCH na ficha 1 com gols 4: 200 e a ficha da Bia, com os outros campos iguais" width="300"> | Parte B, 2: a ficha inteira<br><img src="../img/tela_06_put.png" alt="PUT na ficha 5 com os quatro campos: 200 e a ficha igual ao corpo" width="300"> |
| Parte C, 1: apagar<br><img src="../img/tela_08_delete.png" alt="DELETE na ficha 6: 204 No Content e o corpo em branco" width="300"> | Parte C, 2: apagar de novo<br><img src="../img/tela_09_delete_de_novo.png" alt="DELETE na ficha 6 outra vez: 404 e a mensagem Não temos a ficha 6" width="300"> |

## 5. AT05 — Dia de transferência

O arquivo pronto está em `Codigo/Pedidos_exemplo.http`.

| | Método | Endereço | Corpo | Código |
|---|---|---|---|---|
| a | `GET` | `?time=Verde` | Não | 200 (Duda e Léo) |
| b | `POST` | (nada) | A ficha inteira | 201 (ficha 7) |
| c | **`PATCH`** | `/2` | `{ "gols": 6 }` | 200 |
| d | **`PUT`** | `/3` | `{ "nome": "Duda", "time": "Laranja", "posicao": "Ala", "gols": 2 }` | 200 |
| e | **`DELETE`** | `/4` | Não | 204 |
| f | **`OPTIONS`** | (nada) | Não | 204, com *Allow*: GET, POST, OPTIONS |

**5.** Ficaram **6** fichas: **1, 2, 3, 5, 6 e 7**.

```text
  2 09:31:52  GET /api/jogadores?time=Verde             200     mostrou 2 de 6
  3 09:31:52  POST /api/jogadores                       201     criou a ficha 7
  4 09:31:52  PATCH /api/jogadores/2                    200     trocou só gols na ficha 2
  5 09:31:52  PUT /api/jogadores/3                      200     trocou a ficha 3 inteira
  6 09:31:52  DELETE /api/jogadores/4                   204     apagou a ficha 4
  7 09:31:52  OPTIONS /api/jogadores                    204     disse o que aceita
  8 09:31:52  GET /api/jogadores                        200     mostrou 6 de 6
```

**Outras respostas que valem:**

- **c com `PUT`** e a ficha inteira do Caio, com 6 gols: funciona. Devolva com a pergunta: "se alguém trocou o time do Caio um minuto antes, o que o seu pedido faz?". Peça para trocar por `PATCH`, porque a lista C1 pede um pedido de cada método.
- **d com `PATCH`** e todos os campos: também funciona. O enunciado diz "estava **toda** errada": é o caso do `PUT`.
- **`OPTIONS {{api}}/1`**: funciona, mas a notícia fala da **lista**.

| Item | Como conferir em um minuto |
|---|---|
| C1 e C2 | Leia o arquivo: seis métodos; no `PATCH`, só `gols`; no `PUT`, quatro campos |
| C3 | Peça para enviar um dos quatro na sua frente |
| C4 | Último pedido, ou a artilharia: Caio em primeiro, com 6; sem o Enzo; com a Nina |
| C5 | A segunda linha do arquivo e o repositório da dupla |

**Lista final diferente?** Quase sempre a dupla não ligou a API de novo, e as mudanças da AT04 continuam lá. Desligue, ligue e envie na ordem.

## 6. AT06 — Entrada, processamento e saída

| | Entrada | Processamento | Saída |
|---|---|---|---|
| 1. Quem joga no Roxo? | `GET /api/jogadores?time=Roxo`, sem corpo | Lê todas as fichas e separa as do Roxo. Não muda nada | 200 e uma lista com a ficha da **Iara** |
| 2. O Léo agora é Fixo | `PATCH /api/jogadores/6`, com `{ "posicao": "Fixo" }` | Acha a ficha 6 e troca só a posição | 200 e a ficha 6: Léo, Verde, **Fixo**, 2 gols |
| 3. Apagar a ficha 99 | `DELETE /api/jogadores/99`, sem corpo | Procura a 99 e não acha. Não muda nada | **404** e "Não temos a ficha 99." |

**4.** Fica assim: **Léo, time vazio, Fixo, 0 gols**. O `PUT` põe no lugar só o que veio.

```json
{
  "id": 6,
  "nome": "Léo",
  "time": "",
  "posicao": "Fixo",
  "gols": 0
}
```

**Como ler a folha (CT06).** Olhe por coluna, e não por linha:

| Coluna | Está pronto quando | O que costuma faltar |
|---|---|---|
| Entrada | Diz método **e** endereço; tem corpo só onde precisa | O número da ficha; corpo no `GET` |
| Processamento | Diz o que o **servidor** faz, com verbos: acha, separa, troca | "Manda para a API": isso é entrada |
| Saída | Diz código **e** o que volta | Só o código, ou "deu certo" |

Na notícia 3, muita gente escreve 204. Pergunte: "a ficha 99 existe?". Na 4, "os gols continuam 2" é o engano mais comum: aceite o time vazio como sinal de que a ideia do `PUT` está entendida e comente os gols.

## 7. AT07 — E se eu mandar duas vezes?

| O pedido | 1ª vez | 2ª vez | Mudou na 2ª? |
|---|---|---|---|
| b `POST` | 201 (ficha 7) | 201 (**ficha 8**) | **Sim:** há duas Ninas |
| c `PATCH` | 200 | 200 | Não: continua 6 |
| d `PUT` | 200 | 200 | Não: continua igual |
| e `DELETE` | 204 | **404** | Não: a ficha já tinha saído |

1. No **`POST`**. Duas Ninas.
2. Ganhou o **9**. O servidor não repete número: se repetisse, um pedido antigo para a ficha 8 cairia na pessoa errada.
3. Para ninguém pedir dois lanches sem querer: criar um pedido é um `POST`.

```text
  1 09:31:53  POST /api/jogadores                       201     criou a ficha 7
  2 09:31:53  POST /api/jogadores                       201     criou a ficha 8
```

## 8. AT08 — Apoio

**A.** `"Verde"` (com aspas) e `0` (sem aspas) · Endereço: `/api/jogadores` · **201, criado** · **O servidor**.

**B.** Mudaram **só os gols** · **Ficou igual ao corpo** · Time e posição **vazios** · Só um pedaço: `PATCH` · A ficha inteira: `PUT`.

**C.** Primeiro: **204, apagou** · Segundo: **404, não temos** · Allow: **GET, POST, OPTIONS** · Número no **caminho**, filtro na **query**, ficha no **corpo**.

## 9. BE-NP2a — O que as páginas oficiais dizem

Lido em **27/12/2026**. Use para conferir as fichas na Aula 17. **Os alunos vão ler outra data:** confira de novo antes.

#### A linha feita na aula (ASP.NET Core)

| O que comparar | O que a página oficial diz | Endereço |
|---|---|---|
| Linguagem | C\#. É o framework web da plataforma .NET | `learn.microsoft.com/pt-br/aspnet/core/overview` |

#### Suporte

| Framework | O que a página diz | Onde |
|---|---|---|
| ASP.NET Core | Segue o .NET. **.NET 10** (suporte longo, LTS): de 11/11/2025 a **14/11/2028**. **.NET 11** (suporte padrão, STS): de 10/11/2026 a 14/11/2028. LTS dura 3 anos; STS, 2 | Política de suporte do .NET |
| Django | **5.2 LTS**: até abril de 2028. 6.1: até dezembro de 2027. A próxima LTS, a **6.2**, está prevista para abril de 2027, com suporte até abril de 2030 | Página de download |
| Laravel | Cada versão: 18 meses de correções e **2 anos** de segurança. **13**: segurança até 17/03/2028 | *Release Notes* |
| Spring Boot | Versão atual: 4.2.1. A política promete **pelo menos 13 meses** de suporte aberto por versão menor. **A página não mostra datas** | Projeto e política de suporte |
| Rails | **8.1**: correções até 01/07/2027 e segurança até 10/10/2027 | *Maintenance* |

> **Em agosto de 2027 isto muda.** O Django 6.2 LTS já deve ter saído, e o Rails 8.1 já estará só com correções de segurança. O .NET costuma ter versão nova em novembro. Uma ficha com data diferente desta pode estar **mais certa** que o gabarito: vale o que a página diz no dia.

#### Windows e API

| Framework | Linguagem | Funciona em Windows | API em JSON |
|---|---|---|---|
| ASP.NET Core | C\# | Sim: Windows, Linux e macOS | Traz as *Minimal APIs*, feitas para isso |
| Django | Python (3.12 a 3.15) | Tem um guia oficial de instalação no Windows | Traz o `JsonResponse` |
| Laravel | PHP (8.3 a 8.6, na versão 13) | A página de instalação tem os passos para Windows | A página tem uma seção sobre usá-lo só como API |
| Spring Boot | Java (17 ou mais novo) | **Não informado** nas páginas lidas | Confira na página do projeto no dia |
| Rails | Ruby | O guia recomenda usar o **WSL**, um Linux dentro do Windows | Tem um modo só para API (`--api`) |

**Funcionar no computador de quem programa não é o mesmo que ter suporte num servidor Windows.** Se uma dupla perceber isso, guarde a observação: é um ótimo argumento para o parecer.

**Completo ou enxuto?** Django, Rails e Laravel trazem quase tudo e têm um jeito recomendado de fazer. ASP.NET Core e Spring Boot ficam no meio: dá para começar pequeno e ir somando peças. **Não há uma resposta só:** vale a justificativa tirada da página.

**Definição.** Aceite qualquer resposta com as duas ideias: é uma **base pronta** para construir programas; e, na biblioteca, **eu chamo** o código dela, enquanto o framework **chama o meu**.

| Item | Se faltar |
|---|---|
| N1 e N2 | Sem os mesmos critérios nas três, não há comparação. Complete na própria Aula 17 |
| N3 | Dado sem endereço não entra no parecer. Peça para achar de novo |
| N4 | Vídeo, blog ou assistente de IA como fonte: pergunte "quem **faz** esse framework diz isso onde?" |
| N5 | Texto copiado: "me conta com as suas palavras" |
| N6 | Retome a bola e o campeonato (Material Teórico, seção 12) |

## 10. Material Teórico, seção 14

1. `GET` ver · `POST` criar · `PATCH` trocar um pedaço · `PUT` trocar tudo · `DELETE` apagar · `OPTIONS` perguntar o que pode.
2. A ficha ainda não existe, e quem dá o número é o servidor. O pedido vai para a lista.
3. Na **query**. Exemplo: `/api/jogos?tipo=corrida`.
4. `PATCH`, com `{ "time": "Verde" }` (ou outro time).
5. De quem mandou. O `PUT` troca a ficha inteira, e ela chegou pela metade.
6. Não. 204 quer dizer "deu certo, e não tenho nada para mostrar".
7. Na primeira, pedi **uma** ficha que não existe. Na segunda, perguntei quem joga no Amarelo, e a resposta é "ninguém".
8. Se, em **Body** e **raw**, a lista ao lado está em **JSON**.
9. Entrada: `DELETE /api/jogadores/4`, sem corpo. Processamento: acha a ficha 4 e apaga. Saída: 204, sem corpo.
10. `POST`. Podem chegar dois pedidos iguais, e a pessoa paga duas vezes.
11. Na biblioteca, o meu código chama o dela. O framework chama o meu código.
