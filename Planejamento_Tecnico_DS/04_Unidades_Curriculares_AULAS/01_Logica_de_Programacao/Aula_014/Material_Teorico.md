# Aula 14 — Material teórico: o relatório que fica e o código que se lê

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. As telas do console e os arquivos gravados são os reais.

## 1. Retomada

Na Aula 13, o Monitor de Turno passou a ler o arquivo do coletor. A supervisão viu a tabela na tela e gostou. Depois alguém fechou o programa, e **a tabela sumiu**.

Hoje o Monitor fica completo, com três cuidados:

- **gravar**: a tabela vai para um arquivo, o `relatorio_turno.txt`;
- **não parar**: uma linha com defeito no arquivo do coletor é avisada, e o programa segue;
- **ser fácil de ler**: as contas viram **métodos**, com nomes que dizem o que cada um faz.

## 2. Gravar: do vetor para o arquivo

Na Aula 13, `File.ReadAllLines` **trazia** as linhas do arquivo para um vetor. Existe o caminho de volta:

```csharp
File.WriteAllLines("sumula.txt", sumula);
```

`File.WriteAllLines` **leva** o vetor para o arquivo. Cada lugar do vetor vira uma linha.

<img src="img/vetor_vira_arquivo.png" alt="Os quatro lugares do vetor sumula viram as quatro linhas do arquivo sumula.txt" width="430">

### Exemplo resolvido — A súmula do vôlei (projeto `Codigo_Fonte/Exemplo_GravarArquivo`)

```csharp
string[] sumula = new string[4];
sumula[0] = "SÚMULA DO JOGO DE VÔLEI";
sumula[1] = "Time Azul: 2 sets";
sumula[2] = "Time Verde: 1 set";
sumula[3] = "Público: 120 pessoas";

File.WriteAllLines("sumula.txt", sumula);
Console.WriteLine("Súmula gravada em sumula.txt.");
```

#### A tela (execução real)

```text
Súmula gravada em sumula.txt.
```

#### O arquivo `sumula.txt`

```text
SÚMULA DO JOGO DE VÔLEI
Time Azul: 2 sets
Time Verde: 1 set
Público: 120 pessoas
```

Quatro pontos para observar:

1. **Gravar não mostra nada na tela.** Quem mostra é o `Console.WriteLine`. Por isso o programa avisa que gravou.
2. **Primeiro o nome do arquivo, depois o vetor.**
3. Se o arquivo não existe, o programa cria.
4. Se o arquivo já existe, o programa **grava por cima**. O que estava lá se perde. É como salvar o jogo sempre no mesmo lugar: fica só a última partida.

> Para acrescentar no fim, sem apagar, existe o `File.AppendAllLines`. Hoje não precisamos dele: o relatório é sempre o do turno que está no arquivo.

## 3. O texto que cresce

Na tabela, cada linha tem vários números. Na tela, a gente mostrava um pedaço de cada vez, com `Console.Write`. Para o arquivo, a linha precisa estar **inteira** dentro de uma variável.

A solução é o acumulador, que você já conhece. Só que agora ele junta **texto**:

### Exemplo resolvido — Os pontos dos sets (projeto `Codigo_Fonte/Exemplo_TextoQueCresce`)

```csharp
int[] pontos = { 25, 23, 27 };
string linha = "Time Azul:";   // acumulador de texto

for (int i = 0; i < pontos.Length; i++)
{
    linha = linha + $"{pontos[i],4}";
}

Console.WriteLine(linha);
```

<img src="img/texto_que_cresce.png" alt="A variável linha começa com Time Azul: e ganha 25, depois 23, depois 27" width="430">

| Acumulador | Começa com | A cada volta |
|---|---|---|
| De número | `0` | Soma: `soma = soma + valor;` |
| De texto | O começo da linha, como `"Time Azul:"` | Emenda no fim: `linha = linha + pedaço;` |

**Monte primeiro. Depois mostre e grave.** As mesmas linhas servem para a tela e para o arquivo, e os dois ficam iguais.

## 4. Onde o arquivo aparece

O programa roda na pasta `bin\Debug\net10.0`. É lá que ele lê, e é **lá que ele grava**:

<img src="img/onde_fica_o_relatorio.png" alt="A pasta do projeto SA3_MonitorDeTurno. Dentro de bin, Debug, net10.0 estão o leituras_turno.csv, copiado do projeto, e o relatorio_turno.txt, gravado pelo programa" width="430">

- Para achar no Visual Studio: no Gerenciador de Soluções, botão **Mostrar Todos os Arquivos**; depois `bin`, `Debug` e `net10.0`. O passo a passo está no Guia do Visual Studio, seção 20.
- O arquivo **lido** precisa ir do projeto para lá, com **Copiar sempre**. O arquivo **gravado** nasce lá: não precisa de nada.
- O Git não guarda o que está em `bin`. Está certo assim: o relatório pode ser gerado de novo a qualquer hora.

## 5. A mesma conta, três vezes

Campeonato da escola: vitória vale 3 pontos, e empate vale 1.

```csharp
Console.WriteLine($"Time Azul: {5 * 3 + 2} pontos");
Console.WriteLine($"Time Verde: {4 * 3 + 4} pontos");
Console.WriteLine($"Time Branco: {6 * 3 + 0} pontos");
```

Funciona. Mas quem lê precisa adivinhar o que é o `3`. E, se a vitória passar a valer 2 pontos, são três lugares para mudar. Com 20 times, são 20.

A saída é escrever a conta **uma vez só** e dar um **nome** para ela. Isso é um **método**.

## 6. O método: uma tarefa com nome

Você já usa métodos: `Console.WriteLine`, `File.Exists` e `Convert.ToInt32` são métodos que outras pessoas escreveram. Agora você vai escrever os seus.

### Exemplo resolvido — Os pontos do campeonato (projeto `Codigo_Fonte/Exemplo_MetodoPontos`)

```csharp
const int PontosPorVitoria = 3;

Console.WriteLine($"Time Azul: {CalcularPontos(5, 2)} pontos");
Console.WriteLine($"Time Verde: {CalcularPontos(4, 4)} pontos");
Console.WriteLine($"Time Branco: {CalcularPontos(6, 0)} pontos");

int CalcularPontos(int vitorias, int empates)
{
    int pontos = vitorias * PontosPorVitoria + empates;
    return pontos;
}
```

```text
Time Azul: 17 pontos
Time Verde: 16 pontos
Time Branco: 18 pontos
```

Pense numa máquina de suco: entra a fruta, sai o suco. Você não precisa abrir a máquina para usar.

<img src="img/metodo_maquina.png" alt="O método CalcularPontos como uma máquina: entram 5 vitórias e 2 empates, e sai 17" width="430">

#### As partes

<img src="img/partes_do_metodo.png" alt="As partes do método: int é o tipo da resposta; CalcularPontos é o nome, com verbo; int vitorias e int empates são o que ele precisa receber; return devolve a resposta" width="430">

| Parte | O que é | Regra desta aula |
|---|---|---|
| Tipo da resposta | O que o método devolve: `int`, `double`, `string` | Igual ao da variável que recebe |
| Nome | O que o método faz | Começa com **verbo** e com letra maiúscula: `CalcularPontos` |
| Parâmetros | O que ele precisa receber, entre parênteses, com o tipo de cada um | Os **dados** entram por aqui |
| `return` | Devolve a resposta e termina o método | É a última linha |

#### Chamar o método

`CalcularPontos(5, 2)` é uma **chamada**. O 5 vai para `vitorias`, e o 2 vai para `empates`, **na ordem**. A resposta, 17, volta para o lugar da chamada. Dá para guardar numa variável:

```csharp
int total = CalcularPontos(5, 2);
```

#### Onde escrever

Os métodos ficam **no fim do `Program.cs`**, depois do programa principal. O programa só executa um método quando ele é chamado.

> **O que o método enxerga.** As variáveis de dentro do método só existem dentro dele. Os valores fixos do começo do programa, como `PontosPorVitoria`, ele enxerga. A regra desta aula: **valor fixo fica no começo; dado que muda entra pelos parênteses.**

## 7. O método que só faz

Alguns métodos não devolvem nada: só executam uma tarefa. O tipo deles é **`void`**, que quer dizer "vazio". Não há `return` com valor.

### Exemplo resolvido — A escalação (projeto `Codigo_Fonte/Exemplo_MetodoMostrar`)

