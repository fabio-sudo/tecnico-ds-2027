# Guia do docente — tutorial para aplicar a Aula 11 (LOG-A011) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_011.md`;
> - lista V1 a V6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_011.md`;
> - guias das ferramentas: Visual Studio, seções 10, 14 e 16; Git, seção 20.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** As telas do Visual Studio são capturas reais de 23/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | Devolutiva da Etapa 1; o quadro | O que falta: lembrar de cada leitura | Folha do portfólio; quadro do grupo | Escolher o ajuste que vai fazer |
| E2 | 30 | 8-17 | **Atividade 1** — Os baús do jogo; demonstração das camisas | Posição, valor e tamanho; percorrer com `for` | Papel; **Visual Studio** | A primeira posição é a 0; a última, a 5 |
| E3 | 20 | 18-25 | **Atividade 2** — O vetor humano | Posição não é valor | **Cartões**; placar | 5 dos 8 pontos |
| E4 | 40 | 26-32 | **Atividade 3** — Os gols jogo a jogo | Guardar, mostrar, consultar e ler a exceção | **Visual Studio** | A lista certa e o jogo 5 recusado |
| — | 15 | 33 | Intervalo | — | — | — |
| E5 | 25 | 34-37 | **Atividade 4** — O ranking da rodada | O maior valor e a posição dele | Papel; **Visual Studio** | 2500, na partida 3; 2 partidas boas |
| E6 | 80 | 38-46 | **Atividade 5** — As leituras do turno | Guardar as leituras e resumir a partir do vetor | **Visual Studio**; **Terminal** | A opção 3 funcionando e 3 commits |
| E7 | 15 | 47-50 | Fechamento | Explicar o próprio programa | Quadro; semáforo | Mostrar a lista a um colega |

Soma: 15 + 30 + 20 + 40 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Escrever a devolutiva da Etapa 1 na folha do portfólio de cada aluno: um ponto forte e **um** ajuste que caiba em 6 minutos.
- [ ] Contar o semáforo da Aula 10 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 10 quem não terminou a Etapa 1. Esses alunos recebem o `PontoDePartida_Etapa1` na E1.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações"). A combinação é com o aluno e com a equipe pedagógica.

### Um dia antes

- [ ] Fazer a AT03 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Imprimir e recortar os cartões da AT02: `../Atividades/Cartoes_AT02.pdf`, **uma folha por equipe**. Prender cada jogo com um clipe.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por equipe: a AT02.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartoes_at02.png" alt="A folha de cartões da AT02: posições, valores, o 25 da rodada 3 e o cartão da resposta" width="280">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Camisas` para `LOG\Demonstracao`, abrir no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar o `Exemplo_VoltasDaCorrida` copiado para a mesma pasta.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_aula11` e `PontoDePartida_Etapa1` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas.
- [ ] Desenhar o placar: uma coluna por equipe, rodadas 2 a 5.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Escrever as devolutivas da Etapa 1 | cerca de 3 min por aluno | o mesmo |
| Ler este tutorial e fazer a AT03 e a AT05 | 1h30 | 30 min |
| Imprimir e recortar os cartões | 15 min | 5 min |
| Depois da aula: semáforo e registro | cerca de 1 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Devolutiva e a pergunta que ficou (15 min · slides 1 a 7)

1. **A devolutiva (5 min · slides 1 a 4).** Mostre os momentos da aula e entregue as folhas. Leitura em silêncio: cada um marca o ajuste que vai fazer na Parte A da AT05. A devolutiva é individual: não leia em voz alta.
2. **A pergunta que ficou (3 min · slide 5).** Retome a frase do semáforo com mais vermelhos. Depois, mostre o resumo da Etapa 1 e pergunte: "**quais foram as leituras, uma por uma?**". O programa não sabe: ele guardou só a quantidade, a soma, a maior e a menor.
3. **O quadro (4 min · slide 6).** Cada grupo escreve de 3 a 5 cartões para a Etapa 2, com verbo e "Pronto quando...". Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Fazer o ajuste da Etapa 1 | o docente deu o visto |
    | Guardar as leituras no vetor | com 4 leituras, a média continua certa |
    | Mostrar as leituras uma por uma | a opção 3 lista de 1 a 4 |
    | Contar os alertas | com 69 e 70, aparece 1 alerta |
    | Gravar o commit | o `git status` mostra `working tree clean` |

4. **A pasta (3 min · slide 7).** `LOG\Aula11`, com os arquivos do `.zip`. Quem não tem a Etapa 1 funcionando copia o `Program.cs` do `PontoDePartida_Etapa1` para o próprio projeto e grava um commit. Assim ninguém começa a AT05 atrasado.

### E2 — A fileira de armários (30 min · slides 8 a 17)

#### E se fossem 24? (3 min · slide 8)

Mostre o programa das cinco camisas: uma variável para cada armário. Pergunte: "quantas linhas para 24 armários?". São 48. E um `for` não ajuda, porque o número está **no nome** da variável.

#### Os armários numerados (5 min · slides 9 e 10)

Desenhe a fileira no quadro e deixe lá o dia todo:

![O vetor camisas: posições 0 a 4, com 10, 7, 9, 23 e 5](../img/vetor_camisas.png)

Três palavras, sempre com o dedo no desenho: **posição** (o número da porta), **valor** (o que está dentro) e **tamanho** (quantos armários há).

Depois, o slide 10: `camisas[2] + 1` e `camisas[2 + 1]`. O primeiro abre o armário 2 e soma 1 ao que há dentro. O segundo abre outro armário. **Dentro dos colchetes é posição; fora, é valor.**

#### Atividade 1 — Os baús do jogo (AT01 · 12 min · slides 11 a 14)

| | |
|---|---|
| **O que vai ser ensinado** | Separar posição de valor; mudar um lugar; acompanhar o laço que percorre o vetor |
| **Ferramenta** | Papel |
| **O que esperar do aluno** | `moedas[0]` é 15; a última posição é a 5; `moedas[6]` não existe |

1. **Parte A (6 min · slide 12).** Individual. Corrija as duas últimas linhas com o dedo no desenho: `moedas[2] + 1` dá 31, e `moedas[2 + 1]` dá 8.
2. **Parte B (3 min · slide 13).** As três mudanças, na ordem. Na última, pergunte: "o baú 5 ficou vazio?". Não: o programa **copia** o valor.
3. **Parte C (3 min · slide 14).** Volte aos valores do começo. A primeira linha está pronta. O laço para com `i` valendo 6.

**Erro que vai aparecer:** contar a partir do 1. Peça que o aluno leia o número escrito em cima do baú.

#### Demonstração — As camisas do vestiário (10 min · slides 15 a 17)

1. **O programa com cinco variáveis (1 min).** Execute o `Demonstracao_Camisas`.
2. **O vetor (3 min · slide 15).** Apague as cinco variáveis e escreva, falando: "números inteiros, vários" (`int[]`), "o nome" (`camisas`), "e os valores, em ordem, entre chaves".

![O programa das camisas com o vetor, no editor do Visual Studio](../img/vs_camisas_com_vetor.png)

3. **O `for` (3 min · slides 15 e 16).** Apague as cinco mensagens e escreva o laço. As três peças da Aula 10: começa em **0**, pergunta `i < camisas.Length`, soma 1. Execute: a tela é igual. Siga o fluxograma do slide 16.
4. **E com mais camisas? (1 min).** Acrescente `, 11, 8` dentro das chaves e execute. Aparecem 7 armários, sem mexer no `for`.
5. **Vetor que nasce vazio (2 min · slide 17).** Quando os valores vêm do teclado, o vetor nasce só com o tamanho: `new int[4]`. Todos os lugares começam com 0.

> **O `<=` fica para a AT03.** Se alguém perguntar, responda: "vamos fazer isso de propósito daqui a pouco".

### E3 — Jogo: o vetor humano (20 min · slides 18 a 25)

#### Atividade 2 — O vetor humano (AT02 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Achar a posição que o programa chama; separar posição de valor |
| **Ferramenta** | Uma folha de cartões por equipe, slides e placar. Sem computador |
| **O que esperar do aluno** | A pessoa certa levanta o cartão; pelo menos 5 dos 8 pontos |

1. **As regras (3 min · slides 18 e 19).** Cada pessoa pega um cartão azul e fica lado a lado, com a posição 0 à esquerda **de quem olha**. Os valores: 30, 10, 40 e 20. Em toda rodada, os valores voltam para esses.
2. **Rodada 1, treino (3 min · slide 20).** Faça junto. Quem levanta é a posição 0, e a tela mostra 30. Só passe para a rodada 2 quando todas as equipes acertarem.
3. **Rodadas 2 a 5 (3 min cada · slides 21 a 24).** Um minuto e meio para a equipe combinar; ao sinal, quem foi chamado levanta o cartão, e a resposta aparece **junto**; uma equipe explica. Vale 1 ponto pelas posições e 1 pela tela. Troquem de posição.
4. **As respostas** (posições e tela): rodada 1, posição 0 e 30; rodada 2, posição 3 e 20; rodada 3, posições 1 e 2 e 65; rodada 4, posição 1 e 12; rodada 5, posições 1, 2 e 3 e 70. As explicações estão no Gabarito, seção 2.
5. **Feche (2 min · slide 25).** "O que cada rodada mostrou?" A última posição é o tamanho menos 1; guardar apaga o que havia; dentro do colchete é posição; o `for` escolhe quem entra. O desempate, só se precisar: `pontos[4]` não existe.

**O que costuma acontecer:** na rodada 4, a posição 3 levanta o cartão. Pergunte: "o + 2 está dentro ou fora do colchete?".

**Adequação.** Quem não puder ficar em pé ou levantar o cartão joga com os cartões sobre a mesa, apontando ou falando a posição. Se uma equipe precisar da mesa, todas jogam na mesa. Dê o sinal com a voz e com a mão.

### E4 — Os gols jogo a jogo (40 min · slides 26 a 32)

#### Atividade 3 — Os gols jogo a jogo (AT03 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | Criar o vetor, guardar o que é digitado, mostrar, consultar e ler a exceção |
| **Ferramenta** | Visual Studio, com o projeto `AT03_GolsJogoAJogo` |
| **O que esperar do aluno** | A lista 2, 0, 3 e 1, sem digitar de novo; os jogos 5 e 0 recusados |

1. **O programa que esquece (4 min · slide 27).** Execute com 2, 0, 3 e 1. O total é 6. "Quantos gols no jogo 3?" O programa não sabe: a variável `gols` recebe um valor novo a cada volta.
2. **O vetor (12 min · slide 28).** Faça junto, uma linha por vez, na ordem do caderno: criar com 4 lugares; mudar o `for` para começar em 0 e ir até `gols.Length`; guardar em `gols[i]`; `{i + 1}` na mensagem; `gols[i]` na soma. Execute: o total continua 6.
3. **Um por um (8 min · slide 29).** Outro `for`, depois do total. Pergunte: "o programa perguntou de novo?". Não: agora ele **lembra**.

![Os gols jogo a jogo, no editor do Visual Studio](Gabaritos/img/vs_gols_codigo.png)

4. **Consultar (6 min · slide 30).** A pessoa pede o jogo 3, e o programa olha na posição 2. Teste também o jogo 1.
5. **O erro de propósito (10 min · slides 31 e 32).** Todos executam pelo **botão verde** e pedem o jogo **5**. O Visual Studio para e mostra a mensagem:

![A exceção no Visual Studio: a linha, a mensagem e a janela Locais](../../Ferramentas/img/vs_19_posicao_que_nao_existe.png)

A tela acima é do `Exemplo_PosicaoQueNaoExiste`; na AT03 a linha é outra, e a mensagem é a mesma. Leia com a turma, nesta ordem: **o nome da exceção, a linha, o valor da posição**. Depois, cada um escreve a recusa com `while`, como na Aula 10, e testa com 5, 0 e 3.

**Erros que vão aparecer:** `gols = ...` sem o `[i]` (não compila, `CS0029`); o `int` que sobrou na linha da leitura; o `for` que começa em 1 (pergunta a partir do jogo 2, e na lista o jogo 1 aparece com 0); `gols.Length()` com parênteses (`CS1955`).

> **Parou com a janela da exceção?** Antes de mudar o código, clique em **Parar Depuração** (**Shift + F5**).

### Intervalo (15 min · slide 33)

### E5 — O ranking da rodada (25 min · slides 34 a 37)

#### Atividade 4 — O ranking da rodada (AT04 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Guardar o maior valor **e** a posição dele; contar o que passa de um limite |
| **Ferramenta** | Papel; Visual Studio, com o projeto `AT04_RankingDaRodada` |
| **O que esperar do aluno** | Teste 1: 2500, na partida 3, e 2 partidas boas |

1. **No papel (7 min · slides 34 a 36).** Comece pelo salto em distância, que a turma já conhece: agora, além da melhor marca, o programa guarda a tentativa. No ranking, a novidade é a coluna `melhorPartida`: quando o recorde muda, ela também muda. Pergunte na linha do 2500: "`i` vale 2. Que número a pessoa quer ver?". É o 3.
2. **Executar (3 min · slide 37).** Nada é digitado: os pontos já estão no vetor.
3. **O código (9 min · slide 37).** São dois `if` separados: uma partida pode ser boa sem ser recorde, como a de 2100 pontos.

![O ranking pronto, no editor do Visual Studio](Gabaritos/img/vs_ranking_codigo.png)

4. **Testes (4 min · slide 37).** Basta trocar os valores entre as chaves. O teste 3 tem 6 partidas, um 1999 (não é boa) e dois 2000 (fica a primeira, a partida 2).
5. **Para pensar (2 min).** O `for` não mudou, porque usa `pontos.Length`. É por isso que o Monitor vai funcionar com 1 ou com 8 leituras.

### E6 — As leituras do turno (80 min · slides 38 a 46)

#### O que o Monitor faz hoje (3 min · slide 38)

Mostre as duas telas esperadas. Pergunte: "**dois turnos com a mesma média podem ser diferentes?**". Podem. Um turno com quatro leituras de 74 °C tem a mesma média deste, mas aqui uma leitura chegou a 91 °C. A lista mostra o que a média esconde.

#### Exemplo — As voltas da corrida (7 min · slides 39 a 42)

1. Execute o `Exemplo_VoltasDaCorrida` com 3 voltas: 95,2; 88,7; 91,4.
2. **O tamanho vem do teclado** (slide 39): primeiro a pergunta, depois `new double[voltas]`.
3. **Guardar e depois percorrer** (slides 40 e 41): o primeiro `for` guarda; o segundo mostra, marca META e acha a melhor volta.
4. Mostre a correspondência do slide 42: `voltas` vira `quantidade`; `tempos` vira `temperaturas`; META, até 90 s, vira ALERTA, a partir de 70 °C; a melhor volta vira a leitura da máxima. **Não escreva o código do Monitor.**

#### Atividade 5 — As leituras do turno (AT05 · 70 min)

| | |
|---|---|
| **O que vai ser ensinado** | Usar o vetor num projeto real: guardar numa opção do menu e usar em outras |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Os quatro testes certos e o terceiro commit |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 6 min | A — o ponto de partida (slide 44) | Passe com as folhas do portfólio: veja o ajuste, escreva a data e dê o visto. Quem mudou o código grava o commit do ajuste. |
| 6 a 26 min | B — guardar (slide 44) | É a parte mais difícil. Peça que abram a corrida ao lado. No fim, a opção 2 tem de continuar mostrando 74,0. |
| 26 a 40 min | C — a lista (slide 45) | Indique a AT07 a quem não terminou a Parte B. É a hora em que o vetor aparece na tela. |
| 40 a 57 min | D — o resumo a partir do vetor (slide 45) | Mudança em código que funciona: **testar antes, mudar, testar de novo**. Só depois vêm os alertas e a leitura da máxima. |
| 57 a 65 min | E — testes e commit (slide 46) | Os quatro testes na mesma execução. Só depois, o commit. |
| 65 a 70 min | Conferência (slide 46) | V1 a V6 com cada aluno. |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Ele não pergunta nenhuma temperatura" | "Quantos lugares tem o vetor neste momento? Em que linha ele ganha o tamanho certo?" |
| "Na segunda vez, ele não pergunta quantas são" | "Quanto vale `quantidade` quando chega na pergunta do `while`?" |
| "Diz que `temperaturas` não pode ser declarado neste escopo" | "O vetor já tem nome. Você quer criar outro ou trocar por um maior?" |
| "Só a última leitura ficou, o resto é zero" | "Quantas vezes a fileira é criada?" |
| "O 70 não aparece como alerta" | "Com 70 exatos, a P-07 já entrou na faixa?" |
| "A lista mostra a leitura 0" | "Quem vai ler este número: uma pessoa ou o programa?" |
| "Escolhi a opção 2 duas vezes, e a média dobrou" | "Onde a soma nasce? Quem volta a soma para 0?" |
| "Digitei -3 leituras e o programa parou" | "Existe fileira com -3 lugares? Quem recusa?" |

A lista completa, com 24 situações de erro e 3 jeitos diferentes que também dão certo, está no Gabarito, seção 8. Todas foram testadas.

**Quem não vai terminar.** As partes A, B e C já formam uma entrega que funciona: grave o commit com o que está pronto. A parte D fica para o início da Aula 12, antes da matriz.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**o que a mensagem diz? Onde você já procurou?**". Hoje a corrida responde quase todas as dúvidas da Parte B, e a AT04, as da Parte D. Anote quem voltou a elas sozinho. Não há nível.

#### A resposta esperada do Git

```text
> git commit -m "Leituras do turno em vetor, com lista e alertas"
[master a5abae7] Leituras do turno em vetor, com lista e alertas
 1 file changed, 67 insertions(+), 24 deletions(-)
