# Guia do docente — tutorial para aplicar a Aula 7 (BE-A007) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_007.md`;
> - devolutiva, lista V1 a V8, ficha da dupla e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_007.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seções 9, 10, 16 e 23; Git, seções 23, 25 a 27 e 38; draw.io, seções 6 a 10;
> - prender a ligação no draw.io: Material Teórico, seção 13;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (53 slides).
>
> **Sobre as telas.** As imagens do Visual Studio e do draw.io são capturas reais de 25/12/2026. As saídas do console e do Git aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 25 | 1-7 | Devolutiva da SA1; **Atividade 1**, Parte A — A mochila cheia | O limite do vetor | Papel; **Visual Studio** | Dizer por que a chave não cabe |
| E2 | 20 | 8-12 | **Atividade 1**, Parte B — A lista que cresce | `List`, `Add`, `Count`, `foreach` | **Visual Studio** | A mochila com quatro itens |
| E3 | 24 | 13-17 | **Atividade 2** — E se o todo sumir? | Agregação e composição, a ideia | **Cartas e tabuleiro de papel** | Defender cada carta com um motivo |
| E4 | 30 | 18-25 | **Atividade 3** — O time e o elenco | A classe que guarda vários; agregação | **Visual Studio** | A lesão da Bia nos dois times |
| — | 15 | 26 | Intervalo | — | — | — |
| E5 | 32 | 27-34 | **Atividade 4** — A partida e os gols; demonstração | Composição; o losango | **Visual Studio**; **draw.io** | O `new` dentro da partida; três ligações presas |
| E6 | 80 | 35-49 | **Atividade 5** — A ordem e a equipe, em dupla | As duas ligações na oficina | **Visual Studio**; **draw.io**; **Terminal**; **GitHub** | Três tabelas na tela e commits das duas pessoas |
| E7 | 14 | 50-53 | Fechamento | Resumo; semáforo da aula e da dupla | Projetor; papel | Sair da conta antes de sair da sala |

Soma: 25 + 20 + 24 + 30 + 32 + 80 + 14 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "e se o todo sumir, a parte continua?".

**O caminho da aula.** Cada ideia aparece no papel, no treino e só depois na oficina:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 | `List`, `Add`, `Count`, `foreach` | Parte A: cinco máquinas numa lista |
| AT02 | Somem junto ou continuam | A pergunta que abre as Partes B e C |
| AT03 | As três peças; a parte chega pronta | Parte C: a equipe e os técnicos |
| AT04 | O `new` dentro; o losango | Parte B: a ordem e os serviços; Parte D: o diagrama |

**O que não entra hoje:** herança (Aula 8), consultas na lista (Aula 10), `Remove` e a posição `[ ]`. Se perguntarem, o Gabarito, seção 8, tem a resposta curta e testada.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Escrever a devolutiva da SA1 de cada aluno: por critério, **um ponto forte e um ajuste** (registro da Aula 6). Grampear na autoavaliação dele.
- [ ] Separar a recuperação paralela (loja de jogos) para quem ficou com critério em aberto e escolher um horário para conversar **em particular**.
- [ ] **Montar as duplas** da SA2, que vão até a Aula 12. Sugestões: juntar quem fez o cartão X com quem fez o Y; não juntar as duas pessoas que mais precisam de ajuda; conversar antes com quem tem dificuldade em dupla. Turma ímpar: um trio.
- [ ] Conferir quem tem conta no GitHub e lembra a senha (PEN-10).
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Testar o convite com um colega, em duas contas, num repositório de teste: convidar, aceitar e clonar. **O aceite do convite não foi testado neste material.**
- [ ] Imprimir `../Atividades/Cartas_e_Tabuleiro_AT02.pdf`, 2 páginas A4 por grupo de quatro. **Página 1:** as nove cartas, para recortar. **Página 2:** o tabuleiro.
- [ ] Imprimir, por aluno: a AT01, a AT02, a AT03, a AT04 e o fechamento. Por dupla: a AT05. Separe algumas cópias da AT06 e da AT07.
- [ ] Compactar `Codigo_Fonte` e a pasta `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Apresentacao.pdf` **depois** da aula e o `Material_Teorico.pdf` **depois da AT02**: os dois mostram a ideia da dinâmica.

