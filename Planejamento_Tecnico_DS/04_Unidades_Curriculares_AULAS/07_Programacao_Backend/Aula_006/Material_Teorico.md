# Aula 6 — Material teórico: conferir, explicar e entregar

**Programação Back-End (BE) · SA1 — Da planilha ao objeto: o cadastro da oficina**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. As telas do Visual Studio e do draw.io são reais, capturadas em 25/12/2026. Os programas foram compilados e executados com o .NET SDK 10.0.100.

## 1. O que é entregar

Num campeonato, o time não entra em campo sem conferir: chuteira, uniforme, escalação. Entregar um programa é igual. **Funcionou uma vez** não basta. Quem recebe quer saber três coisas:

1. **Ele acerta?** Você mostra com testes.
2. **Outra pessoa entende?** Você mostra com o código limpo e com o diagrama.
3. **Você sabe por que fez assim?** Você explica.

Hoje não há nada novo para programar. Você confere, explica e entrega o que construiu em cinco aulas.

## 2. A oficina em seis aulas

<img src="img/seis_aulas.png" alt="Seis degraus. Aula 1, a ficha: cada máquina é um objeto. Aula 2, sabe fazer: nasce completa e calcula. Aula 3, se protege: recusa o dado sem sentido. Aula 4, lista e ordem: o status fechado e a ficha na ficha. Aula 5, o desenho: cinco arquivos, uma página. Aula 6, a entrega: testada, explicada e enviada" width="620">

No começo, a oficina tinha um vetor para cada coluna, e um erro de posição trocava o limite de uma prensa pelo de outra. Hoje, cada máquina leva os próprios dados e recusa o que não faz sentido.

## 3. Código limpo, agora com classes

Em Lógica, a rubrica tinha nome, número e método. Com as classes, ela ganha uma pergunta nova. São três regras:

| Regra | O que quer dizer |
|---|---|
| **O nome explica** | A classe, o dado, o método e o número. Um número da regra ganha nome com `const` |
| **O método é curto** | Faz uma coisa só. A mesma conta não aparece duas vezes |
| **A classe tem um assunto só** | Cada dado mora na classe a que pertence |

A terceira é a mais fácil de esquecer, porque o código **parece** bonito. Veja este:

```csharp
class Jogador
{
    const int GastoPorPartida = 15;   // em %

    public string Nome { get; private set; }
    public int Bateria { get; private set; }   // em %
```

Os nomes são ótimos, e o número tem nome. Mas a bateria é **do controle**, e não do jogador. O que dá errado? A Lia joga uma partida e empresta o controle para o Caio, que joga mais uma:

<img src="img/de_quem_e_a_bateria.png" alt="À esquerda, a bateria está no jogador: Lia com 85% e Caio com 85%. Um controle só, com duas baterias, e as duas estão erradas. À direita, a bateria está no controle: Lia e Caio usam o controle azul, com 70%. Uma bateria só, com duas partidas a menos" width="620">

Quando um dado está na classe errada, o programa executa, mas conta uma história que não aconteceu.

## 4. Três perguntas para ler o próprio código

Ler o próprio código é difícil, porque você já sabe o que ele faz. Use estas perguntas:

1. **"Se a regra mudar, em quantos lugares eu mexo?"** A partida passa a gastar 20%. Com `const int GastoPorPartida = 15;`, você muda **uma** linha. Com `15` escrito no `if` e na conta, muda duas, e um dia esquece uma. Para achar um número solto, use **Ctrl + F** (Guia do Visual Studio, seção 23).
2. **"Leio este nome em voz alta. Dá para saber o que ele guarda?"** `controle azul` diz. `c1` não diz. Para trocar em todos os lugares de uma vez, use **Ctrl + R, Ctrl + R** (seção 21 do mesmo guia).
3. **"Este dado é mesmo desta classe?"** Se ele continua existindo quando a ficha some, talvez seja de outra.

**Trocou o nome de um dado, de um método ou de uma classe?** O diagrama também muda.

## 5. Um objeto novo entra em três lugares

A Nina chegou com o controle verde. O que muda no programa?

<img src="img/tres_lugares.png" alt="Um: criar. Controle verde igual a new Controle, 60; Jogador nina igual a new Jogador, Nina, verde. Dois: usar. nina ponto Controle ponto Jogar. Três: pôr no vetor. Jogador, colchetes, jogadores, igual a lia, caio, nina. As classes e o laço não mudam" width="600">

A tela ganha uma linha:

```text
Lia: controle com 70% de bateria
Caio: controle com 5% de bateria
Nina: controle com 45% de bateria
```

