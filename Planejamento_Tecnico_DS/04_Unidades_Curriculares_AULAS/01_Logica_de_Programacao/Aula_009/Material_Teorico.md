# Aula 9 — Material teórico: repetir com o laço `while` e abrir o projeto Monitor de Turno

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas (abertura do projeto)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026. As telas do console são as saídas reais, com os valores digitados.

## 1. Retomada

Até a Aula 8, os seus programas andavam **só para a frente**: liam os valores, faziam as perguntas (`if`, `else if`, `else`), mostravam a resposta e terminavam. Para testar outra leitura da P-07, era preciso **executar o programa de novo**.

Agora pense num jogo: ele não fecha depois de cada fase. Enquanto o jogador tem vidas, a partida continua. O programa **repete** a mesma parte várias vezes.

Hoje você vai aprender:

- a **repetir** um pedaço do programa com o laço `while`;
- a desenhar a repetição no fluxograma, com a **seta que volta**;
- a reconhecer, encerrar e corrigir um **programa que nunca para**;
- a **planejar** um projeto em etapas, num quadro com três colunas.

No fim, você cria o projeto **Monitor de Turno**, com um menu que volta a aparecer até o usuário escolher Sair.

## 2. Repetir "enquanto": a ideia

A regra do jogo, em português:

> **Enquanto** houver vidas, a partida continua.

Ela tem três partes:

| Parte | No jogo |
|---|---|
| Uma **pergunta** | Ainda há vidas? |
| O que se **repete** quando a resposta é Sim | Jogar a fase e ver quantas vidas restaram |
| O que vem **depois**, quando a resposta é Não | FIM DE JOGO |

Você já segue regras assim: enquanto o juiz não apita, o jogo segue; enquanto a senha estiver errada, o celular pede de novo; enquanto houver ingresso, a fila anda.

## 3. A seta que volta no fluxograma

No fluxograma, a repetição usa o **mesmo losango** da decisão. A diferença é uma seta: do último passo do lado do **Sim** sai uma **seta que volta** para a pergunta.

![A partida continua enquanto houver vidas: o losango com a seta que volta](img/exemplo_vidas_diagrama.png)

Como ler:

1. o programa guarda 3 em `vidas`;
2. chega ao losango e pergunta: `vidas > 0?`;
3. se **Sim**, faz os dois passos da direita e **volta para a pergunta**;
4. se **Não**, sai para baixo e mostra FIM DE JOGO.

Cada passagem pelos passos da direita é uma **volta**.

> **`if` ou repetição?** Olhe a seta que sai do último passo do Sim. Se ela segue para o Fim, é um `if`. Se ela volta para a pergunta, é uma repetição.

O passo a passo para desenhar a seta que volta está no Guia do draw.io, seção 14.

## 4. O laço `while` em C\#

`while` quer dizer **enquanto**. O nome do comando que repete é **laço de repetição**.

```csharp
while (pergunta)
{
    // o que se repete enquanto a resposta for Sim
}
// o que vem depois do laço
```

A forma é igual à do `if`: a pergunta entre parênteses e um bloco entre chaves. O que muda é o fim do bloco: na chave `}`, o programa **volta para a pergunta**.

### Exemplo resolvido — As vidas do jogo (projeto `Codigo_Fonte/Exemplo_Vidas`)

O jogador começa com 3 vidas. Depois de cada fase, ele digita quantas restaram.

```csharp
int vidas = 3;

while (vidas > 0)
{
    Console.WriteLine("A partida continua!");
    Console.Write("Quantas vidas restaram? ");
    vidas = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("FIM DE JOGO");
```

Execução real, com 2, 1 e 0:

```text
A partida continua!
Quantas vidas restaram? 2
A partida continua!
Quantas vidas restaram? 1
A partida continua!
Quantas vidas restaram? 0
FIM DE JOGO
```

O teste de mesa, volta por volta:

| Pergunta `vidas > 0?` | `vidas` na hora da pergunta | Resposta | O que o programa faz |
|---|---|---|---|
| 1ª | 3 | Sim | Mostra "A partida continua!" e lê 2 |
| 2ª | 2 | Sim | Mostra "A partida continua!" e lê 1 |
| 3ª | 1 | Sim | Mostra "A partida continua!" e lê 0 |
| 4ª | 0 | **Não** | Sai do laço e mostra FIM DE JOGO |

