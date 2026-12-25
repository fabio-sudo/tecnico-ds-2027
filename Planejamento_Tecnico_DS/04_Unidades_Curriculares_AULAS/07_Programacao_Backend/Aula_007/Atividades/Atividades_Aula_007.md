# Aula 7 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula07` e salve nela os treinos de hoje. A oficina, a partir de agora, é da **dupla**, num repositório só.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: a mochila cheia | Individual, no papel e no Visual Studio | 27 min | E1 e E2 |
| AT02 | Dinâmica: e se o todo sumir? | Em grupos de quatro, com cartas e tabuleiro | 22 min | E3 |
| AT03 | Prática guiada: o time e o elenco | Individual, no Visual Studio, junto com o docente | 25 min | E4 |
| AT04 | Prática guiada: a partida e os gols | Individual, no Visual Studio e no draw.io, junto com o docente | 26 min | E5 |
| AT05 | **Desafio da SA2:** a ordem com serviços e a equipe com técnicos | **Em dupla**, no Visual Studio, no draw.io e no GitHub | 72 min | E6 |
| AT06 | Complementar: as séries para assistir | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com o código para completar | Em dupla, com o docente | 72 min | No lugar do enunciado da AT05, por indicação do docente |

Na última página está o **fechamento**: o semáforo da aula e da dupla (E7).

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT01_MochilaCheia`, `AT03_TimeDaEscola`, `AT04_Campeonato` e `AT06_SeriesParaAssistir`, os pontos de partida; `Exemplo_GrupoDaTurma`, o exemplo do Material Teórico; e `AT05_BlocosParaCopiar.txt`, os três blocos que montam a tela da oficina;
- na pasta `Atividades/drawio`: `AT04_Campeonato.drawio`, `AT05_Oficina_v2.drawio`, `AT06_SeriesParaAssistir.drawio` e `Pecas_Ligacoes.drawio`;
- as cartas e o tabuleiro da AT02, em papel.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (ler um erro), 10 (abrir um projeto pronto), 16 (ler a exceção) e 23 (localizar);
- Git: seções 23 (o ciclo de todo dia), 25 (`git clone`), 26 (convidar) e 38 (`git pull`);
- draw.io: seções 7 (salvar), 8 (abrir) e 9 (exportar PNG). Prender a ligação: Material Teórico, seção 13.

---

## AT01 — Retomada: a mochila cheia

- **Contextualização:** a mochila do personagem tem três lugares, e os três estão ocupados. Ele acabou de achar uma chave. **Não vale nota:** serve para ver o que ficou do vetor.
- **Objetivo:** perceber por que o vetor não serve para o que chega aos poucos e trocar por uma lista que cresce.
- **Tempo estimado:** 27 min (Parte A 12, na E1; Parte B 15, na E2).
- **Recursos:** este caderno; o projeto `AT01_MochilaCheia`; Material Teórico, seções 1 a 4.
- **Conhecimentos envolvidos:** retomada do vetor; apoio ao 4.8 Relacionamentos de objetos (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 a 6 de Back-End.
- **Entregáveis:** as respostas da Parte A; o programa da Parte B com a lista.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a folha respondida e a tela com quatro itens.

#### Parte A — O vetor cheio (12 min)

Leia **sem executar**:

```csharp
// a mochila tem lugar para 3 itens
string[] mochila = new string[3];
mochila[0] = "Poção";
mochila[1] = "Escudo";
mochila[2] = "Mapa";

Console.WriteLine("MOCHILA");

for (int i = 0; i < mochila.Length; i++)
{
    Console.WriteLine($"- {mochila[i]}");
}

