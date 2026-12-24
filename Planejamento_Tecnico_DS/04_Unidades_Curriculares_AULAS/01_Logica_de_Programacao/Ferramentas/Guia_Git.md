# Guia do Git — passo a passo com telas reais

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Usado a partir da Aula 5 (LOG-A005). Capacidade LOG-CB14 e conhecimentos 6 a 6.2.6 (Plano de Curso, p. 30).

> **Sobre as telas.** Todas as telas deste guia são **reais**: comandos executados em 22/12/2026 no PowerShell, dentro do Terminal do Windows, com o Git 2.51.2 para Windows e o .NET 10. Para fazer as telas, a pasta `LOG` foi colocada na unidade `L:`; no laboratório, o caminho começa onde você criou a sua pasta `LOG`. A aluna das telas, Ana Souza, é **fictícia**, e o e-mail usa o domínio `example.com`, reservado para exemplos. Duas partes foram cobertas com uma faixa cinza: o caminho da pasta de rascunho e o nome do computador.
>
> **O código de cada commit vai ser diferente no seu computador** (por exemplo, `3e07225`). Ele depende do autor, da data e da hora.

## Sumário

1. Abrir o Terminal na pasta do projeto
2. Conferir se o Git está instalado
3. Criar o repositório: `git init`
4. Ver o estado: `git status`
5. Preparar os arquivos: `git add`
6. Dizer quem é você: `git config`
7. Gravar a versão: `git commit`
8. Ver o histórico: `git log`
9. O segundo commit: o ciclo do dia a dia
10. Ignorar as pastas `bin` e `obj`: o arquivo `.gitignore`
11. Ver o que mudou: `git diff`
12. Versionar uma solução do Visual Studio (a SA1)
13. O Git dentro do Visual Studio
14. As mensagens do Git, traduzidas
15. Problemas comuns e como resolver
16. Cartão de comandos
17. Um projeto novo na mesma solução (a partir da Aula 6)
18. Os commits da Aula 7: três faixas, recusa e fluxograma
19. Um repositório novo para o projeto da SA3 (a partir da Aula 9)
20. O commit que fecha uma etapa do projeto (a partir da Aula 10)
21. O repositório no GitHub (a partir da Aula 15)
22. Ligar e enviar pela primeira vez: `git remote` e `git push`
23. O ciclo de todo dia, com o push
24. Ver o projeto no site
25. Trazer uma cópia: `git clone`
26. Convidar uma pessoa para o repositório privado
27. Sair da conta no computador da escola
28. As mensagens do envio, traduzidas
29. Comparar dois arquivos quaisquer: `git diff --no-index` (a partir da Aula 17)
30. Criar uma *branch* e trocar: `git switch` (a partir da Aula 18)
31. Juntar e apagar no computador: `git merge` e `git branch -d`
32. Enviar a *branch*: `git push -u origin`
33. Abrir o *pull request*
34. Revisar o *pull request* de um colega
35. Responder e corrigir
36. Sugerir a linha pronta
37. Juntar no site
38. Trazer o que a equipe juntou: `git pull`
39. Executar a *branch* do colega antes de aprovar
40. As mensagens das *branches*, traduzidas
41. O conflito: provocar e ler as três marcas (a partir da Aula 19)
42. Resolver no computador, em quatro passos
43. O conflito no Visual Studio
44. O conflito no site
45. Desistir: `git merge --abort`
46. As mensagens do conflito, traduzidas

---

## 1. Abrir o Terminal na pasta do projeto

O Git é usado por **comandos** digitados no Terminal. Cada comando age na **pasta onde o Terminal está**. Por isso, o primeiro passo é sempre ir para a pasta do projeto.

**Jeito 1 — pelo Explorador de Arquivos (Windows 11).** Abra a pasta do projeto, clique com o botão direito numa área vazia e escolha **Abrir no Terminal**. *(Confira no laboratório: o item depende da versão do Windows e do Terminal instalados, pendência PEN-05.)*

**Jeito 2 — com o comando `cd`.** Abra o Terminal e digite `cd` seguido do caminho da pasta. Exemplo:

```powershell
cd C:\Users\aluno\Documents\LOG\Aula05\TreinoGit_FichaJogador
```

Confira o caminho no começo da linha (o *prompt*). Nas telas deste guia ele aparece assim:

```text
PS L:\LOG\Aula05\TreinoGit_FichaJogador>
```

**Dica:** digite as primeiras letras do nome de uma pasta e aperte **Tab**. O Terminal completa o nome.

## 2. Conferir se o Git está instalado

```powershell
git --version
```

O Terminal responde com a versão, por exemplo `git version 2.51.2.windows.1`. Se aparecer que o comando `git` não foi reconhecido, o Git não está instalado: avise o docente.

## 3. Criar o repositório: `git init`

```powershell
git init
```

O `git init` cria a pasta escondida `.git` dentro da pasta do projeto. É nela que o Git guarda o histórico. **Faça o `git init` uma vez só por projeto**, na pasta do projeto.

![git --version, git init e git status no projeto do treino](img/git_01_init_status.png)

A resposta `Initialized empty Git repository in ...` quer dizer "repositório Git vazio criado em ...".

> Não apague a pasta `.git`. Sem ela, o projeto continua, mas o histórico some.

## 4. Ver o estado: `git status`

```powershell
git status
```

O `git status` não muda nada: ele só **mostra** como estão os arquivos. Use sempre que tiver dúvida. Na tela da seção 3:

- `On branch master`: você está no ramo principal, chamado `master` (em alguns computadores aparece `main`; para esta UC tanto faz);
- `No commits yet`: ainda não há nenhuma versão gravada;
- `Untracked files`, em **vermelho**: arquivos que o Git ainda não acompanha.

## 5. Preparar os arquivos: `git add`

```powershell
git add .
```

O `git add` coloca os arquivos na **área de preparação**: é como separar o que vai entrar na próxima foto do projeto. O ponto (`.`) quer dizer "todos os arquivos desta pasta". Para um arquivo só, escreva o nome: `git add Program.cs`.

O `git add` não mostra nenhuma mensagem quando dá certo.

## 6. Dizer quem é você: `git config`

Todo commit guarda o **nome e o e-mail de quem fez**. Se o Git ainda não sabe quem é você, o primeiro commit **não é gravado**:

![O commit sem identidade: Author identity unknown](img/git_02_commit_sem_identidade.png)

A mensagem `Author identity unknown` quer dizer "identidade do autor desconhecida". Resolva com dois comandos, **dentro da pasta do projeto**, com o seu nome e o seu e-mail:

```powershell
git config user.name "Ana Souza"
git config user.email "ana.souza@example.com"
```

**Por que sem `--global`?** O Git sugere `--global`, que vale para todos os projetos daquele usuário do Windows. No laboratório, o computador é usado por várias turmas: com `--global`, o próximo aluno faria commits com o **seu** nome. Sem `--global`, a configuração vale **só para este repositório**. Por isso, faça o `git config` em **cada projeto novo** (é a última linha da mensagem: *Omit --global to set the identity only in this repository*).

No seu computador de casa, se só você usa, pode usar `--global` uma vez.

## 7. Gravar a versão: `git commit`

```powershell
git commit -m "Primeira versão da ficha do jogador"
```

O **commit** grava uma versão do projeto com uma **mensagem** que diz o que foi feito. O `-m` vem de *message*. A mensagem vai entre aspas.

![git config, git status, o primeiro commit e o git log](img/git_03_config_primeiro_commit.png)

Repare na tela:

- depois do `git add`, o `git status` mostra `Changes to be committed` e os arquivos em **verde** (`new file`): estão preparados;
- o commit responde com o ramo, o **código do commit** (`3e07225`), a mensagem e quantos arquivos e linhas entraram: `2 files changed, 18 insertions(+)`.

**Uma boa mensagem** diz **o que mudou**, começa com um verbo e cabe em uma linha: "Mostra a fase atual", "Corrige a conta dos pontos". Mensagens como "asdf", "mudanças" ou "arrumei" não ajudam ninguém a achar uma versão depois.

## 8. Ver o histórico: `git log`

```powershell
git log
```

