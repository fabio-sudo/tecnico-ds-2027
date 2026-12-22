# Guia do docente — tutorial para aplicar a Aula 1 (LOG-A001) · v0.3

> **Uso do docente.** Este guia é um tutorial: segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta a ser utilizada**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas do draw.io. Roteiro com tempos: `../Plano_de_Aula.md`. Respostas: `Gabaritos/Gabarito_Aula_001.md`. Os números de slide são os de `../Apresentacao.pptx` (40 slides).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-8 | Acolhimento | Como será a UC; onde vamos chegar | Projetor; programa de demonstração | Pasta `LOG\Aula01` criada |
| E2 | 20 | 9 | Diagnóstica | (não ensina: levanta o ponto de partida) | Folha impressa; computador | Folha respondida; arquivo `.txt` salvo |
| E3 | 30 | 10-18 | **Atividade 1** — Preciso ou ambíguo? | O que é algoritmo; a ordem importa; instrução precisa | Quadro; pincel; caderno | Explicar algoritmo com as próprias palavras; classificar 3 de 4 instruções |
| E4 | 25 | 19-21 | **Atividade 2** — Só faço o que está escrito | Algoritmo completo, preciso e ordenado | Figuras A e B; folha; lápis | Apontar uma instrução que causou erro e corrigi-la |
| E5 | 25 | 22-28 | **Atividade 3** — O café da equipe | Montar um fluxograma simples no draw.io | **draw.io** | Arquivo `.drawio` salvo, de Início a Fim, na ordem certa |
| — | 15 | 29 | Intervalo | — | — | — |
| E6 | 15 | 30-32 | Exemplo resolvido | Ler, calcular, mostrar; testar com números | draw.io (só o docente) | Entender peças produzidas, refugadas e boas |
| E7 | 25 | 33-34 | **Atividade 4** — Setup da prensa | Ordem dos passos e segurança na indústria | Folha da AT04 | Desligar e bloquear antes de mexer; teste no fim |
| E8 | 40 | 35-37 | **Atividade 5** — Peças boas (AT05; AT07 apoio; AT06 extra) | Resolver um problema da fábrica com algoritmo e testá-lo | **draw.io** + ficha do turno | Diagrama salvo; teste certo; explicação do número do líder |
| E9 | 25 | 38-40 | Fechamento | Corrigir comparando; autoavaliar | draw.io (solução); semáforo | Saber o que acertou e o que revisar |

Antes de cada atividade, a apresentação tem um slide de abertura com os mesmos três itens: o que vai ser ensinado, a ferramenta e o que se espera do aluno. Leia esse slide com a turma: ele combina o objetivo antes de começar.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir com a equipe de TI da escola se o laboratório acessa <https://app.diagrams.net>. Se não acessar, pedir a instalação do draw.io para computador (<https://www.drawio.com>) em todas as máquinas.
- [ ] Conferir se cada aluno vai ter um usuário no computador e uma pasta onde possa salvar arquivos.
- [ ] Fazer você mesmo, no draw.io, a Atividade 3 e a Atividade 5, seguindo este tutorial e o Guia do draw.io (`../../Ferramentas/Guia_drawio.pdf`).

### Um dia antes

- [ ] Imprimir, por aluno: `Avaliacao/Avaliacao_Diagnostica.pdf` (2 páginas), `Atividades/Folha_Setup_Prensa.pdf` (1 página) e `Atividades/Ficha_do_Turno_Caso1.pdf` (1 página).
- [ ] Imprimir as Figuras A e B (`Figuras_Dinamica_AT02.pdf`): 1 de cada por dupla, em envelopes fechados.
- [ ] Copiar a pasta `Atividades/drawio` (7 arquivos) para um local que os alunos consigam abrir: pasta compartilhada da turma ou pen drive. **Não** copie a pasta `Material_do_Docente`.
- [ ] Testar no computador da sala o programa `Demonstracao_FechamentoTurno` (`dotnet run`) com o turno de demonstração (800, 16, 30). Se o .NET 10 não estiver instalado, use o slide 8.
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações do apresentador. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir o draw.io no computador do projetor e deixar à mão os arquivos `Exemplo_Escovar_os_Dentes.drawio`, `Exemplo_Total_de_Dois_Turnos.drawio` e `Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio`.
- [ ] Deixar um pincel de quadro sobre a mesa, tampado, para o professor-robô.
- [ ] Projetar o slide 1.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as atividades no draw.io | 1h30 | 20 min |
| Imprimir e montar os envelopes | 30 min | 30 min |
| Corrigir a diagnóstica (20 alunos) | 40 min | 40 min |
| Corrigir os diagramas da AT05/AT07 (20 alunos) | 50 min | 50 min |

