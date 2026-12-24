# Gabarito — Aula 13 (LOG-A013) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 23 e 24/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a013.py testar`).
>
> - Foram testados 56 programas (exemplos, pontos de partida, demonstrações, AT01, passos da AT03 e da AT04, partes da AT05, soluções e versões com erro). 47 compilaram com 0 erros, e 15 deles param no meio de propósito; 9 não compilam de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `86ff1ea`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (o fluxograma, com a imagem em `img`).

---

## 1. AT01 — A mochila do jogo

**Parte A.** As linhas vão de 0 (o cabeçalho) a 4 (a pedra).

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(linhas[0]);` | **item;quantidade;peso** |
| `Console.WriteLine(linhas[2]);` | **escudo;2;7** |
| `Console.WriteLine(linhas.Length);` | **5** |
| `Console.WriteLine(campos[0]);` | **flecha** |
| `Console.WriteLine(campos[1]);` | **30** |
| `Console.WriteLine(campos.Length);` | **3** |

3\. `campos[3]` **não existe**: os campos vão de 0 a 2. O programa para com a `IndexOutOfRangeException` (teste real).

O erro mais provável é responder `espada;1;4` na segunda linha: o aluno contou a partir da primeira linha de dados e esqueceu o cabeçalho.

**Parte B:**

| O programa | O que aparece |
|---|---|
| `Console.WriteLine(campos[1] + campos[1]);` | **3030**: são dois textos, um colado no outro |
| `Console.WriteLine(Convert.ToInt32(campos[1]) + Convert.ToInt32(campos[1]));` | **60**: agora é uma conta |

**Parte C:**

| `i` | `linhas[i]` | `campos[1]` | `total` |
|---|---|---|---|
| 1 | espada;1;4 | 1 | **1** |
| 2 | escudo;2;7 | 2 | **3** |
| 3 | flecha;30;0 | 30 | **33** |
| 4 | pedra;5;3 | 5 | **38** |

O laço começa na 1 porque a linha 0 é o cabeçalho. A palavra `quantidade` não vira número.

---

## 2. AT02 — Jogo: bingo do CSV

**Treino, com o arquivo da mochila:**

| Chamada | Resposta |
|---|---|
| `linhas[2]`, `campos[0]` | **escudo** |
| `linhas[4]`, `campos[1]` | **5** |
| `linhas[1]`, `campos[3]` | **PARE**: os campos vão de 0 a 2 |

#### As 16 chamadas

| Nº | Chamada | Valor | Observação | Cartela que fecha nesta chamada |
|---|---|---|---|---|
| 1 | `linhas[1]`, `campos[0]` | **Ana** | — | — |
| 2 | `linhas[4]`, `campos[2]` | **21** | — | — |
| 3 | `linhas[2]`, `campos[3]` | **1.88** | — | — |
| 4 | `linhas[7]`, `campos[1]` | **11** | — | — |
| 5 | `linhas[0]`, `campos[2]` | **gols** | A linha 0 é o **cabeçalho** | — |
| 6 | `linhas[5]`, `campos[0]` | **Elisa** | — | — |
| 7 | `linhas[3]`, `campos[1]` | **4** | — | — |
| 8 | `linhas[9]`, `campos[0]` | **PARE** | As linhas vão de 0 a 8 | — |
| 9 | `linhas[8]`, `campos[3]` | **1.74** | — | 3 |
| 10 | `linhas[6]`, `campos[2]` | **3** | — | 12 |
| 11 | `linhas[1]`, `campos[4]` | **PARE** | Os campos vão de 0 a 3 | — |
| 12 | `linhas[2]`, `campos[1]` | **1** | — | — |
| 13 | `linhas[5]`, `campos[3]` | **1.62** | — | 2 e 11 |
| 14 | `linhas[7]`, `campos[0]` | **Gabi** | — | 5 e 7 |
| 15 | `linhas[3]`, `campos[2]` | **12** | — | 6 |
| 16 | `linhas[8]`, `campos[0]` | **Hugo** | — | 4 |

- **Quem ganha depende das cartelas usadas.** A cartela 3 fecha primeiro, na chamada 9. A coluna da direita considera as 16 cartelas e quem marca tudo certo. As cartelas que não aparecem não fecham nenhuma linha.
- **Com menos de 16 duplas**, entregue as primeiras cartelas. A 3 precisa estar entre elas.
- **Se a ordem das chamadas mudar**, a coluna da direita deixa de valer. O jogo continua funcionando.
- Uma dupla pode fechar antes, por engano. Confira as três chamadas no arquivo, com a turma.

**Depois do jogo:**

1. A chamada 5 caiu no cabeçalho: linha **0**.
2. Uma errou a **linha** (chamada 8, linha 9), e a outra errou o **campo** (chamada 11, campo 4).
3. Com **ponto**. É a preparação da AT04.

---

## 3. AT03 — O placar que vem do arquivo

**Passo 1.** O total da Bia é **950**, e o do Leo, **1150**. Para mudar os pontos, é preciso abrir o **código** do programa.

**Passo 2:**

- 3\. São **3** campos. O separador é o **ponto e vírgula**.
- 5\. O arquivo tem **7** linhas. Ele guarda **6** pontos: uma linha é o cabeçalho.

**Passo 3:**

- 1\. A primeira mensagem é: **Bia fez 300 na fase 1**.
- 2\. Os pontos estão em `campos[2]`. Eles são **texto**.

**Passo 4:**

- 3\. A fase 3 vai para a coluna **2**.
- 4\. **Sim**, o placar é o mesmo do passo 1.

**Passo 5:**

- 1\. O total do Leo passa a **1450**.
- 2\. **Nenhuma** linha do programa mudou.
- 4\. **FormatException**. A palavra é **fase**: `The input string 'fase' was not in a correct format.`
- 5\. Do **cabeçalho**, a linha 0: `jogador;fase;pontos`. O campo 1 dela é a palavra `fase`.

**Solução** (`Codigo/AT03_PlacarDoArquivo_solucao`), depois da matriz vazia:

```csharp
string[] linhas = File.ReadAllLines("pontos_fases.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int fase = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int jogador = 0; jogador < jogadores; jogador++)   // de quem é esta linha?
    {
        if (nomes[jogador] == campos[0])
        {
            pontos[jogador, fase - 1] = valor;
        }
    }
}
```

A parte que mostra a tabela não muda. Saída real, com o arquivo do começo e com o arquivo trocado:

```text
        F1    F2    F3   Total