<img src="../Atividades/img/cartas_at02.png" alt="As nove cartas da AT02, de A a I, cada uma com um todo e as suas partes" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `AT01_MochilaCheia`, `AT03_TimeDaEscola`, `AT04_Campeonato` e `Exemplo_GrupoDaTurma` para uma pasta sua, abrir o Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Abrir `AT04_Campeonato.drawio` no draw.io, em outra aba.
- [ ] Deixar `PontoDePartida_Aula6/SA1_CadastroDaOficina` num pen drive ou na pasta da rede, para a dupla que está sem projeto.
- [ ] Deixar `Gabaritos/Codigo/Turno_X` e `Turno_Y` numa pasta sua, **fechados**.
- [ ] Deixar a lista das duplas pronta, para mostrar **só na E6**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03, a AT04 e a AT05 | 2h | 30 min |
| Imprimir e recortar as cartas; imprimir o caderno | 25 min | 5 min |
| Escrever as devolutivas da SA1 | cerca de 5 min por aluno | o mesmo |
| Depois da aula: semáforo, ficha da dupla e registro | cerca de 3 min por dupla | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A mochila cheia (25 min · slides 1 a 7)

1. **O caminho de hoje (2 min · slides 1 e 2).** Leitura rápida. Uma etapa termina e outra começa: hoje abre a SA2.
2. **A folha da SA1 (8 min · slide 3).** Entregue uma por uma, virada para baixo, com a autoavaliação. Peça silêncio por 4 minutos: ler e **sublinhar um ajuste** para cuidar na SA2. Ninguém fala resultado em voz alta. Quem tiver dúvida anota no verso, e você passa na mesa. Quem vai fazer a recuperação já sabe pela folha; combine o prazo **ao lado da mesa**, não na frente da turma.

#### Atividade 1, Parte A — O vetor cheio (AT01 · 12 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: o vetor da Aula 11 de Lógica e o seu limite |
| **Ferramenta** | Papel por 7 minutos; depois, o Visual Studio |
| **O que esperar do aluno** | As respostas escritas antes de executar e corrigidas com outra cor |

1. **Papel (7 min · slide 5).** **Não vale nota.** Silêncio. Passe pelas mesas sem corrigir.
2. **Tela (5 min · slide 6).** Cada um escreve `mochila[3] = "Chave";` e executa. O programa para antes de mostrar a mochila. **Shift + F5** para sair.
3. **Conte as mãos** e use a tabela da seção 3 dos Critérios.

| Pergunta | Resposta | O erro mais comum |
|---|---|---|
| 1 | Cinco linhas; a última é `Itens: 3` | Esquecer o título `MOCHILA` |
| 2 | O programa para | "A chave entra no fim" |
| 3 | `IndexOutOfRangeException` | Copiar só "erro" |
| 4 | `new string[4]`; no quinto, muda de novo | Achar que resolveu |
| 5 | Nos dois vetores: `maquinas` e `ordens` | Procurar nas classes |

**A ponte (3 min · slide 7).** Mostre a linha do cadastro: `Maquina[] maquinas = { ... }`. "Se chegar mais uma máquina amanhã, o que você faz? E se ela chegar com o programa rodando?" Guarde a pergunta: a resposta é a próxima etapa.

### E2 — A lista que cresce (20 min · slides 8 a 12)

1. **O vetor e a lista (3 min · slides 8 a 10).** No slide 8, o vetor tem lugares contados; a lista ganha um lugar a cada `Add`. O slide 9 tem as quatro trocas. No 10, leia o `foreach` em voz alta com a turma: "**para cada** item **da** mochila, mostre o item".

<img src="../img/vetor_e_lista.png" alt="O vetor de três lugares, em que a Chave não cabe, e a lista, em que a Chave entra no fim com Add" width="540">

#### Atividade 1, Parte B — A lista que cresce (AT01 · 15 min · slide 11)

**Escreva junto, no projetor,** uma troca de cada vez. Só avance quando a maioria tiver feito.

