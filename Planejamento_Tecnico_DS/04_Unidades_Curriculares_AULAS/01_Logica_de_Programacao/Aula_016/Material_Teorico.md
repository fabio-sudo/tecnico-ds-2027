# Aula 16 — Material teórico: apresentar e entregar

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas foram compilados e executados com o .NET SDK 10.0.100, e os comandos, com o Git 2.51.2, em 24/12/2026. No lugar do nome da conta do GitHub, aparece `SEU-USUARIO`.

## 1. O Monitor em oito aulas

Na Aula 9, o Monitor de Turno era um menu que repetia. Veja o que ele ganhou:

| Aula | O que entrou | O que o programa passou a fazer |
|---|---|---|
| 9 | `while` | Mostra o menu até escolher 0 |
| 10 | `for`, contador e acumulador | Recusa leitura errada e mostra o resumo |
| 11 | Vetor | Guarda todas as leituras do turno |
| 12 | Matriz | Mostra a tabela das prensas, com médias e alertas |
| 13 | Leitura de arquivo | Recebe as leituras do coletor |
| 14 | Gravação, métodos e linha com defeito | Grava o relatório e não para com um dado ruim |
| 15 | README e GitHub | Está na nuvem, com uma página que explica |

Hoje não entra nada novo no programa. Hoje você **mostra** e **entrega**.

## 2. O que é entregar um programa

Um programa está pronto para entregar quando responde **sim** a três perguntas:

| Pergunta | Como você descobre |
|---|---|
| **Funciona com dados que eu nunca vi?** | Executa com um turno novo e confere uma conta à mão |
| **Outra pessoa consegue usar?** | Alguém segue o README sem perguntar nada |
| **Eu sei explicar?** | Você aponta uma linha e diz o que ela faz |

"No meu computador funciona" responde só um pedaço da primeira.

## 3. A rubrica de código limpo

**Rubrica** é uma tabela que diz, antes, como o trabalho vai ser olhado. Ela tem níveis, e cada nível descreve o que se vê.

As três regras da Aula 14:

1. **O nome diz o que é.**
2. **Sem número mágico:** valor fixo tem nome, com `const`.
3. **Método curto, com uma tarefa só,** sem bloco repetido.

| Nível | O que se vê no código |
|---|---|
| **4** — Plenamente desenvolvida | As três regras valem no programa inteiro, e a pessoa **explica por que** uma parte ficou assim |
| **3** — Desenvolvida | As três regras valem, com um ou dois deslizes pequenos: um nome vago, um número solto. Outra pessoa lê e entende |
| **2** — Em desenvolvimento | Uma das três regras falta no programa, ou os deslizes são muitos. Quem lê precisa perguntar |
| **1** — Não desenvolvida | Faltam duas ou três regras. Só quem escreveu entende |

#### Um exemplo de cada regra

| Regra | Assim, quem lê precisa perguntar | Assim, quem lê entende |
|---|---|---|
| 1 | `x = x + 1;` | `naMeta = naMeta + 1;` |
| 2 | `if (passos[pessoa, dia] >= 8000)` | `if (passos[pessoa, dia] >= MetaDePassos)` |
| 3 | A mesma soma copiada para a Ana, a Bia e o Leo | `CalcularMedia(passos, pessoa)`, chamado no laço |

A diferença entre o 3 e o 4 não está só no código. Está na sua **explicação**.

**O nível descreve o código, e não a pessoa.** Ele muda no próximo commit.

## 4. Ler o próprio código

É difícil ver um nome ruim no código que você mesmo escreveu, porque **você sabe** o que ele guarda. Três truques:

1. **Leia em voz alta.** "Se a tabela da máquina e da hora for maior ou igual à temperatura de alerta" dá para falar. "Se tê de i e jota for maior ou igual a setenta", não.
2. **Procure os números.** No Visual Studio, tecle **Ctrl + F** e digite `70`. Ele só pode aparecer na linha da constante. Veja o Guia do Visual Studio, seção 23.
3. **Pergunte: e se o valor mudar?** Se a supervisão quiser o alerta a partir de 75 °C, em quantos lugares você mexe? A resposta certa é **um**.

O `0` que começa um contador e o `1` que soma um não são números mágicos.

Achou um deslize? Mude **uma coisa de cada vez** e execute. A tela precisa continuar igual.

## 5. O achado: da tabela para uma frase

A supervisão não quer doze números. Ela quer saber **o que fazer**.

| | Exemplo, com os passos do grupo |
|---|---|
| **Dado** | 10200, 7800, 12000 e 10000 |
| **Informação** | A Bia fez média de 10.000 passos e bateu a meta em 3 dos 4 dias |
| **Decisão** | A Bia pode puxar a caminhada do grupo |

O **achado** é a frase que liga a tabela a uma decisão. Para achar o seu, faça cinco perguntas à tabela:

1. **Alguma linha é diferente das outras?** O assunto é aquela máquina.
2. **Alguma coluna é diferente das outras?** O assunto é aquela hora: o que aconteceu com todas?
3. **A média esconde um valor alto?** Compare a média com o maior valor da linha.
4. **Está subindo?** Hoje ainda está bem, mas para onde vai?
5. **Falta algum dado?** Uma leitura que não chegou não é uma leitura normal.

Escreva a frase com três partes: **o quê, onde ou quando, e o que olhar**.

> Tabela dos passos: "O Leo está longe da meta: média de 3.967 passos. **E falta um dia dele**, porque o relógio ficou sem bateria. Antes de comparar, vale conferir o relógio."

## 6. Cinco minutos para mostrar

![Os cinco blocos da apresentação, com um minuto para cada: o problema, o programa, o achado, o código e o repositório](img/roteiro_5_minutos.png)

| Minuto | Bloco | O que mostrar | Uma frase para começar |
|---|---|---|---|
| 1 | **O problema** | Nada ainda. Olhe para quem ouve | "A supervisão anotava as temperaturas no papel..." |
| 2 | **O programa** | A opção 4, executando | "Este é o turno que eu recebi do coletor..." |
| 3 | **O achado** | A linha ou a coluna que importa | "O que a manutenção precisa saber é..." |
| 4 | **O código** | **Um** método seu | "Este método recebe... e devolve..." |
| 5 | **O repositório** | O README e os commits | "Quem quiser usar, começa por aqui..." |

#### Exemplo: os passos do grupo, em cinco frases

1. O professor de Educação Física quer saber quem está perto de 8.000 passos por dia.
2. O programa lê o arquivo do relógio e monta a tabela. Aqui ele avisou que a linha 10 veio com defeito.
3. A Bia bateu a meta em 3 dias. O Leo está longe, e falta um dia dele.
4. Este método, `CalcularMedia`, recebe a tabela e a pessoa, soma só os dias com registro e devolve a média.
5. No README está como executar e o que aparece.

**O roteiro é para usar.** Você pode ler. Mostrar um produto não é decorar um texto.

## 7. Perguntar, responder e o que fazer se algo travar

**Antes de começar:** o programa já executou uma vez, a letra está grande (no editor e no console, **Ctrl + roda do mouse**), e as outras janelas estão fechadas.

| Se acontecer... | Faça |
|---|---|
| O programa não executa | Diga o que deveria aparecer e mostre o exemplo que está no README |
| Você esqueceu a frase | Olhe o roteiro. Silêncio de três segundos não é erro |
| O tempo está acabando | Pule para o próximo bloco. O achado vem antes do código |
| Perguntaram algo que você não sabe | "Não sei. Vou olhar e respondo." É uma resposta de profissional |

**Uma pergunta que ajuda** é sobre o programa: "o que acontece se faltar uma hora inteira?". Uma pergunta que não ajuda é "por que você fez assim?", com cara de bronca.

**Um ponto forte** diz o que você viu: "o aviso da linha com defeito mostra o número da linha". "Ficou legal" não ajuda ninguém.

## 8. Autonomia: a rubrica e o registro

**Autonomia** não é fazer tudo sozinho. É saber **o que fazer antes de pedir ajuda**.

| Nível | O que se vê |
|---|---|
| **4** — Plenamente desenvolvida | Lê a mensagem, procura no material ou no guia e só então pede ajuda, dizendo o que já tentou. Registra onde travou, onde procurou e o que decidiu, sem ser lembrado |
| **3** — Desenvolvida | Quase sempre procura antes de pedir ajuda. Registra as decisões, às vezes depois de um lembrete |
| **2** — Em desenvolvimento | Procura quando o docente pergunta "onde você já procurou?". Registra pouco |
| **1** — Não desenvolvida | Pede a resposta antes de procurar, mesmo com o lembrete, e não registra |

Pedir ajuda **não baixa** o nível. O que conta é o que vem antes.

#### Um registro de decisão que ajuda

| Onde travei | O que apareceu | Onde procurei | O que decidi |
|---|---|---|---|
| A tabela mostrou 700,0 no lugar de 70,0 | Nenhuma mensagem: o programa não parou | Material da Aula 13, seção 7 | Usar `CultureInfo.InvariantCulture` na hora de converter |

O nível é o que se repete nas oito aulas da SA3, e não o que aconteceu num dia só.

## 9. A prova prática por dentro

A prova usa o **seu** programa e um **turno novo**. Ela não pede código novo.

| Parte | O que você faz | Por quê |
|---|---|---|
| **A — O turno novo** | Faz uma prensa à mão, executa e compara | Para confiar no número da tela, você precisa de outro jeito de chegar nele |
| **B — Casos difíceis** | Letra no menu, valor fora da faixa, arquivo que falta | O programa não pode parar no meio do turno |
| **C — Explicar o código** | Escreve o que faz um laço, uma decisão e um método seu | Quem entende o próprio código consegue mudar |
| **D — Entregar** | Commit, envio e conferência no site | O que não foi enviado não foi entregue |

