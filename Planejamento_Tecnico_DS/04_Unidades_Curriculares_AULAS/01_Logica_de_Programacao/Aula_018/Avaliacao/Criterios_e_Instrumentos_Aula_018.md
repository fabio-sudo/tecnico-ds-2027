# Aula 18 — Critérios e instrumentos de avaliação

**LOG-A018 · LOG-SA4 (aula 2 de 4) · Status de produção: Aprovado (v0.1, 24/12/2026)**

Fundamentos:

- funções da avaliação (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- mediação (MSEP p. 152);
- feedback e recuperação (MSEP p. 157-158);
- critérios, instrumentos, evidências e recuperação da SA4 (`../../Situacoes_de_Aprendizagem/LOG-SA4.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha LOG-A018 do plano de ensino aprovado. O **LOG-SA4-CR01 é registrado hoje**, porque a evidência, o *pull request*, nasce hoje. Quem não atingir tem mais duas aulas para mostrar. **A conversão em menção ou nota depende do Regimento da unidade (PEN-04).**

## 1. Onde cada critério da SA4 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 18) | Quando é fechado |
|---|---|---|---|---|
| LOG-SA4-CR01 | Dicotômico | LOG-CB14 | **Registrado**, com a lista P1 a P5 | Hoje; quem faltou refaz na Aula 19 ou na 20 |
| LOG-SA4-CR02 | Dicotômico | LOG-CB14, LOG-CB13 | Não aparece. Os três rascunhos se juntam sem conflito, de propósito | Aula 19 (conflito) |
| LOG-SA4-CR03 | Dicotômico | LOG-CB09 | Não aparece. O trio pode completar o Quadro da Aula 17 | Parecer, na Aula 20 |
| LOG-SA4-CR04 | Gradual | LOG-CB11 | **Primeira amostra**, com nível provisório | Aula 20, com a melhor revisão das Aulas 18 a 20 |
| LOG-SA4-CR05 | Gradual | LOG-CS03 | **Segunda observação**, sem nível | Ao longo da SA4; nível no fechamento |

## 2. LOG-SA4-CR01 — A lista do *pull request*

"Abre pull request com título e descrição da mudança e responde aos comentários da revisão."

| Item | Descrição |
|---|---|
| **O que será avaliado** | O pedido para juntar e a resposta à revisão (LOG-CB14). |
| **Como será avaliado** | O docente abre, no site, os três *pull requests* de cada trio. Eles continuam lá depois de juntados, em **Pull requests**, **Closed**. Cerca de 2 min por aluno, depois da aula. |
| **Instrumento** | Lista de verificação (escala de cotejo), MSEP p. 129-133. A mesma lista está na última folha do caderno, e o aluno se confere antes. |
| **Evidência esperada** | O *pull request*, com a conversa. Sem internet, a Folha do Pull Request. |
| **Estratégia de feedback** | Durante a aula, uma pergunta: "quem lê só o título sabe o que mudou?"; "como o seu colega repete o seu teste?"; "este comentário ficou sem resposta?". Depois da aula, um comentário do docente no próprio *pull request*, com um ponto forte e um passo para a próxima vez. |
| **Recuperação** | Contínua: completar o que faltou no mesmo *pull request* (o título, a descrição e as respostas podem ser editados depois de juntar) ou abrir o próximo, na Aula 19, com a AT07 ao lado (LOG-SA4, seção 18). |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| P1 | O *pull request* sai de uma *branch* do aluno para a `main`. | | |
| P2 | O título diz o que mudou, sem precisar abrir o código. | | |
| P3 | A descrição diz o que mudou, por que e como foi testado, com o resultado do teste. | | |
| P4 | Todo comentário da revisão tem uma resposta do aluno. | | |
| P5 | Cada comentário levou a uma correção, na mesma *branch*, ou a um motivo escrito para não corrigir. | | |

**Do item para o critério.** Atende o LOG-SA4-CR01 quem tem os **cinco** itens em "sim". O critério é dicotômico: não há meio atendimento.

**Casos de dúvida** (proposta da v0.1, aprovada em 24/12/2026):

- **A descrição foi copiada do arquivo da melhoria:** P3 "ainda não", se só repete a frase "Para que serve". Peça a parte do teste com as palavras do aluno.
- **O título é a mensagem do commit:** atende P2. A mensagem que vem no arquivo já diz o que mudou.
- **"Testei e funcionou":** P3 "ainda não". Pergunte: "o que você executou, e o que apareceu?".
- **O aluno discordou e não mudou o código:** atende P4 e P5, se escreveu o motivo.
- **Respondeu só com um emoji ou com "ok":** P4 "ainda não". A resposta diz o que foi feito.
- **Corrigiu, mas não respondeu:** P5 "sim", P4 "ainda não". Dá para completar em um minuto.
- **O colega não deixou nenhum comentário:** o aluno não pode ser prejudicado. O docente deixa um comentário, e o aluno responde.
- **O aluno juntou antes da revisão:** peça que o colega comente no pedido já juntado. A correção vai num novo *pull request*.
- **Gravou direto na `main`:** P1 "ainda não". A saída está no Guia do Git, seção 30.
- **O grupo tem quatro pessoas:** cada uma precisa do seu *pull request*. A quarta recebe a melhoria 4 (`Material_do_Docente/Grupo_de_Quatro/melhoria_4.txt`).

## 3. LOG-SA4-CR04 — A rubrica da revisão

**LOG-CB11 — Aplicar técnicas de código limpo (*clean code*)** (PC p. 30). Critério gradual: "A revisão de código aponta problemas de código limpo com sugestões concretas (rubrica de 4 níveis)."

| Nível | O que se vê nos comentários da pessoa |
|---|---|
| 4 — Plenamente desenvolvida | Acha os problemas mais importantes e, em cada um, diz o que viu, **o que pode dar errado** e uma sugestão que resolve. Também diz o que está bom, com o motivo. |
| 3 — Desenvolvida | Acha pelo menos dois problemas de código limpo e, em cada um, dá uma sugestão que o colega consegue aplicar. O porquê pode ser curto. |
| 2 — Em desenvolvimento | Aponta um problema de código limpo com sugestão, ou aponta mais de um sem dizer o que fazer. |
| 1 — Não desenvolvida | Os comentários não apontam problema de código limpo ("legal", "arruma isso"), ou não há comentário. |

Os nomes dos níveis são os das rubricas anteriores. As três regras são as da Aula 14: **o nome diz o que é**; **sem número solto**; **método curto, com uma tarefa só, sem bloco repetido**.

- **Hoje o nível é provisório.** O registro final é o da **melhor** revisão das Aulas 18 a 20.
- **O nível é de quem revisa**, e não de quem escreveu o rascunho. Os rascunhos têm problemas de propósito.
- **O que há para achar** em cada rascunho está no Gabarito, seção 5.
- **Achou algo que não está no gabarito?** Conta, se o motivo faz sentido.
- **Um comentário sobre espaço em branco ou gosto pessoal** não conta como problema de código limpo.
- **Um comentário errado, dito com respeito**, não baixa o nível dos certos. Converse: a resposta do colega já faz parte da aprendizagem.

A AT04 prepara este critério, com código de mentira. Ela não é registrada.

## 4. Inteligência emocional (LOG-CS03): segunda observação

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30). Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."

Instrumento: ficha de observação (MSEP p. 127). Hoje, o docente **anota o que observa**, sem atribuir nível. A primeira observação foi na Aula 17.

| O que observar | Onde | Anotação (aluno) |
|---|---|---|
| Comenta a linha, e não a pessoa | AT04, Parte B; AT05, Parte A | |
| Diz o que está bom no trabalho do colega, com o motivo | AT05, Parte A | |
| Lê todos os comentários antes de responder | AT05, Parte B | |
| Discorda com motivo, sem se defender do tom | AT05, Parte B | |
| Pergunta quando não entende, em vez de ignorar | AT05, Parte B | |

Os comentários ficam escritos no site: dá para conferir depois. Quando um comentário ofender, a pergunta é: "**qual é a linha? O que você quer que mude?**". Peça para editar o comentário (três pontinhos, **Edit**) e converse em particular. Se o assunto continuar, siga a orientação da equipe pedagógica (PEN-13).

## 5. Autoavaliação (E8)

Instrumentos: a lista "Confira o seu *pull request*" e o "Semáforo da aula", na última folha do caderno (MSEP p. 129). Sem nota. O docente recolhe, conta os vermelhos de cada frase e lê a última linha: o comentário que ajudou. A Aula 19 começa pela frase com mais vermelhos.

## 6. Observação das atividades de ensino (AT01, AT02 e AT04)

Formativa, sem registro individual. O docente anota só **quantos**:

- alunos acertaram o palpite do passo 5 da AT01, e quantos souberam dizer onde a mudança estava;
- trios terminaram a AT02 com os três computadores prontos;
- trios separaram "vago" de "ofende" sem ajuda, na AT04;
- comentários da AT04, Parte B, tinham as três partes.

Se menos da metade souber dizer onde a mudança estava, repita a troca de *branch* no projetor antes da AT03.

## 7. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola. **Não anote senhas.**

#### Por trio

| Trio | Endereço do repositório | PRs juntados (0 a 3) | Trouxe a `main` nos três computadores? | O que retomar na Aula 19 |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

#### Por aluno

| Aluno | Trio e número | Nº do PR | P1 a P5 (quais "sim") | CR01 (A ou N) | CR04 (nível provisório) | Usou a AT07? | Anotação LOG-CS03 |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