Mostra os commits do **mais novo** para o mais antigo: o código completo do commit, o autor (`Author`), a data (`Date`) e a mensagem. Está na parte de baixo da tela da seção 7.

Para ver um commit por linha:

```powershell
git log --oneline
```

> Se o histórico for grande, o `git log` mostra uma página por vez, com `:` no pé da tela. Use as setas para rolar e aperte **q** para sair.

## 9. O segundo commit: o ciclo do dia a dia

Depois do primeiro commit, o trabalho segue sempre o mesmo ciclo:

1. **mude** o código (no Bloco de Notas ou no Visual Studio) e **salve** o arquivo;
2. `git status`: o arquivo aparece como `modified` (modificado), em vermelho;
3. `git add Program.cs`;
4. `git commit -m "mensagem que diz o que mudou"`;
5. `git log --oneline`: confira a nova linha no topo.

![O segundo commit: modified, add, commit e git log --oneline](img/git_04_segundo_commit.png)

A palavra `HEAD -> master` marca a versão em que você está agora.

## 10. Ignorar as pastas `bin` e `obj`: o arquivo `.gitignore`

Quando você executa o programa (`dotnet run` ou **F5** no Visual Studio), o .NET cria as pastas `bin` e `obj` com os arquivos compilados. Elas mudam a cada execução e **não devem** entrar no repositório: qualquer um pode criá-las de novo compilando o código.

O arquivo `.gitignore` diz ao Git o que ele deve ignorar. O .NET já tem um pronto para projetos C#:

```powershell
dotnet new gitignore
```

![bin e obj aparecem no status; depois do dotnet new gitignore, só o .gitignore](img/git_05_bin_obj_gitignore.png)

Antes do `.gitignore`, o `git status` mostrava `bin/` e `obj/`. Depois, mostra só o `.gitignore`. Grave o `.gitignore` em um commit:

![O commit do .gitignore](img/git_06_terceiro_commit.png)

> **Faça o `.gitignore` antes do primeiro `git add .`** sempre que puder. Se `bin` e `obj` já entraram num commit, veja a seção 15.

## 11. Ver o que mudou: `git diff`

Antes do `git add`, o `git diff` mostra **o que mudou** desde o último commit:

```powershell
git diff
```

![git diff: a linha das moedas antes (vermelho) e depois (verde)](img/git_07_diff.png)

- a linha com `-`, em **vermelho**, é como estava;
- a linha com `+`, em **verde**, é como ficou;
- as linhas sem sinal são o entorno, sem mudança.

## 12. Versionar uma solução do Visual Studio (a SA1)

Quando o Visual Studio cria um projeto, ele faz duas pastas com o mesmo nome:

```text
LOG\Aula04\SA1_FechamentoTurno\                  <- pasta da SOLUÇÃO: o repositório fica aqui
    SA1_FechamentoTurno.slnx                     <- arquivo da solução
    SA1_FechamentoTurno\                         <- pasta do PROJETO
        Program.cs
        SA1_FechamentoTurno.csproj
```

**Faça o `git init` na pasta de fora (a da solução)**, a que tem o arquivo `.slnx`. Assim, a solução e o projeto entram juntos.

**Passo 1 — `git init` e `git status`.** Aparece também a pasta `.vs/`: o Visual Studio a cria para guardar as suas preferências (janelas abertas, posição do cursor). Ela não deve ir para o repositório.

![git init e git status na pasta da solução: aparece .vs/](img/git_08_sa1_init_status.png)

**Passo 2 — `.gitignore`.** O mesmo `dotnet new gitignore`, **na pasta da solução**. O `.vs/` some da lista.

![Depois do .gitignore, o .vs/ some](img/git_09_sa1_gitignore.png)

**Passo 3 — `git config`, `git add .`, `git status` e o primeiro commit.** Confira que entram 4 arquivos: `.gitignore`, a solução (`.slnx`), o `Program.cs` e o `.csproj`. Nada de `bin`, `obj` ou `.vs`.

![O primeiro commit da SA1: 4 arquivos](img/git_10_sa1_primeiro_commit.png)

**Passo 4 — mudanças no Visual Studio e novos commits.** Mude o código no Visual Studio, **salve** (Ctrl+S) e volte ao Terminal. O caminho mostrado pelo `git status` inclui a pasta do projeto: `SA1_FechamentoTurno/Program.cs`.

![O segundo commit da SA1](img/git_11_sa1_segundo_commit.png)

![O terceiro commit e o histórico da SA1](img/git_12_sa1_historico.png)

## 13. O Git dentro do Visual Studio

Quando a pasta da solução é um repositório, o Visual Studio mostra isso na **barra de status** (embaixo, à direita):

- o número ao lado do ícone de commit (`3`) é a quantidade de commits do ramo;
- o lápis com `0` é o número de arquivos modificados ainda sem commit;
- `master` é o ramo atual.

Clique no **lápis** para abrir a janela **Alterações do Git**. Ela mostra o ramo, o número de commits e o link **Exibir todas as confirmações** ("confirmação" é a tradução de *commit* usada no Visual Studio).

![A janela Alterações do Git e a barra de status do Visual Studio 2026](img/vs_git_01_alteracoes_do_git.png)

Clicando no **número de commits** da barra de status, abre um menu com **Exibir Todas As Confirmações**, que abre o histórico dentro do Visual Studio.

![O menu do número de commits na barra de status](img/vs_git_02_menu_commits.png)

> Telas do Visual Studio 2026 Enterprise em português, com a solução da SA1 depois dos três commits da seção 12. O laboratório usa a edição Community (PEN-05); a barra de status e a janela Alterações do Git são as mesmas. **A janela do histórico não foi capturada** para este guia: confira no laboratório.
>
> Nesta UC, os commits são feitos **pelo Terminal**. A janela do Visual Studio serve para **ver** o estado e o histórico.

## 14. As mensagens do Git, traduzidas

O Git das telas responde em inglês, como é comum no Git para Windows (confira no laboratório). As mensagens mais comuns:

| Mensagem | Quer dizer |
|---|---|
| `Initialized empty Git repository in ...` | Repositório Git vazio criado em ... |
| `On branch master` | No ramo `master` |
| `No commits yet` | Ainda não há commits |
| `Untracked files` | Arquivos não rastreados (o Git ainda não acompanha) |
| `Changes to be committed` / `new file` | Mudanças preparadas para o commit / arquivo novo |
| `Changes not staged for commit` / `modified` | Mudanças ainda não preparadas / arquivo modificado |
| `nothing to commit, working tree clean` | Nada para gravar: tudo já está no último commit |
| `nothing added to commit but untracked files present` | Nada preparado, mas há arquivos não rastreados |
| `no changes added to commit` | Nenhuma mudança preparada (faltou o `git add`) |
| `Author identity unknown` / `Please tell me who you are` | Autor desconhecido / diga quem você é (faça o `git config`) |
| `1 file changed, 2 insertions(+), 1 deletion(-)` | 1 arquivo mudou, 2 linhas entraram e 1 saiu |
| `fatal: not a git repository` | Esta pasta não é um repositório Git |

## 15. Problemas comuns e como resolver

| O que aparece | O que aconteceu | Como resolver |
|---|---|---|
| `fatal: not a git repository (or any of the parent directories): .git` | O Terminal não está na pasta do projeto, ou faltou o `git init` | Confira o caminho no *prompt*; use `cd` até a pasta certa. Se for um projeto novo, faça o `git init` |
| `Author identity unknown` | Faltou o `git config` neste repositório | Faça os dois `git config` (seção 6) e repita o commit |
| `no changes added to commit` | Faltou o `git add` | `git add .` e repita o commit |
| `nothing to commit, working tree clean` | O arquivo não foi salvo, ou já está tudo gravado | Salve no editor (Ctrl+S) e rode `git status` de novo |
| O commit abre uma tela de texto dentro do Terminal, com linhas começando por `~` ou `#` | Faltou o `-m "mensagem"`: o Git abriu um editor de texto para você escrever a mensagem (no Git para Windows, o padrão da instalação é o Vim; confira no laboratório, PEN-05) | No Vim: aperte **Esc**, digite `:q!` e aperte **Enter**. O commit é cancelado. Repita com `-m "mensagem"` |
| O `git log` termina com `:` e não volta ao *prompt* | O histórico é maior que a tela | Aperte **q** |
| `bin/`, `obj/` ou `.vs/` aparecem no `git status` | Falta o `.gitignore` | `dotnet new gitignore` na pasta do repositório |
| `bin` e `obj` já entraram num commit | O `.gitignore` foi criado depois do `git add .` | Com o `.gitignore` já criado: `git rm -r --cached .`, depois `git add .` e `git commit -m "Tira as pastas bin e obj do repositório"` |
| Fez `git init` na pasta errada (por exemplo, em `LOG` inteira) | Uma pasta `.git` foi criada no lugar errado | Chame o docente antes de apagar qualquer coisa |