- **Pode consultar:** o seu repositório, o caderno, este material, os exemplos e os guias.
- **Não pode:** colega, nem código pronto de um assistente de inteligência artificial.
- **Deu errado?** O docente diz qual teste falhou. Você pode corrigir até o fim do tempo.

#### Conferir a média quando falta uma leitura

Some só as leituras que chegaram e divida **pela quantidade que chegou**. Com 60,0, 64,0 e 62,0 numa linha em que falta uma hora: 186,0 ÷ 3 = **62,0**. Se dividir por 4, dá 46,5: menor que a menor leitura. Uma média assim está mentindo.

## 10. O commit de entrega

A versão entregue é um commit com nome. Assim, daqui a seis meses, dá para saber exatamente o que foi entregue.

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
        modified:   SA3_MonitorDeTurno/Program.cs
        modified:   SA3_MonitorDeTurno/leituras_turno.csv
> git add .
> git commit -m "Versão entregue da SA3"
[main 7da76bc] Versão entregue da SA3
 2 files changed, 13 insertions(+), 13 deletions(-)
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   3246c34..7da76bc  main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

(O primeiro `git status` foi encurtado: o Git também mostra dicas entre parênteses.)

Três sinais de que a entrega terminou:

1. O `git push` respondeu `main -> main`.
2. O `git status` diz `up to date with 'origin/main'` **e** `nothing to commit`.
3. O site mostra o commit `Versão entregue da SA3` no alto da lista.

## 11. Erros comuns no dia da entrega

| O que acontece | Por quê | O que fazer |
|---|---|---|
| A tabela mostra o turno antigo | O arquivo novo foi copiado para outra pasta | Copie por cima do `leituras_turno.csv` **do projeto**, ao lado do `Program.cs`, e execute de novo |
| `Arquivo leituras_turno.csv não encontrado` | O arquivo ficou com outro nome, como `leituras_turno (1).csv`, ou o nome no código ainda é o do teste | Confira o nome do arquivo e o valor da variável `arquivo` |
| O site não mostra o último commit | Faltou o `git push` | `git status` diz `ahead of 'origin/main'`: envie |
| `nothing to commit`, mas você mudou o código | Faltou salvar, ou o Terminal está em outra pasta | **Ctrl + S**; confira a pasta no começo da linha do Terminal |
| O `relatorio_turno.txt` está com o turno antigo | A opção 4 não foi executada depois da troca | Execute a opção 4: ela grava por cima |
| A média de uma prensa é menor que a menor leitura | O zero da leitura que falta entrou na conta | Some e conte só o que é maior que 0 |

## 12. Onde isso aparece na indústria

- **Demonstração:** no fim de cada etapa, a equipe mostra o sistema funcionando para quem pediu. Poucos minutos, com dados de verdade.
- **Teste de aceite:** o cliente testa com os casos dele antes de receber. É o seu turno novo.
- **Revisão de código:** antes de entrar no projeto, outra pessoa lê o código. Ela olha nomes, valores soltos e funções compridas.
- **Versão entregue:** a máquina executa uma versão com nome. Se der problema, a equipe sabe qual código estava lá.

## 13. Resumo e palavras novas

- Entregar é funcionar com dados novos, ser usado por outra pessoa e saber explicar.
- A rubrica diz antes como o código vai ser olhado: nomes, números e métodos.
- O achado é uma frase: o quê, onde ou quando, e o que olhar.
- Cinco blocos, cinco minutos. Ler o roteiro é permitido.
- O que não foi enviado não foi entregue.

| Palavra | O que é |
|---|---|
| Rubrica | Tabela que descreve cada nível de um trabalho |
| Banca | O pequeno grupo que assiste e pergunta |
| Achado | A frase que liga a tabela a uma decisão |
| Demonstração | Mostrar o programa funcionando |
| Caso de teste | Uma entrada com o resultado certo já conhecido |
| Teste de aceite | O teste que o cliente faz antes de receber |
| Versão entregue | O commit que marca o que foi entregue |

## 14. Verifique o que aprendeu

1. Quais são as três perguntas de um programa pronto para entregar?
2. Um código tem bons nomes e métodos, mas um `90` solto no meio. Qual é o nível?
3. Todas as linhas de uma tabela têm um valor alto na mesma coluna. O assunto é a máquina ou a hora?
4. Uma linha tem 62,0, 0,0, 64,0 e 66,0, e o 0,0 quer dizer sem leitura. Qual é a média?
5. Quais são os cinco blocos da apresentação?
6. Alguém pergunta algo que você não sabe. O que você responde?
7. Pedir ajuda baixa o nível de autonomia?
8. O `git status` diz `ahead of 'origin/main' by 1 commit`. O programa foi entregue?
