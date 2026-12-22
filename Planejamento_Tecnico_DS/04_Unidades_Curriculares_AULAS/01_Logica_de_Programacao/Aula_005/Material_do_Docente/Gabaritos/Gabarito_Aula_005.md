# Gabarito — Aula 5 (LOG-A005) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.** As saídas abaixo são **reais**: os fluxos de cada atividade foram executados em 22/12/2026 com o Git 2.51.2 para Windows e o .NET SDK 10.0.100 (`_fontes/codigo_a005.py testar`). A aluna dos testes, Ana Souza, e o colega da AT04, Bruno Lima, são fictícios. **Os códigos dos commits (por exemplo, `e8ed8df`) são diferentes em cada computador**, porque dependem do autor e da hora. Só os do Exemplo_PlacarFutsal e da AT04 são fixos, porque esses repositórios vêm prontos.
>
> Repositório de referência do treino, com os 4 commits da AT02 (incluindo o passo "se der tempo"): `Codigo/TreinoGit_FichaJogador_concluido`.

---

## 1. AT01 — Cópias, servidor ou Git?

| Item | Resposta | Comentário |
|---|---|---|
| 1 | D | No distribuído, cada computador tem o histórico completo. |
| 2 | C | Cópias manuais com nomes diferentes. |
| 3 | S | O ponto fraco do centralizado: tudo depende do servidor. |
| 4 | D | O Git é distribuído. |
| 5 | F | O `git status` só mostra. Não muda nada. |
| 6 | V | Versão, autor, data e mensagem. |
| 7 | F | O `git init` é feito **uma vez** por projeto. |
| 8 | V | Verde = preparado (`Changes to be committed`). |
| 9 | 4, 1, 3, 2 | `git init` → `git config` → `git add .` → `git commit`. Aceite `git add .` antes do `git config`: o `git config` só precisa vir antes do commit. |
| 10 | `git log` | Aceite também `git log --oneline`. |

---

## 2. AT02 — O treino de Git com a ficha do jogador

| Passo | Resposta esperada (saída real) |
|---|---|
| 4 | Em vermelho, em `Untracked files`: `Program.cs` e `TreinoGit_FichaJogador.csproj`. |
| 6 | `Author identity unknown` e `*** Please tell me who you are.`: o Git pede o nome e o e-mail. **O erro é proposital**: é a hora de explicar o `git config` sem `--global`. |
| 9 | `[master (root-commit) e8ed8df] Primeira versão da ficha do jogador` e `2 files changed, 18 insertions(+)`. |
| 10 | `Author: Ana Souza <ana.souza@example.com>`: o nome do aluno. |
| 12 | Em vermelho: `modified:   Program.cs`, em `Changes not staged for commit`. |
| 13 | `[master 830c34d] Mostra a fase atual` e `1 file changed, 1 insertion(+)`. |
| 14 | 2 linhas. |
| 15 | `Jogador: Raio` / `Vidas: 3` / `Moedas: 0` / `Fase atual: 1 - Floresta`. |
| 16 | `bin/` e `obj/`. |
| 17 | Só o `.gitignore` aparece; `bin/` e `obj/` somem. A resposta do comando: `O modelo "arquivo de dotnet gitignore" foi criado com êxito.` |
| 18 | `1 file changed, 484 insertions(+)` e `create mode 100644 .gitignore`. |
| 19 | 3 linhas: `Ignora as pastas bin e obj`, `Mostra a fase atual`, `Primeira versão da ficha do jogador`. |
| Se der tempo | `Troca o nome do jogador`: `1 file changed, 1 insertion(+), 1 deletion(-)`. A linha trocada conta como uma que sai e uma que entra. |

**Erros que aparecem no treino:**

- **Terminal na pasta errada** (`fatal: not a git repository`) no passo 4: conferir o *prompt*.
- **Esqueceu de salvar** no Bloco de Notas: o `git status` do passo 12 responde `nothing to commit, working tree clean`.
- **`git commit` sem `-m`**: abre o editor de texto do Git no Terminal. No Vim: Esc, `:q!`, Enter (Guia do Git, seção 15).
- **Usou `--global`**: no fim da aula, `git config --global --unset user.name` e `git config --global --unset user.email`.