## 16. Cartão de comandos

| Comando | Para quê | Quando |
|---|---|---|
| `git --version` | Conferir se o Git está instalado | Uma vez |
| `git init` | Criar o repositório na pasta | Uma vez por projeto |
| `git config user.name "Seu Nome"` | Dizer o seu nome | Uma vez por projeto (no laboratório) |
| `git config user.email "seu@email"` | Dizer o seu e-mail | Uma vez por projeto (no laboratório) |
| `dotnet new gitignore` | Criar o `.gitignore` de projetos C# | Uma vez por projeto, antes do primeiro `git add` |
| `git status` | Ver o estado dos arquivos | Sempre que tiver dúvida |
| `git add .` | Preparar todos os arquivos mudados | Antes de cada commit |
| `git commit -m "mensagem"` | Gravar uma versão | A cada mudança que funciona |
| `git log` / `git log --oneline` | Ver o histórico | Para conferir |
| `git diff` | Ver o que mudou antes do `git add` | Antes do commit, para revisar |

## 17. Um projeto novo na mesma solução (a partir da Aula 6)

Na SA2, o programa novo fica no **mesmo repositório** da SA1, a pasta da solução `LOG\Aula04\SA1_FechamentoTurno`. Assim, o histórico mostra as duas SAs, e cada etapa vira um commit. As telas são da AT05 da Aula 6, capturadas em 22/12/2026.

### Antes: o repositório está limpo

Na pasta da solução, confira os 3 commits da Aula 5 e o `working tree clean`:

```powershell
git log --oneline
git status
```

![git log e git status antes da SA2](img/git_13_sa1_antes_da_sa2.png)

### Um arquivo novo: o fluxograma

Salve o `SA2_Fluxograma_P07.drawio` **na pasta da solução** (a do `.slnx`). O `git status` mostra o arquivo em `Untracked files`. Depois, prepare e grave:

```powershell
git status
git add SA2_Fluxograma_P07.drawio
git commit -m "Fluxograma da faixa CRÍTICO da P-07"
```

![O fluxograma entra no repositório com um commit](img/git_14_commit_do_fluxograma.png)

### Criar o projeto e colocá-lo na solução

**Feche o Visual Studio** antes. Na pasta da solução:

```powershell
dotnet new console -n SA2_AlertaP07
dotnet sln add SA2_AlertaP07
git status
```

- `dotnet new console -n SA2_AlertaP07` cria a pasta `SA2_AlertaP07` com um projeto de console novo;
- `dotnet sln add SA2_AlertaP07` escreve o projeto no arquivo da solução e responde `O projeto ‘SA2_AlertaP07\SA2_AlertaP07.csproj’ foi adicionado à solução.`;
- por isso o `git status` mostra o `SA1_FechamentoTurno.slnx` como `modified` e a pasta `SA2_AlertaP07/` em `Untracked files`.

![O projeto SA2_AlertaP07 criado e colocado na solução](img/git_15_projeto_novo_na_solucao.png)

As pastas `bin` e `obj` do projeto novo não aparecem: o `.gitignore` da seção 10 vale para todas as pastas do repositório.

### O commit do código

Abra a solução no Visual Studio, escreva o código do `SA2_AlertaP07` e salve (Guia do Visual Studio, seção 13). Depois, no Terminal:

```powershell
git add .
git status
git commit -m "Classifica a leitura da P-07 em CRÍTICO ou não"
git log --oneline
```

O `git status` mostra 3 arquivos em `Changes to be committed`: o `.slnx` modificado e os 2 arquivos novos do projeto. O histórico fica com 5 commits:

![O commit do código e o histórico com 5 commits](img/git_16_commit_do_codigo_sa2.png)

| Comando novo | Para quê | Quando |
|---|---|---|
| `dotnet new console -n Nome` | Criar um projeto de console numa pasta nova | Uma vez por projeto |
| `dotnet sln add Nome` | Colocar o projeto na solução da pasta | Logo depois de criar o projeto |
| `dotnet run --project Nome` | Executar um projeto da solução pelo Terminal | Para testar sem o Visual Studio |

| Problema | O que fazer |
|---|---|
| `O arquivo de solução (…) especificado não existe ou não há um arquivo de solução no diretório.` | O Terminal está fora da pasta da solução. Vá para a pasta do `.slnx` (seção 1) e repita. |
| O `git status` não mostra o `.drawio` | O arquivo foi salvo em outra pasta. Mova-o para a pasta da solução. |

Para saber mais: Microsoft Learn. *Comando dotnet sln*: <https://learn.microsoft.com/pt-br/dotnet/core/tools/dotnet-sln>. Acesso em: 22 dez. 2026.

---

## 18. Os commits da Aula 7: três faixas, recusa e fluxograma

Na Aula 7, o programa e o fluxograma da SA2 **já estão** no repositório. Eles mudam, e cada mudança vira um commit. As telas são da AT05 da Aula 7, capturadas em 22/12/2026.

### Antes: 5 commits e o repositório limpo

Na pasta da solução (`LOG\Aula04\SA1_FechamentoTurno`):

```powershell
git log --oneline
git status
```

![git log e git status antes da Aula 7](img/git_17_sa2_antes_da_aula7.png)

### Um arquivo que já existe: `modified`

Depois de mudar e salvar o `Program.cs` do `SA2_AlertaP07`, o `git status` mostra o arquivo em `Changes not staged for commit`, como `modified`. É diferente do `Untracked files` da Aula 6: o Git já conhece o arquivo e viu que ele mudou. O ciclo é o mesmo:

```powershell
git status
git add .
git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"
```

![O commit das três faixas](img/git_18_commit_tres_faixas.png)

O commit responde `1 file changed, 8 insertions(+), 3 deletions(-)`: no arquivo, 8 linhas entraram e 3 saíram (seção 14).

### O segundo commit: a recusa

```powershell
git add .
git commit -m "Recusa leituras fora da faixa do sensor"
```

![O commit da recusa](img/git_19_commit_recusa.png)

### O terceiro commit: o fluxograma

Depois de salvar o `SA2_Fluxograma_P07.drawio` com o mesmo nome (Guia do draw.io, seção 13), ele também aparece como `modified`:

```powershell
git status
git add SA2_Fluxograma_P07.drawio
git commit -m "Fluxograma com as três faixas e a recusa"
git log --oneline
```

O histórico fica com **8 commits**: os 3 da Aula 5, os 2 da Aula 6 e os 3 de hoje.

![O commit do fluxograma e o histórico com 8 commits](img/git_20_commit_fluxograma_e_historico.png)

| Problema | O que fazer |
|---|---|
| O `git status` mostra a pasta `SA2_VersaoAntiga_P07/` em `Untracked files` | A versão antiga foi copiada para dentro do repositório. **Antes** do `git add`, mova a pasta para `LOG\Aula07` pelo Explorador de Arquivos. |
| O `git status` não mostra o `.drawio` como `modified` | O arquivo foi salvo com outro nome ou em outra pasta. Salve de novo, com o mesmo nome, na pasta da solução. |
| O `git commit` responde `nothing to commit` | O arquivo não foi salvo. Salve (**Ctrl + S**) e repita o `git add`. |

## 19. Um repositório novo para o projeto da SA3 (a partir da Aula 9)

O Monitor de Turno é um projeto **novo**, com pasta própria (`LOG\SA3_MonitorDeTurno`). Por isso ele ganha um **repositório próprio**, separado do repositório da SA1 e da SA2. Os comandos são os da Aula 5. As telas são da AT05 da Aula 9, capturadas em 22/12/2026.

