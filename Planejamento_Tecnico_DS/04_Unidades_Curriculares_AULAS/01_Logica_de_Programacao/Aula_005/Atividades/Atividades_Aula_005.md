# Aula 5 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (início)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula05` e salve nela os projetos de hoje. O projeto da SA1 continua em `LOG\Aula04`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Fixação: cópias, servidor ou Git? | Individual, no papel | 8 min | E2 |
| AT02 | Prática guiada: o treino de Git com a ficha do jogador | Individual, no Terminal, junto com o docente | 35 min | E3 |
| AT03 | A SA1 sob controle de versão | Individual, no Terminal e no Visual Studio | 30 min | E4 |
| AT04 | O repositório do colega | Dupla, no Terminal | 15 min | E4 |
| AT05 | **Desafio da SA2:** a tabela das faixas da P-07 | Dupla, no papel | 35 min | E5 |
| AT06 | Complementar: o que mudou? (`git diff`) | Individual, no Terminal | 10 min | Para quem terminar a AT03 antes do tempo |
| AT07 | Apoio: roteiro da AT03 com as telas esperadas | Individual, com o docente | 30 min | No lugar do enunciado da AT03, por indicação do docente |

**Projetos prontos** (pasta `Codigo_Fonte`, entregue pelo docente):

- `TreinoGit_FichaJogador`: projeto ainda **sem** repositório, para a AT02;
- `Exemplo_PlacarFutsal`: exemplo resolvido, um repositório com três commits;
- `AT04_RepositorioDoColega`: repositório de um colega fictício, para a AT04.

Como usar o Git: `../../Ferramentas/Guia_Git.pdf`. Seções mais usadas hoje: 1 (abrir o Terminal na pasta), 3 a 10 (os comandos), 12 (a SA1) e 15 (problemas comuns).

**Como copiar um projeto pronto:** no Explorador de Arquivos, copie a **pasta inteira** e cole em `LOG\Aula05`. Nos repositórios prontos, a pasta escondida `.git` vai junto.

---

## AT01 — Fixação: cópias, servidor ou Git?

