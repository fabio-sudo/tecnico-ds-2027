
# Aula 19 — Critérios e instrumentos de avaliação

**BE-A019 · BE-SA4 (Etapa 1) · Status de produção: Aprovado (v0.1, 28/12/2026)**

Fundamentos:

- projeto, com entregas em prazos espaçados e replanejamento (MSEP p. 118-119);
- exposição dialogada, atividade prática e trabalho em grupo (MSEP p. 121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127), portfólio (MSEP p. 128) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA4 (`../../Situacoes_de_Aprendizagem/BE-SA4.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A019 do plano de ensino aprovado. As evidências são três: o **quadro do projeto**, a **tabela de rotas** e o **projeto no GitHub**. Nenhum critério da SA4 é fechado hoje. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA4 aparece

| BE-SA4- | Tipo | Capacidades | Hoje (Aula 19) | Quando é registrado |
|---|---|---|---|---|
| CR01 | Dicotômico | BE-CT12 | A primeira rota responde (AT05) | Etapa 1 (Aula 25) e Aula 34 |
| CR02 | Dicotômico | BE-CT06 | **A tabela de rotas nasce** (AT02) | Etapa 1 (Aula 25) e Aula 34 |
| CR03 | Dicotômico | BE-CT13 | A regra aparece na tabela: concluir pede técnico e data | Etapa 2 (Aula 29) e Aula 34 |
| CR04 | Dicotômico | BE-CT09 | — | Etapa 3 (Aula 33) e Aula 34 |
| CR05 | Dicotômico | BE-CT05 | Ensaio: a Pessoa 2 roda só com o README (AT05, Parte C) | Aula 34 |
| CR06 | Dicotômico | BE-CT02 | — | Etapa 2 (Aula 29) e Aula 34 |
| CR07 | Gradual | BE-CT07, BE-CT03 | — | Da Aula 23 em diante; nível na Aula 34 |
| **CR08** | Gradual | BE-CS01 | **Primeiros fatos anotados** (AT03 e AT05) | Nível **parcial** no fim de cada etapa; final na Aula 34 |

O texto oficial de cada critério está na BE-SA4, seção 14. No caderno, página 2, a turma lê os oito com palavras simples.

## 2. O que olhar em cada atividade

| Atividade | O que olhar | Capacidade |
|---|---|---|
| AT01 | A pessoa diz por que os dois endereços diferentes não funcionam | BE-CT06 |
| AT02 | A lista T1 a T5 | BE-CT06 |
| AT03 | O "pronto quando" dá para conferir só olhando | BE-CS01 |
| AT04 | O palpite do endereço, escrito **antes** do teste | BE-CT05, BE-CT12 |
| AT05 | A lista G1 a G6 | BE-CT05, BE-CT06, BE-CT12, BE-CS01 |

## 3. As duas listas da aula

### A tabela de rotas (AT02): T1 a T5

Outra dupla confere primeiro. O docente passa nas mesas e olha **a linha de abrir e a de concluir**: são as que mais mostram.

| Item | Atende quando... | Se falta, pergunte |
|---|---|---|
| T1 | todo endereço começa com `/api` e diz a coisa, no plural, sem verbo | "O verbo já está em algum lugar. Onde?" |
| T2 | o método combina com a ação de cada linha | "O que muda na ordem: nada, um pedaço ou tudo?" |
| T3 | "Entra" diz o quê e **onde** | "Isso vai no caminho, no filtro ou no corpo?" |
| T4 | "A API faz" começa com verbo, e a de concluir cita o técnico e a data | "O que o supervisor disse sobre concluir?" |
| T5 | "Sai" tem o código, também quando dá errado | "E se a ordem 12 não existir?" |

<div style="break-before: page"></div>

### O projeto da dupla (AT05): G1 a G6

É a **primeira peça do portfólio** da SA4 (MSEP p. 128).

| Item | Atende quando... | Como conferir em 20 segundos |
|---|---|---|
| G1 | `GET /api/equipamentos` volta 200 e a lista, em JSON | Atualizar a página, na tela da dupla |
| G2 | o repositório é privado, não tem `bin` nem `obj`, e há *commit* das duas pessoas | A página do repositório: a palavra *Private*, as pastas e a lista de *commits* |
| G3 | a API roda nos dois computadores, e o segundo veio do `git clone` | Ver as duas janelas pretas |
| G4 | `ROTAS.md` tem as oito rotas, iguais às da turma | Abrir no site: ele mostra a tabela pronta |
| G5 | `QUADRO.md` tem quem faz e o "pronto quando"; os cartões de hoje estão no lugar certo | Abrir no site |
| G6 | o `README` diz como executar, com a porta certa | Comparar com a janela preta |

**A conferência leva uns 2 minutos por dupla.** Peça que a Pessoa 2 mostre a API e que a Pessoa 1 explique a tabela: cada um mostra o que o **outro** fez. Turma grande? Confira G2, G4, G5 e G6 depois da aula, pelo site, se a dupla convidou você. G1 e G3 precisam da dupla.

**Faltou item?** A dupla escreve o novo plano no caderno: o que falta, quem faz, até quando. A peça fica **completa** até o começo da Aula 20.

**Casos de dúvida** (propostas da v0.1, aprovadas em 28/12/2026):

- **O endereço da tabela da dupla é bom, mas diferente do da turma:** T1 e T2 atendem. No projeto, usa-se o da turma: combinado é combinado.
- **`PUT` para concluir:** aceite na AT02, se a dupla mandar a ordem inteira. Pergunte o que acontece se ela esquecer um campo. A tabela da turma usa `PATCH`.
- **`DELETE` devolve 200 no lugar de 204:** aceite na AT02. Os dois existem. A turma combinou 204.
- **Uma pessoa sem conta no GitHub:** G2 e G3 ficam para a Aula 20, sem prejuízo. O plano B, seção 3, mostra como seguir (PEN-10).
- **Trio:** a terceira pessoa também clona e também faz um *commit*. O cartão dela é o `QUADRO.md`.
- **Os dois *commits* saíram com o mesmo nome:** alguém não configurou o nome no próprio computador (Aula 1). Corrige daqui para a frente; não se reescreve o histórico.
- **Um assistente de IA escreveu a tabela:** a dupla sabe explicar a linha de concluir? Peça a explicação às duas pessoas. A capacidade é **definir**, e não digitar.

<div style="break-before: page"></div>

## 4. Autogestão: a rubrica (BE-SA4-CR08)

**BE-CS01 — Demonstrar autogestão** (PC p. 49), capacidade socioemocional da SA4. O critério: "Autogestão: mantém o quadro em dia, cumpre as entregas parciais e replaneja quando atrasa (rubrica de 4 níveis)."

| Nível | O quadro | As entregas | Quando atrasa |
|---|---|---|---|
| 4 — Plenamente desenvolvida | Em dia **sem lembrete**. O "pronto quando" é conferido antes de mudar o cartão de lugar | No combinado. Prepara antes o que o outro vai precisar | **Avisa antes** do prazo e já traz o novo plano: o quê, quem e até quando |
| 3 — Desenvolvida | Em dia na maior parte das vezes. Um lembrete resolve | No combinado, ou com atraso avisado | Escreve o novo plano quando percebe o atraso |
| 2 — Em desenvolvimento | Atualiza quando o docente pede | Parte fica para depois, sem aviso | Só replaneja com ajuda, ou promete sem dizer quando |
| 1 — Não desenvolvida | O quadro não mostra o que está acontecendo | Não sabe dizer o que falta | Esconde o atraso, ou espera que o outro resolva |

**Regras de uso** (propostas da v0.1, aprovadas em 28/12/2026):

- **O nível é da pessoa,** e não da dupla. O quadro é dos dois; o que cada um faz com ele, não.
- **Hoje não há nível.** São os primeiros fatos. O primeiro nível **parcial** é dado no fim da Etapa 1, na Aula 25, e conversado com a pessoa.
- **Atrasar não é nível 1.** Quem atrasa, avisa e replaneja está no nível 3 ou 4. O projeto (MSEP p. 119) prevê o redirecionamento das ações.
- **Fazer tudo sozinho não é nível 4.** Quem faz o cartão do outro sem combinar atropelou o quadro.
- **Sem fato anotado, sem nível.** Deixe em branco e observe na aula seguinte.
- **Sem computador ou internet em casa** não é falta de autogestão. Os combinados precisam caber no que a pessoa tem: conversa **em particular**.
- **Adequação:** para quem precisa de apoio na organização, combine **antes** o que será observado, com a equipe pedagógica (PEN-07). Um cartão por vez, com lembrete marcado, pode ser o combinado.

**O que observar hoje:**

| O que observar | Onde |
|---|---|
| Perguntou "este cartão precisa de outro pronto?" | AT03 |
| Escreveu um "pronto quando" que outra pessoa consegue conferir | AT03 |
| Assumiu um cartão com o próprio nome | AT03 e AT05 |
| As duas pessoas trabalharam ao mesmo tempo na Parte B | AT05 |
| Disse que ia atrasar **antes** do fim do tempo | AT05 |
| Escreveu o que falta, quem faz e até quando | AT05, Parte D |

**Como anotar:** "aos 40 minutos, avisou que o README não ficaria pronto e marcou para terça, antes da aula" ajuda. "É organizado" não ajuda.

**A ficha para as 16 aulas** é o `Acompanhamento_SA4.md`: os fatos da autogestão, o portfólio das quatro etapas e os combinados. Imprima uma vez e use até a Aula 34.

## 5. Recuperação

**Hoje não há critério a recuperar na SA4.** A situação prevê: "Contínua: cada etapa é revista antes da seguinte, com devolutiva por critério" (BE-SA4, seção 18; MSEP p. 157). Veja o que fazer com o que aparecer hoje:

| O que apareceu | O que fazer | Tempo |
|---|---|---|
| Não separa o que entra do que sai | Uma linha com um jogo: "Para **pôr um jogo na lista**, o que eu preciso contar?". Material Teórico, seção 3 | 5 min |
| Põe verbo no endereço | Três endereços para consertar: `GET /api/verJogos`, `POST /api/novoJogo`, `DELETE /api/apagarJogo?n=2` | 5 min |
| Não conseguiu fazer a rota do líder | A AT07, no lugar das Partes C e D, ou como estudo antes da Aula 20 | 25 min |
| Não consegue clonar ou enviar | Guia do Git, seções 21 a 28, com você ao lado, no próprio projeto | 10 min |
| O projeto da dupla não ficou pronto | O novo plano da Parte D. Ajude a dupla a escolher **um** item por vez | — |

Os três endereços consertados: `GET /api/jogos`, `POST /api/jogos`, `DELETE /api/jogos/2`.

**O que ficou aberto na SA3** (Critérios da Aula 18, seção 7):

- A `Devolutiva_Individual_SA3` é entregue **hoje, na E1**, em mãos.
- Quem está com o **BE-SA3-CR02** aberto (criar, rodar e instalar) precisa dele antes de o projeto andar. Se não deu tempo antes desta aula, essa pessoa é a **Pessoa 1** da AT05: cria o projeto, com você por perto. Observe os verbos que faltaram e registre com a data.
- Quem está nos níveis 1 ou 2 do **BE-SA3-CR05** (autonomia) é observado nas Aulas 19 a 21. Hoje, olhe a AT05: a dupla leu a seção 10 do Material Teórico antes de chamar?

**Um terço ou mais das duplas sem o projeto no GitHub?** O problema é da aula, e não das pessoas. A Aula 20 começa com 15 minutos de Git com todos juntos, e o filtro das ordens fica para o começo da Aula 21.

<div style="break-before: page"></div>

## 6. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

**Por dupla:**

| Dupla (Pessoa 1 e Pessoa 2) | T1 a T5: falta | G1 | G2 | G3 | G4 | G5 | G6 | O que falta, quem, até quando |
|---|---|---|---|---|---|---|---|---|
| <br> | | | | | | | | |
| <br> | | | | | | | | |
| <br> | | | | | | | | |
| <br> | | | | | | | | |

**Por pessoa:**

| Aluno | `/api/times/lider`, sozinho? | Usou a AT07? | Fez a AT06? | Fato anotado (BE-CS01) | SA3 ainda aberta |
|---|---|---|---|---|---|
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |
| <br> | | | | | |

<div style="break-before: page"></div>

## 7. Autoavaliação: o semáforo (E7)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, uma pergunta e a organização da pessoa. **Individual**, 5 min, sem nota. O docente conta os vermelhos e começa a Aula 20 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 20 | O que se espera ouvir |
|---|---|---|
| 1. Entra, faz, sai | "`GET /api/ordens?status=Aberta`. O que entra, e onde?" | O status, no filtro |
| 2. Projeto e rota | "O endereço está certo, e dá 404. Que palavra pode faltar na classe?" | `public` |
| 3. As linhas do endereço | "`[Route("api/partidas")]` e `[HttpGet("hoje")]`. Que endereço dá?" | `/api/partidas/hoje` |
| 4. GitHub | "A sua dupla enviou uma parte nova. Que comando traz para você?" | `git pull` |

**A pergunta dos tornos** (`GET /api/equipamentos?tipo=Torno`) mostra se a pessoa já separa filtro de caminho. É o assunto da Aula 20. **Um terço ou mais errou?** A Aula 20 abre com a questão 4 do diagnóstico da Aula 13, "ler uma consulta", como já estava previsto.

**"A minha organização"** é o começo do CR08, e não uma prova dele:

| A pessoa escreveu | Você faz |
|---|---|
| Um cartão, uma ação e um lugar ("vou aceitar o convite em casa, hoje") | Pergunte na Aula 20 se deu certo |
| "Vou estudar" | "Estudar o quê? Escolha uma página" |
| "O projeto está com a minha dupla" | "E no GitHub?" É o motivo de os dois terem a cópia |
| Deixou em branco | Conversa curta, sem cobrança. Pode ser que não tenha entendido o cartão |

## 8. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Tabela completa, sem os códigos de erro | "Quem faz a tela já sabe o que pedir." | "E se a ordem não existir? O que a tela recebe?" |
| Concluir sem técnico e data | "O método está certo: muda só um pedaço." | "Releia a fala do supervisor. O que ele disse sobre concluir?" |
| "Pronto quando a rota funcionar" | "Você já pensou em como terminar." | "O que eu veria na tela, se ela funcionasse?" |
| A rota funciona, mas o endereço não é o da tabela | "O *controller* está bem escrito." | "Uma pessoa com a tabela na mão conseguiria usar?" |
| Uma pessoa fez tudo | "O projeto está inteiro no GitHub." | "Qual cartão é do outro? Na próxima aula, quem digita é ele." |
| Atrasou e escreveu o novo plano | "Vocês viram o atraso hoje, e não na Aula 25." | "O que mais dá para adiantar até lá?" |
