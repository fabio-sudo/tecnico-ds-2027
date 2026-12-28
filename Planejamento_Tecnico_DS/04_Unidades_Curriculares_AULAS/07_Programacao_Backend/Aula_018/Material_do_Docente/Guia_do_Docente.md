# Guia do docente — tutorial para aplicar a Aula 18 (BE-A018) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_018.md`;
> - critérios, casos de dúvida e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_018.md`;
> - plano B: `Plano_B/LEIA-ME.md`;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (44 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 27/12/2026 com o Microsoft Edge e o Insomnia **sem conta**. O Insomnia só existe em inglês e se atualiza sozinho: um botão pode mudar de lugar.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- antes do intervalo: "**fato, fonte, por isso**";
- depois do intervalo: "**entra, faz, sai**".

É a última aula da SA3. A dupla **entrega o parecer** que responde à pergunta da Aula 13. Cada pessoa faz a **prova prática de HTTP**. Não há conteúdo novo de programação: o que se ensina é **como sustentar uma escolha**.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 10 | 1-4 | Dúvida da Aula 17 e o que vai ser olhado | — | — | Saber o que vale hoje |
| E2 | 20 | 5-10 | **Atividade 1** — O parecer da chuteira | Os três pedaços de uma razão | Kit em papel | Três defeitos achados e consertados |
| E3 | 55 | 11-17 | **Atividade 2** — O parecer da Horizonte | Comparar e recomendar, com fonte | **Word** ou folha | Parecer de uma a duas páginas |
| E4 | 30 | 18-23 | **Atividade 3** — O painel | Defender e ouvir | Cartões | Um minuto por dupla; o parecer entregue |
| — | 15 | 24 | Intervalo | — | — | — |
| E5 | 50 | 25-30 | **Atividade 4** — A sala de esportes (prova) | *Avalia:* pedidos HTTP | **Postman**, **Insomnia** ou `.http` | Cinco pedidos e cinco linhas |
| E6 | 40 | 31-38 | Correção; **Atividade 5** ou **6** | Recuperar, ou olhar o servidor por dentro | Servidor da prova, Visual Studio | O que faltava, refeito |
| E7 | 20 | 39-44 | Autoavaliação, devolutiva, a SA4 | Olhar o próprio jeito de aprender | Papel | Autoavaliação e semáforo |

Soma: 10 + 20 + 55 + 30 + 50 + 40 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O que é um parecer técnico?** Um texto curto que responde a uma pergunta, recomenda um caminho e mostra em que se baseou. É um texto comum na indústria: antes de comprar uma máquina, alguém escreve um.

<img src="../img/fato_fonte_por_isso.png" alt="Fato: quatro pessoas jogam juntas. Fonte: manual do jogo, página 2. Por isso: cabem duas duplas por partida" width="500">

| A dúvida | Em uma frase |
|---|---|
| Existe resposta certa? | Não. Existe razão bem ou mal sustentada |
| E se quase todos recomendarem o ASP.NET Core? | É natural: a equipe já programa em C\#. Pergunte qual razão pesou mais |
| E se alguém recomendar outro? | Pode atender os dois critérios. O curso segue com ASP.NET Core do mesmo jeito |
| O que é "faz", na prova? | O que mudou **dentro** da API. O código é o que ela **contou** |
| Por que `404` não é defeito do servidor? | Ele procurou, não achou e avisou. A vez é de quem pediu |

**As perguntas que costumam aparecer:**

| Se perguntarem... | Responda em uma frase |
|---|---|
| "Quanto vale?" | "A conversão em nota segue o Regimento. Hoje eu olho os critérios" (PEN-04) |
| "Posso usar IA no parecer?" | "Para entender ou traduzir, pode, e me conte. Ela não é fonte" |
| "E na prova?" | "Não. Quero saber o que **você** já faz" |
| "Errei e a lista bagunçou. Perdi?" | "Não. Desligue, ligue e tente de novo" |
| "Por que o curso usa ASP.NET Core, se eu recomendei Django?" | "Porque a turma já sabe C\#. É um 'por isso'" |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar o registro da Aula 17 e decidir:

| O que olhar | O que muda hoje |
|---|---|
| Semáforo: a frase com mais vermelhos | É a pergunta do slide 3. Use **só uma** |
| Quem ficou sem o V3 (CR02) | Mostra o próprio projeto rodando no começo da aula |
| CR02 "ainda não" | Faz a Parte 2 da recuperação na E6, se nada mais estiver aberto |
| Quem ainda deve fichas da BE-NP2a | Conversa em particular **antes**. Sem fichas: plano B, seção 2 |
| Autonomia: quem não tem fato anotado | É quem você observa hoje, na AT02 e na prova |

- [ ] Abrir de novo as páginas dos cinco *frameworks* (`../../Aula_014/Atividades/Roteiro_BE-NP2a.md`). Até agosto de 2027, versões e datas terão mudado. Atualize a tabela do Gabarito, seção 2.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O servidor da prova liga?** Copiar `AT04_SalaDeEsportes`, abrir o `.csproj`, **Ctrl + F5**. O navegador abre em `localhost:5080`.
- [ ] **Postman ou Insomnia abre sem conta?** Se nenhum dos dois abrir, use o `Pedidos.http` dentro do Visual Studio.
- [ ] **O Word abre o modelo?** Se não houver Word, imprima a `Folha_do_Parecer_AT02`.
- [ ] Fazer **você** a prova, com o cartão A. Leva uns 12 minutos.
- [ ] Combinar **onde** a turma copia o parecer e o comprovante: uma pasta da rede ou um pen drive.

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 4 | 1 por dupla | AT01 e AT02, com a lista P1 a P8 |
| Caderno, página 5 | 1 por aluno | AT03 |
| Caderno, páginas 6 e 7 | 1 por aluno | AT04: como ligar e entregar |
| Caderno, páginas 8 e 9 | 1 por aluno, conforme o caso | AT05 **ou** AT06 |
| Caderno, página 10 | Algumas | AT07, apoio, para a AT02 |
| Caderno, página 11 | 1 por aluno | Fechamento: você recolhe |
| `Kit_do_Parecer_da_Chuteira_AT01.pdf` | 1 por dupla, 2 folhas | Pode ser reaproveitado |
| `Folha_do_Parecer_AT02.pdf` | 1 por dupla que escreve à mão | Frente e verso |
| `Cartoes_do_Painel_AT03.pdf` | 1 jogo por 4 duplas; "E se..." só um jogo | Recortar |
| `Cartoes_da_Prova_AT04.pdf` | Metade de uma folha por aluno | Recortar. Vizinhos com letras diferentes. E e F ficam com você |
| `Folha_da_Prova_AT04.pdf` | 1 por aluno, **frente e verso**, e algumas a mais | A mais: para a recuperação |
| `Autoavaliacao_SA3.pdf` | 1 por aluno | Você recolhe |
| `Recuperacao_SA3.pdf` | Alguns de cada parte | Entregue só a parte da pessoa |
| Critérios, seções 3 a 8 | 1, para você | Listas, dúvidas e registro |

- [ ] Preparar para a turma um `.zip` com `Codigo_Fonte` e o `Modelo_de_Parecer_AT02.docx`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] As **respostas** estão nas anotações dos slides. Entregue o `Apresentacao.pdf` só **depois da aula**: os slides 9, 10, 31, 32, 33 e 38 mostram respostas.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Ligar o servidor da prova no computador do projetor e escrever `Docente` e o cartão A.
- [ ] Desenhar na lousa o mural do slide 21: quatro linhas, três colunas.
- [ ] Deixar à vista um relógio ou cronômetro. Hoje o tempo manda.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer a prova e ler o parecer de exemplo | 1 h 20 | 30 min |
| Conferir as páginas dos *frameworks* | 30 min | 30 min |
| Imprimir e recortar | 30 min | 15 min |
| Depois da aula: folhas da prova | cerca de 2 min por aluno | o mesmo |
| Depois da aula: pareceres | cerca de 5 min por dupla | o mesmo |
| Devolutiva individual | cerca de 3 min por aluno | o mesmo |

---

## 4. As ferramentas, passo a passo

### O modelo do parecer, no Word

1. Abrir `Modelo_de_Parecer_AT02.docx` e salvar com o nome da dupla: `Parecer_Nina_e_Rui.docx`.
2. As dicas em cinza, entre colchetes, são para **apagar e trocar**.
3. Na tabela, a **Tab** leva ao próximo espaço.
4. Na entrega, copiar o arquivo para a pasta combinada. Sem Word: a folha em papel tem as mesmas seis partes.

### O servidor da prova

**1. Ligar.** Copiar a pasta, abrir o `.csproj`, **Ctrl + F5**. A janela preta é o servidor:

<img src="img/janela_do_servidor.png" alt="A janela do servidor da prova: a hora, o código e cada pedido que chegou" width="520">

**2. Entrar.** O nome (1), o cartão (2), **Começar** (3).

<img src="../img/nav_entrada.png" alt="A página Sala de esportes, com três marcas: nome, cartão e Começar" width="380">

**3. Ver a lista.** São nove fichas. É aqui que a pessoa confere, com **F5**, se aconteceu o que ela queria.

<img src="../img/nav_lista.png" alt="A página com a lista dos nove materiais da sala de esportes" width="420">

**4. Fazer o pedido de exemplo**, em qualquer uma das três ferramentas:

<img src="../img/insomnia_ficha_1.png" alt="O Insomnia com GET em localhost:5080/api/materiais/1 e a resposta 200 OK" width="520">

**5. Um pedido com corpo.** Na missão 3 do cartão A, o corpo leva só a quantidade:

<img src="img/tela_missao_3.png" alt="O Insomnia com PATCH em /api/materiais/3, o corpo com a quantidade 4 e a resposta 200 OK com a ficha inteira" width="520">

**6. O comprovante.** Mostra o que foi pedido e o código. Ele **não explica nada**: de propósito.

<img src="img/nav_comprovante_cheio.png" alt="A página do comprovante com sete pedidos do cartão A, cada um com a hora, o corpo e o código" width="440">

> **O que o servidor faz por você:**
>
> - guarda o comprovante num arquivo, na pasta do projeto;
> - se a pessoa desligar, ligar e entrar com o **mesmo** nome e cartão, continua no mesmo arquivo;
> - se ela esquecer de escrever o nome, os pedidos feitos antes entram no arquivo quando ela clicar em **Começar**.

### O conferidor

Com todos os comprovantes numa pasta, num computador **seu**:

1. Copie `../Avaliacao/Conferir_Comprovantes.ps1` para o seu pen drive. **Não deixe cópia** no computador dos alunos: ele tem as respostas.
2. Abra o Terminal e escreva, trocando as duas pastas:

    `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_Comprovantes.ps1 -Pasta "E:\Comprovantes"`

Ele mostra uma linha por pessoa (os nomes são fictícios):

```text
Nome       Cartao M1  M2  M3  M4  M5  Pedidos
----       ------ --  --  --  --  --  -------
Bento Dias A       OK  OK  OK  OK  OK       5
Nina Souza A       OK  OK  OK  OK  OK       7
Lia Rocha  B       -   -   OK  OK  OK       7
Rui Prado  B       OK  OK  OK  OK  OK       7
Caio Nunes C       -   -   -   -   -        3
Teca Lima  C       OK  OK  OK  OK  OK       7
Vivi Alves D       OK  OK  OK  OK  OK       7
Davi Reis  E       OK  OK  OK  OK  OK       7
Iara Melo  F       OK  OK  OK  OK  OK       7



