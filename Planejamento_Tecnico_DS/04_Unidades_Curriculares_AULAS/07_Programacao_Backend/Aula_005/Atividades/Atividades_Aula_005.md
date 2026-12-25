# Aula 5 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula05` e salve nela os treinos de hoje. O projeto da oficina continua em `BE\SA1_CadastroDaOficina`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: no código ou na página? | Em duplas: uma pessoa com o código, a outra com o diagrama | 15 min | E2 |
| AT02 | Dinâmica: monte o diagrama | Em grupos de quatro, com as peças de papel | 23 min | E3 |
| AT03 | Prática guiada: o quadro de missões no draw.io | Individual, no draw.io, junto com o docente | 47 min | E4 e E5 |
| AT04 | Revisão: ache os seis erros | Em duplas, com o código e o diagrama | 18 min | E6 |
| AT05 | **Desafio da SA1:** o diagrama da oficina | Individual, no draw.io, com revisão de um colega | 72 min | E7 |
| AT06 | Complementar: do diagrama para o código | Individual, no Visual Studio | 20 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: a oficina para completar | Individual, com o docente | 72 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- na pasta `Atividades/drawio`: `AT03_QuadroDeMissoes.drawio`, `AT04_FaseDoChefe_para_conferir.drawio`, `AT05_Oficina.drawio`, `AT07_Oficina_apoio.drawio` e a folha `Pecas_Diagrama_de_Classes.drawio`;
- na pasta `Codigo_Fonte`: `AT01_Festival`, `AT03_QuadroDeMissoes`, `AT04_FaseDoChefe`, `AT06_ReservaDaQuadra` e `Exemplo_GolEJogador`;
- as peças da AT02, em papel.

**O que você traz:** o seu projeto da oficina, como ficou na Aula 4, e o desenho das duas classes da atividade BE-NP1a.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- draw.io: seções 6 (mover, apagar e desfazer), 7 (salvar), 8 (abrir um arquivo pronto) e 9 (exportar PNG);
- Git: seção 23 (o ciclo de todo dia, com o push).

---

## AT01 — Retomada: no código ou na página?

- **Contextualização:** o festival da Aula 4 tem duas classes e uma lista, em três arquivos. Alguém também desenhou tudo numa página. Qual dos dois responde mais rápido? **Não vale nota.**
- **Objetivo:** achar as mesmas informações no código e no diagrama e descobrir o que cada um conta.
- **Tempo estimado:** 15 min (corrida 6, conferência 5, conversa 4).
- **Recursos:** pessoa A: o projeto `AT01_Festival`, no Visual Studio. Pessoa B: o diagrama desta folha.
- **Conhecimentos envolvidos:** retomada da Aula 4 (4.2 Pacotes; 4.7 Enumerações, PC p. 49-50); primeira leitura de 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** Aula 4.
- **Entregáveis:** as cinco respostas e os dois tempos.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a tabela preenchida e a frase do fim.

**Combinem:** quem é a pessoa A e quem é a B. A pessoa A fica **nesta** página, com o código no computador. A pessoa B vira a folha e usa o desenho. Ao sinal, as duas respondem, sem conversar.

| Pergunta | Pessoa A: no código | Pessoa B: na página |
|---|---|---|
| 1. O que a banda guarda? | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2. Quais são os status de um show? | | |
| 3. O show guarda só o nome da banda ou a ficha inteira? | | |
| 4. O que o show sabe fazer? Quantas coisas são, contando o construtor? | | |
| 5. O que acontece se alguém encerrar um show que ainda não começou? | | |
| **Tempo até a pergunta 4** | | |

Uma das cinco perguntas só uma pessoa conseguiu responder. Qual? \_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Completem: "o diagrama conta \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, e o código conta \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_".

<div style="break-before: page"></div>

#### Só para a pessoa B: o festival numa página

