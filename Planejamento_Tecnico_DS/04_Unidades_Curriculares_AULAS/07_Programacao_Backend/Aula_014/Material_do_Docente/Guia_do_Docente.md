# Guia do docente — tutorial para aplicar a Aula 14 (BE-A014) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_014.md`;
> - critérios, fichas e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_014.md`;
> - guias das ferramentas, os mesmos de Lógica: Visual Studio, seção 10; Git, seção 23;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (49 slides).
>
> **Sobre as telas.** São capturas reais, feitas em 27/12/2026 com o Postman 12.42.3, **sem conta**, no tema claro. O Postman só existe em inglês e se atualiza sozinho: um botão pode mudar de lugar. As saídas da janela da API aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

**Uma frase para repetir o dia todo:** "o **método** diz o que fazer, o **endereço** diz com quem, o **corpo** leva os dados".

**Hoje ninguém digita C\#.** A API vem pronta. A turma conversa com ela.

**Os mesmos seis pedidos aparecem três vezes:**

| O pedido | Na secretaria, no papel (AT02) | No Postman (AT03 e AT04) | No arquivo (AT05) |
|---|---|---|---|
| Ver | Cartões 1 e 2 | `GET`, com e sem filtro | Quem joga no Verde? |
| Criar | Cartão 3, a Nina | `POST`, a Gabi | Chegou a Nina |
| Trocar um pedaço | Cartão 4, só os gols | `PATCH` na ficha 1 | Mais um gol do Caio |
| Trocar tudo | Cartão 5, a posição vazia | `PUT` na ficha 5, pela metade | A ficha da Duda |
| Apagar | Cartões 6 e 7 | `DELETE` duas vezes | O Enzo saiu |
| Perguntar o que pode | Cartão 8 | `OPTIONS`, no Allow | O endereço da lista |

Na quarta vez, a AT06, a pessoa planeja sozinha, no papel.

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-7 | Dúvida da Aula 13; **Atividade 1** — Do objeto ao JSON | Nada novo: relembrar objetos, vírgulas e aspas | Papel | Um JSON escrito à mão |
| E2 | 35 | 8-13 | **Atividade 2** — A secretaria do campeonato | Seis tipos de pedido e o nome de cada um | Kit de papel | Fazer **só** o que o cartão pede |
| E3 | 55 | 14-28 | Demonstração; **Atividade 3** — Ver, no Postman; **Atividade 4**, Parte A | Pedir, filtrar e mandar uma ficha | **Postman**; Visual Studio | Olhar o endereço antes de enviar; ler o corpo do erro |
| — | 15 | 28 | Intervalo | — | — | — |
| E4 | 35 | 29-33 | **Atividade 4**, Partes B e C — Trocar e apagar | Trocar um pedaço × trocar tudo; apagar; perguntar | **Postman** | O palpite **antes** do envio |
| E5 | 35 | 34-37 | **Atividade 5** — Dia de transferência | Escolher o método pela notícia e guardar os pedidos | **Pedidos.http**, no Visual Studio; Git | Um pedido de cada método |
| E6 | 15 | 38-40 | **Atividade 6** — Entrada, processamento e saída | Planejar um pedido no papel | Papel | Três notícias separadas em três partes |
| E7 | 20 | 41-45 | **BE-NP2a** — a pesquisa em casa | O que é um framework; como anotar uma fonte | Roteiro; páginas oficiais | Sair com os três frameworks e o dia marcados |
| E8 | 10 | 46-49 | Fechamento | — | Papel | Semáforo e "como eu resolvi quando travei" |

Soma: 20 + 35 + 55 + 35 + 35 + 15 + 20 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. O assunto em uma página, para entrar em aula com segurança

**O que é cada coisa.**

- **Método** é a ação do pedido. Os seis do Plano de Curso são `GET`, `POST`, `PUT`, `DELETE`, `PATCH` e `OPTIONS` (PC p. 49).
- **Query** é o que vem depois do `?` no endereço. Serve para filtrar.
- **Corpo** (*body*) são os dados que viajam dentro do pedido. Aqui, em JSON.
- **API** é o programa que recebe esses pedidos e devolve dados, e não páginas.

**O ponto que mais confunde: `PATCH` e `PUT`.** Os dois são para uma ficha que **já existe**. O `PATCH` manda só o que muda. O `PUT` manda a ficha inteira, e ela entra **no lugar** da antiga. O que não veio fica vazio.

<img src="../img/pedaco_ou_tudo.png" alt="O PATCH com os gols troca só os gols. O PUT com nome e gols deixa time e posição vazios" width="480">

**Esta API é uma API bem-comportada.** Os métodos são um **combinado**: quem programa decide se cumpre. Existem sistemas que apagam com `POST` ou que deixam o `PUT` completar o que falta. A turma vai aprender o combinado.

**As perguntas que costumam aparecer, e até onde ir hoje:**

| Se perguntarem... | Responda em uma frase | Quando volta |
|---|---|---|
| "O que quer dizer cada número?" | "O 2 na frente deu certo; o 4 tem problema no pedido." | Aula 15 |
| "O que é aquele `Content-Type`?" | "O aviso de que o corpo é JSON. O Postman escreve sozinho." | Aula 15 |
| "Isso é uma API REST?" | "É o jeito. Vamos ver as regras." | Aula 16 |
| "Posso mandar corpo no `GET`?" | "Não se usa: muitos servidores ignoram. Filtro vai na query." | — |
| "Qualquer um pode apagar as fichas?" | "Nesta API, sim, porque ela só atende este computador. Numa de verdade, ela pergunta quem é você." | Aulas 48 e 49 |
| "Por que as fichas voltam?" | "Estão na memória, como a lista da oficina antes do arquivo." | SA4 |
| "O formulário de um site faz isso?" | "Faz: ele manda um `POST`, sem mostrar." | Aula 15 |
| "Como é o código dessa API?" | "É C\#. Vocês escrevem a de vocês a partir da Aula 20." | Aulas 17 e 20 |

**Por que um arquivo, e não uma coleção do Postman.** Sem conta, o Postman envia qualquer pedido, mas **não guarda coleções**. Criar conta pede e-mail de cada aluno e aceite de termos. O `Pedidos.http` guarda os mesmos pedidos num arquivo de texto, dentro do projeto, e vai para o Git. O plano de ensino fala em "Coleção do Postman" como evidência. O arquivo cumpre esse papel: tem um pedido de cada método. A troca foi escolhida pelo docente em 27/12/2026.

---

## 3. Antes da aula

### Alguns dias antes

- [ ] Olhar o registro da Aula 13 (Critérios da Aula 13, seções 1, 3 e 8) e decidir **três coisas**:

| O que olhar | O que muda na E1 |
|---|---|
| Semáforo: a frase com mais vermelhos | É a pergunta de 2 minutos. O slide 3 tem as quatro: use **só uma** |
| Diagnóstica: questões 1 (objetos) e 5 (JSON) | Metade ou mais acertou as duas? Faça só o item 3 da AT01 e ganhe 5 minutos para a AT04 |
| Mapa: o passo em que mais gente parou | Um terço ou mais? Aponte esse passo na janela da API, na E3 |

- [ ] Ver quem disse que não tem computador ou internet fora da escola. **Combine com a escola um horário** no laboratório ou na biblioteca. A BE-NP2a sai hoje (PEN-09: o jeito de registrar essas horas está pendente).
- [ ] Combinar com cada aluno que precisa de adequação (Plano de Aula, seção B).

### Um dia antes, num computador do laboratório (PEN-05)

**1. O Postman abre sem pedir conta?** É a conferência mais importante.

- [ ] Abrir o Postman e seguir os passos 1 e 2 da seção 4. Se ele abrir direto numa área com o nome de alguém, há uma **conta conectada** naquele computador: peça à TI para preparar as máquinas sem conta. Ninguém deve trabalhar na conta de outra pessoa.
- [ ] Não está instalado? Peça à TI. O instalador oficial está em `postman.com/downloads`. Ele não abre? **Use o plano B** (seção 7): a aula inteira cabe no `Pedidos.http`.

**2. A API liga?**

- [ ] Copiar `Codigo_Fonte/AT03_ApiDoCampeonato` para `BE\Aula14`, abrir o `.csproj` e executar com **Ctrl + F5**. A janela preta mostra `Endereço: http://localhost:5080/api/jogadores`, e a artilharia abre no navegador.
- [ ] Apareceu "Já existe um servidor ligado neste endereço"? É o site da Aula 13, que usa a mesma porta. Feche a outra janela preta.

