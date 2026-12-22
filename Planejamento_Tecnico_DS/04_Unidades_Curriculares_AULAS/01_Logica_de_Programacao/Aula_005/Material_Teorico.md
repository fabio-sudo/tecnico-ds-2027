# Aula 5 — Git local: versionando o trabalho

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Situação de aprendizagem 2 — Alerta de condição da prensa P-07 (início)

> A Metalúrgica Horizonte, as pessoas e os números deste material são **fictícios**, criados para fins didáticos.

**Nesta aula você vai:**

- entender **por que** os programadores guardam as versões do trabalho;
- conhecer a **evolução** do controle de versão, até o Git;
- usar os **seis comandos iniciais** do Git no Terminal: `init`, `status`, `add`, `config`, `commit` e `log`;
- colocar o seu programa da SA1 **sob controle de versão**;
- conhecer o desafio da **SA2**, a prensa P-07, e montar a tabela das faixas no papel.

Passo a passo com telas reais: `../Ferramentas/Guia_Git.pdf`.

---

## 1. Retomando a Aula 4

Na Aula 4 você entregou o programa do **fechamento do turno** (SA1). Ele lê os números da ficha, calcula os indicadores e mostra o resultado.

Agora imagine: amanhã você muda o programa para mostrar mais um indicador, erra uma conta e não lembra como estava antes. Ou o líder pergunta qual versão estava rodando na semana passada. Sem um registro das versões, não há como responder.

Hoje você aprende a ferramenta que resolve isso: o **Git**.

## 2. Por que guardar versões: o ponto de salvamento

Num jogo, antes da fase difícil, você **salva**. Se perder, volta ao ponto salvo, e não ao começo do jogo. Muitos jogos mostram a lista de salvamentos com a data e o lugar: "Fase 3 – Castelo, 22/12, 20:15".

O **controle de versão** faz o mesmo com o código:

| No jogo | No Git |
|---|---|
| Ponto de salvamento | **Commit**: uma versão gravada do projeto |
| Lista de salvamentos | **Histórico** (`git log`) |
| Nome do jogador no salvamento | **Autor** do commit |
| "Fase 3 – Castelo" | **Mensagem** do commit: diz o que foi feito |
| O cartão de memória | **Repositório**: onde as versões ficam guardadas |

A diferença: no jogo você salva para não perder o progresso. No trabalho, você grava versões para **não perder**, para **saber o que mudou** e para **mostrar quem fez o quê**.

## 3. A evolução do controle de versão

![Da cópia manual ao Git](img/evolucao_versionamento.png)

| Etapa | Como funciona | O problema |
|---|---|---|
| **Cópias manuais** | Copiar a pasta ou o arquivo com outro nome: `Program_final.cs`, `Program_final2.cs` | Ninguém sabe qual é a certa nem o que mudou de uma para outra |
| **Sistemas locais** | Um programa guarda as mudanças dos arquivos, no próprio computador | Só funciona para quem está naquele computador |
| **Sistemas centralizados** | Um **servidor** guarda o histórico; cada pessoa pega a versão atual e devolve as mudanças | Se o servidor sai do ar, ninguém grava versões; se ele se perde, o histórico vai junto |
| **Sistemas distribuídos** (Git) | **Cada computador** tem uma cópia completa do histórico e grava versões sozinho | — |

**De onde veio o Git.** Entre 1991 e 2002, as mudanças do núcleo (*kernel*) do Linux circulavam como arquivos compactados. Em 2002, o projeto passou a usar uma ferramenta comercial distribuída, o BitKeeper. Em **2005**, essa ferramenta deixou de ser gratuita para o projeto, e a comunidade do Linux, em especial Linus Torvalds, o criador do Linux, criou a sua própria: o **Git** (CHACON; STRAUB, *Pro Git*, cap. 1).

**Hoje você usa o Git local**: o repositório fica no seu computador. Guardar o repositório também num servidor na internet (GitHub) fica para outra aula.

## 4. As palavras do Git

