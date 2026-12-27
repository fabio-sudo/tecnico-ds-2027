# Gabarito — Aula 16 (BE-A016) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As respostas e as telas abaixo são **reais**. A API foi compilada e executada em 27/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_be_a016.py testar`). Os pedidos também foram enviados pelo Insomnia 13.5.0, sem conta.
>
> - **O prefixo `/api` pode faltar no papel.** No Insomnia, ele é obrigatório.
> - Aceite outras palavras nas frases. O que não pode faltar é a ideia: **a coisa no endereço, a ação no método**.

---

## 1. AT01 — O que este endereço faz?

| | O pedido | O que faz | A nota costuma ser |
|---|---|---|---|
| a | `GET /times` | Mostra todos os times | 5 |
| b | `GET /times/2` | Mostra o time 2 | 4 ou 5 |
| c | `GET /pg7?x=2&t=1` | Ninguém sabe | 1 |
| d | `GET /apagarFoto?n=8` | Apaga a foto 8, com um simples clique | 5, mas perigoso |
| e | `GET /musicas?estilo=samba` | Mostra só os sambas | 5 |
| f | `POST /listar` | Lista... o quê? E por que `POST`? | 1 ou 2 |

**2.** O **d**: clicar no link já apaga. Aceite também o **c**: "não sei o que vai acontecer".

**3.** No **d** (`GET` mostra, e o endereço manda apagar) e no **f** (`POST` cria, e o endereço manda listar). Um dos dois basta.

**4.** Usam nomes de **coisas** conhecidas. Não entregue a palavra "recurso" ainda.

## 2. AT02 — Monte o pedido

| | Método | Endereço, depois de `/api` | Leva corpo? |
|---|---|---|---|
| 1 | `GET` | `/times` | Não |
| 2 | `GET` | `/times/2` | Não |
| 3 | `GET` | `/times/2/jogadores` | Não |
| 4 | `GET` | `/jogadores?posicao=Gol` | Não |
| 5 | `POST` | `/jogadores` | Sim |
| 6 | `PATCH` | `/jogadores/5` | Sim |
| 7 | `PUT` | `/jogadores/5` | Sim |
| 8 | `DELETE` | `/jogadores/5` | Não |

- **O mesmo endereço:** 6, 7 e 8. Muda só o **método**.
- **Os cartões pretos:** `/listar`, `/apagar`, `/novo`, `/mudar`, `/goleiros` e `/time2`. Quatro têm uma **ação**. Os outros dois têm o **filtro** ou o **número** colado no nome.

| O que o grupo monta | Pergunte |
|---|---|
| `DELETE` + `/apagar` + `/5` | "O método já não disse isso?" |
| `GET` + `/goleiros` | "E se eu quiser só os alas? Vamos criar outro cartão?" |
| `GET` + `/jogadores` + `/2` na missão 3 | "Isso é o jogador 2 ou são os jogadores do time 2?" |
| `POST` + `/jogadores/7` na missão 5 | "Quem escolhe o número da ficha nova?" |
| `/jogadores?time=2` na missão 3 | Também é um bom endereço. Peça a outra forma, com os cartões |

## 3. AT03 — A tabela de rotas corrigida

| | A API antiga | O pedido certo | Código |
|---|---|---|---|
| 1 | `GET /antiga/listarTimes` | `GET /api/times` | 200 |
| 2 | `GET /antiga/time?numero=1` | `GET /api/times/1` | 200 |
| 3 | `GET /antiga/jogadoresDoTime1` | `GET /api/times/1/jogadores` | 200 |
| 4 | `GET /antiga/buscarGoleiros` | `GET /api/jogadores?posicao=Gol` | 200 |
| 5 | `POST /antiga/salvarJogador` | `POST /api/jogadores` | **201** |
| 6 | `GET /antiga/mudarPosicao?...` | `PATCH /api/jogadores/3`, com o corpo **b** | 200 |
| 7 | `GET /antiga/apagarJogador?numero=4` | `DELETE /api/jogadores/4` | **204** |
| 8 | `GET /antiga/timesEmXml` | `GET /api/times`, com `Accept: application/xml` | 200 |

A janela preta, com os oito pedidos certos e, no fim, os enganos mais comuns:

```text
  1 14:52:37  GET /api/times                                    200     listou os times
  2 14:52:37  GET /api/times/1                                  200     mostrou o time 1
  3 14:52:37  GET /api/times/1/jogadores                        200     listou os jogadores do time 1
  4 14:52:37  GET /api/jogadores?posicao=Gol                    200     listou 1 de 6 fichas
  5 14:52:37  POST /api/jogadores                               201     criou a ficha 7
  6 14:52:37  PATCH /api/jogadores/3                            200     trocou só posicao na ficha 3
  7 14:52:37  DELETE /api/jogadores/4                           204     apagou a ficha 4
  8 14:52:37  GET /api/times                                    200     listou os times, em XML
 11 14:52:37  GET /api/times/99                                 404     nada mudou
 12 14:52:37  GET /api/time/1                                   404     nada mudou
 13 14:52:37  GET /api/listarTimes                              404     nada mudou
 14 14:52:37  GET /api/times?numero=1                           400     nada mudou
 16 14:52:37  POST /api/jogadores/2                             405     nada mudou
```

**Conversem:**

1. Sumiram: *listar*, *buscar*, *salvar*, *mudar*, *apagar*. A ação foi para o **método**. No item 8, "em XML" foi para a **etiqueta**.
2. A etiqueta **`Accept`**.
3. `GET /api/jogadores?time=Azul`.
4. A porta **antiga** responde **200**, com `"erro": "Não temos o time 99."` no corpo. A **nova** responde **404**, com o mesmo corpo. A nova diz a verdade no código. Importa porque o programa olha **primeiro o código**: com 200, ele acha que deu certo e tenta mostrar um time que não existe.
5. O jogador 4 é apagado na hora, sem pergunta. E pode ser apagado mesmo que **ninguém** clique: muitos aplicativos de mensagem abrem o link para mostrar a miniatura.
6. Pessoal. Uma boa resposta traz um exemplo: "`/jogadores/4` é o jogador; `GET` mostra e `DELETE` apaga".

**Erros que você vai ver:**

| O que aparece | O que houve |
|---|---|
| 404 "Não temos o endereço /api/time/1..." | Escreveu no singular |
| 404 "Não temos o endereço /api/listarTimes..." | A ação continua no endereço |
| 400 "Não existe o filtro numero neste endereço..." | Usou `?numero=1` no lugar da barra. A própria API dá a pista |
| 405 "Este endereço não aceita POST. Ele aceita: DELETE, GET, PATCH, PUT." | Trocou só o endereço, e o método ficou o antigo |
| 200 com `[]` no item 4 | Escreveu `posicao=Goleiro`. A lista veio vazia: o pedido deu certo e não achou ninguém |
| 200 com a lista de fichas, no item 5 | O método ficou em `GET` |
| 404 no item 7 | A ficha 4 já foi apagada, pela porta antiga ou num teste anterior. Ligar de novo resolve |
| O item 8 volta em JSON | O `Accept` está desligado ou escrito como `xml`, sem `application/` |
| *Couldn't connect to server* | A janela preta foi fechada |

<img src="../img/tela_05_singular_404.png" alt="O Insomnia com o pedido GET /api/time/1 e a resposta 404: não temos o endereço /api/time/1; as coisas daqui são times e jogadores" width="520">

## 4. AT04 — O mesmo time, em duas roupas

#### Parte A

| O dado | Em JSON | Em XML |
|---|---|---|
| O número | `"id": 1` | `id="1"`, dentro da tag `<time>` |
| O nome | `"nome": "Azul"` | `<nome>Azul</nome>` |
| Os pontos | `"pontos": 6` | `<pontos>6</pontos>` |
| Se está inscrito | `"inscrito": true` | `<inscrito>true</inscrito>` |
| As duas cores | `"cores": ["azul", "branco"]` | `<cores><cor>azul</cor><cor>branco</cor></cores>` |
| O tamanho | **118 B** | **201 B** |

<img src="../img/duas_roupas_do_time.png" alt="O time Azul em JSON e em XML, com a mesma cor para o mesmo dado" width="560">

#### Parte B

1. No **JSON**. O texto tem aspas, e o número não tem. No XML, os dois são texto dentro de uma tag.
2. JSON: **1**. XML: **2**, ao abrir e ao fechar. É por isso que o XML ocupa mais (**640 B** contra **840 B**, com as seis fichas do começo).
3. `<jogadores>`.
4. **Quem pediu**, com o `Accept`. Se o servidor não soubesse XML, ele mandaria o que sabe ou responderia com um código 4. Aceite "daria erro".
5. **XML**. A tag de fora é `<Project>`.
6. Placar no celular: **JSON** (menor, pronto para o aplicativo). Sistema do governo: **XML** (é o que ele recebe; não há escolha). Arquivo do projeto: **XML** (é o que o Visual Studio lê).

