# Aula 13 — Caderno de atividades

**Programação Back-End (BE) · SA3 — Qual framework a Horizonte deve adotar?**

> Empresa, pessoas, times e dados **fictícios**, criados para fins didáticos. Hoje **não se digita C\#**: os programas vêm prontos. O trabalho é observar, prever e explicar. Crie a pasta `BE\Aula13` para os arquivos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | O mapa do pedido: antes (Parte A) e depois (Parte B) | Individual | 5 + 15 min | E1 e E6 |
| AT02 | O que ficou do primeiro semestre | Individual | 15 min | E1 |
| AT03 | Na lanchonete | Grupo de quatro | 30 min | E2 |
| AT04 | O site do campeonato por dentro | Em dupla | 42 min | E3 |
| AT05 | A oficina no navegador | Em dupla | 30 min | E5 |
| AT06 | A pergunta da pesquisa | Dupla nova | 30 min | E7 |
| AT07 | Complementar: a resposta por escrito | Individual | 15 min | Para quem terminar antes |
| AT08 | Apoio: a AT04 com pistas | Em dupla | 42 min | No lugar da AT04, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT04_SiteDoCampeonato` e `AT05_OficinaNaWeb`;
- em papel: o `Kit_da_Lanchonete_AT03`, um por grupo. O fechamento (E8) está na última página.

**O que você traz:** o `ordens.json` da oficina da sua dupla (Aula 12). Sem ele, use o que vem pronto na AT05.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`): Visual Studio, seções 9 (erros) e 10 (abrir um projeto).

#### A regra dos três, a partir de hoje

Travou? Antes de chamar o docente, tente **três** coisas, nesta ordem:

1. **O material:** este caderno e o Material Teórico.
2. **A tela:** a janela do servidor e o F12 dizem o que aconteceu.
3. **Uma pessoa** da turma.

Na hora de chamar, conte o que você já tentou. Ninguém fica travado mais de 5 minutos.

<div style="break-before: page"></div>

## AT01 — O mapa do pedido

Nome: ______________________________________

- **Contextualização:** o painel da oficina pode ficar em outra cidade. O placar do campeonato aparece no celular de todo mundo. Como a informação chega até lá?
- **Objetivo:** explicar o caminho de um pedido, do endereço digitado até a página na tela.
- **Tempo estimado:** Parte A, 5 min; Parte B, 10 min mais 5 de correção.
- **Recursos:** lápis e papel.
- **Conhecimentos envolvidos:** 1.1 Definição e 1.3 Características (do ambiente de desenvolvimento web); 3.1 Definição (do protocolo HTTP) (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** nenhum para a Parte A; as AT03, AT04 e AT05 para a Parte B.
- **Entregáveis:** esta folha, com as duas partes.
- **Critérios de avaliação:** formativa, sem nota. Os seis passos estão em ordem e com os nomes certos.
- **Evidências esperadas:** o mapa da Parte B completo.

#### Parte A — O meu palpite (antes de tudo, 5 min)

Você digitou o endereço de um site e apertou Enter. **O que aconteceu até a página aparecer?** Desenhe, com setas. Não pesquise e não apague: aqui não existe resposta errada.

<br><br><br><br><br><br><br><br><br><br><br><br><br><br>

Quanta certeza você tem do seu desenho?&nbsp;&nbsp;&nbsp; ( ) Muita&nbsp;&nbsp;&nbsp; ( ) Mais ou menos&nbsp;&nbsp;&nbsp; ( ) Chutei

<div style="break-before: page"></div>

#### Parte B — O que eu sei agora (E6, 10 min)

Sem olhar o Material Teórico, complete o mapa. Nas caixas de cima, escreva **quem** é ou **o que** passa. Embaixo, escreva o que acontece em cada passo.

<img src="img/mapa_em_branco.png" alt="Mapa para completar. À esquerda, uma janela com um espaço para o endereço, número 1, e um espaço para o nome. Uma seta laranja vai para a direita, com os números 2 e 3 e um espaço. No centro à direita, um gabinete com um espaço para o nome, número 4, ligado a uma folha com um espaço. Uma seta verde volta para a esquerda, com o número 5 e um espaço. Embaixo, o número 6 com a frase: falta alguma coisa, o navegador volta ao passo, espaço. No rodapé, seis quadros numerados com três linhas cada" width="640">

Agora volte à Parte A e compare.

O que eu já sabia: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O que mudou no meu desenho: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT02 — O que ficou do primeiro semestre

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

- **Contextualização:** depois das férias, todo time faz um treino leve para ver como cada pessoa voltou. Este é o nosso.
- **Objetivo:** mostrar o que você lembra de classes, listas, JSON e Git, para o docente ajustar as próximas aulas.
- **Tempo estimado:** 15 min (10 para responder, 5 para conferir).
- **Recursos:** lápis e papel. Computador fechado, sem consulta.
- **Conhecimentos envolvidos:** 4 Programação orientada a objetos (PC p. 49-50); 8.6 Manipulação de dados utilizando JSON (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** as Aulas 1 a 12. **Entregáveis:** esta folha.
- **Critérios de avaliação:** diagnóstica, **sem nota**. "Não lembro" é uma resposta útil: escreva sem medo.
- **Evidências esperadas:** as seis respostas.

**1.** O que aparece na tela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quantos **objetos** foram criados? \_\_\_\_\_\_

<!-- programa: retomada_objetos -->
```csharp
Jogador bia = new Jogador("Bia");
Jogador caio = new Jogador("Caio");
bia.MarcarGol();
bia.MarcarGol();
Console.WriteLine($"{bia.Nome} {bia.Gols}, {caio.Nome} {caio.Gols}");

class Jogador
{
    public string Nome { get; private set; }
    public int Gols { get; private set; }

    public Jogador(string nome)
    {
        Nome = nome;
    }

    public void MarcarGol()
    {
        Gols = Gols + 1;
    }
}
```

**2.** Na classe acima, alguém escreve no `Program.cs`: `caio.Gols = 10;`. O que acontece, e por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**3.** A lista `time` tem uma `Goleira` e uma `Ala`. As duas herdam de `Atleta` e têm o **seu** `Treinar()`. O que este `foreach` **não** precisa perguntar?

```csharp
foreach (Atleta atleta in time)
{
    Console.WriteLine(atleta.Treinar());
}
```

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4.** Que pergunta esta linha responde? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

```csharp
List<Jogador> lista = jogadores.Where(j => j.Gols > 1).ToList();
```

**5.** Este JSON tem **dois** erros. Marque os dois.

```csharp
{
  "Casa": "Azul"
  "GolsCasa": 2,
  "Visitante": Verde
}
```

**6.** Hoje é dia de mexer no projeto da dupla. Numere os comandos, do começo ao fim do dia:

( &nbsp;&nbsp; ) `git push` &nbsp;&nbsp;&nbsp; ( &nbsp;&nbsp; ) `git add .` &nbsp;&nbsp;&nbsp; ( &nbsp;&nbsp; ) `git pull` &nbsp;&nbsp;&nbsp; ( &nbsp;&nbsp; ) `git commit -m "..."`

**Para o docente se planejar** (só ele lê). Fora da escola, para estudar, eu tenho computador:&nbsp;&nbsp;&nbsp; ( ) sempre&nbsp;&nbsp;&nbsp; ( ) às vezes&nbsp;&nbsp;&nbsp; ( ) não. Internet:&nbsp;&nbsp;&nbsp; ( ) sempre&nbsp;&nbsp;&nbsp; ( ) às vezes&nbsp;&nbsp;&nbsp; ( ) não.

<div style="break-before: page"></div>

## AT03 — Na lanchonete

- **Contextualização:** antes da tela, o corpo. O que acontece no balcão de uma lanchonete é o que acontece na web, passo por passo.
- **Objetivo:** encenar um pedido e a sua resposta, e dar a cada parte o nome que ela tem na web.
- **Tempo estimado:** 30 min (papéis 4, rodadas 16, de volta à web 8, os nomes certos 2).
- **Recursos:** o `Kit_da_Lanchonete_AT03` (3 folhas por grupo), tesoura e lápis.
- **Conhecimentos envolvidos:** 1.1 Definição e 1.3 Características (do ambiente de desenvolvimento web); 3.1 Definição (do protocolo HTTP) (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** as duas tabelas, uma por grupo.
- **Critérios de avaliação:** formativa, sem nota. O grupo diferencia "não temos" de "ninguém respondeu".
- **Evidências esperadas:** as tabelas preenchidas e a fala do grupo.

**Os papéis:** cliente, garçom, cozinha e observador. **Troquem a cada rodada.** O pedido vai **só pelo papel**: cliente e cozinha não se falam.

#### As cinco rodadas (cerca de 3 min cada)

| Rodada | O que o cliente faz | Papéis que saíram | O que voltou na bandeja | A cozinha trabalhou? |
|---|---|---|---|---|
| 1. O pedido certo | Pede **um X-salada** | | | |
| 2. O combo | Pede **X-salada, batata e suco**: um papel para cada coisa | | | |
| 3. Fora do cardápio | Pede **uma pizza** | | | |
| 4. A cozinha fechou | Pede uma batata. A cozinha vira de costas e **não responde nada** | | | |
| 5. O preço riscado | Risca o **seu** cardápio, "X-salada R$ 2", e pede a conta do X-salada | | | |

**Conversem:**

1. Nas rodadas 3 e 4, o cliente ficou sem comida. O que foi **diferente** para ele?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Na rodada 5, quanto o cliente paga? Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Entre um pedido e outro, o que a cozinha fez? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### De volta à web (8 min)

Liguem com um traço.

| Na lanchonete |&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;| Na web |
|---|---|---|
| Cliente • | | • Resposta |
| Papel do pedido • | | • Servidor |
| Garçom • | | • HTTP |
| O jeito combinado de preencher o papel • | | • Navegador |
| Cozinha • | | • Os dados (o banco, o arquivo) |
| Lista da cozinha • | | • Requisição |
| Bandeja • | | • Rede |

<div style="break-before: page"></div>

## AT04 — O site do campeonato por dentro

Dupla: ______________________________ e ______________________________

- **Contextualização:** o placar da rodada está num site. Hoje vocês ficam dos **dois lados**: no navegador, como quem visita, e na janela do servidor, como quem responde.
- **Objetivo:** ver pedidos e respostas de verdade, na janela do servidor e no F12, e explicar o que cada lado faz.
- **Tempo estimado:** 42 min (Parte A 10, Parte B 12, Parte C 20).
- **Recursos:** o projeto `AT04_SiteDoCampeonato`; Visual Studio; Microsoft Edge ou Chrome.
- **Conhecimentos envolvidos:** 1.1 Definição e 1.3 Características (do ambiente de desenvolvimento web); 3.1 Definição (do protocolo HTTP) (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT03. **Entregáveis:** estas folhas preenchidas.
- **Critérios de avaliação:** formativa, sem nota. O palpite é escrito **antes** de testar; a explicação usa o que apareceu na tela.
- **Evidências esperadas:** as tabelas das três partes.

#### Parte A — Quantos pedidos cabem numa página? (10 min)

1. Copiem a pasta `AT04_SiteDoCampeonato` para `BE\Aula13`. Abram o `.csproj` no Visual Studio e executem com **Ctrl + F5**.
2. Aparecem **duas** janelas: a **preta** é o servidor; a outra é o navegador, com o placar. Se o navegador não abrir sozinho, abram e digitem `localhost:5080`.

> **Não fechem a janela preta.** Fechar a janela é desligar o servidor.

3. **Antes de olhar a janela preta:** vocês abriram **uma** página. Quantos pedidos o servidor recebeu? Palpite: \_\_\_\_\_\_\_\_
4. Agora olhem. Os pedidos da página, um por linha:

| O que foi pedido | O que é, na página | O que foi pedido | O que é, na página |
|---|---|---|---|
| 1. `GET /` | | 4. | |
| 2. | | 5. | |
| 3. | | 6. | |

5. Apertem **F5** no navegador. Quantas linhas **novas** chegaram? \_\_\_\_\_\_\_\_ Fechem a aba, esperem 10 segundos. Chegou alguma? \_\_\_\_\_\_\_\_
6. Completem: o servidor só trabalha quando \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte B — Um pedido por dentro (12 min)

1. No navegador, digitem `localhost:5080/api/jogos`. É o mesmo placar, em outro formato. Qual? \_\_\_\_\_\_\_\_\_\_\_\_ Quem gosta de ler assim: uma pessoa ou um programa? \_\_\_\_\_\_\_\_\_\_\_\_
2. Apertem **F12** e escolham a aba **Rede** (1). A lista começa vazia: o F12 só anota o que passa **depois** que ele abre. Apertem **F5** e cliquem em `jogos` (2).

<img src="img/tela_01_rede.png" alt="O navegador com o endereço localhost:5080/api/jogos. À esquerda, o JSON com os dois jogos. À direita, o F12 na aba Rede, marcada com o número 1, e a lista com a linha jogos, marcada com o número 2, e a linha favicon.ico" width="600">

3. Abram a aba **Cabeçalhos**. Copiem os três dados marcados:

<img src="img/tela_02_cabecalhos.png" alt="A aba Cabeçalhos do pedido jogos, com três marcas: 3, URL da solicitação; 4, método de solicitação; 5, código do status" width="600">

| O que o F12 chama de | O que está escrito | O que isso quer dizer, com as palavras de vocês |
|---|---|---|
| URL da solicitação (3) | | |
| Método de solicitação (4) | | |
| Código do status (5) | | |

4. Cortem o endereço em quatro pedaços: `http://localhost:5080/api/jogos`

| As regras da conversa | Qual computador | Qual programa nele | O que eu quero |
|---|---|---|---|
| | | | |

5. Voltem para `localhost:5080`, apertem F5, cliquem em `localhost` na lista e abram a aba **Resposta**. Procurem `foreach`, `List` ou `class`. Acharam alguma palavra do C\#? \_\_\_\_\_\_\_\_\_\_ Onde ficou o C#?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

#### Parte C — Quatro experiências (20 min)

Em cada uma: **palpite primeiro**, teste depois.

**1. Um endereço que não existe.** Digitem `localhost:5080/ranking`.

| Nosso palpite | O que apareceu | Chegou na janela preta? | Código no F12 | Quem escreveu essa página? |
|---|---|---|---|---|
| <br><br> | | | | |

**2. O servidor desligado.** Fechem a janela preta. Voltem para `localhost:5080` e apertem F5.

| Nosso palpite | O que apareceu | Chegou na janela preta? | Código no F12 | Quem escreveu essa página? |
|---|---|---|---|---|
| <br><br> | | | | |

Qual rodada da lanchonete é igual à experiência 1? \_\_\_\_\_\_ E à experiência 2? \_\_\_\_\_\_ Liguem o servidor de novo.

**3. O placar mudado no navegador.** No F12, abram a aba **Elementos**. Cliquem na seta do canto do F12 e depois no `2` do placar (1). Na linha que ficou marcada (2), deem dois cliques no `2`, escrevam `9` e apertem Enter.

<img src="img/tela_03_elementos.png" alt="A página do campeonato com o placar 2 a 1, marcado com o número 1, e o F12 na aba Elementos, com a linha b 2 b marcada com o número 2" width="600">

O Azul ganhou de 9? Palpite: se alguém abrir o site em outro computador, que placar vê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apertem F5. O que aconteceu, e por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**4. O placar mudado no servidor.** No Visual Studio, abram o `jogos.json`. Troquem o `2` do `"GolsCasa"` do Azul por `5` e salvem com **Ctrl + S**. Não executem de novo. Palpite: o que o F5 vai mostrar? \_\_\_\_\_\_\_\_\_\_\_\_\_\_ O que mostrou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Completem: o que eu mudo no navegador muda \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ O que muda para todo mundo está \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Voltem o placar para `2` antes de sair.

<div style="break-before: page"></div>

## AT05 — A oficina no navegador

Dupla: ______________________________ e ______________________________

- **Contextualização:** o supervisor não quer mais ir até o computador da oficina. Ele quer abrir o navegador na sala dele. As ordens são as mesmas da SA2; agora há um servidor na frente delas.
- **Objetivo:** separar o que é trabalho do navegador e o que é trabalho do servidor, no sistema da oficina.
- **Tempo estimado:** 30 min (Parte A 10, Parte B 10, Parte C 10).
- **Recursos:** o projeto `AT05_OficinaNaWeb`; o `ordens.json` da dupla; navegador com F12.
- **Conhecimentos envolvidos:** 1.1 Definição e 1.3 Características (do ambiente de desenvolvimento web); 3.1 Definição (do protocolo HTTP) (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48); BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** a AT04. **Entregáveis:** estas folhas preenchidas.
- **Critérios de avaliação:** formativa, sem nota. As oito tarefas têm lado, e três têm o porquê.
- **Evidências esperadas:** a tela com as ordens; a tabela da Parte B; a resposta da Parte C.

#### Parte A — As nossas ordens num site (10 min)

1. Copiem `AT05_OficinaNaWeb` para `BE\Aula13`. **Querem ver as ordens de vocês?** Copiem o `ordens.json` do repositório da dupla por cima do que está na pasta.
2. Executem com **Ctrl + F5**. O endereço é `localhost:5090`: outra porta, outro programa. O site do campeonato pode continuar ligado.

<img src="img/tela_04_oficina.png" alt="O navegador com a página Oficina Horizonte: falta fazer 390 min e o começo da tabela com as ordens, o equipamento, o status, o técnico e o tempo" width="420">

3. Completem, usando a tela, a janela do servidor e o F12:

| Pergunta | Resposta |
|---|---|
| Quantos minutos faltam? | |
| Quantos pedidos esta página fez? | |
| Cliquem na ordem 108. Que endereço apareceu? | |
| Digitem `/ordens/999` no fim do endereço. Que código veio? | |
| E em `/api/ordens`, o que vem? | |

<div style="break-before: page"></div>

#### Parte B — De quem é o trabalho? (10 min)

Marquem **N** (navegador) ou **S** (servidor). Depois, escolham **três** e escrevam o porquê.

| | A tarefa | N ou S |
|---|---|---|
| 1 | Desenhar a tabela na tela | |
| 2 | Ler o `ordens.json` | |
| 3 | Somar os minutos que faltam | |
| 4 | Fazer o pedido quando alguém clica na ordem 108 | |
| 5 | Decidir que a ordem 999 não existe | |
| 6 | Mostrar a letra maior para quem enxerga pouco | |
| 7 | Guardar que a ordem 111 foi concluída | |
| 8 | Conferir se quem pediu pode mudar uma ordem | |

Tarefa \_\_\_\_, porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Tarefa \_\_\_\_, porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Tarefa \_\_\_\_, porque \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — A ordem 111 foi concluída (10 min)

O serviço da ordem 111 terminou. Três pessoas estão com a página aberta: Davi, Carla e o supervisor. **Onde se muda, para os três verem?**

( ) No F12 do navegador do Davi&nbsp;&nbsp;&nbsp; ( ) No `ordens.json` do servidor&nbsp;&nbsp;&nbsp; ( ) No computador de cada um

Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Façam a mudança e confiram: o status escrito no arquivo é `"Concluida"`, sem espaço e sem acento.

Minutos que faltavam: \_\_\_\_\_\_\_\_\_\_ Agora faltam: \_\_\_\_\_\_\_\_\_\_ O que Carla precisa fazer para ver? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O sistema da SA2 funcionava em um computador só. O que mudou com o servidor na frente?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT06 — A pergunta da pesquisa

Dupla **nova**: ______________________________ e ______________________________

- **Contextualização:** a Horizonte vai levar a oficina para a web. A TI não quer escolher a ferramenta "porque está na moda". Vocês vão pesquisar e recomendar, por escrito, na Aula 18.
- **Objetivo:** transformar o problema da empresa numa pergunta que dá para pesquisar.
- **Tempo estimado:** 25 min, mais 5 de partilha.
- **Recursos:** esta folha; o Material Teórico, seções 10 e 12.
- **Conhecimentos envolvidos:** 1 Ambiente de desenvolvimento web e 1.3 Características (PC p. 48).
- **Capacidades desenvolvidas:** BE-CS04 — Demonstrar autonomia (PC p. 49).
- **Requisitos:** nenhum. **Entregáveis:** esta folha. Ela abre o parecer da SA3.
- **Critérios de avaliação:** formativa, sem nota. A pergunta tem as três partes, e cada critério nasce de um fato.
- **Evidências esperadas:** a tabela de critérios e a pergunta escrita.

#### 1. Os fatos (3 min)

Sublinhem o que ajuda a **escolher** a ferramenta.

A. O sistema da oficina só funciona no computador em que foi instalado.

B. O supervisor quer abrir pelo navegador. O pessoal do Front-End quer usar os dados em outras telas.

C. A equipe da empresa já programa em C\#. Os servidores da empresa são Windows.

D. O sistema precisa ter suporte por vários anos.

#### 2. Já sabemos × precisamos descobrir (5 min)

| Já sabemos | Precisamos descobrir |
|---|---|
| <br><br><br><br> | <br><br><br><br> |

<div style="break-before: page"></div>

#### 3. Os critérios (7 min)

**Critério** é o que a gente compara. Escrevam pelo menos **quatro**, cada um ligado a um fato. A primeira linha é o exemplo da chuteira.

| O que vamos comparar | Por causa de qual fato | Que resposta procurar |
|---|---|---|
| *Tipo de solado* | *O time treina na quadra* | *Serve para piso liso?* |
| 1. | | |
| 2. | | |
| 3. | | |
| 4. | | |

#### 4. A pergunta (5 min)

**Modelo:** Entre *chuteira de campo, de society e de futsal*, qual é a melhor para *o time da escola, que treina na quadra*, considerando *solado, preço e durabilidade*?

As opções da SA3 são o **ASP.NET Core** e **dois** destes quatro: Django, Laravel, Spring Boot e Rails. Os dois vocês escolhem depois, na pesquisa em casa.

Entre \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

qual é o melhor para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

considerando \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ ?

#### 5. De quem eu acredito? (5 min)

Marquem: **P** (pode entrar no parecer), **C** (serve só para começar) ou **N** (não uso).

| Onde achei | P, C ou N |&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Por&nbsp;quê&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|
|---|---|---|
| A documentação oficial do Django | | |
| Um vídeo: "Os 10 melhores frameworks do ano" | | |
| A página da Microsoft com as datas de suporte do .NET | | |
| A resposta de um assistente de inteligência artificial | | |
| Um comentário: "Laravel não presta, use Rails" | | |

<div style="break-before: page"></div>

## AT07 — Complementar: a resposta por escrito

- **Contextualização:** o navegador esconde a conversa e mostra só o resultado. O `curl` é um cliente sem tela bonita: ele mostra tudo o que voltou. Ele já vem no Windows.
- **Objetivo:** ler uma resposta HTTP completa, sem navegador.
- **Tempo estimado:** 15 min.
- **Recursos:** Terminal; o site do campeonato ligado.
- **Conhecimentos envolvidos:** 3 Protocolo HTTP e 3.1 Definição (PC p. 48).
- **Capacidades desenvolvidas:** BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48).
- **Requisitos:** AT04. **Entregáveis:** as respostas abaixo.
- **Critérios de avaliação:** sem nota. **Evidências esperadas:** a primeira linha de cada resposta.

1. Com o site ligado, digite no Terminal (o `.exe` faz parte do comando):

```powershell
curl.exe -i http://localhost:5080/api/jogos
```

A resposta começa assim. Depois dos cabeçalhos vem uma linha em branco, e só então o JSON:

```text
HTTP/1.1 200 OK
Content-Length: 213
Content-Type: application/json; charset=utf-8
```

2. O que dizem as três partes da primeira linha? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Peça `/ranking` do mesmo jeito. Qual é a primeira linha agora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Veio uma página junto? \_\_\_\_\_\_\_\_
4. Olhe a janela preta. O servidor sabe a diferença entre o navegador e o `curl`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Peça de novo, com `-v` no lugar de `-i`. As linhas que começam com `>` são o que **você** mandou. Com `<`, o que **voltou**. Copie a primeira de cada: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Desligue o servidor e peça outra vez. Veio algum código, como 200 ou 404? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT08 — Apoio: a AT04 com pistas

- **Contextualização:** o mesmo caminho da AT04, com respostas para escolher. As anotações vão nesta folha.
- **Objetivo, conhecimentos, capacidades e critérios:** os da AT04. **Tempo estimado:** 42 min, no lugar do enunciado da AT04.
- **Recursos:** os da AT04; as três telas das Partes B e C.
- **Requisitos:** indicação do docente. **Entregáveis:** esta folha. **Evidências esperadas:** as marcas e as frases completas.

**Parte A.** Façam os passos 1 e 2 da AT04.

- A janela preta é:&nbsp;&nbsp;&nbsp; ( ) o navegador&nbsp;&nbsp;&nbsp; ( ) o servidor
- Abri uma página. Chegaram:&nbsp;&nbsp;&nbsp; ( ) 1 pedido&nbsp;&nbsp;&nbsp; ( ) 6 pedidos&nbsp;&nbsp;&nbsp; ( ) 100 pedidos
- `GET /` é a página. `GET /estilo.css` traz:&nbsp;&nbsp;&nbsp; ( ) as cores e os tamanhos&nbsp;&nbsp;&nbsp; ( ) o placar
- `GET /escudos/azul.svg` traz:&nbsp;&nbsp;&nbsp; ( ) um texto&nbsp;&nbsp;&nbsp; ( ) uma imagem
- Apertei F5:&nbsp;&nbsp;&nbsp; ( ) nada mudou&nbsp;&nbsp;&nbsp; ( ) os pedidos vieram todos de novo

**Parte B.** Façam os passos 1, 2 e 3 da AT04, com as telas ao lado.

- Em `/api/jogos`, veio:&nbsp;&nbsp;&nbsp; ( ) uma página com cores&nbsp;&nbsp;&nbsp; ( ) JSON
- Método:&nbsp;&nbsp;&nbsp; ( ) GET&nbsp;&nbsp;&nbsp; ( ) 200 &nbsp;&nbsp;&nbsp; Código:&nbsp;&nbsp;&nbsp; ( ) GET&nbsp;&nbsp;&nbsp; ( ) 200

| No endereço | Quer dizer |
|---|---|
| `localhost` | ( ) qual computador ( ) qual programa ( ) o que eu quero |
| `:5080` | ( ) qual computador ( ) qual programa ( ) o que eu quero |
| `/api/jogos` | ( ) qual computador ( ) qual programa ( ) o que eu quero |

**Parte C.** Façam cada experiência e marquem.

| Experiência | O que aconteceu | Quem escreveu a página |
|---|---|---|
| 1. Pedi `/ranking` | ( ) código 404 ( ) nenhum código | ( ) o servidor ( ) o navegador |
| 2. Desliguei e apertei F5 | ( ) código 404 ( ) nenhum código | ( ) o servidor ( ) o navegador |

- Experiência 3. Mudei o placar no F12 e apertei F5:&nbsp;&nbsp;&nbsp; ( ) ficou 9&nbsp;&nbsp;&nbsp; ( ) voltou para 2
- Experiência 4. Mudei o `jogos.json` e apertei F5:&nbsp;&nbsp;&nbsp; ( ) ficou 5&nbsp;&nbsp;&nbsp; ( ) voltou para 2

Completem com **servidor** ou **navegador**:

- O C\# roda no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O que eu mudo no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ só muda para mim.
- Os dados de verdade ficam no \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## Fechamento — Antes de sair

Nome: ______________________________________

**Individual, 3 min.** Pinte ou marque uma cor por linha: verde, *eu explico para alguém*; amarelo, *entendi, mas não explico*; vermelho, *preciso ver de novo*.

| Eu... | Verde | Amarelo | Vermelho |
|---|---|---|---|
| digo o caminho de um pedido, do endereço até a página | | | |
| diferencio "não temos" (404) de "ninguém respondeu" | | | |
| digo o que é trabalho do navegador e o que é do servidor | | | |
| acho um pedido na aba Rede do F12 | | | |

Hoje eu travei e resolvi com:&nbsp;&nbsp;&nbsp; ( ) o material&nbsp;&nbsp;&nbsp; ( ) a tela&nbsp;&nbsp;&nbsp; ( ) uma pessoa da turma&nbsp;&nbsp;&nbsp; ( ) o docente&nbsp;&nbsp;&nbsp; ( ) não travei

Uma dúvida que ficou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Na Aula 14:** hoje só pedimos para **ver** (`GET`). E para criar, trocar ou apagar? Vamos conversar com uma API pronta, a do campeonato. **Guarde a folha da AT06**: ela abre a sua pesquisa.
