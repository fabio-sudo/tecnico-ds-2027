
# Aula 20 — Caderno de atividades

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Empresa, pessoas, times e ordens **fictícios**, criados para fins didáticos. Hoje a API aprende a **procurar**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | O álbum de figurinhas | Individual, depois em dupla | 20 min | E2 |
| AT02 | O quebra-cabeça do método | Em dupla | 30 min | E3 |
| AT03 | Os jogadores do campeonato | Cada um no seu computador, junto com o docente | 55 min | E4 e E5 |
| AT04 | As ordens da oficina | Em dupla, no projeto da dupla | 65 min | E6 |
| AT05 | A outra dupla testa | Duas duplas | 25 min | E7 |
| AT06 | Complementar: só os tornos | A dupla que terminar antes | 20 min | Durante a E6 |
| AT07 | Apoio: complete o controller | Individual ou em dupla | 25 min | No lugar das Partes B e C da AT03, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT03_ParaCopiar`, `AT04_ParaCopiar`, `AT07_CompleteOController` e, para quem não tem o projeto da Aula 19, `AT03_ApiDoCampeonato`;
- em papel: o `Kit_do_Metodo_AT02`, um por dupla.

**Traga de casa:** o caderno da Aula 19 e a sua conta do GitHub.

**Duas frases para hoje:** *uma: achou ou 404. Algumas: a lista, mesmo vazia.* E: *teste o certo e teste o errado.*

<div style="break-before: page"></div>

## AT01 — O álbum de figurinhas

Nome: ______________________________________

- **Contextualização:** você tem um álbum. Uma pessoa quer trocar figurinhas e manda mensagens. Você olha o álbum e responde. Uma API faz o mesmo o dia inteiro.
- **Objetivo:** separar o pedido de **uma** coisa do pedido de **algumas**, e dizer que código volta em cada caso.
- **Tempo estimado:** 20 min (sozinho 5, em dupla 8, a turma 7).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** as Aulas 14 e 15. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota.
- **Evidências esperadas:** as duas tabelas e a frase da parte 3.

<img src="../img/album.png" alt="Um álbum com oito lugares. 1, Bia, do Azul. 2, Caio, do Azul. 3, Duda, do Verde. 4, Enzo, do Laranja. 5, Iara, do Roxo. 6, Léo, do Verde. Faltam a 7 e a 8" width="470">

**1. Sozinho, responda às mensagens (5 min).** Olhe só para o álbum.

| A mensagem | A sua resposta&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Fala de uma ou de algumas? |
|---|---|---|
| "Você tem a **3**?" | <br> | |
| "Tem a **8**?" | <br> | |
| "Quais do **Verde** você tem?" | <br> | |
| "Quais do **Amarelo** você tem?" | <br> | |
| "Tem a figurinha número **banana**?" | <br> | |

<div style="break-before: page"></div>

**2. Em dupla: agora quem responde é a API (8 min).** Completem o endereço, o código e o que vem no corpo.

| A mensagem | O pedido&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Código | O que vem no corpo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| Tem a 3? | `GET /api/jogadores/`\_\_\_\_\_\_ | <br><br> | |
| Tem a 8? | `GET /api/jogadores/`\_\_\_\_\_\_ | <br><br> | |
| Quais do Verde? | `GET /api/jogadores?`\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | <br><br> | |
| Quais do Amarelo? | `GET /api/jogadores?`\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | <br><br> | |
| Tem a banana? | `GET /api/jogadores/banana` | <br><br> | |

**3. Completem a regra:**

- Procurei **uma** e não achei: código \_\_\_\_\_\_\_\_
- Separei **algumas** e não sobrou nenhuma: código \_\_\_\_\_\_\_\_, com \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ no corpo.
- "Do Amarelo, nenhuma" é uma resposta certa. Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — O quebra-cabeça do método

Dupla: ______________________________ e ______________________________

- **Contextualização:** antes de digitar, dá para montar. O método que procura **um** jogador está cortado em tiras, fora de ordem. Entraram três tiras que não são dele.
- **Objetivo:** ler cada linha do método e saber o que ela faz, antes de escrever.
- **Tempo estimado:** 30 min (a explicação 8, montar 9, o caminho 8, a turma 5).
- **Recursos:** o `Kit_do_Metodo_AT02` (nove tiras e o tabuleiro) e tesoura.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48); BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a AT01. **Entregáveis:** o tabuleiro montado e esta folha.
- **Critérios de avaliação:** formativa, sem nota.
- **Evidências esperadas:** as seis letras em ordem e o caminho dos três pedidos.

**1. Montem o método no tabuleiro (9 min).** Leiam em voz alta. Depois, escrevam a letra de cada lugar:

| Lugar | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Letra&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br><br> | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |

| Sobrou a tira | Por que ela não serve&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| <br> | |
| <br> | |
| <br> | |

**2. Sigam o pedido com o dedo (8 min).** Usem o álbum da AT01. Por quais lugares do tabuleiro ele passa?

| O pedido | Quanto vale `id` | O que fica em `achado` | Passa pelos lugares | Código |
|---|---|---|---|---|
| `GET /api/jogadores/3` | 3 | Duda | 1, 2, \_\_\_\_\_\_\_\_\_\_\_\_ | <br> |
| `GET /api/jogadores/8` | | | | <br> |
| `GET /api/jogadores/1` | | | | <br> |

**3. Um palpite.** Alguém esqueceu os lugares 4 e 5: o método ficou sem o `if`. O que volta quando pedem a 8? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Vocês vão testar isso na AT03.

<div style="break-before: page"></div>

## AT03 — Os jogadores do campeonato

Nome: ______________________________________

- **Contextualização:** na Aula 14, você usou uma API de jogadores que já estava pronta. Hoje **você** escreve.
- **Objetivo:** programar a lista, a busca por número e o filtro, e testar o certo e o errado.
- **Tempo estimado:** 55 min (antes do intervalo 30, depois do intervalo 25).
- **Recursos:** o seu `ApiDoCampeonato` da Aula 19; a pasta `AT03_ParaCopiar`; Visual Studio; Postman, sem conta; Material Teórico, seções 3 a 8.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a AT02. **Entregáveis:** o projeto com o `JogadoresController`.
- **Critérios de avaliação:** formativa, sem nota. O palpite é escrito **antes** do teste.
- **Evidências esperadas:** os cinco pedidos do arquivo `.http` com o código certo.

#### Parte A — A lista (12 min)

1. Abra o seu `ApiDoCampeonato`. Não tem? Copie a pasta `AT03_ApiDoCampeonato` para `BE\Aula20`.
2. Copie `Jogador.cs` para a pasta `Modelos`. Leia: quais são os cinco dados?
3. Em `Controllers`, crie a classe `JogadoresController.cs`. Abra o `TimesController` do lado: é o mesmo molde. O endereço é `api/jogadores`, e a lista está em `Jogadores.txt`.
4. **Ctrl + F5**. Qual é a sua porta? \_\_\_\_\_\_\_\_\_\_ No Postman, sem entrar em conta, peça a lista: escolha o método (1), escreva o endereço com a **sua** porta (2) e clique em **Send** (3). Leia o código (4) e o corpo (5).

<img src="../img/postman_todos.png" alt="O Postman com cinco marcas: 1, o método GET; 2, o endereço localhost:5080/api/jogadores; 3, o botão Send; 4, o código 200 OK; 5, o corpo, uma lista em JSON" width="400">

Voltaram quantos jogadores? \_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte B — Um só (18 min)

5. Embaixo do `Listar`, escreva o método que vocês montaram na AT02, na ordem das tiras. Não se esqueça das chaves.
6. Feche a janela preta, execute e teste. **O palpite vem primeiro:**

| O pedido | Meu palpite | O código que veio | O corpo tem alguma coisa? O quê?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| `/api/jogadores/3` | | | <br> |
| `/api/jogadores/99` | | | <br> |
| `/api/jogadores/abc` | | | <br> |
| `/api/jogador/3` (sem o `es`) | | | <br> |

7. Dois deles deram **404**. Um tem corpo, e o outro não. Qual 404 foi você que programou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Como você sabe? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Experimente: e sem o `if`?**

8. Ponha `//` no começo das quatro linhas do `if`: a do `if`, a do `return NotFound();` e as duas das chaves dele. Execute e peça o **99**. Que código veio? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
9. Esse código quer dizer "deu certo, e não há nada para mostrar". Uma tela que recebe isso avisa a pessoa que o jogador não existe? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
10. Tire as barras. Teste o 99 de novo: voltou o 404? \_\_\_\_\_\_\_\_\_\_

