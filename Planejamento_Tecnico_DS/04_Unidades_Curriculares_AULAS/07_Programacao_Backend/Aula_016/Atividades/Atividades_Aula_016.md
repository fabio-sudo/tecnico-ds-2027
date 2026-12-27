# Aula 16 — Caderno de atividades

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Hoje **não se digita C\#**: a API do campeonato vem pronta, com **duas portas**. A antiga tem endereços mal desenhados. A nova está certa, mas ninguém recebe a lista dos endereços dela: vocês é que vão descobrir. Crie a pasta `BE\Aula16`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Aquecimento: o que este endereço faz? | Individual | 12 min | E1 |
| AT02 | Monte o pedido | Grupo de três ou quatro | 20 min | E2 |
| AT03 | Conserte os endereços | Em dupla | 42 min | E3 |
| AT04 | O mesmo time, em duas roupas | Em dupla | 30 min | E4 |
| AT05 | Conserte o XML | Em dupla | 32 min | E5 |
| AT06 | As rotas da oficina | Individual | 30 min | E6 |
| AT07 | Complementar: a carta do serviço antigo | Individual | 20 min | Para quem terminar antes |
| AT08 | Apoio: a AT03 com pistas | Em dupla | 42 min | No lugar da AT03, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT03_DuasPortas`, usado da AT03 à AT08. Dentro dele, a pasta `Fichas` tem os arquivos da AT05 e da AT07;
- em papel: o `Kit_Monte_o_Pedido_AT02`, um por grupo.

**Traga de casa:** o seu quadro de consulta da Aula 15.

<div style="break-before: page"></div>

## AT01 — Aquecimento: o que este endereço faz?

Nome: ______________________________________

- **Contextualização:** um endereço bem escolhido se explica sozinho. Um mal escolhido obriga a perguntar. Você vai ler seis, de sites diferentes, sem ajuda.
- **Objetivo:** dizer o que um pedido faz só pela leitura e perceber quando o endereço esconde ou engana.
- **Tempo estimado:** 12 min (8 para responder, 4 para conferir).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** as Aulas 14 e 15. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota. Cada palpite tem um motivo.
- **Evidências esperadas:** a tabela e as três respostas.

**1.** O que você acha que volta? Dê uma nota de 1 a 5: 5 é "entendi na hora".

| | O pedido | O&nbsp;que&nbsp;eu&nbsp;acho&nbsp;que&nbsp;faz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Nota |
|---|---|---|---|
| a | `GET /times` | | |
| b | `GET /times/2` | | |
| c | `GET /pg7?x=2&t=1` | | |
| d | `GET /apagarFoto?n=8` | | |
| e | `GET /musicas?estilo=samba` | | |
| f | `POST /listar` | | |

**2.** Em qual desses você teria **medo** de clicar? Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3.** Em qual deles o método e o endereço **não combinam**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4.** O que os endereços com nota 5 têm em comum? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — Monte o pedido

Grupo: ____________________________________________________________

- **Contextualização:** a secretaria do campeonato precisa de oito coisas. O grupo monta cada pedido na mesa, com cartões, antes de ir ao computador.
- **Objetivo:** montar pedidos no estilo REST e descobrir onde fica a ação.
- **Tempo estimado:** 20 min (recortar 3, montar 12, conferir 5).
- **Recursos:** o `Kit_Monte_o_Pedido_AT02` (3 folhas por grupo) e tesoura.
- **Conhecimentos envolvidos:** 2.2 REST; 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** os métodos da Aula 14. **Entregáveis:** esta folha, uma por grupo.
- **Critérios de avaliação:** formativa, sem nota. O grupo lê o pedido montado em voz alta.
- **Evidências esperadas:** os oito pedidos e a resposta sobre os cartões pretos.

Uma missão de cada vez. Montou? Leia em voz alta e copie aqui. **Nem toda casa do tabuleiro é usada.**

| | A missão | Método | O&nbsp;endereço&nbsp;que&nbsp;vem&nbsp;depois&nbsp;de&nbsp;`/api`&nbsp;&nbsp;&nbsp;&nbsp; | Leva&nbsp;corpo? |
|---|---|---|---|---|
| 1 | Mostre todos os times | | | |
| 2 | Mostre só o time 2 | | | |
| 3 | Mostre os jogadores do time 2 | | | |
| 4 | Mostre só quem joga no gol, em todo o campeonato | | | |
| 5 | Inscreva um jogador novo | | | |
| 6 | O jogador 5 mudou de posição. Mude só isso | | | |
| 7 | A ficha do jogador 5 veio errada. Troque inteira | | | |
| 8 | O jogador 5 saiu do campeonato | | | |

- Três missões ficaram com **o mesmo endereço**. Quais? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O que muda entre elas? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Separem os cartões **pretos** que ninguém usou. O que eles têm em comum? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — Conserte os endereços

Dupla: ______________________________ e ______________________________

- **Contextualização:** a API antiga do campeonato funciona, mas ninguém entende os endereços dela. A nova já está no ar, na mesma máquina. Faltou alguém escrever a tabela que leva de uma à outra. São vocês.
- **Objetivo:** corrigir oito endereços e provar, no Insomnia, que o corrigido faz o mesmo trabalho.
- **Tempo estimado:** 42 min (preparar 4, consertar 28, conferência 10).
- **Recursos:** o projeto `AT03_DuasPortas`; Visual Studio; navegador; Insomnia, sem conta; o quadro de consulta da Aula 15.
- **Conhecimentos envolvidos:** 2 *Web services*; 2.2 REST; 2.2.1 Recursos; 2.2.2 Semântica da URL REST (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** a AT02. **Entregáveis:** a **tabela de rotas corrigida**.
- **Critérios de avaliação:** formativa. O endereço corrigido é escrito **antes** do teste. Nenhum endereço corrigido tem uma ação dentro.
- **Evidências esperadas:** os oito pedidos corrigidos, com o código que voltou.

#### Preparar (4 min)

1. Copiem `AT03_DuasPortas` para `BE\Aula16`. Abram o `.csproj` no Visual Studio e executem com **Ctrl + F5**. A janela preta é o servidor: **não fechem**.
2. O navegador abre sozinho a lista de endereços da **API antiga**. **Não cliquem nos itens 6 e 7.**
3. Abram o Insomnia: *Continue*, *Use local Scratch Pad*, **+ Create** e *HTTP Request*, como na Aula 15.

#### Como consertar (28 min)

- **Vejam** o que o antigo faz: cliquem nele, na página, ou peçam no Insomnia.
- **Escrevam** o corrigido na tabela. Ele começa com `localhost:5080/api`.
- **Testem** o corrigido no Insomnia. Voltou a mesma coisa? Anotem o código.
- **Não voltou?** Leiam o corpo da resposta: a API nova explica o que estranhou.

<div style="break-before: page"></div>

#### A tabela de rotas corrigida

| | O que faz | A API antiga | Método&nbsp;certo | O&nbsp;endereço&nbsp;certo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Código |
|---|---|---|---|---|---|
| 1 | Mostra os times | `GET /antiga/listarTimes` | <br><br> | | |
| 2 | Mostra o time 1 | `GET /antiga/time?numero=1` | <br><br> | | |
| 3 | Mostra os jogadores do time 1 | `GET /antiga/jogadoresDoTime1` | <br><br> | | |
| 4 | Mostra quem joga no gol | `GET /antiga/buscarGoleiros` | <br><br> | | |
| 5 | Cria um jogador (corpo **a**) | `POST /antiga/salvarJogador` | <br><br> | | |
| 6 | Muda a posição do jogador 3 para Ala (corpo **b**) | `GET /antiga/mudarPosicao?jogador=3&posicao=Ala`<br>**Não peçam este.** Testem só o certo | <br><br> | | |
| 7 | Apaga o jogador 4 | `GET /antiga/apagarJogador?numero=4`<br>**Não peçam este.** Testem só o certo | <br><br> | | |
| 8 | Mostra os times, em XML | `GET /antiga/timesEmXml`<br>Pista: a Aula 15 tem uma etiqueta para isso | <br><br> | | |

**Corpo a**, no item 5, em Body, JSON:

```csharp
{ "nome": "Gabi", "time": "Verde", "posicao": "Gol", "gols": 0 }
```

**Corpo b**, no item 6, só no pedido certo:

```csharp
{ "posicao": "Ala" }
```

<div style="break-before: page"></div>

#### Conversem (e escrevam)

1. Que palavras **sumiram** dos endereços? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Para onde a ação foi? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Os itens 1 e 8 ficaram com o mesmo endereço. O que muda no pedido? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. O item 3 tem **duas** respostas certas. Achem a outra: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Peçam um time que não existe, o **99**, nas duas portas:

| | O código | O corpo da resposta&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| `GET /antiga/time?numero=99` | | |
| `GET /api/times/99` | | |

Qual das duas portas diz a verdade já no código? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por que isso importa para um programa?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. O item 7 antigo é um link comum. O que acontece se alguém colar esse link no grupo da turma e uma pessoa curiosa clicar?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

6. Expliquem com as palavras de vocês: **o endereço diz a coisa; o método diz a ação.**

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT04 — O mesmo time, em duas roupas

Dupla: ______________________________ e ______________________________

- **Contextualização:** o último item da AT03 voltou numa escrita diferente. É o **XML**, mais velho que o JSON e ainda muito usado. O time é o mesmo. Só muda a roupa.
- **Objetivo:** ler o mesmo dado em JSON e em XML e comparar os dois.
- **Tempo estimado:** 30 min (20 em dupla, 10 de conferência).
- **Recursos:** a API ligada; Insomnia; Visual Studio.
- **Conhecimentos envolvidos:** 2.3 Padrão JSON; 2.4 XML; 2.4.1 Sintaxe básica; 2.4.2 Tipos de dados; 2.4.3 Formatação (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** a AT03 e o `Accept` da Aula 15. **Entregáveis:** a **comparação JSON × XML**.
- **Critérios de avaliação:** formativa, sem nota. A dupla copia da resposta, sem adivinhar.
- **Evidências esperadas:** a tabela da Parte A e as respostas da Parte B.

#### Parte A — Lado a lado (10 min)

Peçam `GET localhost:5080/api/times/1`. Depois, o mesmo pedido em XML: aba **Headers** (1), a etiqueta `Accept` com `application/xml` (2) e **Send** (3). O tamanho aparece ao lado do código (4). *B* é *byte*: aqui, quase uma letra.

<img src="img/tela_01_pedir_xml.png" alt="O Insomnia com quatro marcas: 1, a aba Headers do pedido; 2, a linha Accept com application/xml; 3, o botão Send; 4, o tamanho da resposta. O corpo da resposta está desfocado" width="560">

<div style="break-before: page"></div>

Copiem **como está escrito** em cada um:

| O dado | Em JSON&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Em XML&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| O número do time | <br><br> | |
| O nome | <br><br> | |
| Os pontos | <br><br> | |
| Se está inscrito | <br><br> | |
| As duas cores | <br><br><br> | |
| O tamanho, em B | <br><br> | |

#### Parte B — O que muda (10 min)

1. Tapem os nomes dos dados com o dedo. Em qual dos dois ainda dá para saber que 6 é **número** e Azul é **texto**? \_\_\_\_\_\_\_\_\_\_\_\_ Como? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Peçam `GET /api/jogadores` nos dois formatos. Na ficha da Bia, quantas vezes a palavra `nome` aparece?&nbsp;&nbsp; JSON: \_\_\_\_\_\_ XML: \_\_\_\_\_\_
3. No XML das fichas, qual é a tag **de fora**, a que abraça todas as outras? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Quem escolheu o formato: quem pediu ou o servidor? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E se o servidor não soubesse XML? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. No Visual Studio, deem **dois cliques no nome do projeto**, no Gerenciador de Soluções. O arquivo que abre é JSON ou XML? \_\_\_\_\_\_\_\_ Qual é a tag de fora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Que formato vocês usariam? Marquem e digam por quê, em poucas palavras.

| A situação | JSON | XML | Porque...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| O placar no aplicativo do celular | | | |
| Um sistema do governo que só recebe XML | | | |
| O arquivo do projeto, que o Visual Studio lê | | | |

<div style="break-before: page"></div>

## AT05 — Conserte o XML

Dupla: ______________________________ e ______________________________

- **Contextualização:** quatro fichas de inscrição chegaram em XML. Cada uma tem **um erro só**, e a API recusa todas. Ela diz onde está o problema.
- **Objetivo:** usar as quatro regras do XML para consertar as fichas e escrever uma sem ajuda.
- **Tempo estimado:** 32 min (Parte A 14, Parte B 10, conferência 8).
- **Recursos:** a API ligada; os arquivos `ficha_1.xml` a `ficha_4.xml`, da pasta `Fichas` do projeto; Visual Studio; Insomnia.
- **Conhecimentos envolvidos:** 2.4 XML; 2.4.1 Sintaxe básica; 2.4.2 Tipos de dados; 2.4.3 Formatação (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT04. **Entregáveis:** a tabela e o XML escrito pela dupla.
- **Critérios de avaliação:** formativa, sem nota. A mensagem da API é lida **antes** de mexer no texto.
- **Evidências esperadas:** quatro códigos 201 e a ficha da Vivi.

> **As quatro regras do XML**
>
> **1.** Uma tag de fora abraça todas as outras. Só uma. **2.** Toda tag que abre, fecha. **3.** Maiúscula e minúscula são diferentes. **4.** Os sinais `&` e `<`, dentro de um texto, se escrevem `&amp;` e `&lt;`.

#### Parte A — Quatro fichas, quatro erros (14 min)

1. No Insomnia: método **POST**, endereço `localhost:5080/api/jogadores`. Desliguem o `Accept` da AT04.
2. Aba **Body** (1), a lista ao lado, e **XML** (2).

<img src="img/tela_02_corpo_xml.png" alt="A aba Body do Insomnia, com duas marcas: 1, a aba Body; 2, a opção XML na lista de formatos" width="300">

<div style="break-before: page"></div>

3. Abram a ficha no Visual Studio, copiem tudo e colem no Insomnia. Mandem **com o erro**. Leiam a resposta. Consertem no Insomnia e mandem de novo, até voltar **201**.

| O arquivo | O que a API disse&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | A regra (1 a 4) | Voltou 201? |
|---|---|---|---|
| `ficha_1.xml` | <br><br> | | |
| `ficha_2.xml` | <br><br> | | |
| `ficha_3.xml` | <br><br> | | |
| `ficha_4.xml` (são duas pessoas) | <br><br> | | |

#### Parte B — Agora, do zero (10 min)

Escrevam **em XML** esta ficha. Primeiro no papel. Depois, mandem para a API.

```csharp
{ "nome": "Vivi", "time": "Roxo", "posicao": "Gol", "gols": 1 }
```

| A ficha da Vivi, em XML |
|---|
| <br><br><br><br><br><br><br><br><br><br> |

1. Código que voltou: \_\_\_\_\_\_\_\_ O número da ficha dela: \_\_\_\_\_\_\_\_
2. Vocês mandaram XML, e a resposta voltou em JSON. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Troquem `<gols>1</gols>` por `<gols>um</gols>` e mandem. O que a API disse? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. O XML com "um" quebra alguma das quatro regras? \_\_\_\_\_\_\_\_ Então, quem percebeu que "um" não é número: o XML ou o **programa**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT06 — As rotas da oficina

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** a Metalúrgica Horizonte tem um rascunho dos endereços da futura API de ordens de serviço. Alguém escreveu como na API antiga. Na SA4, essa API vai ser **sua**.
- **Objetivo:** corrigir as rotas, dizer o que entra e o que sai de cada uma e escrever a mesma ordem em XML.
- **Tempo estimado:** 30 min (24 sozinho, 6 de conferência).
- **Recursos:** as suas folhas de hoje e o quadro de consulta da Aula 15. Computador fechado.
- **Conhecimentos envolvidos:** 2.2.1 Recursos; 2.2.2 Semântica da URL REST; 2.3 Padrão JSON; 2.4 XML e 2.4.1 a 2.4.3 (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** as AT03 a AT05. **Entregáveis:** esta folha, dos dois lados.
- **Critérios de avaliação:** formativa. Lista R1 a R5, no verso.
- **Evidências esperadas:** a **tabela de rotas corrigida** e a **comparação JSON × XML**.

**1. Corrija as rotas.** O sistema tem duas coisas: **ordens** e **equipamentos**.

| O rascunho | Método e endereço certos&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | O que **entra**<br>(caminho, filtro ou corpo) | O que **sai**<br>(código e dado) |
|---|---|---|---|
| Mostra todas as ordens:<br>`GET /verOrdens` | <br><br><br> | | |
| Mostra as ordens do equipamento 8:<br>`GET /ordensDaMaquina8` | <br><br><br> | | |
| Muda a ordem 12 para Concluída:<br>`GET /fecharOrdem?n=12` | <br><br><br> | | |
| Apaga a ordem 15, aberta por engano:<br>`POST /excluirOrdem/15` | <br><br><br> | | |

<div style="break-before: page"></div>

**2. A mesma ordem, em XML.** Escreva ao lado. O número pode ficar numa tag ou num atributo.

| Em JSON&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Em XML&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| <code>{</code><br><code>&nbsp;&nbsp;"id": 12,</code><br><code>&nbsp;&nbsp;"equipamento": "PRENSA-08",</code><br><code>&nbsp;&nbsp;"horas": 3,</code><br><code>&nbsp;&nbsp;"pecas": [</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;"correia",</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;"rolamento"</code><br><code>&nbsp;&nbsp;]</code><br><code>}</code><br><br><br> | |

**3. Compare.** Uma diferença entre JSON e XML que você **viu** hoje:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

E um caso em que você usaria cada um:

- JSON, para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- XML, para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4. Confira antes de entregar.**

| Item | Na minha folha... | Sim | Ainda não |
|---|---|---|---|
| R1 | os quatro endereços têm nomes de **coisas**, no plural, e nenhuma ação. | | |
| R2 | o **método** de cada linha faz o que a linha pede. | | |
| R3 | está escrito o que **entra** e o que **sai** de cada rota. | | |
| R4 | o XML segue as quatro regras e tem **todos** os dados da ordem. | | |
| R5 | a comparação traz uma diferença real e um uso para cada formato. | | |

<div style="break-before: page"></div>

## AT07 — Complementar: a carta do serviço antigo

- **Contextualização:** antes do REST ficar comum, muitas empresas trocavam dados por **SOAP**. Ainda há sistemas assim em bancos, indústrias e governos. A API do campeonato guarda uma amostra.
- **Objetivo:** ler um pedido SOAP, achar a ação dentro dele e comparar com o REST.
- **Tempo estimado:** 20 min.
- **Recursos:** a API ligada; Insomnia; o arquivo `Fichas/carta_soap.xml`.
- **Conhecimentos envolvidos:** 2.1 *Web services*, definição; 2.2 REST; 2.4 XML (PC p. 48). O SOAP está nas recomendações do curso (PC p. 51).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT05. **Entregáveis:** as respostas.
- **Critérios de avaliação:** sem nota. **Evidências esperadas:** a comparação do item 5.

1. No Insomnia: **POST**, `localhost:5080/servico`, Body, **XML**. Colem o conteúdo de `carta_soap.xml` e mandem.
2. Marque na carta, com o dedo: onde está o **envelope**? E o **corpo**? Qual é a ação? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. O endereço diz qual é a ação? \_\_\_\_\_\_\_\_ E o método? \_\_\_\_\_\_\_\_ Então, onde ela está escrita? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Troque a ação por `ListarTimes` (nas duas tags: a que abre e a que fecha). O endereço mudou? \_\_\_\_\_\_\_\_
5. Complete:

| Para ver o time 1 | Em REST&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Em SOAP&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| O método | | |
| O endereço | | |
| O corpo do pedido: vai vazio ou cheio? | | |
| Onde está a ação | | |

6. Volte para `BuscarTime` e peça o time **99**. Código: \_\_\_\_\_\_\_\_ Pela regra da Aula 15, de quem seria a vez? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E de quem é, de verdade? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. A regra do SOAP 1.1 manda responder **500** a qualquer erro. O que você perde com isso?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT08 — Apoio: a AT03 com pistas

Dupla: ______________________________ e ______________________________

- **Contextualização:** os mesmos oito endereços da AT03, com respostas para escolher.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT03. **Tempo estimado:** 42 min, no lugar do enunciado da AT03.
- **Recursos:** os da AT03. Sigam antes o "Preparar" da AT03.
- **Requisitos:** indicação do docente. **Entregáveis:** esta folha. **Evidências esperadas:** as marcas e os códigos.

Marquem o certo. **Depois** testem no Insomnia. Todos começam com `localhost:5080`.

| | O que faz, e como era | O pedido certo | Código |
|---|---|---|---|
| 1 | Mostra os times<br>`GET /antiga/listarTimes` | ( ) `GET /api/times`<br>( ) `GET /api/listar` | |
| 2 | Mostra o time 1<br>`GET /antiga/time?numero=1` | ( ) `GET /api/times?numero=1`<br>( ) `GET /api/times/1` | |
| 3 | Mostra os jogadores do time 1<br>`GET /antiga/jogadoresDoTime1` | ( ) `GET /api/times/1/jogadores`<br>( ) `GET /api/jogadoresDoTime/1` | |
| 4 | Mostra quem joga no gol<br>`GET /antiga/buscarGoleiros` | ( ) `GET /api/jogadores?posicao=Gol`<br>( ) `GET /api/goleiros` | |
| 5 | Cria um jogador (corpo **a**)<br>`POST /antiga/salvarJogador` | ( ) `POST /api/salvar`<br>( ) `POST /api/jogadores` | |
| 6 | Muda só a posição do jogador 3 (corpo **b**)<br>`GET /antiga/mudarPosicao?jogador=3&posicao=Ala` (**não peçam este**) | ( ) `PATCH /api/jogadores/3`<br>( ) `GET /api/jogadores/3/mudar` | |
| 7 | Apaga o jogador 4<br>`GET /antiga/apagarJogador?numero=4` (**não peçam este**) | ( ) `GET /api/apagar/4`<br>( ) `DELETE /api/jogadores/4` | |
| 8 | Mostra os times, em XML<br>`GET /antiga/timesEmXml` | ( ) `GET /api/timesEmXml`<br>( ) `GET /api/times`, com a etiqueta `Accept: application/xml` | |

**Corpo a:** `{ "nome": "Gabi", "time": "Verde", "posicao": "Gol", "gols": 0 }` · **Corpo b:** `{ "posicao": "Ala" }`

Completem:

- O endereço diz a \_\_\_\_\_\_\_\_\_\_\_\_\_\_ O método diz a \_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Para pedir **um** time, o número vai:&nbsp;&nbsp; ( ) no caminho, depois da barra&nbsp;&nbsp; ( ) depois do `?`
- Para pedir **só alguns**, o filtro vai:&nbsp;&nbsp; ( ) no caminho&nbsp;&nbsp; ( ) depois do `?`

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 3 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| conserto um endereço que tem uma ação escrita nele | | | |
| sei quando usar o número no caminho e quando usar o filtro | | | |
| peço o mesmo dado em JSON e em XML | | | |
| acho o erro de um XML e conserto | | | |

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) o corpo da resposta&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

A pesquisa BE-NP2a:&nbsp;&nbsp;&nbsp; ( ) as três fichas estão prontas&nbsp;&nbsp;&nbsp; ( ) falta uma&nbsp;&nbsp;&nbsp; ( ) falta mais de uma

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 17:** a API de hoje veio pronta. Como se faz um servidor desses? Você cria o seu primeiro projeto web. **Traga as três fichas da BE-NP2a:** elas são conferidas no começo da aula.