**3. O arquivo de pedidos responde?**

- [ ] No Visual Studio, abrir o `Pedidos.http` e clicar em **Enviar solicitação** em cima do pedido **a**. Deve aparecer 200 e duas fichas, à direita. **Este clique não foi testado na produção do material**: o arquivo foi aberto e reconhecido no Visual Studio 2026, e os pedidos foram enviados por outro programa. Se não responder, os pedidos vão pelo Postman e o arquivo serve para guardar.

**4. A pesquisa.**

- [ ] Abrir as duas páginas da E7 e conferir se o que está no Gabarito, seção 9, ainda vale:
    - `learn.microsoft.com/pt-br/aspnet/core/overview`;
    - `dotnet.microsoft.com/pt-br/platform/support/policy/dotnet-core`.
- [ ] Ensaiar a demonstração da E3 com o relógio (10 min).

### Para imprimir

| O que | Quantos | Observação |
|---|---|---|
| Caderno, páginas 1 e 2 | 1 por aluno | A página 2 tem as seis fichas: ela é consultada na AT06 |
| Caderno, página 3 | 1 por aluno | AT01 |
| Caderno, páginas 4 e 5 | 1 por grupo | AT02 |
| Caderno, páginas 6 a 13 | 1 por dupla | AT03, AT04 e AT05 |
| Caderno, página 14 | 1 por aluno | AT06: você recolhe |
| Caderno, página 15 | Algumas | AT07, para quem terminar antes |
| Caderno, página 16 | Algumas | AT08, apoio: entregue **junto** com a página 9, que tem a tela da Parte A |
| Caderno, página 17 | 1 por aluno | Fechamento: você recolhe |
| `Kit_da_Secretaria_AT02.pdf` | 1 por grupo, 3 folhas | A folha de regras pode ser reaproveitada. As fichas são gastas |
| `Roteiro_BE-NP2a.pdf` | 1 por aluno, 7 páginas | A pesquisa em casa |
| Critérios, seções 1 a 4 e 6 | 1, para você | Listas, ficha da autonomia e registro |

