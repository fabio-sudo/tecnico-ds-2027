
# Aula 21 — Caderno de atividades

**Programação Back-End (BE) · SA4 — API de ordens de serviço**

> Empresa, pessoas, times, jogos e ordens **fictícios**, criados para fins didáticos. Hoje a API aprende a **receber**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A tela do personagem | Individual, depois em dupla | 20 min | E2 |
| AT02 | O balcão de inscrições | Em grupos de quatro | 30 min | E3 |
| AT03 | A inscrição no campeonato | Cada um no seu computador, junto com o docente | 60 min | E4 e E5 |
| AT04 | Abrir uma ordem | Em dupla, no projeto da dupla | 60 min | E6 |
| AT05 | A outra dupla tenta enganar a API | Duas duplas | 25 min | E7 |
| AT06 | Complementar: cadastrar uma máquina | A dupla que terminar antes | 20 min | Durante a E6 |
| AT07 | Apoio: complete o POST | Individual ou em dupla | 25 min | No lugar da Parte A e do começo da B da AT03, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT05_Testes`, `AT07_CompleteOPost` e, para quem não tem o projeto da Aula 20, `AT03_ApiDoCampeonato`;
- em papel: o `Kit_do_Balcao_AT02`, um por grupo.

**Traga de casa:** o caderno da Aula 20 e a sua conta do GitHub.

**Duas frases para hoje:** *peça só o que a pessoa sabe; o resto é com a API.* E: *certo, 201 e guardou; errado, 400 e nada mudou.*

<div style="break-before: page"></div>

## AT01 — A tela do personagem

Nome: ______________________________________

- **Contextualização:** você vai criar um personagem num jogo on-line. O jogo pergunta algumas coisas e resolve o resto sozinho. Uma API que recebe dados faz o mesmo.
- **Objetivo:** separar o que a **pessoa** informa do que o **sistema** decide.
- **Tempo estimado:** 20 min (sozinho 5, em dupla 8, a turma 7).
- **Recursos:** lápis e papel. Computador fechado.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** as Aulas 14 e 20. **Entregáveis:** esta folha.
- **Critérios de avaliação:** formativa, sem nota.
- **Evidências esperadas:** as três tabelas e a frase do fim.

<img src="../img/personagem.png" alt="A tela do jogo Reino de Aço com o personagem pronto. Nome: Luna. Classe: Arqueira. Número do personagem: 48213. Nível: 1. Moedas: 100. Criado em: 30/08/2027" width="480">

**1. Sozinho: quem preenche? (5 min)** Marque um X.

| O dado | A pessoa escreve | O jogo decide | Por quê?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| Nome | | | <br> |
| Classe | | | <br> |
| Número do personagem | | | <br> |
| Nível | | | <br> |
| Moedas | | | <br> |
| Criado em | | | <br> |

<div style="break-before: page"></div>

**2. Em dupla: chegaram três formulários (4 min).** O que o jogo faz com cada um?

| | O que veio | Cria o personagem? | O que o jogo responde ou guarda?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| A | nome: **Bento** · classe: **Guerreiro** | | <br><br> |
| B | nome: *(em branco)* · classe: **Maga** | | <br><br> |
| C | nome: **Zeca** · classe: **Arqueiro** · nível: **99** | | <br><br> |

**3. Agora é a oficina (4 min).** O operador vai abrir uma ordem de serviço. A ordem tem seis dados. Quem preenche cada um?

| O dado da ordem | O operador escreve | A API decide | Com que valor a ordem começa?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| número | | | <br> |
| equipamento | | | <br> |
| problema | | | <br> |
| status | | | <br> |
| técnico | | | <br> |
| concluída em | | | <br> |

- Então o formulário da oficina só precisa de \_\_\_\_\_\_\_\_ campos: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Se o formulário tivesse o campo **status**, o que um operador apressado poderia fazer? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — O balcão de inscrições

Grupo: ________________________________________________________________

- **Contextualização:** o campeonato abriu inscrições. O balcão é a API. Os cartões são os pedidos. Quem atende só pode fazer o que está na folha de conferência.
- **Objetivo:** viver, no papel, o que a API faz com um `POST`: conferir, guardar e responder.
- **Tempo estimado:** 30 min (a explicação 5, a rodada 1 em 6, a rodada 2 em 11, a turma 8).
- **Recursos:** o `Kit_do_Balcao_AT02`: oito cartões, a conferência, duas folhas da rodada 1 e o caderno do balcão.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.4.6 *Content-Type*; 3.4.7 *application/json*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48); BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a AT01. **Entregáveis:** o caderno do balcão e esta folha.
- **Critérios de avaliação:** formativa, sem nota.
- **Evidências esperadas:** os oito cartões respondidos e a tabela da rodada 2.

**A regra do balcão:** a cada pedido, **troca quem atende**. É assim que a API funciona.

**Rodada 1 — Cada atendente com a sua folha (6 min).** Usem só os cartões 1 e 2.

1. O primeiro atendente recebe o cartão 1, confere, escreve na **sua** folha, responde, dobra a folha e guarda no bolso.
2. O segundo atendente faz o mesmo com o cartão 2, na folha **dele**.
3. Agora outra pessoa pergunta a um terceiro atendente: "**quem está inscrito?**"

| Pergunta | Resposta&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| Que número a Nina recebeu? E o Otto? | <br><br> |
| O terceiro atendente sabe da Nina e do Otto? | <br><br> |
| O que vocês mudariam no balcão? | <br><br> |

<div style="break-before: page"></div>

**Rodada 2 — Um caderno só, que fica no balcão (11 min).** Joguem fora as respostas da rodada 1. Agora valem os **oito** cartões, na ordem. A cada cartão, troca quem atende.

| Cartão | 201, 400 ou 415? | Número | Mudou o caderno? | Qual foi o aviso?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | | | | <br> |
| 2 | | | | <br> |
| 3 | | | | <br> |
| 4 | | | | <br> |
| 5 | | | | <br> |
| 6 | | | | <br> |
| 7 | | | | <br> |
| 8 | | | | <br> |

**Conversem e escrevam:**

- No cartão 5, a Rita escolheu o número 1 e trouxe 50 gols. O que ficou no caderno? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Os cartões 1 e 8 são iguais. O balcão recusou o segundo? \_\_\_\_\_\_\_\_\_\_\_\_ Quantas Ninas há agora? \_\_\_\_\_\_\_\_
- O cartão 6 dá para entender. Por que o balcão recusou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Completem a frase:** "Certo: \_\_\_\_\_\_\_\_ e guardou. Errado: \_\_\_\_\_\_\_\_ e \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_."

<div style="break-before: page"></div>

## AT03 — A inscrição no campeonato

Nome: ______________________________________

- **Contextualização:** o balcão agora é o seu programa. O `JogadoresController` da Aula 20 já lista e busca. Hoje ele inscreve.
- **Objetivo:** receber um jogador novo, guardar, responder 201 e recusar com 400 o que falta.
- **Tempo estimado:** 60 min (antes do intervalo 35, depois do intervalo 25).
- **Recursos:** o seu `ApiDoCampeonato` da Aula 20; Visual Studio; Postman, sem conta; Material Teórico, seções 2 a 7 e 10.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.4.6 *Content-Type*; 3.4.7 *application/json*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48).
- **Requisitos:** a AT02 e a AT03 da Aula 20. **Entregáveis:** o projeto com o `POST`.
- **Critérios de avaliação:** formativa, sem nota. O palpite é escrito **antes** do teste.
- **Evidências esperadas:** os três pedidos novos no arquivo `.http`, com o código certo.

#### Parte A — O formulário e o método (20 min)

1. Abra o seu `ApiDoCampeonato`. Não tem, ou não terminou? Copie a pasta `AT03_ApiDoCampeonato` para `BE\Aula21`.
2. Em `Modelos`, crie a classe `NovoJogador.cs`. Dentro do `namespace`, escreva os **três** dados que a pessoa sabe. O primeiro está pronto:

```csharp
public class NovoJogador
{
    public string Nome { get; set; } = "";
    public string ____________________________
    public string ____________________________
}
```

3. Repare: aqui **não** há `private` antes do `set`. Quem vai preencher o formulário? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. No alto do `JogadoresController`, antes da lista, guarde o número da vez: `private int proximoId = 7;`

<div style="break-before: page"></div>

5. No fim da classe, depois do `Buscar`, escreva o método. Complete:

```csharp
[Http__________]
public ActionResult<Jogador> Inscrever(______________ novo)
{
    Jogador jogador = new Jogador(proximoId, novo.Nome, __________, __________, ____);
    jogadores.________(jogador);
    proximoId++;

    return Created($"/api/jogadores/{jogador.Id}", jogador);
}
```

6. **Ctrl + F5**. No Postman, monte o pedido com a **sua** porta: método (1), endereço (2), aba **Body** (3), **raw** (4), **JSON** no lugar de *Text* (5). Escreva o corpo e clique em **Send** (6).

<img src="../img/postman_post.png" alt="O Postman com seis marcas: 1, o método POST; 2, o endereço localhost:5080/api/jogadores; 3, a aba Body; 4, raw; 5, JSON; 6, o botão Send. No corpo, nome Nina, time Roxo e posição Ala" width="430">

Que código voltou? \_\_\_\_\_\_\_\_\_\_ Que número a Nina recebeu? \_\_\_\_\_\_\_\_ Na resposta, abra a aba **Headers**: o que está escrito em `Location`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — A lista que esquece (15 min)

7. **O palpite vem primeiro.** Envie nesta ordem:

| | O pedido | Meu palpite | O que veio&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| a | `GET /api/jogadores`: quantos são? | | <br> |
| b | `POST` da Nina outra vez: que número ela recebe? | | <br> |
| c | `GET /api/jogadores/7`: que código? | | <br> |

8. Voltou 201, e a Nina não está na lista. Que rodada da AT02 é esta? \_\_\_\_\_\_\_\_\_\_\_\_ Quem levou o caderno? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

9. Escreva a palavra **`static`** depois de `private`, nos **dois** campos: o número e a lista. Execute e repita:

| | O pedido | Meu palpite | O que veio&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| a | `POST` da Nina | | <br> |
| b | `POST` do Otto, do Azul, gol | | <br> |
| c | `GET /api/jogadores`: quantos são? | | <br> |

10. Feche a janela preta, execute de novo e peça a lista. Quantos são? \_\_\_\_\_\_\_\_ O que o `static` **não** faz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **Intervalo.** Pense: que coisa errada alguém poderia mandar nesse formulário?

#### Parte C — Recusar (15 min)

11. **Antes de mudar o código**, mande um corpo **sem o nome**: só `time` e `posicao`. Que código voltou? \_\_\_\_\_\_\_\_ O que ficou guardado no nome? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
12. No formulário, ponha uma regra em cima de cada dado. A primeira está pronta. Escreva as mensagens dos outros dois:

```csharp
[Required(ErrorMessage = "Escreva o nome do jogador.")]
public string Nome { get; set; } = "";

