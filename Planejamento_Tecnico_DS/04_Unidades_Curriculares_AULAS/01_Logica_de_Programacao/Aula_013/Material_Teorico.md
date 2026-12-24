# Aula 13 — Material teórico: os dados vêm de um arquivo

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 23/12/2026. As telas do console são as saídas reais.

## 1. Retomada

Na Aula 12, o Monitor de Turno mostrou a tabela das três prensas. Mas as 12 temperaturas estavam **escritas no código**. Para testar o turno B, você precisou abrir o Visual Studio e trocar os números um por um.

A supervisão não faz isso. O turno muda, e o programa tem de continuar o mesmo.

Na fábrica, um equipamento chamado **coletor** anota as leituras de cada prensa, de hora em hora, e grava tudo num **arquivo**. Hoje você vai aprender:

- a ler um arquivo de texto: **cada linha vira um lugar do vetor**;
- a cortar uma linha em **campos**;
- a transformar o texto em número, com cuidado com o **ponto**;
- a perguntar se o arquivo **existe**, antes de ler;
- a usar uma peça de programa feita por outra pessoa: um **pacote**.

No fim, a opção 4 do seu Monitor mostra a tabela do arquivo do coletor.

## 2. Os dados dentro do código

O elenco do time (fictício) está escrito no programa:

```csharp
string[] nomes = { "Ana", "Bia", "Caio", "Duda" };
int[] camisas = { 10, 4, 8, 11 };
int[] gols = { 7, 3, 5, 9 };
```

Funciona. Mas, a cada jogo, alguém precisa abrir o código, trocar os números e gravar de novo. E quem atualiza o placar nem sempre sabe programar.

É como um videogame. O jogo não muda quando você salva a partida: o que muda é o **arquivo salvo**. O programa é um; os dados são outros.

## 3. O arquivo CSV por dentro

**CSV** é um arquivo de texto simples, com uma informação por linha. Dá para abrir no Bloco de Notas:

<img src="img/csv_bloco_de_notas.png" alt="O arquivo leituras_turno.csv aberto no Bloco de Notas: um cabeçalho e 12 linhas, com os campos separados por ponto e vírgula" width="300">

| Parte | O que é | No arquivo acima |
|---|---|---|
| Cabeçalho | A primeira linha. Diz o nome de cada campo | `maquina;hora;temperatura;vibracao` |
| Linha de dados | Uma leitura completa | `P-07;3;91.0;11.6` |
| Campo | Cada pedaço da linha | `P-07`, `3`, `91.0` e `11.6` |
| Separador | O sinal que divide os campos | `;` (ponto e vírgula) |

- A sigla vem do inglês *comma-separated values*: "valores separados por vírgula". No Brasil, a vírgula já é usada nas casas decimais. Por isso, é comum o separador ser o **ponto e vírgula**.
- No arquivo, a temperatura está com **ponto**: `91.0`. Guarde isso: vai dar trabalho na seção 7.

O Excel também abre o CSV e coloca cada campo numa coluna:

<img src="img/csv_excel.png" alt="O mesmo arquivo aberto no Excel, com cada campo numa coluna" width="400">

> **Feche o Excel antes de executar o programa.** Enquanto uma planilha está aberta, o Excel pode não deixar outro programa ler o arquivo. Para só olhar, prefira o Bloco de Notas.

## 4. Ler: cada linha vira um lugar do vetor

```csharp
string[] linhas = File.ReadAllLines("elenco.csv");
```

`File.ReadAllLines` abre o arquivo, lê **todas as linhas** e devolve um **vetor de textos**.

<img src="img/arquivo_vira_vetor.png" alt="As cinco linhas do arquivo elenco.csv viram os lugares 0 a 4 do vetor linhas. O lugar 0 guarda o cabeçalho" width="430">

### Exemplo resolvido — Ler o elenco (projeto `Codigo_Fonte/Exemplo_LerArquivo`)

```csharp
string[] linhas = File.ReadAllLines("elenco.csv");

Console.WriteLine($"O arquivo tem {linhas.Length} linhas.");

for (int i = 0; i < linhas.Length; i++)
{
    Console.WriteLine($"linhas[{i}]: {linhas[i]}");
}
```

#### Execução real

```text
O arquivo tem 5 linhas.
linhas[0]: nome;camisa;gols
linhas[1]: Ana;10;7
linhas[2]: Bia;4;3
linhas[3]: Caio;8;5
linhas[4]: Duda;11;9
```