<img src="img/kit_da_secretaria.png" alt="A primeira folha do kit: os papéis, o que dá para fazer e as frases de resposta da secretaria" width="300">

- [ ] Preparar para a turma um `.zip` com `AT03_ApiDoCampeonato`. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Entregue o `Apresentacao.pdf` **depois da aula**.

### No dia, antes de os alunos chegarem (10 min)

- [ ] Ligar a API no computador do projetor. Abrir o Postman, o navegador na artilharia e o `Pedidos.http`. Letra grande: **Ctrl** e a roda do mouse, no navegador e na janela preta. No Postman, **Ctrl** e **+**.
- [ ] Deixar o Postman no tema claro, que aparece melhor no projetor: engrenagem, **Themes**, **Light**.
- [ ] Escrever no quadro **"o método diz o que fazer, o endereço diz com quem, o corpo leva os dados"**. Cubra com uma folha: a frase só aparece no fim da E2.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, fazer as AT03 a AT05 e ensaiar | 1 h 45 | 30 min |
| Conferir o laboratório (Postman, API, arquivo) | 20 min | 10 min |
| Reler as páginas oficiais da pesquisa | 20 min | 20 min |
| Imprimir e separar o kit | 20 min | 10 min |
| Depois da aula: a AT06 e o registro | cerca de 2 min por aluno | o mesmo |

---

## 4. O Postman, passo a passo

Faça estes oito passos uma vez antes da aula. São os da AT03 e da AT04. Ligue a API primeiro.

**1. Entrar sem conta.** Na primeira tela, ignore os botões grandes. Embaixo, clique no texto pequeno *Continue without an account* (1). Na tela seguinte, *Open Lightweight API Client* (2).

<img src="../Atividades/img/tela_01_sem_conta.png" alt="As duas telas de abertura do Postman: 1, Continue without an account; 2, Open Lightweight API Client" width="480">

**2. O primeiro pedido.** `GET` (1), `localhost:5080/api/jogadores` (2), **Send** (3). A resposta tem duas partes: o código (4) e o corpo (5).

<img src="../Atividades/img/tela_02_primeiro_pedido.png" alt="A janela do Postman com cinco marcas: método, endereço, Send, código e corpo da resposta" width="520">

A palavra **Body** aparece duas vezes: a de cima é o corpo do **pedido**; a de baixo, o da **resposta**. Mostre as duas.