Bia    300   450   200     950
Leo    250   500   400    1150
```

```text
        F1    F2    F3   Total
Bia    300   450   200     950
Leo    250   500   700    1450
```

---

## 4. AT04 — O ponto, o arquivo que falta e o pacote

**Parte A:**

| Corredora ou corredor | No arquivo | Na tela |
|---|---|---|
| Nina | 13.4 | **134,0 s** |
| Theo | 12.9 | **129,0 s** |

- 2\. **Não.** O programa executou até o fim, sem nenhum aviso.
- 3\. O programa ignorou o ponto. No Windows em português, o ponto separa os milhares, como em 1.500.

**Parte B.** A Nina correu em **13,4 s**, e a média é **13,4 s**.

**Parte C:**

- 2\. **FileNotFoundException**. Os três últimos nomes da pasta são **bin\Debug\net10.0**.
- 3\. **Não.** A mensagem está em inglês, mostra um caminho comprido e fecha o programa.

**Parte D:**

- 3\. `Arquivo tempo.csv não encontrado. Confira o nome e a pasta.`
- 4\. **Sim**, com o nome certo.

**Solução** (`Codigo/AT04_TemposDaCorrida_solucao`):

```csharp
using System.Globalization;

string arquivo = "tempos.csv";

if (File.Exists(arquivo))
{
    string[] linhas = File.ReadAllLines(arquivo);
    double soma = 0;

    for (int i = 1; i < linhas.Length; i++)
    {
        string[] campos = linhas[i].Split(';');
        double segundos = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);

        Console.WriteLine($"{campos[0]}: {segundos:F1} s");
        soma = soma + segundos;
    }

    double media = soma / (linhas.Length - 1);   // sem contar o cabeçalho
    Console.WriteLine($"Média: {media:F1} s");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
