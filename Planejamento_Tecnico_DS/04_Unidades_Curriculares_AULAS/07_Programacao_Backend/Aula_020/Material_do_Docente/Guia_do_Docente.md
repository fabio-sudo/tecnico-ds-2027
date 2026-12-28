
# Guia do docente — tutorial para aplicar a Aula 20 (BE-A020) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_020.md`;
> - critérios, lista de verificação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_020.md`;
> - ficha das 16 aulas da SA4: `../../Aula_019/Avaliacao/Acompanhamento_SA4.md`;
> - plano B: `Plano_B/LEIA-ME.md`;
> - guias do Visual Studio e do Git, os mesmos de Lógica;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.** São capturas reais do Postman, **sem conta**, feitas em 28/12/2026. Nelas a porta é **5080**. Na sala, cada projeto tem a sua.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- antes do intervalo: "**uma: achou ou 404. Algumas: a lista, mesmo vazia**";
- depois do intervalo: "**teste o certo e teste o errado**".

**A mesma ideia aparece quatro vezes**, cada vez com mais autonomia: no álbum de papel, nas tiras de papel, no campeonato (com você) e na oficina (em dupla). Não há assunto novo depois do intervalo, além do filtro.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | Retomada | O pedido dos tornos; os três cartões de hoje | Conversa | Lembrar caminho e filtro |
| E2 | 20 | 6-10 | **Atividade 1** — O álbum de figurinhas | Pedir uma ou pedir algumas; 404 ou lista vazia | Papel | A regra completa |
| E3 | 30 | 11-17 | **Atividade 2** — O quebra-cabeça do método | O número do endereço; procurar um; 404 ou 200 | Kit de tiras | Seis tiras em ordem, e o caminho de três pedidos |
| E4 | 30 | 18-24 | **Atividade 3** — Os jogadores, Partes A e B | A lista e a busca, no código | **Visual Studio**, **Postman** | 200 no 3 e 404 no 99 |
| — | 15 | 25 | Intervalo | — | — | — |
| E5 | 25 | 26-32 | **Atividade 3** — Partes C e D | O filtro; guardar os pedidos | Visual Studio, Postman | Cinco pedidos no `.http` |
| E6 | 65 | 33-41 | **Atividade 4** — As ordens da oficina | O mesmo, em dupla, com a tabela de rotas | Visual Studio, Postman, **GitHub** | Três rotas prontas, com *commit* dos dois |
| E7 | 25 | 42-45 | **Atividade 5** — A outra dupla testa | Testar pelo combinado; dar um retorno que ajuda | Postman, papel | Oito pedidos conferidos e um bilhete |
| E8 | 15 | 46-50 | Fechamento | Dizer com clareza o que não deu | Papel | O semáforo e os filmes |

Soma: 15 + 20 + 30 + 30 + 25 + 65 + 25 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**Uma ou algumas?** É a pergunta da aula inteira.

<img src="../img/uma_ou_algumas.png" alt="Uma: o número no caminho; achou, 200; não achou, 404. Algumas: o filtro depois do ponto de interrogação; achou, 200 e a lista; não achou, 200 e a lista vazia" width="480">

**O método que procura uma**, com as seis peças da AT02:

<img src="../img/buscar_por_partes.png" alt="O método Buscar com seis marcas: o número no endereço, o ActionResult, o FirstOrDefault, o if, o NotFound e o Ok" width="520">

| A dúvida | Em uma frase |
|---|---|
| O que são as chaves em `"{id}"`? | Um lugar vago no endereço, com um nome. O método recebe com o **mesmo** nome |
| `null` é zero? | Não. É "nada", "ninguém". Uma caixa sem nada dentro |
| Por que `FirstOrDefault`, e não `First`? | Quando não acha, o `First` interrompe tudo com um erro: a pessoa recebe 500 |
| Para que serve `ActionResult<Jogador>`? | O método pode devolver um código ou um jogador. Só `Jogador` não deixa responder 404 |
| De onde vêm `NotFound()` e `Ok()`? | Do `ControllerBase`, por herança. É o presente prometido na Aula 19 |
| O que a interrogação faz em `Jogador?` | Avisa que pode vir `null`. Não muda o que o programa faz |

**O engano que ninguém vê.** Sem o `if`, o programa compila, o 3 funciona, e o 99 devolve **204**, sem corpo: "deu certo, e não há nada para mostrar". É por isso que a turma testa o errado também.

**Os dois 404.** Guarde esta pista: ela resolve quase todas as dúvidas do dia.

<img src="../img/dois_404.png" alt="404 sem corpo: ninguém atende esse endereço. 404 com corpo: o método atendeu e não achou" width="480">

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Dá para filtrar por duas coisas?" | "Dá: mais uma variável no método, e um `&` no endereço." | Se der tempo, como desafio |
| "Dá para o `azul` minúsculo funcionar?" | "Dá, com uma comparação que ignora maiúscula. Hoje, o combinado é escrever igual." | — |
| "Por que `aberta`, minúsculo, funciona no status?" | "Porque o status é um `enum`, e o *framework* converte sem ligar para maiúscula." | Material Teórico, seção 9 |
| "Se eu abrir uma ordem, ela fica guardada?" | "Ainda não. A cada pedido, o *controller* nasce de novo, com a lista do começo." | Aula 21 |
| "Por que não salvar no Postman?" | "Salvar lá pede conta. No `.http`, o pedido vai junto com o código." | Decisão da Aula 14 |
| "O que é `[HttpGet("{id:int}")]`, que vi na internet?" | "É mais exigente: `abc` nem chega ao método, e dá 404 no lugar de 400." | — |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar os fechamentos e o registro da Aula 19 e decidir:

| O que olhar | O que muda na Aula 20 |
|---|---|
| Semáforo da Aula 19: a frase com mais vermelhos | É a pergunta da abertura. O slide 3 tem as quatro: use **só uma** |
| A pergunta dos tornos: **um terço ou mais** errou | Use o slide 4 com calma (8 min) e tire o tempo da E2: a parte 1 da AT01 passa a ser feita em voz alta |
| Novos planos (Acompanhamento, folha 3) | Pergunte a cada dupla, na entrada: "aconteceu?" |
| **Um terço ou mais** das duplas sem o projeto no GitHub | **Rota alternativa:** 15 min de Git no começo da E6. A Parte B da AT04 (o filtro) passa para o começo da Aula 21 |
| Quem faltou | A dupla mostra o projeto em dois minutos. A pessoa clona durante a E6 e faz a AT03 com a AT07 ao lado |

- [ ] **Quem é a Pessoa 1 hoje?** Quem foi a **Pessoa 2** na Aula 19. Ela digita primeiro, na pasta que clonou.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O Postman abre sem conta?** É a mesma conferência da Aula 14. Não abre? Plano B, seção 1.
- [ ] **O botão "Enviar solicitação"** aparece em cima dos pedidos do arquivo `.http`, no Visual Studio? Nós **não** testamos este botão. Se funcionar, é um atalho para a Parte D da AT03.
- [ ] **O GitHub aceita `pull` e `push`?** Teste com a sua conta.
- [ ] Ensaiar com o relógio: a AT03 inteira (15 min para você) e a AT04 (20 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 3 | 1 por aluno | A lista e a AT01 |
| Caderno, página 4 | 1 por dupla | AT02 |
| Caderno, páginas 5 a 7 | 1 por aluno | AT03 |
| Caderno, páginas 8 a 10 | 1 por dupla | AT04 |
| Caderno, páginas 11 e 12 | 1 por dupla | AT05. A folha **troca de mãos**: vai com quem testa e volta para a dona |
| Caderno, página 13 | Algumas | AT06, para quem terminar antes |
| Caderno, página 14 | Algumas | AT07, apoio: no lugar das Partes B e C da AT03 |
| Caderno, página 15 | 1 por aluno | Fechamento: você recolhe |
| `Kit_do_Metodo_AT02.pdf` | 1 por dupla, 2 folhas | As tiras são recortadas. O tabuleiro fica inteiro |
| Critérios, seções 3 a 6 | 1, para você | A lista B, a recuperação e o registro |

<img src="img/kit_tiras.png" alt="A folha das nove tiras do kit, de A a I, para recortar" width="430">

- [ ] Preparar para a turma um `.zip` com a pasta `Codigo_Fonte`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: o `ApiDoCampeonato` aberto no Visual Studio, com o `TimesController` na tela, e o Postman aberto, sem conta.
- [ ] Escrever no quadro: "**uma: ______ ou ______. Algumas: ______, mesmo ______**". A turma completa no fim da E2.
- [ ] Deixar as folhas de fechamento da Aula 19 separadas para devolver.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT02 a AT04 e ensaiar | 1 h 45 min | 30 min |
| Ler os fechamentos da Aula 19 | cerca de 1 min por aluno | o mesmo |
| Conferir o laboratório (Postman, GitHub) | 15 min | 5 min |
| Imprimir e recortar os kits | 15 min | 5 min |
| Depois da aula: o registro e as peças pelo site | cerca de 3 min por dupla | o mesmo |

---

## 4. As ferramentas, passo a passo

### O Postman, sem conta

É o da Aula 14. Se aparecer a tela de entrada, procure a opção de **continuar sem conta**. Ninguém usa conta pessoal na escola.

**1. Pedir a lista.** Escolha o método (1), escreva o endereço com a **sua** porta (2) e clique em **Send** (3). O código (4) e o corpo (5) aparecem embaixo:

<img src="../img/postman_todos.png" alt="O Postman com as cinco marcas, mostrando os seis jogadores" width="470">

**2. Pedir um.** Só muda o fim do endereço. Repare: o corpo começa com `{`, e não com `[`.

<img src="img/postman_o_3.png" alt="O pedido /api/jogadores/3, com 200 e a jogadora Duda" width="440">

**3. Pedir um que não existe.** 404, **com** corpo: foi o `NotFound()` do método.

<img src="img/postman_o_99.png" alt="O pedido /api/jogadores/99, com 404 e o corpo Not Found" width="440">

**4. Errar o endereço.** 404, **sem** corpo: ninguém atende.

<img src="img/postman_endereco_errado.png" alt="O pedido /api/jogador/3, com 404 e o corpo vazio" width="440">

**5. Pedir uma letra.** 400: o *framework* recusou antes de chamar o método. A linha que interessa está dentro de `errors`.

<img src="img/postman_abc.png" alt="O pedido /api/jogadores/abc, com 400 e a mensagem de que o valor abc não é válido" width="440">

**6. Filtrar.** Quando você escreve o `?` no endereço, o Postman preenche a tabela **Params** sozinho. Os dois jeitos servem.

<img src="img/postman_do_azul.png" alt="O pedido com time=Azul, com 200 e dois jogadores" width="440">

**7. Filtrar um time que não existe.** 200 e `[]`:

<img src="img/postman_do_amarelo.png" alt="O pedido com time=Amarelo, com 200 e uma lista vazia" width="440">

### As duas telas de quem errou

São as que mais aparecem na sala. Se sobrar tempo, provoque as duas no projetor.

**Esqueceu o `if`:** 204, sem nada embaixo.

<img src="img/postman_sem_o_if.png" alt="O pedido /api/jogadores/99 sem o if no código, com 204 No Content" width="440">

**Usou `First`:** 500, com um texto enorme. Só a primeira linha interessa: *Sequence contains no matching element*, a lista não tem ninguém que combine.

<img src="img/postman_first.png" alt="O pedido /api/jogadores/99 com First no código, com 500 e a mensagem Sequence contains no matching element" width="440">

### O arquivo `.http`

Está no projeto desde a Aula 19. No Gerenciador de Soluções, abra `ApiDoCampeonato.http`. A primeira linha guarda a porta; cada pedido começa com `###`. O modelo pronto está no Gabarito, em `Codigo/AT03_ApiDoCampeonato`.

---

## 5. Passo a passo da aula

### E1 — Retomada (15 min · slides 1 a 5)

1. **O caminho de hoje (1 min · slides 1 e 2).**
2. **Uma pergunta que ficou (4 min · slide 3).** Diga a **cor** da frase com mais vermelhos na Aula 19. Um minuto em dupla, uma resposta em voz alta. Aproveite para devolver os fechamentos.
3. **Só os tornos (4 min · slide 4).** Mãos para cada letra. Uma pessoa por letra explica. A resposta é a **B**. Se muita gente foi na A, diga: "daqui a dez minutos, isso vai ficar claro".
4. **Os cartões de hoje (3 min · slide 5).** Mostre a `ROTAS.md` de uma dupla, com licença dela. Três linhas dizem "combinada". No fim da aula, dizem "pronta".
5. **As duplas (3 min).** Quem foi a Pessoa 2 é a Pessoa 1. Sentam juntas. "O novo plano da Aula 19 aconteceu?"

### E2 — O álbum (20 min · slides 6 a 10)

#### Atividade 1 — O álbum de figurinhas (AT01 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Pedir uma é diferente de pedir algumas; quando é 404 e quando é 200 com lista vazia |
| **Ferramenta** | Papel e caneta |
| **O que esperar do aluno** | Cinco respostas em português; cinco pedidos com código e corpo |

1. **Sozinho (5 min · slide 7).** Em português mesmo: "tenho, é a Duda". Sem falar de código.
2. **Em dupla (8 min · slide 8).** Agora quem responde é a API. Circule e **conte** as duplas que puseram 404 no Amarelo. Escreva o número no quadro. Não corrija.
3. **A turma (7 min · slides 9 e 10).** Peça que uma dupla de cada lado defenda a sua resposta. A frase que resolve: "**quais do Amarelo você tem? Nenhuma. Isso é uma resposta?**". Só então projete o slide 9. A turma completa a frase do quadro.

### E3 — O quebra-cabeça (30 min · slides 11 a 17)

#### Atividade 2 — O quebra-cabeça do método (AT02 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | O número que vem no endereço; procurar um que pode não existir; responder 404 ou 200 |
| **Ferramenta** | `Kit_do_Metodo_AT02`, tesoura, o álbum da AT01 |
| **O que esperar do aluno** | Seis tiras em ordem, três de fora com o motivo, o caminho de três pedidos |

1. **As peças novas (8 min · slides 12 a 14).** Uma ideia por slide: o número chega ao método; `FirstOrDefault` e `null`; a interrogação. Mais uma frase sobre `ActionResult`: "o método pode devolver um jogador **ou** um código".
2. **Montar (9 min · slide 15, projetado).** Quem lê em voz alta acerta mais. Circule:

| Você vê | Pergunte |
|---|---|
| A tira B no lugar 1 | "Que endereço esta etiqueta atende? Leia letra por letra" |
| A tira I no lugar 4 | "Então, quem vai para o `NotFound`: quem existe ou quem não existe?" |
| A tira E no lugar 6 | "Pediram um ou pediram todos?" |
| A tira A antes da C | "Já conferiu se achou alguém?" |

3. **O caminho (8 min · slide 16).** É o teste de mesa da Aula 8 de Lógica. Cada pessoa da dupla segue um pedido com o dedo e a outra confere. O palpite do item 3 fica **sem resposta** até a AT03.
4. **A turma (5 min · slide 17).** Só agora projete o método montado. Uma pessoa lê tudo em português.

**O tabuleiro montado fica na mesa.** É a cola da próxima atividade.

### E4 — Os jogadores, antes do intervalo (30 min · slides 18 a 24)

#### Atividade 3 — Os jogadores do campeonato (AT03 · 30 + 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | A lista, a busca e o filtro no *controller*; guardar os pedidos no projeto |
| **Ferramenta** | Visual Studio 2026; Postman, sem conta; a pasta `AT03_ParaCopiar` |
| **O que esperar do aluno** | O palpite antes do teste; 200 no 3 e 404 no 99; cinco pedidos no `.http` |

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 12 min | A · slides 19 e 20 | É a Aula 19 de novo: deixe a turma fazer quase sozinha. Seis jogadores no Postman |
| 12 a 20 min | B, o código · slide 21 | Copiam do tabuleiro. Projete o slide só para conferir |
| 20 a 25 min | B, os quatro pedidos · slides 22 e 23 | O palpite **escrito**. Depois: "os dois 404 são iguais?" |
| 25 a 30 min | O experimento sem o `if` · slide 24 | Todos veem o 204. Todos **tiram as barras** antes de sair |

- **Quem não tem o projeto da Aula 19** copia a pasta `AT03_ApiDoCampeonato`. Não perca tempo recriando.
- **Quem travou aos 20 minutos** passa para a AT07, no lugar das Partes B e C.
- **A pergunta do intervalo:** "o servidor não reclamou de nada, e a resposta estava errada. Quem descobriu?". Quem testou o errado.

**Intervalo (slide 25).** Entregue o `Material_Teorico.pdf` e, a quem precisar, a AT07.

### E5 — O filtro, depois do intervalo (25 min · slides 26 a 32)

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 5 min | C, a surpresa · slides 26 e 27 | Voto **antes** de enviar. Voltam seis, e a API não avisa |
| 5 a 15 min | C, o código e os cinco pedidos · slides 28 a 30 | **Um** `[HttpGet]` só. O corpo, e não só o código |
| 15 a 25 min | D · slides 31 e 32 | Cinco pedidos com o esperado no `###` |

- **O engano mais comum:** escrever um segundo `[HttpGet]` para o filtro. Compila, e dá 500 com `AmbiguousMatchException`. A mensagem é comprida; a palavra "ambiguous" conta tudo.
- **`tme=Azul` devolve todos.** É a hora de dizer: "200 não quer dizer que está certo. Quer dizer que o servidor conseguiu responder".
- **Antes de seguir,** pergunte: "quem tem 200 no 3 e 404 no 99?". Menos de dois terços? Refaça a Parte B no projetor, com a turma ditando, e corte a Parte D.

### E6 — As ordens da oficina (65 min · slides 33 a 41)

#### Atividade 4 — As ordens da oficina (AT04 · 65 min)

| | |
|---|---|
| **O que vai ser ensinado** | Cumprir a tabela de rotas; filtrar por um `enum`; trabalhar em revezamento |
| **Ferramenta** | O projeto da dupla, a pasta `AT04_ParaCopiar`, Postman, GitHub |
| **O que esperar do aluno** | Três rotas prontas, seis pedidos no `.http`, *commit* das duas pessoas |

<img src="../img/revezamento.png" alt="O revezamento das partes A, B e C, com quem digita, quem dita e quando fazer pull e push" width="480">

1. **Combinar (5 min · slide 34).** O quadro vem antes do código: dois cartões em FAZENDO.
2. **Parte A (24 min · slides 35 a 37), no computador da Pessoa 1.** Comece por "que endereço está na tabela?". O ponto de atenção é o nome `numero` nos **três** lugares (slide 36). A 12 aparece assim:

<img src="img/postman_ordem_12.png" alt="O pedido /api/ordens/12, com 200 e a ordem da PRENSA-11" width="440">

3. **Parte B (16 min · slides 38 e 39), no computador da Pessoa 2.** Sem o `git pull`, não há `OrdensController`: é o jeito de descobrir quem esqueceu. No filtro, muita gente escreve `string? status`, copiando da AT03, e recebe `CS0019`. Pergunte: "de que tipo é o `Status` da ordem?".

<img src="img/postman_abertas.png" alt="O pedido com status=Aberta, com 200 e as ordens abertas" width="440">

<img src="img/postman_banana.png" alt="O pedido com status=Banana, com 400 e a mensagem de que o valor não é válido" width="440">

4. **Lista vazia ou 400? (slide 39).** Pare a turma por dois minutos. "A API sabe que times podem existir? E que status?"
5. **Parte C (14 min · slides 40 e 41).** Dois computadores, dois arquivos. **Observe quem trabalha.** O primeiro `rejected` da sala é um presente: pare e mostre o slide 41.
6. **Parte D (6 min).** Seis pedidos no outro computador. Um 404 e um 400 são o **esperado**: explique isso antes, ou alguém vai "consertar" a API.

| Quando | Se a dupla ainda está... | Faça |
|---|---|---|
| 20 min | sem a lista das ordens | Sente com ela. Compare com o `JogadoresController`, linha por linha |
| 35 min | sem o 404 na 99 | Entregue a pasta `ApiDaOficina_depois_da_Parte_A` (plano B, seção 2) |
| 50 min | sem o filtro | O filtro vira o novo plano. Façam a Parte C com o que existe |

**Terminaram antes?** AT06, só os tornos. Primeiro a `ROTAS.md`, depois o código.

### E7 — A outra dupla testa (25 min · slides 42 a 45)

#### Atividade 5 — A outra dupla testa (AT05 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Testar pelo combinado, e não pelo código; dar um retorno que ajuda |
| **Ferramenta** | O computador da outra dupla, com a API ligada; Postman; caderno |
| **O que esperar do aluno** | Oito pedidos com o esperado escrito antes; um bilhete; a lista B1 a B6 |

1. **Trocar (2 min).** Decida os pares de duplas **antes**. A dona da API deixa tudo ligado e **vai testar** a da outra. Número ímpar: rodízio de três.
2. **Testar (12 min · slide 43).** Os oito códigos escritos primeiro. Quem testa **não abre** o código. Quem é dona **não explica**.
3. **O bilhete e a volta (8 min · slide 44).** O pedido, o que veio, o que era esperado. E uma coisa que funciona bem. Quem recebe lê, testa e corrige.
4. **A lista (3 min · slide 45).** B1 a B6. Passe nas mesas e peça a cada dupla: "**me mostrem a 99**".

> **Tem de haver uma API ligada em cada mesa.** Uma dupla não terminou? Ela testa a dos outros, e a API dela é testada com o que existe: os pedidos que faltam viram o novo plano.

### E8 — Fechamento (15 min · slides 46 a 50)

1. **O que já funciona (2 min · slide 46).** Quatro das oito rotas estão prontas.
2. **Um "não achei" bem dito (3 min · slide 47).** O 204 da AT03 é como o colega que diz "está tudo certo" quando não está. Ouça duas situações.
3. **A próxima aula (2 min · slide 48).** O `POST`. O `pull` nos dois computadores, agora.
4. **Antes de sair (8 min · slides 49 e 50).** Fechamento individual, 5 minutos. Servidores desligados. Conta do GitHub fechada (Guia do Git, seção 27).

---

## 6. Registro depois da aula

- **A lista B1 a B6:** passe para o registro (Critérios, seção 6) e para o `Acompanhamento_SA4`, folha 2, linha "As ordens: listar, filtrar, buscar".
- **Autogestão (BE-SA4-CR08):** dois ou três fatos na folha 1. Olhe primeiro quem você ainda não observou. **Sem nível hoje.**
- **Novos planos:** folha 3. A Aula 21 precisa da lista e da busca funcionando.
- **Fechamento:** conte os vermelhos por frase e quantos acertaram **as duas** respostas dos filmes.
- **Quem faltou:** faz a AT03, com a AT07 ao lado, antes da Aula 21. A dupla mostra as três rotas no começo.
- **Tempos reais:** anote quanto duraram a AT02, a Parte A da AT04 e a AT05. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Postman pede conta | A tela de entrada | Continuar sem conta. Não deu? Plano B, seção 1 |
| `Could not send request` ou `ECONNREFUSED` | A API está desligada, ou a porta é outra | Olhar a janela preta |
| Mudou o código, e a resposta é a de antes | A janela preta antiga continua aberta | Fechar e executar de novo |
| "O arquivo é bloqueado por" | Compilou com o servidor ligado | Fechar a janela preta |
| `address already in use` | Dois projetos do material, na 5080 | Fechar o outro |
| 404 **sem** corpo | O endereço | Comparar letra por letra: `jogadores`, com `es` |
| 404 **com** corpo em tudo | O nome entre as chaves é outro | O mesmo nome na etiqueta e no método |
| `git pull` diz `not a git repository` | O Terminal está em outra pasta | Entrar na pasta que tem o `.csproj` |
| O `push` pede entrada, ou vai para outra conta | Ficou guardada a conta de quem usou antes | Guia do Git, seção 27 |
| O `git pull` abre um editor | Faltou o `--no-edit` | Salvar e fechar |

**Sem internet:** só o `pull` e o `push` param. Plano B, seção 3.

**Sem computadores:** as AT01 e AT02 são em papel, e ocupam 50 minutos. A AT03 pode ser feita no projetor, com uma pessoa por vez no teclado. As tabelas de palpite continuam individuais. A AT04 passa para a próxima aula com computador.

**Ainda não testado:** o tempo com uma turma real; o botão "Enviar solicitação" do arquivo `.http`; o Visual Studio Community; a rede da escola; o `pull` e o `push` desta aula pelo **site** do GitHub (testamos com uma pasta no lugar da nuvem).
