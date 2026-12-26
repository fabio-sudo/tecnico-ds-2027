# Guia do docente — tutorial para aplicar a Aula 10 (BE-A010) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_010.md`;
> - lista V1 a V8, ficha da dupla e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_010.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10 e 23; Git, seções 20 a 23, 27 e 38;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (52 slides).
>
> **Sobre as telas.** As imagens do Visual Studio são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 22 | 1-7 | **Atividade 1** — Três perguntas, três foreach | O esqueleto que se repete | Papel; **Visual Studio** | Circular só o que muda de um bloco para o outro |
| E2 | 22 | 8-14 | **Atividade 2** — As cartas do campeonato; demonstração | Os gestos: separar, pôr em fila, contar, somar, fazer montes | **Cartas de papel**; Visual Studio | Fazer a mesma pergunta para cada carta |
| E3 | 41 | 15-22 | **Atividade 3** — As perguntas do campeonato | `Where`, `Count`, `Sum`, `OrderByDescending` e `ToList` | **Visual Studio** | A lista de faltas sem ajuda |
| — | 15 | 23 | Intervalo | — | — | — |
| E4 | 32 | 24-31 | **Atividade 4** — Montes, mural e súmula | `GroupBy`, `Select`, tipo anônimo e classe aninhada | **Visual Studio** | O mural só com o que foi pedido |
| E5 | 85 | 32-47 | **Atividade 5** — Os cartões do supervisor, em dupla | Escolher o gesto para uma pergunta de verdade | **Cartões de papel**; **Visual Studio**; **Terminal**; **GitHub** | Cinco respostas na tela e uma pergunta trocada com outra dupla |
| E6 | 23 | 48-52 | Qual é a consulta? e o fechamento | Resumo; semáforo da aula e da dupla | Projetor; papel | Dizer o gesto antes do comando |

Soma: 22 + 22 + 41 + 32 + 85 + 23 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Duas frases para repetir o dia todo:** "que pergunta eu faço para **cada um**?" e "perguntar não muda a lista".

**O caminho da aula.** Cada gesto aparece na mesa, no treino e só depois na oficina:

| O gesto | Na mesa (AT02) | No treino | Na oficina (AT05) |
|---|---|---|---|
| Separar | mais de 3 gols | `Where` (AT03) | o que não foi concluído |
| Pôr em fila | do artilheiro para o último | `OrderByDescending` (AT03) | da mais demorada para a mais rápida |
| Contar e somar | quem não fez gol; total de gols | `Count` e `Sum` (AT03) | minutos que faltam; ordens sem técnico |
| Fazer montes | um por time | `GroupBy` (AT04) | um por técnico |
| Copiar só o que interessa | — | `Select` com `new { }` (AT04) | o mural da oficina |

**O que não entra hoje:** gravar as ordens em arquivo, que é da Aula 11. Se perguntarem por desempate, por `internal`, pela classe anônima do Java ou por uma letra só na seta, o Gabarito, seção 8, tem a resposta curta e testada.

---

## 2. Antes da aula

### Um dia antes

A Aula 10 é no dia seguinte ao da Aula 9 no cronograma. Se der, imprima e teste **antes das duas**.

