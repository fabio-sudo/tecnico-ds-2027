# Aula 8 — Caderno de atividades

**Programação Back-End (BE) · SA2 — Uma oficina, muitos equipamentos**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `BE\Aula08` e salve nela os treinos de hoje. A oficina continua no repositório da **dupla**.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Retomada: o guerreiro e o mago | Individual, no papel e no Visual Studio | 16 min | E1 |
| AT02 | Dinâmica: é um ou tem? | Em grupos de quatro, com placas | 18 min | E2 |
| AT03 | Prática guiada: os personagens do jogo | Individual, no Visual Studio, junto com o docente | 38 min | E3 |
| AT04 | Prática guiada: os jogos escolares | Individual, no Visual Studio e no draw.io, junto com o docente | 25 min | E4 |
| AT05 | **Desafio da SA2:** a oficina recebe os tornos | **Em dupla**, no Visual Studio, no draw.io e no GitHub | 76 min | E5 |
| AT06 | Complementar: a estante de jogos | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com o código para completar | Em dupla, com o docente | 76 min | No lugar do enunciado da AT05, por indicação do docente |

Na última página está o **fechamento**: o semáforo da aula e da dupla (E6).

**Arquivos prontos** (entregues pelo docente):

- na pasta `Codigo_Fonte`: `AT01_GuerreiroEMago`, `AT03_OsPersonagens`, `AT04_JogosEscolares` e `AT06_EstanteDeJogos`, os pontos de partida; `Exemplo_RedeSocial`, o exemplo do Material Teórico; e `AT05_BlocosParaCopiar.txt`, os dois blocos que montam a tela da oficina;
- na pasta `Atividades/drawio`: `AT04_JogosEscolares.drawio`, `AT05_Oficina_v3.drawio` e `Pecas_Heranca.drawio`;
- as placas da AT02, em papel.

Guias das ferramentas (os mesmos de Lógica, na pasta `01_Logica_de_Programacao/Ferramentas`):

- Visual Studio: seções 9 (erros), 10 (abrir um projeto), 21 (renomear) e 23 (procurar no projeto);
- Git: seções 23 (o ciclo de todo dia) e 38 (`git pull`);
- draw.io: seções 7 (salvar), 8 (abrir) e 9 (exportar PNG). Prender o triângulo: Material Teórico, seção 11.

---

## AT01 — Retomada: o guerreiro e o mago

- **Contextualização:** o jogo tem duas classes de personagem. Uma foi copiada da outra. **Não vale nota:** serve para ver como você lê uma classe.
- **Objetivo:** achar o que está escrito duas vezes e descobrir por que isso dá problema.
- **Tempo estimado:** 16 min (papel 8, tela 4, conversa 4).
- **Recursos:** este caderno; o projeto `AT01_GuerreiroEMago`; Material Teórico, seção 1.
- **Conhecimentos envolvidos:** retomada de classe, construtor e método; preparação do 4.8.1 Herança (PC p. 50).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** Aulas 1 a 7 de Back-End.
- **Entregáveis:** as respostas abaixo.
- **Critérios de avaliação:** diagnóstica, sem nota (MSEP p. 125).
- **Evidências esperadas:** as linhas circuladas e as cinco respostas.

Leia **sem executar**:

```csharp
public class Guerreiro
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }
    public int Escudos { get; private set; }

    public Guerreiro(string nome)
    {
        Nome = nome;
        Vida = 100;
        Escudos = 3;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }

    public void UsarEscudo()
    {
        Escudos = Escudos - 1;
    }
}
```

<div style="break-before: page"></div>

```csharp
public class Mago
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }
    public int Mana { get; private set; }

    public Mago(string nome)
    {
        Nome = nome;
        Vida = 100;
        Mana = 80;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;
    }

    public void LancarMagia()
    {
        Mana = Mana - 20;
    }
}
```

1. Na classe `Mago`, **circule** o que também está escrito na `Guerreiro`.
2. O que é só do guerreiro? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E só do mago? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. A Bruna é guerreira, e o Milo é mago. Cada um recebe **130** de dano. Com quanto de vida ficam?

    Bruna: \_\_\_\_\_\_\_\_\_\_ Milo: \_\_\_\_\_\_\_\_\_\_