> **Intervalo.** Pense: o servidor não reclamou de nada, e a resposta estava errada. Quem descobriu?

#### Parte C — Algumas (15 min)

11. **Antes de mudar o código**, peça `/api/jogadores?time=Azul`. Voltaram quantos? \_\_\_\_\_\_\_\_ O filtro funcionou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

12. Agora o `Listar` vai ler o que vem depois do `?`. Complete:

```csharp
[HttpGet]
public List<Jogador> Listar(string? time)
{
    if (time == __________)
    {
        return ____________________;
    }

    return jogadores.____________(jogador => jogador.Time == __________).ToList();
}
```

13. Teste. **O palpite vem primeiro:**

| O pedido | Quantos eu acho que voltam | Código | Quantos voltaram |
|---|---|---|---|
| `/api/jogadores` | | | <br> |
| `/api/jogadores?time=Azul` | | | <br> |
| `/api/jogadores?time=Amarelo` | | | <br> |
| `/api/jogadores?time=azul` (minúscula) | | | <br> |
| `/api/jogadores?tme=Azul` (faltou o `i`) | | | <br> |

14. Os dois últimos têm um erro de digitação, e a API não avisou. O que cada um devolveu, e por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — Guarde os pedidos (10 min)

15. Abra o arquivo `ApiDoCampeonato.http` e escreva os pedidos de hoje. Cada pedido começa com `###` e o que você **espera**. Os dois primeiros são o modelo:

```text
### O 3: 200 e o jogador
GET {{ApiDoCampeonato_HostAddress}}/api/jogadores/3

### O 99 não existe: 404
GET {{ApiDoCampeonato_HostAddress}}/api/jogadores/99
```

16. Faça mais três: todos, só os do Azul e os do Amarelo. São **cinco**. Para cada rota, um pedido certo e um que não acha nada.

<div style="break-before: page"></div>

## AT04 — As ordens da oficina

Dupla: ______________________________ e ______________________________

- **Contextualização:** os três primeiros cartões do quadro são de hoje. O supervisor já vai poder ver as ordens, separar as abertas e abrir uma delas.
- **Objetivo:** programar as três rotas `GET` das ordens, como está na tabela de rotas.
- **Tempo estimado:** 65 min (combinar 5, Parte A 24, Parte B 16, Parte C 14, Parte D 6).
- **Recursos:** o projeto da dupla; a pasta `AT04_ParaCopiar`; o código da AT03; `ROTAS.md` e `QUADRO.md`; Postman; Guia do Git, seções 22 e 38.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT03 e o repositório da Aula 19. **Entregáveis:** as três rotas e os pedidos, no GitHub da dupla.
- **Critérios de avaliação:** formativa. Lista B1 a B6, na AT05. Prepara o BE-SA4-CR01 — "Todas as rotas da coleção respondem com o código de status e o formato combinados."
- **Evidências esperadas:** os *commits* das duas pessoas e o arquivo `ApiDaOficina.http`.

**Combinem (5 min).** Hoje vocês trocam: quem foi a Pessoa 2 na Aula 19 é a **Pessoa 1**.