```csharp
string[] escalacao = { "10 - Ana", "4 - Bia", "8 - Caio" };
string[] reservas = { "1 - Duda", "7 - Eva" };

Console.WriteLine("Titulares");
MostrarLinhas(escalacao);
Console.WriteLine("Reservas");
MostrarLinhas(reservas);

void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine($"  {linhas[i]}");
    }
}
```

```text
Titulares
  10 - Ana
  4 - Bia
  8 - Caio
Reservas
  1 - Duda
  7 - Eva
```

| O método... | Tipo | Como se chama |
|---|---|---|
| Devolve uma resposta | `int`, `double`, `string`... | `int total = CalcularPontos(5, 2);` |
| Só faz | `void` | `MostrarLinhas(reservas);` |

## 8. Código limpo: três regras

**Código limpo** (*clean code*) é o código que outra pessoa entende sem pedir explicação. Muitas vezes, a outra pessoa é você, daqui a um mês.

Este programa **funciona**. Mas tente ler:

```csharp
int a = p[0, 0] + p[0, 1] + p[0, 2];
if (a >= 1000)
{
    Console.WriteLine($"{n[0]}: {a} pontos - passou");
}
else
{
    Console.WriteLine($"{n[0]}: {a} pontos - fora");
}
```

O que é `p`? O que é `n`? Por que 1000? E este bloco ainda se repete para cada jogador.

| Regra | Sujo | Limpo |
|---|---|---|
| **1. O nome diz o que é.** Variável: o que guarda. Método: o que faz, com verbo | `p`, `n`, `a` | `pontos`, `nomes`, `total`, `SomarPontos` |
| **2. Sem número mágico.** Valor fixo ganha nome, com `const` | `if (a >= 1000)` | `if (total >= PontosParaPassar)` |
| **3. Método curto, com uma tarefa só.** Sem bloco repetido | O bloco copiado três vezes | `SomarPontos(pontos, jogador)`, chamado no laço |

**Número mágico** é um valor solto no meio do código, sem dizer de onde veio. A constante você já conhece da Aula 4. O `0` que começa um contador e o `1` que soma um não são mágicos: todo mundo entende.

Mudar o código **sem mudar o que ele faz** chama-se **refatorar**. O jeito seguro: uma mudança pequena, executar, conferir se a tela continua **igual**, e só então a próxima.

> No Visual Studio, para trocar o nome de uma variável no programa inteiro, clique nela e tecle **Ctrl + R** duas vezes (**Renomear**). Veja o Guia do Visual Studio, seção 21.

## 9. A linha com defeito

É o relógio do grupo, da Aula 13. No dia 3, o relógio do Leo ficou sem bateria e gravou uma frase no lugar do número:

```text
Leo;1;3000
Leo;2;5000
Leo;3;sem bateria
Leo;4;3900
```

O programa da Aula 13 tenta converter a frase e **para no meio**:

```text
Unhandled exception. System.FormatException: The input string 'sem bateria' was not in a correct format.
```

A mensagem diz: "o texto 'sem bateria' não estava no formato certo". Nenhuma tabela aparece, nem a da Ana e a da Bia, que estavam certas.

A regra é a mesma do arquivo que falta: **perguntar antes**.

| A dúvida | A pergunta | Aula |
|---|---|---|
| O arquivo está lá? | `File.Exists(arquivo)` | 13 |
| O texto vira número? | `double.TryParse(...)` | 14 |

### Exemplo resolvido — É número? (projeto `Codigo_Fonte/Exemplo_PerguntarNumero`)

O relógio também grava a distância de cada corrida, em quilômetros. Este programa pergunta, texto por texto:

```csharp
string[] textos = { "5.2", "sem sinal", "", "6.1" };

for (int i = 0; i < textos.Length; i++)
{
    if (double.TryParse(textos[i], CultureInfo.InvariantCulture, out double distancia))
    {
        Console.WriteLine($"[{textos[i]}] é número: {distancia:F1} km");
    }
    else
    {
        Console.WriteLine($"[{textos[i]}] não é número");
    }
}
```

```text
[5.2] é número: 5,2 km
[sem sinal] não é número
[] não é número
[6.1] é número: 6,1 km
```

*Try parse* quer dizer "tente converter". O `TryParse` faz **duas coisas de uma vez**:

1. **responde** `true` ou `false`: por isso cabe no `if`;
2. se deu certo, **guarda o número** na variável que vem depois do `out`.

| Parte | O que é |
|---|---|
| `textos[i]` | O texto que talvez seja um número |
| `CultureInfo.InvariantCulture` | A regra do ponto, igual à da Aula 13. Também precisa do `using System.Globalization;` |
| `out double distancia` | A variável que recebe o número. A palavra `out` quer dizer "para fora": o método entrega o valor por ali |

Para número inteiro, é `int.TryParse(texto, out int valor)`.

## 10. A média que mente

Com a pergunta no lugar, o programa pula o dia 3 do Leo e segue. O lugar dele na tabela fica com 0. E a média? Se o programa somar os três dias e dividir por **quatro**, a resposta é 2975 passos.

Só que o pior dia do Leo teve **3000** passos. Uma média menor que o menor valor não existe.

<img src="img/media_que_mente.png" alt="Os passos do Leo: 3000, 5000 e 3900, e o dia 3 sem bateria. Dividindo por 4, a média dá 2975. Dividindo por 3, dá 3967" width="430">

**Não parar não basta: a conta também precisa estar certa.** A solução é contar só os valores que chegaram:

```csharp
soma = soma + valor;
validos = validos + 1;
```

No fim, a soma é dividida por `validos`. A média certa é **3967**.

Uma dica para sempre: a média fica **entre o menor e o maior** valor. Se não ficou, a conta está errada.

> **A mensagem para quem usa.** O programa avisa `Linha 10 ignorada`. É a linha 10 do **Bloco de Notas**, que conta a partir da 1. No programa, ela é `linhas[9]`. Por isso a mensagem mostra `i + 1`.

## 11. A letra no menu

Quem usa o Monitor também erra. Se a pessoa digita `a` no lugar da opção, o programa para com a mesma `FormatException`. A pergunta resolve:

```csharp
if (!int.TryParse(Console.ReadLine(), out opcao))
{
    opcao = -1;   // letra não é opção
}
```

- O `!` quer dizer "não": **se não virou número**.
- A linha `opcao = -1;` é importante. Quando a conversão falha, o `TryParse` coloca **0** na variável. No menu, 0 é **Sair**: sem essa linha, quem digita uma letra fecha o programa.
- Aqui a variável `opcao` já existe. Por isso é `out opcao`, sem o `int`.

## 12. Tudo junto: o relatório dos passos

Este exemplo é o **modelo para o desafio de hoje**: o relatório do grupo, com a linha `Leo;3;sem bateria`, a pergunta, os métodos e a gravação.

### Exemplo resolvido — O relatório dos passos (projeto `Codigo_Fonte/Exemplo_RelatorioDePassos`)

#### Momento 1 — Ler e perguntar

```csharp
for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);

    if (int.TryParse(campos[2], out int valor))
    {
        for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
        {
            if (nomes[pessoa] == campos[0])
            {
                passos[pessoa, dia - 1] = valor;
            }
        }
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
        ignoradas = ignoradas + 1;
    }
}
```

#### Momento 2 — Montar as linhas do relatório

```csharp
string[] relatorio = new string[pessoas + 2];   // cabeçalho, pessoas e ignoradas
relatorio[0] = "      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta";

for (int pessoa = 0; pessoa < pessoas; pessoa++)
{
    string linha = $"{nomes[pessoa]} ";   // acumulador de texto

    for (int dia = 0; dia < dias; dia++)
    {
        linha = linha + $"{passos[pessoa, dia],7}";
    }

    double media = CalcularMedia(passos, pessoa);
    int naMeta = ContarDiasNaMeta(passos, pessoa);
    relatorio[pessoa + 1] = linha + $"{media,8:F0}{naMeta,6}";
}

relatorio[pessoas + 1] = $"Linhas ignoradas: {ignoradas}. O 0 quer dizer sem registro.";
```

#### Momento 3 — Mostrar e gravar

```csharp
MostrarLinhas(relatorio);
File.WriteAllLines("relatorio_passos.txt", relatorio);
Console.WriteLine("Relatório gravado em relatorio_passos.txt.");
```

#### Os métodos, no fim do programa