| Palavra | O que é |
|---|---|
| **Repositório** | A pasta do projeto **com** o histórico. O histórico fica na pasta escondida `.git` |
| **Commit** | Uma versão gravada: a "foto" dos arquivos, com autor, data e mensagem |
| **Pasta de trabalho** | Os arquivos que você edita e salva |
| **Área de preparação** | Onde você separa o que vai entrar no próximo commit |
| **Histórico** | A lista dos commits, do mais novo para o mais antigo |
| **Código do commit** (*hash*) | Sequência de letras e números que identifica o commit, como `3e07225` |
| **Ramo** (*branch*) | A linha do histórico. Hoje você usa só uma, chamada `master` (ou `main`) |

![O ciclo: pasta de trabalho, área de preparação e repositório](img/ciclo_git.png)

O caminho de toda mudança é: você **salva** o arquivo na pasta de trabalho → `git add` leva a mudança para a **área de preparação** → `git commit` grava a versão no **repositório**.

## 5. Os seis comandos iniciais

Os comandos são digitados no **Terminal**, dentro da pasta do projeto (Guia do Git, seção 1).

| Comando | Para quê | Ementa |
|---|---|---|
| `git init` | Criar o repositório na pasta do projeto | 6.2.1 |
| `git add` | Preparar os arquivos para o commit | 6.2.2 |
| `git status` | Ver o estado dos arquivos | 6.2.3 |
| `git config` | Dizer o seu nome e o seu e-mail | 6.2.4 |
| `git commit` | Gravar uma versão com mensagem | 6.2.5 |
| `git log` | Ver o histórico | 6.2.6 |

### 5.1 `git init`: criar o repositório

```powershell
git init
```

Faça **uma vez por projeto**, na pasta do projeto. A resposta é `Initialized empty Git repository in ...` ("repositório vazio criado").

### 5.2 `git status`: ver o estado

```powershell
git status
```

Não muda nada, só mostra. Os arquivos podem estar em quatro situações:

| O que o `git status` mostra | Cor | Situação |
|---|---|---|
| `Untracked files` | Vermelho | Arquivo **novo**, que o Git ainda não acompanha |
| `Changes not staged for commit` · `modified` | Vermelho | Arquivo **modificado**, ainda não preparado |
| `Changes to be committed` · `new file` ou `modified` | Verde | Arquivo **preparado**: vai entrar no próximo commit |
| `nothing to commit, working tree clean` | — | **Tudo gravado**: não há mudança fora do último commit |

### 5.3 `git add`: preparar

```powershell
git add .
```

O ponto quer dizer "tudo o que mudou nesta pasta". Para um arquivo só: `git add Program.cs`. Quando dá certo, o `git add` não mostra nada.

### 5.4 `git config`: quem é você

```powershell
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
```

Todo commit guarda o nome e o e-mail do autor. Sem eles, o Git **recusa** o commit com a mensagem `Author identity unknown`.

**No laboratório, use sem `--global`.** O computador é compartilhado: com `--global`, o seu nome ficaria para o próximo aluno. Sem `--global`, vale só para este repositório. Por isso, repita o `git config` em cada projeto novo.

### 5.5 `git commit`: gravar a versão

```powershell
git commit -m "Primeira versão da ficha do jogador"
```

A resposta mostra o código do commit e o resumo, por exemplo `2 files changed, 18 insertions(+)` ("2 arquivos mudaram, 18 linhas entraram").

### 5.6 `git log`: ver o histórico

```powershell
git log
git log --oneline
```

O `git log` mostra cada commit com o código completo, o autor, a data e a mensagem. O `--oneline` mostra um commit por linha. Se a lista for grande e aparecer `:` no pé da tela, aperte **q** para sair.

## 6. O arquivo `.gitignore`

Ao executar o programa, o .NET cria as pastas `bin` e `obj`. O Visual Studio cria a pasta `.vs`. Elas são feitas de novo a cada compilação e **não entram** no repositório.