Console.WriteLine($"Itens: {mochila.Length}");
```

1. Quantas linhas aparecem na tela? \_\_\_\_\_\_\_\_ Qual é a última? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. O personagem achou uma chave. Alguém escreveu, depois do Mapa, `mochila[3] = "Chave";`. O que acontece?

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Abra o projeto, escreva a linha e execute. Você acertou? Copie o nome do erro: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Que linha você muda para a chave caber? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E quando chegar o quinto item? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. No cadastro da oficina, onde está este mesmo problema? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — A lista que cresce (15 min)

**Junto com o docente**, no mesmo projeto, faça as quatro trocas:

1. A mochila nasce vazia:

```csharp
List<string> mochila = new List<string>();   // nasce vazia
```

2. Cada item entra com `Add`: `mochila.Add("Poção");`. Faça o mesmo com o Escudo, o Mapa e a **Chave**.
3. O laço passa por todos, sem contar posição:

```csharp
foreach (string item in mochila)
{
    Console.WriteLine($"- {item}");
}
```

4. No fim, `Length` vira `Count`. Execute:

```text
MOCHILA
- Poção
- Escudo
- Mapa
- Chave
Itens: 4
```

5. Ponha mais **dois** itens seus na mochila. Em quantos lugares você mexeu? \_\_\_\_\_\_\_\_\_\_\_\_ No vetor, em quantos mexeria? \_\_\_\_\_\_\_\_\_\_\_\_
6. Complete: `List<string>` é uma lista de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. `List<Maquina>` é uma lista de \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.

<div style="break-before: page"></div>

## AT02 — Dinâmica: e se o todo sumir?

- **Contextualização:** muita coisa é feita de partes. Quando o todo some, algumas partes somem junto. Outras continuam.
- **Objetivo:** separar os dois tipos de ligação com uma pergunta só, antes de ver o código.
- **Tempo estimado:** 22 min (cartas 9, correção 8, nomes 5).
- **Recursos:** as nove cartas e o tabuleiro do grupo; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 4.8.2 Agregação; 4.8.3 Composição (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** o tabuleiro com as cartas e a tabela abaixo.
- **Critérios de avaliação:** formativa, sem nota. O grupo explica cada carta com a pergunta "a parte continua?".
- **Evidências esperadas:** a tabela preenchida.

**Regras**

1. Embaralhem as cartas e dividam. Cada pessoa lê a sua em voz alta e responde **antes** dos outros: "somem junto" ou "continuam".
2. O grupo concorda? Ponham a carta no lado do tabuleiro. Não concorda? Cada um diz um motivo. Se ainda assim não fechar, a carta vai para **"Depende da regra?"**, com a regra escrita.
3. Quem lê uma carta só fala da **parte**. Exemplo: "a música continua existindo?".

| Carta | O todo | As partes | Somem junto ou continuam? | Por quê, em poucas palavras |
|---|---|---|---|---|
| A | casa | cômodos | | |
| B | time | jogadores | | |
| C | partida | gols | | |
| D | playlist | músicas | | |
| E | grupo de mensagens | mensagens | | |
| F | jogo de videogame | fases | | |
| G | turma da escola | alunos | | |
| H | grupo de mensagens | pessoas | | |
| I | mochila do personagem | itens | | |

**Para fechar**

- Escrevam no tabuleiro o nome de cada lado, quando o docente disser.
- As cartas E e H têm o **mesmo todo**. A resposta foi a mesma? O que isso mostra? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: o time e o elenco

- **Contextualização:** a escola montou um time, e a cidade montou uma seleção. A Bia foi convocada para as duas.
- **Objetivo:** escrever uma classe que guarda uma lista de fichas que já existiam: **agregação**.
- **Tempo estimado:** 25 min.
- **Recursos:** o projeto `AT03_TimeDaEscola`; Material Teórico, seções 5 a 9.
- **Conhecimentos envolvidos:** 4.8.2 Agregação (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** o projeto em `BE\Aula07`, com os dois elencos na tela.
- **Critérios de avaliação:** formativa, sem nota. O programa se comporta como esperado em cada passo.
- **Evidências esperadas:** a tela do passo 7.

Copie o projeto para `BE\Aula07`, abra e execute. Aparecem só os nomes dos dois times. A classe `Jogador` está pronta. Em `Times/Time.cs`, os comentários dizem onde fica cada passo.

#### As três peças da classe `Time` (10 min)

**Passo 1 — O dado.** O elenco é uma lista de jogadores:

```csharp
public List<Jogador> Elenco { get; private set; }
```

**Passo 2 — A lista nasce vazia,** no construtor:

```csharp
Elenco = new List<Jogador>();   // nasce vazia
```

**Passo 3 — O método** recebe a ficha pronta e guarda:

```csharp
public void Convocar(Jogador jogador)
{
    Elenco.Add(jogador);   // o jogador já existia
}
```

#### No programa (8 min)

**Passo 4.** Convoque a Bia, o Caio e a Lia para a escola: `escola.Convocar(bia);`

**Passo 5.** Convoque a Bia e a Nina para a seleção.

**Passo 6.** Dentro do `foreach` dos times, troque a linha que mostra o nome por estas:

```csharp
Console.WriteLine($"{time.Nome}: {time.Elenco.Count} no elenco");