**3. Uma ficha que não existe.** Troque o fim do endereço para `/99`:

<img src="img/tela_01_ficha_99.png" alt="O Postman com GET na ficha 99: código 404 Not Found e, no corpo, o erro Não temos a ficha 99" width="480">

**4. O filtro.** Volte para o endereço da lista. Na aba **Params**, escreva `time` em *Key* e `Azul` em *Value*, **na mesma linha**. O endereço muda sozinho. Para tirar o filtro, desmarque a caixinha.

> **Duas armadilhas que apareceram no teste:**
>
> - **`time` numa linha e `Azul` na de baixo.** O endereço vira `?time&=Azul`, e voltam as **seis** fichas, com 200. Parece que o filtro não funciona. O remédio é olhar o endereço antes do Send.
> - **O Postman lembra os endereços antigos.** Quem escreve o endereço vê uma lista de sugestões **por cima das abas**. Se clicar em Body nessa hora, o clique cai na sugestão, e o filtro antigo volta. **Esc** fecha a lista.

<img src="img/tela_11_linhas_trocadas.png" alt="O erro: Key time numa linha e Value Azul na linha de baixo. O endereço virou ?time&=Azul" width="440">

<img src="img/tela_14_sugestao_em_cima.png" alt="A lista de sugestões do endereço cobrindo as abas Authorization, Headers e Body" width="440">

**5. Um pedido com corpo.** Método `POST`, aba **Body**, opção **raw**. Ao lado aparece *Text*: troque por **JSON**.

<img src="img/tela_03_escolher_json.png" alt="A lista ao lado de raw aberta, com Text, JavaScript, JSON, HTML e XML" width="440">

Quem esquece a troca recebe 415, com a explicação:

<img src="img/tela_12_ficou_em_text.png" alt="Com a lista em Text, a resposta é 415 e o corpo explica: O corpo não chegou como JSON" width="440">

O Postman **fecha sozinho** a chave e as aspas. Quem digita a `}` por hábito fica com duas, e a API responde 400.

**6. `PATCH` e `PUT`.** Troque o método, na lista à esquerda do endereço, e ponha o número da ficha no fim do endereço.

<img src="../img/postman_metodos.png" alt="A lista de métodos do Postman aberta, à esquerda do endereço" width="400">

O pedido da Parte B que mais ensina é este, o `PUT` pela metade:

<img src="img/tela_07_put_pela_metade.png" alt="PUT na ficha 5 com nome e gols: 200 OK, e no corpo time e posicao vazios" width="480">

**7. `DELETE`.** Em **Body**, escolha **none**: apagar não leva dados. Volta 204, e o corpo fica em branco. O segundo envio dá 404.

**8. `OPTIONS`.** A resposta não está no Body: clique em **Headers**, na barra **de baixo**, e procure **Allow**.

<img src="img/tela_10_options.png" alt="OPTIONS na lista: a aba Headers da resposta, com a linha Allow: GET, POST, OPTIONS" width="480">

**Quando a API está desligada**, o Postman escreve *Could not send request*. Não há código, porque ninguém respondeu. É a rodada 4 da lanchonete, da Aula 13:

<img src="img/tela_13_api_desligada.png" alt="Could not send request, Error: connect ECONNREFUSED 127.0.0.1:5080, sem nenhum código" width="440">

---

## 5. Passo a passo da aula

### E1 — Do objeto ao JSON (20 min · slides 1 a 7)

1. **O caminho de hoje (1 min · slides 1 e 2).** Leia a pergunta da capa: "e como se diz 'quero apagar'?". **Não responda.**
2. **Uma pergunta que ficou (3 min · slide 3).** Diga a **cor** da frase que teve mais vermelhos na Aula 13. Um minuto em dupla e uma resposta em voz alta.

#### Atividade 1 — Do objeto ao JSON (AT01 · 12 min · slides 4 a 6)

| | |
|---|---|
| **O que vai ser ensinado** | Nada novo: relembrar que cada objeto tem os seus dados e onde vão as vírgulas e as aspas |
| **Ferramenta** | Papel, com o computador fechado |
| **O que esperar do aluno** | Duas fichas, um JSON escrito à mão e dois erros marcados |

- **8 min em silêncio.** O código está no slide 5 e no caderno.
- **4 min de conferência (slide 6).** Uma pessoa por letra: "onde está o erro?". Quem errou corrige com outra cor.
- **O engano comum:** 4 gols para os dois. Desenhe dois quadrados no quadro, um por objeto, e risque os gols dentro deles.

