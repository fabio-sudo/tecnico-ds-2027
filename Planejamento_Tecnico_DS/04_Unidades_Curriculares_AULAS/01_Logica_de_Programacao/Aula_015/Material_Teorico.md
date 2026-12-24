# Aula 15 — Material teórico: o projeto na nuvem

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas foram compilados e executados com o .NET SDK 10.0.100, e os comandos, com o Git 2.51.2, em 24/12/2026. Os envios foram feitos de verdade, para um repositório privado de teste no GitHub. No lugar do nome da conta, aparece `SEU-USUARIO`.

## 1. Retomada

Desde a Aula 9, o Monitor de Turno tem um repositório Git. Cada commit guarda uma etapa: o menu, as leituras, a tabela, o arquivo do coletor, o relatório.

Tudo isso está **num computador só**. Se ele quebrar hoje, o projeto e o histórico somem juntos. E, se a supervisão quiser usar o programa, não há onde buscar.

Hoje o projeto ganha:

- **uma cópia na nuvem**, no GitHub, com o histórico inteiro;
- **um README**, a página que explica o projeto para quem chega;
- **mais uma limpeza no código**: as leituras não param quando alguém digita uma letra.

## 2. O save do jogo

No videogame, o save fica no console. Muitos jogos também guardam uma cópia **na nuvem**: um computador ligado à internet, que não é o seu. Se o console quebra, você entra na sua conta em outro aparelho e continua de onde parou.

Com o Git é igual:

| No jogo | No Git | Nome |
|---|---|---|
| O save no console | O repositório no seu computador, a pasta `.git` | Repositório **local** |
| O save na nuvem | O mesmo repositório, guardado no GitHub | Repositório **remoto** |

*Remoto* quer dizer "distante".

![No computador estão os commits. O git push envia para o GitHub, e o git clone traz uma cópia](img/computador_e_nuvem.png)

O **GitHub** é um **serviço**: um site que guarda repositórios Git. **Git** é o programa que faz os commits, no seu computador; **GitHub** é o lugar na internet para onde eles vão. Existem outros serviços com a mesma função, como o Bitbucket e o Azure Repos. Eles ficam para a Aula 17.

## 3. O commit guarda, o push envia

Este é o ponto mais importante da aula:

| O que você faz | O que acontece | Se o computador quebrar |
|---|---|---|
| Salvar (`Ctrl + S`) | Muda o arquivo | Perde |
| `git commit` | Guarda no histórico, **no computador** | Perde |
| `git push` | Envia para o GitHub os commits que ainda não estão lá | Está salvo |

*Push* quer dizer "empurrar". O `git push` só leva **commits**. O que você salvou e não gravou com `git commit` não vai.

Você não precisa fazer um push para cada commit: um push leva todos os que faltam.

## 4. O caminho de volta: o clone

```text
git clone https://github.com/SEU-USUARIO/monitor-de-turno.git
```

O `git clone` traz do GitHub uma cópia completa: os arquivos **e o histórico**. Ele cria uma pasta nova, com o nome do repositório.

Serve para continuar o trabalho em outro computador. E serve de **prova final**: se a cópia executa, está tudo lá.

## 5. O repositório no GitHub

Para criar um repositório, você precisa de uma **conta**. O GitHub pede idade mínima de 13 anos e um e-mail válido, e permite uma conta gratuita por pessoa. A senha é só sua.

O endereço abaixo abre o formulário com o nome e a visibilidade já preenchidos:

```text
https://github.com/new?name=monitor-de-turno&visibility=private
```

<img src="../Ferramentas/img/gh_01_novo_repositorio.png" alt="O formulário Create a new repository, com o nome (1), a visibilidade Private (2), Add README desligado (3) e o botão Create repository (4)" width="400">

O site é em inglês. São poucas palavras:

