# Guia do docente — tutorial para aplicar a Aula 5 (LOG-A005) · v0.1

> **Uso do docente.** Este guia é um tutorial. Ele segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas reais do Git.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_005.md`;
> - lista de verificação do repositório: `../Avaliacao/Criterios_e_Instrumentos_Aula_005.md`;
> - guia da ferramenta: `../../Ferramentas/Guia_Git.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (43 slides).
>
> **Sobre as telas.**
>
> - As telas do Terminal foram capturadas em 22/12/2026, no Terminal do Windows com o PowerShell, com o Git 2.51.2 para Windows. Elas usam a pasta `LOG` na unidade `L:` e a aluna fictícia Ana Souza.
> - As faixas cinzas cobrem o caminho da pasta de rascunho e o nome do computador.
> - As telas do Visual Studio são do Visual Studio 2026 **Enterprise**. A escola usa a edição **Community**: confira no laboratório (PEN-05).
> - Os códigos dos commits (por exemplo `3e07225`) são diferentes em cada computador e em cada execução.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-4 | Devolutiva da SA1 | O que acertou e o que rever na prova | Lista de verificação e autoavaliação comentadas; folha de recuperação | Lê o comentário; o projeto da SA1 abre |
| E2 | 25 | 5-11 | Por que versionar; **Atividade 1** — Cópias, servidor ou Git? | Ponto de salvamento; evolução do controle de versão; as palavras do Git | Slides; caderno | Acertar 8 de 10 na AT01 |
| E3 | 50 | 12-22 | Demonstração do placar do futsal; **Atividade 2** — O treino de Git | Os seis comandos (init, status, add, config, commit, log) e o `.gitignore` | **Terminal**, fazendo junto; Bloco de Notas | 3 commits com o próprio nome no `git log` |
| — | 15 | — | Intervalo (sem slide próprio; deixe o 22 na tela) | — | — | — |
| E4 | 50 | 23-30 | **Atividade 3** — A SA1 sob controle de versão; **Atividade 4** — O repositório do colega | Repositório de uma solução; um commit por melhoria; ler o histórico de outra pessoa | **Terminal**; Visual Studio | AT03 com R1 a R6; AT04 com as 2 mensagens ruins achadas |
| E5 | 50 | 31-39 | Apresentação da SA2; **Atividade 5** — A tabela das faixas da P-07 | A situação-problema; decisões como perguntas em ordem; o valor-limite | Slides; caderno, em dupla | 9 de 10 leituras certas; perguntas começando por CRÍTICO |
| E6 | 30 | 40-43 | Correção da AT05; conferência do repositório; semáforo; próxima aula | Corrigir explicando; conferir o próprio trabalho | Slides; Terminal; Visual Studio (histórico) | Ficha corrigida; repositório conferido; semáforo marcado |

Soma: 20 + 25 + 50 + 50 + 50 + 30 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que se espera do aluno e como conduzir. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir no laboratório (PEN-05):
    - o **Git para Windows** (`git --version` no Terminal) e o **.NET 10** (`dotnet --version`);
    - o **Terminal** do Windows. O Explorador tem o item **Abrir no Terminal** quando se clica com o botão direito numa pasta? Se não tiver, a turma usa o `cd` (Guia do Git, seção 1);
    - o nome do ramo depois do `git init`: `master` ou `main`. As telas mostram `master`;
    - o idioma das mensagens do Git. As telas estão em inglês; a tabela de tradução está no Guia do Git, seção 14;
    - o editor que o Git abre num commit sem `-m`. O padrão da instalação do Git para Windows é o Vim (Guia do Git, seção 15).
- [ ] Conferir se algum computador já tem uma identidade global do Git (`git config --global user.name`).
    - Se responder um nome, o commit do passo 6 da AT02 **não** vai recusar.
    - O aluno faz o `git config` do passo 7 mesmo assim: a configuração do repositório vale mais que a global.
    - Retirar a identidade global de um computador do laboratório é uma decisão do responsável pelo laboratório: combine com ele.
- [ ] Combinar onde a pasta `LOG` fica entre uma aula e outra: no computador, num pen drive ou na rede.
    - O repositório da SA1 continua nas Aulas 6 a 8. Ele vai junto quando se copia a **pasta inteira**, porque a pasta escondida `.git` fica dentro dela.
    - Se os computadores são limpos entre as aulas, essa combinação é obrigatória.
