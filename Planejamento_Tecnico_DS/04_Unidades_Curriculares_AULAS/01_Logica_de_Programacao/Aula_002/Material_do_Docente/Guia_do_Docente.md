# Guia do docente — tutorial para aplicar a Aula 2 (LOG-A002) · v0.1

> **Uso do docente.** Este guia é um tutorial: segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta a ser utilizada**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas do draw.io. Roteiro com tempos: `../Plano_de_Aula.md`. Respostas: `Gabaritos/Gabarito_Aula_002.md`. Os números de slide são os de `../Apresentacao.pptx` (31 slides).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 25 | 1-4 | Devolutiva da Aula 1 | O que revisar | Feedback escrito | Saber o que melhorar; pasta `LOG\Aula02` criada |
| E2 | 30 | 5-11 | **Atividade 1** — Qual é o símbolo? | Os três símbolos; entrada, processamento e saída | Caderno | Acertar 6 de 8 |
| E3 | 35 | 12-16 | **Atividade 2** — Transformar em fluxograma | Usar os símbolos no draw.io | **draw.io** | Arquivo salvo com os símbolos certos |
| — | 15 | 17 | Intervalo | — | — | — |
| E4 | 35 | 18-23 | **Atividade 3** — Pontuação no videogame | Escrever pseudocódigo | **Bloco de Notas** | Uma linha por símbolo, na ordem |
| E5 | 25 | 24-25 | **Atividade 4** — Caça aos erros | Erros de símbolo, ordem e conexão | Imagem impressa (ou draw.io) | Achar 2 dos 3 erros e explicar |
| E6 | 50 | 26-28 | **Atividade 5** — Fechamento do turno (AT05; AT07 apoio; AT06 extra) | Fluxograma e pseudocódigo de um problema da fábrica | **draw.io** + **Bloco de Notas** + ficha | Os dois arquivos salvos; teste certo |
| E7 | 25 | 29-31 | Fechamento | Corrigir comparando; autoavaliar | Solução no draw.io | Saber o que acertou e o que revisar |

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta e o que se espera do aluno. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir que o Bloco de Notas abre nos computadores do laboratório (ele vem com o Windows).
- [ ] Fazer você mesmo a Atividade 2 e a Atividade 5, no draw.io e no Bloco de Notas, seguindo este tutorial.
- [ ] Preparar o feedback escrito do desafio da Aula 1 e o resumo da diagnóstica (`../../Aula_001/Material_do_Docente/Registro_Diagnostico.xlsx`, aba Resumo).

### Um dia antes

- [ ] Imprimir, por aluno, `Atividades/Ficha_do_Turno_Aula2.pdf` (1 página).
- [ ] Imprimir, por dupla, a imagem da AT04 (página da AT04 no caderno de atividades), ou deixar para projetar.
- [ ] Copiar as pastas `Atividades/drawio` (7 arquivos) e `Atividades/pseudocodigo` (3 arquivos) para um local que os alunos consigam abrir. **Não** copie `Material_do_Docente`.
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir no computador do projetor o draw.io e o Bloco de Notas.
- [ ] Deixar à mão `Exemplo_Saldo_de_Gols.drawio`, `Exemplo_saldo_de_gols.txt` e as soluções em `Gabaritos/`.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as atividades | 1h | 15 min |
| Preparar o feedback escrito da Aula 1 | 1h | 1h |
| Corrigir os arquivos da AT05/AT07 (20 alunos) | 1h | 1h |

---

## 3. Passo a passo da aula

### E1 — Acolhimento e devolutiva (25 min · slides 1 a 4)

1. **Devolutiva da diagnóstica (10 min).** Mostre os pontos fortes da turma e o que vai ser reforçado, sem citar nomes. Use o resumo da planilha da Aula 1.
2. **Feedback do desafio da Aula 1 (8 min).** Entregue o comentário escrito de cada aluno. Dê 3 minutos para lerem e anotarem o que vão melhorar.
3. **Slides 3 e 4 (5 min).** Mostre as cinco atividades de hoje e retome a Aula 1: "o seu diagrama vai ganhar símbolos e virar texto".
4. Peça que todos criem a pasta `LOG\Aula02`.