---

## 3. AT03 — A SA1 sob controle de versão

| Passo | Resposta esperada (saída real) |
|---|---|
| 2 | `No commits yet`; em vermelho: `.vs/`, `SA1_FechamentoTurno.slnx` e `SA1_FechamentoTurno/`. Se o aluno ainda não abriu a solução no Visual Studio neste computador, o `.vs/` não aparece. |
| 3 | `.gitignore` no lugar de `.vs/`. |
| 5 | Em verde: `.gitignore`, `SA1_FechamentoTurno.slnx`, `SA1_FechamentoTurno/Program.cs`, `SA1_FechamentoTurno/SA1_FechamentoTurno.csproj`. |
| 6 | `[master (root-commit) b36fca4] Versão entregue da SA1` e `4 files changed, 532 insertions(+)`. O número de linhas varia com o tamanho do programa de cada aluno. |
| 7 | `modified:   SA1_FechamentoTurno/Program.cs`; o commit responde `1 file changed, 2 insertions(+), 1 deletion(-)`. Por que "2 e 1", se só entrou uma linha? No teste, o arquivo começa com uma marca invisível (BOM, a assinatura UTF-8, que fica grudada na 1ª linha). Ao inserir uma linha antes dela, o Git vê a antiga 1ª linha "sair" e voltar como 2ª. Se no laboratório aparecer só `1 insertion(+)`, também está certo. |
| 9 | A tela com o caso 1 mostra `Horas efetivas: 7,25 h`, entre a produção por hora (120,4) e o atingimento da meta (90,9 %). O commit: `1 file changed, 1 insertion(+)`. |
| 10 | 3 commits e `nothing to commit, working tree clean`. |

Saída real do `git log --oneline` no teste (os códigos dos commits mudam a cada execução: nas telas do Guia do Git e dos slides, feitas em outra execução, aparecem `4920682`, `1d87f99` e `5d88b95`):

```text
35a2fc4 Mostra as horas efetivas
720d384 Acrescenta o nome da autora no cabeçalho
b36fca4 Versão entregue da SA1
```

**Por que `:F2` nas horas efetivas?** 7,25 está exatamente no meio entre 7,2 e 7,3. O `:F1` do .NET mostra **7,2** (arredonda o meio para o número par, como os 92,25 da Aula 4). Com `:F2`, aparece 7,25.

**Problema mais comum: `bin`, `obj` ou `.vs` dentro do commit** (o aluno fez o `git add .` antes do `.gitignore`). Teste real: o primeiro commit levou **26 arquivos**, entre eles `.vs/...`, `SA1_FechamentoTurno/bin/Debug/net10.0/SA1_FechamentoTurno.dll` e `.exe`. Correção, na pasta da solução:

```powershell
dotnet new gitignore
git rm -r --cached .
git add .
git commit -m "Tira as pastas bin, obj e .vs do repositório"
```

Resposta real: `26 files changed, 484 insertions(+), 832 deletions(-)`, com `delete mode` em cada arquivo de `bin`, `obj` e `.vs`. Depois, o `git ls-files` mostra só os 4 arquivos certos. O `git rm --cached` tira os arquivos **do repositório**, não do disco. O histórico fica com 2 commits: para a lista de verificação (R3), o aluno ainda precisa das duas melhorias.

**`git init` na pasta errada:**

- **Na pasta do projeto** (a de dentro): o `git status` não mostra o `.slnx`. Com o aluno, apagar a pasta escondida `.git` dessa pasta (Explorador → Exibir → Mostrar → Itens ocultos) e refazer na pasta da solução.
- **Em `LOG` ou `Aula04`**: o `git status` mostra as pastas de todas as aulas. Mesma correção. Não deixe o aluno apagar sozinho: o risco é apagar a pasta do projeto.

**Aluno sem o projeto da SA1** (variante do enunciado): o repositório fica com `Versão inicial do fechamento do turno`, `Acrescenta o nome do autor no cabeçalho` e `Mostra o aviso de versão em construção`. Atende R1 a R6 da mesma forma.

---

## 4. AT04 — O repositório do colega