### Antes: a pasta certa

Abra o Terminal na pasta **de fora**, a que tem o arquivo `SA3_MonitorDeTurno.slnx` (seção 1). A pasta de dentro tem o mesmo nome e guarda o `Program.cs`: não é nela que o repositório nasce.

```text
LOG
└── SA3_MonitorDeTurno            <- o Terminal fica aqui
    ├── SA3_MonitorDeTurno.slnx
    └── SA3_MonitorDeTurno
        ├── Program.cs
        └── SA3_MonitorDeTurno.csproj
```

### Criar o repositório e o `.gitignore`

```powershell
git init
dotnet new gitignore
git status
```

O `.gitignore` vem **antes** do primeiro `git add`, para que `bin`, `obj` e `.vs` nunca entrem no histórico (seção 10).

![git init, dotnet new gitignore e git status](img/git_21_sa3_init_gitignore.png)

Em vermelho aparecem três itens: `.gitignore`, `SA3_MonitorDeTurno.slnx` e `SA3_MonitorDeTurno/`. Se aparecer `.vs/`, o `.gitignore` não foi criado nesta pasta.

### Dizer quem é você e preparar os arquivos

O `git config` sem `--global` vale só para este repositório. Como ele é novo, repita os dois comandos (seção 6), com o **seu** nome e o **seu** e-mail:

```powershell
git config user.name "Ana Souza"
git config user.email "ana.souza@example.com"
git add .
git status
```

![git config, git add e os 4 arquivos preparados](img/git_22_sa3_config_add.png)

São **4 arquivos** em verde.

### O primeiro commit do projeto

```powershell
git commit -m "Menu do Monitor de Turno com while"
git log --oneline
git status
```

![O primeiro commit da SA3, o histórico e o git status limpo](img/git_23_sa3_primeiro_commit.png)

O commit responde `4 files changed, 534 insertions(+)`. Quase todas essas linhas são do `.gitignore`, que é um arquivo pronto e comprido.

**Um commit por tarefa terminada e testada:** nas próximas aulas, o ciclo é o de sempre: `git status`, `git add .`, `git commit -m "..."`.

| Problema | O que fazer |
|---|---|
| O `git status` mostra arquivos de outras aulas | O `git init` foi feito na pasta `LOG`, e não na do projeto. **Não apague nada sozinho:** chame o docente. |
| O `git log` mostra os commits da SA1 | O projeto foi criado dentro da pasta da SA1. Chame o docente para mover o projeto. |
| A resposta do commit traz `Author identity unknown` | Faltou o `git config` neste repositório. Execute os dois comandos e repita o commit. |
| Aparecem arquivos de `bin` ou `obj` em verde | O `git add` veio antes do `.gitignore`. Veja a seção 10. |

## 20. O commit que fecha uma etapa do projeto (a partir da Aula 10)

O repositório do Monitor de Turno já existe (seção 19) e tem 1 commit. Quando a Etapa 1 fica pronta **e testada**, ela ganha o seu commit. Não é preciso repetir o `git init` nem o `git config`: basta o ciclo de sempre. As telas são da AT05 da Aula 10, capturadas em 23/12/2026.

### Antes: o repositório limpo

No **começo** da atividade, abra o Terminal na pasta `LOG\SA3_MonitorDeTurno` e digite `git status`. Precisa aparecer `working tree clean`. Se aparecer um arquivo modificado, é trabalho da aula anterior sem commit: grave antes de começar.

### Ver o que mudou e preparar

Depois dos testes:

```powershell
git status
git add .
git status
```

![git status com Program.cs modificado, git add e git status de novo](img/git_24_sa3_etapa1_modificado.png)

Só o `Program.cs` mudou, e por isso ele aparece sozinho. Leia o texto, e não só a cor:

- em `Changes not staged for commit`, `modified` quer dizer que o arquivo mudou e ainda não foi preparado;
- em `Changes to be committed`, ele está pronto para o commit.

### Gravar a etapa

```powershell
git commit -m "Etapa 1: leituras com recusa e resumo do turno"
git log --oneline
git status
```

![O commit da Etapa 1, o histórico com 2 commits e o git status limpo](img/git_25_sa3_etapa1_commit.png)

A resposta `1 file changed, 52 insertions(+), 5 deletions(-)` conta as linhas que entraram e as que saíram. Os números mudam com o seu código. O `git log` mostra **2 commits**, o mais novo em cima.

**A mensagem começa com o nome da etapa.** Assim, no fim do projeto, o histórico mostra as quatro etapas em ordem.

| Problema | O que fazer |
|---|---|
| `nothing to commit, working tree clean` antes do commit | O arquivo não foi salvo. No Visual Studio, salve com **Ctrl + S** e repita o `git status`. |
| O `git status` mostra `modified` depois do commit | Você mudou o código depois do `git add`. Repita o `git add .` e grave outro commit. |
| Esqueci o commit do menu na Aula 9 | Grave o menu antes de começar a Etapa 1, para o histórico ter os dois momentos. |
| Gravei com a mensagem errada | Não apague nada. Grave o próximo commit com a mensagem certa e avise o docente. |

## 21. O repositório no GitHub (a partir da Aula 15)

> **Sobre as seções 21 a 28.** Os comandos e as telas do site são reais, de 24/12/2026, com um repositório **privado** de teste e a aluna fictícia Ana Souza. O nome da conta foi trocado por `SEU-USUARIO`, e as fotos, por círculos cinza. O site está em inglês e muda de aparência de tempos em tempos: procure os mesmos nomes. **Não foram capturadas:** a criação da conta, a página de autorização no navegador e a janela do convite. Elas seguem a documentação do GitHub e precisam ser conferidas antes da aula (PEN-05).

### A conta

Cada pessoa usa a **sua** conta. O GitHub pede idade mínima de 13 anos e um e-mail válido, e permite uma conta gratuita por pessoa. Crie em <https://github.com/signup> e **confirme o e-mail**: sem isso, algumas ações ficam bloqueadas.

- O nome de usuário aparece no endereço dos seus projetos. Escolha um que você possa mostrar numa entrevista de emprego.
- Não use a mesma senha de outro site.
- Crie a conta **antes** da aula. Muitas contas novas ao mesmo tempo, na mesma rede, podem ser recusadas.

### Criar o repositório

1. Entre na sua conta e abra o formulário. Este endereço já preenche o nome e a visibilidade:

```text
https://github.com/new?name=monitor-de-turno&visibility=private
```

2. Confira os quatro lugares marcados e clique em **Create repository** (4).

<img src="img/gh_01_novo_repositorio.png" alt="O formulário Create a new repository: nome (1), visibilidade Private (2), Add README desligado (3) e o botão Create repository (4)" width="430">

| Marca | O que precisa estar | Por quê |
|---|---|---|
| 1 | O nome, em minúsculas, sem acento e com hífen | Ele vira parte do endereço |
| 2 | `Private` | Só você e quem for convidado conseguem ver |
| 3 | `Off`, e também `No .gitignore` e `No license` | O repositório precisa nascer **vazio**: o seu projeto já tem histórico |

3. A página do repositório vazio mostra o endereço (1). O botão ao lado copia.

![O repositório vazio: o endereço para copiar (1) e, embaixo, os três comandos do primeiro envio](img/gh_02_repositorio_vazio.png)

O próprio GitHub mostra os três comandos do primeiro envio. São os da próxima seção.

## 22. Ligar e enviar pela primeira vez: `git remote` e `git push`

Abra o Terminal na pasta do repositório, a mesma em que você faz os commits. O `git status` precisa dizer `working tree clean`.

### Ligar o endereço

```text
> git remote add origin https://github.com/SEU-USUARIO/monitor-de-turno.git
> git remote -v
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (fetch)
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (push)
```

O `git remote add` não responde nada quando dá certo. Confira com o `git remote -v`: o nome da conta e o do repositório estão certos?

### Enviar

```text
> git branch -M main
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/monitor-de-turno.git
 * [new branch]      main -> main
```

- `git branch -M main` dá o nome `main` à linha principal. Os commits não mudam.
- `git push -u origin main` envia tudo e guarda o destino. Da próxima vez, basta `git push`.
- Aparecem também linhas de contagem (`Enumerating objects`, `Writing objects`). São normais.