### E2 — Fluxograma (30 min · slides 5 a 11)

1. **Por que símbolos (slide 6).** Pergunte: "como todo motorista sabe que tem que parar numa placa vermelha de oito lados?". Ligue com o cartão amarelo no futebol: o símbolo diz a mesma coisa para todos.
2. **Os três símbolos (slide 7).** Oval para Início e Fim; paralelogramo para ler e mostrar; retângulo para calcular; seta para o caminho.
3. **Entrada, processamento e saída (slide 8).** No videogame: o controle é a entrada, o console processa, a tela é a saída. Na fábrica: a ficha, as contas, o relatório.
4. **Exemplo do saldo de gols (slide 9).** Leia cada forma em voz alta e pergunte o tipo de cada uma antes de mostrar.

#### Atividade 1 — Qual é o símbolo? (AT01 · 8 min · slides 10 e 11)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Reconhecer o símbolo de cada tipo de passo. |
| **Ferramenta a ser utilizada** | Caderno e caneta. O slide 11 mostra os 8 passos. |
| **O que esperar do aluno** | Acertar pelo menos 6 dos 8 passos. |

**Como conduzir:** 5 minutos para responderem O, P ou R; correção oral (3 min). O item 5 ("digitar o nome do jogador") costuma confundir: é uma **entrada**, logo paralelogramo.

### E3 — Os símbolos no draw.io (35 min · slides 12 a 16)

#### Demonstração ao vivo (10 min · slides 12 a 14)

Monte do zero o fluxograma do **saldo de gols**, falando cada clique:

1. Em **Formas > Geral**, mostre os três símbolos (slide 13).

   ![Os três símbolos no painel Formas](../../Ferramentas/img/drawio_13_simbolos_no_painel.png)

2. Insira o oval de Início; com a seta para baixo, crie o próximo passo. Para as leituras, insira um **paralelogramo**: clique nele no painel e escreva *Ler os gols marcados*.

   ![Paralelogramo inserido com texto](../../Ferramentas/img/drawio_14_paralelogramo_inserido.png)

3. Mostre o atalho da **legenda** (slide 14): abra `Legenda_Simbolos_Fluxograma.drawio`, clique no paralelogramo, **Ctrl + C**, **Ctrl + V**.

   ![Copiando um símbolo da legenda](../../Ferramentas/img/drawio_15_copiar_da_legenda.png)

4. O resultado deve ficar assim (é o arquivo `Exemplo_Saldo_de_Gols.drawio`, o seu plano B):

   ![Fluxograma do saldo de gols pronto no draw.io](img/tutorial_01_exemplo_saldo_pronto.png)

#### Atividade 2 — Transformar em fluxograma (AT02 · 20 min · slides 15 e 16)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Trocar caixas pelos símbolos certos no draw.io, mantendo a ordem e as setas. |
| **Ferramenta a ser utilizada** | **draw.io**; `AT02_Dois_Turnos_para_converter.drawio` e `Legenda_Simbolos_Fluxograma.drawio`; Guia do draw.io, seção 11. |
| **O que esperar do aluno** | `AT02_dois_turnos_fluxograma.drawio` salvo em `LOG\Aula02`, com paralelogramos nas leituras e na saída, retângulo na conta e todas as setas. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Todos abrem `AT02_Dois_Turnos_para_converter.drawio` (**Arquivo > Abrir de > Dispositivo...**). É o diagrama da Aula 1:

   ![Arquivo inicial da AT02](img/tutorial_02_at02_inicio.png)

2. **Faça junto a primeira troca:** insira um paralelogramo, escreva *Ler as peças produzidas no turno A*, apague a caixa antiga (**Delete**) e ligue as setas de novo.
3. Deixe que terminem sozinhos (12 min). Pergunte: "esse passo recebe um dado ou faz uma conta?".
4. Salvar: **Arquivo > Salvar como... > Dispositivo**, nome `AT02_dois_turnos_fluxograma.drawio`, pasta `LOG\Aula02`.
5. Solução esperada:

   ![Solução da AT02 no draw.io](img/tutorial_03_at02_solucao.png)

### Intervalo (15 min · slide 17)

Não letivo.