Repare: foram **4 perguntas** e **3 voltas**. A última pergunta é a que faz o laço parar.

### As três peças do laço

Todo laço `while` desta aula tem três peças. Se faltar uma, o laço não funciona.

| Peça | No exemplo | Se faltar |
|---|---|---|
| 1. O **valor de antes** | `int vidas = 3;` | O laço pode nem começar |
| 2. A **pergunta** | `while (vidas > 0)` | — |
| 3. A **mudança**, dentro do laço | `vidas = Convert.ToInt32(Console.ReadLine());` | O laço nunca para |

## 5. Exemplo resolvido — As voltas do treino (projeto `Codigo_Fonte/Exemplo_VoltasNaPista`)

O treinador quer que o programa pergunte, a cada volta na pista, se o treino continua.

```csharp
int resposta = 1;

while (resposta == 1)
{
    Console.WriteLine("Mais uma volta na pista!");
    Console.Write("Continua o treino? (1 = sim, 0 = não): ");
    resposta = Convert.ToInt32(Console.ReadLine());
}

Console.WriteLine("Treino encerrado. Hora de alongar.");
```

Execução real, com 1, 1 e 0:

```text
Mais uma volta na pista!
Continua o treino? (1 = sim, 0 = não): 1
Mais uma volta na pista!
Continua o treino? (1 = sim, 0 = não): 1
Mais uma volta na pista!
Continua o treino? (1 = sim, 0 = não): 0
Treino encerrado. Hora de alongar.
```

**Por que `resposta` começa com 1?** Porque a pergunta vem **antes** do bloco. Se `resposta` começasse com 0, a primeira resposta já seria Não, e o programa pularia o laço inteiro. O valor de antes é escolhido para **deixar entrar**.

![O fluxograma das voltas do treino](img/exemplo_voltas_na_pista_diagrama.png)

**Quando o valor de antes não é nenhuma opção.** No narrador da partida (AT03), os lances são 1, 2 e 0, e o 0 encerra. A variável começa com **-1**, que não é nenhum lance: quer dizer "ainda não houve lance". O mesmo truque aparece no menu do Monitor de Turno.

## 6. O programa que nunca para

O erro mais comum da repetição é esquecer a **peça 3**: nada muda dentro do laço. A resposta da pergunta é sempre Sim, e o programa repete **para sempre**. O nome disso é **laço infinito**.

Na AT03 você vai provocar esse erro de propósito. Teste real, com a linha da leitura virada comentário:

![O programa que nunca para: a mesma pergunta sem fim](../Ferramentas/img/vs_18_programa_que_nunca_para.png)

O programa não travou e o computador não quebrou. Ele está fazendo exatamente o que foi escrito.

**Como encerrar:**

- no Visual Studio, com o botão verde (F5): **Parar Depuração** (o quadrado vermelho) ou **Shift + F5**;
- em qualquer janela de console: feche a janela no **X**, ou aperte **Ctrl + C**.

**Como corrigir:** procure a linha que muda a variável da pergunta. Ela existe? Está **dentro** das chaves do laço?

O Guia do Visual Studio, seção 15, mostra os botões.

## 7. Onde fica cada linha

A posição da linha muda o programa. Compare, no exemplo das vidas:

| Linha | Onde está | Quantas vezes acontece (2, 1 e 0 digitados) |
|---|---|---|
| `int vidas = 3;` | Antes do laço | 1 vez |
| `Console.WriteLine("A partida continua!");` | Dentro do laço | 3 vezes |
| `Console.WriteLine("FIM DE JOGO");` | Depois do laço | 1 vez |

Se `Console.WriteLine("FIM DE JOGO");` fosse para **dentro** das chaves, ela apareceria em toda volta. Teste real, com 1 e 0 digitados:

```text
A partida continua!
Quantas vidas restaram? 1
FIM DE JOGO
A partida continua!
Quantas vidas restaram? 0
FIM DE JOGO
```

> **A variável é criada uma vez só, antes do laço.** Dentro do laço, escreva `vidas = ...`, sem o `int`. Com o `int` dentro, o programa não compila (seção 10).