---

## 3. Passo a passo da aula

### E1 — Acolhimento (20 min · slides 1 a 8)

1. Apresente-se. Peça que cada aluno diga o nome e uma palavra sobre o que espera do curso.
2. Slides 2 e 3: mostre a agenda e **a sequência das 5 atividades de hoje**. Diga: "cada atividade começa com um slide que diz o que vamos aprender, com que ferramenta, e o que eu espero de vocês".
3. Slides 4 a 7: objetivo da UC, as 4 SAs, avaliação e combinados. Peça que todos criem a pasta `LOG\Aula01`.
4. Slide 8: mostre o programa de demonstração com o turno de demonstração (800, 16, 30), no máximo 3 minutos. **Não use o Caso 1** (900, 27): é o número do desafio. **Não mostre o código.** Diga: "Até a Aula 4, vocês fazem um igual".

### E2 — Diagnóstica (20 min · slide 9)

1. Diga que **não vale nota** e que "não sei" é uma resposta útil.
2. Distribua a folha. Avise o tempo aos 10 e aos 17 minutos.
3. Na Parte B2, circule e anote quem **não** conseguiu criar a pasta ou o arquivo: essas pessoas vão precisar de ajuda para salvar no draw.io.

### E3 — O que é um algoritmo (30 min · slides 10 a 18)

1. **Dia a dia (slide 11, 5 min).** Pergunte: "o que vocês fizeram hoje, passo a passo, antes de chegar aqui?". Mostre os exemplos: receita, GPS, manual, **cobrar um pênalti**, **começar uma partida no videogame**, aquecer antes do treino. Pergunte quem joga bola ou videogame e peça um passo a passo falado.
2. **Fábrica (slide 12, 2 min).** Os mesmos passos em ordem existem na indústria: instrução de trabalho, manutenção, troca de ferramenta.
3. **Professor-robô (slide 13, 10 min).** Você é um robô que só faz o que ouvir. A turma precisa fazer o robô **sair da porta, ir até o quadro e escrever OLÁ**. "Ande" sem dizer quantos passos: ande até alguém mandar parar. "Pegue o pincel" sem dizer onde: fique parado. "Escreva" com o pincel tampado: tente escrever sem destampar. Depois de 2 ou 3 tentativas, escreva no quadro as instruções que funcionaram, numeradas.
4. **Definição e ordem (slides 14 e 15, 5 min).** Construa a definição com as palavras da turma. No slide 15, pergunte: "o que acontece se o jogador correr antes do apito?" e "o que acontece se apertar *começar* antes de escolher o time?". A resposta leva à regra: em cada passo, pergunte "o que eu preciso ter feito antes?".
5. **Bom passo (slide 16, 3 min).** Quatro regras: uma ação por passo, começar com verbo, dizer quantidades, ter Início e Fim.

#### Atividade 1 — Preciso ou ambíguo? (AT01 · 5 min · slides 17 e 18)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | A diferença entre instrução precisa (só pode ser entendida de um jeito) e ambígua. |
| **Ferramenta a ser utilizada** | Caderno e caneta. O slide 18 mostra as 4 instruções. |
| **O que esperar do aluno** | Classificar pelo menos 3 das 4 instruções e reescrever uma ambígua com quantidade e identificação. |

**Como conduzir:**

1. Leia o slide 17 com a turma (o que vamos aprender, ferramenta, o que se espera).
2. Projete o slide 18. Dê 3 minutos para marcarem P ou A no caderno.
3. Corrija em voz alta (2 min): 1 A, 2 P, 3 A, 4 P. Peça duas reescritas e leia em voz alta.

### E4 — Dinâmica (25 min · slides 19 a 21)

#### Atividade 2 — Só faço o que está escrito (AT02 · 25 min)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Um algoritmo precisa ser completo, preciso e ordenado, porque quem executa não pode perguntar. |
| **Ferramenta a ser utilizada** | Figuras A e B em envelope fechado; folhas em branco; lápis; cronômetro projetado. |
| **O que esperar do aluno** | Escrever as instruções sem desenhar; na conversa, apontar uma instrução que causou erro e dizer como ela ficaria precisa. |

