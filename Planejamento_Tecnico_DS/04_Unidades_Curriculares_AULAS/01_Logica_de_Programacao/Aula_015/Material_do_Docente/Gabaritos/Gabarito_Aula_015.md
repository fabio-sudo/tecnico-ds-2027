# Gabarito — Aula 15 (LOG-A015) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a015.py testar`). Foram 15: 5 prontos, que compilam e fazem o previsto, e 10 versões com erro, das quais 5 não compilam, de propósito;
> - os comandos da AT03 e da AT04 foram executados com o Git 2.51.2, com uma pasta no papel da nuvem. A resposta é a mesma do GitHub;
> - o envio do Monitor (AT05 e AT06), o clone e o endereço errado foram feitos **no GitHub**, num repositório privado de teste. O nome da conta foi trocado por `SEU-USUARIO`.
>
> **Os códigos dos commits (por exemplo, `8d97eba`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C\#) e pasta `README` (os dois README de exemplo).

---

## 1. AT01 — O save do jogo

**Parte A:**

| Momento | O que a Lia fez | No computador | No GitHub |
|---|---|---|---|
| 1 | commit "Menu do jogo" | **1** | **0** |
| 2 | commit "Placar" | **2** | **0** |
| 3 | `git push` | **2** | **2** |
| 4 | Mudou e salvou, sem commit | **2** | **2** |
| 5 | commit "Recorde" | **3** | **2** |
| 6 | O computador quebrou | — | **2** |

1. "Menu do jogo" e "Placar".
2. O commit **"Recorde"**. Faltou o **`git push`**. (A mudança do momento 4 está dentro do "Recorde": também se perdeu.)

**Parte B.** **2** commits: o clone traz o que está no GitHub.

**Parte C.** Salvar: só no arquivo, no **computador**. Commit: no histórico, no **computador**. Push: também no **GitHub**, na nuvem.

**Erros comuns:** escrever 1 no GitHub no momento 1 (confunde commit com envio); escrever 3 no computador no momento 4 (salvar não é commit); escrever 1 no GitHub no momento 3 (o push leva **todos** os commits que faltam).

---

## 2. AT02 — Jogo: caça ao README

| Pergunta | Carta A | Carta B | Carta C | Carta D |
|---|---|---|---|---|
| 1. O que faz? | Jogo de adivinhar em que casa do mapa está o tesouro | **Não está escrito** | Mostra a volta mais rápida e a média das voltas de kart | **Não está escrito** |
| 2. Como executo? | Baixar, abrir a pasta `CacaAoTesouro` no Visual Studio, Ctrl + F5 | **Não está escrito** | **Não está escrito** | Baixar, abrir a pasta `MetaPassos`, Ctrl + F5 |
| 3. O que digito? | Um número de 1 a 20 | **Não está escrito** | O tempo de 5 voltas, em segundos | Os passos de cada dia, de segunda a sexta |
| 4. O que aparece? | Quente ou frio e, no fim, a conta dos palpites | **Não está escrito** | A volta mais rápida e a média | `Dias na meta: 3` |
| 5. Quem fez? | Duda | **Não está escrito** | Caio e Nina | **Não está escrito** |

São **8** respostas "não está escrito": 5 na B, 1 na C e 2 na D.

- **Carta B:** "fiz para o trabalho" não diz quem fez nem o que é. Se alguém responder "um trabalho", pergunte: "o que ele faz quando executa?".
- **Carta C, pergunta 2:** o exemplo mostra o que aparece, mas não como abrir. É a pegadinha do jogo.
- **Carta D, pergunta 1:** pelo exemplo, dá para **imaginar** que conta os dias em que a pessoa bateu a meta. Mas a carta não diz isso, nem qual é a meta. Resposta inventada tira 1 ponto. Se a dupla escreveu "não está escrito, mas parece contar dias na meta", vale o ponto.
- **Carta A, pergunta 4:** aceite "está quente" ou "achou, em 2 palpites".

**Depois do jogo:**

1. A **A**. Com a D, dá para executar sem saber para que serve.
2. Respostas possíveis. C: "Abra a pasta do projeto no Visual Studio e execute com Ctrl + F5." D: "Conta em quantos dias da semana a pessoa andou 8000 passos ou mais." B: qualquer frase que diga o que o programa faz.
3. **"Cronômetro do Kart"**: o nome já diz o assunto. "projeto final v2" serve só para quem fez.

---

## 3. AT03 — O placar de vôlei vai para o GitHub

**Passo 1.** O endereço tem o nome da conta do aluno: `https://github.com/SEU-USUARIO/placar-de-volei.git`.

**Passo 2:**

- 1\. **Azul 2 x 1 Verde**.
- 3\. **1** commit no computador e **0** no GitHub.

**Passo 3:**

- 5\. ` * [new branch]      main -> main`.

```text
> git add .
> git commit -m "Placar de vôlei em 3 sets"
[master (root-commit) fee2509] Placar de vôlei em 3 sets
 3 files changed, 521 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 AT03_PlacarDeVolei.csproj
 create mode 100644 Program.cs
> git remote add origin "https://github.com/SEU-USUARIO/placar-de-volei.git"
> git remote -v
origin  https://github.com/SEU-USUARIO/placar-de-volei.git (fetch)
origin  https://github.com/SEU-USUARIO/placar-de-volei.git (push)
> git branch -M main
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/placar-de-volei.git
 * [new branch]      main -> main
```

**Passo 4:**

- 1\. **1** commit.
- 2\. **Não**. Quem deixou de fora foi o **`.gitignore`**.
- 3\. O **README** (`Add a README`). Não clicar: ele vai ser escrito no computador.

**Passo 5:**

- 5\. Falta o **`git push`**.
- 6\. Sim.

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md

nothing added to commit but untracked files present (use "git add" to track)
> git add .
> git commit -m "README do placar"
[main 37873da] README do placar
 1 file changed, 34 insertions(+)
 create mode 100644 README.md
> git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
> git push
To https://github.com/SEU-USUARIO/placar-de-volei.git
   fee2509..37873da  main -> main
```

O README de exemplo está em `README/placar-de-volei/README.md`. O do aluno tem outras palavras: confira as cinco perguntas.

---

## 4. AT04 — Uma melhoria e mais um envio

**Parte A:**

1. `FormatException` (o texto `vinte` não vira número).
2. **2**. **Sim**: perguntar os pontos de um time. Por isso cabem num método só.

**Parte B:**

- 3\. Recebe a **pergunta** e devolve os **pontos**.
- 4\. Sim: `Azul 2 x 1 Verde`.
- 5\. Porque **0 é um ponto possível**. Com 0, o `while (pontos < 0)` já começaria falso: o programa nunca perguntaria, e todo set ficaria 0 a 0.

**Solução** (`Codigo/AT04_PlacarDeVolei_solucao`):

```csharp
const int Sets = 3;
int setsDoAzul = 0;    // contador
int setsDoVerde = 0;   // contador

Console.WriteLine("PLACAR DE VÔLEI");

for (int numero = 1; numero <= Sets; numero++)
{
    Console.WriteLine($"Set {numero}");
    int azul = LerPontos("  Pontos do Azul: ");
    int verde = LerPontos("  Pontos do Verde: ");

    if (azul > verde)
    {
        setsDoAzul = setsDoAzul + 1;
    }
    else
    {
        setsDoVerde = setsDoVerde + 1;
    }
}

Console.WriteLine($"Azul {setsDoAzul} x {setsDoVerde} Verde");

// ---------- Métodos ----------

int LerPontos(string pergunta)
{
    int pontos = -1;   // ainda não foi digitado

    while (pontos < 0)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out pontos))
        {
            pontos = -1;   // letra não é ponto: pergunta de novo
        }
    }

    return pontos;
}
```

#### Execução real, com `vinte` no segundo set

```text
PLACAR DE VÔLEI
Set 1
  Pontos do Azul: 25
  Pontos do Verde: 20