- O programa não sabe quantas linhas o arquivo tem. Quem diz é `linhas.Length`, que você já usou nos vetores da Aula 11.
- `linhas[0]` é o **cabeçalho**. Ele não é uma pessoa do elenco.
- São 5 linhas, mas 4 pessoas: `linhas.Length - 1`.

## 5. Cortar a linha em campos

`linhas[1]` é um texto só: `Ana;10;7`. O **`Split`** corta esse texto no ponto e vírgula. Cada pedaço vira um lugar de outro vetor.

```csharp
string[] campos = linhas[1].Split(';');
```

<img src="img/split_campos.png" alt="O texto Ana;10;7 é cortado nos dois pontos e vírgulas e vira o vetor campos: Ana no lugar 0, 10 no lugar 1 e 7 no lugar 2" width="430">

| No programa | O que é |
|---|---|
| `linhas[1]` | A linha inteira: `Ana;10;7` |
| `campos[0]` | `Ana` |
| `campos[1]` | `10` |
| `campos[2]` | `7` |
| `campos[3]` | Não existe: o programa para com a `IndexOutOfRangeException` |

O sinal do corte fica entre **aspas simples**: `';'`. Aspas simples servem para **um** sinal só.

**`linhas` é a folha inteira. `campos` é uma linha dela, cortada.** São dois vetores.

## 6. O campo é texto: converter antes da conta

Os três pedaços são **texto**, mesmo o `10` e o `7`. É igual ao que você digita no teclado: o programa recebe texto. Por isso a mesma conversão resolve.

### Exemplo resolvido — O elenco com o total (projeto `Codigo_Fonte/Exemplo_SepararCampos`)

![O programa Exemplo_SepararCampos no Visual Studio](img/vs_separar_campos.png)

#### Execução real

```text
Ana, camisa 10: 7 gols
Bia, camisa 4: 3 gols
Caio, camisa 8: 5 gols
Duda, camisa 11: 9 gols
Total: 24 gols
```

Três pontos para observar:

1. **O laço começa na 1**, e não na 0. A linha 0 é o cabeçalho.
2. **O nome fica como texto.** Só se converte o que entra em conta.
3. **Nenhum nome e nenhum número do elenco está no código.** Com outro `elenco.csv`, de duas jogadoras, o mesmo programa mostra:

```text
Eva, camisa 7: 12 gols
Rui, camisa 9: 8 gols
Total: 20 gols
```

## 7. O ponto que vira outro número

O relógio da pessoa que corre grava os quilômetros com **ponto**: `5.2`. O Windows em português usa **vírgula**. O que acontece na conversão?

### Exemplo resolvido — Os quilômetros do treino (projeto `Codigo_Fonte/Exemplo_PontoOuVirgula`)

```csharp
double errado = Convert.ToDouble(campos[1]);
double certo = Convert.ToDouble(campos[1], CultureInfo.InvariantCulture);
```

```text
Dia 1: no arquivo está 5.2. Errado: 52,0 km. Certo: 5,2 km.
Dia 2: no arquivo está 4.8. Errado: 48,0 km. Certo: 4,8 km.
Dia 3: no arquivo está 6.5. Errado: 65,0 km. Certo: 6,5 km.
```

**O programa não parou nem avisou.** Ele só fez a conta errada. No Brasil, o ponto separa os milhares, como em 1.500. Então o programa ignora o ponto, e `5.2` vira 52.

| O que escrever | O que significa |
|---|---|
| `using System.Globalization;` | "Vou usar as regras de escrita de cada país". Fica no **começo** do programa, depois dos comentários e antes do resto |
| `CultureInfo.InvariantCulture` | "Leia com a regra que não muda de país: a casa decimal é o **ponto**" |

**Quando usar cada uma:**

| De onde vem o número | Casa decimal | Conversão |
|---|---|---|
| Do teclado, digitado por uma pessoa | Vírgula: `72,5` | `Convert.ToDouble(Console.ReadLine())` |
| Do arquivo, gravado por uma máquina | Ponto: `72.5` | `Convert.ToDouble(campos[2], CultureInfo.InvariantCulture)` |

Na tela, a resposta continua aparecendo com vírgula. Só a **leitura** do arquivo muda.

## 8. Onde o programa procura o arquivo

Quando você executa no Visual Studio, o programa pronto fica em outra pasta: `bin\Debug\net10.0`. É **lá** que ele procura o arquivo.

<img src="img/onde_fica_o_arquivo.png" alt="A pasta do projeto, com Program.cs e elenco.csv, e a pasta bin, Debug, net10.0, com o programa pronto e a cópia do elenco.csv. A seta diz Copiar sempre" width="430">