[Required(ErrorMessage = "________________________________")]
public string Time { get; set; } = "";

[Required(ErrorMessage = "________________________________")]
public string Posicao { get; set; } = "";
```

13. O `Required` ficou sublinhado de vermelho? Falta esta linha no alto do arquivo: `using System.ComponentModel.DataAnnotations;`

<div style="break-before: page"></div>

14. Execute e teste. **O palpite vem primeiro:**

| O corpo | Meu palpite | Código | Que avisos vieram em `errors`?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| sem o nome | | | <br> |
| `"nome": "   "` (só espaços) | | | <br> |
| `{}` (vazio) | | | <br> |
| a Nina, completa | | | <br> |
| a Nina, sem a vírgula depois de `"Nina"` | | | <br> |

15. Peça a lista. Quantos jogadores entraram com os cinco pedidos? \_\_\_\_\_\_\_\_ Você escreveu algum `if`? \_\_\_\_\_\_\_\_ Quem conferiu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — Guarde os pedidos (10 min)

16. No `ApiDoCampeonato.http`, escreva os pedidos de hoje. O `POST` tem duas novidades: a linha do `Content-Type` e **uma linha em branco antes do corpo**:

```text
### Inscrever a Nina: 201 e a jogadora
POST {{ApiDoCampeonato_HostAddress}}/api/jogadores
Content-Type: application/json