> "Por que escrever à mão, se o programa escreve?" — "Porque hoje quem escreve é você. E a API não aceita vírgula faltando."

3. **A pergunta do dia (4 min · slide 7).** A página da artilharia e três notícias. "O navegador só sabe pedir para ver. E agora?" Ouça dois palpites e siga.

### E2 — A secretaria do campeonato (35 min · slides 8 a 13)

#### Atividade 2 — A secretaria do campeonato (AT02 · 35 min)

| | |
|---|---|
| **O que vai ser ensinado** | Seis tipos de pedido; trocar um pedaço × trocar tudo; o nome de cada um na web |
| **Ferramenta** | `Kit_da_Secretaria_AT02`, tesoura e lápis |
| **O que esperar do aluno** | A secretaria faz **só** o que o cartão diz e responde com uma frase |

1. **Papéis e recorte (5 min · slides 8 e 9).** Grupos de três ou quatro. Recortem as fichas e os cartões. A secretaria põe as quatro fichas prontas em ordem; as em branco ficam ao lado.
2. **Os oito cartões (18 min · slide 10).** Dois minutos cada. Avise a troca de papéis depois dos cartões 2, 4 e 6.

| Cartão | O que não pode faltar | Se não acontecer |
|---|---|---|
| 3. Criar | A **secretaria** escolhe o número 5 | "Quem sabe qual é o próximo número?" |
| 4. Trocar um pedaço | Riscar **só** os gols | "O cartão falou do time?" |
| **5. Trocar tudo** | Rasgar a ficha 3 e fazer outra. A posição fica **vazia** | "Estava no cartão?" Alguém sempre copia o *Fixo* da ficha antiga |
| 6 e 7. Apagar | O mesmo cartão, duas respostas | "O que mudou: o pedido ou o arquivo?" |
| 8. Perguntar | Ler o quadro "O que dá para fazer" | — |

<img src="img/kit_cartoes.png" alt="A folha com os oito cartões de pedido, para recortar" width="260">

3. **A conversa (7 min · slide 11).** Quatro minutos no grupo e três com a turma. A frase que interessa: **a secretaria não adivinha**. "E se ela tivesse dado um jeitinho?" Um programa não dá.
4. **Os nomes certos (5 min · slides 12 e 13).** Comece por `GET` e `DELETE`, que a turma acerta. `PUT` e `PATCH` saem trocados: *patch* é remendo, um pedaço de pano na calça; *put* é pôr no lugar. Só então o slide 13 e a frase do quadro.
5. **Entregue agora** o `Material_Teorico.pdf`: antes, ele daria as respostas.

### E3 — Ver e criar, no Postman (55 min · slides 14 a 28)

#### O docente demonstra — A API e o Postman (10 min · slides 14 a 19)

1. **A secretaria virou programa (1 min · slide 14).** Ligue a API com **Ctrl + F5**. "A janela preta é a secretaria. O que ela anota?" Diga que as fichas voltam ao ligar de novo: **podem errar à vontade**.
2. **Quem pode pedir (1 min · slide 15).** O servidor não sabe quem está do outro lado. Digitar um endereço no navegador só faz `GET`.
3. **Sem conta (1 min · slide 16).** Aponte o texto pequeno. "Ninguém cria conta e ninguém entra na conta de ninguém."
4. **O primeiro pedido (3 min · slide 17).** Faça ao vivo. "Quais números são do pedido? Quais são da resposta?"
5. **O filtro (3 min · slide 18).** Escreva `time` e `Azul`. **Pare antes do Send:** "olhem o endereço. Quem escreveu aquele pedaço?"
6. **A regra dos três (1 min · slide 19).** Hoje, a segunda fonte é o corpo do erro.

#### Atividade 3 — Ver, no Postman (AT03 · 20 min + 5 · slides 20 a 23)

| | |
|---|---|
| **O que vai ser ensinado** | Fazer um `GET`, filtrar com a query e separar "não existe" de "não tem ninguém" |
| **Ferramenta** | `AT03_ApiDoCampeonato`, Postman e navegador |
| **O que esperar do aluno** | Oito itens anotados, e o endereço lido antes de enviar |