Você guarda o CSV na **pasta do projeto** e pede ao Visual Studio que faça a cópia:

1. Coloque o arquivo na mesma pasta do `Program.cs`. Ele aparece no Gerenciador de Soluções.
2. Clique uma vez no arquivo.
3. Na janela **Propriedades** (F4), em **Copiar para Diretório de Saída**, escolha **Copiar sempre**.

A cada execução, o Visual Studio leva a versão mais nova para o lugar certo. O passo a passo, com telas, está no Guia do Visual Studio, seção 18.

## 9. O arquivo pode faltar

O coletor pode estar desligado. Alguém pode ter mudado o nome do arquivo. Sem o arquivo, a leitura para o programa no meio:

![O Visual Studio parado na linha 4, com a FileNotFoundException. O programa procurou elenco.cvs, e o arquivo se chama elenco.csv](../Ferramentas/img/vs_21_arquivo_nao_encontrado.png)

`FileNotFoundException` quer dizer "arquivo não encontrado". A mensagem mostra a **pasta** e o **nome** que o programa procurou. Aqui, o nome foi escrito com as letras trocadas: `.cvs` no lugar de `.csv`.

O programa de quem trabalha não pode parar assim. Antes de ler, **pergunte**:

### Exemplo resolvido — O arquivo que falta (projeto `Codigo_Fonte/Exemplo_ArquivoQueFalta`)

```csharp
string arquivo = "campeonato.csv";

if (File.Exists(arquivo))
{
    string[] linhas = File.ReadAllLines(arquivo);
    Console.WriteLine($"{linhas.Length} linhas lidas.");
}
else
{
    Console.WriteLine($"Arquivo {arquivo} não encontrado. Confira o nome e a pasta.");
}
```

```text
Arquivo campeonato.csv não encontrado. Confira o nome e a pasta.
```

- `File.Exists` responde `true` ou `false`. Por isso cabe dentro do `if`.
- A **leitura fica dentro do `if`**. Se ficar antes, a pergunta chega tarde demais.
- O nome do arquivo está numa variável. Assim ele é escrito uma vez só.
- A mensagem diz **o que** aconteceu e **o que fazer**.

## 10. Do arquivo para a matriz: os passos do grupo

Este exemplo junta tudo e serve de **modelo para o desafio de hoje**. É o mesmo grupo da Aula 12, agora com os passos lidos do arquivo do relógio.

```text
pessoa;dia;passos
Ana;1;6000
Bia;1;10200
Leo;1;3000
Ana;2;9500
Bia;2;7800
```

São as primeiras linhas de `passos.csv`. O arquivo tem 13: o cabeçalho e 12 leituras.

**Cada linha precisa achar o seu lugar na tabela.** São duas perguntas:

<img src="img/de_quem_e_a_linha.png" alt="A linha 5 do arquivo, Bia;2;7800. O nome Bia está no lugar 1 do vetor nomes: é a linha 1 da matriz. O dia 2 fica na coluna 1. O valor 7800 vai para passos, linha 1, coluna 1" width="430">

| Pergunta | Como responder |
|---|---|
| Qual é a **linha** da matriz? | Procurar o nome no vetor `nomes`. Onde achar, é a linha |
| Qual é a **coluna** da matriz? | O dia menos 1. O dia 1 fica na coluna 0 |

### Exemplo resolvido — Os passos do arquivo (projeto `Codigo_Fonte/Exemplo_PassosDoArquivo`)

```csharp
string[] nomes = { "Ana", "Bia", "Leo" };
int pessoas = 3;
int dias = 4;
int[,] passos = new int[pessoas, dias];   // vazia: os valores vêm do arquivo

string[] linhas = File.ReadAllLines("passos.csv");

for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
{
    string[] campos = linhas[i].Split(';');
    int dia = Convert.ToInt32(campos[1]);
    int valor = Convert.ToInt32(campos[2]);

    for (int pessoa = 0; pessoa < pessoas; pessoa++)   // de quem é esta linha?
    {
        if (nomes[pessoa] == campos[0])
        {
            passos[pessoa, dia - 1] = valor;
        }
    }
}
```

Daqui para baixo, o programa é o da Aula 12. **A tabela não sabe de onde vieram os números.**

#### Execução real

```text
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000   8100   3900    5000     1
```

#### Os três momentos do programa

![O fluxograma: perguntar se o arquivo existe; se não, avisar; se sim, ler as linhas e, para cada uma, cortar, converter, achar a pessoa e guardar; no fim, mostrar a tabela](img/exemplo_ler_passos_diagrama.png)