### E4 — Pseudocódigo (35 min · slides 18 a 23)

1. **O que é (slide 19).** O mesmo algoritmo do saldo de gols, agora em texto, lado a lado com o fluxograma. Mostre que cada forma vira uma linha.
2. **Os comandos (slide 20).** `leia`, `<-` (lê-se "recebe") e `escreva`, entre `inicio` e `fim`. Nomes sem espaço e sem acento, com `_`.
3. **No Bloco de Notas (slide 21).** Mostre ao vivo: **Iniciar**, digite *Bloco de Notas*, **Enter**. Abra `Exemplo_total_dois_turnos.txt` (**Arquivo > Abrir**). Depois mostre **Arquivo > Salvar como**, pasta `LOG\Aula02`, nome com `.txt`.

#### Atividade 3 — Pontuação no videogame (AT03 · 15 min · slides 22 e 23)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Passar do fluxograma para o pseudocódigo, uma linha por símbolo. |
| **Ferramenta a ser utilizada** | **Bloco de Notas**; o fluxograma da pontuação no videogame (slide 23). |
| **O que esperar do aluno** | `AT03_pontuacao.txt` salvo, com `algoritmo`, `inicio`, dois `leia`, uma linha com `<-`, um `escreva` e `fim`; teste 1.500 + 2.300 = 3.800. |

**Como conduzir:** deixe o exemplo do saldo de gols aberto no projetor como modelo. Circule conferindo os nomes (sem espaço, sem acento). Ao fim, um aluno lê o pseudocódigo em voz alta e a turma confere com o fluxograma.

### E5 — Caça aos erros (25 min · slides 24 e 25)

#### Atividade 4 — Caça aos erros (AT04 · 20 min + 5 de correção)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Reconhecer e corrigir erros de símbolo, de ordem e de conexão. |
| **Ferramenta a ser utilizada** | A imagem impressa (ou projetada) do fluxograma da inspeção; opcional: `AT04_Inspecao_com_erros.drawio`. |
| **O que esperar do aluno** | A dupla encontra pelo menos 2 dos 3 erros e explica a correção. |

**Como conduzir:** forme duplas. Avise que há **exatamente 3 erros**: um símbolo, uma ordem e uma seta. Na correção, peça a uma dupla para cada erro. Respostas no gabarito, seção 4.

### E6 — Desafio (50 min · slides 26 a 28)

#### Atividade 5 — Fechamento do turno (AT05 · 35 min + 15 de folga)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Representar um problema da fábrica em fluxograma e em pseudocódigo, e testar com números reais. |
| **Ferramenta a ser utilizada** | **draw.io** (`AT05_Fechamento_inicio.drawio`, com a legenda), **Bloco de Notas** e a ficha do turno impressa. |
| **O que esperar do aluno** | `AT05_fechamento_fluxograma.drawio` e `AT05_fechamento.txt` salvos; teste com a ficha certo. |

**Quem faz o quê:**

- **AT05:** a maioria.
- **AT07 (apoio):** quem teve dificuldade na Atividade 2 ou ficou na faixa "precisa de apoio" da diagnóstica. Os símbolos já vêm prontos e o pseudocódigo tem lacunas.
- **AT06 (extra):** quem terminar a AT05 e conferir com você. Acrescenta as outras duas contas, que voltam na Aula 4.

**Como usar a ferramenta, passo a passo:**

1. Distribua a ficha. Todos abrem `AT05_Fechamento_inicio.drawio`. Ele tem Início, Fim e a legenda:

   ![Arquivo inicial da AT05](img/tutorial_04_at05_inicio.png)

2. Quem faz a AT07 abre `AT07_Fechamento_embaralhado.drawio` e `AT07_fechamento_lacunas.txt`:

   ![Arquivo da AT07: símbolos prontos, fora de ordem](img/tutorial_05_at07_inicio.png)

3. Lembre a ordem: primeiro ler, depois calcular, por último mostrar. Aponte para o exemplo do saldo de gols como modelo.
4. Circule com as perguntas da seção 4, **sem dizer as contas**. Nos últimos 5 minutos, confira se todos salvaram os **dois** arquivos.
5. Solução esperada (só para você; abra no projetor na E7):

   ![Solução da AT05 aberta no draw.io](img/tutorial_06_at05_solucao.png)

   Teste: 900 − 27 = **873** peças boas; 27 ÷ 900 × 100 = **3 %** de refugo.