foreach (Jogador jogador in time.Elenco)
{
    Console.WriteLine($"- {jogador.Apresentar()}");
}
```

Execute:

```text
Escola: 3 no elenco
- Bia (atacante)
- Caio (goleiro)
- Lia (meia)
Seleção da cidade: 2 no elenco
- Bia (atacante)
- Nina (zagueira)
```

#### Preveja e teste (7 min)

**Passo 7.** A Bia se machucou no treino da escola: `bia.Machucar();`. **Antes de executar:** em quantos times isso vai aparecer? \_\_\_\_\_\_\_\_\_\_ Execute. Apareceu em \_\_\_\_\_\_\_\_\_\_. Por quê?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 8.** O time da escola acabou. Ponha `//` na frente de `times.Add(escola);` e execute. A Bia ainda existe? \_\_\_\_\_\_\_\_\_\_\_\_ Então a ligação entre o time e o jogador é: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Tire o `//`.

**Passo 9.** Apague a linha do passo 2 e execute. O que a mensagem diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Desfaça com **Ctrl + Z**.

<div style="break-before: page"></div>

## AT04 — Prática guiada: a partida e os gols

- **Contextualização:** saiu a final do campeonato. Cada gol tem um minuto e um autor, e só existe dentro da partida.
- **Objetivo:** escrever uma classe que **cria** as suas partes (**composição**) e prender as três ligações no diagrama.
- **Tempo estimado:** 26 min (Parte A 12, Parte B 14).
- **Recursos:** o projeto `AT04_Campeonato`; o arquivo `AT04_Campeonato.drawio`; Material Teórico, seções 8 a 13.
- **Conhecimentos envolvidos:** 4.8.3 Composição; 4.8.2 Agregação; 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com os gols na tela e o diagrama com as três ligações.
- **Critérios de avaliação:** formativa, sem nota. O losango do diagrama combina com o lugar do `new` no código.
- **Evidências esperadas:** a tela da Parte A e o arquivo do draw.io salvo em `BE\Aula07`.

#### Parte A — O gol nasce dentro (12 min)

Copie o projeto para `BE\Aula07` e abra. As classes `Jogador`, `Time` e `Gol` estão prontas. Falta a `Partidas/Partida.cs`.

1. São as mesmas três peças da AT03. Os passos 1 e 2 são com você: a lista se chama `Gols` e guarda fichas de `Gol`.
2. O passo 3 é **diferente**. O método não recebe um gol pronto: recebe os dados e **cria** o gol:

```csharp
public void RegistrarGol(int minuto, Jogador autor)
{
    Gols.Add(new Gol(minuto, autor));   // o gol nasce aqui dentro
}
```

3. No programa, registre os três gols: aos 12 min, da Bia; aos 35, da Lia; aos 41, da Bia. Depois, mostre os gols com um `foreach`. Execute:

```text
Escola: 3 no elenco
Escola x Bairro
- 12 min: Bia
- 35 min: Lia
- 41 min: Bia
Gols: 3
```