Pessoa 1: ______________________________ Pessoa 2: ______________________________

<img src="../img/revezamento.png" alt="O revezamento. Parte A: a Pessoa 1 digita as ordens e a busca, com pull antes e push depois; a Pessoa 2 dita. Parte B: a Pessoa 2 digita o filtro, com pull antes e push depois; a Pessoa 1 dita. Parte C: a Pessoa 1 cuida dos pedidos, e a Pessoa 2, das rotas e do quadro" width="500">

No quadro, passem para **FAZENDO** o cartão que cada pessoa vai começar.

<div style="break-before: page"></div>

#### Parte A — Ver as ordens e procurar uma (24 min, computador da Pessoa 1)

1. No Terminal, na pasta do projeto: `git pull`. Quem fez o `clone` tem a pasta `api-da-oficina`.
2. Copiem `OrdemDeServico.cs` e `StatusDaOrdem.cs` para `Modelos`. Leiam os dois e respondam:

| Pergunta | Resposta&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| Quais são as três palavras do status? | <br> |
| `string? Tecnico` tem uma interrogação. O que ela avisa? | <br> |

3. Criem o `OrdensController`. O endereço está na **tabela de rotas**. A lista está em `Ordens.txt`.
4. Façam as duas rotas, como na AT03. Atenção: aqui o número se chama `numero`, e não `id`. Em que **três** lugares esse nome aparece?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. Testem no Postman:

| O pedido | Palpite | Veio | O que apareceu |
|---|---|---|---|
| `/api/ordens` | | | \_\_\_\_\_\_ ordens |
| `/api/ordens/12` | | | A máquina: |
| `/api/ordens/99` | | | <br> |

6. Deu certo? Guardem:

```text
git add .
git commit -m "GET /api/ordens e GET /api/ordens/12"
git push
```

#### Parte B — Só as abertas (16 min, computador da Pessoa 2)

1. `git pull`. Que arquivos novos chegaram? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Mudem o `Listar`. Na AT03, o filtro era `string? time`. Aqui o status só pode ser uma das três palavras de `StatusDaOrdem.cs`. Então: `Listar(`\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_` status)`

<div style="break-before: page"></div>

3. Testem no Postman:

| O pedido | Palpite | Veio | Quantas ordens |
|---|---|---|---|
| `/api/ordens?status=Aberta` | | | <br> |
| `/api/ordens?status=Concluida` | | | <br> |
| `/api/ordens?status=Banana` | | | <br> |

4. O time `Amarelo` deu 200 e lista vazia. O status `Banana` deu outro código. Qual? \_\_\_\_\_\_\_\_ Por que é diferente? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Guardem: `git add .`, `git commit -m "Filtro das ordens pelo status"` e `git push`.

#### Parte C — Os pedidos e os papéis (14 min, dois computadores)

**Pessoa 1 — os pedidos**

1. `git pull`. Abra o arquivo `ApiDaOficina.http`.
2. Escreva os pedidos das ordens, com o que se espera em cada um: todas, a 12, a 99, só as abertas e o status `Banana`.
3. `git add .`, `git commit -m "Pedidos das ordens: certos e errados"` e `git push`.

**Pessoa 2 — os papéis**

1. Em `ROTAS.md`, as três rotas de hoje passam de `combinada` para `pronta`. Na linha das abertas, em **Sai**, acrescente o que vocês descobriram sobre o status que não existe.
2. Em `QUADRO.md`, os três cartões vão para **Feito**.
3. `git add .` e `git commit -m "Rotas e quadro da Aula 20"`.
4. **Antes de enviar, traga o que a outra pessoa enviou:** `git pull --no-edit`. Depois, `git push`.

> **Apareceu `rejected`?** Não é grave. Quer dizer: "a outra pessoa enviou antes". Faça o `git pull --no-edit` e o `git push` de novo.

#### Parte D — Funciona nos dois? (6 min)