Set 2
  Pontos do Azul: vinte
  Pontos do Azul: 22
  Pontos do Verde: 25
Set 3
  Pontos do Azul: 25
  Pontos do Verde: 18
Azul 2 x 1 Verde
```

**Parte C.** Os três comandos: `git add .`, `git commit -m "Pontos sem parar com letras"` e `git push`.

```text
> git add .
> git commit -m "Pontos sem parar com letras"
[main 43efbb1] Pontos sem parar com letras
 1 file changed, 21 insertions(+), 4 deletions(-)
> git push
To https://github.com/SEU-USUARIO/placar-de-volei.git
   37873da..43efbb1  main -> main
> git log --oneline
43efbb1 Pontos sem parar com letras
37873da README do placar
fee2509 Placar de vôlei em 3 sets
```

- 2\. Em verde, o site mostra as **linhas que entraram**: o método `LerPontos` e as duas chamadas. Em vermelho, as que saíram.

**Parte D — Pode ir para a nuvem?**

| Item | Resposta | Por quê |
|---|---|---|
| 1. A senha do Wi-Fi | **Não** | Quem vê, usa. Repositório privado também não é lugar de senha |
| 2. As temperaturas fictícias | **Pode** | Não são de uma empresa real. O README diz que são fictícias |
| 3. O telefone de um colega | **Não** | É um dado pessoal, e quem decide é o dono |
| 4. O método achado num site, com a origem no comentário | **Pode** | O crédito está dado. Falta uma condição: entender o código. Se o site proíbe o uso, não pode |
| 5. O trabalho de outra pessoa com o seu nome | **Não** | É plágio |
| 6. A foto da turma, sem perguntar | **Não** | Cada pessoa decide sobre a própria imagem. Com autorização de todos (e da família dos menores), poderia |
| 7. O exemplo da tela | **Pode** | É o resultado do programa, com dados fictícios |

**Pergunta:** **Não** resolveu. O commit antigo continua no histórico, com a senha. O que resolve é **trocar a senha** e avisar o responsável.

---

## 5. AT05 — O Monitor de Turno publicado

**Parte A:**

- 3\. Pelo menos **6** commits. Pode haver mais, com os ajustes.
- 4\. `FormatException`.
- 5\. **2**: um na quantidade e um na temperatura.

**Parte B — A tabela:**

| No exemplo | Para a quantidade | Para a temperatura |
|---|---|---|
| `const int NivelMaximo = 10;` | `const int MaximoDeLeituras = 8;` | `const int TemperaturaMaxima = 150;` |
| `int LerNivel(string pergunta)` | `int LerQuantidade()` | **`double`** `LerTemperatura(int numero)` |
| Começa com `0` | Começa com **0** | Começa com **-1** |
| Entre 1 e 10 | Entre **1** e **8** | Entre **0** e **150** |
| `int.TryParse` | `int.TryParse` | **`double`**`.TryParse` |

**As constantes:**

```csharp
const int TemperaturaDeAlerta = 70;   // em °C
const int TemperaturaMaxima = 150;    // o limite do sensor, em °C
const int MaximoDeLeituras = 8;
```

**A opção 1, que ficou curta:**

```csharp
    if (opcao == 1)
    {
        quantidade = LerQuantidade();
        temperaturas = new double[quantidade];

        for (int i = 0; i < temperaturas.Length; i++)
        {
            temperaturas[i] = LerTemperatura(i + 1);
        }

        Console.WriteLine("Leituras registradas.");
    }
