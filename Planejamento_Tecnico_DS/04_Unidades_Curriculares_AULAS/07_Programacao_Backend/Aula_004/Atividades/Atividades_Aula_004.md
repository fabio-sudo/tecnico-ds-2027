# Aula 4 — Caderno de atividades

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula04` e salve nela os treinos de hoje. O projeto da oficina continua em `BE\SA1_CadastroDaOficina`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: quem joga no gol? | Individual, no papel e depois na tela | 13 min | E2 |
| AT02 | Dinâmica: o quadro de missões | Em grupos de quatro, com o quadro, os cartões e os pedidos | 15 min | E3 |
| AT03 | Prática guiada: a lista fechada | Individual, no Visual Studio, junto com o docente | 27 min | E4 |
| AT04 | Prática guiada: o quadro de missões, no código e nas gavetas | Individual, no Visual Studio, junto com o docente | 30 min | E5 |
| AT05 | **Desafio da SA1:** a ordem de serviço | Individual, no Visual Studio, no Terminal e no GitHub | 73 min | E6 |
| AT06 | Complementar: a Lia em dois lugares | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 73 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente, na pasta `Codigo_Fonte`):

- `Exemplo_CopoDeAcai` e `Exemplo_ShowOrganizado`: exemplos do Material Teórico;
- `AT01_QuemJogaNoGol`, `AT03_ListaFechada`, `AT04_QuadroDeMissoes` e `AT06_HeroiOcupado`: os pontos de partida dos treinos;
- `AT05_BlocoDasOrdens.txt`: a parte do programa que mostra as ordens, para copiar e colar na AT05;
- o quadro, os cartões, as regras e os pedidos da AT02, em papel.

A AT05 continua o **seu** projeto da Aula 3. Se ele não está pronto, peça ao docente o ponto de partida.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (ler um erro), 10 (abrir um projeto pronto) e 16 (ler a exceção);
- Git: seções 20 (o commit que fecha uma etapa) e 23 (o ciclo de todo dia, com o push).

---

## AT01 — Retomada: quem joga no gol?

- **Contextualização:** o time tem duas pessoas que jogam no gol. O programa conta e diz que só tem uma. **Não vale nota:** serve para ver o que ficou da Aula 3.
- **Objetivo:** ler um programa com dados trancados e um construtor que confere, dizer o que ele mostra e achar por que a conta não bate.
- **Tempo estimado:** 13 min (papel 8, conferência na tela 5).
- **Recursos:** este caderno. Depois, o projeto `AT01_QuemJogaNoGol` no Visual Studio.
- **Conhecimentos envolvidos:** retomada da Aula 3 (4.3.6 Modificadores de acesso, PC p. 50) e do vetor de objetos.
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 a 3 de Back-End.
- **Entregáveis:** as seis respostas.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** a folha respondida antes de executar, com as correções depois.

<div style="break-before: page"></div>

Leia o programa **sem executar**:

```csharp
Jogador ana = new Jogador("Ana", 1, "Gol");
Jogador bia = new Jogador("Bia", 4, "Defesa");
Jogador caio = new Jogador("Caio", 12, "gol");
Jogador duda = new Jogador("Duda", 11, "Ataque");

Jogador[] time = { ana, bia, caio, duda };
int noGol = 0;   // contador

for (int i = 0; i < time.Length; i++)
{
    Console.WriteLine(time[i].Apresentar());

    if (time[i].Posicao == "Gol")
    {
        noGol = noGol + 1;
    }
}

Console.WriteLine($"No gol: {noGol}");

class Jogador
{
    const int CamisaMaxima = 99;

    public string Nome { get; private set; }
    public int Camisa { get; private set; }
    public string Posicao { get; private set; }

    public Jogador(string nome, int camisa, string posicao)
    {
        if (camisa < 1 || camisa > CamisaMaxima)
        {
            throw new ArgumentException($"Camisa inválida: {camisa}. Use de 1 a {CamisaMaxima}.");
        }

        Nome = nome;
        Camisa = camisa;
        Posicao = posicao;
    }

    public void MudarPosicao(string nova)
    {
        Posicao = nova;
    }