| Troca | O que dizer | Onde a turma erra |
|---|---|---|
| 1. `List<string> mochila = new List<string>();` | "Entre `<` e `>` vai o que ela guarda. No fim, parênteses" | Esquecer os parênteses, ou tentar as chaves `{ }` do vetor |
| 2. `mochila.Add("Poção");` | "Não digo a posição. Ela põe no fim" | Escrever `mochila[0]`, por costume |
| 3. `foreach (string item in mochila)` | "Sem contador e sem colchetes" | Usar `mochila[item]` |
| 4. `mochila.Count` | "Quantos tem **agora**" | Escrever `Length` |

No item 5, cada um põe dois itens **seus**. É o momento de brincar um pouco. A pergunta séria vem junto: "em quantos lugares você mexeu?".

2. **A posição que não existe (2 min · slide 12).** Só mostre a tela. `Count = 4`, e a linha pede a posição 4. As posições vão de 0 a 3. É o mesmo engano do vetor, com outro nome na mensagem.

**Se confundirem com a lista da Aula 4:** a lista **fechada** (`enum`) diz quais valores existem; a lista que **cresce** (`List`) guarda objetos. Uma é a tela de escolher personagem; a outra é a mochila.

### E3 — E se o todo sumir? (24 min · slides 13 a 17)

#### Atividade 2 — E se o todo sumir? (AT02 · 22 min, mais 2 para formar os grupos · slides 13 a 17)

| | |
|---|---|
| **O que vai ser ensinado** | Separar os dois tipos de ligação com uma pergunta só |
| **Ferramenta** | Nove cartas e um tabuleiro de papel. Sem computador |
| **O que esperar do aluno** | Responder antes do grupo e defender com um motivo |

1. **Demonstre com uma coisa da sala (slide 14).** "Um caderno tem folhas. Se eu queimar o caderno, as folhas continuam?" Não. "Um estojo tem canetas. Se eu perder o estojo vazio, as canetas continuam?" Sim. Essas duas não estão nas cartas.
2. **As cartas (9 min · slide 15).** Um minuto por carta. Quem lê responde **primeiro**. Você passa pelas mesas e só pergunta: "a parte continua?". **Não diga quantas ficam de cada lado.**
3. **A correção (8 min).** Uma carta por vez, um grupo por carta. Peça o motivo antes de dizer se bate.
4. **Os nomes (5 min · slides 16 e 17).** Só agora: "o que some junto se chama **composição**; o que continua, **agregação**". O grupo escreve no tabuleiro.

<img src="../img/apagou_o_todo.png" alt="Agregação: o time acabou e os jogadores continuam. Composição: a partida foi apagada e os gols somem junto" width="540">

| Carta | O que costuma acontecer | O que perguntar |
|---|---|---|
| D, playlist | "Apaguei a playlist, a música sumiu" | "Ela sumiu do aplicativo ou só da lista?" |
| E, mensagens | "No meu celular a mensagem continua" | "E no **nosso** programa, que só tem este grupo?" |
| F, fases | "A fase pode virar outro jogo" | "Sem o jogo, dá para jogar a fase?" |
| G, turma | "Sem alunos não existe turma" | "A pergunta é ao contrário: sem a **turma**, existem os alunos?" |
| I, mochila | Metade para cada lado | "Que jogo você joga? O que acontece lá quando o personagem perde a mochila?" |

**A resposta das cartas:** somem junto: A, C, E, F. Continuam: B, D, G, H. A I **depende da regra**: quem faz o programa decide e escreve.

**O par que vale a aula:** E e H. O mesmo grupo de mensagens tem os dois tipos de ligação. O tipo não é do todo: é de cada par.

### E4 — O time e o elenco (30 min · slides 18 a 25)

**As três peças (3 min · slide 18).** Quem guarda vários precisa de: o **dado** (`List<...>`), a **lista vazia no construtor** e o **método** que faz o `Add`. Desenhe 1, 2 e 3 no canto do quadro e deixe até o fim da aula. A turma vai usar isso quatro vezes hoje.

#### Atividade 3 — O time e o elenco (AT03 · 25 min · slides 19 a 25)