```

**Os dois métodos:**

```csharp
int LerQuantidade()
{
    int lidas = 0;   // ainda não foi digitada

    while (lidas < 1 || lidas > MaximoDeLeituras)
    {
        Console.Write($"Quantas leituras, de 1 a {MaximoDeLeituras}? ");

        if (!int.TryParse(Console.ReadLine(), out lidas))
        {
            lidas = 0;   // letra não é quantidade: pergunta de novo
        }
    }

    return lidas;
}

double LerTemperatura(int numero)
{
    double temperatura = -1;   // leitura nova: ainda não foi feita

    while (temperatura < 0 || temperatura > TemperaturaMaxima)
    {
        Console.Write($"Temperatura {numero}, de 0 a {TemperaturaMaxima} °C: ");

        if (!double.TryParse(Console.ReadLine(), out temperatura))
        {
            temperatura = -1;   // letra não é temperatura: pergunta de novo
        }
    }

    return temperatura;
}
```

Na opção 2, a mínima começa com `double minima = TemperaturaMaxima;`. O programa completo está em `Codigo/SA3_MonitorDeTurno_aula15`.

#### Teste 1 (execução real)

```text
Opção: 1
Quantas leituras, de 1 a 8? oito
Quantas leituras, de 1 a 8? 2
Temperatura 1, de 0 a 150 °C: 68
Temperatura 2, de 0 a 150 °C: quente
Temperatura 2, de 0 a 150 °C: 72,5
Leituras registradas.
RESUMO DO TURNO - Prensa P-07
Leituras: 2
Média: 70,2 °C
Máxima: 72,5 °C, na leitura 2
Mínima: 68,0 °C
Alertas: 1
```

#### Teste 2 (execução real)

```text
Opção: 1
Quantas leituras, de 1 a 8? 9
Quantas leituras, de 1 a 8? 4
Temperatura 1, de 0 a 150 °C: 68
Temperatura 2, de 0 a 150 °C: 72,5
Temperatura 3, de 0 a 150 °C: 200
Temperatura 3, de 0 a 150 °C: 91
Temperatura 4, de 0 a 150 °C: 64,5
Leituras registradas.
RESUMO DO TURNO - Prensa P-07
Leituras: 4
Média: 74,0 °C
Máxima: 91,0 °C, na leitura 3
Mínima: 64,5 °C
Alertas: 2
```

**Teste 3:** a mesma tabela da Aula 14, com total 4.

> **Ponto no lugar da vírgula.** Quem digita `72.5` recebe a pergunta de novo: no Windows em português, o texto é lido como 725, que passa de 150. É o comportamento esperado. No **arquivo** do coletor, o ponto continua certo, por causa do `CultureInfo.InvariantCulture`.

**Parte C — Um README possível** (`README/monitor-de-turno/README.md`):

````text
# Monitor de Turno

Ajuda a supervisão a acompanhar a temperatura das prensas durante o turno.

## O que ele faz

- Lê o arquivo do coletor (`leituras_turno.csv`), com 3 prensas e 4 horas
- Mostra a média e os alertas de cada prensa, a partir de 70 °C
- Avisa a linha com defeito e segue
- Grava o relatório do turno em `relatorio_turno.txt`
- Registra leituras digitadas e mostra o resumo

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o arquivo `SA3_MonitorDeTurno.slnx` no Visual Studio
3. Execute com **Ctrl + F5** e escolha a opção **4**

## Exemplo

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

O relatório fica na pasta `bin\Debug\net10.0`.

## Os dados

A Metalúrgica Horizonte e as leituras são fictícias, criadas para a aula.

## Autoria

Ana, no curso Técnico em Desenvolvimento de Sistemas.
````

A página inteira, como ficou no GitHub, está em `README/monitor-de-turno/pagina_no_github.png`. Mostre só **depois** que o aluno terminar o dele.

**Parte D:**

- 1\. A resposta certa é "não". Se for "sim", tirar **antes** do commit. Se já há commit com o dado, chamar o docente.
- 3\. Os quatro comandos: `git remote add origin` e o endereço; `git remote -v`; `git branch -M main`; `git push -u origin main`.
- 5\. **8** commits, ou o número do próprio `git log`.

As respostas do GitHub, no envio de teste. O primeiro push foi feito antes do README; o segundo levou o README. Se o aluno seguir a ordem da AT05, um push só leva tudo:

```text
> git remote add origin https://github.com/SEU-USUARIO/monitor-de-turno.git
> git remote -v
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (fetch)
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (push)
> git branch -M main
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/monitor-de-turno.git
 * [new branch]      main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md

