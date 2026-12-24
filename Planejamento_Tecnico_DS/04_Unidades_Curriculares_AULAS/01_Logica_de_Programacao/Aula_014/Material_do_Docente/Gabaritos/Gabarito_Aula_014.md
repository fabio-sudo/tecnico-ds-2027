# Gabarito — Aula 14 (LOG-A014) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 24/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a014.py testar`).
>
> - Foram testados 69 programas (exemplos, pontos de partida, demonstrações, AT01, as oito caixas da AT02, passos da AT03 e da AT04, partes da AT05, soluções e versões com erro). 56 compilaram com 0 erros, e 9 deles param no meio de propósito; 13 não compilam de propósito (seção 8).
> - **Os códigos dos commits (por exemplo, `d50cdd3`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `drawio` (o fluxograma, com a imagem em `img`).

---

## 1. AT01 — A súmula do jogo

**Parte A.** O arquivo tem **4** linhas:

```text
SÚMULA DO JOGO
Time Azul: 3 gols
Time Verde: 2 gols
Cartões: 1
```

2\. Na tela, **não aparece nada**. O programa só grava. Não há nenhum `Console.WriteLine`.

**Parte B:**

| `i` | `linha`, no fim da volta |
|---|---|
| começo | `Azul:` |
| 0 | **`Azul: 1`** |
| 1 | **`Azul: 1 0`** |
| 2 | **`Azul: 1 0 2`** |

**Parte C:**

1. **2** linhas, e não 4.
2. `Azul 2` e `Verde 0`.
3. Foi **apagado**: a segunda gravação passou por cima da primeira.

---

## 2. AT02 — Jogo: a caixa misteriosa

| Caixa | Chamadas testadas | O que ela faz | Nome sugerido |
|---|---|---|---|
| **A** | `(4)` → 8 · `(10)` → 20 · `(0)` → 0 · `(25)` → 50 | Dobra o número | `CalcularDobro(numero)` |
| **B** | `(3, 8)` → 8 · `(9, 2)` → 9 · `(5, 5)` → 5 · `(0, 7)` → 7 | Devolve o maior dos dois. Com dois iguais, devolve o próprio valor | `EscolherMaior(primeiro, segundo)` |
| **C** | `(1, 0)` → 3 · `(0, 1)` → 1 · `(5, 2)` → 17 · `(4, 4)` → 16 | Vitória vale 3 e empate vale 1: os pontos no campeonato | `CalcularPontos(vitorias, empates)` |
| **D** | `(75, 60, 90)` → 2 · `(10, 20, 30)` → 0 · `(70, 69, 71)` → 2 · `(100, 100, 100)` → 3 | Conta quantas das três leituras chegaram a 70 | `ContarAlertas(leitura1, leitura2, leitura3)` |
| **E** | `(1, 1)` → 4 · `(28, 15)` → 86 · `(10, 0)` → 20 · `(0, 3)` → 6 | O contorno de um retângulo: a volta na quadra | `CalcularPerimetro(comprimento, largura)` |
| **F** | `(5, 2)` → 3 · `(2, 5)` → -3 · `(4, 4)` → 0 · `(10, 1)` → 9 | O primeiro menos o segundo: o saldo de gols. Pode dar negativo | `CalcularSaldo(golsFeitos, golsSofridos)` |
| **G** | `(300)` → 3 · `(350)` → 3 · `(99)` → 0 · `(1000)` → 10 | Quantas centenas inteiras há nos pontos: o nível no jogo. O que sobra não conta | `CalcularNivel(pontos)` |
| **H** | `("Bia")` → Olá, Bia! · `("Leo")` → Olá, Leo! · `("")` → Olá, ! · `("mundo")` → Olá, mundo! | Monta uma saudação com o nome | `MontarSaudacao(nome)` |

- **Aceite outros nomes**, se começam com verbo e dizem o que a caixa faz: `Dobrar`, `AcharMaior`, `SomarPontosDoTime`, `MedirContorno`. Não aceite `Conta`, `Metodo1` nem `Numeros`.
- **A regra pode ser dita de outro jeito:** "soma o número com ele mesmo" vale para a caixa A.
- **Um teste que confunde:** na caixa B, chamar com dois iguais não mostra a regra. Na G, 300 e 350 dão o mesmo 3.
- O projeto `Codigo/AT02_CaixasComNome` tem as oito caixas com nomes bons, para mostrar no projetor depois do jogo.

**Depois do jogo:**

1. **Não.** Bastou saber o que entra e o que sai.
2. Na caixa C, por exemplo, `x` e `y` viram `vitorias` e `empates`. Na E, `comprimento` e `largura`.
3. **`return`**.

---

## 3. AT03 — O placar sujo fica limpo

**Passo 1.** Bia **950** (fora), Leo **1150** (passou) e Nina **1100** (passou).

| Pergunta | Resposta |
|---|---|
| O que é `n`? | Os **nomes** dos jogadores |
| O que é `p`? | Os **pontos** de cada jogador em cada fase: uma matriz |
| O que quer dizer `1000`? | O mínimo de pontos para passar para a final |
| Quantas vezes o mesmo bloco se repete? | **3** |

**Passos 2 e 3.** A tela **não** muda.

**Passo 4:**

- 3\. O método recebe a **matriz** (ou tabela) de pontos e o número do **jogador**, e devolve o **total**.
- 5\. A tela continua igual. Se entrar mais um jogador, **nada** muda no laço: ele vai até `nomes.Length`. Mudam só os dados: o nome no vetor e a linha na matriz.

**Passo 5:**

- 5\. O `placar.txt` tem **4** linhas: o título e os três jogadores.
- 6\. **Um** lugar: a constante. Com 900, passam os **três**: Bia, Leo e Nina.

**Solução** (`Codigo/AT03_PlacarDaFinal_solucao`), depois dos dados:

```csharp
string[] placar = new string[nomes.Length + 1];   // o título e os jogadores
placar[0] = "PLACAR DA FINAL";

for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    int total = SomarPontos(pontos, jogador);
    string situacao = "fora";

    if (total >= PontosParaPassar)
    {
        situacao = "passou";
    }

    placar[jogador + 1] = $"{nomes[jogador]}: {total} pontos - {situacao}";
}

MostrarLinhas(placar);
File.WriteAllLines("placar.txt", placar);
Console.WriteLine("Placar gravado em placar.txt.");

// ---------- Métodos ----------

int SomarPontos(int[,] pontos, int jogador)
{
    int total = 0;   // acumulador

    for (int fase = 0; fase < Fases; fase++)
    {
        total = total + pontos[jogador, fase];
    }

    return total;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
```

Saída real:

```text
PLACAR DA FINAL
Bia: 950 pontos - fora
Leo: 1150 pontos - passou
Nina: 1100 pontos - passou
Placar gravado em placar.txt.
```

---

## 4. AT04 — A largada queimada

**Parte A:**

1. Na linha **3** do arquivo.
2. **FormatException**. O texto é **queimou**.
3. Aparece **1** corredor na tela, a Nina. No arquivo, **3** têm tempo.

**Parte B:**

- 2\. Sim.
- 3\. **Linha 3 ignorada: Theo;queimou**
- 4\. Porque o vetor começa em 0, e o Bloco de Notas começa a contar na linha 1.

**Parte C:**

1. A média é **10,2** s, e o mais rápido fez **13,1** s. **Não** é possível: a média fica entre o menor e o maior valor.
2. Somou **3** tempos e dividiu por **4**.
3. Dentro do **`if`**.
4. **13,6** s.

**Solução** (`Codigo/AT04_LargadaQueimada_solucao`):

```csharp
using System.Globalization;

string[] linhas = File.ReadAllLines("tempos.csv");
double soma = 0;   // acumulador
int validos = 0;   // contador: só os tempos que valem

for (int i = 1; i < linhas.Length; i++)
{
    string[] campos = linhas[i].Split(';');

    if (double.TryParse(campos[1], CultureInfo.InvariantCulture, out double segundos))
    {
        Console.WriteLine($"{campos[0]}: {segundos:F1} s");
        soma = soma + segundos;
        validos = validos + 1;
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
    }
}

double media = soma / validos;
Console.WriteLine($"Média: {media:F1} s");
```

```text
Nina: 13,4 s
Linha 3 ignorada: Theo;queimou
Iris: 14,2 s
Davi: 13,1 s
Média: 13,6 s
```

**Parte D:**

| O programa | Ao digitar `a` |
|---|---|
| Com `Convert.ToInt32` | O programa **para**: `FormatException` |
| Só com `int.TryParse(Console.ReadLine(), out opcao);` | Mostra **"Até logo!"** e **sai** |
| Com o `if` e o `opcao = -1;` | Mostra **"Opção inválida."** e volta ao menu |

O `TryParse` coloca **0** na variável. É um problema porque, neste menu, **0 é Sair**.

---

## 5. AT05 — O relatório do turno

**Parte A.** A exceção é a **FormatException**, e o texto é **ERRO**. A linha com defeito é a **9** do Bloco de Notas, `linhas[`**`8`**`]` no programa.

**Parte B.** A média da P-07 dá **51,2**. **Não** está entre o menor (64,5) e o maior (72,5) valor que chegaram. Se o aluno contar o 0,0 como valor, volte à tela: "o sensor mediu zero grau?".

**Parte C:**

| No exemplo dos passos | No Monitor de Turno |
|---|---|
| `const int MetaDePassos = 8000;` | `const int TemperaturaDeAlerta = `**`70`**`;` |
| `CalcularMedia(int[,] passos, int pessoa)` | `CalcularMedia(`**`double[,]`**` tabela, int `**`maquina`**`)` |
| `ContarDiasNaMeta(int[,] passos, int pessoa)` | **`ContarAlertas`**`(double[,] tabela, int maquina)` |
| `dias` | **`horas`** |

1\. Havia **quatro** `>= 70` no ponto de partida: na opção 2, na opção 3 e dois na opção 4. O número pode ser outro no programa do aluno.

**Parte D.** São **7** linhas. Na tabela de trocas, os números são `relatorio[`**`1`**`]` e `relatorio[maquina + `**`2`**`]`.

**Solução** (`Codigo/SA3_MonitorDeTurno_aula14`). A constante, depois do `using`, e o nome do relatório, antes do menu:

```csharp
const int TemperaturaDeAlerta = 70;   // em °C
```

```csharp
string arquivoDoRelatorio = "relatorio_turno.txt";   // gravado por este programa
```

O menu, dentro do `while`:

```csharp
    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }
```

A opção 4 inteira:

```csharp
    else if (opcao == 4)
    {
        if (File.Exists(arquivo))
        {
            double[,] tabela = new double[maquinas, horas];   // vazia: os valores vêm do arquivo
            int ignoradas = 0;   // contador: linhas com defeito
            string[] linhas = File.ReadAllLines(arquivo);
            Console.WriteLine($"Arquivo {arquivo}: {linhas.Length - 1} leituras.");

            for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
            {
                string[] campos = linhas[i].Split(';');
                int hora = Convert.ToInt32(campos[1]);

                if (double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura))
                {
                    for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                    {
                        if (prensas[maquina] == campos[0])
                        {
                            tabela[maquina, hora - 1] = temperatura;
                        }
                    }
                }
                else
                {
                    Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
                    ignoradas = ignoradas + 1;
                }
            }

            string[] relatorio = new string[maquinas + 4];   // título, cabeçalho, prensas, alertas e ignoradas
            relatorio[0] = "TABELA DO TURNO - temperatura em °C";
            relatorio[1] = "         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas";

            for (int maquina = 0; maquina < maquinas; maquina++)
            {
                string linha = $"{prensas[maquina]}   ";   // acumulador de texto

                for (int hora = 0; hora < horas; hora++)
                {
                    linha = linha + $"{tabela[maquina, hora],8:F1}";
                }

                double media = CalcularMedia(tabela, maquina);
                int alertas = ContarAlertas(tabela, maquina);
                relatorio[maquina + 2] = linha + $"{media,8:F1}{alertas,9}";
            }

            int totalDeAlertas = 0;
            string linhaDosAlertas = "Alertas";   // acumulador de texto

            for (int hora = 0; hora < horas; hora++)
            {
                int alertasDaHora = 0;   // contador: começa de novo a cada hora

                for (int maquina = 0; maquina < maquinas; maquina++)
                {
                    if (tabela[maquina, hora] >= TemperaturaDeAlerta)
                    {
                        alertasDaHora = alertasDaHora + 1;
                    }
                }

                linhaDosAlertas = linhaDosAlertas + $"{alertasDaHora,8}";
                totalDeAlertas = totalDeAlertas + alertasDaHora;
            }

            relatorio[maquinas + 2] = linhaDosAlertas + $"   Total: {totalDeAlertas}";
            relatorio[maquinas + 3] = $"Linhas ignoradas: {ignoradas}. O 0,0 quer dizer sem leitura.";

            MostrarLinhas(relatorio);
            File.WriteAllLines(arquivoDoRelatorio, relatorio);
            Console.WriteLine($"Relatório gravado em {arquivoDoRelatorio}.");
        }
        else
        {
            Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira se o coletor gravou o arquivo.");
        }
    }
```

Os métodos, no fim do programa:

```csharp
double CalcularMedia(double[,] tabela, int maquina)
{
    double soma = 0;   // acumulador
    int validas = 0;   // contador: só as leituras que chegaram

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] > 0)   // 0 quer dizer sem leitura
        {
            soma = soma + tabela[maquina, hora];
            validas = validas + 1;
        }
    }

    return soma / validas;
}

int ContarAlertas(double[,] tabela, int maquina)
{
    int alertas = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[maquina, hora] >= TemperaturaDeAlerta)
        {
            alertas = alertas + 1;
        }
    }

    return alertas;
}

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
```

Nas opções 2 e 3, só o `70` vira `TemperaturaDeAlerta`.

#### Fluxograma da opção 4, para mostrar no projetor se for útil

![Fluxograma da opção 4: ler as linhas, perguntar se a temperatura vira número, guardar ou avisar e contar, montar, mostrar e gravar o relatório](img/at05_relatorio_do_turno.png)

**Parte E — os cinco testes** (resultados reais):

| Teste | O que aparece |
|---|---|
| 1 | `Linha 9 ignorada: P-07;3;ERRO;11.6` · Médias 63,6, 68,3 e 72,0 · Alertas 0, 1 e 3 · Por hora 1, 2, 1 e 0 · Total 4 · Ignoradas 1. Na segunda vez, igual |
| 2 | Médias 63,6, 74,0 e 72,0 · Alertas 0, 2 e 3 · Total 5 · Ignoradas 0 |
| 3 | Médias 70,0, 65,0 e 69,5 · Alertas 4, 2 e 0 · Total 6 · Ignoradas 0 |
| 4 | `Opção inválida. Escolha 1, 2, 3, 4 ou 0.` e, embaixo, o menu. Depois do 4, a tabela |
| 5 | `Arquivo leituras_manha.csv não encontrado. Confira se o coletor gravou o arquivo.` e, embaixo, o menu. O relatório **não** é gravado |

O arquivo gravado no teste 1:

```text
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5     0,0    64,5    68,3        1
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       1       0   Total: 4
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
```

- No **teste 5**, se já houver um `relatorio_turno.txt` na pasta, ele continua lá: é o do teste anterior.
- As opções 1, 2 e 3 dão os mesmos resultados da Aula 11 (teste real com 68, 72,5, 91 e 64,5: média 74,0, 2 alertas).

**Parte F.** A ficha é livre. Bons comentários dizem **onde** e **o quê**: "não entendi `x` na opção 4; que tal `temperatura`?". Peça que refaça um comentário como "está bagunçado".

**O commit.** Roteiro executado de verdade. No primeiro `git status`, aparecem `modified` o `Program.cs` e o `leituras_turno.csv`. O `relatorio_turno.txt` não aparece, porque está na pasta `bin`:

```text
> git add .
> git commit -m "Etapa 3: relatório do turno e linha com defeito"
[master d50cdd3] Etapa 3: relatório do turno e linha com defeito
 2 files changed, 83 insertions(+), 29 deletions(-)
> git log --oneline
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os números de linhas mudam com o código do aluno. Quem gravou ajustes separados tem mais de 6 commits.

**Para pensar.** Resposta esperada: a linha **fica**. A leitura perdida era a maior do turno. Sem o aviso, o total parece 4, e ninguém procura o que aconteceu com o sensor nem com a prensa. Se der pergunta, melhor: a pergunta leva alguém a conferir. Aceite respostas que proponham **acrescentar** informação, como a hora e a máquina da leitura perdida.

---

## 6. AT06 — A linha passa na inspeção?

2\. **IndexOutOfRangeException**: a linha 5 tem só 2 campos, e o programa pede `campos[2]`.

| Linha do Bloco de Notas | Defeito |
|---|---|
| **5** | Faltam campos: `P-03;2` |
| **9** | A temperatura não é número: `P-07;3;ERRO;11.6` |
| **13** | A hora não existe: `P-09;9;69.5;4.7` |

**Solução** (`Codigo/AT06_LinhaValida_solucao`). O método:

```csharp
bool LinhaValida(string[] campos)
{
    bool valida = false;

    if (campos.Length == 4)
    {
        bool horaEhNumero = int.TryParse(campos[1], out int hora);
        bool temperaturaEhNumero = double.TryParse(campos[2], CultureInfo.InvariantCulture, out double temperatura);
        valida = horaEhNumero && temperaturaEhNumero && hora >= 1 && hora <= horas;
    }

    return valida;
}
```

No laço que lê o arquivo:

```csharp
                if (LinhaValida(campos))
                {
                    int hora = Convert.ToInt32(campos[1]);
                    double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);

                    for (int maquina = 0; maquina < maquinas; maquina++)   // de qual prensa é esta linha?
                    {
                        if (prensas[maquina] == campos[0])
                        {
                            tabela[maquina, hora - 1] = temperatura;
                        }
                    }
                }