### E7 — Fechamento (25 min · slides 29 a 31)

1. **Conferir juntos (10 min, slide 29).** Abra a solução no draw.io e `Gabaritos/pseudocodigo/AT05_fechamento_solucao.txt` no Bloco de Notas. Preencha com a turma a tabela do slide, linha a linha.
2. **Semáforo (5 min, slide 30).** Conte as mãos por cor e anote.
3. **Próxima aula (5 min, slide 31).** Na Aula 3, o pseudocódigo começa a virar programa em C#, no Visual Studio. Peça que guardem os arquivos de hoje.
4. Recolha os arquivos da AT05/AT07 (pasta compartilhada ou pen drive).

---

## 4. Erros esperados e intervenções

| Erro | Onde aparece | Pergunta de mediação |
|---|---|---|
| Leitura em retângulo | Atividades 2 e 5 | "Esse passo recebe um dado ou faz uma conta?" |
| "Digitar o nome" marcado como processo | Atividade 1 | "Quem fornece o nome: o jogador ou uma conta?" |
| Forma sem seta depois da troca | Atividade 2 | "Depois desta forma, para onde o algoritmo vai?" |
| Nome com espaço ou acento | Atividades 3 e 5 | "Como o computador sabe onde o nome termina?" |
| Conta antes da leitura | Atividade 5 | "Quando você faz essa conta, já sabe quantas foram refugadas?" |
| Refugo 0,03 | Atividade 5 | "Percentual é parte de quanto? Falta multiplicar por quanto?" |
| Pseudocódigo diferente do fluxograma | Atividades 3 e 5 | "Leia o fluxograma forma por forma: cada uma tem a sua linha?" |
| Não acha o arquivo salvo | Todas | Guia do draw.io, seção 7; no Bloco de Notas, **Arquivo > Salvar como** e escolher a pasta. |

## 5. Perguntas para discussão

1. Por que a fábrica quer que todos usem os mesmos símbolos?
2. No videogame, o que é entrada, processamento e saída? E numa máquina de café?
3. Qual é a vantagem de escrever o pseudocódigo antes de programar?
4. Que erro do fluxograma da inspeção seria o mais grave para a fábrica? Por quê?

## 6. Intervenção pelo diagnóstico e pela Aula 1

| Situação | Na Aula 2 | Na Aula 3 |
|---|---|---|
| Faixa "precisa de apoio" ou C1/C2 "não atende" no desafio da Aula 1 | AT07 no lugar da AT05; dupla com um colega monitor | Revisão do fluxograma antes de programar |
| Adequado | AT05 | Segue o roteiro |
| Avançado ou terminou cedo | AT05 e AT06; monitoria na Atividade 2 | Monitor de dupla |

## 7. Rubrica de autogestão (LOG-CS01) — uso na SA1

Usada para avaliação somativa só na Aula 4 (critério LOG-SA1-CR06). Na Aula 2, serve como guia de observação.

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Organiza os arquivos na pasta combinada sem lembrete, planeja as etapas da atividade, cumpre todos os tempos e prazos, e procura ajuda ou recursos sozinho quando trava. |
| 3 — Desenvolvida | Organiza os arquivos e cumpre os prazos, com lembretes ocasionais; pede ajuda quando trava. |
| 2 — Em desenvolvimento | Precisa de lembretes frequentes para organizar arquivos e cumprir tempos; entrega com atraso ou incompleto. |
| 1 — Não desenvolvida | Não organiza os arquivos nem cumpre os tempos, mesmo com lembretes; não entrega. |

## 8. Registro depois da aula

1. Preencher a lista de verificação da AT05/AT07 (`../Avaliacao/Criterios_e_Instrumentos_Aula_002.md`) com os arquivos recolhidos.
2. Preparar o feedback escrito para entregar no início da Aula 3.
3. Anotar o que precisou ser ajustado no tempo de cada etapa.
4. Registrar a execução da aula (data realizada, horas) na base de planejamento. Esse lançamento será padronizado na sistematização.