{
    "nome": "Nina",
    "time": "Roxo",
    "posicao": "Ala"
}
```

17. Faça mais dois: um **sem o nome**, que espera 400, e a lista depois dos dois. Quantos jogadores a lista deve ter? \_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT04 — Abrir uma ordem

Dupla: ______________________________ e ______________________________

- **Contextualização:** o cartão `POST /api/ordens` é de hoje. O operador da prensa vai abrir a ordem sozinho, sem telefonar para ninguém.
- **Objetivo:** programar a rota que abre uma ordem, como está na tabela de rotas, e recusar a ordem incompleta.
- **Tempo estimado:** 60 min (combinar 5, Parte A 22, Parte B 14, Parte C 13, Parte D 6).
- **Recursos:** o projeto da dupla; o código da AT03; `ROTAS.md` e `QUADRO.md`; Postman; Guia do Git, seções 22 e 38.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.4.6 *Content-Type*; 3.4.7 *application/json*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT03 e as rotas da Aula 20. **Entregáveis:** a rota `POST` e os pedidos, no GitHub da dupla.
- **Critérios de avaliação:** formativa. Lista C1 a C6, na AT05. Prepara o BE-SA4-CR01 — "Todas as rotas da coleção respondem com o código de status e o formato combinados."
- **Evidências esperadas:** os *commits* das duas pessoas e o arquivo `ApiDaOficina.http`.

**Combinem (5 min).** Hoje vocês trocam: quem foi a Pessoa 2 na Aula 20 é a **Pessoa 1**.

Pessoa 1: ______________________________ Pessoa 2: ______________________________

<img src="../img/revezamento.png" alt="O revezamento. Parte A: a Pessoa 1 digita o formulário e o POST, com pull antes e push depois; a Pessoa 2 dita. Parte B: a Pessoa 2 digita as regras, com pull antes e push depois; a Pessoa 1 dita. Parte C: a Pessoa 1 cuida dos pedidos, e a Pessoa 2, das rotas e do quadro" width="500">

No quadro, passem o cartão para **FAZENDO**.

<div style="break-before: page"></div>

#### Parte A — A API recebe (22 min, computador da Pessoa 1)

1. No Terminal, na pasta do projeto: `git pull`.
2. Leiam a linha do `POST /api/ordens` em `ROTAS.md` e completem:

| O que a tabela diz | A resposta de vocês&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| **Entra**: quais dados? | <br><br> |
| **A API faz**: o quê? | <br><br> |
| **Sai**: que códigos? | <br><br> |

3. Em `Modelos`, criem a classe `NovaOrdem.cs`, com os dados que **entram**. Só eles.
4. No `OrdensController`: o número da vez e a lista viram `static`. A última ordem pronta é a 15. O número da vez começa em \_\_\_\_\_\_\_\_
5. Escrevam o método `Abrir`, como o `Inscrever` da AT03. O construtor da ordem pede seis dados, nesta ordem:

| 1 número | 2 equipamento | 3 problema | 4 status | 5 técnico | 6 concluída em |
|---|---|---|---|---|---|
| `proximoNumero` | <br><br> | <br><br> | `StatusDaOrdem.`\_\_\_\_\_\_\_\_\_\_ | <br><br> | <br><br> |

6. Testem no Postman, com o equipamento `TORNO-01` e um problema inventado por vocês:

| O pedido | Palpite | Veio | O que conferir |
|---|---|---|---|
| `POST /api/ordens` | | | O número: \_\_\_\_\_\_ O status: \_\_\_\_\_\_\_\_\_\_ |
| `GET /api/ordens` | | | Quantas são: \_\_\_\_\_\_ |
| `GET /api/ordens/16` | | | O problema é o de vocês? \_\_\_\_\_\_ |

7. Deu certo? Guardem:

```text
git add .
git commit -m "POST /api/ordens: abrir uma ordem"
git push
```

<div style="break-before: page"></div>

#### Parte B — A API recusa (14 min, computador da Pessoa 2)

1. `git pull`. Que arquivo novo chegou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Combinem as duas mensagens. Elas são para o **operador**, que está ao lado da máquina e não sabe programar:

- Sem o equipamento: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Sem o problema: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Ponham as regras na `NovaOrdem.cs`. Testem:

| O corpo | Palpite | Veio | Que aviso voltou?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| sem o problema | | | <br> |
| `"equipamento": ""` | | | <br> |
| `{}` | | | <br> |

4. Peçam a lista. Alguma ordem incompleta entrou? \_\_\_\_\_\_\_\_\_\_
5. Guardem: `git add .`, `git commit -m "Recusar ordem sem equipamento ou sem problema"` e `git push`.

#### Parte C — Os pedidos e os papéis (13 min, dois computadores)

**Pessoa 1 — os pedidos**

1. `git pull`. Abra o arquivo `ApiDaOficina.http`.
2. Escreva quatro pedidos, com o que se espera em cada um: uma ordem certa, a ordem 16, uma sem o problema e uma com o equipamento vazio.
3. `git add .`, `git commit -m "Pedidos do POST: certo e errados"` e `git push`.

**Pessoa 2 — os papéis**

1. Em `ROTAS.md`, a rota passa de `combinada` para `pronta`. Em **Sai**, acrescente o que vocês descobriram sobre a etiqueta `Location` e sobre a mensagem.
2. Em `QUADRO.md`, o cartão vai para **Feito**.
3. `git add .` e `git commit -m "Rotas e quadro da Aula 21"`.
4. **Antes de enviar, traga o que a outra pessoa enviou:** `git pull --no-edit`. Depois, `git push`.

<div style="break-before: page"></div>

#### Parte D — Funciona nos dois? (6 min)

A Pessoa 1 faz `git pull`, executa e envia os quatro pedidos novos. Todos deram o esperado? \_\_\_\_\_\_\_\_\_\_\_\_ Qual não deu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

> **A ordem 16 deu 404?** O programa foi ligado agora, e a lista voltou ao começo. Envie primeiro o pedido que cria.

**Não deu tempo?** O cartão fica em FAZENDO. Escrevam o novo plano:

O que falta: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem faz: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Até quando: \_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT05 — A outra dupla tenta enganar a API

A dupla que testa: ______________________________ e ______________________________

A API é de: ______________________________ e ______________________________

- **Contextualização:** quem defende um pênalti treina com quem quer fazer o gol. Hoje a outra dupla quer fazer a sua API guardar uma ordem errada.
- **Objetivo:** conferir se a API aceita o certo, recusa o errado e **não guarda nada** quando recusa.
- **Tempo estimado:** 25 min (trocar 2, testar 12, corrigir 8, conferir 3).
- **Recursos:** o computador da outra dupla, com a API **recém-ligada**; o arquivo `TesteDaOutraDupla.http`, da pasta `AT05_Testes`; Postman.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.4.6 *Content-Type*; 3.4.7 *application/json*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT04. **Entregáveis:** esta folha, que volta para a dona da API.
- **Critérios de avaliação:** formativa. Lista C1 a C6.
- **Evidências esperadas:** os oito pedidos conferidos e um bilhete.

**1. Escrevam o código esperado em todas as linhas. Só depois enviem, na ordem (12 min).** Os sete primeiros estão prontos no `TesteDaOutraDupla.http`. Enviem de lá ou copiem o corpo para o Postman.

| | O pedido | O que o combinado diz | O que veio | Bate? |
|---|---|---|---|---|
| 1 | `POST`: uma ordem certa | <br> | | |
| 2 | `GET`: a ordem que nasceu | <br> | | |
| 3 | `POST`: sem o problema | <br> | | |
| 4 | `POST`: o problema só com espaços | <br> | | |
| 5 | `POST`: o esperto escolheu o número 1 e o status `Concluida` | <br> | | |
| 6 | `POST`: falta uma vírgula | <br> | | |
| 7 | `POST`: uma máquina que a oficina não tem | <br> | | |
| 8 | `GET /api/ordens`: a lista inteira | <br> | | |

- A lista começou com oito ordens. Quantas são agora? \_\_\_\_\_\_\_\_ Quantas deveriam ser, pela tabela? \_\_\_\_\_\_\_\_
- Olhem a ordem do pedido 5. Que número e que status ela tem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O pedido 7 entrou? \_\_\_\_\_\_\_\_\_\_ O que faltou a API conferir? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**2. O bilhete (até 2 min).** Digam o **pedido**, o que **veio** e o que era **esperado**. Leiam as mensagens de erro: o operador entenderia?

Funciona bem: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O pedido \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ deu \_\_\_\_\_\_\_\_\_\_ e devia dar \_\_\_\_\_\_\_\_\_\_

A mensagem que pode melhorar: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3. De volta ao lugar (8 min).** Leiam o bilhete e corrijam o que não bate. **O pedido 7 não é para corrigir hoje**: escrevam um cartão novo no `QUADRO.md`, em **A fazer**, com o que falta conferir.

O cartão novo: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4. A lista da dupla.** Marquem com sinceridade. O docente confere.

| Item | Na nossa API... | Nós | Docente |
|---|---|---|---|
| C1 | `POST /api/ordens` com os dois dados volta 201, a ordem criada e a etiqueta `Location`. | | |
| C2 | a ordem nova aparece na lista, com número novo e status `Aberta`. | | |
| C3 | sem equipamento ou sem problema volta 400, com um aviso claro, e nada é guardado. | | |
| C4 | o operador não consegue escolher o número nem o status. | | |
| C5 | o arquivo `ApiDaOficina.http`, a `ROTAS.md` e o `QUADRO.md` dizem o que a API faz hoje. | | |
| C6 | há *commit* das **duas** pessoas hoje, e a API roda nos dois computadores. | | |

<div style="break-before: page"></div>

## AT06 — Complementar: cadastrar uma máquina

Dupla: ______________________________ e ______________________________

- **Contextualização:** a oficina comprou uma fresa. Hoje, para ela entrar na lista, é preciso mudar o código.
- **Objetivo:** fazer sozinhos um `POST` com um dado que é **número**.
- **Tempo estimado:** 20 min.
- **Recursos:** o projeto da dupla; o código das ordens; o Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 3.2.2 POST; 3.3.2 *Body parameters*; 3.4.6 *Content-Type*; 3.4.7 *application/json*; 3.6.2 2XX — Códigos de sucesso; 3.6.4 4XX — Erros originados no cliente (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT12 — Desenvolver API (*web services*) para integração de dados entre plataformas (PC p. 48); BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48).
- **Requisitos:** a AT04 enviada. **Entregáveis:** a rota e a tabela. **Critérios de avaliação:** sem nota.
- **Evidências esperadas:** três pedidos com o código esperado.

1. **Primeiro o combinado.** Acrescentem a linha na `ROTAS.md`. Aqui, um rascunho:

| Para... | Método e endereço | Entra&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | A API faz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Sai&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| cadastrar uma máquina | <br><br> | | | |

2. Criem `NovoEquipamento.cs`: nome, tipo e ano (`int`). No `EquipamentosController`, o método `Cadastrar`.
3. Só com `[Required]` no nome e no tipo, mandem uma máquina **sem o ano**. Que ano ficou? \_\_\_\_\_\_\_\_
4. Ponham no ano a regra da seção 9 e testem de novo. Que código voltou? \_\_\_\_\_\_\_\_\_\_
5. Guardem os pedidos no `ApiDaOficina.http`, façam o *commit* e o *push*.

**Pensem:** a faixa vai até \_\_\_\_\_\_\_\_. O que acontece com essa regra no ano que vem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: complete o POST

Nome: ______________________________________

- **Contextualização:** o mesmo `JogadoresController` da AT03, com as linhas já escritas. Em cada item, uma linha está certa e a outra tem um engano comum.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT03. **Tempo estimado:** 25 min, no lugar da Parte A e do começo da Parte B.
- **Recursos:** o projeto `AT07_CompleteOPost`; Visual Studio; Postman; o caderno do balcão da AT02.
- **Requisitos:** a AT02. **Entregáveis:** o projeto e esta folha. **Evidências esperadas:** os quatro testes com o resultado certo.

Copie `AT07_CompleteOPost` para `BE\Aula21` e abra o `.csproj`. A porta deste projeto é **5080**. Abra `Controllers\JogadoresController.cs`. Em cada item, **leia as duas linhas**, escolha e tire as duas barras (`//`) da certa.

> **Escolha nos quatro itens antes de executar.** Com linha faltando, o programa não compila.

| | O que a linha faz | Eu&nbsp;escolhi&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Teste | O que veio&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|---|
| 1 | Guarda o número da próxima ficha | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | Mande a Nina **duas** vezes: os números são | <br><br> |
| 2 | Diz que o método **cria** | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | `POST /api/jogadores`: o código é | <br><br> |
| 3 | Faz o jogador com os dados do formulário | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | Leia o corpo: o nome é | <br><br> |
| 4 | A resposta de quem criou | (&nbsp;)&nbsp;1ª&nbsp;&nbsp;(&nbsp;)&nbsp;2ª | Aba **Headers**: `Location` é | <br><br> |

**Agora sem linha pronta.** Abra `Modelos\NovoJogador.cs`: as regras já estão lá. Mande um corpo sem o time. Que código e que aviso voltaram?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Completem:

- O formulário só tem \_\_\_\_\_\_\_\_ dados, porque o número e os gols são com \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- `static` quer dizer: um só para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- Certo: \_\_\_\_\_\_\_\_ e guardou. Errado: \_\_\_\_\_\_\_\_ e nada mudou.

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 5 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| digo quais dados a pessoa manda e quais a API decide | | | |
| escrevo o método que cria e responde 201 | | | |
| explico por que a lista precisa do `static` | | | |
| ponho a regra e a mensagem em cima do dado | | | |

**Uma pergunta, sem consultar.** Uma API de filmes recebe um filme novo. O corpo veio sem o título. Que código volta? \_\_\_\_\_\_\_\_\_\_\_\_ Quantos filmes entraram na lista? \_\_\_\_\_\_\_\_\_\_\_\_

Quem dá o número do filme: a pessoa ou a API? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**A minha organização:**

- Na Aula 20, eu escrevi qual era o meu cartão de hoje. Fiz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O meu cartão para a Aula 22 é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) a mensagem de erro&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 22:** a ordem completa o ciclo. O técnico inicia e conclui, e a repetida pode ser apagada: `PUT`, `PATCH` e `DELETE`. Traga o caderno. Quem foi a Pessoa 1 hoje vira a Pessoa 2.
