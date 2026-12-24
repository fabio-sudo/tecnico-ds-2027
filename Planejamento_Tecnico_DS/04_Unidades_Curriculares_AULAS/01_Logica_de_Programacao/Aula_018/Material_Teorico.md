# Aula 18 — Material teórico: *branch*, *pull request* e revisão de código

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Pessoas, times e empresas são **fictícios**. As respostas do Git e as telas do GitHub são reais, de testes feitos em 24/12/2026 com o Git 2.51.2, num repositório privado. Nas telas, o usuário aparece como `SEU-USUARIO` e o e-mail foi trocado.

## 1. A pergunta que ficou

Na Aula 17, o segundo `git push` foi recusado. O trabalho não se perdeu, mas também não chegou à nuvem. Ficou a pergunta: **e agora, como ele envia?**

A equipe do caso respondeu com três medidas. A primeira você já conhece: o repositório na nuvem. Hoje você usa as outras duas:

| Medida | Em uma frase |
|---|---|
| ***Branch*** | Cada um faz a sua mudança à parte, sem atrapalhar o que funciona |
| ***Pull request*** com **revisão** | A mudança só entra depois que outra pessoa leu |

## 2. *Branch*: a jogada de treino

O time tem um **plano de jogo**, que vale para domingo. Na terça-feira, alguém quer testar um escanteio diferente. O time não risca o plano: **treina** a jogada à parte. Se der certo, ela entra no plano. Se não der, ninguém perde nada.

No Git é assim:

<img src="img/jogada_de_treino.png" alt="A linha main é o plano oficial. A branch treino-escanteio sai dela, recebe a jogada nova e, se deu certo, volta para a main com git merge" width="600">

- A **`main`** é a linha principal. Nela fica a versão que vale.
- Uma ***branch*** é uma linha separada, que começa igual à `main` e segue o seu caminho.
- **Juntar** (*merge*) é trazer para a `main` o que foi feito na *branch*.

*Branch* quer dizer "galho", "ramificação". Você já usa uma desde a Aula 5, sem reparar: a `main` também é uma *branch*.

## 3. A pasta muda com você

Isto surpreende todo mundo na primeira vez. Quando você troca de *branch*, o Git **troca o conteúdo dos arquivos** da pasta:

<img src="img/a_pasta_muda.png" alt="O mesmo arquivo plano_de_jogo.txt: na main, escanteio com bola curta; na treino-escanteio, segundo poste. git switch leva de uma para a outra" width="600">

O arquivo é um só, na mesma pasta. O que você vê nele depende da *branch* em que está. A mudança que "sumiu" está gravada na outra *branch*, e volta quando você voltar para lá.

> **Antes de se assustar, pergunte ao Git onde você está:** `git branch`. O asterisco mostra a *branch* atual.

## 4. Criar, mudar, voltar

O exemplo desta aula é a **cantina do time**, um programa pequeno que mostra o pedido de açaí depois do treino:

```csharp
int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí: {copos}");
```

Quem está no caixa pediu para ver o total. Essa mudança vai para uma *branch*:

```text
> git switch -c melhoria-total
Switched to a new branch 'melhoria-total'
> git branch
  main
* melhoria-total
```

O `-c` é de *create*, criar. Depois, duas linhas novas no fim do programa:

```csharp
double t = 8.40 * copos;
Console.WriteLine($"Total: {t:F2}");
```

Execute, confira e grave, como sempre:

```text
> git add .
> git commit -m "Mostra o total do pedido"
[melhoria-total cd79dfb] Mostra o total do pedido
 1 file changed, 2 insertions(+)
```

Repare no começo da resposta: `[melhoria-total ...]`. O commit entrou na *branch*. A `main` continua como estava.

| Eu quero | Comando |
|---|---|
| Criar uma *branch* e já ir para ela | `git switch -c nome-da-branch` |
| Ir para uma *branch* que já existe | `git switch nome-da-branch` |
| Saber em qual estou | `git branch` |

**O nome da *branch*** diz qual é a mudança: `melhoria-total`, `corrige-limite`. Sem espaço e sem acento.

## 5. Enviar a *branch*

A *branch* ainda está só no seu computador. Para enviar:

```text
> git push -u origin melhoria-total
remote: Create a pull request for 'melhoria-total' on GitHub by visiting:
remote:      https://github.com/SEU-USUARIO/cantina-do-time/pull/new/melhoria-total
To https://github.com/SEU-USUARIO/cantina-do-time.git
 * [new branch]      melhoria-total -> melhoria-total
```

O `-u` é preciso só na **primeira** vez de cada *branch*. Depois, basta `git push`.

Esta é a primeira parte da resposta da seção 1: **o envio não é recusado**, porque ninguém mais mexe na sua *branch*. A `main` da nuvem não mudou.