M1 filtrar, M2 criar, M3 trocar um pedaço, M4 apagar, M5 a ficha que não existe. O traço quer dizer: ainda não chegou certo.
```

**Como ler:** "OK", o pedido chegou certo pelo menos uma vez; "-", ainda não. Na linha da Lia, o filtro foi escrito errado, e a ficha nova ficou sem três campos. O Caio usou `PUT` pela metade. **O conferidor não lê a explicação** e não decide o critério.

> Se a escola bloquear o PowerShell, abra os comprovantes no Bloco de Notas. São cinco linhas por pessoa.

---

## 5. Passo a passo da aula

### E1 — A entrega da SA3 (10 min · slides 1 a 4)

1. **O caminho (1 min · slides 1 e 2).** Enquanto a turma senta, quem ficou sem o V3 liga o próprio projeto e mostra.
2. **Uma pergunta que ficou (4 min · slide 3).** O slide tem quatro perguntas, uma para cada frase do semáforo da Aula 17. Use **só** a que teve mais vermelhos: diga a cor do cartão dela (azul, verde, laranja ou cinza).
3. **O que eu vou olhar (3 min · slide 4).** São quatro perguntas simples. Diga em voz alta: "errou no meio? Conserte. Vale o que fica no fim". Sobraram 2 minutos? Use para formar duplas de quem veio sozinho.

### E2 — O parecer da chuteira (20 min · slides 5 a 10)

#### O docente explica — Três jeitos de recomendar (5 min · slides 5 e 6)

Leia as três frases do slide 5. "Em qual você gastaria o dinheiro do time?" No slide 6, conte nos dedos: fato, fonte, por isso. Faça o teste do **"e daí?"** com a turma.

#### Atividade 1 — O parecer da chuteira (AT01 · 15 min · slides 7 a 10)

| | |
|---|---|
| **O que vai ser ensinado** | Os três pedaços de uma razão; conferir um número na fonte |
| **Ferramenta** | `Kit_do_Parecer_da_Chuteira_AT01`: catálogo e parecer |
| **O que esperar do aluno** | Três defeitos achados e duas razões reescritas |

<img src="img/kit_parecer.png" alt="O parecer da chuteira, com as seis partes e três defeitos escondidos" width="300">

1. **Cacem (6 min · slide 8).** Diga só: "um está na tabela, dois estão nas razões".
2. **Consertem (5 min).** Quem terminou responde à pergunta 4: a recomendação mudou?
3. **Correção (4 min · slides 9 e 10).** A melhor pergunta do dia: "a Quadra Max continua ganhando. **Então por que consertar?**". Quem acha um número errado deixa de confiar em todos.

### E3 — O parecer da Horizonte (55 min · slides 11 a 17)

#### Atividade 2 — O parecer da Horizonte (AT02 · 55 min)

| | |
|---|---|
| **O que é avaliado** | BE-SA3-CR03 (comparação e razões) e CR04 (fontes) |
| **Ferramenta** | Word com o modelo, ou a folha; as fichas; internet só para conferir |
| **O que esperar do aluno** | Um nome, duas razões completas, sete ou mais dados com fonte |

**Orientação (5 min · slides 11 a 13).** Mostre as seis partes: são as mesmas do parecer da chuteira. Entregue o **Material Teórico**: a seção 4 tem um parecer inteiro, sobre jogos.

**Escrita (40 min · slide 14, projetado o tempo todo).**

| Minuto | O que fazer |
|---|---|
| 0 a 8 | Circule. Quem ainda não escreveu a primeira frase recebe a **AT07** |
| 8 a 20 | Olhe **só a tabela** de cada dupla: três nomes, os mesmos critérios, um número em cada dado |
| 20 | "Troquem quem escreve." Se precisar destravar, 2 minutos com o slide 15 |
| 20 a 32 | Leia **uma razão** de cada dupla. Diga só: "e daí?" ou "de onde veio?" |
| 32 a 40 | As fontes. "A pessoa que for ler consegue abrir esta página?" |

**A parte de cada pessoa (5 min · slide 16).** Sem combinar. Uma escreve na tela, e a outra, num papel.

**Trocar e conferir (5 min · slide 17).** Outra dupla marca P1 a P8. **Não recolha ainda:** o parecer pode ser corrigido até o fim do painel.

| Você vê | Faça |
|---|---|
| "É o melhor", "é moderno" | "Que linha da tabela mostra isso?" |
| Espaço vazio na tabela | "Procuraram onde? Escrevam 'não informado' e o número das páginas" |
| Uma pessoa escreve, a outra olha | "Quem está conferindo na ficha? Troquem" |
| Dupla que terminou no minuto 25 | "Achem um dado **contra** o de vocês e ponham no parecer" |
| Texto que não parece da dupla | "Me contem esta razão sem ler" |

**Está atrasado?** Corte o slide 15 e a troca entre duplas. **Não corte** a parte individual: ela ajuda a decidir o CR03 de cada pessoa.

### E4 — O painel (30 min · slides 18 a 23)

#### Atividade 3 — O painel (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Defender uma escolha em um minuto; ouvir; mudar por causa de um fato |
| **Ferramenta** | O parecer, os cartões de tema e os "E se..." |
| **O que esperar do aluno** | As duas pessoas falam; uma razão anotada de cada tema |

<img src="img/painel_temas.png" alt="Os quatro cartões de tema: Linguagem e equipe, Suporte, Windows, API em JSON" width="400">

1. **Regras e preparo (4 min · slides 18 a 20).** Um cartão de tema por dupla, com os quatro temas espalhados. Uma pessoa diz o fato e a fonte; a outra, o "por isso".
2. **Um minuto por dupla (16 min · slide 21).** Você é o **moderador**: dá a palavra, marca o tempo e escreve no mural. Não comente se a escolha é boa.
3. **Perguntas e "E se..." (7 min · slide 22).** Sorteie três cartões. Responde quem ainda não falou, com 30 segundos para pensar. As ideias esperadas estão no Gabarito, seção 4.
4. **Resumo (3 min · slide 23).** Duas frases suas sobre o que a turma concluiu. Um minuto para a última correção. **Recolha os pareceres.**

| Situação | O que fazer |
|---|---|
| Turma com mais de 16 duplas | 50 segundos por dupla. Ou dois painéis ao mesmo tempo, com um aluno marcando o tempo em um deles |
| Turma pequena | Dois minutos por dupla, com pergunta |
| Alguém não quer falar para a turma | Defende para você, na E6. Falar em público não é critério |
| Todos dizem o mesmo nome | "Quem tem uma razão que **ainda não apareceu**?" |
| Virou discussão entre duas duplas | "Os dois têm fonte? Então o caso decide. O que a Horizonte precisa?" |

**Intervalo (slide 24).** Entregue os cartões da prova na volta, com letras diferentes para vizinhos.

### E5 — A prova prática (50 min · slides 25 a 30)

#### Atividade 4 — A sala de esportes (AT04 · 50 min)

| | |
|---|---|
| **O que é avaliado** | BE-SA3-CR01: enviar os pedidos e explicar entrada, processamento, saída e código |
| **Ferramenta** | Postman, Insomnia ou `Pedidos.http`: a pessoa escolhe |
| **O que esperar do aluno** | Cinco pedidos certos no comprovante e cinco linhas na folha |

1. **Entra, faz, sai (1 min · slide 25).** "Guardou na lista" é o que ela **fez**. "201" é o que ela **contou**.
2. **Preparar juntos (4 min · slides 26 a 28).** Todos ligam, entram e fazem o pedido de exemplo. **Só comece a contar o tempo quando todos virem a bola de futsal.** Problema de máquina se resolve aqui.
3. **A prova (40 min · slide 29, projetado).**

| Minuto | O que fazer |
|---|---|
| 0 a 10 | Circule sem falar. Quem escreve a linha logo depois do pedido? Quem deixa para o fim? Lembre: "uma missão por vez" |
| 10 a 30 | Observe quem você ainda não anotou (autonomia). O que a pessoa faz com um 400? |
| 20 | Avise: metade do tempo |
| 30 em diante | Quem acabou entrega. Leia a folha **na hora**: linha curta? "O que mudou lá dentro?" |
| 35 | Avise: cinco minutos |

4. **Entregar (5 min · slide 30).** Comprovante na pasta combinada; folha e cartão na sua mão.

**Mediação ou resposta?**

| Pode dizer | É a resposta: anote a missão |
|---|---|
| "Leia a mensagem em voz alta" | "Usa o `PATCH`" |
| "O primeiro número é 4. De quem é a vez?" | "Falta o `/3` no fim" |
| "Quantas fichas voltaram? Era o que você queria?" | "O filtro se escreve `?esporte=`" |
| "Onde, no seu caderno, está a tabela de métodos?" | "Falta uma vírgula na linha 2" |

**Menos computadores do que pessoas?** Plano B, seção 4.

### E6 — Correção e caminhos (40 min · slides 31 a 38)

**1. A correção (10 min · slides 31 a 34).** Cada letra diz uma linha do seu cartão. Para em "Faz": "o que mudou na sala?". O slide 32, do `PUT` pela metade, é o mais importante: **voltou 200, e a ficha estragou**.

Enquanto a última pessoa entrega, rode o conferidor. Com ele e com as folhas que você já leu, separe quem vai para a AT05:

| Prioridade | Quem | Parte |
|---|---|---|
| 1ª | Faltam pedidos no comprovante | 1, cartão E ou F |
| 2ª | O CR02 está aberto desde a Aula 17 | 2 |
| 3ª | Os pedidos estão certos, e a folha está curta | Conversa de um a três minutos |
| 4ª | O parecer tem um "falta" em P1 a P8 | 3 ou 4 |

**2. Dois caminhos (30 min · slides 34 a 38).** Chame em particular.

#### Atividade 5 — Recuperação (AT05)

| | |
|---|---|
| **O que é avaliado** | Só o critério que ficou aberto |
| **Ferramenta** | A parte marcada da `Recuperacao_SA3` |
| **O que esperar do aluno** | O que faltava, refeito, e a explicação do que mudou |

Uma pessoa com dois critérios abertos faz **um** hoje: comece pelo CR02, porque a SA4 depende dele. O outro fica combinado. Não terminou? Escreva o combinado na folha, com data.

#### Atividade 6 — Por dentro do servidor (AT06)

| | |
|---|---|
| **O que vai ser ensinado** | Ler um servidor maior; criar um endereço que soma |
| **Ferramenta** | Uma **cópia** do projeto da prova, Visual Studio |
| **O que esperar do aluno** | `GET /api/total` devolve 61 |

É a ponte para a SA4. Passe por aqui uma vez, na metade. Os slides 37 e 38 são só para este grupo.

### E7 — Fechamento (20 min · slides 39 a 44)

1. **Autoavaliação (8 min · slide 39).** Silêncio. Só você lê. Recolha virada para baixo.
2. **O que eu vi (5 min · slide 40).** Um ponto forte e um ponto a treinar, **da turma**. A devolutiva de cada um é na Aula 19.
3. **As seis aulas (2 min · slide 41).** "O que você sabe explicar hoje que não sabia na Aula 13?"
4. **A SA4 (2 min · slide 42).** A próxima API é deles. Trazer o projeto da SA2 e a folha "As rotas da oficina".
5. **Sair (3 min · slides 43 e 44).** Semáforo na porta. Servidores desligados.

---

## 6. Registro depois da aula

- **Comprovantes:** guarde com você e **apague** os arquivos `Comprovante_` dos computadores do laboratório. Eles têm nomes.
- **CR01:** o conferidor mostra o "envia"; a folha mostra o "explica". Registre os dois (Critérios, seção 8).
- **CR03 e CR04:** leia os pareceres com a lista P1 a P8. Abra **uma** fonte de cada um. Quem ainda não explicou a escolha conversa com você na Aula 19.
- **CR05:** junte os fatos das Aulas 13 a 18 e dê o nível. Sem fatos, deixe em branco.
- **Recuperação:** quem você descobriu só agora recebe a parte dele na Aula 19, junto com a devolutiva.
- **`Devolutiva_Individual_SA3`:** uma por pessoa, pronta **antes** da Aula 19.
- **Semáforo:** conte os vermelhos. A Aula 19 começa pela frase que mais teve.
- **Tempos reais:** anote quanto duraram o parecer, o painel e a prova. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| "Já existe um servidor ligado neste endereço" | Outra janela preta, talvez de outra aula | Fechar a outra e ligar de novo |
| O Postman ou o Insomnia diz que não conseguiu conectar | O servidor está desligado | Olhar a janela preta. **Ctrl + F5** |
| O navegador não abre sozinho | Configuração do Visual Studio | Abrir `localhost:5080` à mão |
| A pessoa entrou com o cartão errado | — | Desligar, ligar e entrar com o certo. São dois arquivos: entregue o certo |
| A página do comprovante perdeu os pedidos antigos | O servidor foi ligado de novo | Normal: a página mostra desde a última vez. O **arquivo** tem tudo |
| Dois arquivos `Comprovante_` da mesma pessoa | Escreveu o nome de dois jeitos | Entregar os dois |
| 415, e o corpo parece certo | O tipo do corpo é *Text* | Escolher **JSON** |
| O conferidor não abre | A escola bloqueia o PowerShell | Ler no Bloco de Notas |
| O conferidor diz "-", e a pessoa jura que fez | Um valor do cartão saiu diferente | Abrir o comprovante e comparar o corpo com o cartão |
| O modelo do Word abre "protegido" | Arquivo da rede | **Habilitar Edição** |

**Sem internet:** só as fontes do parecer dependem dela. A dupla usa as fichas, e você confere as páginas depois. A prova funciona inteira.

**Sem computadores:** o parecer vai na folha, e o painel não muda. **A prova não dá para trocar por papel:** o critério pede enviar os pedidos. Ela passa para a próxima aula com computador.