| Quando | O que olhar |
|---|---|
| 0 a 5 min | Todas as duplas com a janela preta aberta e o Postman **sem conta**? |
| 5 a 12 min | Itens 1 a 4. Quem recebeu seis fichas no item 4? Veja as armadilhas da seção 4 |
| 12 a 20 min | Itens 5 a 8. No item 6, quem apagou o primeiro filtro em vez de somar? |

**Conferência (5 min · slides 22 e 23).** Comece pelo item 7: "voltou nada. Deu errado?". Depois, os três lugares do dado. A pergunta da senha rende: ela vai no corpo, porque o endereço fica escrito no histórico.

A janela da API ajuda a conferir de longe:

```text
  1 09:31:50  GET /api/jogadores                        200     mostrou 6 de 6
  2 09:31:50  GET /api/jogadores/2                      200     mostrou a ficha 2
  3 09:31:50  GET /api/jogadores/99                     404     nada mudou
  4 09:31:50  GET /api/jogadores?time=Azul              200     mostrou 2 de 6
```

#### O docente demonstra — Um pedido com corpo (5 min · slide 24)

Use **outra ficha**, e não a Gabi: por exemplo, Rui, Azul, Ala, 0 gols. Envie primeiro com a lista em *Text*, **de propósito**, e leia o 415 com a turma. Depois troque por JSON. Desligue e ligue a sua API: o Rui some.

#### Atividade 4, Parte A — Chegou a Gabi (AT04 · 15 min · slides 25 a 27)

| | |
|---|---|
| **O que vai ser ensinado** | Mandar uma ficha no corpo; ler o erro que a API explica |
| **Ferramenta** | Postman: **Body**, **raw**, **JSON**; a artilharia no navegador |
| **O que esperar do aluno** | A ficha 7, criada por ele, na artilharia |

Deixe o slide 27 na tela. **As perguntas que ajudam, sem dar a resposta:**

| O que você vê | A pergunta |
|---|---|
| 415 | "O que está escrito ao lado de *raw*?" |
| 400, "perto da linha 3" | "E a linha de cima?" |
| 400, "falta o nome", e o nome está lá | "Leia o campo letra por letra. Ele se chama `nome`?" |
| 405 | "Você está falando com a lista ou com uma ficha?" |
| "Não aparece nada na artilharia" | "O navegador pediu de novo?" (**F5**) |
| Voltou a ficha 8 | "Quantas vezes você clicou?" Deixe as duas Gabis: é o assunto da AT07 |

**Quem precisar de apoio** recebe a AT08 agora, com a página 9 do caderno: a mesma atividade, com respostas para escolher.

**Intervalo (slide 28).** Peça para **não fechar** a janela preta. Olhe as folhas da AT03: quem ainda confunde os itens 3 e 7?

### E4 — Trocar e apagar (35 min · slides 29 a 33)

#### Atividade 4, Partes B e C (27 min + 8)

| | |
|---|---|
| **O que vai ser ensinado** | `PATCH` × `PUT`; `DELETE` duas vezes; `OPTIONS` |
| **Ferramenta** | Postman e a artilharia |
| **O que esperar do aluno** | O palpite **escrito** antes de cada envio |

1. **Parte B (15 min · slide 29).** Passe em todas as duplas na **linha 3**. Se o palpite não está escrito, a dupla volta ao papel. Depois do envio, pergunte: "qual cartão da secretaria era esse?".
    - Na artilharia, a Iara aparece com "(vazio)" no time e na posição.
    - O conserto pode ser com `PUT` ou com `PATCH`. Aceite os dois.
2. **Parte C (12 min · slide 30).** O 204 assusta: "sumiu a resposta". "O que ele teria para mostrar?" No `OPTIONS`, muita gente procura no Body: aponte a barra de baixo.
3. **Conferência (8 min · slides 31 e 32).** "Voltou 200. Então estava tudo certo?" O código diz que o **pedido** foi atendido, e não que a ideia era boa. No slide 32, cada dupla acha as suas linhas na janela preta.

**Quem terminou antes** faz a AT07 (slide 33): o que acontece se o pedido chegar duas vezes. É preciso ligar a API de novo.

**A ficha da autonomia.** Comece por quem você **não viu** na Aula 13. Anote o fato: "leu o corpo do 415 e trocou para JSON sem chamar". Sem nível, sem adjetivo.

### E5 — Dia de transferência (35 min · slides 34 a 37)