4. Teste: `decisao.RegistrarGol(200, bia);`. Quem recusou, a partida ou o gol? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apague a linha.
5. Compare as duas linhas e complete:

| Classe | A linha do `Add` | O que chega nos parênteses do método | Onde está o `new` da parte |
|---|---|---|---|
| `Time` | `Elenco.Add(jogador);` | | |
| `Partida` | `Gols.Add(new Gol(minuto, autor));` | | |

#### Parte B — As três ligações no diagrama (14 min)

Abra `AT04_Campeonato.drawio` no draw.io. As caixas estão prontas. As ligações estão soltas, embaixo.

<img src="img/at04_inicio.png" alt="O arquivo de início: as caixas Time, Jogador, Partida e Gol prontas, sem ligação. Embaixo, três ligações soltas: a seta simples, a de losango vazio e a de losango cheio" width="560">

1. **Junto com o docente:** prenda o losango **vazio**. Primeiro a **ponta**, no nome `Jogador`. Depois o **losango**, no nome `Time`.
2. **Com você:** quais duas classes ganham o losango **cheio**? De \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. Sobrou a seta simples: qual classe guarda **uma** ficha de outra? De \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
4. Teste: arraste a caixa `Gol` pelo nome. As ligações foram junto? \_\_\_\_\_\_\_\_\_\_
5. Leia em voz alta, com o colega: "a partida tem vários gols, e cada gol é de **uma** partida". Agora leia a do time: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Salve em `BE\Aula07`.

<div style="break-before: page"></div>

## AT05 — Desafio da SA2: a ordem com serviços e a equipe com técnicos

- **Contextualização:** a oficina cresceu. Uma ordem agora pode ter **vários** serviços, cada um com o seu tempo. E o supervisor quer ver as **equipes**, com o telefone de cada técnico. A Horizonte comprou tornos, e eles chegam na próxima aula: a casa precisa estar arrumada.
- **Objetivo:** ligar a ordem aos seus serviços (composição) e a equipe aos seus técnicos (agregação), no código e no diagrama, trabalhando em dupla no mesmo repositório.
- **Tempo estimado:** 72 min (preparação 10, Parte A 8, Parte B 22, Parte C 16, Parte D 16).
- **Recursos:** o cadastro de **um** dos dois; Visual Studio; draw.io; Terminal; `AT05_BlocosParaCopiar.txt`; `AT05_Oficina_v2.drawio`; as suas AT03 e AT04, abertas ao lado; Material Teórico, seções 5 a 14.
- **Conhecimentos envolvidos:** 4.8 Relacionamentos de objetos; 4.8.2 Agregação; 4.8.3 Composição; 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT03 e AT04; o cadastro entregue na Aula 6.
- **Entregáveis:** o repositório da dupla com três commits novos e o diagrama versão 2.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V8, no fim da atividade.
- **Evidências esperadas:** a tela com as três tabelas; os testes T1 a T4; os commits das duas pessoas.

> **Uma pessoa digita; a outra lê, confere e pergunta.** Na metade, vocês trocam: a Pessoa 1 digita as Partes A e B, e a Pessoa 2, as Partes C e D. Executem no fim de cada parte e só avancem quando funcionar.

#### Preparação — Uma dupla, um repositório (10 min)

1. Escolham de quem é o cadastro que continua. Tanto faz: os dois têm as mesmas classes. Empatou? Fica o de quem faz aniversário primeiro no ano. O outro continua guardado na conta do colega.
2. **Pessoa 1**, a dona do repositório: convide a outra pessoa (Guia do Git, seção 26). **Pessoa 2:** aceite o convite e traga a cópia para `BE`, no seu computador (seção 25):

```powershell
git clone https://github.com/USUARIO-DA-PESSOA-1/cadastro-da-oficina.git
```

3. Combinem e escrevam:

| O combinado da dupla | A gente decidiu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|
| Quem é a Pessoa 1 e quem é a Pessoa 2 | |
| Se um achar um erro do outro, como vai avisar? | |
| Se a gente discordar, como vai decidir? | |