```

![O programa dos tempos da corrida no editor do Visual Studio](img/vs_tempos_codigo.png)

**Parte E:**

| Pergunta | Resposta |
|---|---|
| Nome do pacote | `Newtonsoft.Json` |
| Para que serve | Transforma dados do programa em texto JSON, e o contrário |
| Quem fez | James Newton-King |
| Versão | 13.0.4 |
| Licença | MIT |
| Em qual arquivo do projeto ele fica registrado? | No `.csproj`, na linha `PackageReference` |

**Vale a pena depender de um pacote?** Resposta esperada: **não**, quando são três linhas. Cada dependência precisa ser baixada, atualizada e conferida. Vale a pena quando a peça é grande, bem testada e difícil de fazer. Aceite outras respostas que comparem o ganho com o cuidado que o pacote pede.

---

## 5. AT05 — O Monitor lê o arquivo do coletor

**Parte A.** O arquivo tem **13** linhas. A temperatura está em `campos[2]`, a prensa em `campos[0]` e a hora em `campos[1]`.

**Parte B.** O laço começa na **1**. O começo da tela, no fim da parte (teste real):

```text
Opção: 4
Arquivo leituras_turno.csv: 12 leituras.
P-03, hora 1: 61.0
P-07, hora 1: 68.0
P-09, hora 1: 70.0
P-03, hora 2: 63.5
```

São 12 mensagens, com a tabela antiga embaixo.

**Parte C:**

| No exemplo dos passos | No Monitor de Turno |
|---|---|
| `int[,] passos = new int[pessoas, dias];` | `double[,] tabela = new double[`**`maquinas`**`, `**`horas`**`];` |
| `int valor`, com `Convert.ToInt32` | `double temperatura`, com **`Convert.ToDouble`** e **`CultureInfo.InvariantCulture`** |
| `pessoa` e `pessoas` | **`maquina`** e **`maquinas`** |

**Parte D.** A pergunta entra **antes** do `File.ReadAllLines`.

**Solução** (`Codigo/SA3_MonitorDeTurno_aula13`). O começo do programa:

```csharp
// Etapa 3, em andamento: a tabela das prensas vem do arquivo do coletor.

using System.Globalization;
```

Antes do menu, a matriz com os números sai, e entra o nome do arquivo:

```csharp
string[] prensas = { "P-03", "P-07", "P-09" };
int maquinas = 3;
int horas = 4;
string arquivo = "leituras_turno.csv";   // gravado pelo coletor
```

A opção 4 inteira:

```csharp
    else if (opcao == 4)
    {
        if (File.Exists(arquivo))
        {
            double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo
            string[] linhas = File.ReadAllLines(arquivo);
            Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

            for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
            {
                string[] campos = linhas[i].Split(';');
                int hora = Convert.ToInt32(campos[1]);
                double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);   // com ponto

                for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                {
                    if (prensas[maquina] == campos[0])
                    {
                        tabela[maquina, hora - 1] = temperatura;
                    }
                }
            }

            Console.WriteLine("TABELA DO TURNO - temperatura em °C");
            Console.WriteLine("         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas");

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                double soma = 0;   // acumulador: começa de novo a cada prensa
                int alertas = 0;   // contador: começa de novo a cada prensa

                Console.Write($"{prensas[maquina]}   ");

                for (int hora = 0; hora < horas; hora++)
                {
                    Console.Write($"{tabela[maquina, hora],8:F1}");
                    soma = soma + tabela[maquina, hora];

                    if (tabela[maquina, hora] >= 70)
                    {
                        alertas = alertas + 1;
                    }
                }

                double media = soma / horas;
                Console.WriteLine($"{media,8:F1}{alertas,9}");
            }

            int totalDeAlertas = 0;

            Console.Write("Alertas");

            for (int hora = 0; hora < horas; hora++)
            {
                int alertasDaHora = 0;   // contador: começa de novo a cada hora

                for (int maquina = 0; maquina < maquinas; maquina++)
                {
                    if (tabela[maquina, hora] >= 70)
                    {
                        alertasDaHora = alertasDaHora + 1;
                    }
                }

                Console.Write($"{alertasDaHora,8}");
                totalDeAlertas = totalDeAlertas + alertasDaHora;
            }

            Console.WriteLine($"   Total: {totalDeAlertas}");
        }
        else
        {
            Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
        }
    }