O fluxograma já inclui a pergunta da seção 9. No desafio, você vai acrescentar essa pergunta ao seu Monitor.

> **Por que procurar o nome, se o arquivo está em ordem?** Porque a ordem pode mudar. Se o coletor gravar a Bia antes da Ana, o programa que procura o nome continua certo. O que só conta as linhas troca os valores, sem avisar.

## 11. O arquivo do coletor

**O pedido.** A supervisão quer ver a tabela de **qualquer turno**, sem mexer no programa. O coletor grava o arquivo `leituras_turno.csv`, com 12 leituras: três prensas, quatro horas.

#### A tela esperada (execução real)

```text
Arquivo leituras_turno.csv: 12 leituras.
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5    91,0    64,5    74,0        2
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       2       0   Total: 5
```

#### Quando o arquivo falta (execução real)

```text
Arquivo leituras_turno.csv não encontrado. Confira se o coletor gravou o arquivo.
```

| O que | Decisão |
|---|---|
| Campos | `maquina;hora;temperatura;vibracao` |
| O que usamos hoje | A máquina, a hora e a temperatura. A vibração está no arquivo, mas ainda não entra na tabela |
| Conversão | A hora vira `int`. A temperatura vira `double`, com `CultureInfo.InvariantCulture` |
| Quando o arquivo é lido | Cada vez que a pessoa escolhe a opção 4. Se o coletor gravar um arquivo novo, a tabela muda |
| Se o arquivo faltar | O programa avisa e **volta ao menu**. As opções 1, 2 e 3 continuam funcionando |

## 12. Uma peça feita por outra pessoa: o pacote

Ninguém escreve tudo do zero. Quando você usa no seu programa uma peça feita por outra pessoa, o seu programa passa a **depender** dela. Ela é uma **dependência**.

No C\#, essas peças são distribuídas em **pacotes**, pelo **NuGet**. É como um acessório de videogame feito por outra empresa: você instala, usa e precisa saber qual **versão** serve no seu aparelho.

O docente vai mostrar um exemplo. O site do campeonato (fictício) pede o placar num formato chamado **JSON**. O pacote `Newtonsoft.Json` já faz isso:

![O programa usa Newtonsoft.Json e duas linhas com JsonConvert.SerializeObject](img/vs_pacote_codigo.png)

```text
["Bia","Leo"]
[[300,450,200],[250,500,400]]
```

O pacote fica **registrado** no arquivo do projeto, o `.csproj`:

![A linha PackageReference, com o nome Newtonsoft.Json e a versão 13.0.4, no arquivo do projeto](../Ferramentas/img/vs_24_pacote_no_csproj.png)

Em outro computador, o Visual Studio lê essa linha e baixa a mesma versão.

**Quatro perguntas antes de usar um pacote:**

| Pergunta | No exemplo |
|---|---|
| O que ele faz? Eu preciso mesmo dele? | Transforma dados em texto JSON |
| Quem fez? | James Newton-King |
| Qual é a versão? | 13.0.4 |
| Qual é a licença? Posso usar? | MIT: pode usar, copiar e modificar, mantendo o aviso de autoria |

O pacote é uma demonstração. **O seu Monitor de Turno não precisa dele.** O .NET também tem um jeito próprio de criar JSON, sem pacote.

## 13. Cuidar dos dados

O arquivo do coletor é o registro do que aconteceu no turno. Outras pessoas decidem com base nele.

- **Não se muda o arquivo original para o alerta sumir.** Se a leitura de 91,0 °C parecer errada, o certo é avisar e investigar. Um número trocado pode esconder uma falha da máquina e colocar pessoas em risco.
- **Para testar, use uma cópia.** É o que você vai fazer com o turno B.
- **Dado de pessoa pede mais cuidado.** Passos, altura e nome dizem algo sobre alguém. Peça só o que o programa precisa e não espalhe o arquivo. Nesta aula, todas as pessoas são inventadas.
- **Respeite quem fez a peça.** Usar um pacote é permitido; dizer que você o escreveu, não.