<img src="../img/diagrama_festival.png" alt="Para a pessoa B: diagrama do festival, com as classes Show e Banda, a lista StatusDoShow e a seta de Show para Banda" width="600">

---

<div style="break-before: page"></div>

## AT02 — Dinâmica: monte o diagrama

- **Contextualização:** num campeonato, cada gol guarda o minuto e quem marcou. O código está pronto. O diagrama está em pedaços, e **alguns pedaços estão errados**.
- **Objetivo:** montar duas caixas e uma seta a partir do código e descobrir as peças intrusas.
- **Tempo estimado:** 23 min (montar 12, conferir 5, o seu desenho 6).
- **Recursos:** as peças de papel (`Pecas_Monte_o_Diagrama_AT02.pdf`): a folha do diagrama vazio, a folha do código e as tiras; tesoura.
- **Conhecimentos envolvidos:** 5.1 Diagrama de classes; 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** o diagrama montado, as intrusas com o motivo e a sua classe da BE-NP1a com os sinais.
- **Critérios de avaliação:** formativa, por observação (MSEP p. 127).
- **Evidências esperadas:** o diagrama na mesa e a tabela das intrusas.

<img src="img/pecas_at02.png" alt="As três folhas da dinâmica: o diagrama vazio, com duas caixas e o lugar da seta; o código das classes Gol e Jogador; as dezesseis tiras e a seta, para recortar" width="500">

**Papéis:** uma pessoa **lê o código** em voz alta, linha por linha; uma **procura a tira**; uma **coloca** no lugar; uma **confere** e guarda as intrusas. Troquem os papéis na segunda classe.

1. Achem os nomes das classes e ponham no alto de cada caixa.
2. Leiam as linhas do código que estão em **preto**. Para cada uma, achem a tira. Dado vai no meio. O que tem parênteses vai embaixo.
3. Coloquem a seta. Ela sai de quem **guarda**.
4. Sobraram quatro tiras. Por que elas não servem?

| Tira que sobrou | O que está errado |
|---|---|
| | |
| | |
| | |
| | |

5. Leiam a seta em voz alta, nos dois sentidos:

    Cada gol guarda \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ . Cada jogador pode estar em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ .

<div style="break-before: page"></div>

#### O seu desenho (6 min, individual)

Pegue o desenho da BE-NP1a. Escolha **uma** das duas classes e transforme em caixa de diagrama, com uma caneta de outra cor: o sinal na frente, `nome: tipo` nos dados, parênteses nos métodos. Não trouxe? Use a classe `Filme`. Ela guarda `Titulo` (texto), `Minutos` e `Nota` (números) e tem o `const NotaMaxima`, que vale 10 e só ela usa. Ela sabe fazer: o construtor, que recebe o título e os minutos; `Avaliar`, que recebe a nota; e `Apresentar`, que responde um texto.

<img src="img/caixa_vazia.png" alt="Uma caixa de classe vazia, com o lugar do nome, dos dados e do que ela sabe fazer, para preencher à mão" width="540">

---

<div style="break-before: page"></div>

## AT03 — Prática guiada: o quadro de missões no draw.io

- **Contextualização:** o quadro de missões da Aula 4 está pronto e organizado em pastas. Falta o mapa dele.
- **Objetivo:** preencher caixas, criar linhas e prender a seta no draw.io, com o código aberto ao lado.
- **Tempo estimado:** 47 min (Parte A 12, Parte B 20, Parte C 15).
- **Recursos:** draw.io; o arquivo `AT03_QuadroDeMissoes.drawio`; o projeto `AT03_QuadroDeMissoes`, no Visual Studio; Material Teórico, seções 11 a 13.
- **Conhecimentos envolvidos:** 5.1 Diagrama de classes; 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe; BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT02; saber abrir, salvar e exportar no draw.io (Guia do draw.io).
- **Entregáveis:** `AT03_QuadroDeMissoes.drawio` e `AT03_QuadroDeMissoes.png`, na pasta `BE\Aula05`.
- **Critérios de avaliação:** formativa, sem nota: itens D1 a D6 da lista da AT05.
- **Evidências esperadas:** o diagrama com três caixas e a seta presa.