    public string Apresentar()
    {
        return $"{Camisa} - {Nome}: {Posicao}";
    }
}
```

1. Quem pode **ler** a camisa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem pode **gravar**? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    Que palavra diz isso? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. O que aparece na tela? Escreva as cinco linhas.

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Quantas pessoas jogam no gol, de verdade? \_\_\_\_\_\_\_\_ E o programa diz quantas? \_\_\_\_\_\_\_\_
4. Por que a conta não bate? Que linha do programa causou isso?

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

5. O que acontece com a linha `new Jogador("Eva", 0, "Meio")`?

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

6. E com `new Jogador("Eva", 5, "Batata")`? Alguém recusa?

    \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Conferência (5 min).** Abra o projeto, execute e corrija a sua folha com outra cor.

<div style="break-before: page"></div>

## AT02 — Dinâmica: o quadro de missões

- **Contextualização:** no jogo, as missões ficam num quadro com três lugares. Cada cartão diz a missão e quem faz. Só que os pedidos chegam de todo jeito.
- **Objetivo:** descobrir os dois motivos para recusar um pedido: o lugar que não existe e a hora errada.
- **Tempo estimado:** 15 min (combinar 2, pedidos 9, conversa 4).
- **Recursos:** o quadro, os quatro cartões, as regras e os dez pedidos do grupo; lápis.
- **Conhecimentos envolvidos:** 4.7 Enumerações; 4.3 Classes (PC p. 49-50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** a tabela do grupo e o quadro como ficou no fim.
- **Critérios de avaliação:** formativa, sem nota. O grupo separa os pedidos aceitos dos recusados e diz o motivo.
- **Evidências esperadas:** a tabela preenchida.

**Regras**

1. Os quatro cartões começam em **Disponível**.
2. Um cuida do **quadro** e só move o cartão quando deixarem. Um cuida das **regras** e decide. Os outros dois leem os **pedidos** em voz alta, um de cada vez. Em trio, só um lê.
3. Os pedidos ficam empilhados, com o 1 em cima. No pedido 6, quem lia troca de lugar com quem cuidava do quadro e das regras.
4. A resposta é **"aceito"** ou **"recusado"**. Se recusar, diga o motivo.

| Nº | Aceito ou recusado? | Para onde o cartão foi, ou o motivo da recusa |
|---|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |
| 9 | | |
| 10 | | |

**No fim, onde está cada cartão?**

| Gato | Portão | Mapa | Dragão |
|---|---|---|---|
| | | | |

**Para fechar**

- Há dois motivos para recusar. Escrevam os números dos pedidos:
    - **o lugar não existe** no quadro: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - **a hora está errada** (o lugar existe, mas o cartão não podia ir agora): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O pedido 2 foi recusado, e o 9 pediu a mesma coisa e foi aceito. O que mudou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: a lista fechada

- **Contextualização:** no time da AT01, `"Gol"` e `"gol"` são posições diferentes. A gente vai acabar com isso.
- **Objetivo:** trocar um texto por uma lista fechada de valores e ver o Visual Studio barrar o que está fora dela.
- **Tempo estimado:** 27 min.
- **Recursos:** o projeto `AT03_ListaFechada`; Material Teórico, seções 2 a 5.
- **Conhecimentos envolvidos:** 4.7 Enumerações (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT02.
- **Entregáveis:** o projeto em `BE\Aula04`, com a posição numa lista fechada.
- **Critérios de avaliação:** formativa, sem nota. O programa se comporta como esperado em cada passo.
- **Evidências esperadas:** a tela do passo 3, com `No gol: 2`.

Copie o projeto para `BE\Aula04`, abra e execute. É o time da AT01: `No gol: 1`.

#### Passo 1 — Piore de propósito (3 min)

Depois das quatro fichas, escreva mais um absurdo e execute:

```csharp
bia.MudarPosicao("Batata");
```

A Bia joga na posição \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. O Visual Studio reclamou? \_\_\_\_\_\_\_\_\_\_

#### Passo 2 — Escreva a lista (8 min)

1. Logo **acima** de `class Jogador`, escreva a lista das posições que existem:

```csharp
enum PosicaoEmCampo
{
    Gol,
    Defesa,
    Meio,
    Ataque
}
```

2. Agora diga à classe que a posição sai dessa lista. Troque `string` por `PosicaoEmCampo` em **três lugares**:
    - na propriedade: `public PosicaoEmCampo Posicao { get; private set; }`
    - no construtor: `PosicaoEmCampo posicao`
    - no `MudarPosicao`: `PosicaoEmCampo nova`
3. Quantos erros apareceram? \_\_\_\_\_\_\_\_ É o que a gente quer: o Visual Studio achou, sozinho, todos os lugares que usavam texto.

> **Leia em voz alta:** "o dado se chama Posicao, e só aceita o que está na lista PosicaoEmCampo".

#### Passo 3 — Escolha da lista (9 min)

1. Troque cada texto por um valor da lista. Digite `PosicaoEmCampo` e o ponto: as opções **aparecem**. O primeiro está pronto:

```csharp
Jogador ana = new Jogador("Ana", 1, PosicaoEmCampo.Gol);
```

2. Troque também a pergunta do `if`. Sem aspas.
3. A Bia vai para o **Meio**, e o Caio joga no **Gol**. Execute:

```text
1 - Ana: Gol
4 - Bia: Meio
12 - Caio: Gol
11 - Duda: Ataque
No gol: 2
```

A conta bateu. Por que agora ninguém consegue escrever `gol` com letra minúscula? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — Ataque a lista (4 min)

Troque a posição nova da Bia por `PosicaoEmCampo.Batata`. **Não execute:** olhe a Lista de Erros. O que ela diz? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

O erro apareceu **antes** ou **depois** de executar? \_\_\_\_\_\_\_\_\_\_\_\_ Volte para `Meio`.

#### Passo 5 — Uma posição nova (3 min)

O campeonato criou a posição **Lateral**. Escreva na lista e mude a Bia para ela:

```text
4 - Bia: Lateral
```

Em quantos lugares da **lista** e da **classe** você mexeu? \_\_\_\_\_\_\_\_

---

## AT04 — Prática guiada: o quadro de missões, no código e nas gavetas

- **Contextualização:** o quadro da AT02 virou programa. Só que uma missão está **Concluída** sem nunca ter começado. E está tudo num arquivo só.
- **Objetivo:** recusar o que está fora de hora e organizar o projeto, com um arquivo para cada classe.
- **Tempo estimado:** 30 min (Parte A 5, Parte B 9, Parte C 16).
- **Recursos:** o projeto `AT04_QuadroDeMissoes`; Material Teórico, seções 7 a 11.
- **Conhecimentos envolvidos:** 4.7 Enumerações; 4.3 Classes; 4.2 Pacotes (PC p. 49-50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com o `Concluir` que recusa, em duas pastas e três arquivos novos.
- **Critérios de avaliação:** formativa, sem nota. A tela da Parte C é igual à da Parte B.
- **Evidências esperadas:** a tela da Parte B e o Gerenciador de Soluções com as pastas.

#### Parte A — Ache o absurdo (5 min)

Copie o projeto para `BE\Aula04`, abra e execute:

```text
Resgatar o gato   Lia    Concluída
Abrir o portão    Theo   Concluída
Achar o mapa      Kai    Em andamento
```

1. Que missão foi concluída sem nunca começar? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Que linha fez isso? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. O método `Iniciar` confere onde a missão está. E o `Concluir`? \_\_\_\_\_\_\_\_\_\_\_\_
3. No programa, `quadro[i].Heroi.Nome` mostra o quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Por que tem **dois** pontos? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — A hora certa (9 min)

1. No método `Concluir`, **antes** da linha que muda o status, escreva a regra: se a missão **não** está Em andamento, recuse. Use o `Iniciar` como modelo. A mensagem precisa ficar assim:

```text
Unhandled exception. System.InvalidOperationException: Abrir o portão está Disponível. Só dá para concluir uma missão Em andamento.
```

2. Execute. O programa para na linha do seu `throw`. Pare a depuração (**Shift + F5**).
3. O Theo ainda não começou. Apague do programa a linha que concluía o portão e execute:

```text
Resgatar o gato   Lia    Concluída
Abrir o portão    Theo   Disponível
Achar o mapa      Kai    Em andamento
```

4. A tela diz `Disponível`, com acento. Onde esse texto está escrito? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — Cada classe na sua gaveta (16 min)

**Junto com o docente: a primeira gaveta.**

1. No Gerenciador de Soluções, botão direito no projeto: **Adicionar > Nova Pasta**. Nome: `Personagens`.
2. Botão direito na pasta: **Adicionar > Classe...**. Nome: `Personagem.cs`.
3. No `Program.cs`, recorte a classe `Personagem` inteira. No arquivo novo, cole **no lugar** da classe vazia e escreva `public` na frente.
4. O `Program.cs` ficou com erros. Leia a mensagem: o que ela diz que falta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Na **primeira linha** do `Program.cs`, escreva e execute:

```csharp
using AT04_QuadroDeMissoes.Personagens;
```

A tela é a mesma da Parte B.

**Agora é com você: a segunda gaveta.** Crie a pasta `Missoes`, com dois arquivos: `StatusDaMissao.cs` e `Missao.cs`.

| Confira | Sim |
|---|---|
| A lista começa com `public enum`, e a classe com `public class` | |
| O `Program.cs` abre as **duas** gavetas com `using` | |
| O `Missao.cs` também tem um `using`. Qual? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | |
| No `Program.cs` não sobrou nenhuma classe e nenhuma lista | |
| A tela é igual à da Parte B | |

---

<div style="break-before: page"></div>

## AT05 — Desafio da SA1: a ordem de serviço

- **Contextualização:** na planilha da oficina, a ordem **102** está Concluída, e ninguém sabe quem fez o serviço. O supervisor mandou reabrir a ordem e refazer a conferência na PRENSA-05. E pediu: "no programa novo, isso não pode acontecer".
- **Objetivo:** criar a classe `OrdemDeServico`, com o status numa lista fechada e um caminho que não se pula, e organizar o projeto em pastas.
- **Tempo estimado:** 73 min (Parte A 6, Parte B 14, Parte C 13, Parte D 24, Parte E 16).
- **Recursos:** o seu projeto `BE\SA1_CadastroDaOficina`; Visual Studio; Terminal; Material Teórico, seções 6 a 12; a sua AT04, aberta ao lado; o projeto `Exemplo_ShowOrganizado`; Guia do Git, seções 20 e 23.
- **Conhecimentos envolvidos:** 4.7 Enumerações; 4.2 Pacotes; 4.3 Classes (PC p. 49-50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT03 — Aplicar técnicas de código limpo (PC p. 48).
- **Requisitos:** AT03 e AT04; o projeto da Aula 3 funcionando.
- **Entregáveis:** as tabelas das Partes A e E; o projeto organizado, com a classe `OrdemDeServico`, três commits novos e o envio ao GitHub.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V6, no fim da atividade.
- **Evidências esperadas:** a tela com as ordens; os casos 10 a 14 da tabela de testes; o código; o `git log --oneline`.

> **Uma parte de cada vez.** Execute no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — Da planilha para a ficha (6 min, no papel)

<img src="img/planilha_ordens.png" alt="Planilha das ordens: 101, PRENSA-02, Trocar o sensor de temperatura, Concluída, Carla Dias; 102, PRENSA-05, Trocar a correia do motor, Concluída, sem técnico; 103, PRENSA-08, Lubrificar as guias, Aberta, sem técnico" width="560">

| Coluna da planilha | Nome na classe | Tipo |
|---|---|---|
| Ordem | `Numero` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Máquina | `Maquina` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Serviço | `Servico` | |
| Status | `Status` | |
| Técnico | `Tecnico` | |

1. Na planilha, a máquina é um texto. Na classe, o que é melhor guardar: o nome ou a ficha? Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Quais são os três valores da lista de status, na ordem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Que regra impede a história da ordem 102? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — O status da máquina vira lista (14 min)

1. Acima de `class Maquina`, escreva a lista `StatusDaMaquina`, com dois valores: `Operando` e `EmManutencao`.
2. Troque o tipo da propriedade `Status` e corrija as **três** linhas da classe que gravam nela.
3. No programa, a pergunta do `if` agora compara com a lista.
4. Na classe, escreva o método `DescreverStatus`, que responde `"Operando"` ou `"Em manutenção"`. Use esse método na linha que mostra a tabela.
5. Execute. **A tela precisa ser igual à da Aula 3:**

```text
CADASTRO DA OFICINA
Máquina      Limite    Ano   Leitura   Situação           Status
PRENSA-02     80 °C   2015     76 °C   Dentro do limite   Operando
PRENSA-05     95 °C   2019     31 °C   Dentro do limite   Operando
PRENSA-08     70 °C   2012     90 °C   ACIMA DO LIMITE    Em manutenção
Em manutenção: 1
```

6. Grave o primeiro commit de hoje:

```powershell
git add .
git commit -m "Maquina: o status agora é uma lista fechada"
```

#### Parte C — A primeira gaveta da oficina (13 min)

1. Crie a pasta `Maquinas`, com dois arquivos: `StatusDaMaquina.cs` e `Maquina.cs`. Leve a lista e a classe para lá, como na AT04.
2. Abra a gaveta no `Program.cs`. Qual é a linha? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Execute: a tela é a mesma. Grave o segundo commit:

```powershell
git add .
git commit -m "Maquina e StatusDaMaquina em arquivos próprios, na pasta Maquinas"
```

#### Parte D — A ordem de serviço (24 min)

1. Crie a pasta `Ordens`, com dois arquivos:
    - `StatusDaOrdem.cs`: a lista com `Aberta`, `EmAndamento` e `Concluida`;
    - `OrdemDeServico.cs`: a classe, com os cinco dados da Parte A, trancados.
2. A classe precisa saber fazer isto:

| Parte | O que faz | O que recusa |
|---|---|---|
| Construtor (número, máquina, serviço) | A ordem nasce **Aberta** e com o técnico em branco: `Tecnico = "";` | — |
| `Iniciar(string tecnico)` | Guarda o técnico e passa para Em andamento | Se a ordem não está Aberta (`InvalidOperationException`); se o técnico veio em branco (`ArgumentException`) |
| `Concluir()` | Passa para Concluída | Se a ordem não está Em andamento (`InvalidOperationException`) |
| `DescreverStatus()` | Responde o texto com acento | — |

3. No **fim** do `Program.cs`, cole este bloco (está em `Codigo_Fonte/AT05_BlocoDasOrdens.txt`, pronto para copiar). E abra a gaveta nova, na primeira linha:

```csharp
OrdemDeServico ordem101 = new OrdemDeServico(101, prensa02, "Trocar o sensor de temperatura");
OrdemDeServico ordem102 = new OrdemDeServico(102, prensa05, "Trocar a correia do motor");
OrdemDeServico ordem103 = new OrdemDeServico(103, prensa08, "Lubrificar as guias");