#### Atividade 5 — Dia de transferência (AT05 · 6 de demonstração + 24 + 5 min)

| | |
|---|---|
| **O que vai ser ensinado** | Escolher o método pela notícia; escrever um pedido em texto; guardar os pedidos no projeto |
| **Ferramenta** | `Pedidos.http`, no Visual Studio; Git |
| **O que esperar do aluno** | A tabela **antes** do arquivo; um pedido de cada método; a lista final igual à da turma |

1. **A demonstração (6 min · slide 34).** Abra o `Pedidos.http` no projetor. Mostre as quatro partes e envie o pedido **a**. Diga por que ele existe: o histórico do Postman fica naquele computador; o arquivo vai para o Git.
    - Se a linha `@api` aparecer sublinhada em vermelho na primeira vez, feche e abra o arquivo: some.
2. **Planejar (5 min · slides 35 e 36).** Desligar e ligar a API. Preencher a tabela no papel. **Peça para ver** antes de liberar o teclado.
3. **Escrever e enviar (19 min).** Os erros comuns:

| O que aparece | O que houve |
|---|---|
| 415 | Faltou a linha `Content-Type: application/json` |
| 400, "chegou sem corpo" | O corpo não foi escrito, ou não há **uma linha em branco** entre o `Content-Type` e a chave |
| O pedido novo não ganha o *Enviar solicitação* | Falta o `###` antes dele. Sem os três sinais, dois pedidos viram um |
| A lista final é diferente | A dupla não ligou a API de novo |
| Usou `PUT` para o gol do Caio | Funciona, se a ficha foi inteira. "E se alguém mudou o time dele um minuto antes?" Peça o `PATCH`: a lista C1 pede um de cada |

4. **Guardar e trocar (5 min · slide 37).** O arquivo vai para a pasta `Aula14` do repositório de uma das pessoas (Guia do Git, seção 23). A outra dupla lê **sem enviar** e diz o que cada pedido faz. Se ela não entende, falta um comentário.

O arquivo pronto está em `Gabaritos/Codigo/Pedidos_exemplo.http`.

### E6 — Entrada, processamento e saída (15 min · slides 38 a 40)

#### Atividade 6 — Entrada, processamento e saída (AT06 · 10 min + 5)

É a **evidência individual** da aula, para a BE-CT06.

| | |
|---|---|
| **O que vai ser ensinado** | Separar o que entra, o que o servidor faz e o que sai |
| **Ferramenta** | Papel; a página 2 do caderno, com as seis fichas |
| **O que esperar do aluno** | Três notícias planejadas; uma delas com 404 |

- **1 min com o modelo (slide 38).** "Em Lógica, quem fazia a entrada?" A pessoa digitava. Agora, ela vem no pedido.
- **9 min em silêncio (slide 40).** Não ajude. Anote em que **coluna** cada pessoa parou.
- Quem escreve com dificuldade explica **falando**, apontando a tabela.
- **5 min de correção,** por coluna, com caneta de outra cor. Na notícia 3, muita gente escreve 204: "a ficha 99 existe?".
- **Recolha a folha.**

### E7 — A pesquisa em casa (20 min · slides 41 a 45)

1. **O que é um framework (5 min · slide 41).** A bola e o campeonato. Pergunte pela `System.Text.Json`: é biblioteca, porque vocês chamam o `Serialize`.
2. **Escolher dois (4 min · slide 42).** O ASP.NET Core é de todos. A dupla escolhe mais dois entre Django, Laravel, Spring Boot e Rails. Aceite qualquer motivo. Anote quem pegou qual.
3. **A primeira linha, juntos (8 min · slides 43 e 44).** Entregue o roteiro. Abra a página da Microsoft no projetor e preencha a linha 1 da Ficha 1 com a turma: o dado, o endereço, o dia. Depois só **localize** a tabela de suporte.
    - **Sem internet no projetor?** Use a linha pronta do Gabarito, seção 9, e diga em que dia a página foi lida.
    - "Posso perguntar para a IA?" — "Pode, para traduzir e entender. O dado só vale quando você achar na página de quem faz."
4. **Como cada um vai fazer (3 min · slide 45).** Todos escrevem no roteiro **que dia e onde**. Quem não tem acesso sai com horário marcado: fale com a pessoa **em particular**.

**Não diga qual é o seu preferido.** A mesma regra da Aula 13.

