# Aula 3 — Do algoritmo ao programa: linguagens, .NET e Visual Studio

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Situação de aprendizagem 1 — Fechamento do turno na linha de estampagem

> A Metalúrgica Horizonte, as pessoas e os números deste material são **fictícios**, criados para fins didáticos.

**Nesta aula você vai:**

- entender o que é uma **linguagem de programação** e a diferença entre linguagem **compilada** e **interpretada**;
- conhecer o **.NET** e o **Visual Studio**;
- criar, compilar e executar o seu primeiro programa em **C#**;
- mostrar mensagens na tela com `Console.WriteLine`;
- encontrar e corrigir **erros de compilação**.

---

## 1. Retomando a Aula 2

Na Aula 2 você escreveu o fechamento do turno em **pseudocódigo**, no Bloco de Notas:

```text
algoritmo fechamento_do_turno
inicio
    leia pecas_produzidas
    leia pecas_refugadas
    pecas_boas <- pecas_produzidas - pecas_refugadas
    percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
    escreva pecas_boas
    escreva percentual_refugo
fim
```

O pseudocódigo é para **pessoas** lerem. O computador não entende "leia" nem "escreva". Para ele executar o algoritmo, é preciso escrever numa **linguagem de programação**. Hoje você começa pela parte mais simples: **escrever na tela**. Ler os números e fazer as contas fica para a Aula 4.

---

## 2. O que é uma linguagem de programação

Uma **linguagem de programação** é um jeito combinado de escrever instruções que o computador consegue executar. Ela tem dois princípios:

1. **Instruções precisas.** Cada comando faz uma coisa só, sempre do mesmo jeito. Igual à Aula 1: o computador não adivinha o que você quis dizer.
2. **Regras de escrita rígidas.** Cada sinal tem o seu lugar. No videogame, um golpe especial só sai se você apertar a sequência certa de botões; um botão trocado e o golpe não sai. No programa, um ponto e vírgula esquecido e o programa não roda.

Essas regras de escrita se chamam **sintaxe**.

---

## 3. Características de uma linguagem de programação

| Característica | O que quer dizer | No C# |
|---|---|---|
| Vocabulário pequeno | Poucos comandos, cada um com um sentido só. | `Console.WriteLine` escreve uma linha na tela. |
| Sintaxe rígida | Sinais obrigatórios, no lugar certo. | Texto entre aspas `" "`; a linha termina com `;`. |
| Maiúsculas fazem diferença | `A` e `a` são letras diferentes para o computador. | `Console` funciona; `console` dá erro. |
| Feita para pessoas lerem | O código é lido por outros programadores (e por você, depois). | Comentários com `//` explicam o código. |

---

## 4. Linguagem compilada e linguagem interpretada

O computador só executa instruções na **linguagem de máquina**, feita de números. Alguém precisa **traduzir** o que você escreveu. Existem dois jeitos principais:

| | Compilada | Interpretada |
|---|---|---|
| Como traduz | O **compilador** confere e traduz o código **todo, antes** de rodar. | O **interpretador** lê e executa **aos poucos, enquanto** o programa roda. |
| Parecido com | Um livro traduzido inteiro antes de ir para a gráfica. | Um intérprete traduzindo a entrevista do jogador, frase por frase, ao vivo. |
| Quando aparece o erro de escrita | **Antes** de rodar: o programa nem é gerado. | Só quando o programa chega na linha com erro. |
| Exemplos | C#, C, C++ | Python, JavaScript |

**O C# é compilado.** Quando você clica em **Executar**, o compilador confere o código inteiro. Se houver um erro de escrita, o programa não roda e o Visual Studio mostra onde está o erro. Isso é bom: o erro aparece na sua frente, não na frente do operador da fábrica.

> **Curiosidade:** no C#, a tradução acontece em duas etapas. O compilador gera um código intermediário, e o .NET termina a tradução na hora de executar. Para esta aula basta saber: o código C# é conferido inteiro antes de rodar.

---

## 5. C# e .NET

- **C#** (lê-se "cê-xarpe") é a linguagem que vamos usar no curso.
- **.NET** é a plataforma da Microsoft que compila e executa os programas em C#. É gratuita, de código aberto e funciona no Windows, no Linux e no macOS (Microsoft Learn, *Introdução ao .NET*).
- O **SDK do .NET** traz o compilador e o comando `dotnet`, usado no terminal. Nos computadores do laboratório está instalado o .NET 10.

---

## 6. IDE: o Visual Studio

Uma **IDE** (ambiente integrado de desenvolvimento) junta num só programa tudo o que o programador usa: o editor do código, o compilador, a execução e a lista de erros. A nossa IDE é o **Visual Studio Community**, a edição gratuita.