## 6. O que é um *pull request*

*Pull request*, ou **PR**, é um pedido: "terminei esta mudança. Alguém pode ler e, se estiver boa, juntar na `main`?".

É uma página no site, com três partes:

1. o **pedido**: título e descrição;
2. a **mudança**: as linhas que entraram e as que saíram;
3. a **conversa**: os comentários de quem revisa e as respostas de quem escreveu.

O caminho inteiro tem sete passos. Quatro são no computador, e três, no site:

<img src="img/caminho_do_pull_request.png" alt="No computador: criar a branch, mudar e testar, enviar a branch. No site: pedir para juntar, o colega revisa, juntar na main. De volta ao computador: todos trazem a main com git pull" width="620">

> *Pull request* é uma parte do **serviço** (GitHub, Bitbucket, Azure Repos), e não um comando do Git.

## 7. Um bom pedido

Quem revisa não estava ao seu lado. O título e a descrição contam o que ele precisa saber **antes** de abrir o código.

| Pedido que não ajuda | Pedido que ajuda |
|---|---|
| Título: "Update" | Título: **Mostra o total do pedido** |
| Descrição: (vazia) | **O que mudou.** A tela mostra o total do pedido de açaí.<br>**Por que.** Quem está no caixa não precisa fazer a conta.<br>**Como testei.** Executei com 3 copos: apareceu "Total: 25,20". |

A parte **Como testei** é a que mais falta. Ela mostra que você executou, e com que resultado. Quem revisa pode repetir o mesmo teste.

## 8. Ler o verde e o vermelho

Na aba **Files changed** ("arquivos mudados"), o site mostra só o que mudou:

| Cor e sinal | Quer dizer |
|---|---|
| Verde, com `+` | A linha entrou |
| Vermelho, com `-` | A linha saiu |
| Sem cor | Não mudou. Está ali para você se localizar |

É a mesma leitura do `git diff`. Uma linha alterada aparece duas vezes: a antiga em vermelho e a nova em verde.

## 9. O que olhar numa revisão

O programa executar é o **mínimo**. Quem revisa procura também o que vai atrapalhar a próxima pessoa. São as regras de código limpo que você usou no Monitor de Turno:

| Olhe | Pergunte |
|---|---|
| O título e a descrição | Dá para saber o que mudou sem abrir o código? |
| O nome diz o que é | Sem ler o resto, eu sei o que a variável guarda? |
| Sem número solto | Há um número que alguém vai querer mudar? Ele já tem uma constante? |
| Um método, uma tarefa | O método ganhou um segundo trabalho? Há um bloco copiado? |
| O que está bom | O que eu faria igual? |

A última linha não é enfeite. Dizer o que está bom mostra a quem escreveu o que vale a pena **repetir**.

## 10. O comentário que ajuda: Vi, Por quê, Sugestão

Volte à cantina. O programa funciona, mas a linha do total tem dois problemas: o número `8.40` e o nome `t`. Como avisar?

<img src="img/vi_por_que_sugestao.png" alt="Vi: o 8.40 está solto na conta. Por quê: é o preço do açaí, e quando mudar alguém vai esquecer de trocar aqui. Sugestão: que tal const double PrecoDoAcai = 8.40;" width="600">

| Parte | O que dizer | Sem ela |
|---|---|---|
| **Vi** | A linha e o que está nela | A pessoa não sabe de que linha você fala |
| **Por quê** | O que pode dar errado, ou o que custou para entender | Parece só o seu gosto |
| **Sugestão** | Um nome, uma constante, um jeito. Pode ser uma pergunta | A pessoa sabe que está ruim e não sabe o que fazer |

No site, fica assim:

> O `8.40` está solto na conta. É o preço do açaí: quando mudar, alguém vai esquecer de trocar aqui. Que tal `const double PrecoDoAcai = 8.40;` no começo do arquivo?