#### Parte A — A máquina do colega (8 min · digita a Pessoa 1)

Na prova, um recebeu a PRENSA-11 e o outro, a PRENSA-12. Agora a oficina tem as **cinco** máquinas.

1. No programa, criem a máquina que falta e registrem a leitura dela:

| Máquina | Limite | Ano | Leitura |
|---|---|---|---|
| PRENSA-11 | 85 °C | 2021 | 85 °C |
| PRENSA-12 | 75 °C | 2023 | 75 °C |

2. Troquem o vetor `maquinas` por uma lista que cresce, com um `Add` para cada máquina.
3. Apaguem o laço `for` das máquinas e colem o **Bloco 1** de `AT05_BlocosParaCopiar.txt`. Ele é o mesmo laço, com `foreach`.
4. Executem. Aparecem cinco máquinas? \_\_\_\_\_\_\_\_\_\_ Se chegar mais uma amanhã, quantas linhas vocês escrevem? \_\_\_\_\_\_\_\_\_\_

#### Parte B — A ordem com vários serviços (22 min · digita a Pessoa 1)

1. **Antes de programar, decidam:** se a ordem for apagada, os serviços dela continuam? \_\_\_\_\_\_\_\_\_\_ Então é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, e o `new Servico` fica \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
2. Na pasta `Ordens`, criem a classe `Servico`:

| Dado ou método | O que é | O que recusa |
|---|---|---|
| `Descricao` | texto | |
| `Minutos` | número inteiro: o tempo previsto | |
| Construtor | recebe a descrição e os minutos | Menos de 1 minuto: `ArgumentException` |

3. Na classe `OrdemDeServico`, façam as três peças:
    - o dado `Servico`, que era um texto, vira a lista `Servicos`;
    - o construtor deixa de receber o serviço e cria a lista vazia;
    - o método novo `AdicionarServico(string descricao, int minutos)` cria o serviço e guarda. Se a ordem está **Concluída**, recusa com `InvalidOperationException`.
4. Ainda na ordem, o método `CalcularMinutos()` soma os minutos de todos os serviços. É um acumulador dentro de um `foreach`.
5. O `Program.cs` ficou com erros: é a **sua lista de tarefas**. Cada ordem agora nasce sem o serviço, e recebe os seus logo abaixo:

```csharp
OrdemDeServico ordem101 = new OrdemDeServico(101, prensa02);
ordem101.AdicionarServico("Trocar o sensor de temperatura", 40);
ordem101.AdicionarServico("Testar a leitura do sensor", 15);
```

| Ordem | Serviço | Minutos |
|---|---|---|
| 101 | Trocar o sensor de temperatura | 40 |
| 101 | Testar a leitura do sensor | 15 |
| 102 | Trocar a correia do motor | 60 |
| 103 | Lubrificar as guias | 20 |
| 104 | Instalar a grade de proteção (cartão X) | 90 |
| 104 | Trocar a mangueira de óleo (cartão Y) | 45 |

6. Troquem o vetor `ordens` por uma lista que cresce. Apaguem tudo o que mostrava as ordens e colem o **Bloco 2**. Executem. No cadastro de quem fez o cartão X, a parte de baixo fica assim:

```text
ORDENS DE SERVIÇO
Ordem  Máquina     Status         Técnico       Tempo
101    PRENSA-02   Concluída      Carla Dias    55 min
       - Trocar o sensor de temperatura (40 min)
       - Testar a leitura do sensor (15 min)
102    PRENSA-05   Concluída      Davi Reis     60 min
       - Trocar a correia do motor (60 min)
103    PRENSA-08   Aberta                       20 min
       - Lubrificar as guias (20 min)
104    PRENSA-11   Em andamento   Carla Dias    90 min
       - Instalar a grade de proteção (90 min)
```

No cartão Y, mudam o status e o técnico das ordens 102 e 103, e a ordem 104 tem 45 min.