**Instalação e configuração.** No laboratório já está tudo instalado. Em casa, no instalador do Visual Studio, você marca a carga de trabalho de **desenvolvimento da área de trabalho do .NET**. Ao criar cada projeto, você escolhe a versão do .NET, no campo **Estrutura** (Guia do Visual Studio, seções 1 a 5).

**Recursos e interfaces.** As cinco áreas que você vai usar desde hoje:

![Tela do Visual Studio com as cinco áreas numeradas](../Ferramentas/img/vs_05_editor_hello_world.png)

| Nº | Área | Para que serve |
|---|---|---|
| 1 | Editor de código | Onde você escreve o programa. |
| 2 | Gerenciador de Soluções | Mostra o projeto e os arquivos, como o **Program.cs**. |
| 3 | Botão Executar (seta verde) | Compila e executa (atalho **F5**). |
| 4 | Indicador de problemas | Mostra se há erros no código. |
| 5 | Saída e Lista de Erros | Mensagens do Visual Studio e a lista dos erros, com a linha de cada um. |

O passo a passo completo, com as telas, está no **Guia do Visual Studio** (`../Ferramentas/Guia_Visual_Studio.pdf`).

---

## 7. O primeiro programa por dentro

Ao criar um projeto **Aplicativo do Console**, o Visual Studio já escreve um programa de uma linha:

```csharp
// See https://aka.ms/new-console-template for more information
Console.WriteLine("Hello, World!");
```

A primeira linha é um **comentário**: começa com `//` e o computador ignora. A segunda escreve `Hello, World!` ("Olá, mundo!") na tela. Vamos olhar cada pedaço:

| Pedaço | O que é |
|---|---|
| `Console` | O console: a janela de texto onde o programa escreve. |
| `.` | Liga o console ao comando dele. |
| `WriteLine` | "Escreva uma linha": mostra o texto e pula para a linha de baixo. |
| `( )` | Dentro dos parênteses vai o que deve ser escrito. |
| `"Hello, World!"` | O **texto**, sempre entre aspas. O que está entre as aspas aparece igual na tela, com acentos e espaços. |
| `;` | Fim da instrução. Toda instrução termina com ponto e vírgula. |

Duas regras importantes:

- **As linhas são executadas de cima para baixo**, na ordem em que estão. É a **sequência** da Aula 1.
- `Console.WriteLine();`, sem texto, escreve uma **linha em branco**.

> Os programas do curso começam direto pelas instruções, sem nada em volta. Esse estilo se chama **instruções de nível superior** e é o padrão do modelo de console desde o .NET 6 (Microsoft Learn).

---

## 8. Exemplos resolvidos: videogame e esporte

### Exemplo 1 — A tela inicial de um jogo

Projeto `Codigo_Fonte/Exemplo_TelaInicialJogo`. O código no Visual Studio:

![Código da tela inicial do jogo Corrida na Pista 3](img/exemplo_jogo_codigo.png)

E o que aparece ao executar:

![Console com a tela inicial do jogo](img/exemplo_jogo_execucao.png)

Repare: cada `Console.WriteLine` virou uma linha da tela, na mesma ordem. Os espaços antes de "CORRIDA NA PISTA 3" estão dentro das aspas, por isso aparecem.

### Exemplo 2 — A ficha do treino de futsal

Projeto `Codigo_Fonte/Exemplo_FichaTreino`:

```csharp
// Exemplo resolvido: a ficha do treino de futsal
// Console.WriteLine() sem texto deixa uma linha em branco.
Console.WriteLine("TREINO DE FUTSAL - QUARTA-FEIRA");
Console.WriteLine();
Console.WriteLine("1. Aquecimento: 10 minutos");
Console.WriteLine("2. Passes em dupla: 15 minutos");
Console.WriteLine("3. Chutes ao gol: 15 minutos");
Console.WriteLine("4. Jogo-treino: 20 minutos");
Console.WriteLine();
Console.WriteLine("Leve água e chegue 10 minutos antes!");
```

Resultado (saída real do programa):

```text
TREINO DE FUTSAL - QUARTA-FEIRA

1. Aquecimento: 10 minutos
2. Passes em dupla: 15 minutos
3. Chutes ao gol: 15 minutos
4. Jogo-treino: 20 minutos

Leve água e chegue 10 minutos antes!
```

---

## 9. Do pseudocódigo ao C#

Hoje você só usa o comando de **mostrar**. Ele vira assim em C#:

| Pseudocódigo (Aula 2) | C# (Aula 3) |
|---|---|
| `escreva "Bem-vindo(a)"` | `Console.WriteLine("Bem-vindo(a)");` |
| `// comentário` | `// comentário` (igual) |
| `leia ...` e `... <- conta` | Na Aula 4. |