| No site | Em português | Como usamos |
|---|---|---|
| **Repository name** (1) | Nome do repositório | Minúsculas, sem acento, com hífen: `monitor-de-turno` |
| **Choose visibility** (2) | Quem pode ver | **Private**: só você e quem for convidado. **Public**: qualquer pessoa na internet |
| **Add README** (3) | Criar um README | **Off**. O nosso é escrito no computador |
| **Create repository** (4) | Criar o repositório | |

> **O repositório nasce vazio.** O seu projeto já tem histórico. Se o site também criar um arquivo, os dois ficam diferentes, e o primeiro envio é recusado.

> **Privado, nesta aula.** O seu nome e o seu e-mail vão dentro de cada commit. Com o repositório privado, só quem você convidar vê.

## 6. Ligar o computador ao GitHub

Os dois repositórios existem, mas um não conhece o outro. Você diz ao Git o endereço, **uma vez só** por projeto:

```text
> git remote add origin https://github.com/SEU-USUARIO/monitor-de-turno.git
> git remote -v
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (fetch)
origin  https://github.com/SEU-USUARIO/monitor-de-turno.git (push)
```

| Parte | O que é |
|---|---|
| `git remote add` | "Acrescente um repositório remoto" |
| `origin` | O apelido do endereço. É o nome que todo mundo usa |
| O endereço | Copiado da página do repositório |

O `git remote add` não mostra nada quando dá certo. O `git remote -v` confere: o mesmo endereço, uma linha para buscar (`fetch`) e uma para enviar (`push`).

Falta um detalhe: o nome da linha principal do histórico. No seu computador ela pode se chamar `master`; no GitHub, o nome usado é `main`. Este comando troca o nome, sem mexer nos commits:

```text
git branch -M main
```

## 7. Enviar

```text
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/monitor-de-turno.git
 * [new branch]      main -> main
```

A última linha é a que importa: a sua `main` foi para a `main` do GitHub. Aparecem também linhas de contagem, como `Writing objects: 100%`. São normais.

O `-u` faz o Git **lembrar o destino**. Por isso, da segunda vez em diante, basta:

```text
git push
```

#### Na primeira vez, o GitHub pergunta quem é você

<img src="../Ferramentas/img/git_26_login_github.png" alt="A janela Connect to GitHub, com os botões Sign in with your browser e Sign in with a code" width="260">

Clique em **Sign in with your browser** (entrar pelo navegador), entre na sua conta e autorize. Depois disso, o Windows guarda a permissão, e a janela não aparece mais **neste computador**. No laboratório, isso pede um cuidado no fim da aula: veja a seção 15.

> **Antes de digitar a senha, olhe o endereço.** Precisa ser `github.com`. Uma página parecida, com outro endereço, pode ser golpe.

## 8. O README: a primeira página

*Read me* quer dizer "leia-me". O `README.md` é o arquivo que o GitHub mostra embaixo da lista de arquivos. É a primeira coisa que alguém vê do seu projeto, e às vezes a única.

Um bom README responde a **cinco perguntas**:

| Pergunta de quem chega | Parte do README |
|---|---|
| O que o programa faz? | O título, a frase e **O que ele faz** |
| Como eu executo? | **Como executar**, em passos |
| O que eu digito? | **Como executar** e **Exemplo** |
| O que aparece na tela? | **Exemplo**, copiado da tela |
| Quem fez? | **Autoria** |

### Exemplo resolvido — O README do placar de vôlei

```text
# Placar de vôlei

Mostra quem ganhou mais sets numa partida de vôlei.

## O que ele faz

- Pergunta os pontos dos dois times, em 3 sets
- Conta os sets de cada time e mostra o placar

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o projeto no Visual Studio
3. Execute com **Ctrl + F5**
```

Depois vêm o **Exemplo**, com a tela do programa, e a **Autoria**. Três pontos para observar:

1. **A primeira frase diz para que serve**, e não como foi feito.
2. **Os passos podem ser seguidos por quem nunca viu o projeto.** Diga qual arquivo abrir e qual opção escolher.
3. **O exemplo é copiado da tela.** Se o programa mudar, o exemplo muda junto.