**Esqueceu o terceiro lugar?** O programa compila, executa e **não avisa nada**. A Nina só não aparece na tela, porque o laço percorre o vetor.

Compare com os vetores paralelos da Aula 1: uma máquina nova mexia em cada um deles, na mesma posição.

## 6. Testar com a tabela

Um teste não serve para mostrar que o programa funciona. Serve para **procurar onde ele falha**. Por isso a ordem importa:

<img src="img/ciclo_do_teste.png" alt="Cinco passos. Um: escreva o que você espera. Dois: digite uma linha de teste. Três: execute e leia a mensagem. Quatro: compare, é o que você escreveu? Cinco: apague a linha, e só então siga" width="620">

**Escrever antes** muda tudo. Quem executa primeiro olha a tela e pensa "deve ser isso mesmo".

Os testes do controle, executados:

| Teste | A linha | Espero | Apareceu |
|---|---|---|---|
| C1 | `azul.Bateria = 100;` | Não compila | `...o acessador set é inacessível` |
| C2 | `Controle teste = new Controle(120);` | Recusa | `Bateria inválida: 120%. Use de 0 a 100.` |
| C3 | `azul.Carregar();` | Aceita | `Lia: controle com 100% de bateria` |
| C4 | `caio.Controle.Jogar();` | Recusa | `Só 5% de bateria. Uma partida gasta 15%.` |

**Bons testes ficam na fronteira.** A bateria vai de 0 a 100. O valor 50 passa até num programa errado. Os valores que descobrem o erro são **-1, 0, 100 e 101**: os de fora têm de ser recusados, e os de dentro têm de entrar.

**Um programa também erra quando recusa demais.** Por isso toda tabela tem casos que devem ser aceitos.

### Não compila ou recusa?

São as duas proteções da Aula 3. Uma aparece **antes** de o programa começar; a outra, **enquanto** ele executa.

<img src="img/vs_porta_nao_existe.png" alt="Visual Studio. A linha ana.Gols igual a menos cinco, marcada com 1, está sublinhada. Na Lista de Erros, marcado com 2, o código CS0272" width="560">

Aqui a porta não existe: ninguém grava de fora (1), e o Visual Studio mostra o CS0272 (2).

<img src="img/vs_porteiro_recusou.png" alt="Visual Studio parado na linha do throw, marcada com 1. A janela Exceção Sem Tratamento mostra a mensagem, marcada com 2. Em Locais, marcado com 3, o valor recusado" width="560">

Aqui a porta existe, e o porteiro recusou: o programa parou no `throw` (1), com a mensagem (2) e o valor (3).

## 7. O diagrama e o código, linha por linha

O controle ganhou um método, o `Carregar()`. O programa está certo. E o diagrama? Ele ficou contando a história de ontem.

Confira sempre **do código para o diagrama**:

1. Conte os dados da classe no código. Conte na caixa.
2. Conte os métodos, com o construtor. Conte na caixa.
3. Os números são diferentes? Leia linha por linha até achar.

Para criar a linha que falta, clique na última linha da caixa e use **Ctrl + Enter**. Ela nasce como cópia (1), e você escreve por cima:

<img src="img/drawio_linha_nova.png" alt="A caixa Controle no draw.io, com a linha mais Jogar repetida. A cópia, marcada com 1, está escolhida" width="330">

**A imagem não se atualiza sozinha.** Mudou o `.drawio`? Exporte o `.png` de novo, por cima do antigo.

## 8. O VAR: conferir o trabalho de um colega

Você olhou o seu programa tantas vezes que já não vê o erro. Outra pessoa vê. No futebol, é o papel do VAR:

<img src="img/var.png" alt="À esquerda, quem está no VAR: escolhe quatro casos da tabela, compara o código com o desenho, escreve só o que viu, não conserta nada. Uma seta diz: olha esse lance. À direita, quem fez o programa: olha o lance, descobre a causa, decide e corrige, grava e envia" width="600">

| Não ajuda | Ajuda |
|---|---|
| "Está errado" | "Criei um controle com 120%, e o programa aceitou" |
| "O diagrama está incompleto" | "No código há `Carregar()`. Não achei na caixa" |

Repare: a frase que ajuda diz **o que a pessoa fez** e **o que apareceu**. Quem recebe consegue repetir o teste.

## 9. De quem é este dado?

É a pergunta da Aula 1, e agora você tem mais argumentos. Três testes ajudam:

| Pergunte | No controle sem fio |
|---|---|
| **De quem se fala?** "A bateria do..." | "...do controle". Ninguém diz "a bateria da Lia" |
| **Se a ficha sumir, o dado some junto?** | O jogador sai do jogo. A bateria continua no controle |
| **Se houver dois, o dado se repete?** | Dois jogadores usam o mesmo controle. A bateria ficaria escrita duas vezes |

A terceira pergunta é a mais forte: **dado repetido um dia fica diferente.**

E às vezes o dado **não cabe em nenhuma das classes que existem**. O tempo de uma partida é do jogador? É do controle? De nenhum dos dois: é da **partida**, que ainda não tem classe. Perceber isso já é projetar.

**Como explicar em uma frase:** "o dado está em ___ porque ___. Se estivesse em ___, aconteceria ___". Por exemplo: "a bateria está no `Controle` porque muda com o uso dele. Se estivesse no `Jogador`, emprestar o controle criaria uma segunda bateria".

## 10. Quando um teste falha

Falhou? Ótimo: você achou antes da oficina. Siga a pista:

| O que aconteceu | Onde procurar |
|---|---|
| O valor absurdo entrou, sem mensagem | O método que recebe o valor: falta o `if` com o `throw` |
| O valor certo foi recusado | O sinal da pergunta: `>` ou `>=`? |
| A linha que devia ser proibida compilou | O `set` do dado: falta o `private` |
| O objeto novo não aparece na tabela | O vetor: faltou o terceiro lugar |
| `O nome "..." não existe no contexto atual` | A linha usa o objeto **antes** de ele ser criado |
| `não é possível converter de "string"` | A classe pede a ficha, e você passou o nome |
| O diagrama tem uma linha a menos | O método ou o dado que chegou por último |

Mude **uma coisa** e execute de novo o teste que falhou. Depois, execute os outros: um conserto pode estragar o que já funcionava.

## 11. Onde isso aparece na indústria

- **Teste de aceite:** antes de usar um sistema, o cliente executa uma lista de casos combinados. É a sua tabela.
- **Revisão de código:** em muitas equipes, nenhum código entra sem outra pessoa ler. É o seu VAR.
- **Versão entregue:** a equipe marca qual versão foi para o cliente. É o seu último commit.

Numa oficina de verdade, um limite errado no cadastro pode deixar uma máquina trabalhando quente demais. Recusar o dado errado é parte da **segurança**.

## 12. Resumo e o roteiro da entrega

- Teste é para achar a falha. Escreva **antes** o que espera.
- O dado mora na classe a que pertence. Dado repetido um dia fica diferente.
- Um objeto novo entra em três lugares, e as classes não mudam.
- Código, diagrama e imagem mudam **juntos**.
- Quem confere descreve; quem fez, corrige.

**O roteiro**, na ordem:

1. A tela está certa, sem nenhuma linha de teste.
2. Os 14 casos passam.
3. O diagrama tem as mesmas linhas do código, e a imagem é a de hoje.
4. `git status`, `git add .`, `git commit -m "Versão entregue da SA1"` e `git push`.
5. O commit aparece no site.

| Palavra | O que quer dizer |
|---|---|
| Caso de teste | Uma linha para tentar, com o que se espera dela |
| Fronteira | O último valor que vale e o primeiro que não vale |
| Teste de aceite | A lista de casos que o cliente confere antes de usar |
| Revisão de código | Outra pessoa lê e testa o seu trabalho |
| Responsabilidade | O assunto de uma classe ou de um método |
| Rubrica | A tabela que descreve cada nível de um critério |

## 13. Verifique o que aprendeu

1. Um programa tem nomes claros e métodos curtos, mas guarda a bateria do controle dentro do jogador. Em que nível da rubrica ele está? Por quê?
2. Você criou o controle da Nina e jogou uma partida, mas esqueceu do vetor. O que aparece na tela? Alguma mensagem avisa?
3. Um colega testou `new Controle(50)` e disse: "a proteção funciona". Por que esse teste não prova isso? Quais valores você testaria?
4. No exemplo, o Caio está com 5% de bateria. O que acontece com `caio.Controle.Jogar();`?
5. A classe `Controle` ganhou o método `Carregar()`. O que muda no diagrama? Que outro arquivo precisa mudar?
6. No VAR, alguém escreveu: "a bateria está errada". Reescreva para ajudar quem fez o programa.
7. De quem é cada dado: a cor do controle, o recorde do jogador e o nome do jogo que os dois estão jogando?
8. A oficina comprou um sensor que mede até 200 °C. Quantos lugares mudam no código da `Maquina`? E no diagrama? Que testes você refaz?