| | |
|---|---|
| **O que vai ser ensinado** | Uma classe que guarda uma lista de fichas que já existiam |
| **Ferramenta** | Visual Studio, com o projeto `AT03_TimeDaEscola` |
| **O que esperar do aluno** | Escrever as três peças e prever antes de executar |

1. **Passos 1 a 3 (10 min · slide 20).** Escreva junto. Os comentários em `Times/Time.cs` dizem onde vai cada peça. A `Jogador` está pronta: não mexer.
2. **Passos 4 a 6 (8 min · slide 21).** A primeira convocação é sua: `escola.Convocar(bia);`. As outras são deles. A Bia entra nas **duas** listas.
3. **Passo 7, preveja (3 min · slide 22).** Mostre o slide e peça a previsão **no papel**: "em quantos times a lesão aparece?". Conte as mãos: um ou dois? Execute. Dois.
4. **A mesma ficha (2 min · slide 23).** Só agora mostre o desenho: a ficha é uma só, e as duas listas apontam para ela.

<img src="../img/mesma_ficha.png" alt="Os dois times apontam para a mesma ficha da Bia: mudou aqui, os dois times veem" width="540">

5. **Passo 8, o time acabou (2 min · slide 24).** Com `//` na frente de `times.Add(escola);`, só a seleção aparece, e a Bia está lá. É a carta B, no código: **agregação**.
6. **Passo 9, sem a peça 2 (2 min · slide 25).** Apague, execute, leia, desfaça com **Ctrl + Z**.

<img src="../img/vs_lista_sem_new.png" alt="O Visual Studio parado em Elenco.Add(jogador), com a mensagem Elenco.get retornou null" width="520">

**Este erro vai aparecer o resto do ano.** Ensine a ler o nome que vem antes de "retornou null": é quem está vazio. O conserto quase nunca é na linha amarela.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| CS1061, `Length` | Costume do vetor | "Como a lista diz quantos tem?" |
| CS1503, `string` para `Jogador` | Passou o nome | "A lista guarda nomes ou fichas?" |
| CS1579, no `foreach` | Pediu o time, e não o elenco | "Quem tem vários: o time ou a lista dele?" |
| `NullReferenceException` | Faltou a peça 2 | "Onde a lista nasce?" |
| O time mostra sempre 1 | A peça 2 ficou dentro do `Convocar` | "Quantas vezes essa linha executa?" |
| CS0272, no `Elenco` | Tentou trocar a lista por fora | "Quem pode gravar esse dado?" |

### Intervalo (15 min · slide 26)

### E5 — A partida e os gols (32 min · slides 27 a 34)

**Quem faz o `new` (2 min · slide 27).** Os dois métodos, um embaixo do outro. "Qual recebe a ficha pronta? Qual recebe os dados e fabrica?" Volte à carta C: o gol nasce na partida.

<img src="../img/quem_faz_o_new.png" alt="Agregação: Elenco.Add(jogador), o objeto chega pronto. Composição: Gols.Add(new Gol(minuto, autor)), o new fica dentro" width="540">

#### Atividade 4 — A partida e os gols (AT04 · 26 min · slides 28 a 34)

| | |
|---|---|
| **O que vai ser ensinado** | A classe que cria as suas partes; os dois losangos |
| **Ferramenta** | Visual Studio, com o projeto `AT04_Campeonato`; draw.io, com `AT04_Campeonato.drawio` |
| **O que esperar do aluno** | Fazer as peças 1 e 2 sem ajuda e prender o losango do lado certo |

1. **Parte A (12 min · slides 29 e 30).** Deixe a turma fazer as peças 1 e 2 sozinha, olhando a AT03. **Conte quantos conseguem:** é a sua melhor pista para o desafio. A peça 3 é escrita junto. O teste do minuto 200 mostra que quem recusa é o **gol**, no construtor.

2. **O losango (4 min · slides 31 e 32).** A seta é a da Aula 5. A novidade é o losango no **começo**, do lado de quem tem o `List<...>`. Vazio: está solto. Cheio: está preso.