## 14. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| O programa para com `FileNotFoundException` (teste real) | O nome está errado, ou o arquivo não foi copiado | Compare o nome da mensagem com o do Gerenciador de Soluções. Confira o **Copiar sempre** |
| O programa para com `FormatException` e a mensagem `The input string 'fase' was not in a correct format.` (teste real) | O laço começou na 0 e tentou converter o cabeçalho | `int i = 1;` |
| `FormatException` com `'61.0'` (teste real) | O campo errado foi convertido: a temperatura no lugar da hora | Conte os campos a partir do 0 |
| Temperaturas de 610,0 e 12 alertas (teste real) | Falta o `CultureInfo.InvariantCulture` | Acrescente na conversão da temperatura |
| `IndexOutOfRangeException` na linha do campo (teste real) | O `Split` cortou com o sinal errado, ou há uma linha em branco no fim do arquivo | `Split(';')`. Apague a linha em branco do arquivo |
| `IndexOutOfRangeException` na matriz (teste real) | Faltou o `- 1`: a hora 4 foi para a coluna 4 | `tabela[maquina, hora - 1]` |
| A linha de uma prensa só com 0,0 (teste real) | O nome no arquivo é diferente: `P09` e `P-09` | Os dois nomes precisam ser iguais, letra por letra |
| `CS0103`, "O nome "CultureInfo" não existe no contexto atual" (teste real) | Falta o `using` | `using System.Globalization;` no começo |
| `CS1529`, "Uma cláusula using deve preceder..." (teste real) | O `using` ficou depois de um comando | Leve para cima, logo depois dos comentários |
| `CS0029`, "Não é possível converter implicitamente tipo "string" em "double"" (teste real) | O campo é texto e não foi convertido | `Convert.ToDouble(...)` |
| O programa para com `IOException` e a mensagem `...being used by another process` (teste real) | O arquivo está aberto no Excel | Feche o Excel |

## 15. Onde isso aparece na indústria

- **Coletores e sensores** gravam arquivos de texto há décadas, porque qualquer sistema consegue ler.
- **Troca entre sistemas:** o sistema da fábrica exporta um CSV, e o da contabilidade importa.
- **Planilhas e Power BI:** os dois leem CSV e enfrentam o mesmo problema do ponto e da vírgula.
- **Dependências:** nas empresas, há uma lista dos pacotes permitidos, com a versão e a licença de cada um. Um pacote desatualizado pode ter uma falha de segurança.

## 16. Resumo e palavras novas

- O programa é um; os **dados** são outros. Turno novo, arquivo novo, mesmo programa.
- `File.ReadAllLines("nome.csv")`: cada linha vira um lugar do vetor.
- `linhas[i].Split(';')`: cada campo vira um lugar de outro vetor.
- A **linha 0 é o cabeçalho**. O laço começa na 1.
- O campo é **texto** até ser convertido.
- Número com ponto: `CultureInfo.InvariantCulture`, com `using System.Globalization;`.
- Antes de ler: `File.Exists`.
- No Visual Studio, o arquivo fica no projeto, com **Copiar sempre**.
- Pacote é uma **dependência**: nome, versão, licença e um registro no `.csproj`.

| Palavra | O que é |
|---|---|
| Arquivo CSV | Um texto com uma informação por linha e os campos separados por um sinal |
| Cabeçalho | A primeira linha, com o nome dos campos |
| Campo | Cada pedaço da linha |
| Separador | O sinal entre os campos. Aqui, o ponto e vírgula |
| Cultura | O jeito de cada país escrever números e datas |
| `using` | A linha que avisa quais ferramentas o programa vai usar |
| Dependência | Uma peça feita por outra pessoa, da qual o seu programa precisa |
| Pacote | O jeito de distribuir essa peça. No .NET, pelo NuGet |

## 17. Verifique o que aprendeu

O arquivo `frutas.csv` tem estas três linhas:

```text
fruta;quantidade;preco
banana;12;4.50
uva;3;9.90
```

```csharp
string[] linhas = File.ReadAllLines("frutas.csv");
string[] campos = linhas[2].Split(';');
```

1. Quanto vale `linhas.Length`? Quantas frutas há no arquivo?
2. O que há em `campos[0]`? E em `campos[2]`?
3. O que aparece com `Console.WriteLine(campos[1] + 1);`? E com `Console.WriteLine(Convert.ToInt32(campos[1]) + 1);`?
4. Num Windows em português, quanto vale `Convert.ToDouble(campos[2])`? O que falta?
5. O que acontece com `Console.WriteLine(campos[3]);`?
6. Por que o laço que percorre as linhas começa na 1?
7. `File.Exists("legumes.csv")` responde o quê, se esse arquivo não existe?
8. O arquivo está na pasta do projeto, e mesmo assim aparece a `FileNotFoundException`. O que você confere primeiro?
9. O que o `.csproj` guarda sobre um pacote?
10. Uma leitura do coletor parece errada. Você corrige o número no arquivo original? Por quê?