**Como conduzir:**

1. Slide 19: leia o objetivo com a turma. Forme duplas; cada dupla decide quem é A e quem é B.
2. Slide 20: **rodada 1 (8 min)**. Entregue a Figura A ao aluno A. A escreve, B desenha sem perguntar. Circule e **não ajude**.
3. **Rodada 2 (8 min):** troquem os papéis com a Figura B.
4. **Conversa (9 min, slide 21):** peça a 3 duplas que mostrem o desenho ao lado da figura. Feche com as três palavras: **ambíguo**, **faltando**, **fora de ordem**.

### E5 — A ferramenta: draw.io (25 min · slides 22 a 28)

#### Demonstração ao vivo (10 min · slides 22 a 26)

Monte do zero, no projetor, o fluxograma simples de **escovar os dentes**. Fale cada clique em voz alta. Os passos são os do Guia do draw.io:

1. Abra <https://app.diagrams.net>. Mostre as 5 áreas da tela (slide 23).
2. Em **Formas > Geral**, clique no retângulo de cantos arredondados. Dê dois cliques e escreva *Pegar a escova de dentes*.

   ![Inserir a caixa: clique no retângulo arredondado em Formas](../../Ferramentas/img/drawio_02_inserir_caixa.png)

3. Com a caixa selecionada, clique na seta **para baixo** e escolha **Etapa**. A nova caixa já vem ligada. Escreva o próximo passo. Repita até *Lavar e guardar a escova*.

   ![Escolher Etapa no quadro O que vem a seguir](../../Ferramentas/img/drawio_05_escolher_etapa.png)

4. Erre de propósito uma vez (apague uma caixa) e use **Ctrl + Z**.
5. Mostre **Salvar como > Dispositivo** e **Abrir de > Dispositivo** (slide 25).
6. O resultado deve ficar assim (é o arquivo `Exemplo_Escovar_os_Dentes.drawio`, seu "plano B" se algo falhar):

   ![Fluxograma de escovar os dentes pronto no draw.io](img/tutorial_01_exemplo_escovar_pronto.png)

7. Slide 26: mostre os dois **exemplos prontos do esporte e do videogame**. Diga que estão na pasta `drawio` e que eles podem abrir para consultar quando montarem os seus.