**Demonstração — O grupo da turma (slide 32).** Abra o `Exemplo_GrupoDaTurma` e execute. Aponte o `Entrar` e o `Enviar`, no `Conversas/Grupo.cs`. "Qual dos dois tem o `new`?" Depois, a turma lê as três ligações do slide em voz alta. É a carta E e a carta H, no mesmo desenho.

```text
Turma de DS: 2 pessoa(s), 2 mensagem(ns)
- Duda: Alguém fez o diagrama?
- Rafa: Fiz, mando já.
Futebol de sábado: 1 pessoa(s), 0 mensagem(ns)
```

3. **Parte B (14 min · slides 33 e 34).** Prenda a primeira ligação no projetor, devagar, dizendo cada gesto:

| Gesto | O que fazer | Onde a turma erra |
|---|---|---|
| 1 | Clicar **em cima da linha** do losango vazio: aparecem as bolinhas azuis | Clicar no número, e arrastar só o texto |
| 2 | Arrastar a bolinha da **ponta** até o nome `Jogador` | Soltar antes de a borda ficar azul |
| 3 | Arrastar a bolinha do **losango** até o nome `Time` | Arrastar a linha pelo meio, e soltar o que já estava preso |
| 4 | Testar: mover a caixa pelo nome. A ligação vai junto | Não testar |

<img src="../Atividades/img/tela_01_peca_escolhida.png" alt="A ligação escolhida: a ponta marcada com 1 e o losango com 2" width="330">

<img src="../Atividades/img/tela_03_prender_losango.png" alt="A ligação entre Time e Jogador, com o losango no Time" width="430">

As outras duas são do aluno. **Ctrl + Z** desfaz qualquer gesto. Quem prendeu ao contrário apaga e copia a peça de `Pecas_Ligacoes.drawio`.

**A leitura em voz alta fecha a atividade:** "a partida tem vários gols, e cada gol é de **uma** partida"; "o time tem vários jogadores, e um jogador pode estar em **vários** times".

### E6 — A oficina, em dupla (80 min · slides 35 a 49)

#### Antes do desafio (8 min · slides 35 a 40)

1. **A SA2 (3 min · slides 35 e 36).** A Horizonte comprou tornos. Cada equipamento tem a sua inspeção, e o programa vai ter de aceitar um tipo novo sem mexer no que funciona. Hoje é a primeira de seis aulas: arrumar a casa.
2. **A dupla (3 min · slides 37 e 38).** Mostre a lista das duplas. Um repositório, dois computadores. **Pessoa 1** digita as Partes A e B; **Pessoa 2**, as Partes C e D. Quem não digita lê, confere e pergunta. Só se troca de computador **depois** do `git push`.

<img src="../img/ciclo_da_dupla.png" alt="Pessoa 1: git pull, programe, add e commit, git push. Depois, a Pessoa 2 faz o mesmo ciclo" width="560">

3. **Do treino para a oficina (2 min · slides 39 e 40).** A ordem e os serviços; a equipe e os técnicos. **Não diga qual é qual:** as Partes B e C abrem com essa pergunta. No slide 40, o combinado da turma: o `Add` da lista de uma classe só aparece **dentro** dela. A linha do slide compila e põe um serviço numa ordem Concluída.

#### Atividade 5 — A ordem com serviços e a equipe com técnicos (AT05 · 72 min · slides 41 a 49)

| | |
|---|---|
| **O que vai ser ensinado** | Usar as duas ligações no projeto de verdade, com outra pessoa |
| **Ferramenta** | Visual Studio, draw.io, Terminal e GitHub |
| **O que esperar do aluno** | Três classes novas, quatro testes, o diagrama versão 2 e três commits |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 10 min | Preparação: escolher, convidar, clonar e combinar (slide 42) | É a parte que mais pode atrasar. Aos 8 min, quem não conseguiu entrar na conta usa o **plano B** (abaixo) |
| 10 a 18 min | A — a máquina do colega (slide 43) | É a AT01 de novo. A tela só ganha uma linha. Aqui ainda não há commit |
| 18 a 40 min | B — a ordem com vários serviços (slides 44 e 45) | Primeiro a decisão, depois o código. É a AT04 de novo. Quem não começou a Parte B aos 25 min recebe a AT07 |
| 40 a 56 min | C — a equipe e os técnicos (slide 46) | **Troca de computador.** A Pessoa 2 começa com `git pull`. É a AT03 de novo |
| 56 a 72 min | D — o diagrama, versão 2 (slide 47) | As caixas antigas estão prontas. Quem não terminar traz na Aula 8 |