- [ ] Fazer você mesmo, num computador do laboratório, a AT02, a AT03 e a AT04, seguindo este tutorial e comparando com o Gabarito.

### Um dia antes

- [ ] Preparar a **devolutiva da SA1** (combinada na Aula 4; Critérios da Aula 5, seção 6). Para cada aluno:
    - a lista de verificação da prova preenchida;
    - a autoavaliação com um comentário: uma frase sobre um ponto forte e uma sobre o que rever.
- [ ] Separar a folha `../../Aula_004/Avaliacao/Recuperacao_SA1_Embalagem.pdf` para quem tem algum "não atende".
- [ ] Compactar a pasta `Codigo_Fonte` num arquivo `.zip` e colocá-lo na pasta compartilhada ou no pen drive.
    - Assim a pasta escondida `.git` dos repositórios prontos vai junto (`Codigo_Fonte/LEIA-ME.md`).
    - **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Imprimir:
    - o caderno de atividades (`Atividades/Atividades_Aula_005.pdf`), ou pelo menos a AT01, a AT05 e a última página (semáforo);
    - a lista de verificação do repositório (`Avaliacao/Criterios_e_Instrumentos_Aula_005.md`, seções 2 e 8).
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor:
    - copiar `Material_do_Docente/Demonstracao_PlacarFutsal` para uma pasta de trabalho, por exemplo `LOG\Demonstracao`;
    - abrir o Terminal nessa pasta;
    - aumentar a fonte do Terminal para a turma ler: Ctrl e a tecla **+**.
- [ ] Deixar o Visual Studio aberto, para a E4 e a E6.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT02, a AT03 e a AT04 no laboratório | 1h30 | 20 min |
| Preparar os comentários da devolutiva da SA1 (20 alunos) | já contado na Aula 4 | o mesmo |
| Conferir os repositórios na aula (cerca de 2 min por aluno) | dentro dos 30 min da AT03 | o mesmo |
| Contar os semáforos e anotar as leituras com mais erros na AT05 | 20 min | 20 min |

---

## 3. Passo a passo da aula

### E1 — Devolutiva da SA1 (20 min · slides 1 a 4)

1. **Slides 1 a 3 (3 min).** Mostre os três momentos da aula e as cinco atividades. Diga que o programa da SA1 continua: hoje ele ganha um histórico.
2. **Entregue as folhas (4 min · slide 4).** Cada aluno recebe:
    - a lista de verificação da prova (CR03, CR04 e CR05);
    - a autoavaliação com o seu comentário.
3. **Comente para a turma os dois erros que mais apareceram na prova (5 min).** Não diga quem errou.
4. **Leitura individual e dúvidas (6 min).** Peça que cada um compare o que marcou na autoavaliação com o que você comentou. Circule e responda.
5. **Recuperação e projeto (2 min).**
    - Entregue a folha `Recuperacao_SA1_Embalagem` a quem tem algum "não atende". A data e a forma seguem o Regimento e o calendário (PEN-04). Não anuncie nota nem peso.
    - Peça que todos criem a pasta `LOG\Aula05`.
    - Peça que confiram se a pasta `LOG\Aula04\SA1_FechamentoTurno` está no computador: ela é a base da AT03.

> Quem não tem o projeto da SA1 faz a variante do enunciado da AT03 (com o `SA1_ponto_de_partida.txt`). Anote o nome para combinar a recuperação.

### E2 — Por que versionar (25 min · slides 5 a 11)

1. **O problema (2 min · slide 5).** Pergunte: "quem já salvou um trabalho como final, final2, agora vai?". À direita está o histórico real da SA1 que a turma vai fazer na AT03.
2. **O ponto de salvamento (3 min · slide 6).** Peça exemplos de jogos com salvamento. Leia a tabela: commit é o ponto salvo; a mensagem é o nome do salvamento.
3. **A evolução (3 min · slide 7).** Use a figura: cópias manuais, centralizado, distribuído. Pergunte: "e se o servidor sair do ar?". Hoje o repositório é local; o remoto fica para outra aula.
4. **De onde veio o Git (3 min · slide 8).** Só os fatos do capítulo 1 do Pro Git, citado no slide. Não invente números de uso.
5. **As palavras (3 min · slide 9).** Repositório, commit, pasta de trabalho, área de preparação, histórico, código do commit, ramo. No Visual Studio em português, commit é "confirmação".
6. **O caminho de toda mudança (3 min · slide 10).** A analogia da foto: o `git add` escolhe quem entra na foto; o `git commit` tira a foto.

