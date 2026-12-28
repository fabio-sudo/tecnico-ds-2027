
# Guia do docente — tutorial para aplicar a Aula 21 (BE-A021) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_021.md`;
> - critérios, lista de verificação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_021.md`;
> - ficha das 16 aulas da SA4: `../../Aula_019/Avaliacao/Acompanhamento_SA4.md`;
> - plano B: `Plano_B/LEIA-ME.md`;
> - guias do Visual Studio e do Git, os mesmos de Lógica;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (46 slides).
>
> **Sobre as telas.** São capturas reais do Postman, **sem conta**, feitas em 28/12/2026. Nelas a porta é **5080**. Na sala, cada projeto tem a sua.

---

## 1. A sequência didática da aula

**Duas frases para repetir o dia todo:**

- "**peça só o que a pessoa sabe; o resto é com a API**";
- "**certo: 201 e guardou. Errado: 400 e nada mudou**".

**A mesma ideia aparece quatro vezes**, cada vez com mais autonomia: na tela de um jogo, no balcão de papel, no campeonato (com você) e na oficina (em dupla).

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | Retomada | Os filmes; o cartão de hoje | Conversa | Lembrar 404 e lista vazia |
| E2 | 20 | 6-10 | **Atividade 1** — A tela do personagem | O que a pessoa informa e o que o sistema decide | Papel | O formulário da oficina, com dois campos |
| E3 | 30 | 11-16 | **Atividade 2** — O balcão de inscrições | Conferir, guardar e responder; o caderno único | Kit do Balcão | Oito respostas e quatro linhas novas |
| E4 | 35 | 17-24 | **Atividade 3** — A inscrição, Partes A e B | O `POST` e o `static` | **Visual Studio**, **Postman** | 201, e a Nina na lista |
| — | 15 | 25 | Intervalo | — | — | — |
| E5 | 25 | 26-30 | **Atividade 3** — Partes C e D | A regra e a mensagem em cima do dado | Visual Studio, Postman | 400 com o aviso; três pedidos no `.http` |
| E6 | 60 | 31-37 | **Atividade 4** — Abrir uma ordem | O mesmo, em dupla, com a tabela de rotas | Visual Studio, Postman, **GitHub** | A ordem 16 na lista, e o 400 em português |
| E7 | 25 | 38-41 | **Atividade 5** — A outra dupla tenta enganar | Testar o errado de propósito | Postman, papel | Oito pedidos, e o furo encontrado |
| E8 | 15 | 42-46 | Fechamento | Um "não" que ajuda | Papel | O semáforo e o filme sem título |

Soma: 15 + 20 + 30 + 35 + 25 + 60 + 25 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O formulário e a ficha.** São duas classes. O formulário (`NovoJogador`) tem o que a pessoa sabe. A ficha (`Jogador`) tem tudo.

<img src="../img/formulario_e_ficha.png" alt="NovoJogador com três dados, a API que dá o número e põe zero gols, e Jogador com cinco dados" width="480">

**O método que cria**, com as seis peças do balcão:

<img src="../img/inscrever_por_partes.png" alt="O método Inscrever com seis marcas: HttpPost, o formulário, o jogador que nasce, o Add, a senha e o Created" width="520">

| A dúvida | Em uma frase |
|---|---|
| O que é DTO? | Uma classe só com dados, feita para viajar. É o nosso formulário. A palavra é da Aula 11 |
| Por que não receber o `Jogador` direto? | A pessoa escolheria o número e os gols. Testamos: a Rita entrou com o número 1 e 50 gols |
| Por que `set` sem `private`? | Quem enche o formulário é o .NET, de fora da classe. Com `private set`, tudo chega vazio |
| O que o `static` faz? | Deixa uma lista só para todos os pedidos. Sem ele, cada pedido tem um *controller* novo, com a lista do começo |
| Quem confere o `[Required]`? | O `[ApiController]`, antes de chamar o método. Por isso não há `if` |
| Para que serve o `Location`? | Diz onde mora o que nasceu |

**O engano que ninguém vê.** Sem o `static`, o `POST` responde **201**, com o jogador e o número 7. Está tudo bonito, e ninguém foi guardado. A turma passa por isso de propósito, na Parte B da AT03.

<img src="../img/dois_cadernos.png" alt="Sem static, cada atendente leva o próprio caderno; com static, o caderno fica no balcão" width="480">

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "Desliguei, e a Nina sumiu. É assim mesmo?" | "É. O `static` guarda na memória. Para ficar de verdade, precisa de um banco de dados." | Aula 32 |
| "Duas pessoas ao mesmo tempo não pegam o mesmo número?" | "Pode acontecer. Por isso esta lista é provisória. O banco de dados resolve." | Aula 32 |
| "Por que não usar o tamanho da lista mais um?" | "No campeonato, funciona até alguém apagar um jogador. Na oficina, nem hoje: daria 9, e a ordem 9 já existe." | Aula 22, no `DELETE` |
| "A PRENSA-99 não existe, e a API aceitou!" | "Certo. A regra vê se o dado veio, e não se faz sentido. Escreva no quadro." | Aula 23 |
| "Vi `CreatedAtAction` na internet." | "Faz o mesmo 201. Está no Material Teórico, seção 14." | — |
| "Dá para limitar o tamanho do texto?" | "Dá, com outra regra do mesmo tipo. Hoje bastam duas." | Se der tempo, como desafio |

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar os fechamentos e o registro da Aula 20 e decidir:

| O que olhar | O que muda na Aula 21 |
|---|---|
| Semáforo da Aula 20: a frase com mais vermelhos | É a pergunta da abertura. O slide 3 tem as quatro: use **só uma** |
| A pergunta dos filmes: **um terço ou mais** errou a segunda | Leve o álbum da Aula 20 por 5 min, na E1, no lugar dos slides 4 e 5 |
| **Um terço ou mais** das duplas sem a busca e o 404 (B2) | **Rota alternativa:** 15 min de busca com todos juntos, no começo. Tire da E7: a AT05 fica com cinco pedidos (plano B, seção 5) |
| Duplas sem o filtro, ou com os papéis da Parte C por fazer | É o primeiro cartão da dupla na E6, antes da Parte A |
| Quem estava nos níveis 1 ou 2 de autonomia (BE-SA3-CR05) | Hoje é o último dia desta observação |
| Quem faltou | A dupla mostra as três rotas em dois minutos. A pessoa faz a AT07 no lugar da Parte A da AT03 |

- [ ] **Quem é a Pessoa 1 hoje?** Quem foi a **Pessoa 2** na Aula 20.

### Um dia antes, num computador do laboratório (PEN-05)

- [ ] **O Postman abre sem conta?** Hoje ele faz mais falta: o navegador só faz `GET`. Não abre? Plano B, seção 1.
- [ ] **O botão "Enviar solicitação"** aparece em cima dos pedidos do arquivo `.http`? Nós **não** testamos este botão. Se funcionar, é um atalho para a AT05.
- [ ] **O GitHub aceita `pull` e `push`?** Teste com a sua conta.
- [ ] Ensaiar com o relógio: a AT03 inteira (15 min para você) e a AT04 (15 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 a 3 | 1 por aluno | A lista e a AT01 |
| Caderno, páginas 4 e 5 | 1 por grupo de quatro | AT02 |
| Caderno, páginas 6 a 9 | 1 por aluno | AT03 |
| Caderno, páginas 10 a 13 | 1 por dupla | AT04 |
| Caderno, páginas 14 e 15 | 1 por dupla | AT05. A folha **troca de mãos**: vai com quem testa e volta para a dona |
| Caderno, página 16 | Algumas | AT06, para quem terminar antes |
| Caderno, página 17 | Algumas | AT07, apoio: no lugar da Parte A e do começo da B da AT03 |
| Caderno, página 18 | 1 por aluno | Fechamento: você recolhe |
| `Kit_do_Balcao_AT02.pdf` | 1 por grupo, 3 folhas | Os cartões e as folhas da rodada 1 são recortados |
| Critérios, seções 3 a 6 | 1, para você | A lista C, a recuperação e o registro |

<img src="img/kit_cartoes.png" alt="A folha dos oito cartões do kit, para recortar" width="330">

- [ ] Preparar para a turma um `.zip` com a pasta `Codigo_Fonte`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: o `ApiDoCampeonato` aberto no Visual Studio e o Postman aberto, sem conta.
- [ ] Um balcão por grupo: duas mesas, os cartões virados para baixo, em ordem.
- [ ] Escrever no quadro: "**certo: ______ e guardou. Errado: ______ e ______**". A turma completa no fim da E3.
- [ ] Deixar as folhas de fechamento da Aula 20 separadas para devolver.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT02 a AT04 e ensaiar | 1 h 45 min | 30 min |
| Ler os fechamentos da Aula 20 | cerca de 1 min por aluno | o mesmo |
| Conferir o laboratório (Postman, GitHub) | 15 min | 5 min |
| Imprimir e recortar os kits | 20 min | 5 min |
| Depois da aula: o registro e as peças pelo site | cerca de 3 min por dupla | o mesmo |

---

## 4. As ferramentas, passo a passo

### O Postman, sem conta: um pedido com corpo

É o mesmo das Aulas 14 e 20. A novidade é a aba **Body**.

**1. Montar o pedido.** `POST` (1), o endereço com a **sua** porta (2), a aba **Body** (3), **raw** (4) e **JSON** no lugar de *Text* (5). Escreva o corpo e clique em **Send** (6).

<img src="../img/postman_post.png" alt="O Postman com seis marcas: POST, endereço, Body, raw, JSON e Send" width="470">

**2. Deu certo.** 201, e o corpo volta com o número que a API deu:

<img src="img/postman_201.png" alt="O pedido POST com 201 Created e a Nina com o id 7" width="440">

**3. O endereço do que nasceu.** Na resposta, abra a aba **Headers** e procure `Location`:

<img src="../img/postman_location.png" alt="A aba Headers da resposta, com Location igual a /api/jogadores/7" width="440">

**4. Esqueceu de trocar *Text* por *JSON*.** É o engano da vez: 415.

<img src="img/postman_415.png" alt="O mesmo pedido com o corpo em Text, e a resposta 415 Unsupported Media Type" width="440">

### As telas da Parte B: a lista que esquece

Depois do 201, peça o 7. **404**: a Nina sumiu.

<img src="img/postman_o_7_sumiu.png" alt="O pedido GET /api/jogadores/7 com 404, logo depois do 201" width="440">

### As telas da Parte C: a regra

**Antes da regra:** sem o nome, **201**, e o nome fica vazio. Existe agora uma pessoa sem nome.

<img src="img/postman_sem_nome_passou.png" alt="O corpo sem o nome, com 201 e o nome vazio" width="440">

**Depois da regra:** 400, com o aviso dentro de `errors`.

<img src="img/postman_sem_nome_400.png" alt="O corpo sem o nome, com 400 e o aviso Escreva o nome do jogador" width="440">

**Corpo vazio:** os três avisos de uma vez. A pessoa conserta tudo numa só tentativa.

<img src="img/postman_chaves_vazias.png" alt="O corpo com chaves vazias, com 400 e os três avisos" width="440">

**Falta uma vírgula:** o aviso vem em inglês, porque o .NET nem conseguiu ler. O próprio Postman sublinha o lugar de vermelho. `LineNumber: 2` conta a partir do zero: é a **terceira** linha.

<img src="img/postman_sem_virgula.png" alt="O corpo sem a vírgula, com 400 e a mensagem is invalid after a value" width="440">

### Se alguém perguntar por que não receber o Jogador direto

Mostre as duas telas. À pergunta "quem escolheu o número 1 e os 50 gols?", a turma responde sozinha.

**Com o formulário:** o que veio a mais é ignorado.

<img src="img/postman_esperta.png" alt="A Rita mandou id 1 e 50 gols, e recebeu id 7 e zero gols" width="440">

**Com o `Jogador` direto:** a pessoa manda na ficha.

<img src="img/postman_recebe_jogador.png" alt="Recebendo o Jogador direto, a Rita entrou com id 1 e 50 gols" width="440">

### O arquivo `.http`

É o da Aula 20. O `POST` tem duas novidades: a linha `Content-Type: application/json`, logo embaixo do endereço, e **uma linha em branco** antes do corpo. O modelo pronto está no Gabarito, em `Codigo/AT03_ApiDoCampeonato`.

---

## 5. Passo a passo da aula

### E1 — Retomada (15 min · slides 1 a 5)

1. **O caminho de hoje (1 min · slides 1 e 2).**
2. **Uma pergunta que ficou (4 min · slide 3).** Diga a **cor** da frase com mais vermelhos na Aula 20. Um minuto em dupla, uma resposta em voz alta. Devolva os fechamentos.
3. **Os filmes (4 min · slide 4).** Mãos para cada opção. Uma pessoa por opção explica. A resposta é **404 e 200**.
4. **O cartão de hoje (2 min · slide 5).** Deixe no ar: "por que o operador não manda o número da ordem?".
5. **As duplas (4 min).** Quem foi a Pessoa 2 é a Pessoa 1. "O cartão que você escreveu na Aula 20 aconteceu?"

### E2 — O personagem (20 min · slides 6 a 10)

#### Atividade 1 — A tela do personagem (AT01 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | O que a pessoa informa, o que o sistema decide e o que acontece quando falta um dado |
| **Ferramenta** | Papel e caneta |
| **O que esperar do aluno** | Seis dados separados; três formulários julgados; o formulário da oficina, com dois campos |

1. **Sozinho (5 min · slide 7).** Quem joga conhece bem esta tela. A pergunta que destrava: "**de onde veio este valor?**".
2. **Os três formulários (4 min · slide 8).** O do Zeca, com nível 99, divide a sala. Recusar ou ignorar? As duas escolhas existem. A nossa API vai ignorar.
3. **A oficina (4 min · slide 9).** O operador está ao lado da prensa parada. Ele sabe qual é a máquina e o que ela tem. Não sabe o número da ordem.
4. **A turma (7 min · slide 10).** Só agora projete o formulário e a ficha. Aqui nasce a primeira frase do dia. Diga uma vez a palavra **DTO** e siga com "formulário".

### E3 — O balcão (30 min · slides 11 a 16)

#### Atividade 2 — O balcão de inscrições (AT02 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir antes de guardar; responder 201, 400 ou 415; por que a lista fica no balcão |
| **Ferramenta** | `Kit_do_Balcao_AT02`: oito cartões, a conferência, duas folhas e o caderno |
| **O que esperar do aluno** | Na rodada 1, dois jogadores com o número 7. Na rodada 2, oito respostas certas |

<img src="img/kit_conferencia.png" alt="A folha de conferência do kit, com as cinco perguntas, e as duas folhas da rodada 1" width="360">

1. **Montar (5 min · slide 11).** Quatro papéis: **cliente**, que entrega o cartão; **quem atende**; **quem confere** a folha em voz alta; **quem anota** no caderno de atividades. A cada cartão, todos giram um lugar. Em trio, quem atende também confere.
2. **Rodada 1 (6 min · slide 12).** Só os cartões 1 e 2, cada atendente com a **sua** folha. A pergunta "quem está inscrito?" vai para um terceiro atendente, que não sabe de nada. Deixe reclamarem.
3. **O caderno único (dentro das rodadas · slide 13).** "O que vocês mudariam no balcão?" A turma pede um caderno só. Entregue o caderno do balcão.
4. **Rodada 2 (11 min · slide 14, projetado).** Circule:

| Você vê | Pergunte |
|---|---|
| O cartão 3 foi para o caderno, sem o time | "Em que passo da conferência ele parou?" |
| O cartão 5 entrou com 50 gols | "Quem decide os gols: a pessoa ou a API?" |
| O cartão 6 foi aceito "porque dá para entender" | "O que diz o passo 1 da folha?" |
| O cartão 8 foi recusado, por ser repetido | "Que passo manda olhar se já existe?" |
| A senha andou num cartão recusado | "Nada mudou quer dizer nada mesmo" |

5. **A turma (8 min · slides 15 e 16).** Quantas linhas novas? **Quatro.** A turma completa a frase do quadro.

**O caderno do balcão fica na mesa.** O método da AT03 é ele, em C\#.

### E4 — A inscrição, antes do intervalo (35 min · slides 17 a 24)

#### Atividade 3 — A inscrição no campeonato (AT03 · 35 + 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | O formulário, o método que cria, o `static` e a regra em cima do dado |
| **Ferramenta** | Visual Studio 2026; Postman, sem conta; o `ApiDoCampeonato` da Aula 20 |
| **O que esperar do aluno** | 201, e a Nina na lista; 400 com a mensagem; três pedidos no `.http` |

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 6 min | A, o formulário · slide 18 | Três dados, sem `private` e sem acento. O arquivo na pasta `Modelos` |
| 6 a 14 min | A, o método · slides 19 e 20 | Tentam primeiro; o slide 20 só depois |
| 14 a 20 min | A, o pedido · slides 21 e 22 | Todos com 201. O engano da vez é o *Text* |
| 20 a 26 min | B, cadê a Nina? · slide 23 | **O silêncio é seu amigo.** Deixe descobrirem |
| 26 a 35 min | B, o `static` · slide 24 | Nos **dois** campos. Depois, desligar e ligar |

- **Não ponha o `static` antes da hora.** Se alguém já sabe, peça que guarde o segredo por seis minutos.
- **Esta lista é provisória.** Diga com essas palavras. Num sistema de verdade, quem guarda é o banco de dados.
- **Quem não tem o projeto da Aula 20** copia a pasta `AT03_ApiDoCampeonato`.
- **Quem travou aos 15 minutos** passa para a AT07, no lugar da Parte A e do começo da B.

**Intervalo (slide 25).** Entregue o `Material_Teorico.pdf` e, a quem precisar, a AT07.

### E5 — A regra, depois do intervalo (25 min · slides 26 a 30)

| Quando | Parte | O que olhar |
|---|---|---|
| 0 a 3 min | C, a surpresa · slide 26 | Voto **antes** de enviar. 201, e uma pessoa sem nome |
| 3 a 8 min | C, a regra · slide 27 | O `using` no alto. A mensagem diz **o que fazer** |
| 8 a 15 min | C, os cinco pedidos · slide 28 | O palpite escrito. Só um entra |
| 15 a 25 min | D · slides 29 e 30 | A linha em branco antes do corpo |

- **O engano que não avisa:** o `private set` no formulário. Compila, e todo `POST` dá 400 com os três avisos.
- **"Quem escreveu o `if`?"** Ninguém. Foi o `[ApiController]`, a etiqueta da Aula 19.
- **Antes de seguir,** pergunte: "quem tem a Nina na lista e 400 sem o nome?". Menos de dois terços? Refaça a Parte C no projetor, com a turma ditando, e corte a Parte D.

### E6 — Abrir uma ordem (60 min · slides 31 a 37)

#### Atividade 4 — Abrir uma ordem (AT04 · 60 min)

| | |
|---|---|
| **O que vai ser ensinado** | Cumprir a tabela de rotas; escrever mensagens para quem usa; revezar no Git |
| **Ferramenta** | O projeto da dupla, Postman, GitHub |
| **O que esperar do aluno** | A ordem 16, Aberta, na lista; 400 com aviso claro; *commit* das duas pessoas |

<img src="../img/revezamento.png" alt="O revezamento das partes A, B e C, com quem digita, quem dita e quando fazer pull e push" width="480">

1. **Combinar (5 min · slide 32).** O quadro vem antes do código: o cartão em FAZENDO.
2. **Parte A (22 min · slides 33 a 35), no computador da Pessoa 1.** Comece por "o que **entra**, na tabela?". O ponto de atenção são os seis dados, na ordem (slide 34). A primeira ordem aberta aparece assim:

<img src="img/postman_ordem_16.png" alt="O pedido POST /api/ordens com 201 e a ordem 16, com o status Aberta" width="440">

3. **Parte B (14 min · slide 36), no computador da Pessoa 2.** As mensagens são escritas **no papel** primeiro. Leia as três do slide em voz alta e pergunte qual ajuda o operador.

<img src="img/postman_ordem_sem_problema.png" alt="O pedido sem o problema, com 400 e o aviso Escreva o problema" width="440">

4. **Parte C (13 min · slide 37).** Dois computadores, arquivos diferentes. **Observe quem trabalha.** O `rejected` é esperado para quem envia depois: é o da Aula 20.
5. **Parte D (6 min).** Quatro pedidos no outro computador. Dois 400 são o **esperado**. A ordem 16 deu 404? A API foi ligada agora: primeiro cria, depois busca.

| Quando | Se a dupla ainda está... | Faça |
|---|---|---|
| 15 min | sem a `NovaOrdem.cs` | Sente com ela. Volte à tabela da AT01: dois campos |
| 30 min | sem a 16 na lista | Entregue a pasta `ApiDaOficina_depois_da_Parte_A` (plano B, seção 2) |
| 45 min | sem o 400 | As regras viram o novo plano. Façam a Parte C com o que existe |

**Terminaram antes?** AT06, cadastrar uma máquina. A novidade é um dado que é **número**.

### E7 — Tentar enganar (25 min · slides 38 a 41)

#### Atividade 5 — A outra dupla tenta enganar a API (AT05 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Testar o errado de propósito; conferir a lista, e não só o código |
| **Ferramenta** | O computador da outra dupla; `TesteDaOutraDupla.http` ou Postman |
| **O que esperar do aluno** | Oito pedidos com o esperado escrito antes; a PRENSA-99 encontrada; a lista C1 a C6 |

1. **Trocar (2 min).** Mude os pares de duplas da Aula 20. A dona da API **desliga e liga**: a lista começa com oito. No `.http`, a primeira linha recebe a porta desta API.
2. **Testar (12 min · slide 39).** Os oito códigos escritos primeiro. Só pelos pedidos: **ninguém mexe no código do outro**.
3. **O gol (dentro dos 12 min · slide 40).** O pedido 7 passa. Comemore: achar o furo é o trabalho. Não é falha da dupla, e ninguém corrige hoje. Vira cartão.

<img src="img/postman_prensa_99.png" alt="O pedido com a PRENSA-99, com 201 e a ordem criada" width="440">

4. **O bilhete e a volta (8 min).** O pedido, o que veio, o que era esperado. E uma mensagem que pode melhorar.
5. **A lista (3 min · slide 41).** C1 a C6. Passe nas mesas e peça a cada dupla: "**me mostrem o sem problema, e depois a lista**".

> **A dupla não terminou?** Ela testa a API dos outros, e a dela é testada com o que existe. O que falta vira o novo plano.

### E8 — Fechamento (15 min · slides 42 a 46)

1. **O que já funciona (2 min · slide 42).** Cinco das oito rotas estão prontas.
2. **Um "não" que ajuda (3 min · slide 43).** Cada dupla lê em voz alta uma mensagem que escreveu. A turma diz se o operador entenderia. Ouça três.
3. **A próxima aula (2 min · slide 44).** `PATCH`, `PUT` e `DELETE`. O `pull` nos dois computadores, agora.
4. **Antes de sair (8 min · slides 45 e 46).** Fechamento individual, 5 minutos. Servidores desligados. Conta do GitHub fechada (Guia do Git, seção 27).

---

## 6. Registro depois da aula

- **A lista C1 a C6:** passe para o registro (Critérios, seção 6) e para o `Acompanhamento_SA4`, folha 2, linha "Abrir uma ordem, com 400 para dado inválido".
- **Autogestão (BE-SA4-CR08):** dois ou três fatos na folha 1. Olhe primeiro quem você ainda não observou. **Sem nível hoje.**
- **Novos planos:** folha 3. A Aula 22 precisa da busca e do `POST` funcionando.
- **Fechamento:** conte os vermelhos por frase e quantos acertaram as três respostas do filme.
- **Quem faltou:** faz a AT03, com a AT07 ao lado, antes da Aula 22.
- **Tempos reais:** anote quanto duraram a AT02, a Parte A da AT03 e a Parte A da AT04. São os que mais podem variar.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Postman pede conta | A tela de entrada | Continuar sem conta. Não deu? Plano B, seção 1 |
| `Could not send request` ou `ECONNREFUSED` | A API está desligada, ou a porta é outra | Olhar a janela preta |
| 405 no `POST` | A janela preta é a do programa antigo | Fechar e executar de novo |
| 415 | O corpo está em *Text* | Trocar para *JSON* |
| "O arquivo é bloqueado por" | Compilou com o servidor ligado | Fechar a janela preta |
| `address already in use` | Dois projetos do material, na 5080 | Fechar o outro |
| 201, e a lista não mudou | Falta o `static` na lista, ou o `Add` | Gabarito, seção 4 |
| 400 com todos os avisos, e os dados vieram certos | `private set` no formulário | `{ get; set; }` |
| A ordem criada ontem sumiu | A API foi desligada | É o esperado: a lista vive na memória |
| O `push` pede entrada, ou vai para outra conta | Ficou guardada a conta de quem usou antes | Guia do Git, seção 27 |

**Sem internet:** só o `pull` e o `push` param. Plano B, seção 3.

**Sem computadores:** as AT01 e AT02 são em papel, e ocupam 50 minutos. A AT03 pode ser feita no projetor, com uma pessoa por vez no teclado. As tabelas de palpite continuam individuais. A AT04 passa para a próxima aula com computador.

**Ainda não testado:** o tempo com uma turma real; o botão "Enviar solicitação" do arquivo `.http`; o Visual Studio Community; a rede da escola; o `pull` e o `push` desta aula pelo **site** do GitHub (testamos com uma pasta no lugar da nuvem).