## 8. A decisão dentro da repetição

Dentro do laço pode haver qualquer comando que você já conhece, inclusive o `if / else if / else` da Aula 7. É o que faz o narrador da AT03 e o que o menu do Monitor de Turno precisa: **ler** a opção, **responder** conforme a opção e **voltar**.

```csharp
while (lance != 0)
{
    // ler o lance
    // if / else if: responder conforme o lance
}
```

`!=` quer dizer **diferente de** (Aula 6). Lê-se: enquanto o lance for diferente de zero.

Organize com o **recuo** (a tecla Tab): o que está dentro do laço fica um passo para a direita; o que está dentro do `if`, dois passos. O Visual Studio faz isso sozinho quando você escreve as chaves primeiro.

## 9. A SA3: o projeto Monitor de Turno

**O pedido.** Na Metalúrgica Horizonte (fictícia), a manutenção quer entender como as prensas se comportam durante o turno. Um coletor grava, a cada hora, a temperatura e a vibração de cada máquina num arquivo, mas ninguém consegue analisar os dados. O supervisor pediu uma ferramenta que mostre estatísticas por máquina e por hora, destaque os alertas e gere um relatório do turno (LOG-SA3, seção 9).

É um trabalho grande para uma aula só. Por isso a SA3 é um **projeto**: tem início, fim e etapas, e cada etapa entrega uma parte que já funciona.

| Etapa | O que o programa ganha | Quando |
|---|---|---|
| 1 | Menu e entrada validada, com laços | Aula 10 (o menu começa **hoje**) |
| 2 | Estatísticas com vetores e a tabela máquina × hora | Aula 12 |
| 3 | Leitura do arquivo do coletor e gravação do relatório | Aula 14 |
| 4 | Código limpo, README, publicação no GitHub e apresentação | Aulas 15 e 16 |

Vetores, arquivos e GitHub ainda não foram ensinados: cada um chega na aula da sua etapa.

### O quadro A fazer, Fazendo, Feito

Para não se perder num projeto longo, a equipe deixa o trabalho **à vista**. O quadro tem três colunas, e cada tarefa é um cartão que anda da esquerda para a direita:

| A fazer | Fazendo | Feito |
|---|---|---|
| O que ainda não começou | O que alguém está fazendo agora | O que está pronto **e foi testado** |

As regras do nosso quadro:

1. cada cartão tem **uma tarefa**, escrita com um verbo: "Mostrar o menu", e não "Menu";
2. cada cartão diz quando está **pronto**: "Pronto quando o menu mostra as três opções";
3. cada pessoa faz **uma tarefa de cada vez**;
4. o cartão só vai para **Feito** depois do teste.

Esse tipo de quadro é conhecido como **quadro Kanban**. Ele é estudado com mais detalhe na UC de Levantamento de Requisitos (PC p. 33). Aqui ele é só uma ferramenta de organização da SA3, em papel.

**O planejamento é do grupo. O programa é de cada um.** O grupo monta um quadro só; cada aluno escreve o seu Monitor de Turno, no próprio repositório.

### O que o menu precisa fazer hoje

- mostrar o cabeçalho **uma vez** e o menu **a cada volta**;
- **1** e **2**: mostrar que a opção está em construção;
- **0**: mostrar a despedida e terminar;
- qualquer outro número: avisar `Opção inválida. Escolha 1, 2 ou 0.` e mostrar o menu de novo.

O registro das leituras (opção 1) e o resumo (opção 2) serão feitos nas próximas etapas. Uma opção "em construção" é normal num projeto: o caminho já existe, e o conteúdo entra depois.

### Um projeto novo, um repositório novo

O Monitor de Turno não faz parte da SA1 nem da SA2. Ele ganha uma pasta própria, `LOG\SA3_MonitorDeTurno`, e um **repositório próprio**, com os comandos que você já conhece da Aula 5: `git init`, `dotnet new gitignore`, `git config`, `git add`, `git commit`. As telas estão no Guia do Git, seção 19.