| O que aparece | O que houve |
|---|---|
| O tamanho não aparece | A janela do Insomnia está estreita. Alargue ou recolha a lista da esquerda |
| O XML volta com **840 B** e outra dupla tem mais | Eles criaram ou apagaram fichas na AT03. Está certo |
| O XML do `.csproj` tem letras maiúsculas | Está certo: quem criou aquele XML escolheu assim |

## 5. AT05 — Conserte o XML

#### Parte A

| Arquivo | O que a API disse | Regra | O conserto |
|---|---|---|---|
| `ficha_1` (Teca) | "A tag &lt;time&gt; abriu na linha 4 e não fechou." | **2** | `<time>Verde</time>` |
| `ficha_2` (Rui) | "Linha 3: abriu &lt;nome&gt; e fechou &lt;/Nome&gt;. No XML, maiúscula e minúscula são diferentes." | **3** | `</nome>` |
| `ficha_3` (Nina) | "Linha 5: há um & solto. No XML, ele se escreve &amp;amp;." | **4** | `Ala &amp; Pivô` |
| `ficha_4` (Davi e Malu) | "Linha 8: começou outra tag de fora. Um XML tem uma só, que abraça todo o resto." | **1** | Uma tag `<jogadores>` em volta das duas |

Os quatro arquivos consertados estão em `Codigo/`. A ficha 4 cria **duas** fichas de uma vez.

- **Alguém mandou as duas pessoas da ficha 4 em dois pedidos?** Também funciona e voltou 201 duas vezes. Peça que contem como fariam com 500 fichas.
- **A resposta da Nina mostra `Ala & Pivô`, sem o `amp;`.** Está certo: a escrita especial é só do XML.
- **O Insomnia pintou uma tag de vermelho antes do Send?** Acontece na ficha 1: ele viu um `</jogador>` fora de hora. Também conhece as regras.

#### Parte B

```xml
<?xml version="1.0" encoding="utf-8"?>
<jogador>
  <nome>Vivi</nome>
  <time>Roxo</time>
  <posicao>Gol</posicao>
  <gols>1</gols>
</jogador>
```

A primeira linha pode faltar. A ordem das tags de dentro pode mudar.

1. **201**. O número depende de quantas fichas a dupla já criou. **12** é o mais comum, sem a Gabi da AT03. Com ela, 13.
2. O `Accept` da AT04 está desligado. Sem ele, a API manda JSON. **Mandar** num formato não obriga a **receber** nele.
3. Código **400**, com a mensagem:

```json
{
  "erro": "A tag <gols> traz \"um\", e isso não é um número inteiro."
}
```

4. **Não** quebra nenhuma. Quem percebeu foi o **programa**.

| O que aparece | O que houve |
|---|---|
| "A tag de fora é &lt;ficha&gt;. Aqui ela deve ser &lt;jogador&gt;..." | O XML está certo. O **combinado** com esta API é outro. Boa conversa |
| "O texto acabou, e ainda há tag aberta." | Falta o `</jogador>` |
| "O XML tem um erro na linha 1..." | Colou o JSON com Body em XML, ou o contrário |
| 415 | Body ficou em *Plain Text* |
| "Falta o nome. Sem nome, não há ficha." | Escreveu `<Nome>` nas duas pontas: bem escrito, mas outra tag |

## 6. AT06 — As rotas da oficina

**1.**

| O rascunho | Método e endereço | O que entra | O que sai |
|---|---|---|---|
| `GET /verOrdens` | `GET /ordens` | Nada | 200 e a lista de ordens |
| `GET /ordensDaMaquina8` | `GET /equipamentos/8/ordens` **ou** `GET /ordens?equipamento=8` | O número 8, no caminho **ou** no filtro | 200 e as ordens desse equipamento |
| `GET /fecharOrdem?n=12` | `PATCH /ordens/12` | O número 12, no caminho, e o corpo `{ "situacao": "Concluída" }` | 200 e a ordem mudada. 404 se não houver a 12 |
| `POST /excluirOrdem/15` | `DELETE /ordens/15` | O número 15, no caminho | 204, sem corpo. 404 se não houver a 15 |