### E8 — Fechamento (10 min · slides 46 a 49)

1. **Cinco perguntas (4 min · slide 46).** Uma pessoa por pergunta. Volte à da capa: "e agora, como se diz 'quero apagar'?".
2. **Onde estamos (1 min · slide 47).**
3. **Antes de sair (4 min · slide 48).** Semáforo, individual. Recolha a **AT06** e o **fechamento**. O roteiro e a AT05 vão com a turma. Janelas fechadas.
4. **Na próxima aula (1 min · slide 49).** "200, 201, 204, 400, 404. O que eles têm em comum?" Não responda.

---

## 6. Registro depois da aula

- **AT06:** marque T1 a T4 no registro (Critérios, seção 6). Se **um terço ou mais** parou na mesma coluna, a Aula 15 começa por ela.
- **AT05:** abra o repositório das duplas e confira C1 e C5. Os outros itens você viu em aula.
- **Ficha da autonomia:** guarde. Quem não foi visto nas Aulas 13 e 14 é o primeiro da Aula 15.
- **Fechamento:** conte os vermelhos por frase. Leia o "travei e resolvi com": se muita gente marcou "o docente", retome a regra dos três.
- **BE-NP2a:** guarde a lista de quem pesquisa o quê e onde. Confira se o horário no laboratório está confirmado.
- **Tempos reais:** anote quanto durou abrir o Postman na AT03, a Parte B da AT04 e a escrita da AT05. São os que mais podem variar.
- **O que não funcionou no laboratório:** registre e avise a TI. O Postman volta nas Aulas 15 e 16 e na SA4. Na **Aula 15** aparece outra ferramenta parecida, o Insomnia: peça à TI para verificar se ela também abre sem conta.

---

## 7. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O Postman abre com o nome de outra pessoa | Há uma conta conectada no computador | Não use. Outro computador, ou o plano B. Avise a TI |
| O Postman só mostra a tela de criar conta | O texto *Continue without an account* fica embaixo, pequeno | Rolar ou aumentar a janela |
| Aparece um balão com *Got it* | Dica da própria ferramenta | Clicar em **Got it** |
| As abas ou o botão Send sumiram | A janela está estreita | Maximizar o Postman |
| Clicou no histórico e o pedido abriu em outra aba | É assim mesmo | Fechar as abas que sobram |
| *Could not send request*, `ECONNREFUSED` | A janela preta foi fechada | **Ctrl + F5** de novo. As fichas voltam ao começo |
| "Já existe um servidor ligado neste endereço" | O site da Aula 13 ou outra cópia da API está ligada | Fechar a outra janela preta |
| O filtro devolve as seis fichas | Nome do filtro errado, ou *Key* e *Value* em linhas diferentes | Ler o endereço: `?time=Azul` |
| O filtro antigo volta sozinho | O clique caiu na lista de sugestões | **Esc** antes de clicar nas abas |
| 415 em todo `POST` | A lista ao lado de *raw* está em *Text* | Trocar por **JSON** |
| 400 com o JSON "igualzinho" ao do colega | Aspas curvas, copiadas de um editor de texto, ou uma `}` a mais | Apagar as aspas e digitar de novo |
| O Visual Studio não abre o projeto, ou pede para instalar algo | Falta a parte de web ("Desenvolvimento ASP.NET e Web") | Pedir à TI. Enquanto isso, no Terminal: `dotnet run`, na pasta do projeto |
| Não aparece *Enviar solicitação* no `Pedidos.http` | O arquivo foi aberto fora do projeto, ou a versão é antiga | Abrir pelo Gerenciador de Soluções. Não resolveu: enviar pelo Postman |
| O projeto abre com muitos erros | Ele foi aberto de dentro do `.zip` | Extrair a pasta para `BE\Aula14` |

**Plano B, sem o Postman.** A AT03 e a AT04 são feitas no `Pedidos.http`, no Visual Studio: cada pedido em três ou quatro linhas, embaixo de um `###`. As tabelas do caderno são as mesmas. No lugar de Params, a turma escreve `?time=Azul` no endereço. Demonstre o arquivo **antes** da AT03, e a E5 ganha 6 minutos.

**Plano B, sem projeto nos computadores.** Uma dupla por vez no computador do projetor. As outras escrevem o pedido no papel e o palpite. **Sem internet:** só a E7 muda. A API e o Postman sem conta funcionam no próprio computador.