## 9. Markdown: texto com sinais

O README é um arquivo de texto comum. O final `.md` quer dizer **Markdown**: um jeito de marcar título, lista e negrito com sinais. O GitHub lê os sinais e monta a página.

![À esquerda, o texto escrito com sinais. À direita, a página montada pelo GitHub](img/markdown_vira_pagina.png)

| Você escreve | Aparece |
|---|---|
| `# Placar de vôlei` | Título grande. Só um por página |
| `## Como executar` | Título de uma parte |
| `- Mostra o placar` | Item de lista |
| `1. Baixe o projeto` | Passo numerado |
| `**mais sets**` | **mais sets** |
| Um texto entre dois sinais `` ` `` | Nome de arquivo ou comando, como `Program.cs` |
| `![O placar na tela](img/tela.png)` | A imagem `tela.png`, da pasta `img` |

Dois cuidados:

- **espaço depois do sinal**: `# Placar`, e não `#Placar`;
- **linha em branco** antes de uma lista e entre as partes.

Para mostrar a tela do programa com os espaços no lugar certo, coloque **três sinais de crase** numa linha antes e numa linha depois. O modelo já vem assim:

<img src="../Ferramentas/img/vs_25_readme_modelo.png" alt="O modelo do README aberto no Visual Studio, com o botão Versão prévia marcado com o número 1" width="430">

No Visual Studio, o botão **Versão prévia** (1) mostra a página montada, ao lado do texto. O passo a passo está no Guia do Visual Studio, seção 22.

## 10. Onde fica o README

Na pasta **de fora** do projeto, ao lado da pasta `.git`. Se ele ficar na pasta de dentro, o GitHub não mostra na primeira página.

<img src="img/onde_fica_o_readme.png" alt="A pasta SA3_MonitorDeTurno de fora, com .git, .gitignore, README.md, o arquivo slnx e a pasta de dentro, com o Program.cs" width="430">

O nome precisa ser `README.md`. Se o Windows esconde o final dos nomes, cuidado para não criar um `README.md.txt`. O jeito mais seguro é copiar o modelo.

## 11. O ciclo de todo dia

Depois do primeiro envio, o trabalho segue sempre a mesma volta:

| Passo | O que fazer |
|---|---|
| 1 | Mudar o código e **testar** |
| 2 | `git add .` |
| 3 | `git commit -m "o que mudou"` |
| 4 | `git push` |

Na dúvida, pergunte ao Git. O `git status` agora também compara com o GitHub:

| Ele responde | Quer dizer | O que fazer |
|---|---|---|
| `Your branch is up to date with 'origin/main'` | O GitHub tem todos os seus commits | Nada |
| `Your branch is ahead of 'origin/main' by 1 commit` | Há 1 commit que só existe aqui | `git push` |
| `Changes not staged for commit` | Há mudança que ainda não virou commit | `git add .`, `git commit` e `git push` |

> **`up to date` não quer dizer "tudo enviado".** Ele fala só dos commits. Olhe também a última linha: ela precisa dizer `working tree clean`.

## 12. Um método que pergunta até valer

Falta uma limpeza no Monitor. A opção 1 ainda para quando alguém digita uma letra no lugar da quantidade ou da temperatura. Você já tem as duas peças: o `while` que recusa valor errado, da Aula 9, e o `TryParse`, da Aula 14. Juntas, elas viram um método.

### Exemplo resolvido — O nível do jogo (projeto `Codigo_Fonte/Exemplo_LerNivel`)

```csharp
const int NivelMaximo = 10;

int nivel = LerNivel("Nível do jogo, de 1 a 10: ");
Console.WriteLine($"Começando no nível {nivel}.");

int LerNivel(string pergunta)
{
    int nivelLido = 0;   // ainda não foi digitado: 0 não vale

    while (nivelLido < 1 || nivelLido > NivelMaximo)
    {
        Console.Write(pergunta);

        if (!int.TryParse(Console.ReadLine(), out nivelLido))
        {
            nivelLido = 0;   // letra não é nível: pergunta de novo
        }
    }

    return nivelLido;
}
```