### A janela do login

Na primeira vez em cada computador, abre esta janela:

<img src="img/git_26_login_github.png" alt="A janela Connect to GitHub, com o botão Sign in with your browser e o botão Sign in with a code" width="300">

1. Clique em **Sign in with your browser** (entrar pelo navegador).
2. O navegador abre o GitHub. **Confira o endereço: `github.com`.** Entre na conta, se for preciso, e autorize.
3. Volte ao Terminal. O envio continua sozinho.

A janela pode ficar escondida atrás das outras. Se o Terminal parece parado, procure na barra de tarefas.

## 23. O ciclo de todo dia, com o push

Mudar, testar, `git add .`, `git commit`, `git push`. O `git status` diz em que ponto você está:

```text
> git commit -m "Etapa 4: README do Monitor de Turno"
[main 8d97eba] Etapa 4: README do Monitor de Turno
 1 file changed, 42 insertions(+)
 create mode 100644 README.md
> git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

`ahead ... by 1 commit` quer dizer "1 commit à frente": ele existe aqui e não está no GitHub. Envie:

```text
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   7cc6111..8d97eba  main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Tudo enviado** são as duas frases juntas: `up to date with 'origin/main'` e `working tree clean`.

## 24. Ver o projeto no site

Atualize a página do repositório (**F5**).

<img src="img/gh_03_sem_readme.png" alt="O repositório depois do primeiro envio: a lista de arquivos, 7 Commits e o pedido Add a README" width="400">

- Os arquivos são os do último commit. As pastas `bin` e `obj` não aparecem, por causa do `.gitignore`.
- Clique em **7 Commits**, no alto da lista, para ver o histórico.
- Enquanto não há README, o site oferece um botão para criar. **Não use:** o nosso README é escrito no computador e enviado com um commit. Se você criar no site, o computador fica sem esse commit, e o próximo push é recusado (seção 28).

Depois do README:

<img src="img/gh_04_com_readme.png" alt="O mesmo repositório com o README montado embaixo da lista de arquivos (a imagem mostra só o começo dele)" width="400">

O histórico, com a mensagem de cada commit (as datas do teste são simuladas):

<img src="img/gh_05_commits.png" alt="A página Commits, com as oito mensagens do Monitor de Turno, da mais nova para a mais antiga" width="330">

Clique numa mensagem para ver o que mudou: em **verde**, as linhas que entraram; em **vermelho**, as que saíram.

## 25. Trazer uma cópia: `git clone`

1. No site, clique em **Code** (1) e copie o endereço (2).

<img src="img/gh_06_botao_code.png" alt="O menu do botão Code: o botão (1), o endereço HTTPS com o botão de copiar (2) e a opção Download ZIP" width="300">

2. No Terminal, vá para a pasta **onde a cópia vai ficar** e digite:

```text
> git clone https://github.com/SEU-USUARIO/monitor-de-turno.git
Cloning into 'monitor-de-turno'...
```

3. Aparece a pasta `monitor-de-turno`, com os arquivos e o histórico. Abra o projeto nela.

| Forma | O que vem | Quando usar |
|---|---|---|
| `git clone` | Os arquivos e o histórico, já ligados ao GitHub | Para continuar o trabalho |
| **Download ZIP** | Só os arquivos de agora | Para executar o programa, sem Git |

> Não clone dentro da pasta de outro repositório. Use uma pasta de fora, como `LOG\Aula15`.

## 26. Convidar uma pessoa para o repositório privado

1. No repositório, clique em **Settings** (1), em **Collaborators** (2) e em **Add people** (3).

![A página Collaborators and teams: a aba Settings (1), o item Collaborators (2) e o botão Add people (3)](img/gh_07_convidar.png)

2. Digite o nome de usuário da pessoa e escolha na lista. **Confira letra por letra:** existem nomes parecidos.
3. Confirme. A pessoa recebe um e-mail e precisa aceitar.

O colaborador pode ver **e enviar** commits. Convide só quem trabalha com você. Para tirar alguém, use a mesma página.

O GitHub pode pedir a sua senha de novo antes de abrir essa página.

## 27. Sair da conta no computador da escola

O login da seção 22 fica guardado no Gerenciador de Credenciais do Windows. Num computador que outras pessoas usam, apague no fim da aula:

```text
> git credential-manager github list
SEU-USUARIO
> git credential-manager github logout SEU-USUARIO
> git credential-manager github list
```

O `logout` não responde nada. O último `list` vazio mostra que a conta saiu. *(Testado com uma conta inventada, sem ligação com o site.)*

No navegador, clique na sua foto, no alto da página, e em **Sign out**. Se a escola usa uma conta do Windows para cada aluno, a permissão fica separada, mas o hábito continua valendo.

## 28. As mensagens do envio, traduzidas

Todas apareceram em testes de 24/12/2026.

| Mensagem | Quer dizer | O que fazer |
|---|---|---|
| `Everything up-to-date` | Não há commit novo para enviar | Se a mudança não está no site, faltou o `git commit` |
| `remote origin already exists` | Este repositório já tem um endereço com o nome `origin` | `git remote -v`. Para trocar: `git remote set-url origin ENDERECO` |
| `remote: Repository not found` / `repository '...' not found` | O endereço não existe, ou esta conta não pode ver | Confira o endereço. Num repositório privado, veja se entrou com a conta certa |
| `error: src refspec main does not match any` | Não existe uma linha chamada `main` aqui | `git branch -M main`. Se ainda não há commit, faça o primeiro |
| `fatal: 'origin' does not appear to be a git repository` | Não há endereço ligado | `git remote add origin ENDERECO` |
| `fatal: No configured push destination` | O mesmo caso, com `git push` sozinho | O mesmo |
| `fatal: The current branch main has no upstream branch` | O Git ainda não sabe para onde enviar | `git push -u origin main` |
| `! [rejected] main -> main (fetch first)` | O GitHub tem um commit que falta aqui | Chame o docente. Se o repositório acabou de ser criado com README, crie outro, vazio, e troque o endereço |
| `fatal: destination path '...' already exists and is not an empty directory` | Já há uma pasta com esse nome | Clone em outro lugar |
| `fatal: not a git repository` | O Terminal está na pasta errada | Vá para a pasta do repositório |

> **Nunca use `git push --force`** para resolver uma recusa. Ele pode apagar commits do GitHub. Juntar dois históricos é assunto das Aulas 18 e 19.

## 29. Comparar dois arquivos quaisquer: `git diff --no-index`

O `git diff` da seção 11 compara o arquivo com o último commit. Com `--no-index`, ele compara **dois arquivos**, um com o outro, mesmo que não estejam em nenhum repositório. Serve para descobrir o que mudou entre duas cópias.

1. Abra o Terminal na pasta que contém os dois arquivos, ou as duas pastas.
2. Digite o comando e os dois caminhos. O **primeiro** é o antigo; o **segundo**, o novo:

```text
git diff --no-index lista_antes.txt lista_depois.txt
```

3. Leia a resposta:

```text
diff --git a/lista_antes.txt b/lista_depois.txt
index 1c7c260..da0e211 100644
--- a/lista_antes.txt
+++ b/lista_depois.txt
@@ -1,4 +1,4 @@
 CHURRASCO DO TIME
 Quando: domingo, 12h
-Refrigerante: 4 garrafas
+Refrigerante: 6 garrafas
 Quem leva o gelo: Leo
```

- A linha com `-` está só no primeiro arquivo. A linha com `+` está só no segundo.
- `@@ -1,4 +1,4 @@` diz em que parte do arquivo você está: a partir da linha 1, quatro linhas.
- Se a resposta não couber na tela, aperte a **barra de espaço** para descer e **q** para sair.

Para arquivos em pastas diferentes, escreva a pasta: `git diff --no-index Versao1\Program.cs Versao2\Program.cs`. A tecla **Tab** completa os nomes.

| O que aparece | Quer dizer |
|---|---|
| Nada | Os dois arquivos são iguais |
| `error: Could not access '...'` | O nome ou a pasta está errado |
| Nada, mas você sabe que são diferentes | Faltou o `--no-index`, e a pasta está dentro de um repositório: o Git comparou cada arquivo com o próprio histórico |