**Antes de começar:** abra o projeto `AT03_QuadroDeMissoes` no Visual Studio. Depois, abra o draw.io e o arquivo `AT03_QuadroDeMissoes.drawio` (**Arquivo > Abrir de > Dispositivo...**). Deixe uma janela de cada lado: **tecla Windows + seta**.

<img src="img/tela_01_pecas.png" alt="Tela do draw.io com o arquivo de início: caixas de classe 1 e 2, a lista 3 e a seta 4" width="560">

#### Parte A — A classe `Personagem`, na caixa da direita (12 min)

1. Dois cliques em `NomeDaClasse`. Digite `Personagem` e **Enter**.
2. Dois cliques em `+ Dado: tipo`. Digite `+ Nome: string` e **Enter**.
3. **Ctrl + Enter**, **F2**, digite `+ Nivel: int` e **Enter**.
4. Dois cliques em `+ Metodo(): resposta`. Digite o construtor: `+ Personagem(nome: string, nivel: int)` e **Enter**.
5. Confira com o código: `Personagens/Personagem.cs`. **Salve** na sua pasta (**Arquivo > Salvar como...**).

#### Parte B — A classe `Missao` e a lista (20 min)

Agora **você** traduz. Abra `Missoes/Missao.cs` e complete antes de digitar:

| No código | No diagrama |
|---|---|
| `public string Nome { get; private set; }` | `+ Nome: string` |
| `public Personagem Heroi { get; private set; }` | |
| `public StatusDaMissao Status { get; private set; }` | |
| `public Missao(string nome, Personagem heroi)` | |
| `public void Iniciar()` | |
| `public void Concluir()` | |
| `public string DescreverStatus()` | |

1. Preencha a caixa da **esquerda** com o nome `Missao` e as sete linhas da tabela.
2. Preencha a lista: dois cliques no nome e mais dois só em cima de `NomeDaLista`. Digite `StatusDaMissao`.
3. Escreva os três valores, na ordem do código: um por linha, sem sinal.
4. **Ctrl + S** para salvar.

#### Parte C — A seta e a imagem (15 min)

1. Qual das duas classes tem um dado do tipo da outra? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Então a seta **sai** dela.
2. Clique na seta. Arraste a **ponta** (1) até o nome `Personagem`. Depois, o **começo** (2) até o nome `Missao`.

<img src="img/tela_08_seta_escolhida.png" alt="A seta escolhida, com a ponta marcada com 1 e o começo marcado com 2" width="300">

3. Teste: arraste a caixa `Personagem` pelo nome. A seta foi junto? \_\_\_\_\_\_\_\_ Volte a caixa com **Ctrl + Z**.
4. Leia a seta para o colega: "cada missão guarda \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ ; cada personagem pode estar em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ ".
5. Salve e exporte: **Arquivo > Exportar... > PNG**, com o nome `AT03_QuadroDeMissoes.png`. Abra a imagem e veja se está inteira.

---

<div style="break-before: page"></div>

## AT04 — Revisão: ache os seis erros

- **Contextualização:** alguém desenhou o diagrama de um jogo com pressa e não conferiu. O desenho está bonito, e **errado em seis lugares**.
- **Objetivo:** conferir um diagrama com o código, item por item, e corrigir.
- **Tempo estimado:** 18 min (achar 10, corrigir 4, conferir 4).
- **Recursos:** o projeto `AT04_FaseDoChefe`, no Visual Studio; o arquivo `AT04_FaseDoChefe_para_conferir.drawio`.
- **Conhecimentos envolvidos:** 5.1 Diagrama de classes; 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** a tabela dos seis erros e o diagrama corrigido.
- **Critérios de avaliação:** formativa, sem nota. Achar um erro em cada item da lista.
- **Evidências esperadas:** a tabela preenchida, com o que o código diz.

