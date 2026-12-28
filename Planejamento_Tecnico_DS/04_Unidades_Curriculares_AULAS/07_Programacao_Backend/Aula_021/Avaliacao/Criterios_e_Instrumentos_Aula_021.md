
# Aula 21 — Critérios e instrumentos de avaliação

**BE-A021 · BE-SA4 (Etapa 1) · Status de produção: Aprovado (v0.1, 28/12/2026)**

Fundamentos:

- projeto, com entregas em prazos espaçados e replanejamento (MSEP p. 118-119);
- exposição dialogada, atividade prática e trabalho em grupo (MSEP p. 120-121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA4 (`../../Situacoes_de_Aprendizagem/BE-SA4.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A021 do plano de ensino aprovado. A evidência é a **rota `POST` com validação**, testada no Postman, sem conta, e guardada no arquivo `ApiDaOficina.http`, no GitHub da dupla. Nenhum critério da SA4 é fechado hoje. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA4 aparece

| BE-SA4- | Tipo | Capacidades | Hoje (Aula 21) | Quando é registrado |
|---|---|---|---|---|
| **CR01** | Dicotômico | BE-CT12 | **O `POST` responde 201 e 400, no formato combinado** (AT04 e AT05) | Etapa 1 (Aula 25) e Aula 34 |
| **CR02** | Dicotômico | BE-CT06 | **O que entra é só o que o operador sabe**, e o dado que falta volta 400 (AT01, AT04 e AT05) | Etapa 1 (Aula 25) e Aula 34 |
| CR03 | Dicotômico | BE-CT13 | Uma regra que falta é **encontrada** e vira cartão (AT05, pedido 7) | Etapa 2 (Aula 29) e Aula 34 |
| CR04 | Dicotômico | BE-CT09 | — | Etapa 3 (Aula 33) e Aula 34 |
| CR05 | Dicotômico | BE-CT05 | A API roda nos dois computadores (AT04, Parte D) | Aula 34 |
| CR06 | Dicotômico | BE-CT02 | — | Etapa 2 (Aula 29) e Aula 34 |
| CR07 | Gradual | BE-CT07, BE-CT03 | — | Da Aula 23 em diante; nível na Aula 34 |
| CR08 | Gradual | BE-CS01 | Terceiro dia de fatos anotados (AT04) | Nível **parcial** no fim de cada etapa; final na Aula 34 |

As capacidades técnicas da aula são **BE-CT12** e **BE-CT06**. O texto oficial de cada critério está na BE-SA4, seção 14.

## 2. O que olhar em cada atividade

| Atividade | O que olhar | Capacidade |
|---|---|---|
| AT01 | A pessoa separa o que se informa do que o sistema decide | BE-CT06 |
| AT02 | Nos cartões recusados, nada é escrito e a senha não anda | BE-CT06, BE-CT12 |
| AT03 | O palpite escrito **antes**; a explicação do `static`; a mensagem que diz o que fazer | BE-CT12 |
| AT04 | A `NovaOrdem` com dois dados; 201 e 400 como na tabela | BE-CT12, BE-CT06 |
| AT05 | A lista C1 a C6; a PRENSA-99 vira cartão | BE-CT12, BE-CT06 |

<div style="break-before: page"></div>

## 3. A lista da aula: C1 a C6

É a lista da AT05. A dupla marca primeiro, e o docente confere. É a **terceira peça do portfólio** da SA4 (MSEP p. 128): "Abrir uma ordem, com 400 para dado inválido".

| Item | Atende quando... | Como conferir em 20 segundos |
|---|---|---|
| C1 | `POST /api/ordens` com os dois dados volta 201, a ordem criada e a etiqueta `Location` | Aba **Headers** da resposta |
| C2 | a ordem nova aparece na lista, com número novo e status `Aberta` | **Peça a lista depois do `POST`.** O 201 sozinho não prova nada |
| C3 | sem equipamento ou sem problema volta 400, com um aviso claro, e nada é guardado | Mande `{}`. Leia os avisos em voz alta |
| C4 | o operador não consegue escolher o número nem o status | O pedido 5 da AT05: volta `Aberta`, com o próximo número |
| C5 | o `.http`, a `ROTAS.md` e o `QUADRO.md` dizem o que a API faz hoje | Abrir no site: quatro pedidos novos; mais uma "pronta"; o cartão em Feito |
| C6 | há *commit* das **duas** pessoas hoje, e a API roda nos dois computadores | A lista de *commits* no site; as duas janelas pretas |

**A conferência leva uns 2 minutos por dupla.** C1 a C4 podem ser vistos na folha da **outra** dupla: ela já testou. Confira só o que ficou em dúvida. C5 e C6 podem ser vistos depois, pelo site.

**Faltou item?** A dupla escreve o novo plano na AT04. A peça fica **completa** até o começo da Aula 22, que muda e apaga ordens.

**Casos de dúvida** (propostas da v0.1, aprovadas em 28/12/2026):

- **O 201 vem, e a lista não muda:** C1 atende, e C2 ainda não. Pergunte: "quem levou o caderno?".
- **`return Ok(ordem)`, com 200:** C1 ainda não atende. A tabela combina 201 e o endereço.
- **O aviso é o do próprio .NET, em inglês:** C3 ainda não atende. O operador não entende. Falta o `ErrorMessage`.
- **O aviso diz "Dado obrigatório":** C3 ainda não atende. Qual dado?
- **A API recusa o esperto com 400, no lugar de ignorar:** C4 atende. O operador não escolheu.
- **A PRENSA-99 entra:** não conta contra a dupla. A tabela de hoje não pede essa conferência. O que conta é o cartão novo no quadro.
- **O número sai do tamanho da lista:** com `ordens.Count + 1`, a ordem nova recebe o 9, que já existe, e C2 ainda não atende. Com outra conta, que dê 16, atende hoje. Anote para a Aula 22: com o `DELETE`, vai repetir.
- **A dupla usou um `if` no método, no lugar do `[Required]`:** se volta 400 com aviso claro, C3 atende. Mostre a etiqueta como um jeito mais curto.
- **O arquivo `.http` está certo, mas ninguém clicou em "Enviar solicitação":** C5 atende. Os pedidos foram testados no Postman.
- **Um assistente de IA escreveu o método:** peça que cada pessoa diga **por que a lista tem `static`**. A capacidade é desenvolver a API, e isso inclui explicar o que ela faz.

<div style="break-before: page"></div>

## 4. Autogestão: o que observar hoje (BE-SA4-CR08)

A rubrica de quatro níveis é a da Aula 19 (`../../Aula_019/Avaliacao/Criterios_e_Instrumentos_Aula_019.md`, seção 4). Os fatos vão para a folha 1 do `../../Aula_019/Avaliacao/Acompanhamento_SA4.md`. **Hoje também não há nível.**

| O que observar | Onde |
|---|---|
| Fez o que tinha escrito no fechamento da Aula 20 | Página de fechamento: "Fiz?" |
| Passou o cartão para FAZENDO **antes** de começar | AT04, Combinem |
| Fez o `git pull` sem ninguém lembrar | AT04, Partes B e C |
| Avisou que ia atrasar enquanto ainda dava tempo | AT04 |
| Anotou a PRENSA-99 no quadro, no lugar de deixar para lá | AT05 |
| Recebeu o bilhete e corrigiu, sem se defender | AT05 |

**Olhe primeiro quem você ainda não observou.** Na Aula 25, cada pessoa precisa de fatos anotados para receber um nível parcial.

**BE-SA3-CR05 (autonomia):** hoje termina a observação de quem estava nos níveis 1 ou 2. Olhe a AT03: a pessoa leu o aviso que voltou em `errors` antes de chamar? Registre o que viu na ficha da SA3 e converse com ela na Aula 22.

## 5. Recuperação

A situação prevê: "Contínua: cada etapa é revista antes da seguinte, com devolutiva por critério" (BE-SA4, seção 18; MSEP p. 157).

| O que apareceu | O que fazer | Tempo |
|---|---|---|
| Põe o número ou o status no formulário | A tela do personagem, com outro caso: abrir uma conta num jogo. "Quem escolhe o número da conta?" | 5 min |
| Não entende o `static` | A rodada 1 do balcão, com dois cartões e duas folhas, de novo | 5 min |
| Não conseguiu fazer o `POST` | A AT07, no lugar da Parte A e do começo da B, ou como estudo antes da Aula 22 | 25 min |
| Fez o `POST`, e o dado que falta passa | A pessoa acha a causa sozinha, com a seção 6 do Material Teórico | 5 min |
| As mensagens não ajudam | Ler em voz alta para alguém de outra dupla, que diz o que faria | 3 min |
| Não consegue enviar ou trazer | Guia do Git, seções 22, 28 e 38, com você ao lado, no próprio projeto | 10 min |
| A dupla não terminou a rota | O novo plano. A primeira coisa é o 201 com a ordem na lista; as regras vêm depois | — |

**Um terço ou mais das duplas sem o C2?** O problema é da aula, e não das pessoas. A Aula 22 começa com 15 minutos de `POST` e `static`, com todos juntos, e o `PUT` fica por último.

## 6. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

**Por dupla:**

| Dupla (Pessoa 1 e Pessoa 2) | C1 | C2 | C3 | C4 | C5 | C6 | O que falta, quem, até quando |
|---|---|---|---|---|---|---|---|
| <br> | | | | | | | |
| <br> | | | | | | | |
| <br> | | | | | | | |
| <br> | | | | | | | |

**Por pessoa:**

| Aluno | A Nina na lista e o 400, na AT03? | Usou a AT07? | Fez a AT06? | Digitou na AT04? | Fato anotado (BE-CS01) |
|---|---|---|---|---|---|
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |

<div style="break-before: page"></div>

## 7. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, uma pergunta e a organização da pessoa. **Individual**, 5 min, sem nota. O docente conta os vermelhos e começa a Aula 22 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 22 | O que se espera ouvir |
|---|---|---|
| 1. A pessoa manda, a API decide | "Vou publicar um vídeo. Quem escolhe o título? E o número de curtidas?" | A pessoa; o sistema |
| 2. O método que cria | "Criei uma playlist. Que código volta, e o que vem no `Location`?" | 201; o endereço da playlist nova |
| 3. O `static` | "Deu 201, e a lista não mudou. Que palavra pode faltar?" | `static` |
| 4. A regra e a mensagem | "Faltou o título do vídeo. Que mensagem você escreveria?" | Uma que diga o que fazer: "Escreva o título." |

**A pergunta do filme** (400, nenhum, a API) junta a AT01 e a AT02, com outro assunto. **Um terço ou mais disse que o filme entrou?** Leve de novo os cartões 3 e 4 do balcão, por cinco minutos, no começo da Aula 22.

**"Fiz?"** — a pessoa responde sobre o que ela mesma tinha escrito na Aula 20:

| A pessoa escreveu | Você faz |
|---|---|
| "Sim", e dá para ver | Anote o fato na ficha |
| "Não", e diz por quê | Também é um fato bom: ela sabe onde parou. Ajude a escolher uma ação menor |
| "Não lembro o que era" | Devolva a folha da Aula 20 e deixe olhar |
| Deixou em branco | Conversa curta, sem cobrança |

## 8. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| 201, e a lista continua com oito | "O pedido e a resposta estão como combinado." | "A ordem 16 existe? Peça a lista e me diga." |
| A regra funciona, e o aviso é "inválido" | "A API já não aceita ordem incompleta." | "O que o operador faz depois de ler isso?" |
| O formulário tem o status | "Você pensou em todos os dados da ordem." | "Quem abre a ordem já sabe que ela está concluída?" |
| Tudo pronto, com *commits* de uma pessoa só | "A API responde tudo o que foi combinado." | "Na Aula 34, cada um é ouvido sozinho. Quem digita na próxima parte?" |
| Achou a PRENSA-99 e quis corrigir na hora | "Você testou o que ninguém tinha pensado." | "Escreva o cartão. Na Aula 23, essa regra tem um lugar certo." |