Os acentos graves (`` ` ``) em volta de um trecho fazem o site mostrar aquele trecho como código.

A versão depois da revisão:

```csharp
const double PrecoDoAcai = 8.40;

int copos = 3;

Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí: {copos}");
double total = PrecoDoAcai * copos;
Console.WriteLine($"Total: R$ {total:F2}");
```

## 11. Revisa-se o código, e não a pessoa

No futebol, o VAR revisa o **lance**. Ele não diz que o jogador é ruim. Na revisão de código, é igual:

| Fala da pessoa | Fala do código |
|---|---|
| "Você nunca dá nome direito." | "`t` não diz o que guarda. Que tal `total`?" |
| "Que código feio." | "Precisei ler duas vezes para achar o preço." |
| "Isso está errado." | "Com 0 copos, a tela mostra `Total: 0,00`. É isso que queremos?" |

Antes de enviar, leia em voz baixa e pergunte: **eu gostaria de receber este comentário?** Quem lê não ouve o seu tom de voz. Uma frase curta demais, escrita com pressa, parece bronca.

## 12. Receber uma revisão

Um comentário no seu código não é uma nota em você. É alguém que gastou tempo para o programa ficar melhor.

| Se você... | Faça |
|---|---|
| **concorda** | Corrija, execute, envie e responda: "Concordo. Criei a constante `PrecoDoAcai` e já enviei." |
| **pensa diferente** | Diga o motivo: "Deixei no fim porque o total só aparece ali. O que você acha?" |
| **não entendeu** | Pergunte: "Você pode mostrar como ficaria?" |

Quem revisa **também pode errar**. A conversa existe para os dois acharem a melhor saída. O que não vale é deixar um comentário sem resposta.

A correção vai para a **mesma *branch***: `git add`, `git commit` e `git push`. O *pull request* se atualiza sozinho. Não é preciso abrir outro.

## 13. Juntar e trazer

Quando toda conversa tem resposta e quem revisou diz que pode, alguém aperta **Merge pull request** no site. A `main` **da nuvem** passa a ter a mudança.

E a `main` do seu computador? Ela ainda não sabe. É preciso trazer:

```text
> git switch main
> git pull
Updating d7e3c09..90db341
Fast-forward
 Cantina/Program.cs | 4 ++++
 1 file changed, 4 insertions(+)
```

O `git pull` é o contrário do `git push`: traz o que a nuvem tem e você não tem. **Todo o trio** faz isso, e não só quem juntou. Agora a pergunta da seção 1 está respondida por inteiro:

> **Cada um envia a sua *branch*, a equipe junta pelo *pull request*, e todos trazem a `main`.**

Um trio com três mudanças fica assim:

<img src="img/tres_branches.png" alt="Três branches saem do mesmo ponto da main, recebem o rascunho e a revisão, e voltam para a main uma de cada vez" width="600">

E se duas pessoas mudarem a **mesma linha**? O Git vai pedir ajuda. Isso se chama conflito e é a Aula 19.

## 14. Onde isso aparece na indústria

- **O programa da linha de produção não é lugar de teste.** A mudança fica numa *branch*, e a máquina continua com a versão que funciona.
- **Quatro olhos.** Em muitas áreas da indústria, uma pessoa faz e outra confere: soldagem, elétrica, receita de produção. No código, a segunda pessoa é quem revisa.
- **Rastreabilidade.** O *pull request* guarda quem pediu, quem leu, o que foi discutido e quando entrou. Meses depois, a resposta de "por que esta linha está assim?" está lá.
- **Quem chega aprende lendo.** Uma pessoa nova na equipe costuma começar pelas revisões.

## 15. Resumo e palavras novas

- A `main` guarda a versão que vale. Cada mudança nasce numa *branch*.
- Trocar de *branch* troca o conteúdo da pasta. `git branch` diz onde você está.
- `git push -u origin nome-da-branch` envia a *branch* pela primeira vez.
- O *pull request* pede para juntar: diz o que mudou, por que e como foi testado.
- Comentário que ajuda: **Vi, Por quê, Sugestão**. Sobre o código, e não sobre a pessoa.
- Todo comentário tem resposta. A correção vai para a mesma *branch*.
- Depois de juntar, todos fazem `git switch main` e `git pull`.

| Palavra | O que é |
|---|---|
| *Branch* | Uma linha separada, para fazer uma mudança |
| `main` | A *branch* principal, com a versão que vale |
| *Merge* | Juntar uma *branch* em outra |
| *Pull request* (PR) | O pedido para juntar uma *branch* na `main` |
| Revisão de código | Outra pessoa lê a mudança e comenta antes de ela entrar |
| *Files changed* | A aba do PR que mostra as linhas mudadas |
| *Review* | O conjunto de comentários de quem revisa |
| `git pull` | Traz para o computador o que há de novo na nuvem |

## 16. Verifique o que aprendeu

1. O que a *branch* tem em comum com a jogada de treino?
2. Você trocou de *branch* e a sua mudança sumiu do arquivo. Ela foi perdida?
3. Que comando cria uma *branch* e já leva você para ela?
4. Como saber em que *branch* você está?
5. Por que o envio de uma *branch* sua não é recusado?
6. Quais são as três partes de uma boa descrição de *pull request*?
7. Reescreva com Vi, Por quê e Sugestão: "Arruma esse `x`."
8. O colega comentou uma linha. Você corrigiu. Precisa abrir outro *pull request*?
9. O *pull request* foi juntado no site, mas o seu programa continua igual. O que faltou?
10. Você discorda de um comentário da revisão. O que faz?