A Pessoa 1 faz `git pull`, executa e envia os seis pedidos do arquivo. Todos deram o esperado? \_\_\_\_\_\_\_\_\_\_\_\_ Qual não deu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Não deu tempo?** O cartão fica em FAZENDO. Escrevam o novo plano:

O que falta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem faz: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Até quando: \_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT05 — A outra dupla testa

A dupla que testa: ______________________________ e ______________________________

A API é de: ______________________________ e ______________________________

- **Contextualização:** quem escreveu o código testa o que lembra. Quem não escreveu testa o que a **tabela** diz.
- **Objetivo:** conferir a API de outra dupla só com a tabela de rotas na mão.
- **Tempo estimado:** 25 min (trocar 2, testar 12, corrigir 8, conferir 3).
- **Recursos:** o computador da outra dupla, com a API ligada e o Postman aberto.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT04. **Entregáveis:** esta folha, que volta para a dona da API.
- **Critérios de avaliação:** formativa. Lista B1 a B6.
- **Evidências esperadas:** os oito pedidos conferidos e um bilhete.

**1. Escrevam o código esperado em todas as linhas. Só depois enviem (12 min).**

| | O pedido, sempre `GET` | O que o combinado diz | O que veio | Bate? |
|---|---|---|---|---|
| 1 | `/api/ordens` | <br> | | |
| 2 | `/api/ordens/12` | <br> | | |
| 3 | `/api/ordens/99` | <br> | | |
| 4 | `/api/ordens/abc` | <br> | | |
| 5 | `/api/ordens?status=Aberta` | <br> | | |
| 6 | `/api/ordens?status=Concluida` | <br> | | |
| 7 | `/api/ordens?status=Banana` | <br> | | |
| 8 | `/api/ordem/12` (sem o `ns`) | <br> | | |

- **A regra que ninguém pode quebrar:** nas ordens concluídas do pedido 6, todas têm técnico e data? \_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

**2. O bilhete (até 2 min).** Uma coisa que funciona bem e, se houver, uma que não bate com a tabela. Digam o **pedido**, o que **veio** e o que era **esperado**.

Funciona bem: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O pedido \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ deu \_\_\_\_\_\_\_\_\_\_ e devia dar \_\_\_\_\_\_\_\_\_\_

**3. De volta ao lugar (8 min).** Leiam o bilhete e corrijam. Não há o que corrigir? Façam o pedido mais estranho que conseguirem: a API aguenta?

O pedido estranho: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O que voltou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4. A lista da dupla.** Marquem com sinceridade. O docente confere.

| Item | Na nossa API... | Nós | Docente |
|---|---|---|---|
| B1 | `GET /api/ordens` volta 200 e as oito ordens, em JSON. | | |
| B2 | `GET /api/ordens/12` volta 200 e **uma** ordem. A 99 volta 404. | | |
| B3 | `?status=Aberta` volta 200 e só as abertas. Um status que não existe volta 400. | | |
| B4 | o arquivo `ApiDaOficina.http` tem os pedidos das ordens, certos e errados, com o que se espera. | | |
| B5 | `ROTAS.md` e `QUADRO.md` dizem o que a API faz hoje. | | |
| B6 | há *commit* das **duas** pessoas hoje, e a API roda nos dois computadores. | | |

<div style="break-before: page"></div>

## AT06 — Complementar: só os tornos

Dupla: ______________________________ e ______________________________

- **Contextualização:** na Aula 19, o supervisor pediu para ver **só os tornos**. E ele também quer abrir **uma** máquina.
- **Objetivo:** fazer sozinhos a busca e o filtro, agora nos equipamentos.
- **Tempo estimado:** 20 min.
- **Recursos:** o projeto da dupla; o código das ordens; o Material Teórico, seções 4 e 7.
- **Conhecimentos envolvidos:** 3.2.1 GET; 3.3.1 *Query parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT04 completa e enviada. **Entregáveis:** as duas rotas e a tabela atualizada. **Critérios de avaliação:** sem nota.
- **Evidências esperadas:** quatro pedidos com o código esperado.

