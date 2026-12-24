# Aula 19 — Material teórico: conflitos

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Pessoas, times e empresas são **fictícios**. As respostas do Git, do compilador e do Visual Studio são reais, de testes feitos em 24/12/2026 com o Git 2.51.2, o .NET 10 e o Visual Studio 2026.

## 1. A pergunta que ficou

Na Aula 18, três pessoas mudaram o mesmo arquivo no mesmo dia, e nenhuma mudança sumiu. Cada uma mexeu num lugar diferente. Ficou a pergunta: **e se duas pessoas mudarem a mesma linha?**

Hoje vocês vão provocar isso de propósito, duas vezes, e sair com o programa funcionando.

## 2. Duas ideias para a mesma falta

O plano de jogo diz `Falta: Nina chuta direto`. No mesmo dia:

- a Lia, na *branch* dela, completa: **no canto esquerdo**;
- na `main`, alguém completa: **por cima da barreira**.

As duas ideias são boas. As duas mexeram na mesma linha. Na hora de juntar, o Git para:

<img src="img/duas_ideias.png" alt="A branch ideia-da-lia e a main saem do mesmo ponto e mudam a mesma linha da falta. Na hora de juntar, o Git para e pergunta. Você decide, e as duas ideias ficam" width="600">

**Conflito** é isto: duas mudanças no mesmo lugar, e o Git não sabe qual vale. Ele não escolhe por você, porque escolher errado apagaria o trabalho de alguém. Na semana perdida da Aula 17, não havia ninguém para perguntar: o último arquivo salvo apagava o outro.

> **Conflito não é erro, e não é culpa de ninguém.** É uma pergunta do Git.

## 3. Quando acontece

<img src="img/quando_da_conflito.png" alt="Arquivos diferentes: o Git junta sozinho. Mesmo arquivo, em linhas longe uma da outra: o Git junta sozinho. Mesma linha ou linha vizinha: conflito, você decide" width="600">

Os dois primeiros casos são os da Aula 18. O terceiro é o de hoje. Repare: linhas **vizinhas** também dão conflito, porque o Git compara trechos, e não palavras.

## 4. As três marcas

O Git escreve a pergunta **dentro do arquivo**:

<img src="img/marcas_do_conflito.png" alt="Menor-menor HEAD: começa aqui, a branch em que você está. Depois, o que está na sua branch. Sinais de igual: a divisória. Depois, o que está chegando. Maior-maior e o nome: termina aqui, o nome da outra branch" width="600">

- Entre `<<<<<<< HEAD` e `=======` está o que há na **branch em que você está**. `HEAD` quer dizer "onde estou agora".
- Entre `=======` e `>>>>>>> nome` está o que **está chegando**.

O resto do arquivo, fora das marcas, já foi juntado. Você só cuida do trecho marcado.

## 5. Os quatro passos

<img src="img/quatro_passos.png" alt="1, pare e leia: o que cada lado queria? 2, escreva como deve ficar, sem as marcas. 3, execute e confira os casos de teste. 4, grave com git add e git commit" width="600">

A ordem importa. Quem começa pelo passo 2, sem ler, costuma apagar o trabalho do colega. Quem pula o passo 3 grava um programa quebrado.

## 6. Um conflito do começo ao fim

A cantina do time mostra `Copos de açaí: 3`. Dois pedidos chegaram no mesmo dia: mostrar o **tamanho** do copo e mostrar que vem com **granola**. O do tamanho foi juntado primeiro. Quem fez o da granola traz a `main` para a sua *branch*:

```text
> git switch main
> git pull
> git switch copo-com-granola
> git merge main
Auto-merging Cantina/Program.cs
CONFLICT (content): Merge conflict in Cantina/Program.cs
Automatic merge failed; fix conflicts and then commit the result.
```

O arquivo ficou assim:

```text
Console.WriteLine("CANTINA DO TIME");
<<<<<<< HEAD
Console.WriteLine($"Copos de açaí com granola: {copos}");
=======
Console.WriteLine($"Copos de açaí de 300 ml: {copos}");
>>>>>>> main
double total = PrecoDoAcai * copos;
```

**1. Ler.** Em cima, a granola: quem tem alergia precisa saber antes. Embaixo, o tamanho: o time perguntava toda vez. As duas informações cabem na mesma linha.

**2. Escrever.** A linha nova não é a de cima nem a de baixo. As três marcas saem:

```csharp
Console.WriteLine("CANTINA DO TIME");
Console.WriteLine($"Copos de açaí de 300 ml com granola: {copos}");
double total = PrecoDoAcai * copos;
```

**3. Executar.** A tela mostra as duas informações, e o total continua certo:

```text
CANTINA DO TIME
Copos de açaí de 300 ml com granola: 3
Total: R$ 25,20
```

**4. Gravar.** O `git add` avisa ao Git que aquele arquivo está resolvido. O `git commit` termina a junção:

```text
> git add .
> git commit -m "Junta a main: tamanho e granola"
[copo-com-granola 1317485] Junta a main: tamanho e granola
> git push
```

No site, o *pull request* deixa de mostrar o conflito e pode ser juntado.

## 7. O commit que tem dois pais

Um commit comum continua **um** commit. O commit que resolve um conflito junta **dois**, e por isso é chamado de **commit de mesclagem** (*merge commit*). No desenho, as duas linhas se encontram nele:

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

As duas mudanças continuam no histórico, com o nome de quem fez. É a prova de que ninguém perdeu trabalho.

## 8. Como decidir