ordem101.Iniciar("Carla Dias");
ordem101.Concluir();
ordem102.Iniciar("Davi Reis");

OrdemDeServico[] ordens = { ordem101, ordem102, ordem103 };

Console.WriteLine();
Console.WriteLine("ORDENS DE SERVIÇO");
Console.WriteLine("Ordem  Máquina     Serviço                          Status         Técnico");

for (int i = 0; i < ordens.Length; i++)
{
    Console.Write($"{ordens[i].Numero,-7}{ordens[i].Maquina.Nome,-12}{ordens[i].Servico,-33}");
    Console.WriteLine($"{ordens[i].DescreverStatus(),-15}{ordens[i].Tecnico}");
}
```

4. Execute. Depois do cadastro das máquinas, aparece:

```text
ORDENS DE SERVIÇO
Ordem  Máquina     Serviço                          Status         Técnico
101    PRENSA-02   Trocar o sensor de temperatura   Concluída      Carla Dias
102    PRENSA-05   Trocar a correia do motor        Em andamento   Davi Reis
103    PRENSA-08   Lubrificar as guias              Aberta
```

#### Parte E — Prove, grave e envie (16 min)

**A tabela de testes continua.** Os casos 1 a 9 são os da Aula 3. Escreva cada linha **depois** de `ordem102.Iniciar("Davi Reis");`, uma de cada vez. Execute, anote e apague.

| Caso | O que tentar | Espero: aceita ou recusa? | O que aconteceu |
|---|---|---|---|
| 10 | `ordem103.Status = StatusDaOrdem.Concluida;` | \_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 11 | `ordem103.Concluir();` | | |
| 12 | `ordem103.Iniciar("");` | | |
| 13 | `ordem101.Iniciar("Davi Reis");` | | |
| 14 | `ordem103.Iniciar("Carla Dias");` | | |

Que casos contam a história da ordem 102? \_\_\_\_\_\_\_\_ **Guarde esta tabela** junto com a da Aula 3: as duas voltam na entrega, na Aula 6.

Confira que a tela é a da Parte D, grave o terceiro commit e envie:

```powershell
git add .
git commit -m "OrdemDeServico com status em lista fechada e técnico obrigatório"
git log --oneline
git push
```

**Sem internet ou sem acesso à conta?** Os commits já estão guardados no computador. Combine o envio com o docente. Se o projeto ainda não foi para o GitHub, faça antes o primeiro envio (Guia do Git, seções 21 e 22).

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma)

| A dúvida | O que decidi | Por quê |
|---|---|---|
| | | |
| | | |

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Preenchi a Parte A e sei dizer por que a ordem guarda a ficha da máquina, e não só o nome. | | |
| V2 | O status da máquina e o da ordem são listas fechadas. O texto com acento está só no `DescreverStatus`. | | |
| V3 | A ordem nasce Aberta. O `Iniciar` exige o técnico, e ninguém pula de Aberta para Concluída. As mensagens dizem o motivo. | | |
| V4 | Os casos 10 a 14 deram o esperado, e a tela final é a da Parte D. | | |
| V5 | O projeto tem duas pastas, com um arquivo para cada classe e cada lista. O `Program.cs` só tem o programa. | | |
| V6 | O `git log --oneline` mostra os três commits de hoje, e o projeto foi enviado ao GitHub (ou o envio foi combinado com o docente). | | |

---

<div style="break-before: page"></div>

## AT06 — Complementar: a Lia em dois lugares

- **Contextualização:** a Lia saiu para resgatar o gato. No mesmo instante, também saiu para acordar o dragão. Ninguém está em dois lugares ao mesmo tempo.
- **Objetivo:** fazer uma ficha pedir licença à outra antes de mudar.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_HeroiOcupado`, já nas gavetas; Material Teórico, seções 7 e 8.
- **Conhecimentos envolvidos:** 4.7 Enumerações; 4.3 Classes (PC p. 49-50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** o programa corrigido e as respostas.
- **Critérios de avaliação:** formativa, sem nota. A segunda missão é recusada enquanto a primeira não termina.
- **Evidências esperadas:** a recusa e a tela final.

1. Execute o projeto. O que está errado nesta tela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

```text
Resgatar o gato: Em andamento
Acordar o dragão: Em andamento
```

2. Na pasta `Personagens`, crie a lista `StatusDoHeroi`, com `Livre` e `EmMissao`.
3. Na classe `Personagem`:
    - escreva a propriedade `Status`; toda pessoa nasce `Livre`;
    - escreva `SairEmMissao()`, que recusa se a pessoa não está Livre;
    - escreva `Voltar()`, que deixa a pessoa Livre.
4. Na classe `Missao`, o `Iniciar` chama `Heroi.SairEmMissao();` e o `Concluir` chama `Heroi.Voltar();`. Execute. Agora a segunda missão é recusada:

```text
Unhandled exception. System.InvalidOperationException: Lia já está numa missão. Espere terminar.
```

5. No programa, termine a missão do gato antes de começar a do dragão:

```text
Resgatar o gato: Concluída
Acordar o dragão: Em andamento
```

6. No `Iniciar`, a linha `Heroi.SairEmMissao();` vem antes ou depois de mudar o status da missão? \_\_\_\_\_\_\_\_\_\_\_\_ O que dá errado na outra ordem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 73 min, no lugar do enunciado da AT05. As tabelas, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as tabelas e as telas; a sua AT04 e o projeto `Exemplo_ShowOrganizado`, abertos ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Da planilha para a ficha.** Faça a Parte A da AT05 com o docente. Em cada coluna, pergunte: "é número, é texto, é uma escolha da lista ou é outra ficha?".

#### Passo 2 — O status da máquina

A lista, acima de `class Maquina`:

```csharp
enum StatusDaMaquina
{
    Operando,
    ____________
}
```

Na classe, quatro trocas:

| Onde | Antes | Depois |
|---|---|---|
| Propriedade | `public string Status` | `public ____________ Status` |
| Construtor | `Status = "Operando";` | `Status = StatusDaMaquina.Operando;` |
| `EnviarParaManutencao` | `Status = "Em manutenção";` | `Status = StatusDaMaquina.____________;` |
| `VoltarAOperar` | `Status = "Operando";` | `Status = ____________________________;` |

O método novo, no fim da classe:

```csharp
    public string DescreverStatus()
    {
        if (Status == StatusDaMaquina.EmManutencao)
        {
            return "____________";
        }
        else
        {
            return "____________";
        }
    }
```

No programa, duas trocas: `{maquinas[i].Status}` vira `{maquinas[i].DescreverStatus()}`, e o `if` compara com `StatusDaMaquina.EmManutencao`. Execute: a tela é a da Parte B da AT05. Grave o commit da Parte B.

#### Passo 3 — A gaveta `Maquinas`

Siga a lista do Material Teórico, seção 11, primeiro com `StatusDaMaquina` e depois com `Maquina`. No `Program.cs`, a primeira linha fica:

```csharp
using SA1_CadastroDaOficina.____________;
```

Execute: a tela não muda. Grave o commit da Parte C.

#### Passo 4 — A ordem de serviço

Crie a pasta `Ordens` e a lista `StatusDaOrdem`. Depois, a classe. O começo está pronto:

```csharp
using SA1_CadastroDaOficina.Maquinas;

namespace SA1_CadastroDaOficina.Ordens
{
    public class OrdemDeServico
    {
        public int Numero { get; private set; }
        public Maquina Maquina { get; private set; }
        public string Servico { get; private set; }
        public ____________ Status { get; private set; }
        public string Tecnico { get; private set; }

        public OrdemDeServico(int numero, Maquina maquina, string servico)
        {
            Numero = numero;
            Maquina = maquina;
            Servico = ____________;
            Status = StatusDaOrdem.____________;
            Tecnico = "";   // ninguém pegou ainda
        }
```

Agora o `Iniciar`, com as duas conferências. Primeiro a **hora**, depois o **valor**:

```csharp
public void Iniciar(string tecnico)
{
    if (Status != StatusDaOrdem.____________)
    {
        throw new InvalidOperationException($"A ordem {Numero} está {DescreverStatus()}. Só uma ordem Aberta pode ser iniciada.");
    }

    if (tecnico == "")
    {
        throw new ArgumentException($"Falta o técnico da ordem {Numero}. Diga quem vai fazer o serviço.");
    }

    Tecnico = ____________;
    Status = StatusDaOrdem.____________;
}
```

O `Concluir` e o `DescreverStatus` são iguais aos da `Missao`, da AT04. Copie e troque:

| Na `Missao` | Na `OrdemDeServico` |
|---|---|
| `StatusDaMissao` | `StatusDaOrdem` |
| `Disponivel` e `"Disponível"` | `____________` e `"____________"` |
| `{Nome} está` | `A ordem {____________} está` |
| `Só dá para concluir uma missão Em andamento.` | `Só uma ordem Em andamento pode ser concluída.` |

Cole o bloco do programa (Parte D da AT05), abra a gaveta `Ordens` e execute.

#### Passo 5 — Testes, commit e envio

Faça a **Parte E** da AT05 com o docente.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei escrever uma lista fechada e escolher um valor dela. | | | |
| 2. Sei guardar uma ficha dentro da outra e chegar aos dados dela. | | | |
| 3. Sei recusar um pedido fora de hora e dizer o motivo. | | | |
| 4. Sei levar uma classe para um arquivo próprio, numa pasta, e abrir com `using`. | | | |
| 5. Minha `OrdemDeServico` passou nos casos 10 a 14, com os commits gravados. | | | |