*(Testado em 24/12/2026, com o Git 2.51.2.)*

## 30. Criar uma *branch* e trocar: `git switch` (a partir da Aula 18)

> **Sobre as seções 30 a 40.** Os comandos e as telas são reais, de 24/12/2026, com o Git 2.51.2 e um repositório **privado** de teste. O exemplo é a **cantina do time**, um programa de poucas linhas. O nome da conta foi trocado por `SEU-USUARIO`, o e-mail por `seu-email@example.com`, e as fotos, por círculos cinza. **Uma conta só fez os dois papéis**, o de quem escreve e o de quem revisa. Por isso, nas telas, quem comenta aparece como `Author`, e as opções **Approve** e **Request changes** estão apagadas: o GitHub não deixa ninguém aprovar o próprio pedido. Na sua equipe, elas ficam disponíveis. **Não foi testado:** aprovar com uma segunda conta. Esse passo segue a documentação do GitHub.

A *branch* é uma linha separada para fazer uma mudança. A linha principal se chama `main`.

```text
> git switch -c melhoria-total
Switched to a new branch 'melhoria-total'
> git branch
  main
* melhoria-total
```

- `git switch -c NOME` cria a *branch* e já leva você para ela.
- `git branch` mostra todas. O **asterisco** está na atual.
- `git switch NOME`, sem o `-c`, vai para uma que já existe. Para voltar: `git switch main`.

**O nome** diz qual é a mudança, em minúsculas, com hífen, sem espaço e sem acento: `melhoria-total`.

**Os arquivos mudam.** Quando você troca de *branch*, o Git troca o conteúdo dos arquivos da pasta. Antes de trocar:

1. grave a mudança com `git add .` e `git commit`;
2. feche o arquivo no Bloco de Notas. No Visual Studio, aceite recarregar quando ele perguntar.

**Comece da `main` atualizada.** A *branch* nova sai do ponto em que você está. Se já trabalhou em outra, volte antes: `git switch main` e `git pull` (seção 38).

### Comecei a mudar e esqueci de criar a *branch*

Ainda não fez o commit? Crie agora. A mudança vai junto:

```text
> git switch -c melhoria-leituras
Switched to a new branch 'melhoria-leituras'
```

Já fez o commit na `main`, mas não enviou? O mesmo comando resolve: a *branch* nova nasce com o seu commit. Siga na seção 32 e, daí em diante, não trabalhe mais na `main`.

## 31. Juntar e apagar no computador: `git merge` e `git branch -d`

Numa equipe, quem junta é o *pull request* (seção 37). Sozinho, ou sem internet, use o `git merge`.

1. Vá para a *branch* que **recebe** a mudança:

```text
> git switch main
Switched to branch 'main'
```

2. Junte, dizendo de onde vem:

```text
> git merge treino-escanteio
Updating fe3fcd6..bfdbfff
Fast-forward
 plano_de_jogo.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

3. A *branch* já juntada pode ser apagada. Os commits continuam no histórico:

```text
> git branch -d treino-escanteio
Deleted branch treino-escanteio (was bfdbfff).
```

Se a *branch* **não** foi juntada, o Git recusa:

```text
> git branch -d treino-lateral
error: the branch 'treino-lateral' is not fully merged
hint: If you are sure you want to delete it, run 'git branch -D treino-lateral'
```

O `-D` maiúsculo apaga mesmo assim. O trabalho dela vai embora: use só quando tiver certeza.

## 32. Enviar a *branch*: `git push -u origin`

```text
> git push -u origin melhoria-total
remote: Create a pull request for 'melhoria-total' on GitHub by visiting:
remote:      https://github.com/SEU-USUARIO/cantina-do-time/pull/new/melhoria-total
To https://github.com/SEU-USUARIO/cantina-do-time.git
 * [new branch]      melhoria-total -> melhoria-total
```

O `-u` é só na primeira vez de cada *branch*. Nos próximos envios, basta `git push`.

A `main` da nuvem não mudou. Para a mudança chegar lá, é preciso o *pull request*.

## 33. Abrir o *pull request*

1. No site, abra o repositório. Logo depois do envio, aparece um aviso amarelo. Clique em **Compare & pull request** (1):

![O aviso amarelo: melhoria-total had recent pushes, e o botão Compare & pull request (1)](img/gh_08_aviso_pull_request.png)

2. Preencha o pedido:

<img src="img/gh_09_abrir_pull_request.png" alt="O formulário Open a pull request: base main e compare melhoria-total (1), o título (2), a descrição em três partes (3) e o botão Create pull request (4)" width="560">

| Marca | O que é | Confira |
|---|---|---|
| 1 | `base`, quem recebe, e `compare`, quem traz a mudança | `base: main` e a **sua** *branch* em `compare` |
| 2 | O título | Diz o que mudou, sem abrir o código |
| 3 | A descrição | O que mudou, por que e como você testou |
| 4 | **Create pull request** | Só depois de ler tudo |

Os dois asteriscos (`**O que mudou**`) deixam o texto em negrito.

**O aviso amarelo sumiu?** Ele só aparece por um tempo. Vá em **Pull requests**, **New pull request**, e escolha a sua *branch* em `compare`. O endereço que o `git push` mostrou leva ao mesmo lugar.

**Errei o título.** Use o lápis ao lado dele. A descrição se edita nos três pontinhos, em **Edit**.

## 34. Revisar o *pull request* de um colega

1. Abra o repositório, a aba **Pull requests** e o pedido do colega. Leia o título e a descrição.
2. Clique em **Files changed** (1). Verde entrou; vermelho saiu. Passe o mouse na linha que você quer comentar: aparece um **+** azul (2). Clique nele.

<img src="img/gh_10_files_changed.png" alt="A aba Files changed (1) e as duas linhas novas em verde, com o botão azul de mais na linha 7 (2)" width="520">

3. Escreva o comentário (1): o que você **viu**, **por quê** e uma **sugestão**. Clique em **Start a review** (2):

<img src="img/gh_11_comentario_na_linha.png" alt="A caixa de comentário na linha 7, com o texto sobre o 8.40 solto (1) e o botão Start a review (2)" width="470">

| Botão | O que faz |
|---|---|
| **Start a review** | Começa a revisão. O comentário fica `Pending`: só você vê, até enviar |
| **Add review comment** | Aparece a partir do segundo comentário. Junta mais um à mesma revisão |
| **Comment** | Publica só aquele comentário, na hora |

4. Terminou? Clique em **Submit review**, no alto da página. Escreva o comentário geral (1), com o que está bom, escolha uma opção (2) e envie (3):

<img src="img/gh_12_enviar_revisao.png" alt="O painel Finish your review: o comentário geral (1), as opções Comment, Approve e Request changes (2) e o botão Submit review (3)" width="520">

| Opção | Quer dizer |
|---|---|
| **Comment** | "Deixei comentários." Não aprova nem barra |
| **Approve** | "Li, e pode juntar" |
| **Request changes** | "Precisa mudar antes de juntar" |

> **Esqueci de enviar!** Enquanto aparecer `Pending`, o colega não vê nada. É o esquecimento mais comum.

## 35. Responder e corrigir

1. No seu *pull request*, a aba **Conversation** mostra a revisão. Cada comentário tem uma caixa de resposta (1) e o botão **Resolve conversation** (2):

<img src="img/gh_13_conversa.png" alt="A conversa: o comentário geral, o comentário na linha 7, a caixa Reply (1) e o botão Resolve conversation (2)" width="540">

2. No computador, confira com `git branch` se está na **sua** *branch*. Corrija, execute e envie:

```text
> git add .
> git commit -m "Revisão: constante e nome do total"
[melhoria-total 8e96d58] Revisão: constante e nome do total
 1 file changed, 4 insertions(+), 2 deletions(-)
