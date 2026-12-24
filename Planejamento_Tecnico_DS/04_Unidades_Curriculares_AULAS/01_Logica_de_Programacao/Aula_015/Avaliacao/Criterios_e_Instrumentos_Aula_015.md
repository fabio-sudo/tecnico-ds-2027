# Aula 15 — Critérios e instrumentos de avaliação

**LOG-A015 · LOG-SA3 (primeira parte da Etapa 4) · Status de produção: Aguardando validação (v0.1, 24/12/2026)**

Fundamentos:

- projeto, com acompanhamento das etapas (MSEP p. 118);
- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa, no portfólio**, como está na linha LOG-A015 do plano de ensino aprovado. O resultado final de cada critério da SA3 é registrado na Aula 16. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 15) | Quando é avaliado |
|---|---|---|---|---|
| LOG-SA3-CR01 | Dicotômico | LOG-CB03 | Retomado: o `while` que recusa, dentro dos métodos | Etapa 1 (Aula 10) e entrega (Aula 16) |
| LOG-SA3-CR02 | Dicotômico | LOG-CB10, LOG-CB06 | Retomado: o resumo do turno, nos testes | Etapa 2 (Aula 12) e entrega (Aula 16) |
| LOG-SA3-CR03 | Dicotômico | LOG-CB12, LOG-CB09 | Quem tinha ajuste da Etapa 3 mostra na E1 ou na Parte A | Etapa 3 (Aula 14) e entrega (Aula 16) |
| LOG-SA3-CR04 | Gradual | LOG-CB11 | Preparado: dois métodos e duas constantes. **Sem nível hoje** | Nível na Aula 16 |
| LOG-SA3-CR05 | Dicotômico | LOG-CB14 | **Primeira conferência**, na folha do portfólio | Etapa 4 (Aulas 15 e 16); **registro na Aula 16** |
| LOG-SA3-CR06 | Gradual | LOG-CS04 | Sétima observação, sem nível | Ao longo da SA3; nível na Aula 16 |

O texto do LOG-SA3-CR05 é: "O repositório remoto no GitHub tem README e commits correspondentes às quatro etapas."

#### Onde cada parte do CR05 aparece

| No critério | O que olhar | Item da lista |
|---|---|---|
| "O repositório remoto no GitHub" | A página `monitor-de-turno`, na conta do aluno | V4 |
| "tem README" | O texto montado embaixo da lista de arquivos | V3 |
| "e commits correspondentes às quatro etapas" | Em **Commits**: as mensagens da Etapa 1, da Etapa 2, da Etapa 3 e da Etapa 4 | V4 |

## 2. Lista V1 a V6 da AT05

| Item | Descrição |
|---|---|
| **O que será avaliado** | O repositório remoto (LOG-CB14), o código limpo (LOG-CB11) e o cuidado com o que é publicado. |
| **Como será avaliado** | O docente aceita o convite e olha o repositório **pelo site**, do próprio computador (cerca de 2 min por aluno). V1, V2 e V5 são vistos no computador do aluno, durante as Partes D a F. Quem não foi visto é conferido na E7 ou depois da aula, pelo site. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133, e a folha do portfólio (MSEP p. 128). |
| **Evidência esperada** | A página do repositório, com README e commits; o programa que não para com letras; o `git status`; a cópia clonada executando; a parte do aluno na folha. |
| **Estratégia de feedback** | Na hora, uma pergunta por item que falta, sem dar a resposta. Exemplos: "Se eu nunca vi este programa, qual é o primeiro passo?"; "O que o `git status` diz na segunda linha?"; "Este número pode mudar um dia? Onde ele está?". Depois, por escrito, na folha. |
| **Recuperação** | Contínua: a AT07 (roteiro com telas) durante a aula; o que faltar é o ajuste da Etapa 4, feito no início da Aula 16, antes da apresentação (LOG-SA3, seção 18). |

**Procedimento de conferência:**

