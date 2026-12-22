# Aula 3 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA1 — Fechamento do turno na linha de estampagem**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula03` e salve nela todos os projetos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Fixação: compilada ou interpretada? | Individual, no papel | 8 min | E2 |
| AT02 | Prática guiada: meu primeiro projeto no Visual Studio | Individual, no computador | 20 min | E3 |
| AT03 | O placar do jogo | Individual, no Visual Studio | 15 min | E4 |
| AT04 | Caça aos erros: o aviso da linha de estampagem | Dupla, no Visual Studio | 15 min | E5 |
| AT05 | **Desafio profissional:** a tela de boas-vindas do fechamento do turno | Individual, no Visual Studio | 40 min | E6 |
| AT06 | Complementar: o placar pelo terminal | Individual, no Terminal | 15 min | Para quem terminar a AT05 |
| AT07 | Apoio: boas-vindas com lacunas | Individual, com o docente | 40 min | No lugar da AT05, por indicação do docente |

**Projetos prontos** (pasta `Codigo_Fonte`, entregue pelo docente):

- `Exemplo_TelaInicialJogo`: exemplo resolvido, a tela inicial de um jogo;
- `AT04_CacaAosErros`: programa com 3 erros, para a AT04;
- `AT07_BoasVindas_Lacunas`: programa com lacunas, para a AT07.

Como usar o Visual Studio: `../../Ferramentas/Guia_Visual_Studio.pdf`. Seções mais usadas hoje: 2 a 5 (criar o projeto), 7 (executar), 9 (erros), 10 (abrir um projeto pronto) e 11 (terminal).

---

## AT01 — Fixação: compilada ou interpretada?

- **Contextualização:** antes de escrever o primeiro programa, é preciso entender como o computador transforma o texto que você escreve em algo que ele executa.
- **Objetivo:** diferenciar linguagem compilada de interpretada e reconhecer o papel do compilador, do .NET e do Visual Studio.
- **Tempo estimado:** 8 min (5 para responder, 3 para corrigir).
- **Recursos:** este caderno; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 2 Linguagem de programação; 2.1 Princípios; 2.2 Características; 2.3 Tipos; 2.3.1 Compilada; 2.3.2 Interpretada (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação da E2.
- **Entregáveis:** respostas no caderno.
- **Critérios de avaliação:** formativa, sem nota. Acerta pelo menos 6 dos 8 itens.
- **Evidências esperadas:** respostas no caderno; participação na correção.

**Enunciado.**

**Parte A.** Escreva **C** (parece compilada) ou **I** (parece interpretada) para cada situação.

1. ( ) Um livro de jogo é traduzido inteiro para o português e só depois vai para a gráfica.
2. ( ) Na entrevista depois da partida, um intérprete traduz a fala do jogador estrangeiro frase por frase, ao vivo.
3. ( ) Antes de liberar o jogo, a equipe confere o código todo; se achar um erro, o jogo não é gerado.
4. ( ) O programa vai sendo lido e executado linha por linha, enquanto roda.

**Parte B.** Marque **V** (verdadeiro) ou **F** (falso).

5. ( ) Uma linguagem de programação tem regras de escrita rígidas: um sinal faltando já é um erro.
6. ( ) O Visual Studio é uma linguagem de programação.
7. ( ) O C# é uma linguagem compilada: o código é conferido antes de o programa rodar.
8. ( ) O .NET é a plataforma que compila e executa os programas em C#.

---

## AT02 — Prática guiada: meu primeiro projeto no Visual Studio

- **Contextualização:** todo programador começa do mesmo jeito: cria um projeto, executa o modelo pronto e troca a mensagem. Hoje é a sua vez.
- **Objetivo:** criar, executar e alterar um projeto de console em C# no Visual Studio.
- **Tempo estimado:** 20 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; Guia do Visual Studio, seções 2 a 8.
- **Conhecimentos envolvidos:** 4 Ambiente de desenvolvimento; 4.1 Instalação e configuração; 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30).
- **Requisitos:** pasta `LOG\Aula03` criada; ter acompanhado a demonstração da E3.
- **Entregáveis:** projeto `LOG\Aula03\BoasVindas`.
- **Critérios de avaliação:** formativa, sem nota. O projeto está na pasta certa, executa e mostra as duas linhas novas.
- **Evidências esperadas:** o console aberto com as duas linhas, mostrado ao docente.

**Enunciado.**

1. Crie um projeto **Aplicativo do Console** (C#) chamado `BoasVindas`, na pasta `LOG\Aula03`, com **.NET 10.0** (Guia, seções 2 a 5).
2. Execute o modelo pronto. Confira se aparece `Hello, World!` (Guia, seção 7).
3. Troque a linha do modelo por estas duas e complete a segunda com o seu esporte ou jogo favorito:

```csharp
Console.WriteLine("Olá, turma de Desenvolvimento de Sistemas!");
Console.WriteLine("Meu esporte ou jogo favorito é: ____");
```

4. Salve (**Ctrl + S**) e execute de novo. Mostre o console ao docente.

---

## AT03 — O placar do jogo

- **Contextualização:** o placar eletrônico do ginásio mostra o resultado no fim de cada jogo. Você vai fazer a primeira versão desse placar, só com mensagens.
- **Objetivo:** escrever um programa com várias linhas de `Console.WriteLine`, na ordem certa, até a tela ficar igual à esperada.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; exemplo resolvido `Exemplo_TelaInicialJogo`; Material Teórico, seções 6 e 7.
- **Conhecimentos envolvidos:** 2.1 Princípios; 2.2 Características (PC p. 29); 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 (PC p. 29) e LOG-CB13 (PC p. 30).
- **Requisitos:** AT02 concluída.
- **Entregáveis:** projeto `LOG\Aula03\AT03_Placar`.
- **Critérios de avaliação:** formativa, sem nota. Compila sem erros e a tela fica igual à esperada, com as mesmas linhas, na mesma ordem e com os acentos.
- **Evidências esperadas:** o console aberto, mostrado ao docente.

**Enunciado.**

1. Crie um novo projeto de console chamado `AT03_Placar`, em `LOG\Aula03`.
2. Apague a linha do `Hello, World!` e escreva um `Console.WriteLine` para cada linha da tela esperada.
3. Execute e compare com a tela esperada, linha por linha.

**Tela esperada:**

![Tela esperada da AT03: Final de jogo, Time Azul 2 x 1 Time Verde, melhor jogador e próximo jogo](img/AT03_tela_esperada.png)

> **Para quem terminar:** troque pelo placar do último jogo que você assistiu ou jogou.

---

## AT04 — Caça aos erros: o aviso da linha de estampagem

- **Contextualização:** um colega da Metalúrgica Horizonte escreveu o aviso que aparece no início do turno, mas o programa não compila. Ele pediu ajuda à sua dupla.
- **Objetivo:** usar a Lista de Erros do Visual Studio para encontrar, entender e corrigir erros de compilação.
- **Tempo estimado:** 15 min, mais 5 min de correção com a turma.
- **Recursos:** Visual Studio; projeto `AT04_CacaAosErros`; Guia do Visual Studio, seção 9.
- **Conhecimentos envolvidos:** 2.2 Características; 2.3.1 Compilada (PC p. 29); 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB13 (PC p. 30).
- **Requisitos:** saber executar um projeto (AT02).
- **Entregáveis:** a tabela abaixo preenchida no caderno e o projeto corrigido, executando.
- **Critérios de avaliação:** formativa, sem nota. A dupla encontra e corrige os 3 erros, e o programa mostra as 4 linhas do aviso.
- **Evidências esperadas:** tabela no caderno; o programa executando.

**Enunciado.**

1. Abra o projeto `AT04_CacaAosErros` (Guia, seção 10) e dê dois cliques em **Program.cs**.
2. Abra a **Lista de Erros**. Para cada erro, anote:

| Linha | Código do erro | O que estava errado | Como corrigimos |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

3. Corrija um erro por vez, salve e veja a lista diminuir.
4. Quando a lista ficar vazia, execute. O aviso tem 4 linhas.

O código que vocês vão receber:

![Código da AT04 com os erros sublinhados no editor](img/AT04_codigo_com_erros.png)

---

## AT05 — Desafio profissional: a tela de boas-vindas do fechamento do turno

- **Contextualização:** na Metalúrgica Horizonte, o líder do turno A vai usar um programa para fechar o turno da linha de estampagem. Na Aula 2 você planejou as contas em fluxograma e pseudocódigo. Hoje começa o programa: o supervisor pediu primeiro a **tela de boas-vindas**, que explica o que o programa vai fazer. Na Aula 4, o programa vai ler os números da ficha e fazer as contas.
- **Objetivo:** criar, compilar e executar no Visual Studio um programa de console que mostra a tela de boas-vindas igual à pedida, e guardar no código o plano da Aula 4.
- **Tempo estimado:** 40 min.
- **Recursos:** Visual Studio; a tela esperada abaixo; o seu arquivo `LOG\Aula02\AT05_fechamento.txt` (pseudocódigo da Aula 2); Guia do Visual Studio; Material Teórico, seções 6 a 9.
- **Conhecimentos envolvidos:** 2 Linguagem de programação; 2.1; 2.2; 2.3.1 Compilada (PC p. 29); 4 Ambiente de desenvolvimento; 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT02 e AT03 concluídas; pseudocódigo da Aula 2 revisado com o feedback.
- **Entregáveis:** projeto `LOG\Aula03\AT05_BoasVindasTurno`.
- **Critérios de avaliação:** formativa, sem nota, pela lista de verificação C1 a C4 (abaixo).
- **Evidências esperadas:** o projeto na pasta; o console com a tela de boas-vindas; os comentários no código.

**Enunciado.**

1. Crie um projeto de console chamado `AT05_BoasVindasTurno`, em `LOG\Aula03`.
2. Na primeira linha, escreva um comentário com o nome do programa. Exemplo: `// Fechamento do turno - versão 1 da tela (Aula 3)`.
3. Escreva os `Console.WriteLine` para a tela ficar **igual** à tela esperada: mesmas linhas, mesma ordem, mesmos espaços no começo das linhas e os acentos.
4. No fim do código, copie o pseudocódigo do seu `AT05_fechamento.txt` como comentário, com `//` no começo de cada linha. Ele é o plano da Aula 4.
5. Compile e execute. A Lista de Erros deve ficar vazia.

**Tela esperada:**

![Tela esperada da AT05: cabeçalho da Metalúrgica Horizonte, boas-vindas e o que o programa vai calcular](img/AT05_tela_esperada.png)

> Dica: a linha em branco antes de "Em breve" é um `Console.WriteLine();` sem texto.

**Lista de verificação (o docente usa esta mesma lista):**

| Critério | Atende quando... |
|---|---|
| C1 | O projeto `AT05_BoasVindasTurno` está em `LOG\Aula03` e abre no Visual Studio. |
| C2 | O programa compila sem erros: a Lista de Erros está vazia e o programa executa. |
| C3 | A tela é igual à esperada: mesmas linhas, na mesma ordem, com os acentos. |
| C4 | O código tem o comentário com o nome do programa e o pseudocódigo da Aula 2 como comentário no fim. |

---

## AT06 — Complementar: o placar pelo terminal

- **Contextualização:** o botão verde do Visual Studio faz por você duas coisas: compilar e executar. Os programadores também fazem isso pelo terminal, com o comando `dotnet`.
- **Objetivo:** criar e executar um projeto de console com os comandos `dotnet new console` e `dotnet run`.
- **Tempo estimado:** 15 min.
- **Recursos:** Terminal do Windows; Bloco de Notas; Guia do Visual Studio, seção 11.
- **Conhecimentos envolvidos:** 4.1 Instalação e configuração; 4.3 Recursos e interfaces (PC p. 30); 2.3.1 Compilada (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB13 (PC p. 30).
- **Requisitos:** AT05 concluída.
- **Entregáveis:** projeto `LOG\Aula03\PlacarCLI`, executando pelo terminal.
- **Critérios de avaliação:** formativa, sem nota. O projeto foi criado pelo terminal e `dotnet run` mostra o placar da AT03.
- **Evidências esperadas:** o terminal com a saída do `dotnet run`, mostrado ao docente.

**Enunciado.**

1. Abra o **Terminal** e vá até `LOG\Aula03` com `cd`.
2. Digite `dotnet --version` e anote a versão.
3. Crie o projeto: `dotnet new console -n PlacarCLI`. Depois: `cd PlacarCLI`.
4. Execute: `dotnet run`. Deve aparecer `Hello, World!`.
5. Abra o código com `notepad Program.cs`, troque a linha pelas 4 linhas do placar da AT03, salve e rode `dotnet run` de novo.
6. Responda no caderno: o que o comando `dotnet run` faz antes de mostrar o resultado?

---

## AT07 — Apoio: boas-vindas com lacunas

- **Contextualização:** a mesma tela de boas-vindas da AT05, mas com o programa quase pronto. Faltam três pedaços.
- **Objetivo:** completar um programa com lacunas, usar a Lista de Erros para conferir e executar.
- **Tempo estimado:** 40 min, no lugar da AT05, com acompanhamento do docente.
- **Recursos:** Visual Studio; projeto `AT07_BoasVindas_Lacunas`; Guia do Visual Studio, seções 9 e 10.
- **Conhecimentos envolvidos:** 2.2 Características (PC p. 29); 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB13 (PC p. 30) e LOG-CB09 (PC p. 29).
- **Requisitos:** AT02 concluída.
- **Entregáveis:** projeto `AT07_BoasVindas_Lacunas` completo, na pasta `LOG\Aula03`.
- **Critérios de avaliação:** formativa, sem nota, pelos critérios C2 e C3 da AT05.
- **Evidências esperadas:** o console com a tela esperada abaixo.

**Enunciado.**

1. Copie a pasta `AT07_BoasVindas_Lacunas` para `LOG\Aula03` e abra o projeto (Guia, seção 10).
2. Troque cada `____` pelo que falta. São três lacunas:
   - o nome da empresa;
   - o nome do comando que escreve uma linha;
   - o sinal que termina a linha.
3. Use a Lista de Erros: quando ela ficar vazia, execute.
4. Compare com a tela esperada.

**Tela esperada:**

![Tela esperada da AT07: cabeçalho da Metalúrgica Horizonte e a frase de boas-vindas](img/AT07_tela_esperada.png)

> **Se terminar:** acrescente as linhas que faltam para a tela ficar igual à da AT05.