> git push
```

O *pull request* se atualiza sozinho. **Não abra outro.**

3. Responda no site, dizendo o que fez (1). A marca `Outdated` (2) avisa que a linha comentada já mudou. Quem comentou confere e clica em **Resolve conversation** (3):

<img src="img/gh_14_resposta_e_correcao.png" alt="A resposta de quem escreveu (1), a marca Outdated (2) e o botão Resolve conversation (3). Embaixo, uma conversa já marcada como Resolved" width="520">

## 36. Sugerir a linha pronta

Quando a mudança é pequena, quem revisa pode escrever a linha pronta. Na caixa de comentário da linha, use este bloco:

````text
O total aparece sem a moeda. Na tela, parece que são 25 copos.

```suggestion
Console.WriteLine($"Total: R$ {t:F2}");
```
````

O site mostra a troca, em vermelho e verde. Quem escreveu o código lê e, se concordar, clica em **Apply suggestion** (1) e em **Commit changes**:

<img src="img/gh_16_sugestao.png" alt="A sugestão: a linha antiga em vermelho, a nova em verde, e o botão Apply suggestion (1)" width="520">

> **Aceitou uma sugestão no site? Faça `git pull` antes de mexer no computador.** O commit nasceu na nuvem, e o seu computador ainda não tem. Sem o `git pull`, o próximo envio é recusado.

## 37. Juntar no site

Antes, confira: todo comentário tem resposta, o programa executa e quem revisou disse que pode.

1. No fim da aba **Conversation**, clique em **Merge pull request** (1).
2. O site mostra a mensagem do commit. Clique em **Confirm merge** (2).
3. Clique em **Delete branch** (3). Ela já foi juntada.

<img src="img/gh_15_juntar.png" alt="Três momentos: o botão Merge pull request (1), o botão Confirm merge (2) e, depois de juntar, o botão Delete branch (3)" width="520">

- O segundo passo mostra o **e-mail da sua conta**. Lembre disso se estiver com a tela no projetor.
- Se aparecer `This branch has conflicts that must be resolved`, pare. É o assunto da Aula 19.
- **Revert**, que aparece depois, abre um pedido para desfazer. Não use sem combinar.

Os pedidos já juntados continuam guardados, com a conversa, em **Pull requests**, **Closed** (1):

<img src="img/gh_17_lista_fechados.png" alt="A lista de pull requests, com o filtro Closed (1) e os pedidos já juntados" width="560">

## 38. Trazer o que a equipe juntou: `git pull`

O site juntou na `main` da **nuvem**. No seu computador, traga:

```text
> git switch main
> git pull
Updating d7e3c09..90db341
Fast-forward
 Cantina/Program.cs | 4 ++++
 1 file changed, 4 insertions(+)
```

Todos da equipe fazem isso, e não só quem juntou. `Already up to date` quer dizer que não havia nada novo.

Para ver o desenho das *branches*:

```text
> git log --oneline --graph
*   90db341 Merge pull request #6 from SEU-USUARIO/melhoria-total
|\
| * 8e96d58 Revisão: constante e nome do total
| * 3abcd24 Update Cantina/Program.cs
| * cd79dfb Mostra o total do pedido
|/
*   d7e3c09 (...)
```

O commit `Update Cantina/Program.cs` é o da sugestão aceita no site. Aperte `q` se a lista não couber na tela.

Por fim, apague no computador a *branch* que o site já juntou: `git branch -d melhoria-total`.

## 39. Executar a *branch* do colega antes de aprovar

Ler é bom; ler e executar é melhor. Com o seu trabalho já gravado:

```text
> git fetch
 * [new branch]      melhoria-leituras -> origin/melhoria-leituras