#### Atividade 1 — Cópias, servidor ou Git? (AT01 · 8 min · slide 11)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | As etapas da evolução do controle de versão; o que faz cada comando; a ordem do primeiro commit. |
| **Ferramenta a ser utilizada** | Caderno de atividades (AT01) e caneta. |
| **O que esperar do aluno** | Acertar pelo menos 8 dos 10 itens e dizer por que o Git é distribuído. |

**Como conduzir:**

- 5 minutos para responderem sozinhos.
- 3 minutos de correção oral, pedindo o porquê de cada item (respostas no Gabarito, seção 1).
- No item 9, aceite o `git add` antes do `git config`: o config só precisa vir antes do commit.
- Anote quantos acertaram 8 ou mais.

### E3 — Git no Terminal (50 min · slides 12 a 22)

1. **Os seis comandos (2 min · slide 12).** Leia a tabela na ordem de uso. A ementa (PC p. 30) lista init, add, status, config, commit e log.
2. **Abrir o Terminal na pasta (2 min · slide 13).** Mostre os dois jeitos: o Explorador e o `cd`. Aponte o caminho no começo da linha: o Git age na pasta onde o Terminal está.

#### Demonstração: o placar do futsal (9 min · slide 14)

No projetor, no Terminal aberto na sua cópia de `Demonstracao_PlacarFutsal`. Digite devagar e **leia em voz alta** cada resposta. As saídas abaixo são reais (teste de 22/12/2026).

1. Crie o repositório e o `.gitignore`:

```powershell
git init
dotnet new gitignore
```

Respostas:

- `Initialized empty Git repository in .../Demonstracao_PlacarFutsal/.git/`;
- `O modelo "arquivo de dotnet gitignore" foi criado com êxito.`

2. Configure a identidade **deste** repositório:
    - use `Docente` e `docente@example.com`;
    - nunca o seu e-mail pessoal no projetor;
    - os dois comandos não respondem nada.

```powershell
git config user.name "Docente"
git config user.email "docente@example.com"
```

3. `git status`. Em vermelho, em `Untracked files`, aparecem 3 arquivos: `.gitignore`, `Demonstracao_PlacarFutsal.csproj` e `Program.cs`. Diga: "o Git está vendo os arquivos, mas ainda não guarda nenhum".
4. `git add .` e `git status` de novo. Os mesmos 3 arquivos aparecem em verde, como `new file:`, em `Changes to be committed`. **Mostre o vermelho virando verde.**
5. Grave o primeiro commit:

```powershell
git commit -m "Primeira versão do placar"
```

Resposta: `[master (root-commit) 8432899] Primeira versão do placar` e `3 files changed, 501 insertions(+)`.

- São 501 linhas porque o `.gitignore` sozinho tem 484.
- O código `8432899` vai ser outro no seu computador.

6. Abra o `Program.cs` (`notepad Program.cs`) e acrescente no fim as linhas abaixo. Salve.

```csharp

int totalGols = golsA + golsB;
Console.WriteLine($"Total de gols: {totalGols}");
```

7. `git status`: em vermelho, `modified:   Program.cs`. Pergunte: "o que falta para essa mudança entrar no histórico?".
8. Grave a segunda versão:

```powershell
git add .
git commit -m "Mostra o total de gols da partida"
```

Resposta: `[master 7d4644d] Mostra o total de gols da partida` e `1 file changed, 3 insertions(+)`. São 3 linhas: a linha em branco e as duas novas.

9. `git log --oneline` mostra dois commits, o mais novo em cima:

```text
7d4644d Mostra o total de gols da partida
8432899 Primeira versão do placar
```

> O exemplo pronto que os alunos recebem (`Codigo_Fonte/Exemplo_PlacarFutsal`) tem um terceiro commit, "Mostra o tempo de jogo". Se um aluno quiser ver um histórico maior, ele roda `git log` nessa pasta.

**Boas mensagens (2 min · slide 15).** Leia a tabela das mensagens ruins e boas. Diga que a entrega da SA2 pede mensagens que descrevem a mudança (critério CR05).