> git log --oneline
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos e os números de linhas mudam em cada computador. Quem gravou o ajuste da Etapa 1 separado tem 4 commits.

**Quem terminar antes** faz a AT06, o artilheiro do time (slide 46), em `LOG\Aula11`, fora da pasta da SA3.

### E7 — Fechamento (15 min · slides 47 a 50)

1. **Mostre a um colega (4 min · slide 47).** Um registra três leituras no programa do outro; o dono escolhe a opção 3 e explica: "este é o valor da posição...". Troquem.
2. **O quadro (4 min · slide 48).** Cada grupo move os cartões. O que ficou em Fazendo é a primeira tarefa da Aula 12.
3. **Semáforo (4 min · slide 49).** Individual, no papel. Recolha. Recolha também as folhas do portfólio.
4. **Próxima aula (3 min · slide 50).** Pergunte: "e se forem três prensas, com quatro leituras cada uma?". Dá para usar três vetores, mas e se forem dez? Na Aula 12, a **matriz**: uma tabela de máquinas e horas.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A janela da exceção aparece, e o aluno não consegue digitar no programa | A depuração está parada no erro | **Parar Depuração** (**Shift + F5**), corrigir e executar de novo |
| A exceção aparece no console, em inglês, e não na janela do Visual Studio | O programa foi executado com **Ctrl + F5** | É a mesma mensagem. O número da linha está no fim: `Program.cs:line ...` |
| A janela **Locais** não aparece | Ela foi fechada | Com o programa parado: menu **Depurar**, **Janelas**, **Locais** (Guia do Visual Studio, seção 14) |
| O Visual Studio sugere trocar as chaves por colchetes | É um jeito mais novo de escrever o vetor | Pode ignorar. Não é erro |
| O Visual Studio completa o código sozinho, em cinza | Sugestão automática ligada | Não aceite com **Tab**. Continue digitando |
| Ao executar de novo, erro dizendo que o arquivo está bloqueado | O programa anterior ainda está rodando | Encerrar o anterior e executar de novo |
| O aluno mudou a Etapa 1 e nada mais funciona | Mudou muita coisa de uma vez | **Ctrl + Z** até a última versão que funcionava, e recomeçar com uma mudança por vez |
| `72,5` não é aceito, e `72.5` é | O Windows do laboratório está em outro idioma | Usar ponto nesse computador e anotar para a TI (PEN-05) |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Etapa1` e criar o repositório (Guia do Git, seção 19) |

---

## 5. Registro depois da aula

- Conte os vermelhos de cada frase do semáforo: a Aula 12 começa pela frase com mais vermelhos.
- Preencha o registro (Critérios, seção 8): quais itens de V1 a V6 estão em "sim" e o que cada um precisa terminar antes da matriz.
- Confira se todas as folhas do portfólio têm o visto do ajuste. Não há devolutiva nova hoje.
- Anote as observações da autonomia. Sem nível.
- Anote os tempos reais da AT03 e das partes B e D da AT05: são os que mais podem variar.

---

## 6. Referências

`../Referencias.md`.