#### Execução real, digitando `a`, `15` e `3`

```text
Nível do jogo, de 1 a 10: a
Nível do jogo, de 1 a 10: 15
Nível do jogo, de 1 a 10: 3
Começando no nível 3.
```

Quatro pontos para observar:

1. A variável começa com um valor **que não vale**. Assim, o `while` pergunta pelo menos uma vez.
2. O `!` quer dizer "não": se o texto **não** virou número, volta para o valor que não vale.
3. O `return` fica **fora** do `while`. O método só responde quando o valor é bom.
4. O programa principal ficou com uma linha: `int nivel = LerNivel(...)`. Ela conta o que faz, sem mostrar como.

> **Escolha bem o valor de começo.** Ele precisa estar fora da faixa. Para uma temperatura de 0 a 150 °C, o 0 vale: por isso, a temperatura começa com `-1`.

## 13. O que não vai para a nuvem

O que está no GitHub pode ser visto por outras pessoas: hoje, por quem você convidou; amanhã, por qualquer um, se o repositório virar público.

| Nunca coloque | Por quê |
|---|---|
| Senha, chave ou código de acesso | Quem vê, usa |
| Telefone, endereço, documento, e-mail de outra pessoa | São dados pessoais: não são seus para publicar |
| Foto de alguém que não autorizou | A imagem é da pessoa |
| Dados reais de uma empresa, sem autorização | Podem ser sigilosos |

Dados **fictícios** podem ir. Diga no README que são fictícios.

**Apagar não resolve.** O Git guarda o histórico. Se a senha entrou num commit, ela continua no commit antigo, mesmo depois de apagada no arquivo novo (teste real, com uma senha inventada; só as linhas que importam):

```text
> git log -p
Tira a senha
-// senha do Wi-Fi: 123-ficticia
 Console.WriteLine("Oi");
```

Se acontecer: **troque a senha** e avise quem é responsável. Por isso, olhe **antes** do commit.

> O `.gitignore` já deixa de fora as pastas `bin`, `obj` e `.vs`. Ele não sabe o que é uma senha: isso é com você.

## 14. O código dos outros

Usar código de outra pessoa é normal. Todo programador faz. O que não pode é dizer que é seu.

- **Diga de onde veio**, num comentário, com o endereço ou o nome de quem fez: `// Baseado no exemplo da Aula 15`.
- **Entenda antes de usar.** Se você não sabe explicar, ainda não é hora de colocar no seu projeto.
- **Na autoria do README** entra quem fez. Se um colega ajudou, agradeça pelo nome, se ele concordar.
- Projetos públicos costumam ter um arquivo de **licença**, que diz o que os outros podem fazer com o código. Público não quer dizer "sem dono".

## 15. Computador da escola: saia da conta

A permissão do primeiro envio fica guardada no Windows. No seu computador, isso é prático. No laboratório, o próximo aluno conseguiria enviar com a **sua** conta. No fim da aula:

```text
git credential-manager github list
git credential-manager github logout SEU-USUARIO
```

O primeiro comando mostra a conta guardada. O segundo apaga; ele não responde nada quando dá certo. Repita o primeiro para conferir: não aparece mais nenhum nome.

No navegador, saia também: clique na sua foto e em **Sign out** (sair).

## 16. Erros comuns

As mensagens do Git e do C\# desta tabela apareceram em testes reais, em 24/12/2026.