O arquivo `.gitignore` lista o que o Git deve ignorar. O .NET tem um pronto para C#:

```powershell
dotnet new gitignore
```

Resposta real: `O modelo "arquivo de dotnet gitignore" foi criado com êxito.` Faça **antes do primeiro `git add .`** e grave o `.gitignore` num commit.

## 7. Boas mensagens de commit

A mensagem é para **outra pessoa** (ou você, daqui a um mês) entender o que mudou sem abrir o código.

| Ruim | Por quê | Boa |
|---|---|---|
| `asdf` | Não diz nada | `Mostra o total de gols da partida` |
| `mudanças` | Toda versão tem mudanças | `Corrige a conta dos pontos: vitória vale 3` |
| `arrumei` | Arrumou o quê? | `Ignora as pastas bin e obj` |
| `versão final agora vai` | Diz o que você sente, não o que mudou | `Mostra as horas efetivas` |

**Regras simples:** comece com um **verbo** (mostra, corrige, acrescenta, troca); diga **o que** mudou; uma linha só.

**Quando fazer um commit?** A cada mudança pequena **que funciona**: compilou, executou e conferiu. Um commit por etapa do trabalho.

### Exemplo resolvido — O placar do futsal

Projeto `Codigo_Fonte/Exemplo_PlacarFutsal`, um repositório pronto com três commits. A versão atual do `Program.cs`:

```csharp
// Exemplo resolvido: o placar do futsal, versionado com Git
string timeA = "Azul";
string timeB = "Verde";
int golsA = 2;
int golsB = 1;

Console.WriteLine($"{timeA} {golsA} x {golsB} {timeB}");

int totalGols = golsA + golsB;
Console.WriteLine($"Total de gols: {totalGols}");

const int MinutosDeJogo = 40;
Console.WriteLine($"Tempo de jogo: {MinutosDeJogo} minutos");
```

O histórico (saída real do `git log --oneline` neste repositório):

```text
afc850a Mostra o tempo de jogo
10566ad Mostra o total de gols da partida
8b929ee Primeira versão do placar
```

Repare:

- **três commits, três etapas**: primeiro o placar, depois o total de gols, depois o tempo de jogo;
- cada mensagem começa com um verbo e diz **o que** mudou;
- o mais novo fica **em cima**;
- o `git log` completo mostra a autora (Carla Mendes, fictícia) e a data de cada versão;
- o `git status` responde `nothing to commit, working tree clean`: tudo está gravado.

Execução (saída real):

```text
Azul 2 x 1 Verde
Total de gols: 3
Tempo de jogo: 40 minutos
```

## 8. O Git no Visual Studio

Quando a pasta da solução tem um repositório, o Visual Studio mostra na **barra de status**, embaixo à direita, o número de commits e o ramo (`master`). O lápis abre a janela **Alterações do Git**. No Visual Studio, *commit* aparece traduzido como **confirmação** (Guia do Git, seção 13).

Nesta UC, os comandos são digitados no **Terminal**: assim você vê cada passo. O Visual Studio serve para **conferir**.

## 9. Erros comuns

Mensagens reais do Git 2.51 para Windows (conferidas em 22/12/2026):