```csharp
double CalcularMedia(int[,] passos, int pessoa)
{
    double soma = 0;   // acumulador
    int validos = 0;   // contador: só os dias com registro

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] > 0)
        {
            soma = soma + passos[pessoa, dia];
            validos = validos + 1;
        }
    }

    return soma / validos;
}

int ContarDiasNaMeta(int[,] passos, int pessoa)
{
    int naMeta = 0;   // contador

    for (int dia = 0; dia < dias; dia++)
    {
        if (passos[pessoa, dia] >= MetaDePassos)
        {
            naMeta = naMeta + 1;
        }
    }

    return naMeta;
}
```

#### Execução real

```text
Linha 10 ignorada: Leo;3;sem bateria
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000      0   3900    3967     0
Linhas ignoradas: 1. O 0 quer dizer sem registro.
Relatório gravado em relatorio_passos.txt.
```

Três pontos para observar:

1. O lugar do Leo no dia 3 ficou com **0**, porque a matriz começa vazia. `CalcularMedia` pula esse lugar, e a média sai certa.
2. **O vetor `relatorio` tem o tamanho certo**: 1 cabeçalho, 3 pessoas e 1 linha final. São 5 linhas: `pessoas + 2`.
3. Leia o momento 2 em voz alta. Os nomes contam o que o programa faz, sem mostrar as contas.

![O fluxograma: para cada linha, cortar e perguntar se o valor vira número; se sim, achar a pessoa e guardar; se não, mostrar e contar a linha ignorada; no fim, montar, mostrar e gravar o relatório](img/exemplo_linha_com_defeito_diagrama.png)

## 13. O relatório do turno

**O pedido.** A supervisão quer guardar a tabela de cada turno. E, na semana passada, o sensor da P-07 falhou: o coletor gravou `P-07;3;ERRO;11.6`, e o Monitor parou no meio.

#### A tela esperada, com o arquivo com defeito (execução real)

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 9 ignorada: P-07;3;ERRO;11.6
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5     0,0    64,5    68,3        1
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       1       0   Total: 4
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

| O que | Decisão |
|---|---|
| Nome do arquivo gravado | `relatorio_turno.txt`, numa variável |
| O que vai para o arquivo | As 7 linhas da tabela, do título até a das ignoradas. Os avisos ficam só na tela |
| Linha com defeito | Avisa com o número da linha, conta e segue |
| Média da P-07 | Só das 3 leituras que chegaram: 68,3 °C |
| Alerta | A partir de 70 °C, com a constante `TemperaturaDeAlerta` |
| Cada vez que a opção 4 é escolhida | O relatório é gravado por cima |

## 14. O relatório precisa dizer a verdade

Compare com o turno A, sem defeito. A leitura que virou `ERRO` era de **91,0 °C**: o maior valor do turno. Com a linha ignorada, o total de alertas caiu de 5 para 4, e a tabela parece **mais tranquila** do que o turno foi.

O programa está certo em seguir. Mas quem lê o relatório precisa saber que falta uma leitura. Por isso a última linha é obrigatória: `Linhas ignoradas: 1.`

- **Ignorar não é esconder.** O programa pula a linha e **conta que pulou**.
- **Não se inventa um valor** para a tabela ficar completa.
- Quem decide o que fazer com a leitura perdida é uma pessoa: chamar a manutenção, conferir o sensor, medir de novo.