- **Contextualização:** antes do Git, as equipes guardavam versões com cópias de pastas ou com um servidor central. Cada jeito tem um problema.
- **Objetivo:** reconhecer as etapas da evolução do controle de versão e a função dos comandos iniciais do Git.
- **Tempo estimado:** 8 min (5 para responder, 3 para corrigir).
- **Recursos:** este caderno; Material Teórico, seções 2 a 5.
- **Conhecimentos envolvidos:** 6 Git - Sistema de controle de versões distribuído; 6.1 Evolução; 6.2 Comandos iniciais (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter acompanhado a explicação da E2.
- **Entregáveis:** respostas no caderno.
- **Critérios de avaliação:** formativa, sem nota. Acerta pelo menos 8 dos 10 itens.
- **Evidências esperadas:** respostas no caderno; participação na correção.

**Enunciado.**

**Parte A.** Escreva **C** (cópias manuais), **S** (sistema centralizado, com servidor) ou **D** (sistema distribuído).

1. ( ) Cada computador tem o histórico completo do projeto.
2. ( ) `Program_final.cs`, `Program_final2.cs`, `Program_AGORA_VAI.cs`.
3. ( ) Se o servidor sai do ar, ninguém consegue gravar versões.
4. ( ) O Git é desse tipo.

**Parte B.** Marque **V** (verdadeiro) ou **F** (falso).

5. ( ) O `git status` muda os arquivos do projeto.
6. ( ) Um commit guarda a versão, o autor, a data e a mensagem.
7. ( ) O `git init` é feito antes de cada commit.
8. ( ) No `git status`, os arquivos em verde vão entrar no próximo commit.

**Parte C.**

9. Numere na ordem certa para o **primeiro** commit de um projeto novo:
   ( ) `git commit -m "Primeira versão"` ( ) `git init` ( ) `git add .` ( ) `git config user.name "..."` e `git config user.email "..."`
10. Qual comando mostra o histórico de commits? ____________

---

## AT02 — Prática guiada: o treino de Git com a ficha do jogador

- **Contextualização:** a ficha do jogador de um jogo mostra o nome, as vidas e as moedas. Você vai melhorar a ficha aos poucos e gravar cada melhoria como uma versão, como os pontos de salvamento do jogo.
- **Objetivo:** usar os seis comandos iniciais do Git (`init`, `status`, `add`, `config`, `commit` e `log`) e criar o `.gitignore`.
- **Tempo estimado:** 35 min, fazendo junto com o docente.
- **Recursos:** computador; Terminal; Bloco de Notas; projeto `TreinoGit_FichaJogador`; Guia do Git, seções 1 a 10; Material Teórico, seções 4 a 6.
- **Conhecimentos envolvidos:** 6.2 Comandos iniciais; 6.2.1 Init; 6.2.2 Add; 6.2.3 Status; 6.2.4 Config; 6.2.5 Commit; 6.2.6 Log (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** pasta `LOG\Aula05` criada; projeto `TreinoGit_FichaJogador` copiado para ela.
- **Entregáveis:** o repositório `LOG\Aula05\TreinoGit_FichaJogador` com pelo menos 3 commits.
- **Critérios de avaliação:** formativa, sem nota. O `git log --oneline` mostra 3 commits com as mensagens pedidas, e o seu nome aparece como autor no `git log`.
- **Evidências esperadas:** a tela do `git log --oneline` mostrada ao docente.

**Enunciado.** Faça cada passo junto com o docente. Depois de cada comando, **leia a resposta** antes de seguir.

**Parte 1 — O repositório e o primeiro commit**

1. Abra o Terminal na pasta `LOG\Aula05\TreinoGit_FichaJogador` (Guia, seção 1).
2. Confira o Git: `git --version`.
3. Crie o repositório: `git init`.
4. Veja o estado: `git status`. Quais arquivos aparecem em vermelho? ______________________
5. Prepare tudo: `git add .`
6. Tente gravar: `git commit -m "Primeira versão da ficha do jogador"`. **O Git vai recusar.** Leia a mensagem: o que ele pede? ______________________
7. Diga quem é você, com o **seu** nome e o **seu** e-mail:

```powershell
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
```

8. Veja o estado de novo: `git status`. Agora os arquivos estão em verde.
9. Grave: `git commit -m "Primeira versão da ficha do jogador"`.
10. Veja o histórico: `git log`. O seu nome aparece em `Author`?

**Parte 2 — O segundo commit**

11. Abra o código no Bloco de Notas: `notepad Program.cs`. No **fim** do arquivo, acrescente a linha abaixo e **salve** (Ctrl+S):

```csharp
Console.WriteLine("Fase atual: 1 - Floresta");
```

12. No Terminal: `git status`. Como aparece o `Program.cs`? ______________________
13. `git add Program.cs` e depois `git commit -m "Mostra a fase atual"`.
14. `git log --oneline`. Quantas linhas aparecem? ______

**Parte 3 — As pastas `bin` e `obj`**

15. Execute o programa: `dotnet run`. Confira a ficha na tela.
16. `git status`. Que pastas novas apareceram? ______________________
17. Crie o `.gitignore`: `dotnet new gitignore`. Rode `git status` de novo. O que mudou? ______________________
18. `git add .gitignore` e `git commit -m "Ignora as pastas bin e obj"`.
19. `git log --oneline`: devem aparecer **3 commits**. Chame o docente e mostre.

**Se der tempo.** Troque o nome `"Raio"` pelo nome do seu personagem favorito, salve, confira com `git status` e grave com `git commit -m "Troca o nome do jogador"` (lembre do `git add`).

---

## AT03 — A SA1 sob controle de versão

- **Contextualização:** a primeira etapa da SA2 é guardar o trabalho da SA1 num repositório. Na empresa, nenhum programa vai para a linha de produção sem estar versionado: é preciso saber qual versão está rodando e o que mudou.
- **Objetivo:** criar o repositório da solução da SA1, gravar a versão entregue e registrar duas melhorias em commits separados, com mensagens claras.
- **Tempo estimado:** 30 min.
- **Recursos:** computador; Terminal; Visual Studio; o seu projeto `LOG\Aula04\SA1_FechamentoTurno`; Guia do Git, seção 12; a ficha de casos de teste da Aula 4.
- **Conhecimentos envolvidos:** 6.2.1 Init; 6.2.2 Add; 6.2.3 Status; 6.2.4 Config; 6.2.5 Commit; 6.2.6 Log (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter feito a AT02; ter o projeto da SA1 da Aula 4.
- **Entregáveis:** o repositório na pasta `LOG\Aula04\SA1_FechamentoTurno` com 3 commits. **Este repositório continua na SA2**: os próximos commits entram nele.
- **Critérios de avaliação:** formativa, sem nota, pela lista de verificação do repositório (Critérios e instrumentos da Aula 5). O `git log` mostra 3 commits com o seu nome e mensagens que descrevem a mudança; o `git status` termina em `nothing to commit, working tree clean`; não há `bin`, `obj` nem `.vs` no repositório.
- **Evidências esperadas:** as telas do `git log --oneline` e do `git status` mostradas ao docente.

**Enunciado.**

1. Abra o Terminal na pasta **da solução**: `LOG\Aula04\SA1_FechamentoTurno`, a de fora, que tem o arquivo `SA1_FechamentoTurno.slnx` (Guia, seção 12).
2. `git init` e `git status`. Anote o que aparece em vermelho: ______________________
3. `dotnet new gitignore` e `git status` de novo. A pasta `.vs/` sumiu da lista?
4. Faça os dois `git config` com o seu nome e o seu e-mail.
5. `git add .` e `git status`. Confira: devem entrar **4 arquivos** (`.gitignore`, `.slnx`, `Program.cs` e `.csproj`). Se aparecer `bin`, `obj` ou `.vs`, **pare** e chame o docente.
6. `git commit -m "Versão entregue da SA1"`.
7. **Melhoria 1 — o nome de quem fez.** Abra a solução no Visual Studio. Na **primeira** linha do `Program.cs`, escreva `// Autor(a): Seu Nome - LOG, Aula 5`. Salve (Ctrl+S). No Terminal: `git status`, `git add .` e `git commit -m "Acrescenta o nome do autor no cabeçalho"`.
8. **Melhoria 2 — as horas efetivas na tela.** O seu programa já **calcula** as horas efetivas (regra 3 da SA1), mas não as **mostra**. Antes da linha do atingimento da meta, acrescente uma linha que mostre o valor, com **duas** casas decimais. Use o nome da **sua** variável:

```csharp
Console.WriteLine($"Horas efetivas: {horasEfetivas:F2} h");
```

9. Execute com o caso 1 da ficha (900, 27 e 45). Deve aparecer `Horas efetivas: 7,25 h`. Se estiver certo, grave: `git add .` e `git commit -m "Mostra as horas efetivas"`.
10. `git log --oneline` (3 commits) e `git status` (`working tree clean`). Chame o docente e mostre.

**Não tem o projeto da SA1?** Crie um projeto de console `SA1_FechamentoTurno` em `LOG\Aula04` e cole o conteúdo de `Aula_004/Codigo_Fonte/SA1_ponto_de_partida.txt`. Faça os passos 1 a 7 com a mensagem `"Versão inicial do fechamento do turno"` no passo 6. No lugar do passo 8, acrescente no fim a linha `Console.WriteLine("Fechamento do turno - versão em construção");` e grave com `git commit -m "Mostra o aviso de versão em construção"`. Combine com o docente a recuperação da SA1.

---

## AT04 — O repositório do colega

- **Contextualização:** o Bruno, um colega fictício, começou o programa da campanha do time no campeonato e saiu de férias. Você vai continuar o trabalho. Antes de mexer, precisa entender o histórico e o estado do repositório.
- **Objetivo:** ler o histórico e o estado de um repositório que outra pessoa fez, avaliar as mensagens de commit e gravar o trabalho pendente.
- **Tempo estimado:** 15 min (10 em dupla e 5 de correção).
- **Recursos:** computador; Terminal; Bloco de Notas; projeto `AT04_RepositorioDoColega`; Guia do Git, seções 4, 8, 11 e 14.
- **Conhecimentos envolvidos:** 6.2.2 Add; 6.2.3 Status; 6.2.4 Config; 6.2.5 Commit; 6.2.6 Log (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter feito a AT02.
- **Entregáveis:** as respostas no caderno; o repositório com o commit da dupla.
- **Critérios de avaliação:** formativa, sem nota. A dupla identifica as duas mensagens ruins e propõe mensagens que descrevem a mudança; identifica o arquivo modificado e o não rastreado; grava só o `Program.cs`.
- **Evidências esperadas:** respostas no caderno; o `git log --oneline` com 5 commits.

**Enunciado.** Copie a pasta `AT04_RepositorioDoColega` para `LOG\Aula05` e abra o Terminal nela.

1. `git log --oneline`. Quantos commits há? ______
2. `git log`. Quem é o autor? Em que dia foram feitos os commits? ______________________
3. Duas mensagens não dizem o que mudou. Quais são? ______________________
4. Use o `git log -p -1` com o código de cada commit ruim para ver o que ele mudou: `git log -p -1` seguido do código que aparece no começo da linha, no `git log --oneline`. (Se a tela encher, aperte **q**.) Reescreva as duas mensagens:
    - em vez de `__________`: ______________________________
    - em vez de `__________`: ______________________________
5. `git status`. Qual arquivo foi **modificado** e ainda não tem commit? Qual arquivo é **novo** e não rastreado? ______________________
6. `git diff`. O que o Bruno acrescentou e não gravou? ______________________
7. Abra o `anotacoes.txt` (`notepad anotacoes.txt`). Ele é parte do programa ou um lembrete do Bruno? Deve entrar no repositório? ______________________
8. Grave **só** o `Program.cs`: faça o `git config` (nome e e-mail de um da dupla), `git add Program.cs` e um commit com uma boa mensagem.
9. `git log --oneline` (5 commits) e `git status`. O que ainda aparece no `git status`? Por quê? ______________________

> Reescrever as mensagens antigas no repositório **não** faz parte desta atividade: só no caderno.

---

## AT05 — Desafio da SA2: a tabela das faixas da P-07

- **Contextualização:** os operadores da prensa P-07 consultam uma tabela impressa para saber se a máquina está em NORMAL, ATENÇÃO ou CRÍTICO, e já erraram a leitura. Antes de escrever o programa (Aulas 6 a 8), a equipe precisa ter certeza da regra, principalmente nos valores-limite.
- **Objetivo:** aplicar a regra das faixas a leituras reais de temperatura e vibração, identificar os valores-limite, escolher os tipos de dados e escrever a decisão como uma sequência de perguntas de sim ou não.
- **Tempo estimado:** 35 min (25 em dupla e 10 de correção, na E6).
- **Recursos:** este caderno; Material Teórico, seções 10 a 12; a regra das faixas (abaixo).
- **Conhecimentos envolvidos:** nenhum conhecimento novo da ementa. A atividade prepara 1.2.2 Seleção e 3.4 Condicionais, da Aula 6 (Plano de Ensino de LOG, linha LOG-A006).
- **Capacidades desenvolvidas:** LOG-CB02 — Utilizar tomada de decisão para elaboração do algoritmo (PC p. 29); LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** ter acompanhado a apresentação da SA2 e o exemplo da barra de energia.
- **Entregáveis:** a ficha preenchida, com o nome da dupla, entregue ao docente.
- **Critérios de avaliação:** formativa, sem nota. Classifica corretamente pelo menos 9 das 10 leituras, incluindo as que estão exatamente no limite; escolhe `double` para as leituras e `string` para a faixa; as perguntas começam pela faixa CRÍTICO.
- **Evidências esperadas:** a ficha preenchida; a explicação oral da dupla na correção.

**A regra das faixas** (LOG-SA2, seção 9; limites didáticos, não são norma técnica):

| Faixa | Quando |
|---|---|
| CRÍTICO | temperatura ≥ 85 °C **ou** vibração ≥ 11 mm/s |
| ATENÇÃO | temperatura ≥ 70 °C **ou** vibração ≥ 7 mm/s |
| NORMAL | nos demais casos |

**Parte A — Classifique as leituras.** Para cada leitura, escreva a faixa. Na última coluna, marque **L** se algum valor está **exatamente** num limite (70, 85, 7 ou 11).

| Leitura | Temperatura (°C) | Vibração (mm/s) | Faixa | Limite? |
|---|---|---|---|---|
| 1 | 65,0 | 4,2 | | |
| 2 | 70,0 | 3,0 | | |
| 3 | 69,9 | 6,9 | | |
| 4 | 84,9 | 6,5 | | |
| 5 | 85,0 | 2,0 | | |
| 6 | 60,0 | 7,0 | | |
| 7 | 72,0 | 11,0 | | |
| 8 | 90,0 | 12,5 | | |
| 9 | 55,0 | 10,9 | | |
| 10 | 86,0 | 8,0 | | |

**Parte B — Os tipos de dados.** Escreva o tipo C# de cada dado (`int`, `double` ou `string`) e o porquê.

| Dado | Tipo | Por quê |
|---|---|---|
| Temperatura do óleo | | |
| Vibração | | |
| Faixa | | |

**Parte C — A decisão em perguntas.** Como no exemplo da barra de energia, escreva as **perguntas de sim ou não**, na ordem em que o programa deve fazê-las, e o que acontece em cada resposta.

1. ______________________________________________ Sim → ________ Não → ________
2. ______________________________________________ Sim → ________ Não → ________

**Parte D — Por que a ordem importa?** Escolha uma leitura da tabela e mostre o que daria errado se o programa perguntasse primeiro pela faixa ATENÇÃO. (Até 3 linhas.)

---

## AT06 — Complementar: o que mudou? (`git diff`)

- **Contextualização:** antes de gravar uma versão, o programador confere o que mudou, para não gravar uma mudança por engano.
- **Objetivo:** usar o `git diff` para ver a mudança antes do `git add` e gravá-la em um commit.
- **Tempo estimado:** 10 min.
- **Recursos:** o repositório da AT02; Guia do Git, seção 11.
- **Conhecimentos envolvidos:** 6.2.3 Status; 6.2.5 Commit; 6.2.6 Log (PC p. 30). O `git diff` é um comando a mais, que ajuda a conferir o `git status`.
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** ter terminado a AT02 e a AT03.
- **Entregáveis:** um commit a mais no repositório do treino.
- **Critérios de avaliação:** formativa, sem nota. Explica o que significam as linhas com `-` e com `+` e grava o commit com a mensagem pedida.
- **Evidências esperadas:** o `git log --oneline` com o novo commit.

**Enunciado.**

1. No repositório `LOG\Aula05\TreinoGit_FichaJogador`, abra o `Program.cs` e troque `int moedas = 0;` por `int moedas = 25;`. Salve.
2. `git diff`. Qual linha aparece com `-` (vermelho)? E com `+` (verde)? ______________________
3. `git add Program.cs` e `git commit -m "Começa a fase com 25 moedas"`.
4. `git log --oneline`. Execute o programa (`dotnet run`) e confira as moedas.

---

## AT07 — Apoio: roteiro da AT03 com as telas esperadas

- **Contextualização:** a mesma tarefa da AT03, com o que digitar e o que deve aparecer em cada passo.
- **Objetivo:** colocar a SA1 sob controle de versão, conferindo cada resposta do Git com a tela esperada.
- **Tempo estimado:** 30 min, com acompanhamento do docente.
- **Recursos:** os mesmos da AT03; Guia do Git, seção 12 (telas reais).
- **Conhecimentos envolvidos:** 6.2.1 Init; 6.2.2 Add; 6.2.3 Status; 6.2.4 Config; 6.2.5 Commit; 6.2.6 Log (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT03.
- **Critérios de avaliação:** os mesmos da AT03.
- **Evidências esperadas:** as mesmas da AT03.

| Passo | Digite | Deve aparecer |
|---|---|---|
| 1 | `cd` até `LOG\Aula04\SA1_FechamentoTurno` | O caminho no começo da linha termina em `SA1_FechamentoTurno>` |
| 2 | `dir` | O arquivo `SA1_FechamentoTurno.slnx` e a pasta `SA1_FechamentoTurno`. Se não aparecer o `.slnx`, você está na pasta errada |
| 3 | `git init` | `Initialized empty Git repository in ...` |
| 4 | `git status` | `No commits yet` e, em vermelho, `SA1_FechamentoTurno.slnx` e `SA1_FechamentoTurno/` (e `.vs/`, se o Visual Studio já abriu a solução) |
| 5 | `dotnet new gitignore` | `O modelo "arquivo de dotnet gitignore" foi criado com êxito.` |
| 6 | `git status` | `.gitignore` no lugar de `.vs/` |
| 7 | `git config user.name "Seu Nome"` | Nada (é normal) |
| 8 | `git config user.email "seu.email@exemplo.com"` | Nada (é normal) |
| 9 | `git add .` | Nada (é normal) |
| 10 | `git status` | Em verde, 4 arquivos: `.gitignore`, `SA1_FechamentoTurno.slnx`, `SA1_FechamentoTurno/Program.cs`, `SA1_FechamentoTurno/SA1_FechamentoTurno.csproj` |
| 11 | `git commit -m "Versão entregue da SA1"` | `[master (root-commit) ...] Versão entregue da SA1` e `4 files changed` |
| 12 | No Visual Studio: o cabeçalho com o seu nome; Ctrl+S | — |
| 13 | `git status` | Em vermelho: `modified: SA1_FechamentoTurno/Program.cs` |
| 14 | `git add .` e `git commit -m "Acrescenta o nome do autor no cabeçalho"` | `1 file changed` |
| 15 | No Visual Studio: a linha das horas efetivas; Ctrl+S; execute com 900, 27 e 45 | `Horas efetivas: 7,25 h` |
| 16 | `git add .` e `git commit -m "Mostra as horas efetivas"` | `1 file changed, 1 insertion(+)` |
| 17 | `git log --oneline` | 3 linhas, a mais nova em cima |
| 18 | `git status` | `nothing to commit, working tree clean` |

As telas de cada passo estão no Guia do Git, seção 12.

---

## Autoavaliação: o semáforo da aula

No fim da aula, pinte ou marque a cor de cada frase. **Verde**: sei fazer sozinho(a). **Amarelo**: faço com o Guia ao lado. **Vermelho**: ainda não sei.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| Sei criar um repositório e fazer o primeiro commit. | | | |
| Sei ler o `git status` e dizer o que falta para o commit. | | | |
| Sei escrever uma mensagem de commit que diz o que mudou. | | | |
| Sei para que serve o `.gitignore`. | | | |
| Entendi o desafio da SA2 e a regra das faixas da P-07. | | | |

O que eu quero rever antes da Aula 6: ____________________________________________