4. Abra o projeto e execute. Você acertou? \_\_\_\_\_\_\_\_\_\_ O que está estranho, e em qual classe? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. O jogo vai ter **dez** tipos de personagem. Se a regra do dano mudar, em quantos arquivos alguém vai mexer? \_\_\_\_\_\_\_\_\_\_

> **Não conserte o mago ainda.** Na AT03, ele se conserta de um jeito melhor.

<div style="break-before: page"></div>

## AT02 — Dinâmica: é um ou tem?

- **Contextualização:** "é um" e "tem" parecem a mesma coisa. No programa, são ligações diferentes.
- **Objetivo:** decidir com uma frase se uma classe pode herdar de outra.
- **Tempo estimado:** 18 min (grupos 2, frases 12, fechamento 4).
- **Recursos:** as três placas do grupo; Material Teórico, seção 3.
- **Conhecimentos envolvidos:** 4.8.1 Herança (PC p. 50). **Capacidades desenvolvidas:** BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** nenhum. **Entregáveis:** a tabela abaixo. **Evidências esperadas:** a tabela preenchida.
- **Critérios de avaliação:** formativa, sem nota. O grupo explica a placa com a frase "todo ___ é um ___".

**Regras**

1. O docente lê a frase com uma lacuna. O grupo tem **20 segundos** para decidir, falando.
2. No "já", **uma** pessoa levanta a placa: **É UM**, **TEM** ou **NENHUM**. NENHUM é para quando as duas estão erradas.
3. Quem for chamado diz o motivo. Cada um marca na tabela. Na próxima frase, outra pessoa levanta a placa.

| | Frase | É um | Tem | Nenhum |
|---|---|---|---|---|
| 1 | A guitarra ______ instrumento. | | | |
| 2 | A banda ______ músicos. | | | |
| 3 | A moto ______ veículo. | | | |
| 4 | A moto ______ motor. | | | |
| 5 | Todo animal ______ gato. | | | |
| 6 | A playlist ______ músicas. | | | |
| 7 | O mago ______ personagem. | | | |
| 8 | O mago ______ guerreiro. | | | |
| 9 | A ordem de serviço ______ serviços. | | | |
| 10 | O torno ______ equipamento. | | | |

**Para fechar**

- Escreva uma frase sua, do esporte ou de um jogo: "todo \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ **é um** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_".
- A frase 5 fica certa se trocar a ordem? Escreva: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
- O mago e o guerreiro são parecidos. Por que um não herda do outro? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT03 — Prática guiada: os personagens do jogo