7. Testem, uma linha por vez, **antes** da linha `List<OrdemDeServico> ordens`. Escrevam o que esperam, executem e apaguem a linha:

| Teste | Linha | Esperado&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| T1 | `ordem101.AdicionarServico("Limpar o painel", 10);` | | |
| T2 | `ordem103.AdicionarServico("Limpar o painel", 0);` | | |
| T3 | `ordem104.AdicionarServico("Limpar o painel", 10);` | | |

8. **Pessoa 1:** gravem e enviem. Depois avise: "enviei".

```powershell
git add .
git commit -m "A ordem tem vários serviços, com o tempo de cada um"
git push
```

#### Parte C — A equipe e os técnicos (16 min · digita a Pessoa 2)

1. **Pessoa 2**, no seu computador: `git pull`. Abra o projeto e execute: a tela precisa ser a da Parte B.
2. **Decidam:** se a equipe acabar, os técnicos continuam? \_\_\_\_\_\_\_\_\_\_ Então é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, e o método recebe \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. Criem a pasta `Equipes`, com duas classes:
    - `Tecnico`: `Nome` e `Telefone`, os dois textos;
    - `Equipe`: `Nome`, a lista `Tecnicos` e o método `Incluir(Tecnico tecnico)`.
4. No programa, **antes** da ordem 101, criem as fichas e as equipes. Os ramais são inventados:

| Técnico | Telefone | Equipes |
|---|---|---|
| Carla Dias | ramal 31 | Manutenção da manhã **e** Plantão de sábado |
| Davi Reis | ramal 32 | Manutenção da manhã |

5. O nome da Carla agora mora na ficha dela. Troquem `Iniciar("Carla Dias")` por `Iniciar(carla.Nome)`, e façam o mesmo com o Davi.
6. Criem a lista `equipes`, com as duas, e colem o **Bloco 3** no fim do programa. Executem:

```text
EQUIPES
Manutenção da manhã: 2 técnico(s)
- Carla Dias, ramal 31
- Davi Reis, ramal 32
Plantão de sábado: 1 técnico(s)
- Carla Dias, ramal 31
```

7. A Carla mudou de ramal. Em quantos lugares do código vocês mexem? \_\_\_\_\_\_\_\_\_\_ Em quantas equipes a tela muda? \_\_\_\_\_\_\_\_\_\_
8. Teste T4: escrevam `carla.Telefone = "ramal 40";` no programa. O que o Visual Studio diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apaguem a linha.
9. **Pessoa 2:** gravem e enviem, com a mensagem `A equipe guarda os seus técnicos`. Avise: "enviei".

<div style="break-before: page"></div>

#### Parte D — O diagrama, versão 2 (16 min · digita a Pessoa 2)

1. Abram `AT05_Oficina_v2.drawio` no draw.io.

<img src="img/at05_inicio.png" alt="O arquivo de início da oficina: as quatro caixas da versão 1, três caixas vazias com NomeDaClasse, e, no canto, uma ligação de losango vazio e uma de losango cheio, soltas" width="640">

2. Preencham as três caixas novas, olhando o código: a de cima é a `Servico`; as de baixo são a `Equipe` e a `Tecnico`.
3. Na caixa `OrdemDeServico`, o desenho ficou para trás. São **quatro** mudanças: um dado, o construtor e dois métodos novos.
4. Prendam as duas ligações. O losango fica do lado de quem \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
5. Salvem em `Diagramas`, no projeto, com o nome `Diagrama_de_Classes.drawio`, por cima do antigo. Exportem o PNG com o mesmo nome. A versão 1 não se perde: ela está no Git.
6. **Pessoa 2:** gravem e enviem, com a mensagem `Diagrama de classes, versão 2`. **Pessoa 1**, no seu computador: `git pull`.
7. Confiram quem fez o quê:

```powershell
git shortlog -sn HEAD
```

> Não deu tempo de terminar o diagrama? Combinem quem termina e tragam pronto na Aula 8.