**Comece a conferir (slide 48) aos 40 min,** pela dupla mais adiantada. São cerca de 4 min por dupla. Pergunte sempre a quem **não** digitou aquela parte.

**A decisão das Partes B e C** é o coração do dia. Ouça duas ou três duplas. Se as duas pessoas discordarem, não resolva: peça para cada uma dizer o que acontece com a parte quando o todo some.

**Os erros da Parte B são a lista de tarefas.** Depois de mudar o construtor, aparecem cinco: quatro na criação das ordens e um na linha que mostrava o serviço. Diga antes: "vão aparecer cinco erros, e é o que a gente quer".

**O arquivo dos blocos.** O `AT05_BlocosParaCopiar.txt` abre com dois cliques, no Bloco de Notas. Copiam só o bloco que o passo pede, **sem o título**. O Bloco 2 substitui tudo o que mostrava as ordens, inclusive o título antigo da tabela.

**A pergunta do ramal (Parte C).** Por que a ficha guarda "ramal 31", e não o celular da Carla? Porque a oficina precisa achar a técnica no trabalho, e não na casa dela. É a conversa da Aula 1: guardar só o necessário.

#### Plano B, sem internet ou sem conta (PEN-10)

A dupla trabalha num computador só, com o projeto que já está nele. Para o histórico mostrar as duas pessoas, quem senta para digitar põe o próprio nome **neste repositório**, antes do commit:

```text
> git config user.name "Nome de quem digita"
> git config user.email "email-de-quem-digita@example.com"
```

O convite e o envio ficam para o começo da Aula 8. O item V8 atende com o `git shortlog` do computador.

**Trio:** a terceira pessoa também é convidada e digita a Parte D, no computador dela, depois de um `git pull`.

**Dupla sem projeto:** entregue o `PontoDePartida_Aula6`. Antes da Parte A: `git init`, `dotnet new gitignore`, um commit do que recebeu e o primeiro envio (Guia do Git, seções 21 e 22).

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei se é agregação ou composição" | "Rasgue a ordem 101. Alguém ainda vai trocar esse sensor por causa dela?" |
| "Apareceram cinco erros no programa" | "O que o construtor pedia antes? E agora?" |
| "Onde faço o `new Servico`?" | "Quem fez o `new Gol` na AT04?" |
| "O programa parou no `Add`" | "Onde essa lista nasceu?" |
| "O serviço não aparece na tela" | "Você criou ou você **adicionou**?" |
| "O tempo da 101 deu 2" | "Você contou serviços ou somou minutos?" |
| "`Tecnico` não foi encontrado" | "Em que gaveta ele mora?" |
| "A Carla ficou com dois ramais" | "Quantas vezes você escreveu `new Tecnico` para a Carla?" |
| "O colega enviou, e aqui não mudou nada" | "O que a gente digita para trazer?" |
| "`[rejected]`" | "Tem alguma coisa lá que falta aqui?" |

**O envio recusado.** `git pull --no-edit` e depois `git push`. O `--no-edit` evita que o Git abra o Vim, um editor dentro do Terminal. Se já abriu: **Esc**, `:wq` e **Enter**.

**Se os dois mudaram a mesma linha,** é um conflito de verdade: Guia do Git, seções 41 e 42, como na Aula 19 de Lógica. Hoje não deve acontecer, porque só uma pessoa digita por vez.

O histórico esperado, com duas pessoas fictícias:

```text
> git log --oneline
0753762 Diagrama de classes, versão 2
f5bd68e A equipe guarda os seus técnicos
8997d75 A ordem tem vários serviços, com o tempo de cada um
4093a90 Versão entregue da SA1
```

```text
> git shortlog -sn HEAD
     2	Ana Souza
     2	Beto Lima
```