nothing added to commit but untracked files present (use "git add" to track)
> git add .
> git commit -m "Etapa 4: README do Monitor de Turno"
[main 8d97eba] Etapa 4: README do Monitor de Turno
 1 file changed, 42 insertions(+)
 create mode 100644 README.md
> git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   7cc6111..8d97eba  main -> main
> git log --oneline
8d97eba Etapa 4: README do Monitor de Turno
7cc6111 Etapa 4: leituras sem parar com letras
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git push
Everything up-to-date
```

**Parte F:**

```text
> git clone https://github.com/SEU-USUARIO/monitor-de-turno.git
Cloning into 'monitor-de-turno'...
```

- 2\. Sim. Se não executa, falta algum arquivo no repositório: em geral, o `leituras_turno.csv`.

**Para pensar.** Ajudam: o **README**, que diz como abrir e executar; o nome da constante **`TemperaturaDeAlerta`**, que mostra o único lugar para mudar; e o **histórico**, que mostra quem mudou o limite e quando.

---

## 6. AT06 — A tela do programa no README

- 6\. A pasta **`img/`**.
- 8\. Para quem **não vê a imagem**: quem usa leitor de tela, ou quando a imagem não carrega.

As respostas reais, no GitHub:

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   README.md

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        img/

no changes added to commit (use "git add" and/or "git commit -a")
> git add .
> git commit -m "Tela do programa no README"
[main 460db0f] Tela do programa no README
 2 files changed, 2 insertions(+)
 create mode 100644 img/tela.png
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   8d97eba..460db0f  main -> main
```

