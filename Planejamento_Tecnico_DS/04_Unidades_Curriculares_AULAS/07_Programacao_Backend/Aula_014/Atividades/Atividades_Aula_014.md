# Aula 14 — Caderno de atividades

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Hoje **não se digita C\#**: a API do campeonato vem pronta. O trabalho é conversar com ela. Crie a pasta `BE\Aula14` para os arquivos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Aquecimento: do objeto ao JSON | Individual | 12 min | E1 |
| AT02 | A secretaria do campeonato | Grupo de três ou quatro | 35 min | E2 |
| AT03 | Ver, no Postman | Em dupla | 25 min | E3 |
| AT04 | Criar, trocar e apagar | Em dupla | 15 + 35 min | E3 e E4 |
| AT05 | Dia de transferência | Em dupla | 24 + 5 min | E5 |
| AT06 | Entrada, processamento e saída | Individual | 15 min | E6 |
| AT07 | Complementar: e se eu mandar duas vezes? | Individual | 15 min | Para quem terminar antes |
| AT08 | Apoio: a AT04 com pistas | Em dupla | 15 + 35 min | No lugar da AT04, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT03_ApiDoCampeonato`, usada da AT03 à AT07;
- em papel: o `Kit_da_Secretaria_AT02`, um por grupo; o `Roteiro_BE-NP2a`, da pesquisa em casa. O fechamento (E8) está na última página.

**O que você traz:** a folha da AT06 da Aula 13, com os critérios e a pergunta da dupla.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`): Visual Studio, seção 10 (abrir um projeto); Git, seção 23 (guardar e enviar).

#### As seis fichas do campeonato

A API guarda estas fichas **na memória**. Desligou e ligou, tudo volta ao começo: pode errar sem medo.

| Ficha | Nome | Time | Posição | Gols |
|---|---|---|---|---|
| 1 | Bia | Azul | Ala | 3 |
| 2 | Caio | Azul | Pivô | 5 |
| 3 | Duda | Verde | Fixo | 1 |
| 4 | Enzo | Laranja | Gol | 0 |
| 5 | Iara | Roxo | Ala | 4 |
| 6 | Léo | Verde | Ala | 2 |

#### Os campos, no JSON

| Campo | O que é | Como se escreve | Exemplo |
|---|---|---|---|
| `nome`, `time`, `posicao` | Textos | **Com** aspas | `"posicao": "Pivô"` |
| `gols` | Um número inteiro | **Sem** aspas | `"gols": 5` |
| `id` | O número da ficha | Quem dá é o servidor: não mandamos | |

O nome do campo é `posicao`, sem til e sem cedilha. O **valor** pode ter acento.

#### Os dois endereços de hoje

| Endereço | O que é |
|---|---|
| `localhost:5080/api/jogadores` | O arquivo de fichas inteiro: a **lista** |
| `localhost:5080/api/jogadores/2` | **Uma** ficha: aqui, a de número 2 |

<div style="break-before: page"></div>

## AT01 — Aquecimento: do objeto ao JSON

Nome: ______________________________________

- **Contextualização:** hoje vocês vão mandar fichas de jogadores para um servidor. Elas viajam em JSON. Vamos relembrar como se escreve.
- **Objetivo:** passar os dados de um objeto para JSON, sem erro de vírgula nem de aspas.
- **Tempo estimado:** 12 min (8 para responder, 4 para conferir).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 2.3.1 Sintaxe básica (do padrão JSON) (PC p. 48); 4.4 Objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a AT02 da Aula 13. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota. Cada objeto tem os seus dados; o JSON tem vírgulas e aspas no lugar.
- **Evidências esperadas:** as três respostas.

A classe `Jogador` é a da Aula 13. A novidade: ao criar, ela recebe o nome **e o time**.