1. **No site** (V4): a palavra `Private` ao lado do nome; pelo menos 8 commits; as mensagens das quatro etapas; nenhuma pasta `bin` ou `obj`.
2. **No site** (V3): leia o README como quem nunca viu o projeto. Ele responde às cinco perguntas? O exemplo é a tela do programa?
3. **No programa** (V1): opção 1 com `oito`, 2, 68, `quente` e 72,5. Depois, a opção 2: média 70,2; máxima 72,5, na leitura 2; 1 alerta.
4. **No código** (V2): `LerQuantidade` e `LerTemperatura` estão no fim do programa. O 8 e o 150 aparecem só nas constantes.
5. **Pergunte** (V2): "O que o `LerTemperatura` recebe? O que devolve? Por que ela começa com -1?"
6. **No Terminal** (V5): `git status` com `up to date with 'origin/main'` **e** `working tree clean`. A pasta clonada em `LOG\Aula15` executa a opção 4, com total 4.
7. **Antes de o aluno sair** (V6): `git credential-manager github list` não mostra a conta dele, e o site está fora da conta.

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| V1 | Uma letra ou um número fora da faixa não param a opção 1: o programa pergunta de novo, e o resumo sai certo. | | |
| V2 | `LerQuantidade` e `LerTemperatura` são métodos, o 8 e o 150 estão em constantes, e o aluno explica o que cada método recebe e devolve. | | |
| V3 | O README aparece na primeira página do repositório e responde às cinco perguntas, com um exemplo copiado da tela. | | |
| V4 | O repositório está no GitHub, privado, com os commits das quatro etapas. | | |
| V5 | Tudo o que está no computador está no GitHub, e a cópia clonada executa. | | |
| V6 | Não há senha nem dado de pessoa real no código e no README, o docente foi convidado, e a conta foi fechada no computador. | | |

**Do item para o critério.** O LOG-SA3-CR05 fica como **"atende"** quando **V3 e V4** estão em "sim". Se um deles faltar, fica "ainda não", e o que falta é o ajuste pedido na folha, para antes da apresentação.

- **O registro final é na Aula 16.** O ajuste da apresentação vira mais um commit, que também precisa ser enviado.
- **V1 e V2** preparam o LOG-SA3-CR04. **V5** garante que o que foi conferido é o projeto inteiro.
- **V6** não muda o CR05. Um dado pessoal publicado é o **primeiro** ajuste a pedir, na hora e em particular.

**Casos de dúvida** (proposta da v0.1, para validação):

- **O repositório tem menos de 8 commits, mas as quatro etapas estão nas mensagens:** V4 atende. O critério fala das etapas, e não de uma quantidade.
- **O aluno usou o ponto de partida e tem só um commit até a Etapa 3:** V4 "ainda não" para as etapas que faltam no histórico. O aluno não inventa commits antigos: ele escreve no README o que foi feito em cada etapa, e o docente decide o registro com a folha do portfólio, que tem as etapas anteriores.
- **O repositório está público:** V4 "ainda não" nesta aula, com o ajuste na hora (**Settings**, no fim da página **General**). Se a família e a escola autorizaram, é uma escolha válida: registre.
- **O README foi criado no site:** atende V3. Mas o computador ficou sem esse commit, e o próximo push vai ser recusado. Resolva com o aluno antes de ele sair.
- **O README está certo, mas na pasta de dentro:** V3 "ainda não". Ele não aparece na primeira página.
- **O exemplo do README é inventado ou está diferente da tela:** V3 "ainda não". Peça para copiar da tela.
- **O README tem erros de português, mas responde às cinco perguntas:** atende V3. Aponte **um** para corrigir.
- **O aluno não tem conta e usou a pasta no lugar da nuvem:** V4 "ainda não", sem prejuízo dos outros itens. O envio ao GitHub é feito quando a conta estiver liberada (PEN-10).
- **O `git status` diz `up to date`, mas há `modified`:** V5 "ainda não". Falta o commit.
- **O aluno fez um método só, com a pergunta e os limites entre parênteses:** está certo e é até melhor. Atende V2, se ele explica.
- **A letra na opção do menu:** já foi resolvida na Aula 14. Se o programa ainda sai com uma letra, é ajuste da Etapa 3.

## 3. O portfólio da SA3: a Etapa 4

A folha é a mesma da Aula 10: `../../Aula_010/Avaliacao/Portfolio_SA3.md` (e PDF), frente e verso, uma por aluno. **Não há folha nova.** A Etapa 4 ocupa duas aulas:

| Momento | Quem | O que faz |
|---|---|---|
| Aula 15, E6, no fim da AT05 | Aluno | Preenche a parte dele na Etapa 4: a mensagem do commit, o que já funciona e o que aprendeu |
| Fim da Aula 15 | Docente | Recolhe as folhas |
| Até a Aula 16 | Docente | Confere o repositório pelo site e escreve **um** ponto forte e **um** ajuste para fazer antes da apresentação. **A lápis**, anota se V3 e V4 estão em "sim" |
| Aula 16 | Aluno | Faz o ajuste, grava e envia |
| Aula 16 | Docente | Marca o CR05 e registra os níveis do CR04 e do CR06 |