| A situação | O que fazer | Exemplo |
|---|---|---|
| **Os dois cabem** | Escreva uma versão que atende aos dois | O tamanho e a granola na mesma linha |
| **Só um vale** | Fique com ele e diga por quê | Um lado corrigiu um erro que o outro ainda tem |
| **Precisa perguntar** | Não escolha sozinho. Pergunte a quem pediu | "O portão abre às 8h" e "O portão abre às 9h" |

O terceiro caso é o mais importante. O código não diz a que horas o portão abre. Uma pessoa diz.

## 9. Três armadilhas

**Ficar só com a minha.** O programa compila, executa, e o trabalho do colega sumiu sem aviso. É a semana perdida outra vez.

**Aceitar os dois sem ler.** Deixar as duas linhas, uma embaixo da outra, também compila. A cantina passa a mostrar o mesmo açaí duas vezes:

```text
Copos de açaí com granola: 3
Copos de açaí de 300 ml: 3
Total: R$ 25,20
```

**Esquecer uma marca.** O Git **não** confere: ele grava o arquivo com as marcas dentro. Quem percebe é o compilador, com um erro para cada marca:

```text
error CS8300: Marcador de conflito de mesclagem encontrado
```

As duas primeiras passam pelo compilador. Por isso o passo 3 é **executar e conferir os casos de teste**, e não só compilar.

## 10. Quero desistir

Abriu o conflito e não sabe quem tem razão? Dá para voltar atrás:

```text
> git merge --abort
> git status
On branch main
nothing to commit, working tree clean
```

O arquivo volta a ser como era antes do `git merge`, e as duas *branches* continuam inteiras. Pergunte a quem precisa e tente de novo depois. Só funciona **antes** do commit.

## 11. No computador ou no site?

| Onde | Bom para | Cuidado |
|---|---|---|
| **No computador**, com o Visual Studio | Código | É o jeito desta aula: dá para executar antes de gravar |
| **No site**, em **Resolve conflicts** | Um texto, como o README | Não dá para executar o programa |

O Visual Studio também tem um **Editor de Mesclagem**, com os dois lados em cima e o resultado embaixo. O Guia do Git mostra a tela, na seção 43. Ele ajuda a ver, mas quem decide continua sendo você.

## 12. A conversa

Um conflito no arquivo pode virar um conflito entre pessoas. Depende da primeira frase:

| Em vez de | Diga |
|---|---|
| "Quem mexeu na minha linha?" | "Nós dois mudamos a mesma linha. O que você queria com a sua mudança?" |
| "Vou deixar a minha." | "Dá para ficar com as duas? Olhe como ficaria." |
| "O Git quebrou o meu código." | "O Git parou para a gente decidir." |

Quem resolve **avisa** o que fez. A mensagem do commit ajuda: `Junta a main: tamanho e granola` diz que as duas mudanças ficaram.

## 13. Como ter menos conflitos

Acabar com eles não dá: quem trabalha junto mexe nas mesmas coisas. Dá para ter **menos**, e **menores**:

1. **Comece do mais novo:** `git switch main` e `git pull` antes de criar a *branch*.
2. **Mudanças pequenas.** Uma *branch* de um dia encontra menos gente do que uma de um mês.
3. **Junte logo.** *Pull request* parado envelhece.
4. **Combine antes.** "Vou mexer no `Classificar` hoje" evita metade dos conflitos.

## 14. Onde isso aparece na indústria

- **Dois turnos, uma máquina.** O turno da manhã muda a velocidade, e o da noite muda a temperatura da mesma receita. Alguém precisa ler as duas mudanças juntas antes de produzir.
- **A decisão fica registrada.** O commit de mesclagem diz quem decidiu, quando e o que ficou.
- **Testar depois de juntar.** Duas mudanças que funcionam separadas podem não funcionar juntas. Equipes de software executam os testes de novo a cada junção.

## 15. Resumo e palavras novas

- Conflito: duas mudanças no mesmo lugar. O Git para e pergunta.
- Em cima (`HEAD`), a sua *branch*. Embaixo, o que está chegando.
- Quatro passos: **ler, escrever, executar, gravar**.
- Os dois cabem, só um vale, ou precisa perguntar.
- O Git não avisa se sobrou uma marca. O compilador avisa. O caso de teste mostra se faltou uma mudança.
- `git merge --abort` desiste sem perder nada, antes do commit.

| Palavra | O que é |
|---|---|
| Conflito | Duas mudanças no mesmo lugar, que o Git não sabe juntar sozinho |
| `HEAD` | O ponto em que você está agora |
| Marcas do conflito | As linhas `<<<<<<<`, `=======` e `>>>>>>>` |
| Resolver | Escrever a versão que fica e apagar as marcas |
| Commit de mesclagem | O commit que junta duas linhas da história |
| `git merge --abort` | Desiste da junção e volta ao que era antes |

## 16. Verifique o que aprendeu

1. Por que o Git não escolhe sozinho um dos dois lados?
2. Duas pessoas mudaram o mesmo arquivo. Sempre dá conflito?
3. No arquivo, o que está entre `<<<<<<< HEAD` e `=======`?
4. Quais são os quatro passos para resolver?
5. O programa compilou depois da resolução. Já posso gravar?
6. O que o Git faz se você gravar com uma marca esquecida?
7. Um lado diz "treino às 18h", o outro diz "treino às 19h". O que você faz?
8. Para que serve o `git add` durante um conflito?
9. Você abriu o conflito errado e quer voltar atrás. Qual é o comando?
10. Dê duas ideias para a equipe ter menos conflitos.