<!-- programa: aquecimento -->
```csharp
Jogador nina = new Jogador("Nina", "Roxo");
Jogador davi = new Jogador("Davi", "Azul");
nina.MarcarGol();
nina.MarcarGol();
davi.MarcarGol();
nina.MarcarGol();
```

**1.** O que cada objeto guarda no fim?

| Objeto | Nome | Time | Gols |
|---|---|---|---|
| `nina` | | | |
| `davi` | | | |

**2.** Escreva a ficha da `nina` em JSON. Os campos são `nome`, `time` e `gols`.

<br><br><br><br>

**3.** Só **um** destes está certo. Circule. Nos outros dois, marque o erro.

| A | B | C |
|---|---|---|
| `{ "nome": "Davi" "time": "Azul", "gols": 1 }` | `{ "nome": "Davi", "time": Azul, "gols": 1 }` | `{ "nome": "Davi", "time": "Azul", "gols": 1 }` |

<div style="break-before: page"></div>

## AT02 — A secretaria do campeonato

- **Contextualização:** todo campeonato tem uma secretaria. Ela guarda as fichas dos jogadores e atende pedidos: "quero ver", "chegou gente nova", "apaga essa". Uma API faz o mesmo trabalho.
- **Objetivo:** encenar os seis tipos de pedido e dar a cada um o nome que ele tem na web.
- **Tempo estimado:** 35 min (papéis 5, cartões 18, conversa 7, os nomes certos 5).
- **Recursos:** o `Kit_da_Secretaria_AT02` (3 folhas por grupo), tesoura e lápis.
- **Conhecimentos envolvidos:** 3.2 Métodos HTTP (PC p. 48); 3.2.1 a 3.2.6 GET, POST, PUT, DELETE, PATCH e OPTIONS (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web; BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** as duas tabelas, uma por grupo.
- **Critérios de avaliação:** formativa, sem nota. A secretaria faz **só** o que o cartão pede.
- **Evidências esperadas:** as tabelas preenchidas e a fala do grupo.

**Os papéis:** cliente, secretaria e conferência. Em grupo de quatro, duas pessoas na secretaria. **Troquem a cada dois cartões.** O cliente nunca toca nas fichas.

#### Os oito cartões (cerca de 2 min cada)

| Cartão | O que a secretaria fez com as fichas | O que ela respondeu |
|---|---|---|
| 1. Ver o arquivo | | |
| 2. Ver só o time Azul | | |
| 3. Criar: Nina | | |
| 4. Trocar um pedaço: ficha 2 | | |
| 5. Trocar tudo: ficha 3 | | |
| 6. Apagar a ficha 4 | | |
| 7. Apagar a ficha 4 | | |
| 8. Perguntar o que pode | | |

<div style="break-before: page"></div>

**Conversem:**

1. Depois do cartão 5, um campo da ficha 3 ficou vazio. Qual? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ De quem foi o erro: da secretaria ou de quem escreveu o cartão?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Os cartões 6 e 7 são iguais. Por que a resposta mudou?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Quais cartões levaram dados junto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por que os outros não precisaram?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Os nomes certos (5 min)

Na web, a ação do cartão se chama **método**. Escrevam ao lado, com o docente: `DELETE`, `GET`, `OPTIONS`, `PATCH`, `POST`, `PUT`.

| No cartão | Na web | No cartão | Na web |
|---|---|---|---|
| Ver | | Trocar tudo | |
| Criar | | Apagar | |
| Trocar um pedaço | | Perguntar o que pode | |

Guardem a frase: **o método diz o que fazer, o endereço diz com quem, o corpo leva os dados.**

<div style="break-before: page"></div>

## AT03 — Ver, no Postman

Dupla: ______________________________ e ______________________________

- **Contextualização:** a secretaria virou programa. Ela não ouve voz: só lê pedidos HTTP. O **Postman** é uma ferramenta para escrever esses pedidos, com botões.
- **Objetivo:** pedir a lista, uma ficha e uma lista filtrada, e explicar o que mudou no endereço.
- **Tempo estimado:** 25 min (20 em dupla, 5 de conferência).
- **Recursos:** o projeto `AT03_ApiDoCampeonato`; Visual Studio; Postman; navegador.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters* (PC p. 49); 5.2.2 Postman (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT02. **Entregáveis:** esta tabela preenchida.
- **Critérios de avaliação:** formativa, sem nota. A dupla diferencia "ficha que não existe" de "filtro sem ninguém".
- **Evidências esperadas:** os oito itens, com endereço e código.

#### Preparar (5 min)

1. Copiem `AT03_ApiDoCampeonato` para `BE\Aula14`. Abram o `.csproj` no Visual Studio e executem com **Ctrl + F5**. A janela preta é a API: **não fechem**. O navegador abre a artilharia. Deixem essa aba aberta.
2. Abram o Postman. **Ninguém precisa criar conta:** cliquem em *Continue without an account* (1) e depois em *Open Lightweight API Client* (2).

<img src="img/tela_01_sem_conta.png" alt="Duas telas do Postman. Na primeira, embaixo dos botões de criar conta, o número 1 marca o texto Continue without an account. Na segunda, o número 2 marca o botão Open Lightweight API Client" width="440">

<div style="break-before: page"></div>

3. Escolham `GET` (1), escrevam o endereço (2) e cliquem em **Send** (3). A resposta aparece embaixo: o código (4) e o corpo (5).

<img src="img/tela_02_primeiro_pedido.png" alt="A janela do Postman depois do primeiro pedido, com cinco marcas: 1, a lista de métodos, em GET; 2, o endereço localhost:5080/api/jogadores; 3, o botão Send; 4, o código 200 OK; 5, o corpo da resposta, com a ficha da Bia em JSON" width="600">

#### Os pedidos (15 min)

| | O pedido | Código | O que voltou |
|---|---|---|---|
| 1 | `GET localhost:5080/api/jogadores` | | Quantas fichas? |
| 2 | `GET localhost:5080/api/jogadores/2` | | Quem é? |
| 3 | `GET localhost:5080/api/jogadores/99` | | O que a API disse? |

<div style="break-before: page"></div>

**Agora, só o time Azul.** Voltem para o endereço da lista. Na aba **Params** (1), escrevam `time` e `Azul` na **mesma linha** (2). Olhem o endereço (3) **antes** de clicar em Send.

<img src="img/tela_03_params.png" alt="O Postman com a aba Params, número 1; a linha com Key time e Value Azul, número 2; e o endereço que mudou sozinho para localhost:5080/api/jogadores?time=Azul, número 3" width="520">

| | O que queremos | Como ficou o endereço, depois de `jogadores` | Código | Quantas fichas |
|---|---|---|---|---|
| 4 | Só o time Azul | | | |
| 5 | Só quem é Ala (o campo é `posicao`) | | | |
| 6 | Os Alas do time Verde | | | |
| 7 | O time Amarelo | | | |

- Que sinal separa o endereço do filtro? \_\_\_\_\_\_ E um filtro do outro? \_\_\_\_\_\_
- No item 3 veio 404. No item 7, não. Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**8.** Copiem o endereço do item 4 para o navegador. Funcionou? \_\_\_\_\_\_\_\_ Então, quando alguém digita um endereço no navegador, qual método ele usa? \_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT04 — Criar, trocar e apagar

Dupla: ______________________________ e ______________________________

- **Contextualização:** o navegador serviu até aqui. Para criar, trocar e apagar, o endereço não basta: o pedido precisa de outro método e, às vezes, de um **corpo**.
- **Objetivo:** mandar dados no corpo do pedido e dizer a diferença entre trocar um pedaço e trocar tudo.
- **Tempo estimado:** 50 min (Parte A 15, Parte B 15, Parte C 12, conferência 8).
- **Recursos:** a API ligada; Postman; a artilharia no navegador, em `localhost:5080`.
- **Conhecimentos envolvidos:** 3.2.2 a 3.2.6 POST, PUT, DELETE, PATCH e OPTIONS; 3.3.2 *Body parameters* (PC p. 49); 5.2.2 Postman (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web; BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT03. **Entregáveis:** estas folhas preenchidas.
- **Critérios de avaliação:** formativa, sem nota. O palpite é escrito **antes** de enviar.
- **Evidências esperadas:** as tabelas das três partes.

#### Parte A — Criar (15 min)

Chegou a **Gabi**, do **Verde**. Ela joga no **Gol** e ainda não tem gols.

1. Troquem o método para **POST** (1). O endereço é o da lista. Sobrou algum filtro em Params? Apaguem. Apareceu uma lista de endereços por cima das abas? Apertem **Esc**.
2. Abram **Body** (2), escolham **raw** (3) e, na lista ao lado, troquem *Text* por **JSON** (4). Escrevam a ficha e enviem.

<img src="img/tela_04_corpo.png" alt="O Postman com quatro marcas: 1, o método POST; 2, a aba Body; 3, a opção raw; 4, o tipo JSON. No corpo, a ficha da Gabi com nome, time, posicao e gols" width="520">

Código: \_\_\_\_\_\_\_\_ Número da ficha: \_\_\_\_\_\_ Quem escolheu o número? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Apertem **F5** na artilharia. A Gabi apareceu? \_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

**Deu erro? Leiam o corpo da resposta.** A API explica o motivo.

| Código | O que ela diz, em resumo | O que conferir |
|---|---|---|
| 415 | O corpo não chegou como JSON | A lista ao lado de *raw* ainda está em *Text* |
| 400 | Erro perto da linha... | Vírgula, aspas ou uma chave a mais. O Postman fecha a `}` sozinho |
| 400 | Falta o nome | O campo se chama `nome`? Leiam letra por letra |
| 405 | Este endereço não aceita POST | O endereço tem um número no fim. Criar é no endereço da **lista** |

#### Parte B — Trocar um pedaço ou trocar tudo (15 min)

Escrevam o palpite de cada linha **antes** de enviar.

| | O&nbsp;pedido | O que vai no corpo | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Palpite:&nbsp;a&nbsp;ficha&nbsp;fica&nbsp;assim&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Como&nbsp;ficou&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | `PATCH`<br>ficha 1 | Só isto: `{ "gols": 4 }` | | |
| 2 | `PUT`<br>ficha 5 | A ficha inteira: Iara, Azul, Fixo, 4 gols | | |
| 3 | `PUT`<br>ficha 5 | Só o nome, Iara, e os gols, 5 | | |

4. Na linha 3, o que aconteceu com o time e a posição da Iara? Olhem também a artilharia.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Qual cartão da secretaria é igual à linha 3? \_\_\_\_\_\_
6. Completem: `PATCH` troca \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ `PUT` troca \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Consertem a ficha 5: Iara, Azul, Fixo, 5 gols. Que método vocês usaram? \_\_\_\_\_\_\_\_\_\_ Daria com o outro? \_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte C — Apagar e perguntar (12 min)

| | O pedido | Código | O que voltou no corpo |
|---|---|---|---|
| 1 | `DELETE` na ficha 6 | | |
| 2 | `DELETE` na ficha 6, de novo | | |
| 3 | `GET` na ficha 6 | | |

4. O 204 quer dizer "deu certo, e não tenho nada para mostrar". Por que faz sentido aqui?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Agora, `OPTIONS` no endereço da **lista**. A resposta não vem no corpo: ela está em **Headers** (1), na linha **Allow**.

<img src="img/tela_05_options_onde.png" alt="A barra da resposta do Postman, com o número 1 na aba Headers e o código 204 No Content" width="520">

| `OPTIONS` em | O que está escrito em Allow |
|---|---|
| `/api/jogadores` | |
| `/api/jogadores/1` | |

6. A lista não aceita `DELETE`. O que aconteceria num campeonato de verdade se aceitasse?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Onde foi o dado?

Completem com **caminho**, **query** ou **corpo**:

- `/api/jogadores/5`: o 5 foi no \_\_\_\_\_\_\_\_\_\_\_\_\_\_
- `/api/jogadores?time=Azul`: o Azul foi na \_\_\_\_\_\_\_\_\_\_\_\_\_\_
- `POST /api/jogadores`, com a ficha da Gabi: ela foi no \_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT05 — Dia de transferência

Dupla: ______________________________ e ______________________________

- **Contextualização:** a janela de transferências fechou e as notícias chegaram todas juntas. A secretaria quer os pedidos **guardados**, para conferir depois.
- **Objetivo:** escolher o método certo para cada notícia e guardar um pedido de cada método num arquivo do projeto.
- **Tempo estimado:** 29 min (24 em dupla, 5 para guardar e trocar com outra dupla).
- **Recursos:** o arquivo `Pedidos.http`, do projeto `AT03_ApiDoCampeonato`; Visual Studio; Postman, para testar antes se quiserem.
- **Conhecimentos envolvidos:** 3.2.1 a 3.2.6 GET, POST, PUT, DELETE, PATCH e OPTIONS; 3.3.1 *Query parameters* e 3.3.2 *Body parameters* (PC p. 49); 5.2 Documentação de API (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web; BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT04. **Entregáveis:** o arquivo `Pedidos.http` com os seis pedidos, no repositório.
- **Critérios de avaliação:** formativa. Lista C1 a C5, no fim da atividade.
- **Evidências esperadas:** o arquivo e a lista final igual à da turma.

1. **Comecem do zero:** fechem a janela preta e executem de novo, com **Ctrl + F5**. As fichas voltam ao começo.
2. No Visual Studio, abram o `Pedidos.http`. É um arquivo de texto com pedidos dentro.

<img src="img/tela_06_arquivo_http.png" alt="O arquivo Pedidos.http no Visual Studio, com quatro marcas: 1, a linha arroba api, que guarda o endereço; 2, o link Enviar solicitação em cima do pedido; 3, a linha com o método POST e o endereço; 4, o corpo em JSON com a ficha da Nina" width="560">

- (1) `@api` guarda o endereço. Onde estiver `{{api}}`, ele entra no lugar.
- (2) **Enviar solicitação** manda o pedido que está logo abaixo.
- (3) O método e o endereço, na mesma linha. A linha `Content-Type` avisa que o corpo é JSON.
- (4) O corpo, depois de **uma linha em branco**.

<div style="break-before: page"></div>

3. Os pedidos **a** e **b** estão prontos. Enviem os dois e vejam a resposta, à direita.
4. Planejem os outros quatro na tabela. Só depois escrevam no arquivo, embaixo de cada `###`.

| | A notícia | Método | Endereço, depois de `jogadores` | Leva corpo? | Código |
|---|---|---|---|---|---|
| a | Quem joga no Verde? | `GET` | `?time=Verde` | Não | |
| b | Chegou a Nina, do Roxo, Ala, nenhum gol | `POST` | (nada) | A ficha inteira | |
| c | A ficha 2 marcou mais um gol. Agora são 6 | | | | |
| d | A ficha 3 estava toda errada. O certo: Duda, do Laranja, Ala, 2 gols | | | | |
| e | A ficha 4 saiu do campeonato | | | | |
| f | O que dá para fazer no endereço da lista? | | | | |

5. Enviem o último pedido do arquivo. Quantas fichas ficaram? \_\_\_\_\_\_ Quais números? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Escrevam o nome da dupla na segunda linha do arquivo e salvem.
7. **Guardar:** copiem o `Pedidos.http` para a pasta `Aula14` do repositório de uma das pessoas. Depois, `git add .`, `git commit -m "Pedidos da aula 14"` e `git push`.
8. **Trocar:** mostrem o arquivo a outra dupla, **sem enviar nada**. Ela diz, só lendo, o que cada pedido faz.

| Item | Confiram antes de entregar | Sim | Ainda não |
|---|---|---|---|
| C1 | Há um pedido de cada método: `GET`, `POST`, `PATCH`, `PUT`, `DELETE` e `OPTIONS`. | | |
| C2 | A notícia **c** troca só os gols. A **d** manda a ficha inteira. | | |
| C3 | Os quatro pedidos novos foram enviados e deram 200 ou 204. | | |
| C4 | A lista final tem seis fichas, sem a 4 e com a Nina. | | |
| C5 | O arquivo tem o nome da dupla e está no repositório. | | |

<div style="break-before: page"></div>

## AT06 — Entrada, processamento e saída

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** antes de programar uma API, alguém escreve no papel o que entra, o que acontece e o que sai. Em algumas aulas, esse alguém é você.
- **Objetivo:** separar, em três pedidos, o que é entrada, o que é processamento e o que é saída.
- **Tempo estimado:** 15 min (10 para responder, 5 para corrigir).
- **Recursos:** lápis e papel. Computador fechado. A tabela das seis fichas, no começo do caderno, pode ser consultada.
- **Conhecimentos envolvidos:** 3.2 Métodos HTTP (PC p. 48); 3.3 Tipos de passagem de parâmetros (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** as AT03 e AT04. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota. Cada parte está no lugar certo, e o método combina com a notícia.
- **Evidências esperadas:** a tabela e a resposta da pergunta 4.

A primeira linha é o modelo. As fichas estão **como no começo**, sem as mudanças de hoje.

| A notícia | Entrada: método, endereço e corpo | Processamento: o que o servidor faz | Saída: código e o que volta |
|---|---|---|---|
| *A ficha 2 marcou mais um gol* | *`PATCH /api/jogadores/2`, com `{ "gols": 6 }`* | *Acha a ficha 2, confere o número e troca só os gols* | *200 e a ficha 2, com 6 gols* |
| **1.** Quem joga no Roxo? | <br><br><br><br> | | |
| **2.** O Léo mudou de posição: agora é Fixo | <br><br><br><br> | | |
| **3.** Apagar a ficha 99 | <br><br><br><br> | | |

**4.** Na notícia 2, uma pessoa usou `PUT`, com o corpo `{ "nome": "Léo", "posicao": "Fixo" }`. Como fica a ficha dele?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Complementar: e se eu mandar duas vezes?

- **Contextualização:** o Wi-Fi caiu na hora do clique. O pedido chegou ou não? Muita gente clica de novo. Às vezes não faz diferença; às vezes, compra duas vezes.
- **Objetivo:** descobrir quais pedidos podem ser repetidos sem estrago.
- **Tempo estimado:** 15 min.
- **Recursos:** a API ligada **de novo** (feche a janela e Ctrl + F5); Postman ou o `Pedidos.http`.
- **Conhecimentos envolvidos:** 3.2.2 POST, 3.2.3 PUT, 3.2.4 DELETE e 3.2.5 PATCH (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** AT05. **Entregáveis:** a tabela e a resposta.
- **Critérios de avaliação:** sem nota. **Evidências esperadas:** a tabela preenchida.

Use os pedidos do `Pedidos.http`. Envie cada um **duas vezes seguidas** e olhe a artilharia.

| O pedido | Código na 1ª vez | Código na 2ª vez | A segunda vez mudou alguma coisa? |
|---|---|---|---|
| **b** `POST`: criar a Nina | | | |
| **c** `PATCH`: a ficha 2 com 6 gols | | | |
| **d** `PUT`: a ficha 3 inteira | | | |
| **e** `DELETE`: a ficha 4 | | | |

1. Em qual deles repetir foi um problema? \_\_\_\_\_\_\_\_\_\_\_\_ O que apareceu na artilharia? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Apague a segunda Nina e crie outra ficha. Que número ela ganhou? \_\_\_\_\_\_ Por que não voltou para o 8?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Um aplicativo de lanches fica com o botão "Pedir" cinza depois do primeiro toque. Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT08 — Apoio: a AT04 com pistas

- **Contextualização:** o mesmo caminho da AT04, com respostas para escolher. As anotações vão nesta folha.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT04. **Tempo estimado:** 50 min, no lugar do enunciado da AT04.
- **Recursos:** os da AT04; as telas das Partes A e C.
- **Requisitos:** indicação do docente. **Entregáveis:** esta folha. **Evidências esperadas:** as marcas e as frases completas.

**Parte A. Criar a Gabi.** Façam os passos 1 e 2 da AT04, com a tela ao lado. O corpo é este; completem o que falta:

| O corpo |
|---|
| `{ "nome": "Gabi", "time": __________, "posicao": "Gol", "gols": ______ }` |

- O endereço para criar é:&nbsp;&nbsp;&nbsp; ( ) `/api/jogadores`&nbsp;&nbsp;&nbsp; ( ) `/api/jogadores/7`
- Voltou o código:&nbsp;&nbsp;&nbsp; ( ) 200&nbsp;&nbsp;&nbsp; ( ) 201, criado
- Quem deu o número 7:&nbsp;&nbsp;&nbsp; ( ) nós&nbsp;&nbsp;&nbsp; ( ) o servidor

**Parte B. Trocar.** Enviem os três e marquem.

| O pedido | O corpo | Como ficou a ficha |
|---|---|---|
| `PATCH /api/jogadores/1` | `{ "gols": 4 }` | ( ) mudaram só os gols<br>( ) sobraram só os gols |
| `PUT /api/jogadores/5` | `{ "nome": "Iara", "time": "Azul", "posicao": "Fixo", "gols": 4 }` | ( ) ficou igual ao corpo<br>( ) mudaram só os gols |
| `PUT /api/jogadores/5` | `{ "nome": "Iara", "gols": 5 }` | time e posição: ( ) como estavam<br>( ) vazios |

- Só um pedaço:&nbsp; ( ) `PATCH`&nbsp; ( ) `PUT`&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; A ficha inteira:&nbsp; ( ) `PATCH`&nbsp; ( ) `PUT`

**Parte C. Apagar e perguntar.** O endereço é `localhost:5080/api/jogadores/6`.

- Primeiro `DELETE`:&nbsp;&nbsp;&nbsp; ( ) 204, apagou&nbsp;&nbsp;&nbsp; ( ) 404, não temos
- Segundo `DELETE`:&nbsp;&nbsp;&nbsp; ( ) 204, apagou&nbsp;&nbsp;&nbsp; ( ) 404, não temos
- `OPTIONS` na lista. Em **Headers**, linha *Allow*, está escrito:&nbsp;&nbsp;&nbsp; ( ) GET, POST, OPTIONS&nbsp;&nbsp;&nbsp; ( ) nada

Completem com **caminho**, **query** ou **corpo**:

- O número da ficha vai no \_\_\_\_\_\_\_\_\_\_\_\_ O filtro `?time=Azul` vai na \_\_\_\_\_\_\_\_\_\_\_\_ A ficha da Gabi foi no \_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 3 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| escolho o método certo para ver, criar, trocar e apagar | | | |
| digo a diferença entre `PUT` e `PATCH` | | | |
| sei quando o dado vai na query e quando vai no corpo | | | |
| envio um pedido no Postman e leio a resposta | | | |

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) a mensagem da API&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 15:** hoje apareceram os códigos 200, 201, 204 e 404 e, para alguns, 400, 405 ou 415. O que eles têm em comum? E o que mais viaja junto com um pedido? **Em casa:** a pesquisa BE-NP2a, para a Aula 17.