#### Confiram antes de chamar o docente

| | A gente conferiu | Sim |
|---|---|---|
| V1 | As cinco máquinas aparecem, e `maquinas` é uma `List` | |
| V2 | A ordem 101 mostra dois serviços e 55 min | |
| V3 | T1: a ordem Concluída recusa um serviço novo | |
| V4 | T2: o serviço com 0 minuto é recusado | |
| V5 | A Carla está nas duas equipes, e `new Tecnico("Carla Dias"` aparece **uma vez só** | |
| V6 | O `Servicos.Add` e o `Tecnicos.Add` aparecem só dentro das classes (**Ctrl + Shift + F**) | |
| V7 | No diagrama, o losango cheio está na `OrdemDeServico`, e o vazio, na `Equipe` | |
| V8 | O `git shortlog` mostra as **duas** pessoas | |

**Terminou?** Saiam da conta do GitHub (Guia do Git, seção 27). Depois, a AT06.

<div style="break-before: page"></div>

## AT06 — Complementar: as séries para assistir

- **Contextualização:** um aplicativo guarda as séries que você quer ver. O diagrama está pronto, o programa também. Faltam duas classes.
- **Objetivo:** ler um diagrama com losangos e escrever o código que combina com ele.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_SeriesParaAssistir`; Material Teórico, seções 9 e 10.
- **Conhecimentos envolvidos:** 4.8.2 Agregação; 4.8.3 Composição; 5.1 Diagrama de classes (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT05.
- **Entregáveis:** o projeto funcionando, sem mudar o `Program.cs`.
- **Critérios de avaliação:** formativa, sem nota. A tela é igual à esperada.
- **Evidências esperadas:** a tela do programa.

<img src="img/at06_series.png" alt="Diagrama: ListaParaAssistir com losango vazio para Serie, e Serie com losango cheio para Episodio" width="640">

1. Abra o projeto. Ele **não compila, de propósito**: a Lista de Erros mostra o que falta nas classes `Serie` e `ListaParaAssistir`.
2. Olhe os losangos e responda antes de escrever: qual das duas classes tem um `new` dentro do método que adiciona? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Escreva as duas classes a partir do diagrama. A `Episodio` está pronta. Execute:

```text
Sexta à noite
- Planeta Abacate: 2 episódio(s), 87 min
- Resgate na Serra: 1 episódio(s), 38 min
Com a família
- Resgate na Serra: 1 episódio(s), 38 min
```

4. A série "Resgate na Serra" aparece em duas listas. Se ela ganhar um episódio novo, em quantas listas o tempo muda? \_\_\_\_\_\_\_\_\_\_ Teste no `Program.cs`.
5. **Quer mais um?** Escreva na `ListaParaAssistir` um método que responde o tempo total da lista. Dica: para cada série, some o `CalcularMinutos()` dela.

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com o código para completar

- **Contextualização:** se a dupla travou na AT05, siga este roteiro com o docente. As telas são as da AT05.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 72 min, no lugar do enunciado da AT05. A preparação, as tabelas, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as tabelas e as telas; as suas AT03 e AT04, abertas ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V8).
- **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — A lista das máquinas (Parte A)

```csharp
List<Maquina> maquinas = new List<____________>();
maquinas.Add(prensa02);
maquinas.Add(____________);
```

Continue até a quinta. Depois, cole o Bloco 1 no lugar do laço antigo e execute.

#### Passo 2 — A classe `Servico` (Parte B)

Na pasta `Ordens`: **Adicionar > Classe...**, `Servico.cs`.

```csharp
public class Servico
{
    public string Descricao { get; private set; }
    public int ____________ { get; private set; }   // tempo previsto