#### Exemplos de devolutiva (para adaptar, sem copiar)

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tudo certo | "Li só o README e consegui executar o seu programa." | "Diga no README o que significa a linha das ignoradas." |
| README incompleto | "O histórico mostra as quatro etapas, em ordem." | "Falta o 'Como executar'. Qual opção eu escolho?" |
| Falta enviar o último commit | "O programa não para mais com letras." | "O GitHub está um commit atrás. O que o `git status` diz?" |

A devolutiva é **individual**: não leia em voz alta nem mostre no projetor.

## 4. Código limpo (LOG-CB11): o que olhar hoje para o LOG-SA3-CR04

O nível do CR04 é registrado **na Aula 16**, com a rubrica de 4 níveis prevista na SA3. Hoje, o docente só anota o que vê.

| A regra, no critério | O que olhar no Monitor | Anotação (aluno) |
|---|---|---|
| "nomes significativos" | Os métodos e as constantes novas dizem o que são? | |
| "métodos curtos com uma responsabilidade" | `LerQuantidade` e `LerTemperatura` só perguntam e devolvem? A opção 1 ficou curta? | |
| "sem números mágicos" | Sobrou algum `8`, `70` ou `150` fora das constantes? | |

## 5. AT02 — O jogo da caça ao README (gameficação)

A AT02 usa a gameficação: jogos com regras e pontuação, com objetivos definidos a partir das capacidades a desenvolver (MSEP p. 123).

| Item | Descrição |
|---|---|
| **O que será avaliado** | LOG-CB14: reconhecer o que o README de um repositório precisa dizer. |
| **Como será avaliado** | Em duplas. No fim de cada rodada, a turma confere, e o docente ouve as respostas. |
| **Instrumento** | O registro da AT02, no caderno. O placar é **só do jogo**: não vira nota nem menção. |
| **Evidência esperada** | As respostas tiradas da carta, o "não está escrito" no lugar certo e a linha que completa uma carta. |
| **Estratégia de feedback** | Imediato: "em que linha da carta está isso?". |
| **Recuperação** | Contínua: as mesmas cinco perguntas voltam na AT03 e no teste do colega, na AT05. |

O docente anota só **quantas duplas** adivinharam respostas na carta B. Se forem mais da metade, retome o slide 17 antes da AT03.

## 6. Autonomia (LOG-CS04): sétima observação

**LOG-CS04 — Demonstrar autonomia** (PC p. 30). Critério gradual LOG-SA3-CR06: "Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis)."

Hoje, o docente só **anota o que observa**, sem atribuir nível. É a última observação antes do registro.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Escreve os três comandos sem olhar a AT03, ou sabe onde olhar | AT04, Parte C | |
| Usa o `Exemplo_LerNivel` como modelo, antes de chamar | AT05, Parte B | |
| Muda o README depois do teste do colega | AT05, Parte C | |
| Lê a mensagem do Git e procura no Guia, seção 28 | AT05, Parte D | |
| Escreve onde travou, onde procurou e o que decidiu | AT05, registro de decisões | |

Quando um aluno chamar, a primeira pergunta é: "**O que a mensagem diz? Onde você já procurou?**".

## 7. Autoavaliação: o semáforo da aula (E7)

Instrumento: a página "Semáforo da aula" do caderno (MSEP p. 129). Cinco frases, 4 min, sem nota. O docente recolhe e conta os vermelhos de cada frase. A Aula 16 começa pela frase com mais vermelhos.

## 8. Observação das atividades de ensino (AT01, AT03, AT04 e AT06)

Formativa, sem registro individual. O docente anota só **quantos** alunos:

- responderam que a Lia perdeu o commit "Recorde", na AT01;
- viram o README do placar no site, no fim da AT03;
- escreveram os três comandos da AT04 sem ajuda;
- fizeram a AT06.

Se menos da metade da turma terminar o passo 3 da AT03 (o primeiro envio), o docente refaz o caminho no projetor antes do README. O README pode ser escrito sem internet.

## 9. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola. **Não anote senhas nem códigos de acesso.**

| Aluno | Usuário no GitHub | AT05: V1 a V6 (quais "sim") | Ajuste pedido | Usou a AT07? | Anotação CR04 | Anotação LOG-CS04 |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |
