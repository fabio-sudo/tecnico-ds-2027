# Guia do docente — tutorial para aplicar a Aula 3 (LOG-A003) · v0.1

> **Uso do docente.** Este guia é um tutorial: segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta a ser utilizada**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas do Visual Studio. Roteiro com tempos: `../Plano_de_Aula.md`. Respostas: `Gabaritos/Gabarito_Aula_003.md`. Os números de slide são os de `../Apresentacao.pptx` (37 slides).
>
> **Sobre as telas.** Capturadas em 18/12/2026 no Visual Studio 2026 (versão 18) **Enterprise**, em português, com o tema escuro. A escola usa a edição **Community**, gratuita; os menus e as janelas usados nesta aula são os mesmos que aparecem nestas telas, mas confira no laboratório antes da aula (PEN-05).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-4 | Devolutiva da Aula 2 | O que revisar no pseudocódigo | Feedback escrito; Bloco de Notas | `AT05_fechamento.txt` corrigido; pasta `LOG\Aula03` criada |
| E2 | 30 | 5-11 | **Atividade 1** — Compilada ou interpretada? | Linguagem, compilada × interpretada, C#, .NET e IDE | Caderno | Acertar 6 de 8 |
| E3 | 40 | 12-18 | **Atividade 2** — Meu primeiro projeto | Criar, executar e alterar um projeto | **Visual Studio**; Terminal (demonstração) | `BoasVindas` executando com duas linhas novas |
| — | 15 | 19 | Intervalo | — | — | — |
| E4 | 30 | 20-26 | **Atividade 3** — O placar do jogo | `Console.WriteLine`, aspas, `;`, ordem das linhas | **Visual Studio** | Tela igual à esperada |
| E5 | 25 | 27-30 | **Atividade 4** — Caça aos erros | Ler a Lista de Erros e corrigir | **Visual Studio**, em dupla | Os 3 erros corrigidos; aviso executando |
| E6 | 55 | 31-34 | **Atividade 5** — Boas-vindas do turno (AT07 apoio; AT06 extra) | Um programa da fábrica, do zero | **Visual Studio** (AT06: **Terminal**) | Lista de Erros vazia; tela igual; pseudocódigo como comentário |
| E7 | 25 | 35-37 | Fechamento | Corrigir comparando; autoavaliar | Solução executada no projetor | Saber o que acertou e o que revisar |

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que se espera do aluno e como conduzir. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Confirmar com a TI que os computadores do laboratório têm o **Visual Studio 2026 Community** com a carga de trabalho de **desenvolvimento da área de trabalho do .NET** e o **.NET 10** (PEN-05). Em um computador, abra o Terminal e digite `dotnet --version`: deve aparecer um número que começa com 10.
- [ ] Fazer você mesmo, num computador do laboratório, a Atividade 2, a Atividade 4 e a Atividade 5, seguindo este tutorial e o Guia do Visual Studio (`../../Ferramentas/Guia_Visual_Studio.pdf`).
- [ ] Preparar o feedback escrito do desafio da Aula 2 (um comentário por critério "não atende" da lista C1 a C4 da Aula 2).

### Um dia antes

- [ ] Copiar a pasta `Codigo_Fonte` (4 projetos) para um local que os alunos consigam abrir (pasta compartilhada ou pen drive). **Não** copie `Material_do_Docente`.
- [ ] Imprimir, se possível, o caderno de atividades (`Atividades/Atividades_Aula_003.pdf`) ou deixá-lo na pasta compartilhada.
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir o Visual Studio uma vez em cada computador, se der tempo: a primeira abertura pode demorar.
- [ ] No computador do projetor, deixar abertos o Visual Studio (janela inicial) e o Terminal.
- [ ] Deixar à mão os projetos `Codigo_Fonte/Exemplo_TelaInicialJogo`, `Codigo_Fonte/Exemplo_FichaTreino`, `Material_do_Docente/Demonstracao_BoasVindas` e as soluções em `Gabaritos/Codigo/`.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as atividades no Visual Studio | 1h30 | 20 min |
| Preparar o feedback escrito da Aula 2 | 1h | 1h |
| Conferir os projetos da AT05/AT07 (20 alunos) | 40 min | 40 min |

