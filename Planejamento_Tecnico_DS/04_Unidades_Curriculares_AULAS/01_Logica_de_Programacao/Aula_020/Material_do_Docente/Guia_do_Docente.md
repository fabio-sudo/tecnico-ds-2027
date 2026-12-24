# Guia do docente — tutorial para aplicar a Aula 20 (LOG-A020) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_020.md`;
> - um parecer e um acordo completos: `Gabaritos/Parecer_Exemplo`;
> - listas, rubricas, plantão e registro final: `../Avaliacao/Criterios_e_Instrumentos_Aula_020.md`;
> - guia da ferramenta: Git, seções 30 a 46;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (48 slides).
>
> **Sobre o que foi testado.** Os programas e os comandos do Git foram executados em 24/12/2026, com três cópias do repositório. O caminho no **site** (abrir, comentar e juntar um *pull request*) não foi repetido: é o mesmo das Aulas 18 e 19. **Approve** com uma segunda conta continua sem teste.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | O último dia | O que falta fechar | Repositório do trio; Folha do Aluno | Saber o próprio caminho de hoje |
| E2 | 20 | 6-11 | **Atividade 1** — Onde o time treina? | As cinco peças de um parecer | **Papel** | "Este número não bate com a tabela" |
| E3 | 40 | 12-17 | **Atividade 2** — A minha segunda parte | Comparar, recomendar e citar a fonte | Bloco de Notas; Terminal; navegador | Uma parte pronta e enviada, sem casa vazia |
| E4 | 35 | 18-24 | **Atividade 3** — Revisar e juntar o parecer | Revisar um texto como se revisa código | **GitHub**; Terminal | O parecer inteiro na `main` |
| — | 15 | 25 | Intervalo | — | — | — |
| E5 | 30 | 26-29 | **Atividade 4** — O painel | Defender com dados; perguntar a partir do que ouviu | Projetor; cartões | "O nosso cenário era outro" |
| E6 | 20 | 30-34 | **Atividade 5** — O acordo de trabalho | Combinados que dá para conferir | Bloco de Notas; **GitHub** | "Li e concordo" de cada pessoa |
| E7 | 45 | 35-40 | **Plantão de recuperação** e **Atividade 6** — O Campeonato da escola | Treinar o que faltou; a UC inteira num programa | Folhas; **Visual Studio**; Terminal | Um critério recuperado, ou uma fase com `confere` |
| E8 | 20 | 41-48 | Fechamento da unidade | O que aprendi e onde continua | Autoavaliação | Uma resposta honesta sobre o que ainda falta |

Soma: 15 + 20 + 40 + 35 + 30 + 20 + 45 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "mostre onde está escrito".

**O caminho da aula.** Cada atividade usa a anterior:

| Etapa | O que entra | Onde volta |
|---|---|---|
| AT01 | As cinco peças e a lista | A lista confere a parte de cada um (AT02) e a do colega (AT03) |
| AT02 | Seis partes, em três *branches* | São juntadas na AT03 |
| AT03 | O parecer na `main` | É o que o trio defende no painel (AT04) |
| AT04 | "O que o site não obriga, o acordo resolve" | Vira combinado (AT05) |
| AT06 | Contas, decisão, laço e *branch* | É a linha do tempo da UC, no fechamento |

---

## 2. Antes da aula

A preparação desta aula é a maior da SA4, por causa do plantão. **A Folha do Aluno é a parte que não dá para deixar para o dia.**

### Uma semana antes

- [ ] Juntar os registros das Aulas 4, 8, 16, 18 e 19 e preencher a frente da **Folha do Aluno** (`../Avaliacao/Folha_do_Aluno.pdf`), uma por aluno: os 23 critérios da UC.
- [ ] Marcar "Recuperar" nos critérios com N e nos graduais com nível 1 ou 2. Escolher **até dois** por aluno para o plantão. A ordem de prioridade está nos Critérios, seção 7.
- [ ] Contar: **quantos vão ao plantão?** Até oito, cabe em 45 minutos. Mais do que isso, converse com a coordenação sobre outro horário (PEN-13) e use o plantão para o plano de estudos.
- [ ] Conferir as três primeiras partes do parecer de cada trio e deixar **uma pergunta** em cada uma, como comentário no commit ou num bilhete. Exemplos: "em que dia?"; "quantas correções?"; "quem sentiu a falta?".
- [ ] Juntar as anotações da LOG-CS03 das Aulas 17, 18 e 19, por aluno.
- [ ] Confirmar com a coordenação a regra do Regimento para recuperação e resultado final (PEN-04).