> git switch melhoria-leituras
branch 'melhoria-leituras' set up to track 'origin/melhoria-leituras'.
Switched to a new branch 'melhoria-leituras'
```

O `git fetch` pergunta à nuvem o que há de novo, sem mexer nos seus arquivos. Execute no Visual Studio, confira e volte para a sua: `git switch NOME-DA-SUA-BRANCH`.

## 40. As mensagens das *branches*, traduzidas

Todas apareceram em testes de 24/12/2026.

| Mensagem | Quer dizer | O que fazer |
|---|---|---|
| `fatal: a branch named '...' already exists` | Já existe uma *branch* com esse nome | Vá para ela, sem o `-c` |
| `fatal: invalid reference: mian` | Não existe uma *branch* com esse nome | Confira a grafia com `git branch` |
| `M  Program.cs`, depois do `git switch` | A mudança não gravada veio junto para a outra *branch* | Se foi sem querer, volte e grave antes de trocar |
| `error: Your local changes (...) would be overwritten by checkout` | A troca apagaria uma mudança que você não gravou. O Git não trocou | `git add .` e `git commit`. Depois, troque |
| `merge: ... - not something we can merge` | O nome da *branch* está errado, ou ela já foi apagada | `git branch` |
| `error: the branch '...' is not fully merged` | Ela tem trabalho que ainda não foi juntado | Confira. Se fez o PR, faça `git switch main` e `git pull` antes |
| `fatal: The current branch ... has no upstream branch` | É o primeiro envio desta *branch* | `git push -u origin NOME` |
| `! [rejected] ... (fetch first)` na sua *branch* | O site tem um commit que falta aqui, como o de uma sugestão aceita | `git pull` e depois `git push` |
| `Your branch is behind 'origin/main' by 3 commits` | A nuvem tem 3 commits que você não tem | `git pull` |
| `Your branch is ahead of 'origin/main' by 1 commit`, na `main` | Você gravou direto na `main` | Não envie. Veja a seção 30, "esqueci de criar a *branch*" |

### Cartão de comandos da equipe

| Quando | Comando |
|---|---|
| Começar uma mudança | `git switch main`, `git pull`, `git switch -c NOME` |
| Gravar e enviar pela primeira vez | `git add .`, `git commit -m "..."`, `git push -u origin NOME` |
| Corrigir depois da revisão | `git add .`, `git commit -m "Revisão: ..."`, `git push` |
| Depois que o PR foi juntado | `git switch main`, `git pull`, `git branch -d NOME` |
| Onde eu estou? | `git branch` e `git status` |

<div style="break-before: page"></div>

## 41. O conflito: provocar e ler as três marcas

*(A partir da Aula 19. Respostas e telas reais de 24/12/2026.)*

O exemplo é a cantina do time. Duas *branches* mudaram a **mesma linha**: `tamanho-do-copo` já foi juntada na `main`, e `copo-com-granola` ainda não. Na *branch* que falta, traga a `main`:

```text
> git switch main
> git pull
> git switch copo-com-granola
> git merge main
Auto-merging Cantina/Program.cs
CONFLICT (content): Merge conflict in Cantina/Program.cs
Automatic merge failed; fix conflicts and then commit the result.
```

`CONFLICT` quer dizer: "duas mudanças no mesmo lugar, e eu não sei escolher". O `git status` mostra em que arquivo:

```text
> git status
On branch copo-com-granola
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both modified:   Cantina/Program.cs
```

`both modified` é "os dois lados mudaram". Dentro do arquivo, o Git deixou três marcas:

```text
Console.WriteLine("CANTINA DO TIME");
<<<<<<< HEAD
Console.WriteLine($"Copos de açaí com granola: {copos}");
=======
Console.WriteLine($"Copos de açaí de 300 ml: {copos}");
>>>>>>> main
double total = PrecoDoAcai * copos;
```

| Marca | Quer dizer |
|---|---|
| `<<<<<<< HEAD` | Começa aqui o que está na **sua** *branch* |
| `=======` | A divisória |
| `>>>>>>> main` | Termina aqui o que **está chegando**, da `main` |

## 42. Resolver no computador, em quatro passos

1. **Leia.** O que cada lado queria? Se não souber, pergunte a quem escreveu.
2. **Escreva** a versão que atende aos dois. Apague as três marcas e salve:

```csharp
Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí de 300 ml com granola: {copos}");
double total = PrecoDoAcai * copos;
```

3. **Execute** e confira os casos de teste. Compilar não basta: um lado pode ter sumido sem aviso.
4. **Grave e envie:**

```text
> git add .
> git status
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)
> git commit -m "Junta a main: tamanho e granola"
[copo-com-granola 1317485] Junta a main: tamanho e granola
> git push
```

- O `git add` avisa ao Git que o arquivo está resolvido. O `git commit` termina a junção.
- **O Git não procura marcas esquecidas.** Se sobrar uma, ele grava assim mesmo. Antes do `git add`, procure por `<<<<` no arquivo (Ctrl + F).
- Digite sempre a mensagem com `-m`. Um `git commit` sozinho, aqui, abre um editor de texto dentro do Terminal.

No desenho, o commit de mesclagem é o ponto em que as duas linhas se encontram:

```text
> git log --oneline --graph -4
*   1317485 Junta a main: tamanho e granola
|\
| *   964b629 Merge pull request #7 from SEU-USUARIO/tamanho-do-copo
| |\
| | * 874dc19 Mostra o tamanho do copo
| |/
* / dc29644 Mostra que vem com granola
|/
```

## 43. O conflito no Visual Studio

Ao abrir o arquivo, o Visual Studio avisa no alto que há conflito e sublinha as três marcas em vermelho. Enquanto elas estiverem ali, o programa não compila: é um erro `CS8300` para cada marca.

<img src="img/vs_git_03_conflito.png" alt="O arquivo Program.cs no Visual Studio, com o aviso O arquivo contém conflitos de mesclagem e as três marcas sublinhadas" width="600">

**O jeito desta UC é editar o texto aqui mesmo:** apague as marcas, escreva a versão que fica, salve e execute.

A janela **Alterações do Git** (menu **Exibir**) mostra o arquivo em **Alterações Não Mescladas**. O botão **Anular** desiste da junção, como o `git merge --abort`:

<img src="img/vs_git_04_nao_mescladas.png" alt="A janela Alterações do Git: Mesclagem em andamento com conflitos, o botão Anular e, em Alterações Não Mescladas, o arquivo Program.cs" width="230">

**Para conhecer: o Editor de Mesclagem.** O link **Abrir o Editor de Mesclagem** mostra os dois lados em cima e o resultado embaixo. A caixa ao lado de cada linha escolhe aquele lado, e **Aceitar Mesclagem** termina:

<img src="img/vs_git_05_editor_de_mesclagem.png" alt="O Editor de Mesclagem: em cima, à esquerda, a linha da main; à direita, a da copo-com-granola; embaixo, o resultado" width="620">

> As caixas escolhem um dos lados. Quando a resposta é uma linha nova, como a da cantina, é preciso digitar na janela do resultado.
>
> *Esta tela foi aberta em 24/12/2026. O uso das caixas segue a documentação da Microsoft: resolver um conflito por aqui não foi testado, e as aulas não dependem desta tela.*

## 44. O conflito no site

O *pull request* avisa que não dá para juntar (1), e o botão **Merge pull request** fica desligado (2):

<img src="img/gh_18_conflito_no_pedido.png" alt="O aviso This branch has conflicts that must be resolved (1), o arquivo Cantina/Program.cs e o botão Merge pull request desligado (2)" width="560">

O aviso pode demorar alguns segundos. Se a página estava aberta, aperte F5.

O botão **Resolve conflicts** abre um editor no próprio site, com as mesmas três marcas:

<img src="img/gh_19_editor_do_site.png" alt="O editor do site, com as três marcas, os botões Accept current change, Accept incoming change e Accept both changes, e Mark as resolved desligado" width="560">

> **Para código, resolva no computador.** O site não executa o programa. Guarde o editor do site para um texto, como o README.

Depois do `git push` com a resolução, o commit aparece no pedido (1), o aviso muda (2) e o botão liga (3):

<img src="img/gh_20_conflito_resolvido.png" alt="O commit Junta a main: tamanho e granola (1), o aviso No conflicts with base branch (2) e o botão Merge pull request ligado (3)" width="560">

## 45. Desistir: `git merge --abort`

Não sabe quem tem razão, ou abriu na *branch* errada? Desista. O arquivo volta ao que era antes do `git merge`:

```text
> git merge --abort
> git status
On branch main
nothing to commit, working tree clean
```

- Só funciona **antes** do `git commit` que termina a junção.
- O que você digitou para resolver é apagado. O que já estava gravado, nas duas *branches*, continua lá.

## 46. As mensagens do conflito, traduzidas

Todas apareceram em testes de 24/12/2026.

| Mensagem | Quer dizer | O que fazer |
|---|---|---|
| `CONFLICT (content): Merge conflict in ...` | Duas mudanças no mesmo lugar desse arquivo | Os quatro passos da seção 42 |
| `both modified: ...` | Os dois lados mudaram esse arquivo | Abra e procure `<<<<` |
| `All conflicts fixed but you are still merging` | Tudo resolvido, mas falta terminar | `git commit -m "Junta ..."` |
| `error: Committing is not possible because you have unmerged files` | Você tentou gravar sem o `git add` | Confira o arquivo e faça `git add .` |
| `fatal: cannot switch branch while merging` | Há uma junção aberta | Termine com `git commit`, ou desista com `git merge --abort` |
| `error: Merging is not possible because you have unmerged files` | Você pediu outra junção com uma aberta | Igual à anterior |
| `fatal: There is no merge to abort` | Não há junção aberta, ou ela já foi gravada | Veja o `git status` |
| `Already up to date` no `git merge main` | A sua *branch* já tem tudo da `main` | Confira se fez `git pull` na `main`. Num trio, veja se o conflito já não foi resolvido por alguém |
| `error CS8300: Marcador de conflito de mesclagem encontrado` | Sobrou uma marca no código | Procure `<<<<`, `====` e `>>>>` |
| `This branch has conflicts that must be resolved`, no site | O pedido não pode ser juntado ainda | Traga a `main` para a sua *branch* e resolva (seção 41) |

### Cartão do conflito

| Quando | Comando |
|---|---|
| Trazer a `main` para a minha *branch* | `git switch main`, `git pull`, `git switch NOME`, `git merge main` |
| Ver o que falta resolver | `git status` |
| Gravar a resolução | `git add .`, `git commit -m "Junta ..."`, `git push` |
| Desistir | `git merge --abort` |

## Referências

- CHACON, Scott; STRAUB, Ben. *Pro Git*. 2. ed. Apress, 2014. Versão em português, capítulos 1 e 2. Disponível em: <https://git-scm.com/book/pt-br/v2>. Acesso em: 22 dez. 2026.
- GIT. *Reference* (documentação dos comandos `git init`, `git add`, `git status`, `git config`, `git commit`, `git log`, `git diff` e do arquivo `gitignore`). Disponível em: <https://git-scm.com/docs>. Acesso em: 22 dez. 2026.
- GITHUB. *Criar um repositório*; *Adicionando o código localmente hospedado no GitHub*; *Convidar colaboradores para um repositório pessoal*; *Armazenando suas credenciais de GitHub em cache no Git*. Disponível em: <https://docs.github.com/pt>. Acesso em: 24 dez. 2026. Os endereços de cada página estão nas referências da Aula 15.
- GITHUB. *Como criar uma solicitação de pull*; *Revisões de pull request*; *Fazer comentários em uma pull request*; *Incorporando feedback em sua pull request*; *Mesclar uma solicitação de pull*. Disponível em: <https://docs.github.com/pt/pull-requests>. Acesso em: 24 dez. 2026. Os endereços de cada página estão nas referências da Aula 18.
- GITHUB. *Conflitos de mesclagem*; *Resolver um conflito de merge usando a linha de comando*; *Resolvendo um conflito de mesclagem no GitHub*. Disponível em: <https://docs.github.com/pt/pull-requests>. Acesso em: 24 dez. 2026. Os endereços de cada página estão nas referências da Aula 19.
- MICROSOFT LEARN. *Resolver conflitos de mesclagem no Visual Studio*. Disponível em: <https://learn.microsoft.com/pt-br/visualstudio/version-control/git-resolve-conflicts>. Acesso em: 24 dez. 2026.
- MICROSOFT LEARN. *Sobre o Git no Visual Studio*. Disponível em: <https://learn.microsoft.com/pt-br/visualstudio/version-control/git-with-visual-studio>. Acesso em: 22 dez. 2026.
- MICROSOFT LEARN. *Modelos padrão do .NET para 'dotnet new'* (modelo `gitignore`). Disponível em: <https://learn.microsoft.com/pt-br/dotnet/core/tools/dotnet-new-sdk-templates>. Acesso em: 22 dez. 2026.