<img src="img/at04_para_conferir.png" alt="Diagrama para conferir, com seis erros. Fase: mais Nome, string; mais Chefe, Chefe; mais Status, StatusDaFase; métodos Fase, Abrir e Apresentar. Chefe: mais VidaMaxima, int, igual a 100; mais Nome, string; mais Vida, string; métodos Chefe e LevarGolpe. Lista StatusFase: Fechada, Aberta, Vencida. A seta sai de Chefe e aponta para Fase" width="520">

**Um de vocês lê o código. O outro põe o dedo no diagrama.** Sigam a lista: há **um erro em cada item**.

| Item | O que conferir | O que está no diagrama | O que o código diz |
|---|---|---|---|
| D1 | Os nomes das classes e das listas | | |
| D2 | Os dados e os tipos | | |
| D3 | Os métodos: falta algum? | | |
| D4 | Os sinais `+` e `-` | | |
| D5 | Os valores da lista | | |
| D6 | O lado da seta | | |

**Corrijam no draw.io.** Para virar a seta, prendam a ponta e o começo nas caixas certas, e arrastem os números para as pontas certas.

---

<div style="break-before: page"></div>

## AT05 — Desafio da SA1: o diagrama da oficina

- **Contextualização:** a oficina vai contratar mais gente para o sistema. O pedido: "queremos **uma página** que mostre o que o programa guarda e sabe fazer, e que esteja **certa**".
- **Objetivo:** desenhar o diagrama de classes do **seu** projeto, conferir linha por linha com o código e guardar junto com ele.
- **Tempo estimado:** 72 min (Parte A 20, Parte B 24, Parte C 16, Parte D 12).
- **Recursos:** o seu projeto `BE\SA1_CadastroDaOficina`; draw.io; o arquivo `AT05_Oficina.drawio`; Material Teórico, seções 4 a 15; Guia do draw.io, seções 7 a 9; Guia do Git, seção 23.
- **Conhecimentos envolvidos:** 5.1 Diagrama de classes; 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe; BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT03 e AT04; o projeto da Aula 4 funcionando. Não está pronto? Peça ao docente o ponto de partida.
- **Entregáveis:** `Diagrama_de_Classes.drawio` e `Diagrama_de_Classes.png`, na pasta `Diagramas` do projeto; o commit e o envio ao GitHub.
- **Critérios de avaliação:** formativa, sem nota. Lista D1 a D7, no fim da atividade. Este é o diagrama que você entrega na Aula 6 (critério BE-SA1-CR03).
- **Evidências esperadas:** o diagrama, a lista preenchida por um colega e o `git log --oneline`.

> **O código manda.** Se o seu projeto tem um nome ou um método diferente do dos colegas, o diagrama mostra o **seu**.

#### Parte A — A classe `Maquina` (20 min)

1. No seu projeto, crie a pasta `Diagramas` (no Explorador de Arquivos, ao lado de `Maquinas` e `Ordens`).
2. Abra `AT05_Oficina.drawio` no draw.io e já salve com o nome novo: `SA1_CadastroDaOficina\Diagramas\Diagrama_de_Classes.drawio`.
3. Abra `Maquinas/Maquina.cs` ao lado. Antes de desenhar, conte:

| No código da `Maquina` | Quantos |
|---|---|
| Dados, contando o `const` | \_\_\_\_\_\_\_\_ |
| O que ela sabe fazer, contando o construtor | \_\_\_\_\_\_\_\_ |

4. Preencha a caixa **de baixo** com a classe `Maquina`. Uma das linhas leva o sinal `-`. Qual? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. O número de linhas da caixa é igual ao da sua contagem? Salve.

#### Parte B — A classe `OrdemDeServico` e as duas listas (24 min)

1. Abra `Ordens/OrdemDeServico.cs`. Conte: \_\_\_\_\_\_\_\_ dados e \_\_\_\_\_\_\_\_ coisas que ela sabe fazer.
2. Preencha a caixa **de cima**. O construtor é a linha mais comprida: digite com calma e confira os três `nome: tipo`.
3. Preencha as duas listas, `StatusDaOrdem` e `StatusDaMaquina`, com os valores na ordem do código. Salve.

#### Parte C — A seta e a conferência (16 min)

1. Prenda a seta: primeiro a ponta, depois o começo. De onde ela sai? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Leia a seta nos dois sentidos, em voz alta.
3. **Troquem de lugar.** O colega senta no seu computador, com o **seu** código e o **seu** diagrama, e preenche a coluna "Colega" da lista D1 a D6. Ele lê o código; o dedo vai no diagrama. Ele **não corrige**: só aponta.
4. Volte e corrija o que foi apontado.

O que o colega achou e você não tinha visto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte D — A imagem, o commit e o envio (12 min)

1. Salve e exporte em PNG, com o nome `Diagrama_de_Classes.png`, na mesma pasta `Diagramas`.
2. Abra o PNG. Está inteiro e dá para ler?
3. No Terminal, dentro da pasta do projeto:

```powershell
git status
git add .
git commit -m "Diagrama de classes da oficina, versão 1"
git push
```

4. O primeiro `git status` mostra a pasta nova:

```text
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	Diagramas/
```

5. No site do GitHub, abra `Diagramas` e clique no `.png`. O desenho aparece ali, ao lado do código.

**Sem internet ou sem acesso à conta?** O commit já está guardado no computador. Combine o envio com o docente.

Quando travar, tente nesta ordem: **olhar o código**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma)

| A dúvida | O que decidi | Por quê |
|---|---|---|
| | | |
| | | |

#### A lista de verificação do diagrama

| Item | Descrição | Eu | Colega |
|---|---|---|---|
| D1 | Cada classe e cada lista do código tem a sua caixa, com o mesmo nome. | | |
| D2 | Todos os dados estão na caixa certa, no formato `nome: tipo`, iguais ao código. | | |
| D3 | Todos os métodos e o construtor estão na parte de baixo, com parênteses, com o que recebem e, se respondem, o tipo da resposta. | | |
| D4 | O sinal é `+` no que é `public` e `-` no que não é. | | |
| D5 | As listas têm «enumeration» e os mesmos valores, na mesma ordem. | | |
| D6 | A seta está presa nas duas caixas e sai de quem guarda. | | |
| D7 | O `.drawio` e o `.png` estão na pasta `Diagramas`, no commit, e foram enviados ao GitHub (ou o envio foi combinado com o docente). | | — |

---

<div style="break-before: page"></div>

## AT06 — Complementar: do diagrama para o código

