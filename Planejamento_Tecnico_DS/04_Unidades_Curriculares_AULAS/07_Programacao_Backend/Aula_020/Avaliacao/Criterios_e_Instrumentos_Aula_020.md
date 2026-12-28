
# Aula 20 — Critérios e instrumentos de avaliação

**BE-A020 · BE-SA4 (Etapa 1) · Status de produção: Aprovado (v0.1, 28/12/2026)**

Fundamentos:

- projeto, com entregas em prazos espaçados e replanejamento (MSEP p. 118-119);
- demonstração, atividade prática e trabalho em grupo (MSEP p. 120-121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA4 (`../../Situacoes_de_Aprendizagem/BE-SA4.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A020 do plano de ensino aprovado. A evidência é a **coleção de pedidos**: as rotas `GET` testadas no Postman, sem conta, e guardadas no arquivo `ApiDaOficina.http`, no GitHub da dupla. Nenhum critério da SA4 é fechado hoje. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA4 aparece

| BE-SA4- | Tipo | Capacidades | Hoje (Aula 20) | Quando é registrado |
|---|---|---|---|---|
| **CR01** | Dicotômico | BE-CT12 | **Três rotas respondem com o código e o formato combinados** (AT04 e AT05) | Etapa 1 (Aula 25) e Aula 34 |
| **CR02** | Dicotômico | BE-CT06 | **A tabela diz o que a API faz**, e o status que não existe volta 400 (AT04, Parte C) | Etapa 1 (Aula 25) e Aula 34 |
| CR03 | Dicotômico | BE-CT13 | A regra é **conferida nos dados**: ordem concluída tem técnico e data (AT05) | Etapa 2 (Aula 29) e Aula 34 |
| CR04 | Dicotômico | BE-CT09 | — | Etapa 3 (Aula 33) e Aula 34 |
| CR05 | Dicotômico | BE-CT05 | A API roda nos dois computadores (AT04, Parte D) | Aula 34 |
| CR06 | Dicotômico | BE-CT02 | — | Etapa 2 (Aula 29) e Aula 34 |
| CR07 | Gradual | BE-CT07, BE-CT03 | — | Da Aula 23 em diante; nível na Aula 34 |
| CR08 | Gradual | BE-CS01 | Segundo dia de fatos anotados (AT04) | Nível **parcial** no fim de cada etapa; final na Aula 34 |

As capacidades técnicas da aula são **BE-CT12** e **BE-CT06**. O texto oficial de cada critério está na BE-SA4, seção 14.

## 2. O que olhar em cada atividade

| Atividade | O que olhar | Capacidade |
|---|---|---|
| AT01 | A pessoa separa "não existe" de "nenhum" | BE-CT06 |
| AT02 | O caminho da 8 para no lugar 5 | BE-CT06, BE-CT12 |
| AT03 | O palpite escrito **antes**; 404 no 99; filtro que acha e filtro que não acha | BE-CT12 |
| AT04 | As três rotas, com o endereço da tabela | BE-CT12, BE-CT06 |
| AT05 | A lista B1 a B6; o bilhete com pedido, veio e esperado | BE-CT12, BE-CT06 |

<div style="break-before: page"></div>

## 3. A lista da aula: B1 a B6

É a lista da AT05. A dupla marca primeiro, e o docente confere. É a **segunda peça do portfólio** da SA4 (MSEP p. 128): "As ordens: listar, filtrar, buscar".

| Item | Atende quando... | Como conferir em 20 segundos |
|---|---|---|
| B1 | `GET /api/ordens` volta 200 e as oito ordens, em JSON | Peça a lista. O status aparece como palavra |
| B2 | `GET /api/ordens/12` volta 200 e **uma** ordem; a 99 volta 404 | **Peça a 99.** Se só der para fazer um teste, faça este |
| B3 | `?status=Aberta` volta 200 e só as abertas; um status que não existe volta 400 | Peça `?status=Concluida`: têm de ser duas |
| B4 | o `.http` tem os pedidos das ordens, certos e errados, com o que se espera | Abrir o arquivo no site. Procurar um 404 e um 400 nos títulos |
| B5 | `ROTAS.md` e `QUADRO.md` dizem o que a API faz hoje | Abrir no site: três "pronta" a mais, três cartões em Feito |
| B6 | há *commit* das **duas** pessoas hoje, e a API roda nos dois computadores | A lista de *commits* no site; as duas janelas pretas |

**A conferência leva uns 2 minutos por dupla.** B1 a B3 podem ser vistos na folha da **outra** dupla: ela já testou. Confira só o que ficou em dúvida. B4 a B6 podem ser vistos depois, pelo site.

**Faltou item?** A dupla escreve o novo plano na AT04. A peça fica **completa** até o começo da Aula 21, que precisa do `GET` para ver a ordem nova na lista.

**Casos de dúvida** (propostas da v0.1, aprovadas em 28/12/2026):

- **404 para o filtro sem ninguém:** B3 ainda não atende. O combinado diz "a lista, mesmo vazia". Pergunte: "a tela vai mostrar um erro?".
- **O endereço é `/api/ordens/abertas`:** responde, mas não é o da tabela. B3 ainda não atende.
- **`return achada;` no lugar de `Ok(achada)`:** B2 atende. O resultado é o mesmo.
- **`Banana` dá 200 e lista vazia:** o filtro foi feito como texto. Funciona; B3 pede o 400. Mostre o `StatusDaOrdem?`.
- **`abc` no lugar do número:** não está na tabela, e não conta. Boa conversa.
- **A dupla fez as Partes A e B com a mesma pessoa no teclado:** B6 ainda não atende. A segunda pessoa faz uma mudança pequena e verdadeira: um pedido a mais no `.http`.
- **O arquivo `.http` está certo, mas ninguém clicou em "Enviar solicitação":** B4 atende. Os pedidos foram testados no Postman.
- **Um assistente de IA escreveu o método:** peça que cada pessoa diga **onde nasce o 404**. A capacidade é desenvolver a API, e isso inclui explicar o que ela faz.

<div style="break-before: page"></div>

## 4. Autogestão: o que observar hoje (BE-SA4-CR08)

A rubrica de quatro níveis é a da Aula 19 (`../../Aula_019/Avaliacao/Criterios_e_Instrumentos_Aula_019.md`, seção 4). Os fatos vão para a folha 1 do `../../Aula_019/Avaliacao/Acompanhamento_SA4.md`. **Hoje também não há nível.**

| O que observar | Onde |
|---|---|
| Fez o que tinha escrito no fechamento da Aula 19 | Página de fechamento: "Fiz?" |
| Passou o cartão para FAZENDO **antes** de começar | AT04, Combinem |
| Fez o `git pull` sem ninguém lembrar | AT04, Partes B e C |
| Avisou que ia atrasar enquanto ainda dava tempo | AT04 |
| Passou o cartão para Feito só depois de conferir o "pronto quando" | AT04, Parte C |
| Recebeu o bilhete e corrigiu, sem se defender | AT05 |

**Olhe primeiro quem você ainda não observou.** Na Aula 25, cada pessoa precisa de fatos anotados para receber um nível parcial.

**BE-SA3-CR05 (autonomia):** quem estava nos níveis 1 ou 2 continua em observação até a Aula 21. Hoje, olhe a AT03: a pessoa procurou na seção 12 do Material Teórico antes de chamar?

## 5. Recuperação

A situação prevê: "Contínua: cada etapa é revista antes da seguinte, com devolutiva por critério" (BE-SA4, seção 18; MSEP p. 157).

| O que apareceu | O que fazer | Tempo |
|---|---|---|
| Troca 404 por lista vazia | O álbum da AT01, com três mensagens novas: "Tem a 7?", "Quais do Roxo?", "Quais do Preto?" | 5 min |
| Não entende o `{id}` | O pedido `/api/jogadores/4` na figura da seção 3 do Material Teórico, com o dedo | 5 min |
| Não conseguiu fazer a busca ou o filtro | A AT07, no lugar das Partes B e C, ou como estudo antes da Aula 21 | 25 min |
| Fez a busca, e o 99 dá 204 ou 500 | A pessoa acha a causa sozinha, com a tabela da seção 12 | 5 min |
| Não consegue enviar ou trazer | Guia do Git, seções 22, 28 e 38, com você ao lado, no próprio projeto | 10 min |
| A dupla não terminou as três rotas | O novo plano. A primeira coisa é a busca com o 404; o filtro vem depois | — |

As respostas do álbum: a 7, 404; do Roxo, 200 e a Iara; do Preto, 200 e lista vazia.

**Um terço ou mais das duplas sem o B2?** O problema é da aula, e não das pessoas. A Aula 21 começa com 15 minutos de busca e 404, com todos juntos, e o filtro vira tarefa da dupla.

## 6. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

**Por dupla:**

| Dupla (Pessoa 1 e Pessoa 2) | B1 | B2 | B3 | B4 | B5 | B6 | O que falta, quem, até quando |
|---|---|---|---|---|---|---|---|
| <br> | | | | | | | |
| <br> | | | | | | | |
| <br> | | | | | | | |
| <br> | | | | | | | |

**Por pessoa:**

| Aluno | 404 no 99, na AT03? | Usou a AT07? | Fez a AT06? | Digitou na AT04? | Fato anotado (BE-CS01) |
|---|---|---|---|---|---|
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |

<div style="break-before: page"></div>

## 7. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, uma pergunta e a organização da pessoa. **Individual**, 5 min, sem nota. O docente conta os vermelhos e começa a Aula 21 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 21 | O que se espera ouvir |
|---|---|---|
| 1. 404 ou lista vazia | "Pedi os jogos de xadrez, e não há nenhum. Que código volta?" | 200, com a lista vazia |
| 2. Buscar uma | "O que o `FirstOrDefault` devolve quando ninguém tem aquele número?" | `null` |
| 3. O filtro | "`?estilo=Corrida`. Que nome tem a variável, no método?" | `estilo` |
| 4. O certo e o errado | "A busca do 3 funcionou. Que outro pedido eu faço?" | Um número que não existe |

**A pergunta dos filmes** (404 e 200) é a da AT01, com outro assunto. **Um terço ou mais errou a segunda?** Leve de novo o álbum, por cinco minutos, no começo da Aula 21. Se errou a primeira, é a busca que precisa voltar.

**"Fiz?"** — a pessoa responde sobre o que ela mesma tinha escrito na Aula 19:

| A pessoa escreveu | Você faz |
|---|---|
| "Sim", e dá para ver | Anote o fato na ficha |
| "Não", e diz por quê | Também é um fato bom: ela sabe onde parou. Ajude a escolher uma ação menor |
| "Não lembro o que era" | Devolva a folha da Aula 19 e deixe olhar |
| Deixou em branco | Conversa curta, sem cobrança |

## 8. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| A 12 aparece, e a 99 dá 204 | "O endereço e a busca estão certos." | "O que a tela mostra para quem pediu a 99?" |
| O filtro funciona, e o 400 não aparece | "Você separou as abertas sem ajuda." | "E se a tela escrever o status errado?" |
| Tudo pronto, com *commits* de uma pessoa só | "A API responde tudo o que foi combinado." | "Na Aula 34, cada um é ouvido sozinho. Quem digita na próxima parte?" |
| O bilhete diz "está errado" | "Você achou um problema de verdade." | "Que pedido você fez, o que veio e o que esperava?" |
| Pediu ajuda antes do fim do tempo | "Você avisou quando ainda dava para resolver." | "O que você já tinha tentado? Conte isso primeiro." |