- **Contextualização:** o guerreiro e o mago têm código repetido, e o mago está com o dano errado. Um tipo novo, o arqueiro, chega hoje.
- **Objetivo:** levar o que é comum para uma classe base e escrever classes derivadas.
- **Tempo estimado:** 38 min.
- **Recursos:** o projeto `AT03_OsPersonagens`; Material Teórico, seções 2 a 9.
- **Conhecimentos envolvidos:** 4.8.1 Herança (PC p. 50); 4.3.1 Classe abstrata (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT01.
- **Entregáveis:** o projeto em `BE\Aula08`, com os três personagens na tela.
- **Critérios de avaliação:** formativa, sem nota. O programa se comporta como esperado em cada passo.
- **Evidências esperadas:** a tela do passo 7.

Copie o projeto para `BE\Aula08`, abra e execute. As classes são as da AT01, e a tela também.

#### A classe base (8 min)

**Passo 1.** Na pasta `Personagens`, crie a classe `Personagem`. **Recorte** da `Guerreiro` (Ctrl + X) os dados `Nome` e `Vida` e o método `ReceberDano`, e cole na classe nova. Escreva o construtor. Ela fica assim:

```csharp
public class Personagem
{
    public string Nome { get; private set; }
    public int Vida { get; private set; }

    public Personagem(string nome)
    {
        Nome = nome;
        Vida = 100;
    }

    public void ReceberDano(int pontos)
    {
        Vida = Vida - pontos;

        if (Vida < 0)
        {
            Vida = 0;
        }
    }
}
```

#### As duas peças da classe derivada (12 min)

**Passo 2 — A primeira peça.** Diga que o guerreiro é um personagem. No construtor dele, apague as linhas do nome e da vida:

```csharp
public class Guerreiro : Personagem
```

Execute. O programa não compila. O que a mensagem pede? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Passo 3 — A segunda peça.** Passe o nome para a base:

```csharp
public Guerreiro(string nome) : base(nome)
{
    Escudos = 3;
}
```

Execute. A linha da Bruna é a mesma de antes: `Bruna: 0 de vida, 2 escudo(s)`.

**Passo 4 — O mago, com você.** Faça as mesmas duas peças. Agora, **apague** do `Mago` o que já está na base. **Antes de executar:** com quanto de vida o Milo vai aparecer? \_\_\_\_\_\_\_\_\_\_ Execute. Você consertou alguma conta no `Mago`? \_\_\_\_\_\_\_\_\_\_

#### Um tipo novo (8 min)

**Passo 5 — O arqueiro, sozinho.** Escreva a classe `Arqueiro`, que é um personagem. Só dela: o dado `Flechas`, que começa em **10**, e o método `Atirar()`, que gasta uma flecha. No programa:

- depois do Milo, crie a Nina: `Arqueiro nina = new Arqueiro("Nina");`
- depois do dano do Milo, a Nina atira uma vez e recebe **45** de dano;
- no fim, mostre a linha dela.

```text
Bruna: 0 de vida, 2 escudo(s)
Milo: 0 de vida, 60 de mana
Nina: 55 de vida, 9 flecha(s)
```

Quantas vezes você escreveu a regra do dano para a Nina? \_\_\_\_\_\_\_\_\_\_

#### Ninguém é só "personagem" (5 min)

**Passo 6.** No fim do programa, escreva `Personagem alguem = new Personagem("Alguém");` e execute. Funciona. Mas, no jogo, alguém escolhe ser "personagem"? \_\_\_\_\_\_\_\_\_\_ Feche essa porta:

```csharp
public abstract class Personagem
```

Execute. Copie o código do erro: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apague a linha do `alguem` e execute de novo.

#### Uma lista que cabe todos (5 min)

**Passo 7.** No fim do programa:

```csharp
List<Personagem> grupo = new List<Personagem>();
grupo.Add(bruna);
grupo.Add(milo);
grupo.Add(nina);

Console.WriteLine("O GRUPO");

foreach (Personagem personagem in grupo)
{
    Console.WriteLine($"- {personagem.Nome}: {personagem.Vida} de vida");
}
```

```text
O GRUPO
- Bruna: 0 de vida
- Milo: 0 de vida
- Nina: 55 de vida
```

**Passo 8.** Dentro do `foreach`, digite `personagem.` e olhe a lista que o Visual Studio abre. O `Mana` aparece? \_\_\_\_\_\_\_\_\_\_ Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Apague o que digitou.

<div style="break-before: page"></div>

## AT04 — Prática guiada: os jogos escolares

- **Contextualização:** a escola vai levar uma delegação para os jogos. Tem quem corre e tem quem nada. O diagrama está quase pronto, e o programa também.
- **Objetivo:** escrever duas classes derivadas a partir do diagrama e prender o triângulo da herança.
- **Tempo estimado:** 25 min (Parte A 14, Parte B 11).
- **Recursos:** o projeto `AT04_JogosEscolares`; o arquivo `AT04_JogosEscolares.drawio`; Material Teórico, seções 4, 10 e 11.
- **Conhecimentos envolvidos:** 4.8.1 Herança e 5.1 Diagrama de classes (PC p. 50); 4.3.1 Classe abstrata (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48).
- **Requisitos:** AT03.
- **Entregáveis:** o projeto com a tela da Parte A e o diagrama com as três ligações.
- **Critérios de avaliação:** formativa, sem nota. O triângulo do diagrama combina com os dois-pontos do código.
- **Evidências esperadas:** a tela e o arquivo do draw.io salvo em `BE\Aula08`.

<img src="img/at04_inicio.png" alt="O arquivo de início: as caixas Delegacao, Atleta, com abstract entre chaves, Corredor e Nadador, sem ligação. Embaixo, soltos, dois triângulos e uma ligação de losango vazio" width="560">

#### Parte A — Do diagrama para o código (14 min)

Copie o projeto para `BE\Aula08` e abra. Ele **não compila, de propósito**: faltam as classes `Corredor` e `Nadador`. As outras estão prontas.

1. Olhe as caixas. O que o corredor tem que o nadador não tem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Escreva a `Corredor`: as duas peças da AT03 e o dado que é só dela. O construtor recebe **dois** valores e passa **um** para a base. Qual? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Escreva a `Nadador` do mesmo jeito. Execute, sem mudar o `Program.cs`:

```text
Bia corre 100 m
Téo nada costas
Escola Aurora
- Bia: 2 medalha(s)
- Téo: 1 medalha(s)
Medalhas: 3
```

4. Onde está escrito o método `GanharMedalha`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Quem usa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — O triângulo (11 min)

Abra `AT04_JogosEscolares.drawio` no draw.io.

1. **Junto com o docente:** prenda um triângulo. Primeiro a ponta **do triângulo**, no nome `Atleta`. Depois a outra ponta, no nome `Corredor`.
2. **Com você:** prenda o segundo, do `Nadador` para o `Atleta`.
3. Sobrou o losango vazio, da Aula 7. De \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
4. Leia em voz alta, com o colega: "o corredor **é um** atleta". Agora leia a do losango: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
5. Por que o triângulo não tem número nas pontas? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Salve em `BE\Aula08`.

<div style="break-before: page"></div>

## AT05 — Desafio da SA2: a oficina recebe os tornos

- **Contextualização:** os dois tornos que a Horizonte comprou chegaram. A classe `Maquina` só sabe falar de temperatura, e torno se confere pela **rotação**. Copiar a classe inteira é repetir o erro do mago.
- **Objetivo:** separar o que é comum numa classe abstrata `Equipamento`, fazer `Prensa` e `Torno` herdarem dela e atualizar o diagrama, em dupla.
- **Tempo estimado:** 76 min (preparação 6, Parte A 22, Parte B 10, Parte C 22, Parte D 16).
- **Recursos:** o repositório da dupla; Visual Studio; draw.io; Terminal; `AT05_BlocosParaCopiar.txt`; `AT05_Oficina_v3.drawio`; as suas AT03 e AT04, abertas ao lado; Material Teórico, seções 4 a 15.
- **Conhecimentos envolvidos:** 4.8.1 Herança e 5.1 Diagrama de classes (PC p. 50); 4.3.1 Classe abstrata (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos; BE-CT02 — Elaborar diagramas de classe (PC p. 48); BE-CS03 — Demonstrar inteligência emocional (PC p. 49).
- **Requisitos:** AT03 e AT04; a oficina da Aula 7.
- **Entregáveis:** o repositório da dupla com três commits novos e o diagrama versão 3.
- **Critérios de avaliação:** formativa, sem nota. Lista V1 a V8, no fim da atividade.
- **Evidências esperadas:** a tela com prensas e tornos; os testes T1 a T4; os commits das duas pessoas.

> **Hoje os papéis invertem.** A **Pessoa 2** digita primeiro, as Partes A e B. A **Pessoa 1** digita as Partes C e D. Quem não digita lê, confere e pergunta. Executem a cada passo e só avancem quando funcionar.

#### Preparação (6 min)

1. **As duas pessoas**, cada uma no seu computador: `git pull`. Abram o projeto e executem. É a tela do fim da Aula 7? \_\_\_\_\_\_\_\_\_\_
2. Leiam o que cada um escreveu ontem no fechamento, em "na próxima aula, eu vou mudar". Hoje, eu vou cuidar de: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte A — A máquina vira prensa (22 min · digita a Pessoa 2)

1. **No papel, antes do código.** Isto é o que a `Maquina` tem hoje. Marquem: todo equipamento tem, até um torno? Ou é coisa de prensa?

| Dado ou método | Todo equipamento | Só a prensa |
|---|---|---|
| `Nome` | | |
| `Ano` | | |
| `Status` | | |
| `TemperaturaMaxima` e `LimiteDeTemperatura` | | |
| `UltimaLeitura` e `RegistrarLeitura` | | |
| `CalcularSituacao` (compara a temperatura com o limite) | | |
| `EnviarParaManutencao` e `VoltarAOperar` | | |
| `DescreverStatus` | | |

2. **Renomeiem.** Em `Maquinas/Maquina.cs`, cliquem no nome da classe e teclem **Ctrl + R, Ctrl + R**. Digitem `Prensa` e teclem **Enter**. O nome muda em todos os arquivos. Executem: a tela é a mesma? \_\_\_\_\_\_\_\_\_\_ O arquivo também virou `Prensa.cs`? \_\_\_\_\_\_\_\_\_\_
3. **Criem a base.** Na pasta `Maquinas`, criem a classe `Equipamento`. **Recortem** da `Prensa` tudo o que vocês marcaram em "todo equipamento" e colem na classe nova. Escrevam o construtor, que recebe **nome** e **ano**. O equipamento nasce **Operando**.
4. **Liguem.** Na `Prensa`, ponham as duas peças. O construtor continua recebendo três valores: ele passa dois para a base e cuida do limite. Se ficou alguma linha do nome, do ano ou do status no construtor da prensa, apaguem.
5. Executem. **A tela precisa ser igual à do começo.** Apareceu um aviso amarelo `CS0108`? Sobrou uma cópia: leiam o nome que ele diz.
6. Ninguém compra "um equipamento": compra prensa ou torno. Que palavra entra na classe `Equipamento`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Executem.

#### Parte B — A ordem aceita qualquer equipamento (10 min · digita a Pessoa 2)

1. Em `OrdemDeServico`, o tipo `Prensa` aparece em **dois** lugares: no dado e nos parênteses do construtor. Troquem os dois por `Equipamento`.
2. O dado ainda se chama `Maquina`. Cliquem nesse nome e renomeiem para `Equipamento` (**Ctrl + R, Ctrl + R**). Façam o mesmo com o `maquina` dos parênteses: ele vira `equipamento`.
3. No título da tabela das ordens, no programa, troquem `Máquina     ` por `Equipamento `, com um espaço no fim. Executem: só o título mudou.
4. **Pessoa 2** grava e envia. Depois, avisa: "enviei".

```powershell
git add .
git commit -m "Prensa herda de Equipamento, e a ordem aceita qualquer equipamento"
git push
```

<div style="break-before: page"></div>

#### Parte C — Os tornos (22 min · digita a Pessoa 1)

1. **Pessoa 1**, no seu computador: `git pull`. Executem.
2. Na pasta `Maquinas`, criem a classe `Torno`, que é um equipamento. Abram a `Prensa` ao lado: o desenho é o mesmo.

| Dado ou método | O que é | O que recusa |
|---|---|---|
| `RotacaoMaxima` | constante, **3000**: o que o contador consegue medir, em rpm (voltas por minuto) | |
| `LimiteDeRotacao` e `UltimaRotacao` | números inteiros, em rpm | |
| Construtor | recebe nome, limite e ano; passa **dois** para a base | Limite fora de 1 a 3000: `ArgumentException` |
| `RegistrarRotacao(int rotacao)` | guarda a última rotação | Fora de 0 a 3000: `ArgumentException` |
| `CalcularSituacao()` | "ACIMA DO LIMITE" ou "Dentro do limite" | |

3. No programa, a lista `maquinas` só tem prensas. Renomeiem para `prensas` (**Ctrl + R, Ctrl + R**).
4. Depois do último `prensas.Add`, criem os dois tornos, registrem a rotação e ponham os dois numa lista `tornos`:

| Torno | Limite | Ano | Rotação de hoje |
|---|---|---|---|
| TORNO-01 | 2000 rpm | 2025 | 1800 rpm |
| TORNO-02 | 1500 rpm | 2026 | 1650 rpm |

5. Apaguem do `int emManutencao` até a linha que mostra `Em manutenção`. No lugar, colem o **Bloco 1** e o **Bloco 2** de `AT05_BlocosParaCopiar.txt`.
6. Criem a ordem **105**, para o TORNO-02: "Trocar a ferramenta de corte", 25 min. Ponham na lista das ordens. Vocês mudaram alguma coisa na classe `OrdemDeServico`? \_\_\_\_\_\_\_\_\_\_
7. Executem. No cadastro de quem fez o cartão X, a parte de cima fica assim:

```text
CADASTRO DA OFICINA
Equipamento    Ano   Status
PRENSA-02     2015   Em manutenção
PRENSA-05     2019   Operando
PRENSA-08     2012   Em manutenção
PRENSA-11     2021   Operando
PRENSA-12     2023   Operando
TORNO-01      2025   Operando
TORNO-02      2026   Operando
Em manutenção: 2

PRENSAS
Nome          Limite    Leitura   Situação
PRENSA-02      80 °C      76 °C   Dentro do limite
PRENSA-05      95 °C      31 °C   Dentro do limite
PRENSA-08      70 °C      90 °C   ACIMA DO LIMITE
PRENSA-11      85 °C      85 °C   Dentro do limite
PRENSA-12      75 °C      75 °C   Dentro do limite

TORNOS
Nome          Limite    Rotação   Situação
TORNO-01    2000 rpm   1800 rpm   Dentro do limite
TORNO-02    1500 rpm   1650 rpm   ACIMA DO LIMITE
```

No cartão Y, mudam a ordem das prensas e quem está em manutenção.

8. Testem, uma linha por vez, **antes** da linha `List<Equipamento> equipamentos`. Escrevam o que esperam, executem e apaguem a linha:

| Teste | Linha | Esperado&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| T1 | `Equipamento generico = new Equipamento("EQUIPAMENTO-00", 2020);` | | |
| T2 | `torno01.RegistrarRotacao(5000);` | | |
| T3 | `torno01.RegistrarLeitura(70);` | | |
| T4 | `torno01.EnviarParaManutencao();` | | |

O T4 funciona. Vocês escreveram esse método na classe `Torno`? \_\_\_\_\_\_\_\_\_\_ De onde ele veio? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

9. **Pessoa 1** grava e envia, com a mensagem `Os tornos entram no cadastro`.

<div style="break-before: page"></div>

#### Parte D — O diagrama, versão 3 (16 min · digita a Pessoa 1)

1. Abram `AT05_Oficina_v3.drawio` no draw.io. A caixa `Maquina` aparece **duas** vezes: em cima, como base, e embaixo.

<img src="img/at05_inicio.png" alt="O arquivo de início da oficina: a OrdemDeServico em cima, ligada à caixa NomeDaBase, que é uma cópia da Maquina com abstract entre chaves; embaixo, a Maquina e uma caixa vazia; à direita, as outras classes da versão 2 e dois triângulos soltos" width="640">

2. **A de cima** vira `Equipamento`. Apaguem dela o que é só da prensa: cliquem na linha e teclem **Delete**. Acertem o nome e o construtor.
3. **A de baixo** vira `Prensa`. Apaguem dela o que subiu para a base. O construtor fica.
4. Preencham a caixa vazia: é a `Torno`.
5. Na `OrdemDeServico`, acertem as **duas** linhas que falam de `Maquina`.
6. Prendam os dois triângulos. A ponta do triângulo encosta em \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
7. Salvem em `Diagramas`, no projeto, com o nome `Diagrama_de_Classes.drawio`, por cima do antigo. Exportem o PNG com o mesmo nome.
8. **Pessoa 1** grava e envia, com a mensagem `Diagrama de classes, versão 3`. **Pessoa 2**, no seu computador: `git pull`.

> Não deu tempo de terminar o diagrama? Combinem quem termina e tragam pronto na Aula 9.

#### Confiram antes de chamar o docente

| | A gente conferiu | Sim |
|---|---|---|
| V1 | `Prensa` e `Torno` têm `: Equipamento`, e a classe `Maquina` não existe mais | |
| V2 | T1: o `new Equipamento` não compila | |
| V3 | `Nome`, `Ano` e `Status` não estão escritos como dados nem na `Prensa` nem na `Torno`, e não há aviso `CS0108` | |
| V4 | A tela mostra sete equipamentos, cinco prensas e dois tornos | |
| V5 | T2: a rotação 5000 é recusada | |
| V6 | A ordem 105 é do TORNO-02, e a classe `OrdemDeServico` não fala nem em `Prensa` nem em `Torno` | |
| V7 | No diagrama, os dois triângulos encostam na `Equipamento`, que tem `{abstract}` | |
| V8 | O `git log --oneline` mostra os três commits de hoje, e as **duas** pessoas digitaram | |

**Terminou?** Saiam da conta do GitHub (Guia do Git, seção 27). Depois, a AT06.

<div style="break-before: page"></div>

## AT06 — Complementar: a estante de jogos

- **Contextualização:** você tem jogos no computador e jogos em caixinha. O programa funciona, mas as duas classes foram feitas com copiar e colar.
- **Objetivo:** encontrar sozinho o que é comum e separar numa classe abstrata, sem mudar o que aparece na tela.
- **Tempo estimado:** 15 min.
- **Recursos:** o projeto `AT06_EstanteDeJogos`; Material Teórico, seções 2 a 9 e 14.
- **Conhecimentos envolvidos:** 4.8.1 Herança (PC p. 50); 4.3.1 Classe abstrata (PC p. 49).
- **Capacidades desenvolvidas:** BE-CT01 — Utilizar o paradigma da programação orientada a objetos (PC p. 48).
- **Requisitos:** AT05.
- **Entregáveis:** o projeto com três classes e a mesma tela.
- **Critérios de avaliação:** formativa, sem nota. A tela não muda, e nenhum dado comum está escrito duas vezes.
- **Evidências esperadas:** a tela do programa e a classe base.

1. Abra o projeto e execute. Guarde a tela: ela não pode mudar.

```text
Corrida na Chuva: 5 h, ocupa 40 GB
Castelo de Papel: 4 h, está com Rafa
```

2. O que é comum às duas classes? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Que nome você dá para a classe base? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Teste a frase: "todo jogo digital é um \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_". Ela é `abstract`? \_\_\_\_\_\_\_\_\_\_
4. Escreva a base e acerte as duas derivadas, sem mexer no `Program.cs`. Execute a cada passo.
5. No fim do programa, ponha os dois jogos numa lista só e mostre o total de horas: `Horas na estante: 9`.
6. **Quer mais um?** Um jogo por assinatura vence num dia do mês. Escreva a classe dele. Quantas linhas do que já existia você mudou? \_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## AT07 — Apoio: roteiro da AT05 com o código para completar

- **Contextualização:** se a dupla travou na AT05, siga este roteiro com o docente. As telas são as da AT05.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 76 min, no lugar do enunciado da AT05. A preparação, as tabelas, as telas e a lista de conferência são as mesmas.
- **Recursos:** a AT05, para as tabelas e as telas; as suas AT03 e AT04, abertas ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V8).
- **Evidências esperadas:** as mesmas da AT05.

#### Passo 1 — Renomear (Parte A, item 2)

Cliquem no nome `Maquina`, na linha `public class Maquina`. **Ctrl + R, Ctrl + R**, digitem `Prensa`, **Enter**. Executem.

#### Passo 2 — A classe base (Parte A, itens 3 e 6)

Recortem da `Prensa` os três dados e os três métodos que faltam aqui:

```csharp
public ____________ class Equipamento
{
    // cole aqui os dados: Nome, Status e Ano

    public Equipamento(string nome, int ano)
    {
        Nome = ____________;
        Ano = ____________;
        Status = StatusDaMaquina.____________;
    }

    // cole aqui os métodos: EnviarParaManutencao, VoltarAOperar e DescreverStatus
}
```

#### Passo 3 — A prensa herda (Parte A, itens 4 e 5)

```csharp
public class Prensa : ____________
{
    const int TemperaturaMaxima = 150;   // em °C: o que o sensor consegue medir

    public int LimiteDeTemperatura { get; private set; }   // em °C
    public int UltimaLeitura { get; private set; }         // em °C

    public Prensa(string nome, int limite, int ano) : base(________, ________)
    {
        // o if que recusa o limite continua aqui, como estava

        LimiteDeTemperatura = ____________;
    }

    // RegistrarLeitura e CalcularSituacao continuam aqui, como estavam
}
```

Executem. A tela é a mesma do começo.

#### Passo 4 — A ordem (Parte B)

```csharp
public ____________ Equipamento { get; private set; }

public OrdemDeServico(int numero, ____________ equipamento)
```

Na linha de dentro do construtor: `Equipamento = equipamento;`. No programa, `ordem.Equipamento.Nome`. Gravem e enviem.

#### Passo 5 — O torno (Parte C, item 2)

```csharp
public class Torno : ____________
{
    const int RotacaoMaxima = ____________;   // em rpm

    public int LimiteDeRotacao { get; private set; }
    public int UltimaRotacao { get; private set; }

    public Torno(string nome, int limite, int ano) : ____________(nome, ano)
    {
        if (limite < 1 || limite > ____________)
        {
            throw new ArgumentException($"Limite inválido no {nome}: {limite} rpm. Use de 1 a {RotacaoMaxima}.");
        }

        LimiteDeRotacao = limite;
    }

    public void RegistrarRotacao(int rotacao)
    {
        if (rotacao < 0 || rotacao > RotacaoMaxima)
        {
            throw new ArgumentException($"Rotação inválida no {Nome}: {rotacao} rpm. Use de 0 a {RotacaoMaxima}.");
        }

        ____________ = rotacao;
    }

    public string CalcularSituacao()
    {
        if (UltimaRotacao > ____________)
        {
            return "ACIMA DO LIMITE";
        }
        else
        {
            return "Dentro do limite";
        }
    }
}
```

#### Passo 6 — No programa (Parte C, itens 3 a 6)

```csharp
Torno torno01 = new Torno("TORNO-01", ________, 2025);
Torno torno02 = new Torno("TORNO-02", ________, 2026);
torno01.RegistrarRotacao(________);
torno02.RegistrarRotacao(________);

List<Torno> tornos = new List<Torno>();
tornos.Add(torno01);
tornos.Add(____________);
```

Colem os dois blocos. Depois da ordem 104:

```csharp
OrdemDeServico ordem105 = new OrdemDeServico(105, ____________);
ordem105.AdicionarServico("Trocar a ferramenta de corte", 25);
```

E, na lista das ordens: `ordens.Add(ordem105);`.

#### Passo 7 — O diagrama (Parte D)

| Caixa | Dados que ficam | Métodos que ficam |
|---|---|---|
| `Equipamento` | `Nome`, `Status` e `______` | o construtor, com nome e ano, e **três** métodos |
| `Prensa` | `TemperaturaMaxima`, `LimiteDeTemperatura` e `____________` | o construtor, com três valores, e **dois** métodos |
| `Torno` | `RotacaoMaxima`, `____________` e `UltimaRotacao` | o construtor, com três valores, e **dois** métodos |

<div style="break-before: page"></div>

## Fechamento — O semáforo da aula e da dupla

Nome: ______________________________    Trabalhei com: ______________________________

**Individual.** Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei testar com a frase "todo ___ é um ___" se uma classe pode herdar de outra. | | | |
| 2. Sei escrever uma classe derivada, com as duas peças: os dois-pontos e o `base(...)`. | | | |
| 3. Sei explicar para que serve o `abstract`. | | | |

Agora, a dupla. São as mesmas frases de ontem. Marque **sempre**, **às vezes** ou **ainda não**:

| Frase | Sempre | Às vezes | Ainda não |
|---|---|---|---|
| 4. Digitei a minha parte e expliquei o que fazia. | | | |
| 5. Li e perguntei enquanto a outra pessoa digitava, sem tomar o teclado. | | | |
| 6. Quando a gente discordou, os dois falaram antes de decidir. | | | |

- O que eu disse que ia mudar hoje, eu: mudei ( ) &nbsp;&nbsp; mudei em parte ( ) &nbsp;&nbsp; ainda não mudei ( )

- O que me ajudou, ou o que atrapalhou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
