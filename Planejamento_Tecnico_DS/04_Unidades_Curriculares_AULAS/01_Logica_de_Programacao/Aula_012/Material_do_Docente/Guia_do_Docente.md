# Guia do docente — tutorial para aplicar a Aula 12 (LOG-A012) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_012.md`;
> - lista V1 a V6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_012.md`;
> - guias das ferramentas: Visual Studio, seções 10, 16 e 17; Git, seção 20.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** As telas do Visual Studio são capturas reais de 23/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | A pergunta que ficou; o quadro | Três prensas e quatro horas formam uma tabela | Quadro do grupo | Dizer que faltam linhas, além da fileira |
| E2 | 30 | 8-17 | **Atividade 1** — O mapa do jogo; demonstração das cestas | Linha, coluna e valor; um laço dentro do outro | Papel; **Visual Studio** | Ler primeiro a linha, depois a coluna |
| E3 | 20 | 18-23 | **Atividade 2** — Batalha naval | A ordem linha e coluna, até ficar automática | **Folha do jogo** | Tiros escritos como `mapa[2, 3]` |
| E4 | 40 | 24-31 | **Atividade 3** — A tabela do campeonato | Mostrar a tabela, somar a linha e ler a exceção | **Visual Studio** | Totais 6, 4 e 7 |
| — | 15 | 32 | Intervalo | — | — | — |
| E5 | 25 | 33-36 | **Atividade 4** — O placar das fases | Somar a coluna, com os laços trocados | Papel; **Visual Studio** | 550, 950 e 600; total 2100 |
| E6 | 80 | 37-46 | **Atividade 5** — A tabela das prensas | Usar a matriz num projeto real | **Visual Studio**; **Terminal** | A opção 4, o 4º commit e o portfólio |
| E7 | 15 | 47-50 | Fechamento | Explicar o próprio programa | Quadro; semáforo | Explicar uma linha e uma coluna |

Soma: 15 + 30 + 20 + 40 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "primeiro a linha, depois a coluna".

---

## 2. Antes da aula

### Uma semana antes

- [ ] Contar o semáforo da Aula 11 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 11 quem não terminou a Parte D. Esses alunos recebem o `PontoDePartida_Aula11` na E1.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações"). A combinação é com o aluno e com a equipe pedagógica.

### Um dia antes

- [ ] Fazer a AT03 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Imprimir a folha da AT02: `../Atividades/Folha_BatalhaNaval_AT02.pdf`, A4 deitado, **uma por dupla**. Funciona em preto e branco.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por dupla: a AT02.
- [ ] Separar as folhas do portfólio da SA3: hoje o aluno preenche a **Etapa 2**.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/folha_batalha_naval.png" alt="A folha da batalha naval: meu mapa, meus tiros e o registro de 8 tiros" width="420">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Cestas` para `LOG\Demonstracao`, abrir no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar o `Exemplo_PassosDoGrupo` copiado para a mesma pasta.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_etapa2` e `PontoDePartida_Aula11` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03 e a AT05 | 1h30 | 30 min |
| Imprimir a folha do jogo e o caderno | 10 min | 5 min |
| Depois da aula: devolutiva da Etapa 2 no portfólio | cerca de 3 min por aluno | o mesmo |
| Depois da aula: semáforo e registro | cerca de 1 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A pergunta que ficou (15 min · slides 1 a 7)

1. **O semáforo (4 min · slides 1 a 4).** Mostre os momentos da aula. Retome a frase com mais vermelhos da Aula 11. Se for "sei percorrer um vetor", faça no quadro um `for` de três lugares, com a turma ditando.
2. **A pergunta que ficou (4 min · slide 5).** "E se forem três prensas, com quatro leituras cada uma?" Deixe a turma responder. Vão aparecer três ideias: três vetores; um vetor com 12 lugares; uma tabela. As três funcionam. Pergunte: "**e se forem dez prensas?**". A tabela ganha.
3. **O quadro (4 min · slide 6).** Cada grupo escreve de 3 a 5 cartões para fechar a Etapa 2, com verbo e "Pronto quando...". Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Terminar o resumo a partir do vetor | a opção 2 mostra 74,0 e 2 alertas |
    | Mostrar a tabela das prensas | a opção 4 mostra 12 temperaturas alinhadas |
    | Calcular a média de cada prensa | a P-07 tem 74,0 |
    | Contar os alertas de cada hora | o total é 5 pelos dois lados |
    | Entregar a Etapa 2 | há 4 commits e a folha está preenchida |

4. **A pasta (3 min · slide 7).** `LOG\Aula12`, com os arquivos do `.zip`. Quem não terminou a Parte D da Aula 11 copia o `Program.cs` do `PontoDePartida_Aula11` para o próprio projeto e grava um commit. Assim ninguém começa a AT05 atrasado.

### E2 — Linhas e colunas (30 min · slides 8 a 17)

#### E se fossem 10 jogadoras? (3 min · slide 8)

Mostre o programa das cestas com três vetores. Pergunte: "o que muda de um laço para o outro?". Só o nome do vetor. O computador não sabe passar da `ana` para a `bia`, porque o **nome** não é um número.

#### A tabela (5 min · slides 9 e 10)

Desenhe a tabela no quadro e deixe lá o dia todo:

<img src="../img/matriz_cestas.png" alt="A matriz cestas, com linhas 0 a 2 e colunas 0 a 3" width="400">

- Passe a mão **de lado** e diga "linha". Passe a mão **de cima para baixo** e diga "coluna". Peça que a turma faça o gesto junto.
- Ache o 8 com a turma: "linha 1, coluna 2". Escreva `cestas[1, 2]`.
- No slide 10, mostre `cestas[1, 2]` e `cestas[2, 1]`: os mesmos números, em outra ordem, dão outro lugar.

#### Atividade 1 — O mapa do jogo (AT01 · 12 min · slides 11 a 14)

| | |
|---|---|
| **O que vai ser ensinado** | Achar um valor pela linha e pela coluna; mudar um lugar; acompanhar um laço dentro do outro |
| **Ferramenta** | Papel |
| **O que esperar do aluno** | `mapa[0, 2]` é 8; `mapa[2, 0]` é 7; `mapa[3, 0]` não existe |

1. **Parte A (6 min · slide 12).** Individual. As duas primeiras perguntas mostram na hora quem trocou a ordem: 8 e 7 estão certas; 7 e 8, trocadas.
2. **Parte B (3 min · slide 13).** As três mudanças, na ordem. Na última, pergunte: "o quadrado `mapa[0, 3]` ficou vazio?". Não: o programa **copia** o valor.
3. **Parte C (3 min · slide 14).** Volte aos valores do começo. Os totais são 15, 20 e 22. Pergunte: "quantas vezes o programa soma?". São 12. "E quantas vezes ele mostra?" São 3.

**Erro que vai aparecer:** ler a coluna antes da linha, como na batalha naval e no Excel, em que a letra da coluna vem primeiro. Volte ao gesto.

#### Demonstração — As cestas de três jogadoras (10 min · slides 15 a 17)

1. **O programa com três vetores (1 min).** Execute o `Demonstracao_Cestas`. A tela mostra três linhas.
2. **A matriz (3 min · slide 15).** Apague os três vetores e escreva, falando: "números inteiros, numa tabela" (`int[,]`), "o nome" (`cestas`), "e uma linha de cada vez, entre chaves". Mostre a vírgula depois de cada linha, menos da última.

![O programa das cestas com a matriz, no editor do Visual Studio](../img/vs_cestas_com_matriz.png)

3. **O laço de dentro primeiro (2 min).** Apague os três laços. Escreva só o laço da **coluna**, com a linha fixa: `cestas[0, coluna]`. Execute: aparece só a linha da Ana.
4. **O laço de fora (3 min · slide 16).** Coloque o laço da linha **em volta**, troque o 0 por `linha` e escreva o `Console.WriteLine();` depois do laço de dentro. Execute: a tela é igual à do começo. Siga o fluxograma do slide 16 com o dedo.
5. **E com mais uma jogadora? (1 min · slide 17).** Acrescente a linha `{ 11, 2, 5, 3 }` e troque o 3 por 4 no laço de fora. Ninguém escreveu um laço novo.

> **Começar pelo laço de dentro ajuda.** O aluno vê primeiro uma linha funcionando e só depois repete. Quem escreve os dois laços de uma vez costuma se perder nas chaves.

### E3 — Jogo: batalha naval (20 min · slides 18 a 23)

#### Atividade 2 — Batalha naval (AT02 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Falar e escrever o lugar na ordem do programa: linha, depois coluna |
| **Ferramenta** | Uma folha do jogo por dupla e os slides. Sem computador |
| **O que esperar do aluno** | Tiros escritos como código; nenhum tiro fora do mapa |

1. **As regras (3 min · slides 18 a 20).** Duas duplas por grupo, frente a frente. Cada dupla esconde **6 navios** de um quadrado. O tiro é **escrito** antes de ser falado: "mapa, dois, três".
2. **Treino (3 min · slide 21).** O mapa do treino está no slide. Faça os quatro tiros com a turma: 1, 0, "não existe" e 1. O primeiro e o segundo usam os mesmos números, trocados.
3. **Jogo (12 min · slide 22).** Oito tiros para cada dupla, alternados. Passe pelos grupos e olhe só o **registro**: a ordem está certa? Avise quando faltarem 3 minutos.
4. **Fechamento (2 min · slide 23).** "Quantos navios há na linha 0 do seu mapa? O que muda: a linha ou a coluna?" Muda a coluna. É a preparação do total por linha.

**O que costuma acontecer:** a dupla fala "coluna 3, linha 2". Quem responde deve dizer: "escreva como código". A regra do jogo corrige sozinha.

**Se o grupo terminar antes:** contar os navios por linha e por coluna. As duas somas têm de dar 6.

**Adequação.** Quem não puder falar mostra o tiro escrito. Quem não puder escrever dita para o colega da dupla.

### E4 — A tabela do campeonato (40 min · slides 24 a 31)

#### Atividade 3 — A tabela do campeonato (AT03 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | Criar a matriz, mostrar em forma de tabela, somar cada linha e ler a exceção |
| **Ferramenta** | Visual Studio, com o projeto `AT03_TabelaDoCampeonato` |
| **O que esperar do aluno** | A tabela alinhada, com os totais 6, 4 e 7 |

1. **Um laço para cada turma (4 min · slide 25).** Execute. São 3 vetores e 3 laços. Com 10 turmas, 10 de cada.
2. **A matriz (10 min · slide 26).** Faça junto, na ordem do caderno. O vetor `nomes` guarda os nomes das linhas: a posição 1 do vetor e a linha 1 da tabela são da mesma turma. No fim, aparecem 12 linhas de texto. Pergunte: "quando o nome muda?". Só depois das quatro rodadas.
3. **Em forma de tabela (8 min · slide 27).** Três mudanças: o nome **antes** do laço de dentro; `Write` com `,5` **dentro**; `WriteLine();` **depois**. Execute depois de cada uma: a turma vê para que serve cada peça.
4. **O total (8 min · slide 28).** O total nasce, soma e aparece em três lugares diferentes do mesmo laço. Faça a pergunta antes de mostrar: "se o total nascer lá em cima, o que acontece com a 1B?". Dá 10, porque soma com os 6 da 1A.

<img src="Gabaritos/img/vs_campeonato_codigo.png" alt="A tabela do campeonato, no editor do Visual Studio" width="430">

5. **O erro de propósito (6 min · slides 29 e 30).** Todos trocam para `gols[rodada, time]` e executam pelo **botão verde**. O programa mostra 2, 1, 0 e para:

![A exceção no Visual Studio: a linha, a mensagem e a janela Locais, com time 0 e rodada 3](../../Ferramentas/img/vs_20_linha_trocada_com_coluna.png)

A tela acima é do `Exemplo_LinhaTrocada`; na AT03 a linha é outra, e a mensagem é a mesma. Leia com a turma, na ordem dos números da tela: **a linha onde parou (1), o nome da exceção (2) e os dois valores (3)**. No papel, `gols[rodada, time]` vira `gols[3, 0]`. A linha 3 não existe. Desfaça com **Ctrl + Z**.

6. **Mais uma turma (4 min · slide 31).** Entra a 1D. Mudam os nomes, a tabela e o `times`. Os laços, não.

**Erros que vão aparecer:** `gols[time][rodada]` (não compila, `CS0022`); falta a vírgula entre as linhas da tabela; `WriteLine` no laço de dentro; as chaves do laço de dentro fechadas no lugar errado. Para as chaves, clique ao lado de uma delas: o Visual Studio destaca o par.

> **Avise sobre a tabela quadrada.** Se fossem 3 turmas e 3 rodadas, a troca não pararia o programa: os números apareceriam no lugar errado, sem aviso. Por isso, sempre se confere um valor.

### Intervalo (15 min · slide 32)

### E5 — O placar das fases (25 min · slides 33 a 36)

#### Atividade 4 — O placar das fases (AT04 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Somar cada coluna: o laço da coluna passa para fora |
| **Ferramenta** | Papel; Visual Studio, com o projeto `AT04_PlacarDasFases` |
| **O que esperar do aluno** | Teste 1: 550, 950 e 600, com total 2100 |

1. **O que você quer um por um? (slide 34).** Volte às cestas, no quadro. "Um total por jogadora": a jogadora fica fora. "Um total por jogo": o jogo fica fora. Dentro dos colchetes, nada muda.

<img src="../img/matriz_coluna.png" alt="A coluna 2 pintada: a linha muda, a coluna fica parada" width="320">

2. **No papel (6 min, com o item anterior · slide 35).** A turma soma as linhas e as colunas e confere o canto: 2100 pelos dois lados.
3. **Executar (3 min · slide 36).** O programa pede 6 números. A matriz nasce com `new int[jogadores, fases]`, tudo com 0.
4. **O código (10 min · slide 36).** Cada um tenta escrever o laço de fora antes de você mostrar. A dúvida é sempre a mesma: "troco também os colchetes?". Não.

<img src="Gabaritos/img/vs_placar_codigo.png" alt="O início do placar, no editor do Visual Studio" width="470">

5. **Testes (4 min · slide 36).** O teste 2 tem um jogador com 0 em tudo: a soma por fase dá 100, 100 e 100.
6. **Para pensar (2 min).** O que mudou de um par de laços para o outro? Só a ordem.

### E6 — A tabela das prensas (80 min · slides 37 a 46)

#### A tela que a supervisão quer (3 min · slide 37)

Mostre a tela esperada. Pergunte: "**o problema é da prensa ou da hora?**". A linha responde sobre a prensa: a P-09 tem mais alertas. A coluna responde sobre a hora: nas horas 2 e 3, duas prensas passaram do limite. A mesma tabela responde às duas perguntas.

#### Exemplo — Os passos do grupo (7 min · slides 38 a 42)

1. Execute o `Exemplo_PassosDoGrupo`. Nada é digitado.
2. **A linha de cada pessoa** (slide 39): o nome, os quatro dias, a média e os dias na meta. A soma e o contador nascem dentro do laço de fora.
3. **A última linha** (slide 40): quantas pessoas bateram a meta em cada dia. Os laços trocaram de lugar, como na AT04.
4. **A correspondência** (slide 41): pessoa vira prensa; dia vira hora; meta de 8000 vira alerta a partir de 70. **Não escreva o código do Monitor.**
5. **O ponto e a vírgula** (slide 42): no código, `66.5`; no teclado, `66,5`. É o erro mais comum de hoje.

#### Atividade 5 — A tabela das prensas (AT05 · 70 min)

| | |
|---|---|
| **O que vai ser ensinado** | Usar a matriz num projeto real e entregar a Etapa 2 |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Os quatro testes certos, o quarto commit e a folha do portfólio preenchida |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 8 min | A — o ponto de partida (slide 44) | Todos precisam ver 74,0 e 2 alertas antes de continuar. Quem não vê recebe o `PontoDePartida_Aula11`. |
| 8 a 24 min | B — a tabela na tela (slide 44) | Passe olhando os **pontos** da tabela. No fim, 12 temperaturas alinhadas. |
| 24 a 40 min | C — média e alertas por prensa (slide 45) | Indique a AT07 a quem não terminou a Parte B. A média da P-07 tem de ser 74,0, igual à da opção 2. |
| 40 a 54 min | D — alertas por hora (slide 45) | Antes de escrever, o aluno conta a coluna da hora 1 no papel. Quem copiou a Parte C sem trocar os laços vê três números, e não quatro. |
| 54 a 62 min | E — testes e commit (slide 46) | O teste 4 troca os dados no código. Lembre de voltar os do primeiro turno antes do commit. |
| 62 a 70 min | Conferência e portfólio (slide 46) | V1 a V6 com cada aluno. A folha da Etapa 2 preenchida e recolhida. |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Pede um inicializador de comprimento 8" | "Quantos valores o computador contou nesta linha? O que separa um valor do outro?" |
| "Aparece um número embaixo do outro" | "Qual comando muda de linha? Ele está dentro de qual laço?" |
| "A tabela saiu numa linha só" | "Em que momento a tela precisa descer?" |
| "A média da P-07 deu 98,7" | "A P-07 passou de 91 em alguma hora? Por quanto você dividiu?" |
| "A P-09 tem 5 alertas" | "Quantas leituras a P-09 tem? O contador começou em quanto?" |
| "A linha de baixo mostrou só três números" | "Você quer um número por hora. Quem está no laço de fora?" |
| "Não sei qual nome vai em cada lugar do colchete" | "O que é a linha? O que é a coluna? Leia o seu comentário." |
| "O total deu 5 em cima e 4 embaixo" | "Com 70 exatos, é alerta? Você escreveu a mesma pergunta nos dois lugares?" |

A lista completa, com 22 situações de erro e 3 jeitos diferentes que também dão certo, está no Gabarito, seção 8. Todas foram testadas.

**Quem não vai terminar.** As partes A, B e C já formam uma entrega que funciona: grave o commit com o que está pronto e preencha a folha. A parte D vira o ajuste, feito no início da Aula 13.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**o que a mensagem diz? Onde você já procurou?**". O exemplo dos passos responde quase todas as dúvidas das partes B, C e D. Anote quem voltou a ele sozinho. Não há nível.

#### A resposta esperada do Git

```text
> git commit -m "Etapa 2: tabela das prensas com média e alertas"
[master 88cb85a] Etapa 2: tabela das prensas com média e alertas
 1 file changed, 63 insertions(+), 2 deletions(-)