```

O resto do programa é o da Aula 12, sem mudança.

#### Fluxograma da opção 4, para mostrar no projetor se for útil

![Fluxograma da opção 4: se o arquivo existe, ler as linhas, cortar, converter, achar a prensa e guardar; se não, avisar](img/at05_ler_coletor.png)

**Parte E — os quatro testes** (resultados reais):

| Teste | O que aparece |
|---|---|
| 1 | `12 leituras` · Médias 63,6, 74,0 e 72,0 · Alertas 0, 2 e 3 · Por hora 1, 2, 2 e 0 · Total 5. Na segunda vez, igual |
| 2 | `12 leituras` · Médias 70,0, 65,0 e 69,5 · Alertas 4, 2 e 0 · Por hora 1, 1, 2 e 2 · Total 6 |
| 3 | `Arquivo leituras_manha.csv não encontrado. Confira se o coletor gravou o arquivo.` e, embaixo, o menu |
| 4 | Leituras 4 · Média 74,0 · Máxima 91,0, na leitura 3 · Mínima 64,5 · Alertas 2 |

- O **teste 1** repetido mostra se a tabela é criada de novo a cada vez.
- O **teste 2** é a mesma tabela do turno B da Aula 12. Lá, o aluno trocou 12 números no código. Aqui, trocou um arquivo.
- O **teste 3** dá o mesmo resultado com o nome trocado e com o arquivo fora da pasta: o programa não acha e avisa. Os dois foram executados.

**O commit.** Roteiro executado de verdade:

- o `git status` mostra `modified` no `Program.cs` e no `.csproj`, e o `leituras_turno.csv` em `Untracked files`. O `.csproj` mudou por causa do **Copiar sempre**;
- o commit responde `3 files changed, 77 insertions(+), 35 deletions(-)`. Os números mudam com o código do aluno;
- o `git log --oneline` mostra 5 commits, ou mais para quem gravou ajustes separados, e o `git status`, `working tree clean`.

**Para pensar.** Resposta esperada: **não se apaga**. O arquivo é o registro do turno. Se a leitura parece errada, o certo é avisar e pedir a verificação do sensor e da prensa. Apagar um alerta verdadeiro pode colocar pessoas em risco. Aceite respostas que proponham guardar o original e anotar a dúvida ao lado.

---

## 6. AT06 — O placar em JSON, com um pacote

Solução: `Codigo/AT06_PlacarEmJson_solucao`. Mudam só quatro linhas em relação à AT03: o `using` no começo e, no fim, a linha vazia e os dois `Console.WriteLine`.

```text
        F1    F2    F3   Total
Bia    300   450   200     950
Leo    250   500   400    1150