| O que aparece | Por quê | Como resolver |
|---|---|---|
| `remote origin already exists` | Este projeto já tem um endereço | `git remote -v` para ver. Se estiver errado: `git remote set-url origin` e o endereço certo |
| `remote: Repository not found` | O endereço está errado, ou a conta não tem acesso | Compare com o endereço da página, letra por letra |
| `src refspec main does not match any` | A linha principal ainda se chama `master`, ou não há nenhum commit | `git branch -M main`. Se continuar, faça o commit |
| `'origin' does not appear to be a git repository` | Faltou o `git remote add` | Ligue o endereço e envie de novo |
| `The current branch main has no upstream branch` | O primeiro push foi sem o `-u` | `git push -u origin main` |
| `Everything up-to-date`, mas a mudança não está no site | Faltou o commit | `git status`, `git add .`, `git commit` e `git push` |
| `[rejected] main -> main (fetch first)` | O GitHub tem um commit que o seu computador não tem: o repositório foi criado com README | Chame o docente. O mais simples é criar outro repositório, vazio |
| `not a git repository` | O Terminal está na pasta errada | Vá para a pasta de fora do projeto |
| `destination path ... already exists` | Já há uma pasta com esse nome | Clone dentro de outra pasta |
| O README não aparece na página | Está na pasta de dentro, ou tem outro nome | Mova para a pasta de fora, com o nome `README.md` |
| O programa mostra média, máxima e mínima 0,0 | O método foi chamado, mas a resposta não foi guardada | `temperaturas[i] = LerTemperatura(i + 1);` |
| O programa nunca pergunta a temperatura | `&&` no lugar de `||` no `while` | "Menor que 0 **ou** maior que o limite" |
| `CS1503` e `CS1620`, no `TryParse` | Faltou a palavra `out` | `out temperatura` |

## 17. Onde isso aparece na indústria

- **Cópia de segurança:** o código de uma máquina ou de um sistema não pode depender de um computador só.
- **Rastreabilidade:** o histórico diz quem mudou, o que mudou e quando. Se o limite de alerta mudou de 70 para 65, dá para saber em que dia.
- **Documentação:** a pessoa que instala o sistema no turno da noite não tem para quem perguntar. O README responde.
- **Portfólio:** um projeto público e bem explicado mostra o seu trabalho para quem ainda não conhece você.

## 18. Resumo e palavras novas

- **Git** guarda o histórico no computador; **GitHub** é o serviço que guarda uma cópia na nuvem.
- **Commit** guarda aqui; **push** envia para lá; **clone** traz de volta.
- Primeira vez: criar o repositório vazio, `git remote add origin`, `git branch -M main`, `git push -u origin main`. Depois, só `git push`.
- O **README** responde: o que faz, como executar, o que digitar, o que aparece e quem fez.
- Senha e dado pessoal **não** vão para o repositório. Apagar depois não resolve.
- No computador da escola, saia da conta.

| Palavra | O que é |
|---|---|
| Repositório local | O repositório no seu computador |
| Repositório remoto | A cópia do repositório num serviço na internet |
| `origin` | O apelido do endereço do repositório remoto |
| `main` | O nome da linha principal do histórico |
| `push` | Enviar os commits |
| `clone` | Trazer uma cópia completa |
| README | A página que apresenta o projeto |
| Markdown | O texto com sinais que vira página |
| Privado e público | Só convidados veem; qualquer pessoa vê |
| Colaborador | A pessoa que você convidou para o repositório |

## 19. Verifique o que aprendeu

1. Qual é a diferença entre Git e GitHub?
2. Você fez 3 commits e nenhum push. Quantos aparecem no site?
3. O que acontece com esses 3 commits quando você faz **um** push?
4. Por que o repositório é criado vazio, sem README?
5. `git push -u origin main`: o que é `origin`? E `main`?
6. O `git status` diz `ahead of 'origin/main' by 2 commits`. O que falta?
7. Quais são as cinco perguntas que o README responde?
8. Escreva em Markdown o título de uma parte chamada "Exemplo".
9. Uma senha foi enviada por engano. Qual é a primeira coisa a fazer?
10. No `LerNivel`, o que aconteceria se `nivelLido` começasse com 1?