1. **Primeiro o combinado.** Acrescentem as duas linhas na `ROTAS.md`. Aqui, um rascunho:

| Para... | Método e endereço&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Entra&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | A API faz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Sai&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| ver só os tornos | <br><br> | | | |
| ver a máquina 5 | <br><br> | | | |

2. Mudem o `EquipamentosController`: o `Listar` ganha o filtro, e nasce o `Buscar`.
3. Testem quatro pedidos: os tornos, um tipo que a oficina não tem, a máquina 5 e a máquina 99. Todos deram o esperado? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Guardem os pedidos no `ApiDaOficina.http`, façam o *commit* e o *push*.

**Pensem:** `?tipo=Fresa` deu 200 e lista vazia, e `?status=Banana` deu 400. O que a API sabe sobre o status que não sabe sobre o tipo?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: complete o controller

Nome: ______________________________________

- **Contextualização:** o mesmo `JogadoresController` da AT03, com as linhas já escritas. Em cada item, uma linha está certa e a outra tem um engano comum.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT03. **Tempo estimado:** 25 min, no lugar das Partes B e C.
- **Recursos:** o projeto `AT07_CompleteOController`; Visual Studio; Postman; o tabuleiro da AT02.
- **Requisitos:** a Parte A da AT03. **Entregáveis:** o projeto e esta folha. **Evidências esperadas:** os quatro testes com o código certo.

Copie `AT07_CompleteOController` para `BE\Aula20` e abra o `.csproj`. A porta deste projeto é **5080**. Abra `Controllers\JogadoresController.cs`. Em cada item, **leia as duas linhas**, escolha e tire as duas barras (`//`) da certa.

> **Escolha nos quatro itens antes de executar.** Com linha faltando, o programa não compila.

| | O que a linha faz | Eu&nbsp;escolhi&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Teste | Que código veio&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | O número vem no endereço | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | `/api/jogadores/3` | <br><br> |
| 2 | Procura **um** jogador, que pode não existir | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | `/api/jogadores/99` | <br><br> |
| 3 | A resposta de quem não achou | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | `/api/jogadores/99` | <br><br> |
| 4 | Só os do time pedido | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | `/api/jogadores?time=Azul` | <br><br> |

**Agora sem linha pronta.** Peça `/api/jogadores?time=Roxo`. Quantos voltaram? \_\_\_\_\_\_\_\_ Peça um time que não existe. Que código veio? \_\_\_\_\_\_\_\_

Completem:

- O nome entre as chaves, em `[HttpGet("{id}")]`, é igual ao nome que está em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- `null` quer dizer \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Quando o `FirstOrDefault` devolve `null`, a API responde \_\_\_\_\_\_\_\_
- `string? time`: a interrogação avisa que o filtro \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 5 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| digo quando é 404 e quando é 200 com lista vazia | | | |
| escrevo o método que busca uma coisa pelo número | | | |
| escrevo o filtro que lê o que vem depois do `?` | | | |
| testo o pedido certo e o pedido errado | | | |

**Uma pergunta, sem consultar.** Uma API de filmes tem 20 filmes, do 1 ao 20. Nenhum é de terror. Que código volta?

`GET /api/filmes/50`: \_\_\_\_\_\_\_\_\_\_\_\_&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`GET /api/filmes?genero=Terror`: \_\_\_\_\_\_\_\_\_\_\_\_

**A minha organização:**

- Na Aula 19, eu escrevi o que ia fazer antes de hoje. Fiz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O meu cartão para a Aula 21 é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) a mensagem de erro&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 21:** a API aprende a **receber**. O operador abre uma ordem nova com `POST /api/ordens`, e a API confere os dados antes de guardar. Traga o caderno. Quem foi a Pessoa 1 hoje vira a Pessoa 2.