["Bia","Leo"]
[[300,450,200],[250,500,400]]
```

**6. Perguntas:**

- A linha nova do `.csproj` é `<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />`.
- Sem o `using`, o erro é **`CS0103`**: o nome `JsonConvert` não existe no contexto atual.
- Os colchetes de dentro separam as **linhas** da matriz: uma lista de pontos por jogador.

---

## 7. Verificação do Material Teórico (seção 17)

1. `linhas.Length` vale **3**. Há **2** frutas.
2. `campos[0]` é **uva**, e `campos[2]` é **9.90**.
3. Aparecem **31** (texto colado) e **4** (conta).
4. Vale **990**. Falta o `CultureInfo.InvariantCulture`, na conversão. Com ele, vale 9,9.
5. O programa para com a `IndexOutOfRangeException`: os campos vão de 0 a 2.
6. Porque a linha 0 é o cabeçalho.
7. `False`.
8. Se a propriedade **Copiar para Diretório de Saída** está em **Copiar sempre**. Depois, se o nome no código é igual ao do arquivo.
9. O **nome** e a **versão**.
10. Não. O arquivo é o registro do que o coletor gravou. O certo é avisar e investigar. Para testar, usa-se uma cópia.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

**O que não compila:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Faltou o `using System.Globalization;` | `CS0103: O nome "CultureInfo" não existe no contexto atual` | "Quem avisou o programa sobre as regras de cada país?" |
| O `using` depois de um comando | `CS1529: Uma cláusula using deve preceder todos os outros elementos` | "Em que lugar do programa ele precisa ficar?" |
| `double temperatura = campos[2];` | `CS0029: Não é possível converter implicitamente tipo "string" em "double"` | "O campo é texto ou número?" |
| `File.ReadAllText`, no lugar de `ReadAllLines` | `CS0029`, de `string` em `string[]` | "Você quer o arquivo inteiro num texto só ou as linhas separadas?" |
| `File.Exist`, sem o **s** | `CS0117: "File" não contém uma definição para "Exist"` | "Compare o nome com o do material, letra por letra." |
| `new double[...]` dentro do laço que lê | `CS0103: O nome "tabela" não existe no contexto atual`, na parte que mostra | "Entre quais chaves a tabela existe?" |
| O caminho com uma barra só, como `"C:\LOG\pontos.csv"` | `CS1009: Sequência de escape não reconhecida` | "Por que o caminho completo? O arquivo não está no projeto?" |
| `using Newtonsoft.Json;` sem instalar o pacote | `CS0246: O nome do tipo ou do namespace "Newtonsoft" não pode ser encontrado` | "O `.csproj` tem a linha do pacote?" |

**O que para no meio:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| O laço começa na 0 | `FormatException`, com `'fase'` na AT03 e `'hora'` no Monitor | "De qual linha do arquivo veio essa palavra?" |
| O nome do arquivo errado | `FileNotFoundException`, com o nome procurado | "Compare o nome da mensagem com o do Gerenciador de Soluções." |
| O arquivo no projeto, sem o **Copiar sempre** | A mesma `FileNotFoundException`, com o nome **certo** | "O nome está certo. Então, em que pasta ele procurou?" |
| `Split(',')` | `IndexOutOfRangeException`, na linha do `campos[1]` | "Em quantos pedaços a linha foi cortada?" |
| `i <= linhas.Length` | `IndexOutOfRangeException`, na linha do `Split`, depois da última leitura | "Qual é o número da última linha?" |
| Uma linha em branco no fim do arquivo | `IndexOutOfRangeException`, na linha do `campos[1]` | "O que há depois da última leitura do arquivo?" |
| `tabela[maquina, hora]`, sem o `- 1` | `IndexOutOfRangeException`, quando chega a hora 4 | "A tabela tem a coluna 4?" |
| Converteu `campos[2]` para a hora | `FormatException`, com `'61.0'` | "Que campo é a hora? Conte a partir do 0." |
| `File.Exists` depois do `ReadAllLines` | A exceção continua | "A pergunta foi feita antes ou depois de abrir a porta?" |
| O CSV da pasta `bin` aberto no Excel | `IOException`: `...because it is being used by another process` | "Que outro programa está com o arquivo aberto?" |

**O que não para, mas mostra errado:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Faltou o `CultureInfo.InvariantCulture` | 610,0 no lugar de 61,0; 12 alertas | "Qual é a primeira temperatura no arquivo? E na tela?" |
| Trocou o ponto por vírgula no arquivo, com o `InvariantCulture` no código | O mesmo 610,0: agora é a vírgula que é ignorada | "O coletor vai gravar com vírgula amanhã?" |
| `"P09"` no arquivo e `"P-09"` no código | A linha da P-09 com 0,0 em tudo; total 2 | "Os dois nomes são iguais, letra por letra?" |
| Apagou o cabeçalho do arquivo | 11 leituras; P-03 com 0,0 na hora 1 e média 48,4 | "O que o seu programa faz com a linha 0?" |
| Guardou pela ordem, com um contador | Certo com o arquivo em ordem. Com duas linhas trocadas, os totais viram 900 e 1200 | "E se o coletor gravar o Leo antes da Bia?" |

**A linha inválida.** Com a palavra `ERRO` no lugar de uma temperatura, a solução de hoje para com a `FormatException` (teste real). É o esperado: o tratamento é da Aula 14. Se alguém perguntar, diga que a pergunta é ótima e que ela abre a próxima aula.

**Dois jeitos diferentes que dão certo (testes reais):**

- `Split(";")`, com aspas duplas;
- `campos[2].Replace('.', ',')` antes de converter, sem o `InvariantCulture`. Só funciona num Windows em português.
