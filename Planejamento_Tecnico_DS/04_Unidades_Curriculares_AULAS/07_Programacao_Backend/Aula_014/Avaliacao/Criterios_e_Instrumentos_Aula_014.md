# Aula 14 — Critérios e instrumentos de avaliação

**BE-A014 · BE-SA3 (Etapa 2) · Status de produção: Aprovado (v0.1, 27/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- dinâmica de grupo, exposição dialogada e atividade prática (MSEP p. 121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A014 do plano de ensino aprovado. **Nada do que acontece hoje vira nota.** A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 14) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | **Treino completo:** enviar os pedidos e explicar entrada, processamento, saída e código | Aula 18 (prova prática de HTTP) |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | Não aparece: o projeto é criado na Aula 17 | Aula 17 |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | Preparação: três frameworks com os mesmos critérios (BE-NP2a) | Aula 18 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Preparação: endereço e dia de cada dado (BE-NP2a) | Aula 18 |
| BE-SA3-CR05 | Gradual | BE-CS04 | **Segunda observação, sem nível** | Nível na Aula 18 |

**Nenhum critério é fechado hoje.** A linha BE-A014 do plano de ensino traz BE-CT04 e BE-CT06.

## 2. Um pedido de cada método (AT05)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 — Identificar as características de programação back-end em ambiente web; BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48). |
| **Como será avaliado** | Em dupla, no computador, em 24 min. A dupla confere a própria lista; o docente confere duas ou três linhas. |
| **Instrumento** | A lista C1 a C5, igual à do caderno (escala de cotejo, MSEP p. 129-133). **Formativa.** |
| **Evidência esperada** | O arquivo `Pedidos.http` com um pedido de cada método, no repositório da dupla. É a evidência da aula no plano de ensino. |
| **Estratégia de feedback** | Na hora: outra dupla lê o arquivo e diz o que cada pedido faz. Na Aula 15: um comentário curto por arquivo. |
| **Recuperação** | Os seis pedidos da seção 3, com o arquivo novo. |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| C1 | Há um pedido de cada método: `GET`, `POST`, `PATCH`, `PUT`, `DELETE` e `OPTIONS`. | | |
| C2 | A notícia **c** troca só os gols. A **d** manda a ficha inteira. | | |
| C3 | Os quatro pedidos novos foram enviados e deram 200 ou 204. | | |
| C4 | A lista final tem seis fichas, sem a 4 e com a Nina. | | |
| C5 | O arquivo tem o nome da dupla e está no repositório. | | |

> **Coleção ou arquivo?** O plano de ensino escreve "Coleção do Postman com um pedido de cada método". Sem conta, o Postman não guarda coleções. Por escolha do docente, em 27/12/2026, a evidência é o arquivo `.http`, a alternativa que a BE-SA3 já previa (seção 17). O que se avalia é o mesmo: **um pedido de cada método**.

**Casos de dúvida** (propostas da v0.1, aprovadas em 27/12/2026):

- **Usou `PUT` com a ficha inteira na notícia c:** o pedido funciona, mas C1 fica sem `PATCH`. Peça a troca e pergunte qual dos dois manda menos dados.
- **Usou `PATCH` com os quatro campos na notícia d:** o resultado é igual. C1 fica sem `PUT`: peça a troca. A dica está na notícia: "estava **toda** errada".
- **`PUT` só com os campos que mudam:** C2 "ainda não". Volte ao cartão 5 da secretaria.
- **A lista final é diferente, mas os seis pedidos estão certos:** a dupla não ligou a API de novo. C4 "ainda não" até enviar outra vez, do começo.
- **O arquivo está pronto, e a internet caiu no `git push`:** C5 fica para a Aula 15.
- **Só uma pessoa da dupla digitou:** peça à outra para explicar um dos pedidos. A lista é da dupla; a prova individual é a AT06.

## 3. Entrada, processamento e saída (AT06)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48). |
| **Como será avaliado** | **Individual**, no papel, em 10 min, com a tabela das fichas e sem o computador. |
| **Instrumento** | A lista T1 a T4, abaixo. **Formativa.** |
| **Evidência esperada** | A tabela com três notícias e a pergunta 4. |
| **Estratégia de feedback** | Correção coletiva por coluna, com caneta de outra cor. Na devolução, uma pergunta por coluna que falta. |
| **Recuperação** | Os seis pedidos desta seção, primeiro no papel, depois no Postman. |

| Item | Atende quando a pessoa... | Sim | Ainda não |
|---|---|---|---|
| T1 | Escolhe o método certo nas três notícias. | | |
| T2 | Escreve a entrada completa: método, endereço e, **só quando precisa**, o corpo. | | |
| T3 | Diz o que o **servidor** faz, com verbos: acha, separa, troca, apaga. | | |
| T4 | Diz o código **e** o que volta, e percebe que a notícia 3 não dá certo. | | |

**Casos de dúvida:**

- **Usou `PUT` na notícia 2, com a ficha inteira do Léo:** T1 e T2 atendem. O método serve; a pergunta 4 mostra se a pessoa sabe o risco.
- **Escreveu o endereço sem `/api/jogadores`, só `/6`:** atende. Peça o endereço inteiro na correção.
- **Escreveu 204 na notícia 3:** T4 "ainda não". Pergunte: "a ficha 99 existe?".
- **Escreveu "aparece na tela" na saída:** pergunte "quem põe na tela?". A saída do servidor é o código e o corpo.
- **Trocou o nome do campo (`posição`, com til):** T2 atende. No computador, a API avisaria.
- **Na pergunta 4, disse que o time fica vazio e os gols continuam 2:** a ideia do `PUT` está lá. Comente os gols e siga.
- **Explicou falando, em vez de escrever:** vale. Anote você as três colunas.

#### Seis pedidos para a recuperação

Quem ficou com três ou mais "ainda não" refaz o caminho com outro conjunto de pedidos, como orienta a BE-SA3 (seção 18). As fichas são as do começo. Os códigos foram testados na API em 27/12/2026.

| A notícia | Entrada | Saída |
|---|---|---|
| Quem joga no Gol? | `GET ?posicao=Gol` | 200, com o Enzo |
| Chegou o Rui, do Laranja, Ala, nenhum gol | `POST` na lista, com a ficha inteira | 201, ficha 7 |
| A ficha 1 marcou mais um gol. Agora são 4 | `PATCH /1`, com `{ "gols": 4 }` | 200, com a ficha da Bia |
| A ficha 5 estava toda errada: Iara, Verde, Fixo, 4 gols | `PUT /5`, com a ficha inteira | 200, com a ficha nova |
| Apagar a ficha 50 | `DELETE /50` | 404, "Não temos a ficha 50." |
| O que dá para fazer numa ficha só? | `OPTIONS /1` | 204, com *Allow*: GET, PUT, PATCH, DELETE, OPTIONS |

## 4. Autonomia: ficha de observação (BE-CS04)

**BE-CS04 — Demonstrar autonomia** (PC p. 49). Hoje é a **segunda** das observações da SA3. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo. O nível do BE-SA3-CR05 sai na Aula 18.

**Comece por quem não foi visto na Aula 13.**

| O que observar | Onde | Pessoa | Fato anotado |
|---|---|---|---|
| Leu o corpo do erro antes de chamar | AT03 e AT04 | | |
| Olhou o endereço antes do Send | AT03 | | |
| Escreveu o palpite antes de enviar | AT04, Parte B | | |
| Conferiu na janela preta ou na artilharia o que o pedido fez | AT04 e AT05 | | |
| Usou o Material Teórico ou o caderno para escolher o método | AT05 | | |
| Chamou o docente contando o que já tentou | O dia todo | | |

**Como anotar:** "recebeu 415, leu a mensagem e trocou *Text* por JSON" ajuda. "É esforçado" não ajuda.

**Cuidado com a velocidade.** Quem termina primeiro nem sempre leu: às vezes só repetiu o exemplo. Pergunte uma coisa: "por que aqui foi 204?".

## 5. A pesquisa em casa (BE-NP2a)

Hoje a turma recebe o roteiro e sai com a primeira linha pronta. **A conferência é na Aula 17**, com a lista N1 a N6 do próprio roteiro. A BE-NP2a tem 5 h e desenvolve BE-CT08 (PC p. 48) e BE-CS04 (PC p. 49).

| Antes de sair, cada pessoa... | Se não |
|---|---|
| tem os três frameworks escritos no roteiro | Ajude a escolher agora. Qualquer motivo serve |
| copiou a linha feita na aula, com endereço e dia | É o modelo das outras: não deixe para casa |
| escreveu **que dia e onde** vai fazer | Pergunte em particular. Sem computador ou internet fora da escola: horário marcado no laboratório ou na biblioteca |

O jeito de registrar as horas não presenciais está pendente (PEN-09). Não há data de entrega além da Aula 17, nem peso.

## 6. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT06: T1 a T4 (quais "sim") | Em que coluna parou | Fato anotado (BE-CS04) | BE-NP2a: dia e lugar |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

| Dupla | AT05: C1 a C5 (quais "sim") | O que falta até a Aula 15 | Os outros dois frameworks | Usou a AT08? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Um terço ou mais da turma parou na mesma coluna da AT06?** A Aula 15 começa por ela, com cinco minutos e um pedido novo da seção 3.

## 7. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, 3 min, **individual**, sem nota. O docente conta os vermelhos e começa a Aula 15 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 15 | O que se espera ouvir |
|---|---|---|
| 1. O método certo | "O time Verde desistiu do campeonato. Que método? Quantos pedidos?" | `DELETE`, um para cada ficha |
| 2. `PUT` e `PATCH` | "Mudou só a posição. O que eu escrevo no `PATCH`? E no `PUT`?" | Só a posição; a ficha inteira |
| 3. Query e corpo | "Quero só os jogos de corrida. Onde eu escrevo 'corrida'?" | Na query |
| 4. O Postman | "Veio 415. Qual é a primeira coisa que eu olho?" | O corpo da resposta |

A linha "hoje eu travei e resolvi com..." ajuda a ficha da autonomia. **Não é prova de nada:** é o começo de uma conversa.

## 8. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Os seis pedidos certos | "Outra dupla entendeu o seu arquivo sem perguntar nada." | "Se a Nina chegasse duas vezes, o que a sua API mostraria?" |
| `PUT` só com o campo que mudou | "O endereço e o corpo estão no lugar." | "Olhe a artilharia: o que ficou vazio? Que cartão da secretaria foi esse?" |
| Entrada sem o número da ficha | "O método combina com a notícia." | "Com quem você está falando: com a lista ou com uma pessoa?" |
| Processamento: "a API responde" | "Você separou quem pede de quem responde." | "Antes de responder, o que ela precisou procurar?" |
| Saída: "deu certo" | "A ideia está clara." | "Que número voltou? E o que veio no corpo?" |
| Roteiro da pesquisa sem o lugar | "Os três frameworks estão escolhidos." | "Que dia e onde você vai abrir a primeira página?" |