---

## 3. Passo a passo da aula

### E1 — Acolhimento e devolutiva (20 min · slides 1 a 4)

1. **Feedback do desafio da Aula 2 (8 min).** Entregue o comentário escrito de cada aluno. Exemplo: "A leitura das refugadas está num retângulo. Troque por um paralelogramo."
2. **Correção do pseudocódigo (5 min).** Cada aluno abre o seu `LOG\Aula02\AT05_fechamento.txt` no Bloco de Notas e corrige o que o feedback pediu. Esse arquivo vai para dentro do programa na Atividade 5.
3. Se algum item do semáforo da Aula 2 teve mais de 5 vermelhos, retome-o em 3 min.
4. **Slides 3 e 4 (4 min).** Mostre as cinco atividades de hoje e diga: "hoje o pseudocódigo começa a virar programa".
5. Peça que todos criem a pasta `LOG\Aula03`.

### E2 — Linguagem de programação (30 min · slides 5 a 11)

1. **O que é uma linguagem (slide 6).** Pergunte: "o computador entende `leia` e `escreva`?". Depois: "o que acontece no jogo se você erra a sequência de botões do golpe especial?". No programa é igual: um sinal fora do lugar e ele não roda. Apresente a palavra **sintaxe**.
2. **Características (slide 7).** Escreva no quadro `Console` e `console` e pergunte se é a mesma palavra para o computador.
3. **Compilada ou interpretada (slide 8).** Compilada: o livro traduzido inteiro antes de ir para a gráfica. Interpretada: o intérprete da entrevista do jogador, frase por frase. Feche com: "o C# é compilado; o erro aparece para você antes de o programa chegar à fábrica".
4. **C#, .NET e Visual Studio (slide 9).** O C# é a língua; o .NET traduz e executa; o Visual Studio é o caderno com corretor. Só se perguntarem: no .NET a tradução tem duas etapas (código intermediário e tradução final na execução).

#### Atividade 1 — Compilada ou interpretada? (AT01 · 8 min · slides 10 e 11)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | A diferença entre linguagem compilada e interpretada; o papel do C#, do .NET e do Visual Studio. |
| **Ferramenta a ser utilizada** | Caderno e caneta. O slide 11 mostra os 8 itens. |
| **O que esperar do aluno** | Acertar pelo menos 6 dos 8 itens. |

**Como conduzir:** 5 minutos para responderem; correção oral de 3 minutos, pedindo o porquê de cada resposta. O item 6 ("o Visual Studio é uma linguagem de programação") costuma confundir: é **falso**, o Visual Studio é a IDE.

### E3 — O Visual Studio (40 min · slides 12 a 18)

#### Demonstração ao vivo (15 min · slides 12 a 15)

Crie do zero, no projetor, o projeto `BoasVindas`, falando cada clique. O passo a passo completo, com todas as telas, está no Guia do Visual Studio, seções 2 a 8.

1. Na janela inicial, clique em **Criar um projeto** (slide 13, tela 1).

   ![Janela inicial com Criar um projeto](../../Ferramentas/img/vs_00_janela_inicial_recorte.png)

2. No filtro de tipo, escolha **Console** e clique em **Aplicativo do Console** com a etiqueta **C#**. Mostre que existem outros com o mesmo nome (Visual Basic, F# e ".NET Framework"): o certo é o de C#, sem ".NET Framework". Clique em **Próximo**.

   ![Modelo Aplicativo do Console em C#](../../Ferramentas/img/vs_02_criar_projeto_console_recorte.png)

3. **Nome do projeto:** `BoasVindas`. **Local:** clique em **...** e escolha `LOG\Aula03`. Avise: "o Visual Studio sugere `source\repos`; troque sempre para a pasta do dia". Clique em **Próximo**.

   ![Nome do projeto e Local](../../Ferramentas/img/vs_03_configurar_projeto_recorte.png)

4. **Estrutura:** deixe **.NET 10.0**. Deixe **desmarcada** a opção **Não use instruções de nível superior**. Clique em **Criar**.

   ![Informações adicionais com o .NET 10.0](../../Ferramentas/img/vs_04_informacoes_adicionais_recorte.png)

5. Mostre as cinco áreas da tela (slide 14): editor, Gerenciador de Soluções, Executar, indicador de problemas, Saída e Lista de Erros.

   ![As cinco áreas do Visual Studio](../../Ferramentas/img/vs_05_editor_hello_world.png)

6. Clique na seta verde (ou **F5**). Aparece o console com `Hello, World!`. Mostre que a janela fecha com qualquer tecla.

   ![Console com Hello, World!](../../Ferramentas/img/vs_06_execucao_hello_recorte.png)

7. Troque a linha pelas duas da demonstração (o projeto pronto, plano B, é `Material_do_Docente/Demonstracao_BoasVindas`), salve com **Ctrl + S** e execute de novo.

   ![Editor com as duas mensagens](../../Ferramentas/img/vs_07_editor_mensagem_recorte.png)

   ![Console com as duas mensagens](../../Ferramentas/img/vs_08_execucao_mensagem_recorte.png)

#### Atividade 2 — Meu primeiro projeto (AT02 · 20 min · slides 16 e 17)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Criar um projeto de console, executar e trocar a mensagem. |
| **Ferramenta a ser utilizada** | **Visual Studio Community**; Guia do Visual Studio, seções 2 a 8. |
| **O que esperar do aluno** | Projeto `LOG\Aula03\BoasVindas` executando, com as duas linhas novas (a segunda com o esporte ou jogo favorito). |

**Como usar a ferramenta, passo a passo com a turma:**

1. Todos fazem junto com você as telas 1 a 4 do slide 13. Ande pela sala na tela 3 (**Local**): é onde mais se erra.
2. Espere todos verem o `Hello, World!` antes de seguir. Quem não conseguir: confira o modelo (C#?) e a pasta.
3. Mostre o código do slide 17 e deixe que troquem a linha sozinhos (8 min).
4. Confira com cada aluno o console com as duas linhas. Anote quantos conseguiram sem ajuda (avaliação, seção 2).

#### O mesmo, pelo terminal (5 min · slide 18)

No Terminal do computador do projetor, a partir da pasta `LOG\Aula03`:

```text
dotnet --version
dotnet new console -n PlacarCLI
cd PlacarCLI
dotnet run
```

Resultado real (a pasta `L:\LOG\Aula03` é a pasta de teste da captura):

![Terminal com dotnet new e dotnet run](../../Ferramentas/img/vs_10_terminal_dotnet.png)

Diga: "o `dotnet run` faz o mesmo que a seta verde: primeiro compila, depois executa". Quem terminar a Atividade 5 repete isso na AT06.

### Intervalo (15 min · slide 19)

Não letivo.

### E4 — O primeiro programa por dentro (30 min · slides 20 a 26)

1. **Uma linha por dentro (slide 21).** Escreva `Console.WriteLine("Hello, World!");` no quadro e peça que a turma diga o nome de cada pedaço: `Console`, `WriteLine`, os parênteses, o texto entre aspas e o `;`.
2. **Do pseudocódigo ao C# (slide 22).** `escreva "Bem-vindo(a)"` vira `Console.WriteLine("Bem-vindo(a)");`. O `leia` e as contas ficam para a Aula 4.
3. **Exemplo do jogo (slide 23).** Abra `Codigo_Fonte/Exemplo_TelaInicialJogo` (Guia, seção 10). Antes de executar, pergunte: "como a tela vai ficar?".

   ![Código do exemplo da tela inicial do jogo](img/tutorial_01_exemplo_jogo_codigo.png)

   ![Execução do exemplo do jogo](img/tutorial_02_exemplo_jogo_execucao.png)

4. **Exemplo do treino (slide 24).** Abra `Codigo_Fonte/Exemplo_FichaTreino` e execute. Mostre as duas linhas em branco: são os `Console.WriteLine();` sem texto.

#### Atividade 3 — O placar do jogo (AT03 · 15 min · slides 25 e 26)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Escrever várias linhas com `Console.WriteLine`, na ordem, até a tela ficar igual à pedida. |
| **Ferramenta a ser utilizada** | **Visual Studio**: novo projeto `AT03_Placar`; o exemplo do jogo, como modelo. |
| **O que esperar do aluno** | Compila sem erros; tela igual à esperada, com os acentos. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Deixe o exemplo do jogo aberto no projetor e a tela esperada no slide 26.
2. Os alunos criam o projeto `AT03_Placar` sozinhos, repetindo as quatro telas da AT02.
3. Circule conferindo os acentos ("Próximo", "sábado", "às") e a ordem das linhas.
4. Solução (`Gabaritos/Codigo/AT03_Placar`):

   ![Solução da AT03 no editor](img/tutorial_03_at03_solucao_codigo.png)

   ![Execução da solução da AT03](img/tutorial_04_at03_solucao_execucao.png)

### E5 — Erros de compilação (25 min · slides 27 a 30)

1. **Os três avisos (slide 27).** A linha marcada no editor, o indicador embaixo do editor e a Lista de Erros com código, mensagem e linha.
2. **Os erros mais comuns (slide 28).** Leia a tabela com a turma. Repita: "corrija um por vez e salve".

#### Atividade 4 — Caça aos erros (AT04 · 15 min + 5 de correção · slides 29 e 30)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Ler a Lista de Erros (código, mensagem e linha) e corrigir um erro por vez. |
| **Ferramenta a ser utilizada** | **Visual Studio**: projeto `Codigo_Fonte/AT04_CacaAosErros`; Guia do Visual Studio, seções 9 e 10. |
| **O que esperar do aluno** | Os 3 erros encontrados e corrigidos; o aviso de 4 linhas executando; a tabela preenchida no caderno. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Forme duplas. Cada dupla abre o projeto pelo arquivo `.csproj` (**Abrir um projeto ou uma solução**) e dá dois cliques em **Program.cs** no Gerenciador de Soluções.

   ![Código inicial da AT04](img/tutorial_05_at04_inicio_codigo.png)

2. A Lista de Erros mostra os **três** erros juntos (filtro "Compilação + IntelliSense"):

   ![Lista de Erros da AT04 com os três erros](img/tutorial_06_at04_inicio_lista_de_erros.png)

   > Se alguém compilar pelo terminal (`dotnet build`), aparecem primeiro só os dois erros de pontuação (CS1002 e CS1026); o CS0117 aparece depois que eles são corrigidos. Conferido nos dois jeitos em 18/12/2026.

3. Combine: um lê a Lista de Erros em voz alta, o outro corrige; trocam a cada erro. Dois cliques no erro levam até a linha.
4. Com a lista vazia, executam:

   ![Solução da AT04 no editor](img/tutorial_07_at04_solucao_codigo.png)

   ![Lista de Erros vazia](img/tutorial_08_at04_solucao_lista_vazia.png)

   ![Execução da AT04 corrigida](img/tutorial_09_at04_solucao_execucao.png)

5. **Correção (5 min):** cada dupla explica um erro: a linha, o código e como corrigiu.

### E6 — Desafio profissional (55 min · slides 31 a 34)

#### Atividade 5 — Boas-vindas do fechamento do turno (AT05 · 40 min + 10 de folga)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Criar, compilar e executar um programa da fábrica do zero, com a tela igual à pedida, e guardar o pseudocódigo da Aula 2 como comentário. |
| **Ferramenta a ser utilizada** | **Visual Studio**: novo projeto `AT05_BoasVindasTurno`; o `AT05_fechamento.txt` revisado na E1; a tela esperada (slide 33). |
| **O que esperar do aluno** | Lista de Erros vazia e o programa executando (C2); tela igual, com acentos e espaços (C3); o comentário com o nome do programa e o pseudocódigo no fim, com `//` (C4); o projeto na pasta certa (C1). |

**Como conduzir:**

1. **Apresentação (5 min, slides 31 a 34).** Leia o contexto e os critérios. Deixe o slide 33 (tela esperada) no projetor durante toda a atividade.
2. **Quem faz o quê.** AT07 para quem teve "não atende" em C2 ou C3 nas atividades de hoje, ou que ainda não criou um projeto sozinho; AT05 para os demais; AT06 para quem terminar a AT05.
3. **Mediação (40 min).** Não dite o código. Perguntas úteis: "qual é a próxima linha da tela?"; "o que a Lista de Erros diz na linha 5?"; "o computador entende português? Como avisar que essa linha é só para pessoas?".
4. **Folga (10 min).** Ajude quem está com a Lista de Erros cheia. Nos últimos 5 min, confira se todos salvaram em `LOG\Aula03`.

**Solução** (`Gabaritos/Codigo/AT05_BoasVindasTurno`):

![Solução da AT05 no editor](img/tutorial_10_at05_solucao_codigo.png)

![Execução da solução da AT05](img/tutorial_11_at05_solucao_execucao.png)

#### Atividade 7 — Apoio: boas-vindas com lacunas (AT07 · 40 min, no lugar da AT05)

1. O aluno copia `Codigo_Fonte/AT07_BoasVindas_Lacunas` para `LOG\Aula03` e abre o projeto. A Lista de Erros mostra **5 mensagens**, todas causadas pelas lacunas das linhas 5 e 6. A lacuna da linha 4 fica dentro das aspas: não dá erro, só aparece errada na tela.

   ![AT07 com as lacunas](img/tutorial_12_at07_inicio_codigo.png)

   ![Lista de Erros da AT07](img/tutorial_13_at07_inicio_lista_de_erros.png)

2. Sente-se com o grupo da AT07 nos primeiros 10 minutos. Pergunte em cada lacuna: "qual é o nome da empresa?"; "qual comando escreve uma linha?"; "como termina toda instrução?".
3. Solução (`Gabaritos/Codigo/AT07_BoasVindas_completo`):

   ![Solução da AT07 no editor](img/tutorial_14_at07_solucao_codigo.png)

   ![Execução da solução da AT07](img/tutorial_15_at07_solucao_execucao.png)

4. Quem terminar acrescenta as linhas que faltam para a tela ficar igual à da AT05.

#### Atividade 6 — Complementar: o placar pelo terminal (AT06 · 15 min, para quem terminar a AT05)

O aluno repete no Terminal o que você mostrou no slide 18, troca o `Program.cs` pelo placar da AT03 no Bloco de Notas e roda `dotnet run` de novo:

![AT06: Program.cs com o placar e dotnet run](img/tutorial_16_at06_solucao_terminal.png)

Resposta do item 6: o `dotnet run` **compila** e depois **executa**.

### E7 — Fechamento (25 min · slides 35 a 37)

1. **Conferir juntos (12 min, slide 35).** Abra `Gabaritos/Codigo/AT05_BoasVindasTurno` no Visual Studio e execute no projetor. Passe pelas quatro perguntas do slide. Peça a dois alunos que contem o erro que mais deu trabalho e como resolveram, sem expor quem não terminou.
2. **Semáforo (5 min, slide 36).** Conte as mãos por cor e anote.
3. **Próxima aula (3 min, slide 37).** Na Aula 4, o programa de hoje vai ler os números da ficha e fazer as contas; é a entrega da SA1. Peça que guardem o projeto `AT05_BoasVindasTurno`.
4. **Conferência das pastas (5 min).** Veja nas pastas `LOG\Aula03` os projetos da AT05/AT07 e preencha o registro rápido da turma (`../Avaliacao/Criterios_e_Instrumentos_Aula_003.md`).

---

## 4. Erros esperados e intervenções

| Erro | Onde aparece | Pergunta de mediação ou solução |
|---|---|---|
| Projeto salvo em `source\repos` | Atividades 2, 3 e 5 | "Onde está o seu projeto?" Feche o Visual Studio, mova a pasta do projeto para `LOG\Aula03` e abra o `.csproj` de lá (Guia, seção 12). |
| Modelo de Visual Basic, F# ou ".NET Framework" | Atividade 2 | "A etiqueta do modelo diz C#?" Crie de novo com o modelo certo (Guia, seção 3). |
| Program.cs não aparece no editor | Atividades 4 e 7 (projeto aberto pelo `.csproj`) | Dois cliques em **Program.cs** no Gerenciador de Soluções. |
| Executou a versão antiga | Todas | "Você salvou?" **Ctrl + S** antes de executar. |
| Pergunta sobre executar a última compilação bem-sucedida | Quando há erro | Responder **não** e corrigir pela Lista de Erros (Guia, seção 12). |
| `console` minúsculo ou `Writeline` | Atividades 3, 4 e 5 | "O C# diferencia maiúsculas? Compare com o exemplo." |
| Texto sem aspas ou aspas sem fechar | Atividades 3 e 5 | "Onde começa e onde termina o texto?" (CS0103 ou CS1010). |
| Sem acento na tela | Atividades 3 e 5 | "O que está entre aspas sai igual na tela. Está igual à esperada?" |
| Pseudocódigo colado sem `//` | Atividade 5 | "O compilador entende português? Como avisar que é só para pessoas?" |
| Pergunta ao fechar o Visual Studio sobre salvar a solução (`.slnx`) | Ao fechar um projeto aberto pelo `.csproj` | Tanto faz salvar ou não (Guia, seção 10). |
| `dotnet` não reconhecido no Terminal | AT06 | O SDK do .NET não está instalado ou o Terminal foi aberto antes da instalação: avise a TI (PEN-05). |

## 5. Perguntas para discussão

1. Por que é bom o C# conferir o código todo antes de rodar?
2. Qual é a diferença entre o Visual Studio e o C#?
3. Na fábrica, que problema uma mensagem errada na tela pode causar?
4. Por que guardar o pseudocódigo da Aula 2 dentro do programa?

## 6. Intervenção pelo diagnóstico e pelas Aulas 1 e 2

| Situação | Na Aula 3 | Na Aula 4 |
|---|---|---|
| "Não atende" em C3 ou C4 no desafio da Aula 2 (ordem ou pseudocódigo) | Corrige o pseudocódigo na E1, com o feedback; AT07 se também travar no Visual Studio | Revisa o pseudocódigo com o docente antes de programar as contas |
| Não criou o `BoasVindas` sozinho (AT02) | AT07 no lugar da AT05; dupla com um colega monitor | Começa pelo projeto da Aula 3, com o docente |
| Adequado | AT05 | Segue o roteiro |
| Avançado ou terminou cedo | AT05 e AT06; monitoria na Atividade 2 | Monitor de dupla |

## 7. Rubrica de autogestão (LOG-CS01) — uso na SA1

Usada para avaliação somativa só na Aula 4 (critério LOG-SA1-CR06). Na Aula 3, serve como guia de observação. É a mesma rubrica da Aula 2.

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Organiza os arquivos na pasta combinada sem lembrete, planeja as etapas da atividade, cumpre todos os tempos e prazos, e procura ajuda ou recursos sozinho quando trava. |
| 3 — Desenvolvida | Organiza os arquivos e cumpre os prazos, com lembretes ocasionais; pede ajuda quando trava. |
| 2 — Em desenvolvimento | Precisa de lembretes frequentes para organizar arquivos e cumprir tempos; entrega com atraso ou incompleto. |
| 1 — Não desenvolvida | Não organiza os arquivos nem cumpre os tempos, mesmo com lembretes; não entrega. |

## 8. Registro depois da aula

1. Completar o registro rápido da turma (C1 a C4) em `../Avaliacao/Criterios_e_Instrumentos_Aula_003.md`.
2. Anotar quem vai começar a Aula 4 pelo projeto de hoje (recuperação).
3. Anotar o que precisou ser ajustado no tempo de cada etapa, principalmente na E3.
4. Registrar a execução da aula (data realizada, horas) na base de planejamento. Esse lançamento será padronizado na sistematização.