#### Atividade 2 — O treino de Git com a ficha do jogador (AT02 · 35 min · slides 16 a 22)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Os seis comandos iniciais; ler a resposta do Git; o `.gitignore`. |
| **Ferramenta a ser utilizada** | **Terminal** (PowerShell), Bloco de Notas, projeto `TreinoGit_FichaJogador`, Guia do Git (seções 1 a 10). |
| **O que esperar do aluno** | 3 commits com as mensagens pedidas e o próprio nome no `git log`. Saber explicar o vermelho e o verde do `git status`. |

**Como conduzir:**

- Faça **cada passo** no projetor, junto com a turma, e espere todos antes de seguir.
- O slide 17 fica no projetor com o roteiro. Avance os slides 18 a 22 (telas esperadas) conforme a turma chega em cada parte.

**Antes de começar (3 min).**

- Cada aluno descompacta o `.zip` e copia a pasta `TreinoGit_FichaJogador` para `LOG\Aula05`.
- Depois abre o Terminal nela: Guia do Git, seção 1.

**Parte 1 — passos 1 a 10 (15 min · slides 18 a 20).**

1. Passos 1 a 4: `git --version`, `git init` e `git status`. Confira com o slide 18.

    ![git --version, git init e git status no treino](../../Ferramentas/img/git_01_init_status.png)

    - Em vermelho aparecem `Program.cs` e `TreinoGit_FichaJogador.csproj`.
    - Se aparecer `fatal: not a git repository`, o Terminal está na pasta errada: confira o caminho no começo da linha.

2. Passos 5 e 6: `git add .` e a tentativa de commit. **O erro é proposital.** Pare a turma e leia a mensagem com eles (slide 19):
    - `Author identity unknown` quer dizer "autor desconhecido";
    - o Git sugere `--global`. No laboratório, **sem** `--global`: o próximo aluno do computador gravaria com o nome deste.

    ![O commit recusado: Author identity unknown](../../Ferramentas/img/git_02_commit_sem_identidade.png)

3. Passos 7 a 10: os dois `git config` com o nome e o e-mail do aluno, `git status` em verde, o commit e o `git log` (slide 20). Peça que cada um aponte o próprio nome em `Author`.

    ![git config, o primeiro commit e o git log](../../Ferramentas/img/git_03_config_primeiro_commit.png)

**Parte 2 — passos 11 a 14 (7 min · slide 21).**

1. `notepad Program.cs` abre o Bloco de Notas.
2. No **fim** do arquivo, a turma acrescenta `Console.WriteLine("Fase atual: 1 - Floresta");` e salva com Ctrl+S.
3. O `git status` mostra `modified:   Program.cs`.
4. `git add Program.cs` e `git commit -m "Mostra a fase atual"`. O `git log --oneline` mostra 2 linhas.

![modified, git add, git commit e git log --oneline](../../Ferramentas/img/git_04_segundo_commit.png)

> Quem esquecer de salvar verá `nothing to commit, working tree clean` no `git status`. Pergunte: "o Bloco de Notas ainda mostra um asterisco no título?".

**Parte 3 — passos 15 a 19 (10 min · slide 22).**

1. `dotnet run` mostra a ficha do jogador (Raio, 3 vidas, 0 moedas, fase 1 - Floresta).
2. O `git status` mostra `bin/` e `obj/` em vermelho. Diga: "essas pastas são feitas de novo a cada compilação. Não entram no repositório".
3. `dotnet new gitignore` e `git status`: as duas pastas somem e aparece só `.gitignore`.
4. `git add .gitignore` e `git commit -m "Ignora as pastas bin e obj"`. O `git log --oneline` mostra 3 commits.

![bin e obj no git status; depois do dotnet new gitignore](../../Ferramentas/img/git_05_bin_obj_gitignore.png)

**Fechamento (dentro dos 35 min).**

- Dê uma volta rápida pela sala e confira o `git log --oneline` de cada um.
- Anote **quantos** chegaram aos 3 commits com o próprio nome (Critérios, seção 7). Se menos da metade chegou, indique a AT07 na E4 a quem travou.
- Quem terminar antes faz o "se der tempo": troca o nome do jogador e faz um 4º commit.

### Intervalo (15 min)

Não há slide de intervalo: deixe o slide 22 na tela. Não conta na carga horária.

### E4 — A SA1 no Git (50 min · slides 23 a 30)

