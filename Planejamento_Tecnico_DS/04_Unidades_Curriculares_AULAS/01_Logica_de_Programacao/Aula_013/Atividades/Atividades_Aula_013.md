# Aula 13 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula13` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A mochila do jogo: linhas e campos | Individual, no caderno | 12 min | E2 |
| AT02 | Jogo: bingo do CSV | Em dupla, com a cartela | 20 min | E3 |
| AT03 | Prática guiada: o placar que vem do arquivo | Individual, no Visual Studio, junto com o docente | 40 min | E4 |
| AT04 | O ponto, o arquivo que falta e o pacote | Individual, no Visual Studio e no caderno, junto com o docente | 35 min | E5 |
| AT05 | **Desafio da SA3:** o Monitor lê o arquivo do coletor | Individual, no Visual Studio e no Terminal | 60 min | E6 |
| AT06 | Complementar: o placar em JSON, com um pacote | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 60 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_LerArquivo`, `Exemplo_SepararCampos`, `Exemplo_PontoOuVirgula`, `Exemplo_ArquivoQueFalta`, `Exemplo_NomeErrado` e `Exemplo_PassosDoArquivo`: exemplos do Material Teórico;
    - `AT03_PlacarDoArquivo` e `AT04_TemposDaCorrida`: os pontos de partida;
    - `Arquivos_CSV`: `pontos_fases.csv` (AT03) e `leituras_turno.csv` do turno A e do turno B (AT05);
- pasta `Atividades/drawio`:
    - `Exemplo_LerPassos.drawio`: o fluxograma da leitura do arquivo;
- `Atividades/Cartelas_Bingo_AT02.pdf`: as cartelas do jogo, uma por dupla.

Guias das ferramentas (pasta `../../Ferramentas`):

- Visual Studio: seções 10 (abrir um projeto pronto), 16 (a posição que não existe), 18 (um arquivo dentro do projeto) e 19 (um pacote do NuGet);
- Git: seções 19 e 20 (os commits da SA3).

**Casas decimais:** no **teclado**, use **vírgula**: `72,5`. No **código** e no **arquivo do coletor**, é **ponto**: `72.5`.

---

## AT01 — A mochila do jogo

- **Contextualização:** o jogo de aventura salva a mochila do jogador num arquivo. Antes de programar a leitura, vamos fazer o trabalho do computador no papel.
- **Objetivo:** achar uma linha e um campo de um arquivo CSV e separar o que é texto do que é número.
- **Tempo estimado:** 12 min (Parte A 6, Parte B 2, Parte C 4).
- **Recursos:** este caderno; Material Teórico, seções 3 a 6.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.2 Leitura (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** ter acompanhado a explicação das linhas e dos campos.
- **Entregáveis:** as respostas e a tabela do laço.
- **Critérios de avaliação:** formativa, sem nota. A linha 0 é o cabeçalho, e o campo é texto até ser convertido.
- **Evidências esperadas:** as três partes preenchidas.

O arquivo `mochila.csv`:

```text
item;quantidade;peso
espada;1;4
escudo;2;7
flecha;30;0
pedra;5;3
```

#### Parte A — Linhas e campos (6 min)

```csharp
string[] linhas = File.ReadAllLines("mochila.csv");
string[] campos = linhas[3].Split(';');
```

1. Escreva o número de cada linha do arquivo, na frente dela, a partir do 0.
2. O que aparece na tela?

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(linhas[0]);` | |
| `Console.WriteLine(linhas[2]);` | |
| `Console.WriteLine(linhas.Length);` | |
| `Console.WriteLine(campos[0]);` | |
| `Console.WriteLine(campos[1]);` | |
| `Console.WriteLine(campos.Length);` | |

3. E `campos[3]`: existe? ( ) Sim ( ) Não