#### Atividade 3 — O café da equipe (AT03 · 15 min · slides 27 e 28)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Montar um fluxograma simples em sequência no draw.io: abrir um arquivo, ordenar as caixas, ligar com setas e salvar. |
| **Ferramenta a ser utilizada** | **draw.io** (<https://app.diagrams.net>) e o arquivo `AT03_Fazer_Cafe_embaralhado.drawio`. Apoio: Guia do draw.io, seções 5 e 7. |
| **O que esperar do aluno** | Arquivo `AT03_fazer_cafe.drawio` salvo em `LOG\Aula01`, de Início a Fim, todas as caixas ligadas, com a água despejada só depois de fervida e de o pó estar no filtro. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Todos abrem o arquivo: **Arquivo > Abrir de > Dispositivo...** e escolhem `AT03_Fazer_Cafe_embaralhado.drawio`. A tela fica assim:

   ![Arquivo da AT03 aberto, com as caixas fora de ordem](img/tutorial_02_at03_inicio.png)

2. **Faça junto o primeiro passo:** arraste **Início** para o topo; clique nele; segure a seta para baixo e arraste até a caixa *Ferver 500 ml de água*.

   ![Ligando Início à primeira caixa, arrastando a seta](../../Ferramentas/img/drawio_11_ligar_caixas_arrastando.png)

3. Deixe que terminem sozinhos (10 min). Circule perguntando: "para despejar a água, o que precisa ter acontecido antes?".
4. **Salvar:** **Arquivo > Salvar como...**, nome `AT03_fazer_cafe.drawio`, **Dispositivo**, pasta `LOG\Aula01`.

   ![Janela Salvar como, com nome, Dispositivo e Salvar destacados](../../Ferramentas/img/drawio_08_salvar_como.png)

5. Antes do intervalo, confira em 3 ou 4 computadores. A solução esperada:

   ![Solução da AT03 aberta no draw.io](img/tutorial_03_at03_solucao.png)

   Também está certo ferver a água depois de preparar o filtro e o pó.

### Intervalo (15 min · slide 29)

Não letivo. Peça que deixem o draw.io aberto.

### E6 — A fábrica e o exemplo resolvido (15 min · slides 30 a 32)

1. Slide 30: apresente a Metalúrgica Horizonte e o líder do turno.
2. Slide 31: mostre a ficha do turno A (900 produzidas, 27 refugadas, 927 anotadas pelo líder). **Não faça a conta.** Diga: "o supervisor desconfiou deste número".
3. Slide 32: abra `Exemplo_Total_de_Dois_Turnos.drawio` no draw.io e faça o teste com a turma: 900 + 1.000 = 1.900. Destaque: **ler, calcular, mostrar**. Este é o modelo do desafio.

### E7 — Setup da prensa (25 min · slides 33 e 34)

#### Atividade 4 — Setup da prensa P-03 (AT04 · 25 min)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | A ordem dos passos num procedimento industrial; na fábrica, a ordem também é segurança. |
| **Ferramenta a ser utilizada** | Folha da AT04 (`Atividades/Folha_Setup_Prensa.pdf`), uma por aluno; lápis. |
| **O que esperar do aluno** | Desligar e bloquear a prensa antes de mexer na ferramenta; o teste no fim; a prensa religada só com a área livre; um motivo escrito. |

**Como conduzir:**

1. Slide 33: leia o objetivo com a turma. Entregue a folha.
2. **10 min sozinho:** cada um escreve as 8 letras na ordem.
3. **5 min em dupla:** comparam e escrevem um motivo.
4. **10 min de correção:** pergunte primeiro "qual passo é mais perigoso de fazer fora de ordem?". Depois mostre a ordem de referência: **D, B, F, H, A, G, E, C** (D pode vir em qualquer posição antes de A).

### E8 — Desafio (40 min · slides 35 a 37)

#### Atividade 5 — O diagrama das peças boas (AT05 · 30 min + 10 min de folga)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Resolver um problema da fábrica com um algoritmo: primeiro ler, depois calcular, por último mostrar; e testar o algoritmo com números reais. |
| **Ferramenta a ser utilizada** | **draw.io**; arquivo `AT05_Pecas_Boas_inicio.drawio` (AT07: `AT07_Pecas_Boas_embaralhado.drawio`); ficha do turno A impressa. |
| **O que esperar do aluno** | `AT05_pecas_boas.drawio` salvo em `LOG\Aula01`; teste com a ficha certo; explicação de por que o número do líder está certo ou errado. |

**Quem faz o quê:**

- **AT05:** a maioria.
- **AT07 (apoio):** quem teve dificuldade na Atividade 3 ou marcou "Não consegui" na B2 da diagnóstica. As caixas já vêm escritas; o aluno só ordena, liga e testa.
- **AT06 (extra):** quem terminar a AT05 e conferir com você. Acrescenta o percentual de refugo.

**Como usar a ferramenta, passo a passo:**

1. Slide 35: leia o objetivo com a turma. Distribua a ficha do turno A.
2. Todos abrem `AT05_Pecas_Boas_inicio.drawio`. Ele tem só Início e Fim:

   ![Arquivo inicial da AT05: só Início e Fim](img/tutorial_04_at05_inicio.png)

3. Quem faz a AT07 abre `AT07_Pecas_Boas_embaralhado.drawio`:

   ![Arquivo da AT07: caixas prontas, fora de ordem](img/tutorial_05_at07_inicio.png)

4. Lembre os três movimentos: inserir caixa, escrever, seta para baixo > Etapa. Aponte para o exemplo do total de dois turnos como modelo.
5. Circule fazendo perguntas, **sem dizer a conta** (seção 4). Nos últimos 5 minutos, confira se todos salvaram com o nome pedido.
6. A solução esperada (só para você; abra no projetor na E9):

   ![Solução da AT05 e da AT07 aberta no draw.io](img/tutorial_06_at05_solucao.png)

   Teste: 900 − 27 = **873**. O líder anotou 927 porque **somou** em vez de subtrair. AT06: 27 ÷ 900 × 100 = **3 %**.

### E9 — Fechamento (25 min · slides 38 a 40)

1. **Conferir juntos (10 min, slide 38).** Abra `Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio` no projetor. Preencha com a turma a tabela do slide, caixa por caixa. Pergunte: "como o líder chegou a 927?".
2. **Regras de um bom passo (5 min).** Volte ao slide 16 se precisar.
3. **Semáforo (5 min, slide 39).** Conte as mãos por cor e anote.
4. **Próxima aula (5 min, slide 40).** O diagrama vira fluxograma com os símbolos oficiais. Recolha os arquivos `.drawio` da AT05/AT07.

---

## 4. Erros esperados e intervenções

| Erro | Onde aparece | Pergunta de mediação |
|---|---|---|
| Calcula antes de ler | Atividade 5 | "Na hora de calcular, você já sabe quantas peças foram refugadas?" |
| Soma em vez de subtrair (927) | Atividade 5 | "Peças refugadas são peças a mais ou a menos?" |
| Esquece de mostrar o resultado | Atividade 5 | "Como o supervisor fica sabendo do resultado?" |
| Caixa sem seta | Atividades 3 e 5 | "Depois desta caixa, o que acontece?" |
| Duas ações numa caixa | Atividade 5 | "Esta caixa faz uma coisa ou duas?" |
| Não acha o arquivo salvo | Atividade 3 em diante | Guia do draw.io, seção 7: sempre **Salvar como > Dispositivo**. Se usou **Baixar**, está em **Downloads**. |
| Mexe na ferramenta antes de bloquear | Atividade 4 | "Se alguém ligar a prensa agora, o que acontece com a mão de quem está trocando a ferramenta?" |
| Tela do draw.io diferente das imagens | Atividades 3 e 5 | Procure os mesmos nomes: **Arquivo**, **Formas**, **Salvar como**. As telas são de 17/12/2026. |

## 5. Perguntas para discussão

1. Por que o computador não "entende o que a gente quis dizer"?
2. No pênalti, o que muda se o jogador correr antes do apito? E no videogame, se apertar *começar* antes de escolher o time?
3. Qual instrução da dinâmica causou mais erro? Como ela ficaria precisa?
4. Que passo do setup é mais perigoso de fazer fora de ordem?
5. Por que o diagrama das peças boas começa lendo os números?

## 6. Intervenção pelo diagnóstico

| Faixa (Parte C, 0 a 10) | Na Aula 1 | Na Aula 2 |
|---|---|---|
| Precisa de apoio (0-4) | AT07 no lugar da AT05; sentar perto de um colega "avançado". | Dupla de apoio; revisão curta de organização de arquivos. |
| Adequado (5-8) | AT05. | Segue o roteiro. |
| Avançado (9-10) | AT05 e AT06; monitoria de colegas na Atividade 3. | Monitor de dupla. |

A correção completa da diagnóstica sai depois da aula. Na E8, use o que você observou na E2 (B2) e na Atividade 3.

## 7. Rubrica de autogestão (LOG-CS01) — uso na SA1

Usada para avaliação somativa só na Aula 4 (critério LOG-SA1-CR06). Na Aula 1, serve como guia de observação. A conversão em menção depende do Regimento (PEN-04).

| Nível | Descrição observável |
|---|---|
| 4 — Plenamente desenvolvida | Organiza os arquivos na pasta combinada sem lembrete, planeja as etapas da atividade, cumpre todos os tempos e prazos, e procura ajuda ou recursos sozinho quando trava. |
| 3 — Desenvolvida | Organiza os arquivos e cumpre os prazos, com lembretes ocasionais; pede ajuda quando trava. |
| 2 — Em desenvolvimento | Precisa de lembretes frequentes para organizar arquivos e cumprir tempos; entrega com atraso ou incompleto. |
| 1 — Não desenvolvida | Não organiza os arquivos nem cumpre os tempos, mesmo com lembretes; não entrega. |

## 8. Registro depois da aula

1. Lançar a diagnóstica em `Registro_Diagnostico.xlsx`. As faixas e o resumo da turma são calculados automaticamente.
2. Recolher os arquivos `.drawio` da AT05/AT07 e preencher a lista de verificação (`../Avaliacao/Criterios_e_Instrumentos_Aula_001.md`).
3. Anotar o que precisou ser ajustado no tempo de cada etapa.
4. Preparar o feedback escrito do desafio para entregar no início da Aula 2.
5. Registrar a execução da aula (data realizada, horas) na base de planejamento. Esse lançamento será padronizado na sistematização.