- [ ] Contar os vermelhos das frases 1 a 3 do semáforo da Aula 9 e escolher a pergunta da abertura (Critérios, seção 2).
- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Imprimir `../Atividades/Cartas_AT02.pdf`, 1 página A4 por grupo de quatro. São 12 cartas. Corte e embaralhe. Em papel mais grosso, elas duram mais.
- [ ] Imprimir `../Atividades/Cartoes_AT05.pdf`, 1 página A4 por dupla: cinco perguntas do supervisor e um cartão em branco. Corte.
- [ ] Imprimir, por aluno: a AT01, a AT02, a AT03, a AT04 e o fechamento. Por dupla: a AT05. Separe algumas cópias da AT06 e da AT07.
- [ ] Ver quem já enviou a BE-NP1b e quem ainda precisa de computador. A entrega é na Aula 11.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Material_Teorico.pdf` **depois da AT02** e o `Apresentacao.pdf` **depois da aula**.

<img src="../Atividades/img/cartas_at02.png" alt="As 12 cartas da AT02: quatro jogadores do time Azul, quatro do Verde e quatro do Laranja, com gols e faltas" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT01_TresPerguntas`, `AT03_PerguntasDoCampeonato`, `Exemplo_QuemPassouDoLimite` e `Exemplo_SumulaDoJogo` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Deixar `PontoDePartida_Aula9/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para a dupla que está sem projeto.
- [ ] Deixar `Gabaritos/Codigo/Turno_X`, `Turno_Y` e `Cartao_Extra` numa pasta sua, **fechados**.
- [ ] Escrever no quadro os seis gestos, um embaixo do outro, com um número: 1 separar, 2 pôr em fila, 3 contar, 4 somar, 5 fazer montes, 6 copiar só o que interessa. **Eles ficam lá até o fim.**

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 30 min |
| Imprimir e cortar as cartas e os cartões; imprimir o caderno | 25 min | 5 min |
| Depois da aula: semáforo, ficha da dupla e registro | cerca de 3 min por dupla | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Três perguntas, três foreach (22 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Na Aula 9, o relatório mostrou tudo. Hoje, o supervisor quer só o que interessa a ele.
2. **A frase com mais vermelhos e a BE-NP1b (4 min · slide 3).** Uma pergunta, uma resposta curta. Depois: "quem travou na atividade para casa? Em quê?". Dúvida de um minuto responde agora; a maior, no intervalo.

#### Atividade 1 — Três perguntas, três foreach (AT01 · 14 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: ler três `foreach` e dizer, em português, o que cada um pergunta |
| **Ferramenta** | Papel por 7 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | A tabela preenchida antes de executar; o esqueleto repetido circulado |

1. **Papel (7 min · slide 5).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (3 min · slide 6).** Cada um abre `AT01_TresPerguntas` e executa.
3. **Conversa (4 min).** Conte as mãos e use a tabela da seção 3 dos Critérios.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| A | Bia e Rafa | Só a Bia |
| B | 1 | "0", porque o Caio tem zero gols |
| C | 13 | "4", contando os jogadores |
| 4 | Cinco `foreach` | "Um, com cinco `if`" |

**"Um, com cinco `if`" também funciona,** e vale o elogio. Pergunte: "e quem for ler, acha a pergunta 4 onde?".

**A ponte (2 min · slide 7).** Mostre os três blocos lado a lado. "O que está em amarelo é a pergunta. E se eu pudesse escrever **só o amarelo**?"

<img src="../img/tres_foreach.png" alt="Os três blocos com o mesmo esqueleto e, em amarelo, só o que muda" width="520">

### E2 — As cartas do campeonato (22 min · slides 8 a 14)

#### Atividade 2 — As cartas do campeonato (AT02 · 14 min · slides 8 a 11)

| | |
|---|---|
| **O que vai ser ensinado** | Os gestos da consulta, antes dos nomes em inglês |
| **Ferramenta** | 12 cartas por grupo. Sem computador |
| **O que esperar do aluno** | Mexer nas cartas, e não só responder de cabeça |

1. **Regras e cartas (2 min · slides 8 e 9).** Grupos de quatro. As 12 cartas ficam espalhadas, com o nome para cima. Um ponto para quem acerta; mais um para o primeiro grupo certo.
2. **Cinco rodadas (10 min · slide 10).** Dois minutos por rodada. Leia a ordem uma vez. Confira a mesa do primeiro grupo que levantar a mão e diga a resposta para todos.

| Rodada | Resposta | O que costuma acontecer |
|---|---|---|
| 1. Separem mais de 3 gols | Bia, Rafa, Iara e Nina | Entram Lia e Gil, com 3. "Mais de 3 inclui o 3?" |
| 2. Em fila | Bia 7, Nina 6, Iara 5, Rafa 4 | Alguém usa as 12 cartas. "Quais ficaram da rodada 1?" |
| 3. Contem sem gol | 2 (Caio e Zeca) | Conferem de cabeça. Peça as duas cartas na mão |
| 4. Somem os gols | 34 | Contas diferentes. Dividam: cada um soma três cartas |
| 5. Um monte por time | Azul 13, Verde 9, Laranja 12 | O grupo já se divide sozinho. Aponte: "foi a **cor** que mandou" |

3. **Placar e fechamento (2 min · slide 11).** As três perguntas. A do meio vale a aula: "que pergunta vocês fizeram para **cada** carta?". **Os pontos são só do jogo:** não vão para o registro.

**Se um grupo ficar parado,** entregue três cartas para cada pessoa: cada um pergunta para as suas.

**Os gestos têm nome (3 min · slides 12 e 13).** Mostre a tabela: separar é `Where`; pôr em fila é `OrderBy`; contar é `Count`; somar é `Sum`; fazer montes é `GroupBy`. Ninguém precisa decorar: a tabela fica no Material Teórico, seção 17. Depois, a seta. **Leia em voz alta com a turma**, apontando: "para cada jogador, eu pergunto: fez mais de 3 gols?".

<img src="../img/ler_a_seta.png" alt="Antes da seta: para cada jogador. Depois da seta: eu pergunto, fez mais de 3 gols?" width="430">

**Demonstração — Quem passou do limite? (5 min · slide 14).** É a pergunta que ficou da Aula 9: quem está acima do limite, da pior para a melhor? Abra o `Exemplo_QuemPassouDoLimite`. Mostre o trecho 1, com `foreach`, e o trecho 2, com `Where`. Execute: a resposta é a mesma, 3. Depois, o trecho 3, com a fila. "Quantas linhas tem o jeito 1? E o jeito 2?"

```text
Com foreach: 3 acima do limite
Com LINQ: 3 acima do limite
- PRENSA-08: 20 °C acima
- PRENSA-02: 6 °C acima
- PRENSA-11: 3 °C acima
De antes de 2016: 2
```

### E3 — As perguntas do campeonato (41 min · slides 15 a 22)

#### Atividade 3 — As perguntas do campeonato (AT03 · 38 min · slides 15 a 21)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever a consulta com a seta; fechar a lista com `ToList()`; pôr um gesto em cada linha |
| **Ferramenta** | Visual Studio, com o projeto `AT03_PerguntasDoCampeonato`; as cartas continuam na mesa |
| **O que esperar do aluno** | Ler a seta em voz alta; escrever a lista de faltas sem ajuda |

1. **Separar, passos 1 e 2 (12 min · slides 16 e 17).** Digite junto. Antes de executar, a turma lê a linha em voz alta. Saem os mesmos quatro da rodada 1. No passo 2, pergunte antes: "quantos ainda estão na lista `campeonato`?". Alguém vai dizer 8 ou 4. São **12**: nenhuma carta saiu da mesa.

<img src="../img/pergunta_a_cada_um.png" alt="Seis cartas, a mesma pergunta para cada uma, e as três que responderam sim copiadas para a lista nova" width="500">

2. **Quebrar de propósito, passo 3 (6 min · slide 18).** Primeiro, sem o `ToList()`. A mensagem é comprida: mostre que só duas palavras importam, `IEnumerable` e `List`. "Você tem a pergunta. Pediu a lista?" Depois, sem o `> 3`: um número não é sim nem não.

<img src="../img/vs_sem_tolist.png" alt="O Visual Studio com a linha sem ToList sublinhada e o erro CS0266 na Lista de Erros" width="540">

3. **Contar e somar, passo 4 (8 min · slide 19).** Os dois respondem com um número: sem `ToList()`. A diferença está depois da seta. No `Count`, uma pergunta de sim ou não. No `Sum`, **o que** somar. A dos jogadores do Verde é deles: **não ajude nos primeiros 2 minutos**.
4. **Pôr em fila, passos 5 e 6 (8 min · slides 20 e 21).** Cada gesto numa linha, e o ponto e vírgula só no fim. É aqui que mais gente erra. Leia de cima para baixo: "do campeonato, separe…, ponha em fila…, me dê a lista". A lista de faltas é deles: conte quantos conseguem sozinhos.
5. **A sua pergunta, passo 7 (4 min · slide 21).** Uma pergunta inventada, uma consulta. O colega confere na mesa, com as cartas. Quem travar escolhe no quadro um dos seis gestos.

**Conversa (3 min · slide 22).** "O `foreach` morreu?" Não. Ele **faz** algo com cada um: mostra, registra, avisa. Quem só conta, soma ou separa vira pergunta.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS0266 | Faltou o `ToList()` | "A resposta é uma lista ou um número?" |
| CS0103, `Gols` não existe | Faltou o `jogador =>` | "Gols de quem?" |
| CS0029, `int` em `bool` | Faltou a comparação | "Isso é uma pergunta de sim ou não?" |
| CS1022 | Ponto e vírgula no meio | "A consulta já acabou nessa linha?" |
| CS0272, `set` inacessível | Um `=` só | "Você está perguntando ou mandando?" |
| CS0428, grupo de métodos | `.ToList` sem parênteses | "Como a gente chama um método?" |

### Intervalo (15 min · slide 23)

### E4 — Montes, mural e súmula (32 min · slides 24 a 31)

#### Atividade 4 — Montes, mural e súmula (AT04 · 28 min · slides 24 a 30)

| | |
|---|---|
| **O que vai ser ensinado** | Agrupar; copiar só o que interessa sem criar classe; ver uma classe dentro de outra |
| **Ferramenta** | Visual Studio, no projeto da AT03; depois, o `Exemplo_SumulaDoJogo` |
| **O que esperar do aluno** | Contar, no monte, quem fez gol; trocar os gols pelo saldo no mural |

1. **Parte A, os montes (10 min · slides 25 e 26).** Volte à rodada 5: "o que cada monte tinha em comum?". O time. Isso é o **`Key`**. O `foreach` agora passa de **monte em monte**. Dentro do monte, valem as mesmas perguntas.

<img src="../img/montes.png" alt="Os três montes, com o Key em cima, as cartas, a soma dos gols e a contagem" width="500">

**O `var` aparece aqui.** Peça para pararem o mouse em cima dele. O nome do tipo é comprido, e ninguém quer escrever aquilo. **Uma regra só:** `var` quando o nome é comprido demais ou não existe. No resto, o tipo escrito.

2. **Parte B, só o que interessa (12 min · slides 27 a 29).** O mural vai para a porta da quadra: nome e gols. Conte uma história curta: "alguém ia criar a classe `LinhaDoMural`, num arquivo novo, para usar uma vez". Mostre o `new { }`: **não tem nome depois do `new`**. Por isso, tipo **anônimo**. Depois, peçam `linha.Time` e leiam a mensagem: o que não foi copiado não existe. No item 5, uma conta precisa de nome.

<img src="../img/so_o_que_interessa.png" alt="Da carta inteira do Jogador para uma ficha sem nome de classe, só com Nome e Gols" width="500">

3. **Parte C, a classe de dentro (6 min · slide 30).** Só leitura. A `Gol` mora dentro da `Partida`, com `private`. Peça para tentarem criar um gol de fora: não compila, e é o que a gente quer.

**Três lugares para uma classe (4 min · slide 31).** Uma pergunta decide: **quem precisa usar?** O programa inteiro, só uma classe ou só esta consulta. A turma preenche a tabela do item 8 com você.

<img src="../img/tres_lugares.png" alt="Com nome: o programa inteiro usa. De dentro: só a classe de fora. Sem nome: só esta consulta" width="520">

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS1061, `IGrouping` | `monte.Time` | "O monte tem um time ou tem um `Key`?" |
| CS1503, grupo de métodos | `monte.Count` sem parênteses | "Lista ou monte? O monte pede os parênteses" |
| CS0746 | Conta sem nome no `new { }` | "Como vai se chamar esse dado?" |
| CS1061, `<anonymous type...>` | Pediu o que não copiou | "Está dentro das chaves?" |
| CS0825 | `List<var>` | "Só `var`, sozinho" |

### E5 — Os cartões do supervisor, em dupla (85 min · slides 32 a 47)

#### Antes do desafio (9 min · slides 32 a 36)

1. **O pedido do supervisor (3 min · slides 32 e 33).** Chegaram mais cinco ordens. "Eu não quero ler a lista. Eu quero **cinco respostas**." É a quarta de seis aulas da SA2.
2. **Do treino para a oficina (2 min · slide 34).** A turma completa a coluna da oficina antes de você ler.
3. **Limpar antes de perguntar (2 min · slide 35).** A oficina já tem um contador e um acumulador feitos à mão. Saem hoje, e a tela não muda.
4. **Os papéis invertem (2 min · slide 36).** Hoje a **Pessoa 2** digita as Partes A e C; a **Pessoa 1**, as Partes B e D. As duas começam com `git pull`.

#### Atividade 5 — Os cartões do supervisor (AT05 · 76 min · slides 37 a 47)

| | |
|---|---|
| **O que vai ser ensinado** | Ler uma pergunta em português e escolher o gesto |
| **Ferramenta** | Seis cartões de papel, Visual Studio, Terminal e GitHub |
| **O que esperar do aluno** | Responder a lápis antes de programar; cinco consultas que leem em voz alta; uma pergunta própria |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 8 min | Preparação: `git pull`, executar e dizer o gesto de cada cartão (slide 38) | **Não deixe abrir o teclado antes dos gestos.** Quem tem o diagrama da Aula 9 para terminar combina quando. Sem internet: **plano B** (abaixo) |
| 8 a 20 min | A — menos linhas, a mesma tela (slide 39) | Commit e `git push` da Pessoa 2 |
| 20 a 42 min | B — cartões 1, 2 e 3 (slides 40 e 41) | **Troca de computador.** É a AT03 de novo. Quem não tiver o cartão 1 aos 30 min recebe a AT07 |
| 42 a 64 min | C — cartões 4 e 5 e o T1 (slides 42 a 44) | **Troca de computador.** É a AT04 de novo |
| 64 a 76 min | D — a pergunta da outra dupla (slide 45) | **Troca de computador.** Junte as duplas por proximidade |

**Comece a conferir (slide 46) aos 40 min,** pela dupla mais adiantada. São cerca de 4 min por dupla. Pergunte sempre a quem **não** digitou aquela parte.

**Os gestos primeiro.** O cartão 2 parece novo, mas usa a resposta do 1: "dessas". O 3 são duas contas. O 4 tem a palavra "cada". O 5 pede "mais nada".

**A resposta a lápis no cartão 1** é o gabarito da dupla. Quem programa sem ela não sabe se acertou.

**Uma lista, três cartões.** A `pendentes` serve para os cartões 1, 2 e 3. Se a dupla repetir o `Where` três vezes, funciona. Pergunte: "e se o supervisor mudar a regra do que é pendente?".

**O monte sem nome é de propósito.** O caderno manda executar antes de consertar. São as ordens que ninguém pegou. Pergunte: "esse técnico existe?". O conserto é um `Where` **antes** dos montes.

**No cartão 5, dois nomes.** Sem o `Minutos =`, não compila: é um método. Sem o `Maquina =`, compila, mas o dado se chama `Nome`. "Nome de quem?"

**O T1 é o ponto alto.** Uma linha a mais no programa, e quatro respostas mudam sozinhas. Faça a turma marcar a previsão **antes**. A que não muda é a 2: a 109 já estava na fila, com o mesmo tempo.

**A pergunta da outra dupla.** Antes de trocar, a dupla resolve a própria pergunta a lápis. Se a resposta não está nos dados ("quanto custou?"), devolva o cartão. Se as respostas forem diferentes, quase sempre cada um **leu** a pergunta de um jeito: é a melhor conversa da aula.

**Não é uma lista de cobrança.** O cartão 4 mostra quem pegou mais ordens. Uma frase basta: "o número não diz quem trabalha melhor. Uma ordem de 90 minutos e três de 15 não são a mesma coisa. Antes de concluir, pergunte".

**O cartão extra** é para a dupla que fechou V1 a V8: "quem precisa de atenção hoje?", com a lista `inspecoes`. Entregue só a pergunta. O caminho está no Gabarito, seção 5.

#### Plano B, sem internet ou sem conta (PEN-10)

A dupla trabalha num computador só, o que tiver a versão da Aula 9. Para o histórico mostrar as duas pessoas, quem senta para digitar põe o próprio nome **neste repositório**, antes do commit:

```text
> git config user.name "Nome de quem digita"
> git config user.email "email-de-quem-digita@example.com"
```

O envio fica para o começo da Aula 11.

**Trio:** a terceira pessoa digita a Parte C, no computador dela, depois de um `git pull`.

**Dupla sem projeto, ou que não terminou a Aula 9:** entregue o `PontoDePartida_Aula9`, numa pasta nova. Antes da Parte A: `git init`, `dotnet new gitignore`, um commit do que recebeu e o primeiro envio (Guia do Git, seções 21 e 22). O que falta da Aula 9 vira estudo, com o caderno dela.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei por onde começar o cartão" | "Se as ordens fossem cartas, o que a sua mão faria?" |
| "O `Where` não acha nada" | "Leia a seta em voz alta. É isso que você quer saber?" |
| "Apareceu o contrário do que eu queria" | "O `Where` guarda quem responde **sim**. A sua pergunta é qual?" |
| "`pendentes` não existe no cartão 2" | "Em que linha ela foi criada?" |
| "O tempo não aparece depois da seta" | "Tempo é um dado ou um método?" |
| "Tem um monte vazio na tela" | "Vazio ou sem nome? Quem não tem técnico?" |
| "`Minutos` ficou sublinhado" | "O que está à esquerda do sinal de igual?" |
| "A tela da Parte A mudou" | "Qual número mudou? Que linha calcula esse número?" |
| "O colega enviou, e aqui não mudou nada" | "O que a gente digita para trazer?" |
| "`[rejected]`" | "Tem alguma coisa lá que falta aqui?" |

**O envio recusado.** `git pull --no-edit` e depois `git push`. Guia do Git, seção 38.

O histórico esperado, com duas pessoas fictícias:

```text
> git log --oneline
9890c87 A pergunta da outra dupla
8b57414 Perguntas 4 e 5 do supervisor
3123a98 Perguntas 1 a 3 do supervisor
f915fae Contagem e soma sem foreach
30f9046 Diagrama de classes, versão 4
```

**A ficha da dupla (BE-CS03).** Enquanto circula, anote **fatos**, sem nível. O fato novo de hoje: o que as duas duplas fizeram quando as respostas da Parte D não bateram (Critérios, seção 6).

**Quem não vai terminar.** Os cartões 1 a 3 já são a consulta inteira. Os cartões 4 e 5 podem ser feitos no começo de outra aula. A Parte D não trava a Aula 11.

**Quem terminar antes** faz o cartão extra ou a AT06, individualmente (slide 47).

### E6 — Qual é a consulta? e o fechamento (23 min · slides 48 a 52)

1. **Qual é a consulta? (5 min · slide 48).** Leia uma pergunta e conte 5 segundos. No "já", cada um mostra com os dedos o **número do gesto** que está no quadro. Uma pessoa explica. São seis, cerca de 45 segundos cada.

| Pergunta | Gesto |
|---|---|
| Quais jogos custam menos de 50 reais? | 1, separar |
| Quantas pessoas vêm de ônibus? | 3, contar |
| Quem chegou primeiro, segundo e terceiro na corrida? | 2, pôr em fila |
| Quantas horas eu joguei na semana? | 4, somar |
| Quantas músicas tem **cada** artista na playlist? | 5, fazer montes |
| Uma lista só com o nome e o telefone do time | 6, copiar só o que interessa |

2. **O que fica de hoje (4 min · slide 49).** A turma completa cada linha antes de você ler.
3. **O semáforo da aula e da dupla (6 min · slide 50).** Individual, no papel, **sem mostrar para o colega**. As frases 4 a 6 são as das últimas aulas. Recolha.
4. **A BE-NP1b e a próxima aula (5 min · slide 51).** Dois minutos para a atividade: ela é para trazer pronta na **Aula 11**, quando cada um lê o projeto de outra pessoa. Três minutos para o que vem: "fechem o programa. Onde foram parar as ordens?". Sumiram. Na Aula 11, elas ficam guardadas num arquivo.
5. **Antes de sair (3 min · slide 52).** Todos os commits enviados? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| A tela não mudou depois de um erro | A última versão boa foi executada | O mesmo: ler a **Lista de Erros** |
| O Visual Studio completa a consulta sozinho, em cinza | É a sugestão automática | Ignorar e continuar digitando; **Esc** tira a sugestão. Peça para digitarem: é treino |
| O erro aparece na linha de baixo | Ponto e vírgula no meio da consulta | Olhar o fim da linha **de cima** |
| O nome do tipo no `var` aparece diferente do gabarito | O Visual Studio mostra o tipo por extenso, com o nome da pasta | É o mesmo. Só `IGrouping` importa |
| A coluna da tela saiu torta | Faltou o `,-12` ou o `,-8` | Conferir a linha do `Console.WriteLine` com a do caderno |
| O bloco foi colado no fim do programa, e as ordens novas não aparecem na tabela | O lugar é logo abaixo de `ordens.Add(ordem105);` | Recortar e colar no lugar certo |
| Os acentos do bloco copiado saíram trocados | O arquivo foi aberto num programa antigo | Abrir de novo com o Bloco de Notas |
| O `git pull` diz que há mudanças locais que seriam perdidas | A pessoa mexeu no projeto em casa e não gravou | `git add .`, `git commit` e depois `git pull --no-edit`. Se der conflito, Guia do Git, seções 41 e 42 |
| O commit saiu com o nome de outra pessoa | O `user.name` do computador é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Plano B |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: quais itens V1 a V8 ficaram "sim" em cada dupla e se o diagrama versão 4 foi terminado.
- Conte os vermelhos das frases 1 a 3: a Aula 11 começa pela frase com mais vermelhos.
- Leia as quatro folhas da mesma pessoa (Aulas 7 a 10). A inteligência emocional (BE-CS03) recebe nível na Aula 12: veja se já há fatos anotados de cada um.
- Anote quantos escreveram a lista de faltas sozinhos, no passo 6 da AT03.
- Anote as perguntas que as duplas inventaram na Parte D. As melhores servem para a próxima turma.
- Anote os tempos reais das Partes B e C da AT05: são os que mais podem variar.
- Confirme quem ainda não enviou a BE-NP1b e precisa de computador.
- Guarde as cartas para a próxima turma.