#### Parte B — Texto ou número? (2 min)

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(campos[1] + campos[1]);` | |
| `Console.WriteLine(Convert.ToInt32(campos[1]) + Convert.ToInt32(campos[1]));` | |

#### Parte C — O total da mochila (4 min)

```csharp
int total = 0;

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');
    int quantidade = Convert.ToInt32(campos[1]);
    total = total + quantidade;
}
```

| `i` | `linhas[i]` | `campos[1]` | `total` |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

Por que o laço começa na 1, e não na 0? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT02 — Jogo: bingo do CSV

- **Contextualização:** o docente chama um lugar do arquivo, do jeito que o programa escreve. Quem achar o valor marca na cartela.
- **Objetivo:** achar depressa um valor pela linha e pelo campo, sem esquecer que as duas contagens começam em 0.
- **Tempo estimado:** 20 min (3 para as regras, 2 de treino, 12 de jogo e 3 de fechamento).
- **Recursos:** a cartela (`Cartelas_Bingo_AT02.pdf`), uma por dupla; lápis; Material Teórico, seções 4 e 5.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.2 Leitura (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** AT01 corrigida.
- **Entregáveis:** a cartela com o registro das chamadas.
- **Critérios de avaliação:** formativa, sem nota. O resultado é só do jogo. A dupla registra os valores certos e percebe a chamada de um lugar que não existe.
- **Evidências esperadas:** o registro das chamadas preenchido.

#### Regras do jogo

1. A cartela tem o arquivo `jogadores.csv` e 9 valores.
2. O docente mostra a chamada: `linhas[4]`, `campos[2]`. Leiam assim: "linha 4 cortada, campo 2".
3. **Primeiro, escrevam o valor no registro.** Depois, se ele estiver na cartela, marquem.
4. **Cuidado com o cabeçalho:** ele também é uma linha.
5. **Se o lugar não existir**, escrevam `PARE` no registro. Num programa, seria a `IndexOutOfRangeException`.
6. Fecha o jogo a dupla que marcar **três valores em linha**: deitada, em pé ou na diagonal. Ela grita "CSV!", e a turma confere o registro.
7. O jogo continua até a chamada 16, para todas as duplas.

#### Treino, com o arquivo da mochila (AT01)

| Chamada | Valor, ou PARE |
|---|---|
| `linhas[2]`, `campos[0]` | |
| `linhas[4]`, `campos[1]` | |
| `linhas[1]`, `campos[3]` | |

#### Depois do jogo (3 min)

1. Uma chamada caiu no cabeçalho. Qual foi o número da linha? \_\_\_\_\_\_
2. Duas chamadas não existiam. Uma errou a \_\_\_\_\_\_\_\_\_\_\_\_\_\_, e a outra errou o \_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. Na cartela há valores como `1.65`. Eles estão com ponto ou com vírgula? \_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: o placar que vem do arquivo

- **Contextualização:** Bia e Leo jogam um jogo de 3 fases. Na Aula 12, os pontos estavam escritos no código. O jogo agora salva os pontos no arquivo `pontos_fases.csv`.
- **Objetivo:** ler um CSV, cortar as linhas em campos, converter e guardar cada valor no lugar certo da matriz.
- **Tempo estimado:** 40 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_PlacarDoArquivo`; o arquivo `Arquivos_CSV/pontos_fases.csv`; Material Teórico, seções 4 a 8 e 10; Guia do Visual Studio, seção 18.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.2 Leitura (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** projeto `AT03_PlacarDoArquivo` copiado para `LOG\Aula13`.
- **Entregáveis:** o projeto que mostra o placar do arquivo; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O placar muda quando só o arquivo muda.
- **Evidências esperadas:** o programa executando com os dois arquivos; as respostas.

**Passo 1 — Os pontos no código (4 min).** Execute. O total da Bia é \_\_\_\_\_\_, e o do Leo é \_\_\_\_\_\_. Se o Leo jogar de novo, o que você precisa abrir para mudar os pontos? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 2 — O arquivo dentro do projeto (10 min)

1. Copie o `pontos_fases.csv` para a pasta do projeto, ao lado do `Program.cs`. Ele aparece no Gerenciador de Soluções.
2. Clique uma vez nele e abra as **Propriedades** (F4). Em **Copiar para Diretório de Saída**, escolha **Copiar sempre**.
3. Abra o arquivo com dois cliques. Quantos campos há em cada linha? \_\_\_\_\_\_ Qual é o separador? \_\_\_\_\_\_
4. No programa, depois da matriz e antes do título, escreva:

```csharp
string[] linhas = File.ReadAllLines("pontos_fases.csv");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");
Console.WriteLine(linhas[0]);
```

5. Execute. O arquivo tem \_\_\_\_\_\_ linhas. Então, quantos pontos ele guarda? \_\_\_\_\_\_

#### Passo 3 — Cortar as linhas (8 min). Troque os dois `Console.WriteLine` do passo 2 por:

```csharp
for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    Console.WriteLine($"{campos[0]} fez {campos[2]} na fase {campos[1]}");
}
```

1. Execute. A primeira mensagem é: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Os pontos estão em `campos[`\_\_\_\_`]`. Eles são texto ou número? \_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 4 — Guardar na matriz (10 min)

1. Lá em cima, apague os pontos escritos no código. A matriz começa **vazia**:

```csharp
int[,] pontos = new int[jogadores, fases];   // vazia: os valores vêm do arquivo
```

2. Dentro do laço, no lugar da mensagem, converta os dois números e ache de quem é a linha:

```csharp
    int fase = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int jogador = 0; jogador < jogadores; jogador++)   // de quem é esta linha?
    {
        if (nomes[jogador] == campos[0])
        {
            pontos[jogador, fase - 1] = valor;
        }
    }
```

3. A fase 3 vai para a coluna \_\_\_\_\_\_. Por isso, `fase - 1`.
4. Execute. O placar está igual ao do passo 1? ( ) Sim ( ) Não

#### Passo 5 — Outro arquivo, e o erro de propósito (8 min)

1. No `pontos_fases.csv`, troque os pontos do Leo na fase 3, de 400 para **700**. Salve e execute. O total do Leo agora é \_\_\_\_\_\_\_\_.
2. Quantas linhas do **programa** você mudou? \_\_\_\_\_\_
3. Agora o erro: no laço, troque `int i = 1;` por `int i = 0;`. Execute com o botão verde.
4. O nome da exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. O programa tentou transformar em número a palavra \_\_\_\_\_\_\_\_\_\_\_\_.
5. De onde veio essa palavra? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
6. Pare a depuração, volte para `int i = 1;`, execute e salve.

---

## AT04 — O ponto, o arquivo que falta e o pacote

- **Contextualização:** o cronômetro da pista grava os tempos dos 100 metros rasos num arquivo. O programa mostra os tempos e a média, mas alguma coisa está errada.
- **Objetivo:** converter um número com ponto, avisar quando o arquivo falta e saber o que é uma dependência.
- **Tempo estimado:** 35 min, junto com o docente (Parte A 5, Parte B 6, Parte C 5, Parte D 9, Parte E 10).
- **Recursos:** Visual Studio; projeto `AT04_TemposDaCorrida`; Material Teórico, seções 7, 9 e 12; Guia do Visual Studio, seções 18 e 19.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.2 Leitura; 4.2 Gerenciamento de dependências (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30); LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** AT03 terminada; projeto `AT04_TemposDaCorrida` copiado para `LOG\Aula13`.
- **Entregáveis:** o projeto corrigido; as respostas; a tabela do pacote.
- **Critérios de avaliação:** formativa, sem nota. Os tempos aparecem com a vírgula no lugar certo, e o programa não para quando o arquivo falta.
- **Evidências esperadas:** o programa executando nas duas situações; a tabela do pacote.

#### Parte A — O que há de errado? (5 min)

1. Execute e abra o `tempos.csv` ao lado.

| Corredora ou corredor | No arquivo | Na tela |
|---|---|---|
| Nina | | |
| Theo | | |

2. O programa avisou que havia um problema? ( ) Sim ( ) Não
3. O que aconteceu com o ponto? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Avisar que o número tem ponto (6 min)

1. No começo do programa, depois dos comentários, escreva: `using System.Globalization;`
2. Na conversão, acrescente a segunda parte: `Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);`
3. Execute. A Nina correu em \_\_\_\_\_\_\_\_ s, e a média é \_\_\_\_\_\_\_\_ s.

#### Parte C — O arquivo que falta (5 min)

1. Troque o nome na variável: `string arquivo = "tempo.csv";`. Execute com o botão verde.
2. O nome da exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Em que **pasta** o programa procurou? Escreva os três últimos nomes: \_\_\_\_\_\_\_\_\\\_\_\_\_\_\_\_\_\\\_\_\_\_\_\_\_\_
3. Quem usa o programa entenderia essa mensagem? ( ) Sim ( ) Não. Pare a depuração, mas **deixe o nome errado**.

#### Parte D — Perguntar antes de ler (9 min)

1. Coloque o `if` antes da leitura e uma chave no fim do programa, com o `else`:

```csharp
if (File.Exists(arquivo))
{
    // aqui dentro fica tudo o que já existe: a leitura, o laço e a média
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
```

2. Arrume a margem do código: **Ctrl + K** e, em seguida, **Ctrl + D**.
3. Execute com o nome errado. O que aparece? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Volte o nome para `tempos.csv` e execute. Os tempos voltaram? Salve.

#### Parte E — O pacote (10 min, com a demonstração do docente)

O docente usa num programa uma peça feita por outra pessoa. Preencha enquanto acompanha:

| Pergunta | Resposta |
|---|---|
| Nome do pacote | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Para que serve | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Quem fez | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Versão | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Licença | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Em qual arquivo do projeto ele fica registrado? | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |

Se a mesma tarefa puder ser feita com três linhas suas, vale a pena depender de um pacote? Por quê? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT05 — Desafio da SA3: o Monitor lê o arquivo do coletor

- **Contextualização:** a supervisão quer ver a tabela de qualquer turno, sem abrir o Visual Studio para trocar números. O coletor grava o arquivo `leituras_turno.csv` com as leituras das três prensas.
- **Objetivo:** trocar a tabela escrita no código pela leitura do arquivo e avisar quando o arquivo faltar.
- **Tempo estimado:** 60 min (Parte A 10, Parte B 14, Parte C 16, Parte D 10, Parte E 10).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; os arquivos dos turnos A e B; Visual Studio; Terminal; Material Teórico, seções 7 a 11 e 14; o projeto `Exemplo_PassosDoArquivo`; Guia do Visual Studio, seção 18; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.2 Leitura (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** a Etapa 2 (AT05 da Aula 12) funcionando. Se a sua não está pronta, peça ao docente o ponto de partida.
- **Entregáveis:** o projeto com a opção 4 lendo o arquivo e 5 commits; a tabela de testes; o registro de decisões.
- **Critérios de avaliação:** formativa. Lista V1 a V6, abaixo. Prepara o critério CR03, que será conferido na Aula 14.
- **Evidências esperadas:** o programa executando os quatro testes; o `git log --oneline` e o `git status`.

#### A tela esperada (execução real)

```text
Opção: 4
Arquivo leituras_turno.csv: 12 leituras.
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5    91,0    64,5    74,0        2
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       2       0   Total: 5
```

> **Uma parte de cada vez.** Execute e teste no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — O ponto de partida e o arquivo (10 min)

1. Abra o seu Monitor e escolha 4. O total é 5?
2. Faça agora o ajuste que o docente anotou na Etapa 2, se houver.
3. No Terminal, na pasta do projeto, digite `git status`. Se aparecer `modified`, grave antes de continuar: `git add .` e `git commit -m "Ajuste da Etapa 2"`.
4. Copie o `leituras_turno.csv` da pasta `turno_A` para a pasta do projeto, ao lado do `Program.cs`.
5. Nas **Propriedades** do arquivo, escolha **Copiar sempre**.
6. Abra o arquivo. Ele tem \_\_\_\_\_\_ linhas. A temperatura está em `campos[`\_\_\_\_`]`. A prensa está em `campos[`\_\_\_\_`]`. A hora está em `campos[`\_\_\_\_`]`.

#### Parte B — Ler e mostrar (14 min)

A matriz escrita no código **continua lá**, por enquanto.

1. Depois de `int horas = 4;`, guarde o nome do arquivo:

```csharp
string arquivo = "leituras_turno.csv";   // gravado pelo coletor
```

2. No **começo** da opção 4, leia as linhas para o vetor `linhas`.
3. Mostre quantas **leituras** há, sem contar o cabeçalho: `Arquivo leituras_turno.csv: 12 leituras.`
4. Escreva o laço que começa na \_\_\_\_\_\_. Dentro dele, corte a linha em campos.
5. Ainda no laço, mostre uma mensagem provisória, para conferir: `P-03, hora 1: 61.0`.
6. Execute e escolha 4. Aparecem 12 mensagens e, embaixo, a tabela antiga?

#### Parte C — Do arquivo para a matriz (16 min)

Use o exemplo dos passos do arquivo como modelo:

| No exemplo dos passos | No Monitor de Turno |
|---|---|
| `nomes` | `prensas` |
| `int[,] passos = new int[pessoas, dias];` | `double[,] tabela = new double[`\_\_\_\_\_\_\_\_\_\_`, `\_\_\_\_\_\_\_\_\_\_`];` |
| `int dia` | `int hora` |
| `int valor`, com `Convert.ToInt32` | `double temperatura`, com \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| `pessoa` e `pessoas` | \_\_\_\_\_\_\_\_\_\_\_\_ e \_\_\_\_\_\_\_\_\_\_\_\_ |

1. No começo do programa, depois dos comentários, escreva `using System.Globalization;`.
2. Apague a matriz `tabela` escrita no código, lá em cima. Deixe `prensas`, `maquinas`, `horas` e `arquivo`.
3. No começo da opção 4, crie a `tabela` **vazia**.
4. No laço, no lugar da mensagem provisória, converta a hora e a temperatura. A temperatura tem **ponto**.
5. Escreva o laço que procura de qual prensa é a linha e guarde a temperatura no lugar certo.
6. Execute. A tabela está igual à da tela esperada? Se aparecer 610,0, volte ao item 4.

#### Parte D — Se o arquivo faltar (10 min)

1. No papel: em que lugar da opção 4 entra a pergunta, antes ou depois do `File.ReadAllLines`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Coloque **tudo** o que está dentro da opção 4 num `if (File.Exists(arquivo))`. No `else`, mostre: `Arquivo leituras_turno.csv não encontrado. Confira se o coletor gravou o arquivo.`
3. Arrume a margem do código: **Ctrl + K** e, em seguida, **Ctrl + D**.
4. Execute. A tabela continua certa?

#### Parte E — Testar e gravar (10 min)

| Teste | O que fazer | O que precisa aparecer | Aconteceu? |
|---|---|---|---|
| 1 | Turno A: escolher 4 e, em seguida, 4 de novo | A tela esperada, com o total 5, nas duas vezes | |
| 2 | Turno B: copiar o arquivo da pasta `turno_B` por cima do seu e escolher 4 | Médias 70,0, 65,0 e 69,5. Alertas 4, 2 e 0. Por hora: 1, 1, 2 e 2. Total 6 | |
| 3 | Trocar o nome na variável para `leituras_manha.csv` e escolher 4 | O aviso. O menu aparece de novo, e o programa não para | |
| 4 | Ainda sem o arquivo: 1, com 68; 72,5; 91; 64,5. Depois 2 | Média 74,0 e alertas 2. As outras opções não dependem do arquivo | |

Terminou? **Volte o nome certo na variável e copie de novo o arquivo do turno A.** Execute mais uma vez. Depois, grave a versão:

1. `git status`: aparecem o `Program.cs`, o `.csproj` e o `leituras_turno.csv`
2. `git add .`
3. `git commit -m "Leitura do arquivo do coletor"`
4. `git log --oneline` e `git status`

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma vez)

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Para pensar

A leitura de 91,0 °C da P-07 assustou a supervisão. Alguém pede: "apaga essa linha do arquivo, para o relatório ficar bonito". O que você responde? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | O `leituras_turno.csv` está no projeto, com **Copiar sempre**, e o nome dele aparece uma vez só no código, numa variável. | | |
| V2 | A opção 4 lê o arquivo e mostra a quantidade de leituras, sem contar o cabeçalho. | | |
| V3 | A tabela está certa nos dois turnos, só com a troca do arquivo. Não há temperatura escrita no código. | | |
| V4 | Sem o arquivo, o programa avisa e volta ao menu. As opções 1, 2 e 3 continuam funcionando. | | |
| V5 | Sei mostrar no código o que é `linhas` e o que é `campos`, explicar o `hora - 1` e dizer por que a temperatura precisa do `CultureInfo.InvariantCulture`. | | |
| V6 | O commit está gravado: o `git log` mostra pelo menos 5 commits, e o `git status` mostra `working tree clean`. | | |

---

## AT06 — Complementar: o placar em JSON, com um pacote

- **Contextualização:** o site do campeonato (fictício) recebe o placar num formato chamado JSON. O pacote que o docente mostrou já faz isso.
- **Objetivo:** instalar um pacote do NuGet e usar no projeto da AT03.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; internet, ou a pasta com o pacote entregue pelo docente; Guia do Visual Studio, seção 19; Material Teórico, seção 12.
- **Conhecimentos envolvidos:** 4.2 Gerenciamento de dependências (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** a AT05 terminada e conferida; a AT03 funcionando.
- **Entregáveis:** o projeto `LOG\Aula13\AT06_PlacarEmJson`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa mostra o placar e as duas linhas em JSON.
- **Evidências esperadas:** o programa executando; a linha do pacote no `.csproj`.

#### Enunciado

1. Feche o Visual Studio. Copie a pasta `AT03_PlacarDoArquivo` e mude o nome da cópia para `AT06_PlacarEmJson`. Mude também o nome do arquivo `.csproj`. **Não** faça isso na pasta da SA3.
2. Abra a cópia e instale o pacote `Newtonsoft.Json`, versão **13.0.4** (Guia do Visual Studio, seção 19).
3. No começo do programa, depois dos comentários, escreva `using Newtonsoft.Json;`.
4. No fim do programa, mostre uma linha vazia e depois:

```csharp
Console.WriteLine(JsonConvert.SerializeObject(nomes));
Console.WriteLine(JsonConvert.SerializeObject(pontos));
```

5. Execute. Com os pontos do começo, a parte nova da tela é:

```text
["Bia","Leo"]
[[300,450,200],[250,500,400]]
```

6. **Perguntas:**
    - Abra o `.csproj`. Qual linha apareceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
    - Apague o `using`. Qual é o código do erro? \_\_\_\_\_\_\_\_\_\_\_\_ Desfaça.
    - No JSON, o que os colchetes de dentro separam: as linhas ou as colunas da matriz? \_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 60 min, no lugar do enunciado da AT05 (as tabelas de teste e de conferência são as mesmas).
- **Recursos:** as telas abaixo; o projeto `Exemplo_PassosDoArquivo`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O começo.** Faça a Parte A da AT05.

#### Passo 2 — Ler e mostrar

Copie estes comentários para o começo da opção 4 e troque um de cada vez pelo código:

```csharp
// linhas = todas as linhas do arquivo
// mostrar: Arquivo ...: ... leituras.  (linhas.Length - 1)
// for: i começa na 1 e vai até a última linha
// {
//     campos = linhas[i] cortada no ;
//     mostrar: campos[0], hora campos[1]: campos[2]
// }
```

O começo da tela, no fim deste passo:

```text
Arquivo leituras_turno.csv: 12 leituras.
P-03, hora 1: 61.0
P-07, hora 1: 68.0
P-09, hora 1: 70.0
P-03, hora 2: 63.5
```

#### Passo 3 — Do arquivo para a matriz: cinco mudanças, em quatro lugares

| Mudança | Onde fica |
|---|---|
| `using System.Globalization;` | No começo do programa, depois dos comentários |
| Apagar a matriz com os números | Antes do menu. Ficam `prensas`, `maquinas`, `horas` e `arquivo` |
| A `tabela` vazia, com `new double[maquinas, horas]` | Na primeira linha da opção 4 |
| As duas conversões, no lugar da mensagem provisória | Dentro do laço, depois do `Split` |
| O laço que procura a prensa | Dentro do laço, depois das conversões |

Abra o exemplo dos passos ao lado e troque os nomes:

| No exemplo | No Monitor |
|---|---|
| `passos` | `tabela` |
| `dia` | `hora` |
| `valor` | `temperatura`, em `double` |
| `pessoa` e `pessoas` | `maquina` e `maquinas` |
| `nomes[pessoa] == campos[0]` | `prensas[maquina] == campos[0]` |

#### Passo 4 — Se o arquivo faltar

```csharp
// if: o arquivo existe?
// {
//     tudo o que já estava na opção 4
// }
// else
// {
//     mostrar o aviso
// }
```

A tela sem o arquivo:

```text
Opção: 4
Arquivo leituras_turno.csv não encontrado. Confira se o coletor gravou o arquivo.

1 - Registrar leituras
2 - Ver resumo do turno
3 - Ver leituras do turno
4 - Ver tabela das prensas
0 - Sair
```

**Passo 5 — Testar e gravar.** Faça os testes da Parte E. Depois, no Terminal, na pasta do projeto, grave o commit. A resposta de uma execução real:

```text
> git add .
> git commit -m "Leitura do arquivo do coletor"
[master 86ff1ea] Leitura do arquivo do coletor
 3 files changed, 77 insertions(+), 35 deletions(-)
 create mode 100644 SA3_MonitorDeTurno/leituras_turno.csv
> git log --oneline
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos dos commits e os números de linhas são diferentes em cada computador.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei achar uma linha e um campo de um arquivo CSV. | | | |
| 2. Sei ler um arquivo e cortar cada linha em campos. | | | |
| 3. Sei converter um número que está com ponto. | | | |
| 4. Sei perguntar se o arquivo existe antes de ler. | | | |
| 5. Meu Monitor de Turno mostra a tabela do arquivo do coletor, com o commit gravado. | | | |