| Pergunta | Resposta |
|---|---|
| 1 | 4 commits. |
| 2 | Bruno Lima (`bruno.lima@example.com`). Todos em 22/12/2026, das 08:10 às 09:05. |
| 3 | `asdf` e `mudanças`. |
| 4 | `asdf` (`aadc720`) acrescentou o cálculo e a linha do **aproveitamento**. Boa mensagem: `Mostra o aproveitamento da campanha`. `mudanças` (`25d107b`) trocou `int vitorias = 5;` por `int vitorias = 6;`. Boa mensagem: `Atualiza as vitórias para 6`. Aceite qualquer mensagem que comece com verbo e diga o que mudou. |
| 5 | Modificado: `Program.cs` (em `Changes not staged for commit`). Novo, não rastreado: `anotacoes.txt` (em `Untracked files`). |
| 6 | Uma linha no fim: `Console.WriteLine($"Derrotas: {derrotas}");`. |
| 7 | É um lembrete do Bruno ("Lembrar: mostrar o saldo de gols na próxima versão."). Não é parte do programa: não precisa entrar no repositório. Aceite "entra" se a dupla justificar que a equipe precisa ver o lembrete: o ponto é **decidir** e não gravar tudo sem olhar. |
| 8 | `git add Program.cs` e, por exemplo, `git commit -m "Mostra as derrotas"`. Resposta real: `[master 39ed01c] Mostra as derrotas` e `1 file changed, 1 insertion(+)`. Quem esquecer o `git config` recebe o `Author identity unknown`: a configuração é por repositório. |
| 9 | 5 commits. O `git status` ainda mostra `anotacoes.txt` em `Untracked files`, porque ele não foi adicionado (e não está no `.gitignore`). |

Saída real dos passos 4 a 6:

```text
commit aadc72013dc47c9e8d5eab824c7caaeccad879c2
Author: Bruno Lima <bruno.lima@example.com>
Date:   Tue Dec 22 08:25:00 2026 -0300

    asdf

diff --git a/Program.cs b/Program.cs
...
 Console.WriteLine($"Pontos: {pontos}");
+double aproveitamento = pontos * 100.0 / (jogos * 3);
+Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
```

```text
    mudanças
...
-int vitorias = 5;
+int vitorias = 6;
```

O commit `mudanças` só trocou o número de vitórias, e os jogos passaram de 10 para 11. Pergunta para a correção: "Essa mudança é um dado novo (o time ganhou mais um jogo) ou a correção de um erro? A mensagem ajudaria a saber."

Execução do programa depois do commit (saída real): `Jogos: 11` / `Pontos: 20` / `Aproveitamento: 60,6 %` / `Derrotas: 3`.

Ponto para a discussão: o `git log` agora mostra dois autores (o Bruno nos 4 primeiros commits e um da dupla no 5º). É assim que a equipe sabe quem fez cada parte.

---

## 5. AT05 — A tabela das faixas da P-07

**Parte A**

| Leitura | Temperatura (°C) | Vibração (mm/s) | Faixa | Limite? | Por quê |
|---|---|---|---|---|---|
| 1 | 65,0 | 4,2 | NORMAL | | 65 < 70 e 4,2 < 7 |
| 2 | 70,0 | 3,0 | ATENÇÃO | L | 70 ≥ 70: "maior **ou igual**" inclui o 70 |
| 3 | 69,9 | 6,9 | NORMAL | | Quase no limite, mas 69,9 < 70 e 6,9 < 7 |
| 4 | 84,9 | 6,5 | ATENÇÃO | | 84,9 ≥ 70, mas 84,9 < 85 |
| 5 | 85,0 | 2,0 | CRÍTICO | L | 85 ≥ 85 |
| 6 | 60,0 | 7,0 | ATENÇÃO | L | Só a vibração aciona: 7 ≥ 7 ("ou") |
| 7 | 72,0 | 11,0 | CRÍTICO | L | A vibração 11 ≥ 11 aciona CRÍTICO, mesmo com a temperatura só na faixa de ATENÇÃO |
| 8 | 90,0 | 12,5 | CRÍTICO | | Os dois sensores acima do limite de CRÍTICO |
| 9 | 55,0 | 10,9 | ATENÇÃO | | 10,9 ≥ 7, mas 10,9 < 11 |
| 10 | 86,0 | 8,0 | CRÍTICO | | 86 ≥ 85 |