### Um dia antes

- [ ] **Abrir as três páginas de preço** (`../../Aula_017/Atividades/Links_da_Pesquisa.md`). Se um número mudou, anote: vale a página de hoje, e o Gabarito precisa ser lido com essa diferença.
- [ ] Fazer as quatro fases da AT06 num computador do laboratório.
- [ ] Separar, **por aluno do plantão**, a folha de recuperação e os arquivos da parte marcada, dentro de um envelope ou de uma folha dobrada, com o nome por dentro.
- [ ] Imprimir, por trio: `Exemplo_de_Parecer.pdf` e `Lista_do_Parecer.pdf`. Por aluno: o caderno, da AT01 à AT06, e a última folha **separada**; `Autoavaliacao_da_UC.pdf`; um cartão do painel (a folha tem seis; corte na linha tracejada). Para quem precisar: a AT07.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Pedir aos trios que tragam o **Quadro de análise** da Aula 17, ou separar as cópias que ficaram com você. Sem ele, a AT02 perde 10 minutos.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`, e **depois** da aula.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Deixar os envelopes do plantão com você, e **não** sobre a mesa.
- [ ] Abrir no projetor: o Visual Studio com `AT06_Campeonato` e o navegador no repositório de um trio, na `main`.
- [ ] Separar um lugar para o plantão: quatro mesas perto de você, de costas para a turma.
- [ ] Pôr um relógio à vista: o painel depende dele.
- [ ] Deixar `Gabaritos` numa pasta sua, **fechada**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT01 e a AT06 | 1h15 | 30 min |
| Preencher a Folha do Aluno | cerca de 4 min por aluno | o mesmo |
| Deixar as perguntas nas partes do parecer | cerca de 5 min por trio | o mesmo |
| Separar os envelopes do plantão | cerca de 5 min por aluno do plantão | o mesmo |
| Depois da aula: CR03, níveis do CR04 e do CR05 e registro final | cerca de 6 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O último dia (15 min · slides 1 a 5)

1. **A frase mais vermelha (3 min · slides 1 a 3).** Diga qual frase do semáforo da Aula 19 teve mais vermelhos e responda com um exemplo só. Se foi a das marcas, escreva um conflito de três linhas no quadro e pergunte: "qual é o meu lado?".
2. **O dia (4 min · slide 4).** "Hoje a gente entrega o parecer, faz um painel, assina um acordo e fecha a unidade." Diga **agora**, em tom de rotina: "na segunda metade, uma parte da turma trabalha comigo e outra faz um desafio. Cada um vai saber o seu caminho pela folha".
3. **A Folha do Aluno (3 min).** Entregue **virada**, na mão de cada um. "É sua. Mostra o que você já atende na unidade inteira. Se há um critério marcado, o tempo de hoje é para ele." Não leia nada em voz alta e não responda dúvidas de resultado diante da turma: "a gente vê isso junto no plantão".
4. **Os três computadores iguais (5 min · slide 5).** Todos, na pasta do repositório: `git switch main`, `git pull`, executar. A tela precisa mostrar `OK`, `OBSERVAR` e `ALERTA`. Todos copiam os arquivos de hoje para `LOG\Aula20`.

### E2 — Onde o time treina? (20 min · slides 6 a 11)

#### Atividade 1 — Onde o time treina? (AT01 · 14 min)

| | |
|---|---|
| **O que vai ser ensinado** | As cinco peças de um parecer: fatos, comparação, recomendação, o que se perde e fontes |
| **Ferramenta** | Papel: o Exemplo de Parecer e a Lista do Parecer. Sem computador |
| **O que esperar do aluno** | Achar os dois problemas do exemplo e dizer por que corrigir |

1. **Abertura (3 min · slides 6 e 7).** Leia as duas frases do slide 6. "Qual delas eu consigo conferir?" Depois as cinco peças, contando nos dedos.
2. **Parte A (4 min · slides 8 e 9).** O texto feito com pressa é fácil de criticar. Peça o contrário: "o que ele precisaria ter?". A frase sobre o Davi prepara o cuidado com a culpa.
3. **Parte B (7 min).** Os dois problemas são de propósito. Aos 4 minutos, quem não achou recebe uma pista: "compare os números do texto com os da tabela". O segundo: "que casa da tabela não tem colchetes?".
<img src="../Atividades/img/exemplo_de_parecer.png" alt="O Exemplo de Parecer: uma página sobre onde o time treina, com o problema, a tabela das três quadras, a recomendação, o que se perde e as fontes" width="360">

4. **Parte C (3 min · slide 10).** É a ponte. "Lá, três quadras. Aqui, três o quê?"
5. **Conversa (3 min · slide 11).** "O número errado não muda a recomendação. **Então por que corrigir?**" Porque quem acha um número errado deixa de confiar nos outros.

### E3 — A minha segunda parte do parecer (40 min · slides 12 a 17)

#### Atividade 2 — A minha segunda parte do parecer (AT02 · 34 min)

| | |
|---|---|
| **O que vai ser ensinado** | Escrever com dados que outra pessoa consegue conferir |
| **Ferramenta** | Bloco de Notas, Terminal e navegador, um computador por pessoa; o Quadro da Aula 17 |
| **O que esperar do aluno** | A sua parte sem reticências, com o número da fonte em cada dado |

<img src="../img/pasta_do_parecer.png" alt="A pasta parecer: as partes 1, 2 e 3 são da Aula 19; as partes 4, 5, 6 e a capa são de hoje, uma pessoa para cada arquivo" width="560">

1. **Abertura (3 min · slides 12 e 13).** Mostre a pasta: "metade já está pronta desde a Aula 19". Aponte quem escreve o quê.
2. **Parte A (6 min · slide 14).** O trio não digita nada ainda. Passe em cada mesa e pergunte: "**que serviço, e qual dado decide?**". Trio sem resposta aos 5 minutos: volte à carta do cenário e pergunte o que ela **exige**.
3. **Parte B (22 min · slide 15).** Silêncio e ritmo. Circule nesta ordem:

| Quando | Quem | A pergunta |
|---|---|---|
| 0 a 5 min | Todos | "Mostre o seu `git branch`." Quem está na `main` volta para a sua *branch* |
| 5 a 10 min | Pessoa 3 | "Qual página você já abriu hoje? O dado mudou?" Se mudou, ela avisa a pessoa 1 |
| 10 a 16 min | Pessoa 1 | "Esta casa está vazia por quê?" |
| 16 a 22 min | Pessoa 2 | "Que linha da tabela prova este argumento?" |

4. **Parte C (6 min · slide 16).** Antes do `git add`, a Lista do Parecer, na coluna Autor. O `git push` agora é sem `-u`. A pergunta do caderno revisa por quê.
5. **Conferência (3 min · slide 17).** No projetor, a lista de *branches* de um trio: `parecer-1`, `-2` e `-3`, com a hora de hoje.

**Erros que vão aparecer:**

| O que aparece | Causa | O que fazer |
|---|---|---|
| `invalid reference: parecer-1` | A *branch* não está neste computador | `git switch main`, `git pull` e `git switch parecer-1`. Se ela nunca existiu, `git switch -c parecer-1` |
| `nothing to commit` | Editou a cópia de `LOG\Aula20`, e não a do repositório | "Em que pasta está o arquivo que você salvou?" |
| Copiou os quatro arquivos | Não leu "só os seus" | Apagar os que não são dela, antes do `git add .` |
| O arquivo virou `4_comparacao.md.txt` | "Salvar como", no Bloco de Notas | Renomear no Explorador, com as extensões visíveis |
| A tabela aparece torta no site | Falta uma barra `\|` numa linha | "Quantas barras tem a primeira linha? E esta?" |
| `rejected` no `git push` | Criou com `-c` uma *branch* que já existia | Gabarito, seção 2, Parte C |

**Quem trava na primeira frase** recebe a AT07: as frases já vêm começadas. Uma linha por vez, em voz alta, e só depois digitar.

### E4 — Revisar e juntar o parecer (35 min · slides 18 a 24)

#### Atividade 3 — Revisar e juntar o parecer (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Texto se revisa como código: numa *branch*, com pedido, comentário e resposta |
| **Ferramenta** | GitHub, Terminal e Bloco de Notas, um computador por pessoa |
| **O que esperar do aluno** | Um elogio com motivo, um comentário com Vi, Por quê e Sugestão, e o parecer inteiro na `main` |

1. **Abertura (2 min · slides 18 e 19).** Compare os dois comentários do slide. "Qual deles eu consigo atender?"
2. **Parte A (5 min · slide 20).** É o mesmo caminho das Aulas 18 e 19. A novidade é o "**como conferi**", no lugar de "como testei".

<img src="../../Ferramentas/img/gh_09_abrir_pull_request.png" alt="O formulário de um pull request no GitHub, com o título e a descrição" width="400">

3. **Parte B (9 min · slide 21).** Roda: a 1 revisa a 2, a 2 revisa a 3, a 3 revisa a 1. Peça o comentário **escrito no caderno antes** de ir para o site. Quem terminar em 3 minutos não leu: "o que você achou no item 6 da lista?".
4. **Parte C (7 min · slide 22).** "Leia tudo antes de responder." **Observe a LOG-CS03**: quem muda o texto, quem explica por que não mudou, quem se irrita.
5. **Parte D (9 min · slide 23).** Juntam um de cada vez. Enquanto isso, passe nos trios com a **pergunta individual do CR03 (D5)**: "mostre a fonte deste número". Uma por aluno; se não der tempo com todos, continue no painel e no início do plantão.
6. **Conversa (3 min · slide 24).** Abra a pasta `parecer` de um trio no projetor. Leia a frase da capa e a recomendação: dizem a mesma coisa?

**Erros que vão aparecer:**

| O que aparece | Causa | O que fazer |
|---|---|---|
| Conflito no `README.md` | Duas pessoas criaram a capa | Resolver com os quatro passos da Aula 19. É treino de graça |
| Um *link* da capa não abre | O nome do arquivo está diferente | Comparar letra por letra: maiúscula, acento, espaço |
| A capa não aparece | O arquivo não se chama `README.md` ou está fora da pasta `parecer` | "Qual é o nome exato?" |
| `git branch -d` recusa | Não fez `git pull` depois de juntar | `git switch main`, `git pull` e repetir |
| O colega aprovou sem comentar | Pressa | "O que está bom aqui? Escreva para ele" |

### Intervalo (15 min · slide 25)

- Confira no site quais trios têm a pasta `parecer` na `main`. Quem não tem é a sua primeira parada.
- Escolha a ordem do painel: intercale as cartas de cenário, para que recomendações diferentes fiquem lado a lado.
- Arrume a mesa do painel e o relógio.

### E5 — O painel (30 min · slides 26 a 29)

#### Atividade 4 — O painel: três serviços, um cenário por trio (AT04 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Defender uma recomendação com dado e fonte, e perguntar a partir do que ouviu |
| **Ferramenta** | O parecer no projetor; um cartão por pessoa |
| **O que esperar do aluno** | Quatro frases por trio, e uma pergunta que começa com "vocês disseram que..." |

**O seu papel é a mediação** (MSEP p. 123): você apresenta as regras, cuida do tempo, passa a palavra e resume. **Não corrige no meio.**

<img src="../img/painel.png" alt="A mediação é do docente; os painelistas são uma pessoa de cada trio; a plateia escreve uma pergunta no cartão enquanto ouve" width="470">

| Quando | O que fazer |
|---|---|
| 0 a 2 min | **As regras** (slide 27). "Um minuto e meio por trio. A plateia só fala no debate. As perguntas chegam por escrito." Diga a pergunta do painel: "que serviço, e por quê?" |
| 2 a 7 min | **O preparo** (slide 28). Cada trio escreve quatro frases e escolhe quem vai. Ler é permitido. Entregue os cartões |
| 7 a 19 min | **As exposições.** Com 8 trios, 1 min 30 cada. Mostre a mão aberta quando faltarem 15 segundos. Com menos trios, 2 minutos cada, no máximo |
| 19 a 27 min | **O debate.** Recolha os cartões. Escolha três ou quatro, de preferência uma pergunta entre trios de cartas diferentes. Leia sem dizer de quem é, se a pessoa preferir |
| 27 a 30 min | **O resumo** (slide 29). Três frases: os três serviços guardam Git e têm *pull request*; o que muda é o limite, o que o site obriga e com quem combina; **a ferramenta não substitui o acordo** |

**Perguntas de reserva**, se os cartões vierem fracos:

- "O trio da carta 1 disse que a revisão depende do acordo. O trio da carta 3 aceitaria isso?"
- "O que cada trio perdeu com a escolha? Quem perdeu mais?"
- "Se a página de preço mudar amanhã, qual recomendação cai?"

**Mais de oito trios?** Metade expõe, e a outra metade só entrega o roteiro. Diga antes. **Ninguém quer ir à mesa?** Peça que o trio leia uma frase cada um. **Um dado saiu errado?** Anote e trate no resumo: "vamos abrir a fonte juntos".

### E6 — O acordo de trabalho (20 min · slides 30 a 34)

#### Atividade 5 — O acordo de trabalho da equipe (AT05 · 16 min)

| | |
|---|---|
| **O que vai ser ensinado** | Um combinado diz quem, o quê e até quando |
| **Ferramenta** | Bloco de Notas, Terminal e GitHub, um computador que digita |
| **O que esperar do aluno** | Cinco combinados que nasceram do que o trio viveu, e a assinatura de todos |

1. **Abertura (2 min · slides 30 e 31).** "'Chegar cedo.' Quem chegou às 18h55 cumpriu?" Ninguém sabe. Essa é a diferença.
2. **Parte A (4 min).** Rápida. Todos chegam em C, V, V, C, V.
3. **Parte B (7 min · slide 32).** Passe em cada trio com uma pergunta: "**isto aconteceu com vocês na Aula 18 ou 19?**". Um acordo copiado do exemplo não serve. O combinado 4, do conflito, é o mais importante.
4. **Parte C (5 min · slide 33).** Só a pessoa 2 abre o pedido. As outras **leem no site** antes de escrever "Li e concordo". Se alguém discordar, ótimo: é para isso que o pedido existe.
5. **Conversa (2 min · slide 34).** "Qual foi o mais difícil de combinar?" Quase sempre é o prazo da revisão.

**Observe a LOG-CS03:** alguém aceitou um combinado que não era o seu? É a última observação do CR05.

### E7 — Plantão de recuperação e desafio (45 min · slides 35 a 40)

São duas aulas ao mesmo tempo. Dá certo se a AT06 andar **sozinha** nos primeiros 5 minutos.

#### A abertura (3 min · slides 35 a 38)

1. "Quem erra o saque treina o saque." Mostre os dois caminhos do slide 35, sem dizer quem vai para onde.
2. Execute no projetor e mostre o ponto de partida (slide 38): "o programa confere cada fase sozinho. Quando aparecer `confere`, gravem e sigam".
3. "Quem combinou comigo pela folha vem para estas mesas. Os outros começam."

#### Atividade 6 — O Campeonato da escola (AT06 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | Nada de novo: usar a unidade inteira num programa só |
| **Ferramenta** | Visual Studio e Terminal, individual ou em dupla |
| **O que esperar do aluno** | Duas fases com `confere` é um bom resultado. As quatro, para quem tem facilidade |

<img src="../../Ferramentas/img/vs_26_campeonato_partida.png" alt="O Visual Studio com o Program.cs do Campeonato da escola no ponto de partida: a fase 1 ainda devolve zero, e há dois avisos" width="560">

- **Regra dos três:** antes de chamar você, o aluno lê a pista do caderno, consulta o programa antigo e pergunta a um colega. Escreva isso no quadro: você está no plantão.
- **Os dois avisos** no começo são normais (constantes ainda não usadas). Diga isso na abertura e poupe dez perguntas.
- **Uma volta sua** pela turma aos 20 minutos, de 2 minutos. O que cada erro mostra na tela está no Gabarito, seção 6.

| O que você vê de longe | A pergunta, em uma frase |
|---|---|
| `0,0 %` para todos | "Quanto é 4 dividido por 9, em `int`?" |
| Fase 2 não confere | "E se der empate?" |
| Falcões com 4 | "E quando o time joga fora?" |
| O programa parou com `FormatException` | "O que há na linha 0 do arquivo?" |

#### O plantão (40 min)

| | |
|---|---|
| **O que vai ser ensinado** | O critério que falta, com um caso novo |
| **Ferramenta** | A Folha do Aluno; a parte marcada da recuperação da SA |
| **O que esperar do aluno** | Dizer com as próprias palavras o que falta, fazer e explicar |

| Minuto | O que fazer |
|---|---|
| 0 a 5 | Entregue o envelope a cada um. "Leia o critério marcado e me diga, com as suas palavras, o que ele pede" |
| 5 a 30 | Circule, cerca de 3 minutos por aluno. **Primeiro pergunte**, depois mostre um exemplo **diferente** do exercício. Quem espera por você faz o roteiro de estudo da folha |
| 30 a 40 | Confira o que ficou pronto. Atendeu? Registre com a data. Falta? Preencham **juntos** o verso da folha: o que fazer, com que material e quando se encontram |

**Que parte cabe em 40 minutos:**

| Critério | O que fazer hoje |
|---|---|
| SA1, contas e tipos | O programa da embalagem, com o caso 1 conferido |
| SA1, fluxograma | Refazer o fluxograma da Aula 2, com o feedback na mão |
| SA2, decisão | As partes 1 e 2 do compressor. Os valores-limite são o que importa |
| SA2, depurador | A parte 4 do compressor |
| SA3 | **Uma** parte da estufa. As outras vão para o plano de estudos |
| SA4, conflito | A parte 2 da cantina, com o arquivo `estoque_da_cantina.bundle`. Não usa internet |
| SA4, parecer | A parte 3 da cantina. Ocupa o tempo todo |
| SA4, revisão e conversa | As partes 4 e 5 da cantina |

**Frases que ajudam no plantão:**

- "Você já faz isto aqui. Falta esta parte."
- "Me mostre onde você travou da última vez."
- "Explique para mim como se eu fosse o colega que faltou."

**O que evitar:** refazer o exercício pelo aluno; conversar sobre resultado com outro aluno ouvindo; prometer uma nota ou uma data. O resultado final e os prazos são os do Regimento (PEN-04).

**Ninguém para recuperar?** O plantão vira tira-dúvidas, e você acompanha a fase 4 da AT06.

### E8 — O fechamento da unidade (20 min · slides 41 a 48)

1. **Autoavaliação (10 min · slides 41 e 42).** Duas folhas, no papel, em silêncio: a autoavaliação da UC (8 min) e a última do caderno (2 min). "Não vale nota. Ajuda você a escolher o que treinar, e me ajuda a preparar a próxima turma." Recolha as duas.
2. **A unidade em uma página (5 min · slides 43 e 44).** Percorra a linha do tempo. "Na Aula 1, vocês puseram em ordem os passos do café da equipe. Hoje, um programa lê um arquivo e monta um campeonato." Peça a três pessoas o programa de que têm mais orgulho.
3. **O que vem depois (5 min · slides 45 a 48).** Seja concreto: "os seus métodos vão morar dentro de classes". Lembre que o repositório do Monitor de Turno é o primeiro item do portfólio. Termine com um agradecimento seu, com um exemplo do que a turma fez bem.

---

## 4. Problemas e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O trio não tem as partes 1 a 3 | Faltou na Aula 19 ou não enviou | Cada um escreve só a segunda parte. As partes 1 a 3 ficam para casa, numa *branch* nova. O CR03 depende das partes 4 e 6 |
| Perderam o Quadro da Aula 17 | — | Usem a cópia que ficou com você, ou a sua `Ficha_de_Reserva_dos_Servicos.md`, da Aula 17, com a data da ficha |
| O trio não concorda sobre o serviço | Cada um olha um critério diferente | "Qual é a **exigência** da carta? Que linha da tabela responde a ela?" |
| Uma página dos serviços mudou ou saiu do ar | — | Vale o que está na página hoje. Fora do ar: a Ficha de Reserva, com a data dela |
| `github.com` não abre | Bloqueio da rede | O plano sem internet, abaixo |
| O programa do campeonato não executa: arquivo em uso | O programa anterior ficou aberto | Fechar a janela preta e executar de novo |

### Faltou alguém do trio

- **Uma pessoa faltou:** quem está presente faz a parte dela, em dupla. A tabela (parte 4) vem primeiro, depois as fontes, e por último a recomendação.
- **Só uma pessoa veio:** ela entra num trio com a **mesma carta de cenário** e revisa. O CR03 dela é registrado com o parecer do clube de robótica (recuperação, parte 3).
- **Grupo de quatro:** a quarta pessoa, que na Aula 19 começou `4_fontes.md`, é hoje a dona das fontes. Ela muda o nome do arquivo na *branch* `parecer-4`:

```text
git switch parecer-4
git mv parecer/4_fontes.md parecer/6_fontes.md
```

A pessoa 3 fica só com a capa. A roda de revisão é 1 → 2 → 3 → 4 → 1.

### Aula sem internet

| Atividade | O que muda |
|---|---|
| AT02 | As fontes vêm da `Ficha_de_Reserva_dos_Servicos.md` (Aula 17), com a data em que foi conferida. Sem `git push`: cada um grava na sua *branch* |
| AT03 | Os três trocam de computador para revisar e escrevem o comentário no caderno. A pasta `parecer` é juntada num computador só, com um *pen drive*: as pessoas 1 e 2 copiam os seus arquivos para o computador da pessoa 3, na `main`, e ela grava `Parecer completo do trio` |
| AT04 | Nada muda |
| AT05 | A folha `Acordo_de_Trabalho.pdf`, assinada a caneta. Uma pessoa digita depois |
| AT06 e plantão | Nada muda: nenhum dos dois usa internet |

Neste caso, o CR01 não tem nova oportunidade hoje: fica no plano de estudos. O CR03 é registrado normalmente.

### Se faltar tempo

| Onde atrasou | O que encurtar |
|---|---|
| E1 | O semáforo da Aula 19 vira um aviso de 1 minuto |
| E2 | A Parte A da AT01, falada, com a turma toda |
| E3 | A pergunta deixada na parte 1, 2 ou 3 fica para casa |
| E4 | O elogio e o comentário no mesmo texto; o ajuste da capa fica para casa |
| E5 | O debate, com duas perguntas |
| E6 | Três combinados: revisão, conflito e urgência |
| E8 | A última folha do caderno vai junto com a autoavaliação, e a ponte fica em 2 minutos |

**Não corte o plantão.** É a única etapa que o plano de ensino marca para hoje e que não tem outra aula para acontecer.

---

## 5. Registro depois da aula

- **LOG-SA4-CR03:** abra a pasta `parecer` de cada trio e marque a lista D1 a D4. Junte o D5, da pergunta individual.
- **LOG-SA4-CR01 e CR02:** atualize quem usou a nova oportunidade.
- **LOG-SA4-CR04 e CR05:** escreva o nível final de cada aluno, com a rubrica ao lado.
- **Recuperação:** substitua o "ainda não" pelo resultado novo, com a data. Guarde a folha com o plano de estudos de quem não terminou, e envie uma cópia à coordenação, se for a regra da escola.
- Deixe **um comentário seu** em cada *pull request* do parecer: um ponto forte e um passo para a próxima unidade.
- Compare a autoavaliação com a Folha do Aluno. Onde houver muita diferença, converse.
- Leia as respostas 22 e 23. Leve um resumo, **sem nomes**, ao docente de Programação Back-End.
- A conversão em menção ou nota só depois de confirmada a regra do Regimento (PEN-04).
- Anote o tempo real da Parte B da AT02 e do plantão: são os que mais podem variar.
- Avise os trios: **os repositórios ficam**. Quem quiser que o Monitor de Turno apareça no portfólio conversa antes sobre deixá-lo público, porque ele tem os nomes dos colegas.