- Aceite `/api` na frente e `maquinas` no lugar de `equipamentos`.
- O nome do dado no corpo é livre: `status`, `situacao`, `concluida: true`.
- **`PUT /ordens/12`** só está certo se a pessoa escrever que manda a ordem **inteira**.

**2.** Uma forma:

```xml
<ordem id="12">
  <equipamento>PRENSA-08</equipamento>
  <horas>3</horas>
  <pecas>
    <peca>correia</peca>
    <peca>rolamento</peca>
  </pecas>
</ordem>
```

Aceite `<id>12</id>`, e aceite duas tags `<peca>` soltas, sem a `<pecas>` em volta. Não aceite `<pecas>correia, rolamento</pecas>`: viraram um texto só.

**3.** Diferenças reais: tags × chaves; o XML repete o nome; o número sem aspas no JSON; o tamanho; o jeito de escrever a lista. Usos: aplicativo do técnico em **JSON**; nota fiscal ou sistema antigo do fornecedor em **XML**.

| O que aparece | O que quer dizer | O que fazer |
|---|---|---|
| `GET /ordens/fechar/12` | Mudou a ordem das palavras, e a ação continuou | "Quem diz a ação?" Volte ao tabuleiro da AT02 |
| `DELETE /ordem?n=15` | Entendeu o método. Falta o caminho | "É **uma** ou são **algumas**?" |
| "Entra: nada" na linha do `PATCH` | Não separou o endereço do dado novo | "Concluída está escrita onde?" |
| "Sai: concluída" | Confunde a saída com a ação | "O que você veria no Insomnia?" |
| XML com `<id=12>` | Mistura JSON e XML | Mostre `<time id="1">` da AT04 |
| "XML é mais seguro" ou "JSON é mais novo, então é melhor" | Repete opinião ouvida | "O que você **viu** hoje?" |

## 7. AT07 — A carta do serviço antigo

**2.** `<soap:Envelope>`, `<soap:Body>` e **`BuscarTime`**.

**3.** Não. Não (`POST` sempre). Está **dentro do corpo**, em XML.

**4.** Não mudou.

**5.**

| Para ver o time 1 | REST | SOAP |
|---|---|---|
| O método | `GET` | `POST` |
| O endereço | `/api/times/1` | `/servico` |
| O corpo do pedido | Vazio | Cheio: o envelope |
| Onde está a ação | No método | Dentro da carta |

**6.** Código **500**. Pela regra, seria a vez de quem cuida do servidor. De verdade, é de **quem pediu**: o time 99 não existe. A própria carta de volta diz isso, em `soap:Client`:

```text
<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <soap:Fault>
      <faultcode>soap:Client</faultcode>
      <faultstring>Não temos o time 99.</faultstring>
    </soap:Fault>
  </soap:Body>
</soap:Envelope>
```

**7.** O código deixa de dizer de quem é a vez. É preciso abrir a carta sempre.

> **Para você:** o SOAP 1.1 (nota do W3C, de 2000, seção 6.2) manda responder 500 a qualquer erro no processamento. A versão 1.2, mais nova, já responde 400 quando o erro é de quem pediu.

## 8. AT08 — Apoio

| Item | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Opção certa | 1ª | 2ª | 1ª | 1ª | 2ª | 1ª | 2ª | 2ª |
| Código | 200 | 200 | 200 | 200 | 201 | 200 | 204 | 200 |

O endereço diz a **coisa**. O método diz a **ação** · Um time: no **caminho** · Só alguns: depois do **`?`**.

## 9. Material Teórico, seção 14

1. O site responde para uma pessoa ver. O *web service* responde para um programa usar.
2. A ação está no endereço, e um `GET` está apagando.
3. `DELETE /comentarios/3`.
4. `GET /jogos/7/comentarios` e `GET /jogos?estilo=luta`.
5. No primeiro, falta a coisa. No segundo, a lista existe e veio vazia.
6. É preciso criar um endereço novo para cada jogo.
7. O `Accept`.
8. Regra 3: abriu `<titulo>` e fechou `</Titulo>`.
9. Regra 4: o `&` se escreve `&amp;`.
10. É bem escrito. O programa vai reclamar quando tentar usar como número.
11. Manda XML. Quem recebe decide o que sabe ler.
12. No SOAP, dentro do envelope. No REST, no método.