1. **Uma solução tem duas pastas (3 min · slide 23).**
    - Peça à turma que abra `LOG\Aula04\SA1_FechamentoTurno` no Explorador e encontre o arquivo `.slnx`.
    - O `git init` é feito **nessa** pasta, a de fora.
    - Se for feito na pasta de dentro, o `.slnx` fica de fora do repositório.

#### Atividade 3 — A SA1 sob controle de versão (AT03 · 30 min · slides 24 a 27)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | `git init` na pasta certa de uma solução; o `.gitignore` com `.vs`, `bin` e `obj`; um commit por melhoria. |
| **Ferramenta a ser utilizada** | **Terminal**; Visual Studio para editar e salvar; o projeto da SA1 (`LOG\Aula04`); Guia do Git, seção 12. |
| **O que esperar do aluno** | 3 commits com o próprio nome; mensagens que dizem o que mudou; `git status` com `working tree clean`. |

**Como conduzir.** Agora a turma faz sozinha, pelo enunciado do caderno. Avance os slides 25 a 27 conforme a maioria avança.

1. **Passos 1 a 3 (slide 25).**
    - `git init` e `git status` na pasta da solução. Em vermelho aparecem `.vs/`, `SA1_FechamentoTurno.slnx` e `SA1_FechamentoTurno/`. O `.vs/` só aparece se a solução já foi aberta no Visual Studio neste computador.
    - Depois do `dotnet new gitignore`, o `.vs/` some.

    ![git init e git status na pasta da solução](../../Ferramentas/img/git_08_sa1_init_status.png)

2. **Passos 4 a 6 (slide 26).** O `git config`, o `git add .` e a conferência dos **4 arquivos** em verde, antes do commit:
    - `.gitignore`;
    - `SA1_FechamentoTurno.slnx`;
    - `SA1_FechamentoTurno/Program.cs`;
    - `SA1_FechamentoTurno/SA1_FechamentoTurno.csproj`.

    Se aparecer `bin`, `obj` ou `.vs`, o aluno para e chama você. A correção está no Gabarito, seção 3.

    ![O primeiro commit da SA1 com 4 arquivos](../../Ferramentas/img/git_10_sa1_primeiro_commit.png)

3. **Passos 7 a 10 (slide 27).** As duas melhorias, cada uma com o seu commit:
    - **o nome do autor:** uma linha de comentário no topo do `Program.cs`;
    - **as horas efetivas na tela:** com `:F2`. Com o caso 1 (900, 27 e 45), deve aparecer `Horas efetivas: 7,25 h`. Se aparecer 7,2, o aluno usou `:F1`; o porquê está no Gabarito, seção 3.

    ![O terceiro commit e o git log da SA1](../../Ferramentas/img/git_12_sa1_historico.png)

**Conferência com a lista R1 a R6 (durante os 30 min).** Quando o aluno chamar, confira no Terminal dele (cerca de 2 min). O procedimento está nos Critérios, seção 2:

```powershell
git log
git log --oneline
git status
git ls-files
```

- Para cada item que falta, faça **uma pergunta**, sem dar a resposta. Por exemplo: "o `git status` mostra um arquivo em vermelho. O que falta para ele entrar no histórico?".
- Quem não for conferido hoje é conferido no início da Aula 6.
- Quem travar recebe a AT07: o mesmo roteiro, com a tela esperada em cada passo.
- Quem terminar antes faz a AT06 (`git diff`).

> **Não deixe o aluno apagar sozinho uma pasta `.git` feita no lugar errado.** O risco é apagar a pasta do projeto. Faça com ele (Gabarito, seção 3).

#### O Git dentro do Visual Studio (2 min · slide 28)

1. Abra no Visual Studio a solução da SA1 de um aluno voluntário que já tem os 3 commits.
2. Mostre a barra de status, embaixo à direita:
    - o número de commits (3);
    - o lápis, com o número de arquivos mudados;
    - o ramo (`master`).
3. Clique no lápis para abrir a janela **Alterações do Git**.

    ![A janela Alterações do Git e a barra de status](../../Ferramentas/img/vs_git_01_alteracoes_do_git.png)

4. Diga: nesta UC, os commits são feitos no Terminal; o Visual Studio serve para conferir.
5. A janela do histórico (**Exibir todas as confirmações**) fica para a E6.

> A janela do histórico **não foi capturada** para o material: o menu aparece no slide 28, mas a janela que ele abre, não. Abra-a ao vivo e confira na edição Community do laboratório (PEN-05).