Por isso, no desafio de hoje, você guarda o seu pseudocódigo da Aula 2 como **comentário** no fim do programa: ele é o plano da próxima aula.

---

## 10. Erros de compilação

Um **erro de compilação** é um erro de escrita que o compilador encontra antes de rodar. O Visual Studio mostra três avisos: o **sublinhado vermelho** no código, o **indicador** de erros embaixo do editor e a **Lista de Erros**, com o código do erro, a descrição e a **linha** (Guia do Visual Studio, seção 9).

| Código | Mensagem | O que aconteceu |
|---|---|---|
| CS1002 | `; esperado` | Faltou o ponto e vírgula. |
| CS1026 | `) esperado` | Faltou fechar o parêntese. |
| CS1010 | `Newline em constante` | Faltou fechar as aspas. |
| CS0117 | `"Console" não contém uma definição para "Writeline"` | Maiúscula ou minúscula errada no nome do comando. |
| CS0103 | `O nome "console" não existe no contexto atual` | `Console` com letra minúscula, ou texto sem aspas. |

Como corrigir, sem desespero:

1. Leia a mensagem e a **linha**.
2. Dê dois cliques no erro: o Visual Studio leva você até ele.
3. Corrija **um erro por vez** e salve. Às vezes um erro só gera várias mensagens.
4. Quando a lista ficar vazia, execute.

---

## 11. Boas práticas

- Dê ao projeto o nome pedido e salve na pasta do dia (`LOG\Aula03`).
- Escreva um comentário no começo dizendo o que o programa faz.
- Uma instrução por linha.
- Copie com cuidado: o que está entre aspas aparece **exatamente** igual na tela.
- Salve (**Ctrl + S**) antes de executar.

---

## 12. Onde isso aparece na indústria

Nas fábricas, muitos programas conversam com o operador por mensagens na tela: o que fazer, o que foi registrado, o que está errado. Uma mensagem clara, na ordem certa e sem erro de digitação faz diferença no chão de fábrica. E, como o C# é compilado, o erro de escrita aparece para o programador, antes de o programa chegar à linha de produção.

---

## 13. Resumo

- Uma linguagem de programação tem **instruções precisas** e **regras de escrita rígidas** (sintaxe).
- **Compilada:** o código todo é conferido e traduzido antes de rodar. **Interpretada:** traduzida aos poucos, enquanto roda. O **C# é compilado**.
- O **.NET** compila e executa os programas em C#. O **Visual Studio** é a nossa IDE.
- `Console.WriteLine("texto");` mostra uma linha na tela. As linhas rodam de cima para baixo.
- A **Lista de Erros** mostra o erro e a linha. Corrija um por vez.

---

## 14. Palavras novas

| Palavra | Significado |
|---|---|
| Linguagem de programação | Jeito combinado de escrever instruções que o computador executa. |
| Sintaxe | As regras de escrita da linguagem. |
| Compilador | Programa que confere e traduz o código todo antes de rodar. |
| Interpretador | Programa que traduz e executa o código aos poucos, enquanto roda. |
| .NET | Plataforma que compila e executa os programas em C#. |
| IDE | Ambiente integrado de desenvolvimento: editor, compilador e execução num só programa. |
| Projeto | A pasta com os arquivos de um programa (`.csproj` e `Program.cs`). |
| Console | A janela de texto onde o programa escreve. |
| Erro de compilação | Erro de escrita encontrado pelo compilador antes de rodar. |

---

## 15. Verifique o que aprendeu

Responda no caderno. A correção é feita com o docente.

1. Por que um programa em C# com um ponto e vírgula faltando não roda nem a primeira linha?
2. Qual é a diferença entre o Visual Studio e o C#?
3. Escreva o código que mostra, em duas linhas, o nome do seu time e a posição em que você joga.
4. O código `console.WriteLine("Oi");` dá erro. Por quê? Como fica certo?

---

## Para saber mais

- PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. Referência básica da UC (Plano de Curso, p. 31).
- MICROSOFT LEARN. *Introdução ao .NET*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/core/introduction>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Um tour pela linguagem C#*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/csharp/tour-of-csharp/overview>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *O modelo de aplicativo de console do C# gera instruções de nível superior*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/core/tutorials/top-level-templates>. Acesso em: 18 dez. 2026.
- MICROSOFT LEARN. *Console.WriteLine Método*. Disponível em: <https://learn.microsoft.com/pt-br/dotnet/api/system.console.writeline>. Acesso em: 18 dez. 2026.
- Guia do Visual Studio desta unidade: `../Ferramentas/Guia_Visual_Studio.pdf`.