## 15. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| `CS0161`, "nem todos os caminhos de código retornam um valor" (teste real) | Falta o `return`, ou ele ficou dentro do laço | `return` na última linha do método, fora do laço |
| `CS7036`, "Não há nenhum argumento fornecido que corresponda ao parâmetro necessário" (teste real) | A chamada tem menos valores do que o método pede | Conte os parâmetros |
| `CS1503`, "Argumento 1: não é possível converter" (teste real) | Os valores da chamada estão na ordem trocada | A mesma ordem do método |
| `CS0103`, "O nome ... não existe no contexto atual" (teste real) | O nome do método está escrito diferente, ou a variável é de dentro de outro método | Letra por letra igual. O que sai do método é o `return` |
| `CS0127`, "retorna void, uma palavra-chave return não deve ser seguida por uma expressão" (teste real) | O método é `void` e tem `return` com valor | Troque `void` pelo tipo da resposta |
| `CS0266`, "Não é possível converter implicitamente tipo "double" em "int"" (teste real) | A variável que recebe tem outro tipo | O mesmo tipo do método |
| `CS0131`, na linha da constante (teste real) | Tentou mudar uma `const` | O valor se muda só na declaração |
| Todos os totais dão 0 (teste real) | O método foi chamado, mas a resposta não foi guardada | `int total = SomarPontos(...);` |
| O arquivo tem só a última linha (teste real) | A gravação ficou dentro do laço: cada volta grava por cima | Grave uma vez, depois do laço |
| O arquivo tem linhas em branco no fim (teste real) | O vetor é maior do que a quantidade de linhas | Conte as linhas do relatório |
| `IndexOutOfRangeException` ao montar o relatório (teste real) | O vetor é menor do que a quantidade de linhas | Conte de novo, com o título e a linha final |
| O tempo aparece como 134,0, e não 13,4 (teste real) | O `TryParse` ficou sem o `CultureInfo.InvariantCulture` | Os três valores entre os parênteses |
| A letra no menu fecha o programa (teste real) | O `TryParse` colocou 0, e 0 é Sair | `opcao = -1;` dentro do `if` |
| A média aparece como `NaN` (teste real) | Nenhuma leitura daquela prensa chegou: 0 dividido por 0 | *Not a Number*: "não é um número". Neste caso, é a resposta certa: não há média |

## 16. Onde isso aparece na indústria

- **Relatório de turno:** é o que passa de uma equipe para a outra. Quem chega precisa saber o que aconteceu.
- **Dado faltando:** sensor sem bateria, cabo solto e rede fora do ar acontecem todo dia. O sistema precisa seguir e registrar a falha.
- **Revisão de código:** nas empresas, antes de o código entrar no sistema, um colega lê e comenta. É o que você vai fazer hoje, na revisão em pares.
- **Manutenção:** um programa é lido muito mais vezes do que é escrito. Nome claro é tempo economizado.

## 17. Resumo e palavras novas

- `File.WriteAllLines("nome.txt", vetor)`: cada lugar do vetor vira uma linha. **Grava por cima.**
- Monte as linhas num vetor; depois mostre e grave.
- **Método**: uma tarefa com nome. Recebe pelos parênteses e devolve com o `return`. Se só faz, é `void`.
- **Código limpo**: o nome diz o que é; valor fixo ganha nome; método curto, com uma tarefa só.
- **Refatorar**: melhorar o código sem mudar o que ele faz.
- `TryParse`: pergunta se o texto vira número e, se virar, guarda.
- Linha com defeito: avise, conte e siga. Divida só pelos valores que chegaram.

| Palavra | O que é |
|---|---|
| Método | Um pedaço de programa com nome, que faz uma tarefa |
| Parâmetro | O que o método recebe, entre parênteses |
| Chamada | O lugar em que o programa usa o método |
| `return` | Devolve a resposta e termina o método |
| `void` | O tipo do método que não devolve nada |
| Número mágico | Um valor solto no código, sem nome |
| Refatorar | Melhorar a escrita do código sem mudar o resultado |
| `TryParse` | "Tente converter": responde `true` ou `false` |
| `out` | A variável por onde o método entrega um valor |

## 18. Verifique o que aprendeu

```csharp
string[] recado = new string[2];
recado[0] = "Treino";
recado[1] = MontarHorario(18);
File.WriteAllLines("recado.txt", recado);

string MontarHorario(int hora)
{
    return $"Começa às {hora}h";
}
```

1. O que aparece na tela quando este programa executa?
2. Quantas linhas tem o arquivo `recado.txt`? O que está escrito na segunda?
3. O programa foi executado de novo. O arquivo tem 2 ou 4 linhas?
4. Qual é o nome do método? O que ele recebe? O que ele devolve?
5. O que muda no arquivo se a chamada for `MontarHorario(20)`?
6. Qual é o tipo de um método que só mostra linhas na tela?
7. `if (velocidade > 80)`: o que há de sujo nessa linha? Como fica limpa?
8. O que `int.TryParse("abc", out int numero)` responde? Quanto fica em `numero`?
9. Um arquivo tem 10 leituras, e 2 são inválidas. A média é a soma dividida por quanto?
10. Por que o relatório precisa dizer quantas linhas foram ignoradas?