#### Atividade 4 — O repositório do colega (AT04 · 15 min · slides 29 e 30)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Ler o histórico e o estado de um repositório de outra pessoa; avaliar mensagens de commit; gravar só o que deve entrar. |
| **Ferramenta a ser utilizada** | **Terminal**; projeto `AT04_RepositorioDoColega` (do colega fictício Bruno Lima); `git log -p -1` e `git diff`. |
| **O que esperar do aluno** | Achar as 2 mensagens ruins e reescrevê-las; achar o arquivo modificado e o não rastreado; gravar só o `Program.cs`. |

**Como conduzir:**

- 10 min em dupla, com o slide 30 na tela.
- Depois, 5 min de correção pelas perguntas do caderno (respostas no Gabarito, seção 4).
- Nunca dê a resposta: pergunte "o que o `git status` mostra?".

Esta é a tela que a dupla deve ver nas perguntas 1 e 5. A imagem é **só para você**: não está nos slides nem no caderno.

![git log --oneline e git status no repositório do colega](img/tutorial_at04_repositorio_colega.png)

- As duas mensagens que não dizem o que mudou são `asdf` e `mudanças`.
- O `Program.cs` está modificado. O `anotacoes.txt` é novo e não rastreado: é um lembrete do Bruno e **não** entra no repositório.
- Depois do commit da dupla, o `git log --oneline` mostra 5 commits. O `git status` ainda mostra o `anotacoes.txt`, porque ele não foi adicionado.
- Lembre: o `git config` é por repositório. Quem esquecer verá `Author identity unknown` de novo.

### E5 — A SA2 começa (50 min · slides 31 a 39)

1. **Apresentação da SA2 (15 min · slides 31 a 35).**
    - **Slide 31.** Na SA1, o programa calculou; na SA2, ele vai decidir.
    - **Slide 32: a situação.**
        - A prensa P-07 tem dois sensores.
        - Os operadores leram errado a tabela impressa, e a linha teve uma parada não programada.
        - Pergunte: "por que uma tabela impressa pode ser lida errado?". Guarde as respostas para a AT05.
    - **Slide 33: a regra.**
        - Destaque o **"ou"**: basta um sensor para acionar a faixa.
        - Destaque o **"maior ou igual"**: o valor do limite pertence à faixa de cima.
        - Diga que os limites foram criados para a situação didática e **não são norma técnica** (LOG-SA2, seção 17).
    - **Slide 34: o desafio e os resultados esperados** (LOG-SA2, seções 10 e 11).
    - **Slide 35: as quatro aulas.** A entrega é na Aula 8. O repositório precisa ter pelo menos 4 commits com boas mensagens (CR05), e os 3 de hoje já contam. Não anuncie nota nem peso (PEN-04).
2. **Decidir com perguntas de sim ou não (8 min · slides 36 e 37).**
    - Faça a barra de energia com a turma: 80, 25 e 0.
    - Pergunte o resultado com energia 26 (OK) e com energia 1 (PERIGO).
    - No slide 37, mostre o que acontece se a pergunta "≤ 25?" vier primeiro: energia 0 daria PERIGO.
    - **Não** diga ainda que, na P-07, o erro mais comum é testar ATENÇÃO antes de CRÍTICO. A dupla descobre isso na Parte D.

#### Atividade 5 — A tabela das faixas da P-07 (AT05 · 27 min nesta etapa · slides 38 e 39)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Aplicar a regra das faixas a leituras; o valor-limite e o "maior ou igual"; a decisão como perguntas em ordem. |
| **Ferramenta a ser utilizada** | Caderno (AT05), lápis e borracha; Material Teórico, seções 10 a 12. Sem computador. |
| **O que esperar do aluno** | Pelo menos 9 das 10 leituras certas; `double` para as leituras e `string` para a faixa; perguntas que começam por CRÍTICO. |

**Como conduzir:**

- Leia o slide de abertura (2 min) e forme as duplas.
- Deixe o slide 39 na tela durante os 25 min de trabalho.
- Circule. Nas leituras exatamente no limite (70,0; 85,0; 7,0; 11,0), pergunte "por quê?".
- Anote nas fichas o que observar do pensamento analítico (Critérios, seção 4). **Não atribua nível hoje** (decisão aprovada com a v0.1).
- A correção (10 min) acontece na E6.

> As leituras são dados demonstrativos criados para a atividade, não medições reais. As respostas estão no Gabarito, seção 5. **Não projete o Gabarito.**