| Mensagem | O que aconteceu | Como resolver |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories): .git` | O Terminal não está na pasta do projeto, ou faltou o `git init` | Confira o caminho no início da linha; use `cd` |
| `Author identity unknown` | Faltou o `git config` neste repositório | Os dois `git config`, depois o commit de novo |
| `no changes added to commit` | Faltou o `git add` | `git add .` e o commit de novo |
| `nothing to commit, working tree clean` | Não há mudança: o arquivo não foi salvo, ou já está gravado | Salve (Ctrl+S) e rode `git status` |
| `bin/` e `obj/` em `Untracked files` | Falta o `.gitignore` | `dotnet new gitignore` |

## 10. A SA2: o alerta da prensa P-07

Hoje começa a segunda situação de aprendizagem. Ela vai da Aula 5 à Aula 8.

**A situação.** A prensa hidráulica **P-07** da Metalúrgica Horizonte tem dois sensores: **temperatura do óleo** (°C) e **vibração** (mm/s). A manutenção definiu três faixas:

| Faixa | Quando |
|---|---|
| **CRÍTICO** | temperatura **maior ou igual a 85 °C** **ou** vibração **maior ou igual a 11 mm/s** |
| **ATENÇÃO** | temperatura **maior ou igual a 70 °C** **ou** vibração **maior ou igual a 7 mm/s** |
| **NORMAL** | nos demais casos |

> Esses limites foram criados **para esta situação didática**. Não são norma técnica.

Os operadores consultam uma tabela impressa e já interpretaram leituras de forma errada, o que causou uma **parada não programada** da linha.

**O desafio** (LOG-SA2, seção 10): elaborar o algoritmo e o fluxograma da classificação e implementar um programa que leia as duas leituras, recuse valores inválidos e informe a faixa. Há também uma versão antiga do programa que classifica errado alguns valores: você vai encontrar o defeito com o depurador. **Todo o trabalho fica num repositório Git**, com um commit por etapa.

| Aula | O que acontece na SA2 |
|---|---|
| 5 (hoje) | O Git; a SA1 sob controle de versão; a tabela das faixas no papel |
| 6 | Decisões em C# (`if`/`else`) e operadores lógicos; a tabela-verdade |
| 7 | Decisões encadeadas, teste de mesa e depurador |
| 8 | Entrega: o classificador da P-07, com o histórico de commits |

## 11. Tomar decisões: perguntas de sim ou não

Para classificar uma leitura, o programa precisa **decidir**. Uma decisão é uma **pergunta de sim ou não**. A resposta escolhe o caminho.

### Exemplo — A barra de energia no jogo

Num jogo, a energia vai de 0 a 100. O jogo mostra:

- **FIM DE JOGO**, quando a energia é **menor ou igual a 0**;
- **PERIGO** (barra vermelha), quando a energia é **menor ou igual a 25**;
- **OK** (barra verde), nos demais casos.

O jogo faz as perguntas **nesta ordem**:

1. A energia é menor ou igual a 0? **Sim** → FIM DE JOGO. **Não** → vá para a pergunta 2.
2. A energia é menor ou igual a 25? **Sim** → PERIGO. **Não** → OK.

| Energia | Pergunta 1 (≤ 0?) | Pergunta 2 (≤ 25?) | Resultado |
|---|---|---|---|
| 80 | Não | Não | OK |
| 25 | Não | **Sim** | PERIGO (25 é "menor ou igual") |
| 0 | **Sim** | — | FIM DE JOGO |

**Por que a ordem importa?** A energia 0 também é "menor ou igual a 25". Se o jogo perguntasse primeiro "≤ 25?", ele mostraria PERIGO quando o jogo já acabou. A pergunta da situação **mais grave** vem primeiro.

**Cuidado com o limite.** "Maior ou igual a 85" **inclui** o 85. "Maior que 85" **não inclui**. É no valor exato do limite que mais acontecem erros.

Na Aula 6, essas perguntas viram código C# com `if` e `else`. Hoje, elas ficam no papel.

## 12. Os tipos de dados da SA2

| Dado | Exemplo | Tipo em C# | Por quê |
|---|---|---|---|
| Temperatura do óleo | 72,5 °C | `double` | Tem casas decimais |
| Vibração | 6,8 mm/s | `double` | Tem casas decimais |
| Faixa | "ATENÇÃO" | `string` | É um texto |

Lembre da Aula 4: no código, o decimal se escreve com **ponto** (`72.5`).

## 13. Onde isso aparece na indústria

Nas empresas, o código dos sistemas fica num repositório com histórico. Quando um programa da fábrica para de funcionar depois de uma mudança, a equipe consulta o histórico para ver **o que mudou, quando e quem mudou**, e pode voltar à versão anterior. Mensagens claras e commits pequenos tornam essa busca rápida. Num programa que classifica o estado de uma máquina, como o da P-07, isso importa ainda mais: uma versão errada pode esconder um alerta.

## 14. Resumo

- **Controle de versão** guarda as versões do projeto, como os pontos de salvamento de um jogo.
- **Evolução**: cópias manuais → sistemas locais → centralizados → **distribuídos** (Git, 2005).
- **Repositório**: a pasta do projeto com o histórico (pasta `.git`).
- **Ciclo**: salvar → `git add` → `git commit`. Confira com `git status` e `git log`.
- **`git config`** sem `--global` no laboratório, em cada projeto.
- **`.gitignore`**: `dotnet new gitignore`, antes do primeiro `git add .`.
- **Mensagem**: verbo + o que mudou, uma linha.
- **SA2**: classificar as leituras da P-07 em CRÍTICO, ATENÇÃO ou NORMAL. A decisão é uma sequência de perguntas de sim ou não, da situação mais grave para a menos grave.

## 15. Palavras novas

| Palavra | Significado |
|---|---|
| Controle de versão | Registro organizado das versões de um projeto |
| Git | Sistema de controle de versão distribuído, criado em 2005 |
| Repositório | Pasta do projeto com o histórico das versões |
| Commit | Versão gravada, com autor, data e mensagem |
| Área de preparação | Onde ficam as mudanças que vão entrar no próximo commit |
| Histórico | Lista dos commits do projeto |
| Ramo (*branch*) | Linha do histórico; hoje só a `master` |
| `.gitignore` | Arquivo que lista o que o Git deve ignorar |
| Terminal | Janela onde se digitam comandos |
| Decisão | Pergunta de sim ou não que escolhe o caminho do algoritmo |
| Valor-limite | O valor exato onde a regra muda, como 70 ou 85 |

## 16. Verifique o que aprendeu

Responda no caderno. A correção é feita com o docente.

1. Qual a diferença entre um sistema de controle de versão **centralizado** e um **distribuído**?
2. Coloque na ordem certa, para o **primeiro** commit de um projeto novo: `git commit -m "..."`, `git init`, `git add .`, `git config user.name "..."`.
3. O `git status` mostra `modified: Program.cs` em vermelho. O que falta para esse arquivo entrar no próximo commit?
4. Por que, no laboratório, o `git config` é feito sem `--global`?
5. A mensagem `mudanças` é boa? Escreva uma melhor para um commit que acrescentou a linha do saldo de gols.
6. Na barra de energia, qual o resultado para energia 26? E para 25?

## Para saber mais

- CHACON, Scott; STRAUB, Ben. *Pro Git*. 2. ed. Versão em português. Capítulo 1, *Sobre Controle de Versão* e *Uma Breve História do Git*. Disponível em: <https://git-scm.com/book/pt-br/v2/Primeiros-Passos-Sobre-Controle-de-Vers%C3%A3o>. Acesso em: 22 dez. 2026.
- CHACON, Scott; STRAUB, Ben. *Pro Git*. Capítulo 2, *Gravando Alterações no Repositório*. Disponível em: <https://git-scm.com/book/pt-br/v2/Fundamentos-do-Git-Gravando-Altera%C3%A7%C3%B5es-no-Reposit%C3%B3rio>. Acesso em: 22 dez. 2026.
- CHACON, Scott; STRAUB, Ben. *Pro Git*. Capítulo 2, *Visualizando o Histórico de Commits*. Disponível em: <https://git-scm.com/book/pt-br/v2/Fundamentos-do-Git-Visualizando-o-Hist%C3%B3rico-de-Commits>. Acesso em: 22 dez. 2026.
- MICROSOFT LEARN. *Sobre o Git no Visual Studio*. Disponível em: <https://learn.microsoft.com/pt-br/visualstudio/version-control/git-with-visual-studio>. Acesso em: 22 dez. 2026.
- PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. Referência básica da UC (Plano de Curso, p. 31): tomada de decisão.
- Guia do Git desta unidade: `../Ferramentas/Guia_Git.pdf`.