## 10. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| A mesma mensagem sem parar | Nada muda dentro do laço, ou a leitura ficou fora das chaves (teste real) | Encerre (seção 6) e coloque a leitura **dentro** do laço |
| O programa fica parado e não mostra nada (teste real) | Ponto e vírgula depois do `while (...)`: o laço repete o vazio. O Visual Studio avisa: `CS0642: Instrução empty possivelmente incorreta` | Apague o `;` depois dos parênteses |
| Só a primeira linha se repete sem parar (teste real) | Faltaram as chaves: sem elas, só a primeira linha fica no laço | Coloque `{` e `}` |
| O programa termina sem mostrar o menu (teste real) | A pergunta já deu Não na primeira vez: `while (opcao == 0)`, ou `opcao` começou com 0 | Confira o valor de antes e a pergunta |
| Erro `CS0136`, "não pode ser declarado neste escopo" (teste real) | Escreveu `int` de novo dentro do laço | Dentro do laço, só `opcao = ...` |
| Erro `CS0029`, "Não é possível converter implicitamente tipo "int" em "bool"" (teste real) | Um `=` só na pergunta | Para comparar: `!=`, `==`, `>`, `<` |
| O menu aparece só uma vez; depois, só a pergunta (teste real) | As linhas que mostram o menu ficaram antes do laço | Leve essas linhas para dentro das chaves |
| `FormatException` ao digitar uma letra (teste real) | O programa espera um número | Execute de novo e digite um número. Tratar letras fica para uma próxima etapa do curso |

## 11. Onde isso aparece na indústria

- **Painéis de máquina e caixas eletrônicos** mostram um menu que volta depois de cada operação, até alguém encerrar.
- **Sistemas de supervisão** leem os sensores sem parar enquanto o turno está em andamento. Nesse caso, repetir por muito tempo é o que se quer, e existe um comando claro para parar.
- **Projetos em etapas, com quadro à vista:** equipes de desenvolvimento combinam entregas pequenas e acompanham o andamento num quadro, em papel ou no computador.

## 12. Resumo

- O laço **`while`** repete um bloco **enquanto** a resposta da pergunta for Sim.
- No fluxograma, é um losango com uma **seta que volta** para a pergunta.
- As três peças: o **valor de antes**, a **pergunta** e a **mudança** dentro do laço.
- A pergunta vem antes: o laço pode acontecer **zero** vezes.
- Sem a mudança, o laço é **infinito**. Para encerrar: Parar Depuração, X da janela ou Ctrl + C.
- O que está antes ou depois das chaves acontece uma vez; o que está dentro acontece em toda volta.
- A SA3 é um **projeto** em 4 etapas, acompanhado no quadro **A fazer, Fazendo, Feito**.

## 13. Palavras novas

| Palavra | O que é |
|---|---|
| Laço de repetição | O comando que repete um bloco do programa |
| `while` | "Enquanto": repete enquanto a pergunta der Sim |
| Volta | Cada vez que o bloco do laço é executado |
| Seta que volta | No fluxograma, a seta do último passo do laço até a pergunta |
| Laço infinito | O laço que nunca para, porque a resposta é sempre Sim |
| Menu | A lista de opções que o programa mostra ao usuário |
| Projeto | Um trabalho com início, fim e etapas com entregas |
| Etapa | Uma parte do projeto, com uma entrega que funciona |
| Quadro A fazer, Fazendo, Feito | O quadro em que os cartões mostram o andamento das tarefas |

## 14. Verifique o que aprendeu

1. No exemplo das vidas, quantas vezes a pergunta é feita se o jogador digitar 1 e depois 0? Quantas voltas acontecem?
2. O que aparece se `vidas` começar com 0?
3. No fluxograma, como você diferencia um `if` de uma repetição?
4. Quais são as três peças do laço no exemplo das voltas do treino?
5. Um colega diz que o programa dele "travou": a mesma frase aparece sem parar. O que você olha primeiro no código?
6. Escreva em português a pergunta `while (opcao != 0)`.
7. Por que `opcao` começa com -1 no menu, e não com 0?
8. O cabeçalho do Monitor de Turno aparece uma vez, e o menu aparece várias. Onde cada um fica no código?
9. Reescreva este cartão para seguir as regras do quadro: "Commit".
10. Por que o cartão só vai para Feito depois do teste?