    public Servico(string descricao, int minutos)
    {
        if (minutos < ____)
        {
            throw new ArgumentException($"Tempo inválido no serviço {descricao}: {minutos} min. Use 1 ou mais.");
        }

        Descricao = ____________;
        Minutos = minutos;
    }
}
```

#### Passo 3 — A ordem guarda uma lista (Parte B)

Na `OrdemDeServico`, três trocas:

| Onde | Antes | Depois |
|---|---|---|
| O dado | `public string Servico { get; private set; }` | `public List<____________> Servicos { get; private set; }` |
| Construtor, os parênteses | `(int numero, Maquina maquina, string servico)` | `(int numero, Maquina maquina)` |
| Construtor, dentro | `Servico = servico;` | `Servicos = new ____________________();` |

Os dois métodos novos, logo depois do construtor:

```csharp
public void AdicionarServico(string descricao, int minutos)
{
    if (Status == StatusDaOrdem.____________)
    {
        throw new InvalidOperationException($"A ordem {Numero} está Concluída. Não dá para adicionar um serviço.");
    }

    Servicos.Add(new ____________(descricao, minutos));   // o serviço nasce aqui dentro
}

public int CalcularMinutos()
{
    int total = 0;   // acumulador

    foreach (Servico servico in ____________)
    {
        total = total + servico.____________;
    }

    return total;
}
```

No programa, siga a tabela da Parte B. Depois a lista das ordens, o Bloco 2, os testes e o commit.

#### Passo 4 — A equipe e os técnicos (Parte C)

Agora digita a **Pessoa 2**, no computador dela: primeiro, `git pull`. Crie a pasta `Equipes` e a classe `Tecnico`, com `Nome` e `Telefone`. Agora a `Equipe`, igual ao `Time` da AT03:

| No `Time` | Na `Equipe` |
|---|---|
| `List<Jogador> Elenco` | `List<____________> Tecnicos` |
| `Elenco = new List<Jogador>();` | `Tecnicos = ______________________;` |
| `Convocar(Jogador jogador)` | `Incluir(____________ tecnico)` |
| `Elenco.Add(jogador);` | `Tecnicos.Add(____________);` |

No programa, antes da ordem 101:

```csharp
Tecnico carla = new Tecnico("Carla Dias", "ramal 31");
Tecnico davi = new Tecnico("____________", "____________");

Equipe manha = new Equipe("Manutenção da manhã");
manha.Incluir(carla);
manha.Incluir(____________);
```

Na primeira linha do arquivo: `using SA1_CadastroDaOficina.____________;`. Faça a equipe do plantão, a lista `equipes` e cole o Bloco 3.

#### Passo 5 — O diagrama (Parte D)

Faça a Parte D da AT05 com esta ajuda:

| Caixa | Dados | Construtor e métodos |
|---|---|---|
| `Servico` | `+ Descricao: string`<br>`+ Minutos: ______` | `+ Servico(descricao: string, minutos: int)` |
| `Equipe` | `+ Nome: string`<br>`+ Tecnicos: List<________>` | `+ Equipe(nome: string)`<br>`+ Incluir(tecnico: Tecnico)` |
| `Tecnico` | `+ Nome: string`<br>`+ ____________: string` | `+ Tecnico(nome: string, telefone: string)` |

<div style="break-before: page"></div>

## Fechamento — O semáforo da aula e da dupla

Nome: ______________________________    Trabalhei com: ______________________________

**Individual.** Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei criar uma lista, pôr itens nela e passar por todos. | | | |
| 2. Sei separar agregação e composição com a pergunta "e se o todo sumir?". | | | |
| 3. Sei mostrar no código onde isso aparece: quem faz o `new`. | | | |

Agora, a dupla. Marque **sempre**, **às vezes** ou **ainda não**:

| Frase | Sempre | Às vezes | Ainda não |
|---|---|---|---|
| 4. Digitei a minha parte e expliquei o que fazia. | | | |
| 5. Li e perguntei enquanto a outra pessoa digitava, sem tomar o teclado. | | | |
| 6. Quando a gente discordou, os dois falaram antes de decidir. | | | |

- Uma coisa que a outra pessoa fez e que ajudou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

- Na próxima aula, eu vou mudar: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