Na turma, a Pessoa 1 terá um número maior: os commits da SA1 são dela. Não compare os números. O que importa é a Pessoa 2 estar lá.

**A ficha da dupla (BE-CS03).** Enquanto circula, anote **fatos**, sem nível: quem leu o erro em voz alta, quem esperou o outro terminar, quem tomou o teclado (Critérios, seção 6).

**Quem não vai terminar.** A Parte B pronta já é a composição inteira. A Parte C pode ser feita com a AT07, em dez minutos. A Parte D fica para a Aula 8.

**Quem terminar antes** faz a AT06, individualmente (slide 49): o diagrama está pronto, e falta o código.

### E7 — Fechamento (14 min · slides 50 a 53)

1. **O que fica de hoje (3 min · slide 50).** A turma completa cada linha antes de você ler.
2. **O semáforo da aula e da dupla (5 min · slide 51).** Individual, no papel, **sem mostrar para o colega**. Recolha.
3. **Próxima aula (3 min · slide 52).** Chegaram os tornos. Uma prensa tem temperatura; um torno tem rotação. O que os dois têm em comum? A turma leva a pergunta para casa: a Aula 8 é a **herança**. Lembre quem ficou com o diagrama para terminar.
4. **Antes de sair (3 min · slide 53).** Todos os commits enviados? Conta fechada no navegador **e** no Windows (Guia do Git, seção 27). Hoje isso importa mais: cada computador ficou com uma conta aberta.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O convite não chegou | O e-mail da conta é outro, ou o nome de usuário foi digitado errado | Olhar a caixa de spam e conferir o nome letra por letra. Outro caminho: a Pessoa 2 abre, com a conta dela, o endereço do repositório com `/invitations` no fim (segue a documentação; **não foi testado**) |
| O `git clone` diz `Repository not found` | O convite não foi aceito, ou o Windows usou a conta de outra pessoa | Aceitar o convite; sair da conta antiga (Guia do Git, seção 27) e clonar de novo |
| O commit saiu com o nome de outra pessoa | O `user.name` do computador é de quem usou antes | `git config user.name "..."`, **dentro** da pasta do projeto. Vale do próximo commit em diante |
| A Pessoa 2 clonou para dentro do próprio cadastro | O Terminal estava em `BE\SA1_CadastroDaOficina` | Apagar **a cópia**, voltar para `BE` com `cd ..` e clonar de novo |
| A Pessoa 2 abriu o cadastro antigo, e não o da dupla | As pastas têm nomes parecidos: `SA1_CadastroDaOficina` e `cadastro-da-oficina` | Conferir o caminho no alto do Visual Studio |
| O programa ficou parado na linha amarela | Uma recusa interrompeu a execução | **Shift + F5** para parar; só depois mudar o código |
| O Visual Studio pergunta se quer continuar com a última compilação | Há um erro no código | Responder **Não** e ler a **Lista de Erros** |
| A ligação do draw.io não gruda | Soltou antes de a borda ficar azul | Repetir, soltando em cima do **nome** da caixa |
| O número ficou em cima do texto | O draw.io põe o número perto da ponta | Clicar no número e arrastar |
| Os acentos do bloco copiado saíram trocados | O arquivo foi aberto num programa antigo | Abrir de novo com o Bloco de Notas |
| O computador não abre o GitHub | Rede da escola ou bloqueio | Plano B |

---

## 5. Registro depois da aula

- Anote na tabela dos Critérios, seção 9: de quem é o repositório de cada dupla, quais itens V1 a V8 ficaram "sim" e se o diagrama ficou para a Aula 8.
- Leia as duas folhas do fechamento de cada dupla **juntas**. Histórias muito diferentes pedem uma conversa em separado.
- Conte os vermelhos das frases 1 a 3: a Aula 8 começa pela frase com mais vermelhos.
- Anote quantos fizeram as peças 1 e 2 da AT04 sozinhos.
- Anote os tempos reais da preparação e da Parte B da AT05: são os que mais podem variar.
- Guarde as cartas: elas voltam no resumo da SA2, na Aula 12, se você quiser.