```

O `else` continua igual ao da AT05. Saída real:

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 5 ignorada: P-03;2
Linha 9 ignorada: P-07;3;ERRO;11.6
Linha 13 ignorada: P-09;9;69.5;4.7
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0     0,0    66,0    64,0    63,7        0
P-07       68,0    72,5     0,0    64,5    68,3        1
P-09       70,0    75,5    73,0     0,0    72,8        3
Alertas       1       2       1       0   Total: 4
Linhas ignoradas: 3. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

**7.** Porque, com poucos campos, `campos[1]` ou `campos[2]` não existe. A própria pergunta pararia o programa.

- As duas variáveis `hora` e `temperatura` do método só existem dentro dele. Por isso, a conversão acontece de novo dentro do `if`. É uma repetição pequena e aceitável.
- Uma solução com três `if`, um dentro do outro, também está certa.

---

## 7. Verificação do Material Teórico (seção 18)

1. **Nada.** O programa só grava.
2. **2** linhas. A segunda é `Começa às 18h`.
3. **2**: a gravação é por cima.
4. `MontarHorario`. Recebe a hora, um `int`. Devolve um texto, `string`.
5. A segunda linha passa a ser `Começa às 20h`.
6. **`void`**.
7. O **80** é um número mágico. Fica limpo com uma constante: `if (velocidade > VelocidadeMaxima)`.
8. Responde **`false`**, e `numero` fica com **0**.
9. Por **8**.
10. Para quem lê saber que falta informação. Sem isso, a pessoa confia num número incompleto.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

**O que não compila:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Esqueceu o `return` | `CS0161`: nem todos os caminhos de código retornam um valor | "O que o método entrega no fim?" |
| O `return` dentro do laço | O mesmo `CS0161`, com o aviso `CS0162`: código inacessível | "Quantas voltas o laço dá antes de sair do método?" |
| `void` num método com `return pontos;` | `CS0127`, e `CS1503` nas linhas que usam a resposta | "Este método devolve ou só faz?" |
| `SomarPontos(pontos)` | `CS7036`: não há argumento para o parâmetro 'jogador' | "Quantos valores o método pede?" |
| `SomarPontos(jogador, pontos)` | `CS1503`, duas vezes | "Qual vem primeiro nos parênteses do método?" |
| `int media = CalcularMedia(...)` | `CS0266`: não converte `double` em `int` | "Que tipo o método devolve?" |
| `SomarPonto`, sem o **s** | `CS0103`, e o aviso `CS8321` no método, "nunca é usada" | "Compare os dois nomes, letra por letra." |
| `TryParse(..., double segundos)`, sem o `out` | `CS1525` e `CS1003` | "Que palavra vem antes da variável no exemplo?" |
| No menu, `TryParse(Console.ReadLine(), opcao)`, sem o `out` | `CS1503` e `CS1620` | A mesma |
| `PontosParaPassar = 900;` no meio do programa | `CS0131` | "Onde a constante recebe o valor?" |
| Usou `validas` fora do método | `CS0103` | "Onde essa variável nasceu? O que sai do método?" |
| `;` depois dos parênteses do método | `CS8112` e `CS0103` nos parâmetros | "O que há no fim da primeira linha do método?" |
| Copiou o `MostrarLinhas` duas vezes | `CS0128`: já está definida neste escopo | "Quantos métodos com esse nome há no fim do programa?" |

**O que para no meio:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Deixou o `Convert.ToDouble` da temperatura | `FormatException`, com `'ERRO'` | "A conversão acontece antes ou depois da pergunta?" |
| Deixou o `Convert.ToInt32` no menu | `FormatException`, com `'a'` | "Que linha lê a opção?" |
| Vetor menor que o relatório: `maquinas + 3` | `IndexOutOfRangeException`, na última linha do relatório | "Conte as linhas da tela esperada." |
| Gravou em `"jogos/sumula.txt"`, sem a pasta existir | `DirectoryNotFoundException` | "Essa pasta existe?" |
| Uma linha do arquivo com menos campos | `IndexOutOfRangeException` | É a AT06. Elogie quem perguntar |
| A hora 9 no arquivo | `IndexOutOfRangeException`, ao guardar na tabela | É a AT06 |

**O que não para, mas mostra errado:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Dividiu por `horas`, com a leitura vazia | P-07 com média 51,2 | "A média está entre o menor e o maior?" |
| O `TryParse` sem o `CultureInfo.InvariantCulture` | 134,0, 142,0 e 131,0 s; média 135,7 s | "Alguém corre 100 metros em 134 segundos?" |
| Chamou o método sem guardar a resposta | Todos com 0 pontos | "Onde ficou a resposta do método?" |
| A gravação dentro do laço, uma linha por vez | O arquivo só tem a última linha, `Verde` | "O que cada gravação faz com a anterior?" |
| Vetor maior que o relatório | Linhas vazias no fim da tela e do arquivo | "Todos os lugares receberam um texto?" |
| Gravou antes do laço que preenche o vetor | A tela está certa, e o arquivo só tem o título e linhas vazias | "Na hora de gravar, o que já havia em cada lugar do vetor?" |
| Só o `int.TryParse(...)`, sem o `if` | A letra encerra o programa, com a mensagem de saída | "Que valor ficou em `opcao`?" |

**Duas situações que não são erro:**

- **Todas as leituras com defeito** (AT04, com dois tempos inválidos): a média aparece como `NaN`, "não é um número". Está certo: não há média sem leitura.
- **Uma prensa inteira com defeito** (P-07): a linha mostra 0,0 em tudo e média `NaN`; total 3; 4 linhas ignoradas. O programa segue. Se o aluno quiser mostrar "sem leitura" no lugar do `NaN`, é uma boa melhoria.