> git log --oneline
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos e os números de linhas mudam em cada computador. Quem gravou ajustes separados tem mais de 4 commits.

**Quem terminar antes** faz a AT06, a batalha naval no computador (slide 46), em `LOG\Aula12`, fora da pasta da SA3.

### E7 — Fechamento (15 min · slides 47 a 50)

1. **Mostre a um colega (4 min · slide 47).** Cada um escolhe a opção 4 e explica **uma linha** e **uma coluna**: "esta linha é a P-07; esta coluna é a hora 3". O colega aponta um número e pergunta onde ele está no código. Troquem.
2. **O quadro (4 min · slide 48).** Cada grupo move os cartões da Etapa 2 para Feito. O que ficou em Fazendo é a primeira tarefa da Aula 13.
3. **Semáforo (4 min · slide 49).** Individual, no papel. Recolha. Confira se todas as folhas do portfólio foram entregues.
4. **Próxima aula (3 min · slide 50).** Pergunte: "os dados estão escritos no código. **E se o turno mudar?**". Hoje seria preciso abrir o programa e trocar os números. Na Aula 13, o Monitor lê o arquivo que o coletor grava.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A janela da exceção aparece, e o aluno não consegue digitar no programa | A depuração está parada no erro | **Parar Depuração** (**Shift + F5**), corrigir e executar de novo |
| O Visual Studio marca uma linha **certa** da tabela em vermelho | O erro está em outra linha, com valores a mais ou a menos | Contar os valores de cada linha. Procurar vírgula no lugar do ponto |
| A tabela aparece desalinhada só no computador de um aluno | A janela do console está estreita e quebra a linha | Alargar a janela do console e executar de novo |
| O Visual Studio sugere trocar as chaves por colchetes | É um jeito mais novo de escrever o vetor | Pode ignorar. Na matriz, use as chaves |
| O Visual Studio completa o código sozinho, em cinza | Sugestão automática ligada | Não aceite com **Tab**. Continue digitando |
| Ao executar de novo, erro dizendo que o arquivo está bloqueado | O programa anterior ainda está rodando | Encerrar o anterior e executar de novo |
| O aluno mudou o Monitor e nada mais funciona | Mudou muita coisa de uma vez | **Ctrl + Z** até a última versão que funcionava, e recomeçar com uma mudança por vez |
| `72,5` não é aceito no teclado, e `72.5` é | O Windows do laboratório está em outro idioma | Usar ponto nesse computador e anotar para a TI (PEN-05) |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Aula11` e criar o repositório (Guia do Git, seção 19) |

---

## 5. Registro depois da aula

- Conte os vermelhos de cada frase do semáforo: a Aula 13 começa pela frase com mais vermelhos.
- Preencha o registro (Critérios, seção 8): quais itens de V1 a V6 estão em "sim" e como ficou o CR02.
- Escreva a devolutiva da Etapa 2 em cada folha do portfólio: um ponto forte e **um** ajuste. As folhas voltam no início da Aula 13.
- Anote as observações da autonomia. Sem nível.
- Anote os tempos reais da AT03 e das partes B e D da AT05: são os que mais podem variar.

---

## 6. Referências

`../Referencias.md`.