### E6 — Fechamento (30 min · slides 40 a 43)

1. **Correção da AT05 (10 min · slide 40).**
    - A tabela do slide está **vazia**: preencha-a ao vivo com as respostas das duplas.
    - Comece pelas leituras no limite (2, 5, 6 e 7) e pela 3 (69,9 e 6,9).
    - Confira no Gabarito, seção 5, aberto só na sua tela.
    - Depois, pergunte as outras cinco rapidamente.
    - Recolha as fichas e anote as leituras com mais erros: elas abrem a Aula 6.
2. **Confira o seu repositório (10 min · slide 41).**
    - Cada aluno roda, na pasta da SA1, `git log --oneline`, `git status` e `git ls-files`, e marca R1 a R6 sozinho (7 min).
    - Depois, abra no Visual Studio a janela do histórico (**Exibir todas as confirmações**) no repositório de um voluntário e mostre os 3 commits com autor e data (3 min).
3. **O semáforo (5 min · slide 42).** Os alunos marcam as cinco frases da última página do caderno (3 min). Depois, recolha as folhas (2 min).
4. **Próxima aula (5 min · slide 43).**
    - Na Aula 6, as perguntas de sim ou não de hoje viram `if/else` em C#, e cada etapa vira um commit no mesmo repositório da SA1.
    - Lembre a turma de não apagar a pasta `LOG\Aula04\SA1_FechamentoTurno`.
    - Lembre de levar a pasta, se ela não fica no computador (combinado da seção 2).

---

## 4. Problemas de laboratório e como resolver

| Problema | O que fazer |
|---|---|
| `git` não é reconhecido como comando | O Git não está instalado ou o Terminal foi aberto antes da instalação. Feche e abra o Terminal. Se continuar, avise o responsável pelo laboratório (PEN-05). |
| `fatal: not a git repository (or any of the parent directories): .git` | O Terminal está em outra pasta, ou faltou o `git init`. Confira o caminho no começo da linha e use `cd`. |
| O commit do passo 6 da AT02 **não** recusou | O computador tem uma identidade global do Git, e o commit foi gravado com o nome dela (`git log`). No treino, recomece **com** o aluno: apague a pasta escondida `.git` do `TreinoGit_FichaJogador`; faça `git init`, os dois `git config` e siga do passo 5. |
| O commit abriu uma tela de texto com `~` no começo das linhas | Faltou o `-m "mensagem"`. No Vim: **Esc**, digite `:q!` e **Enter**. Repita com `-m`. |
| O `git log` termina com `:` e não volta | Aperte **q**. |
| `bin`, `obj` ou `.vs` entraram no primeiro commit | Gabarito, seção 3: `dotnet new gitignore`, `git rm -r --cached .`, `git add .` e um commit. |
| `git init` na pasta errada (a de dentro, `Aula04` ou `LOG`) | Faça **com** o aluno: mostre os itens ocultos no Explorador e apague só a pasta `.git` errada. Depois, refaça na pasta da solução (Gabarito, seção 3). |
| O aluno não vê a pasta `.git` no Explorador | Ela é escondida. Aparece em Exibir → Mostrar → Itens ocultos. Não é preciso vê-la para usar o Git. |
| O ramo aparece como `main`, não `master` | É a configuração da instalação. Está certo: só muda o nome. |
| O Git responde em português | Use a tabela do Guia do Git, seção 14, no sentido inverso. Confira as telas no laboratório antes da aula (PEN-05). |

---

## 5. Registro depois da aula

1. Preencher o registro da aula (`../Avaliacao/Criterios_e_Instrumentos_Aula_005.md`, seção 8):
    - quantos "sim" de R1 a R6 cada aluno teve;
    - se a conferência foi na Aula 5 ou fica para a 6;
    - quem usou a AT07;
    - quem recebeu a recuperação da SA1.
2. Anotar as contagens da observação: AT01, AT02, AT04 e AT06 (Critérios, seção 7).
3. Guardar as anotações do pensamento analítico das duplas na AT05 (Critérios, seção 4). Elas entram na rubrica do CR06 na Aula 8.
4. Contar os vermelhos de cada frase do semáforo. A Aula 6 começa pela frase com mais vermelhos e pelas leituras da AT05 com mais erros.
5. Combinar com a coordenação a data da recuperação da SA1 (PEN-04), se ainda não estiver definida.