A tela de exemplo está em `README/monitor-de-turno/img/tela.png`.

- **Se a imagem não aparece no site:** o nome no README é diferente do nome do arquivo. No GitHub, `Tela.png` e `tela.png` são arquivos diferentes, mesmo que no Windows pareçam iguais.

---

## 7. AT07 e semáforo

**AT07, Passo 3:** "Ajuda a **supervisão** a acompanhar a **temperatura** das prensas"; "Abra o arquivo **`SA3_MonitorDeTurno.slnx`** no Visual Studio"; "escolha a opção **4**"; "são **fictícias**".

**O semáforo** não tem resposta certa.

---

## 8. Os erros que foram testados

#### No programa

| O que o aluno faz | O que acontece (teste real) |
|---|---|
| `int.TryParse(Console.ReadLine(), out pontos);` sem o `if` | A letra vira 0 e o programa **aceita**: com `vinte`, o set fica 0 a 25. O erro é silencioso: ninguém fica sabendo |
| `Convert.ToInt32` dentro do método | `FormatException`, agora na linha do método |
| `return` dentro do `while` | `CS0161`: nem todos os caminhos retornam um valor |
| `LerPontos()` sem a pergunta | `CS7036`: falta o valor entre os parênteses |
| `LerTemperatura(i + 1);` sem guardar | Pergunta tudo e perde as respostas: média, máxima e mínima **0,0** |
| `&&` no lugar de `||` na faixa | Nunca pergunta: as temperaturas ficam em **-1**, e a média dá **-1,0** |
| `double.TryParse(...)` sem o `if` | A letra vira **0,0 °C**, uma temperatura que ninguém mediu |
| `int LerTemperatura(int numero)` | `CS0266`: a resposta é `double` |
| `TemperaturaMaxma` | `CS0103`: o nome não existe |
| `TryParse` sem o `out` | `CS1503` e `CS1620` |

#### No Git

| O que o aluno faz | A resposta (teste real) | O que resolve |
|---|---|---|
| `git remote add origin` duas vezes | `error: remote origin already exists.` | `git remote set-url origin` e o endereço |
| Endereço com uma letra a menos | `remote: Repository not found.` e `fatal: repository '...' not found` | `git remote -v`; `git remote set-url origin` |
| `git push` sem ter ligado | `fatal: No configured push destination.` | `git remote add origin` |
| `git push -u origin main` sem ter ligado | `fatal: 'origin' does not appear to be a git repository` | `git remote add origin` |
| Esquece o `git branch -M main` | `error: src refspec main does not match any` | `git branch -M main` |
| Envia sem nenhum commit | A mesma mensagem | `git add .` e `git commit` |
| `git push` sem o `-u`, na primeira vez | `fatal: The current branch main has no upstream branch.` | `git push -u origin main` |
| Esquece o commit | `Everything up-to-date`, e o `git status` mostra `modified` | O ciclo inteiro: `add`, `commit`, `push` |
| Cria o repositório com README | `! [rejected] main -> main (fetch first)` | Repositório novo, vazio, e `git remote set-url` |
| Terminal na pasta errada | `fatal: not a git repository` | Ir para a pasta de fora |
| Clona duas vezes no mesmo lugar | `fatal: destination path '...' already exists and is not an empty directory.` | Outra pasta |

**Não testado:** a mensagem que aparece quando a conta não tem permissão para enviar. A documentação do GitHub descreve o caso. A causa mais provável no laboratório é a credencial de **outro aluno** guardada no Windows: veja o Guia do Git, seção 27.