- **Contextualização:** desta vez, o diagrama veio primeiro. A escola quer marcar o uso das quadras, e alguém já desenhou as classes. O programa também está pronto, mas **não compila**: faltam as classes.
- **Objetivo:** ler um diagrama e escrever as classes que ele pede.
- **Tempo estimado:** 20 min.
- **Recursos:** o diagrama desta folha; o projeto `AT06_ReservaDaQuadra`; Material Teórico, seção 5.
- **Conhecimentos envolvidos:** 5.1 Diagrama de classes (PC p. 50); 4.3 Classes; 4.7 Enumerações (PC p. 49-50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** o projeto executando.
- **Critérios de avaliação:** formativa, sem nota. A tela é a esperada, e o código tem tudo o que está no diagrama.
- **Evidências esperadas:** a tela final e a resposta da pergunta 5.

<img src="img/at06_reserva_da_quadra.png" alt="Diagrama da reserva. Reserva: menos UltimaHora, int, igual a 22; mais Hora, int; mais Quadra, Quadra; mais Status, StatusDaReserva; métodos Reserva, com hora e quadra, Cancelar, e Apresentar, que responde string. Seta de Reserva para Quadra. Quadra: mais Nome, string; mais Esporte, string; e o construtor. Lista StatusDaReserva: Marcada e Cancelada" width="330">

1. Crie as pastas `Quadras` e `Reservas` e os três arquivos: `Quadra.cs`, `StatusDaReserva.cs` e `Reserva.cs`.
2. Escreva o que o diagrama mostra. Todo dado vai com `{ get; private set; }`.
3. O diagrama não mostra o miolo. As regras são estas:
    - a reserva nasce `Marcada`;
    - a hora vai de 0 a `UltimaHora`; fora disso, recuse;
    - só uma reserva `Marcada` pode ser cancelada.
4. Execute. A tela esperada:

```text
18h - Quadra coberta (futsal): Cancelada
20h - Quadra de areia (vôlei): Marcada
```

5. O que o diagrama **não** contou e você precisou saber por outro caminho? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Sobrou tempo?** Abra a folha `Pecas_Diagrama_de_Classes.drawio`, copie as peças e desenhe as duas classes do seu tema da BE-NP1a.

---

<div style="break-before: page"></div>

## AT07 — Apoio: a oficina para completar

- **Contextualização:** se você travou na AT05, comece por este arquivo. As caixas já têm as linhas, com lacunas.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 72 min, no lugar do enunciado da AT05. A lista D1 a D7 é a mesma.
- **Recursos:** `AT07_Oficina_apoio.drawio`; o seu projeto, aberto ao lado; o diagrama da sua AT03.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (D1 a D7).
- **Evidências esperadas:** as mesmas da AT05.

<img src="img/at07_apoio.png" alt="O diagrama da oficina com lacunas: OrdemDeServico e Maquina com parte das linhas em branco, a lista StatusDaOrdem com um valor pronto, a outra lista sem nome e a seta solta" width="560">

<div style="break-before: page"></div>

**Passo 1 — Salvar no projeto.** Crie a pasta `Diagramas` no seu projeto. Abra `AT07_Oficina_apoio.drawio` e salve como `Diagrama_de_Classes.drawio`, dentro dela.

**Passo 2 — A classe `Maquina`.** Abra `Maquinas/Maquina.cs`. Vá linha por linha, com o dedo no código. Em cada lacuna: dois cliques na linha, **mais dois cliques em cima do traço**, e escreva. É o mesmo gesto do nome da lista.

| A pergunta | Onde olhar |
|---|---|
| Que sinal vai no `TemperaturaMaxima`? | Tem `public` na frente? |
| Qual é o tipo do `Nome`? | A palavra antes de `Nome` |
| Que dados do tipo `int` faltam? | As linhas com `public int` |
| Que métodos faltam? | As linhas com `public void` e `public string` |

**Passo 3 — A classe `OrdemDeServico` e as listas.** Faça o mesmo com `Ordens/OrdemDeServico.cs`, `StatusDaOrdem.cs` e `StatusDaMaquina.cs`. A segunda lista está sem nome.

**Passo 4 — A seta.** Quem tem um dado do tipo da outra classe? Prenda a ponta em `Maquina` e o começo em `OrdemDeServico`.

**Passo 5 — Conferir e enviar.** Faça as Partes C e D da AT05, a partir da troca com o colega. Não pode sobrar nenhum traço no diagrama.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei traduzir uma linha do código para o diagrama: sinal, nome, tipo e parênteses. | | | |
| 2. Sei preencher uma caixa e criar linhas no draw.io. | | | |
| 3. Sei dizer de que lado a seta sai e ler os números das pontas. | | | |
| 4. Sei conferir um diagrama com o código, linha por linha. | | | |
| 5. O diagrama da minha oficina está igual ao código, dentro do projeto e no commit. | | | |

Uma coisa que ainda quero entender: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