Resumo: NORMAL 1 e 3; ATENÇÃO 2, 4, 6 e 9; CRÍTICO 5, 7, 8 e 10. Leituras exatamente no limite: 2, 5, 6 e 7.

**Erros mais prováveis:** leitura 2 ou 5 como a faixa de baixo (tratar "≥" como ">"); leitura 6 ou 9 como NORMAL (olhar só a temperatura); leitura 7 como ATENÇÃO (parar na temperatura); leitura 3 como ATENÇÃO (arredondar 69,9 para 70).

**Parte B**

| Dado | Tipo | Por quê |
|---|---|---|
| Temperatura do óleo | `double` | Tem casas decimais (69,9; 84,9) |
| Vibração | `double` | Tem casas decimais (6,9; 10,9) |
| Faixa | `string` | É um texto: "NORMAL", "ATENÇÃO" ou "CRÍTICO" |

**Parte C** (resposta esperada):

1. A temperatura é maior ou igual a 85 **ou** a vibração é maior ou igual a 11? Sim → **CRÍTICO**. Não → pergunta 2.
2. A temperatura é maior ou igual a 70 **ou** a vibração é maior ou igual a 7? Sim → **ATENÇÃO**. Não → **NORMAL**.

Aceite as perguntas separadas por sensor (quatro perguntas: T ≥ 85? V ≥ 11? T ≥ 70? V ≥ 7?), desde que as duas de CRÍTICO venham antes das duas de ATENÇÃO.

**Parte D** (exemplo de resposta): "Leitura 5 (85 °C e 2,0 mm/s): se o programa perguntasse primeiro 'temperatura ≥ 70?', a resposta seria sim e ele mostraria ATENÇÃO. Mas 85 é CRÍTICO. A máquina estaria em situação crítica e o operador veria só um aviso." Servem também as leituras 7, 8 e 10.

---

## 6. AT06 — O que mudou? (`git diff`)

Saída real (no teste, o nome do jogador já tinha sido trocado para "Trovão" no passo "se der tempo" da AT02; quem não fez o passo vê `"Raio"`):

```text
diff --git a/Program.cs b/Program.cs
index 500dd43..6745bbc 100644
--- a/Program.cs
+++ b/Program.cs
@@ -1,7 +1,7 @@
 // Treino de Git: a ficha do jogador
 string jogador = "Trovão";
 int vidas = 3;
-int moedas = 0;
+int moedas = 25;
```

- Linha com `-` (vermelho): `int moedas = 0;`, como estava.
- Linha com `+` (verde): `int moedas = 25;`, como ficou.
- Commit: `1 file changed, 1 insertion(+), 1 deletion(-)`. Execução: `Moedas: 25`.

---

## 7. Verifique o que aprendeu (Material Teórico, seção 16)

1. No centralizado, um servidor guarda o histórico e cada pessoa tem só a versão atual: sem o servidor, ninguém grava versões. No distribuído, cada computador tem o histórico completo e grava commits sozinho.
2. `git init` → `git config user.name "..."` (e o e-mail) → `git add .` → `git commit -m "..."`. O `git config` pode vir antes ou depois do `git add`, mas antes do commit.
3. Falta o `git add Program.cs` (ou `git add .`). Depois, o commit.
4. Porque o computador é compartilhado: com `--global`, os commits do próximo aluno sairiam com o seu nome.
5. Não: não diz o que mudou. Melhor: `Mostra o saldo de gols`.
6. 26 → **OK** (26 não é ≤ 0 nem ≤ 25). 25 → **PERIGO** (25 ≤ 25).

---

## 8. Demonstração do docente (E3) — o placar do futsal

Projeto `../Demonstracao_PlacarFutsal` (ainda sem repositório). Roteiro testado, com as saídas reais no Guia do docente, seção 3 (E3). A demonstração faz **dois** commits ("Primeira versão do placar" e "Mostra o total de gols da partida"). O `Codigo_Fonte/Exemplo_PlacarFutsal` que os alunos recebem tem um terceiro, "Mostra o tempo de jogo", para eles verem um histórico um pouco maior.
