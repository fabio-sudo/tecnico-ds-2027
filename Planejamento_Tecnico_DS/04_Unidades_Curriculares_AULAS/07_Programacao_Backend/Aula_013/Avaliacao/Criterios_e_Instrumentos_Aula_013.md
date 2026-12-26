# Aula 13 — Critérios e instrumentos de avaliação

**BE-A013 · BE-SA3 (Etapa 1) · Status de produção: Aguardando validação (v0.1, 26/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- dinâmica de grupo, exposição dialogada e atividade prática (MSEP p. 121);
- funções da avaliação: diagnóstica e formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **diagnóstica (retomada do 1º semestre) e formativa**, como está na linha BE-A013 do plano de ensino aprovado. **Nada do que acontece hoje vira nota.** A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. A diagnóstica (AT02) e as duplas novas

| Item | Descrição |
|---|---|
| **O que será avaliado** | O que ficou de BE-CT01 (classes, listas e JSON) e do uso do Git, depois das férias. |
| **Como será avaliado** | Individual, no papel, em 10 min, sem consulta. Conferência coletiva em 5 min. |
| **Instrumento** | As seis questões da AT02. **Sem nota e sem soma de pontos.** |
| **Evidência esperada** | As seis respostas. "Não lembro" é uma resposta. |
| **Estratégia de feedback** | Imediato: a conferência com a turma. Individual: uma conversa curta, durante a AT05, com quem deixou quase tudo em branco. |
| **Recuperação** | Aquecimentos de 5 minutos nas próximas aulas, com o assunto em que mais gente tropeçou. |

### Contagem da turma

Conte **pessoas por questão**, e não pontos por pessoa. A sugestão de quando voltar é uma proposta da v0.1.

| Questão | Assunto | Acertaram | Em parte | Não lembraram | Se metade ou mais não acertou |
|---|---|---|---|---|---|
| 1 | Cada objeto guarda os seus dados | | | | Aquecimento na Aula 14: dois quadrados no quadro |
| 2 | Quem pode mudar um dado | | | | Aquecimento na Aula 21, quando a API recebe dados e precisa recusar os errados |
| 3 | Cada tipo responde do seu jeito | | | | Aquecimento na Aula 16 |
| 4 | Ler uma consulta | | | | Aquecimento na Aula 20, quando a API lista e busca ordens |
| 5 | As regras do JSON | | | | **Aquecimento na Aula 14**: o JSON aparece em toda a SA3 |
| 6 | O ciclo do Git | | | | Aquecimento na Aula 17: o projeto novo vai para o repositório |

**O que conta como "em parte":** na 1, acertar a tela e errar a quantidade de objetos; na 2, dizer "não pode" sem o motivo; na 5, achar um dos dois erros; na 6, trocar só o lugar do `git pull`.

### Como formar as duplas novas (durante o intervalo)

A dupla da SA3 pesquisa e escreve um parecer junta, até a Aula 18. Olhe três coisas, nesta ordem:

1. **Computador e internet fora da escola** (linha final da AT02). Se puder, em cada dupla há pelo menos uma pessoa com acesso. **Isso não resolve sozinho:** quem não tem acesso precisa de um horário na escola (seção 4).
2. **As questões 1 a 4.** Uma pessoa que foi bem com uma que ainda não foi.
3. **O que você sabe da SA2.** Quem ficou calado na dupla anterior trabalha com alguém que pergunta. Quem precisou de um arranjo combinado (PEN-07) mantém o arranjo.

**Não conte o motivo à turma** e não mostre a contagem com nomes. Em número ímpar, forme um trio: o parecer é um só, e a explicação continua individual.

## 2. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 13) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | Preparação: ler um pedido e o código da resposta | Aula 18 (prova prática de HTTP) |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | Não aparece: o projeto é criado na Aula 17 | Aula 17 |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | Preparação: os critérios da dupla nascem hoje (AT06) | Aula 18 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Preparação: em quem acreditar (AT06, item 5) | Aula 18 |
| BE-SA3-CR05 | Gradual | BE-CS04 | **Primeira observação, sem nível** | Nível na Aula 18 |

**Nenhum critério é fechado hoje.** A linha BE-A013 do plano de ensino traz BE-CT04 e BE-CS04.

## 3. O caminho do pedido (AT01, AT03, AT04 e AT05)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48). |
| **Como será avaliado** | Observação nas AT03 a AT05. Individual, no papel e sem consulta, na Parte B da AT01 (10 min). |
| **Instrumento** | A lista M1 a M6, abaixo (escala de cotejo, MSEP p. 129-133). **Formativa.** |
| **Evidência esperada** | O mapa da Parte B completo: é a evidência da aula no plano de ensino. |
| **Estratégia de feedback** | Na hora: a correção com caneta de outra cor. Na Aula 14: o passo em que mais gente parou. |
| **Recuperação** | Contínua: o pedido e a resposta voltam nas Aulas 14, 15 e 16. Quem parou em três ou mais itens refaz a Parte B com a figura do Material Teórico, seção 3, e explica em voz alta. |

| Item | Atende quando a pessoa... | Sim | Ainda não |
|---|---|---|---|
| M1 | Mostra **dois lados**: quem pede e quem responde. | | |
| M2 | Põe os seis passos em ordem. | | |
| M3 | Usa os nomes: pedido ou requisição, servidor e resposta. | | |
| M4 | Diz que o programa **lê os dados e monta** a resposta no servidor. | | |
| M5 | Diz que a resposta volta com um **código**. | | |
| M6 | Explica por que uma página faz vários pedidos (o passo 6 volta ao 2). | | |

**Casos de dúvida** (propostas da v0.1, aguardando validação):

- **Usou as palavras da lanchonete** ("o garçom leva o papel"): M1 e M2 atendem. No M3, pergunte: "e na web, como se chama?".
- **Trocou "rede" por "internet":** atende. Hoje os dois lados estavam no mesmo computador, mas a ideia é a mesma.
- **Escreveu "o HTML volta", sem o código:** M5 "ainda não". O resto pode atender.
- **Escreveu "o banco de dados", e não "o arquivo":** atende. A caixa pede **os dados**.
- **Os passos 3 e 4 estão juntos:** M2 atende, se a ordem está certa.
- **A folha está em branco:** não é "ainda não". Peça para a pessoa explicar falando. Se ela explicar, os itens atendem.
- **Copiou do colega:** pergunte sobre um passo. O que vale é a explicação.
- **A Parte A já estava certa:** ótimo. Peça a parte que falta: "quantas vezes isso acontece nesta página?".

## 4. A pergunta da pesquisa (AT06)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CS04 — Demonstrar autonomia (PC p. 49): definir o que procurar e em quem acreditar, **antes** de procurar. |
| **Como será avaliado** | Em dupla nova, no papel, em 25 min. O docente passa em todas as duplas na parte dos critérios. |
| **Instrumento** | A lista P1 a P4, abaixo. **Formativa.** |
| **Evidência esperada** | A tabela com quatro critérios e a pergunta escrita. |
| **Estratégia de feedback** | Uma pergunta por item que falta. **Não corrija a redação.** |
| **Recuperação** | A dupla ajusta até a Aula 14, quando a pesquisa em casa é entregue (BE-NP2a). |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| P1 | Há pelo menos quatro critérios, e cada um tem o fato que o justifica. | | |
| P2 | A pergunta diz **quais** são as opções. | | |
| P3 | A pergunta diz **para quem e onde**. | | |
| P4 | A dupla separa a fonte que entra no parecer da que só serve para começar. | | |

**Casos de dúvida:**

- **"É o mais famoso" como critério:** P1 "ainda não", até a dupla dizer o fato. "É fácil contratar quem sabe?" já é um critério que se mede.
- **"É gratuito", sem fato escrito:** aceite se a dupla disser que está **supondo** que o custo importa. Peça para escrever "supomos".
- **A pergunta já tem a resposta** ("por que o ASP.NET Core é o melhor?"): "se a sua pesquisa mostrar outra coisa, essa pergunta ainda serve?".
- **A dupla marcou o assistente de inteligência artificial como fonte do parecer:** "se ele errar a data, quem assina o parecer?". Ele pode ajudar a começar. A afirmação precisa da página oficial.

**Quem não tem computador ou internet fora da escola.** A BE-NP2a tem 5 horas. Antes da Aula 14, combine **um** destes caminhos com a pessoa e com a escola: horário no laboratório ou na biblioteca; as páginas oficiais impressas; a dupla fazendo junto, na escola. O jeito de registrar as horas não presenciais está pendente (PEN-09). Anote o combinado na seção 7.

## 5. Autonomia: ficha de observação (BE-CS04)

**BE-CS04 — Demonstrar autonomia** (PC p. 49). Hoje é a **primeira** das observações da SA3. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo. O nível do BE-SA3-CR05 sai na Aula 18.

| O que observar | Onde | Pessoa | Fato anotado |
|---|---|---|---|
| Procurou no caderno ou no Material Teórico antes de chamar | AT04 e AT05 | | |
| Leu a janela do servidor ou o F12 para entender o que houve | AT04, Parte C | | |
| Perguntou a alguém da turma, e não pediu a resposta pronta | AT04 e AT05 | | |
| Chamou o docente contando o que já tentou | O dia todo | | |
| Escreveu o palpite antes de testar | AT04, Parte C | | |
| Disse por que confia, ou não, numa fonte | AT06 | | |

**Como anotar:** "abriu a seção 7 do Material Teórico e achou a aba Rede" ajuda. "É independente" não ajuda.

**Não confunda autonomia com silêncio.** Quem ficou 15 minutos em silêncio, sem avançar, não mostrou autonomia: precisava de alguém. Passe por essa mesa. Pedir ajuda depois de tentar é autonomia.

**Quem não foi visto hoje** é o primeiro da Aula 14. Com seis pessoas por aula, uma turma de 30 tem fatos de todos até a Aula 17.

## 6. Os cinco critérios da SA3, com palavras simples

Para apresentar na E7. O texto oficial está na BE-SA3, seção 14.

| Critério | Com palavras simples |
|---|---|
| CR01 | Conversar com uma API pronta e explicar o que foi, o que voltou e o código |
| CR02 | Deixar o computador pronto e fazer o primeiro projeto web rodar |
| CR03 | Comparar três frameworks em quatro critérios ou mais e recomendar um, com motivos |
| CR04 | Dizer de onde veio cada afirmação |
| CR05 | Procurar, escolher e conferir antes de pedir a resposta |

## 7. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT01-B: M1 a M6 (quais "sim") | Em que passo parou | Fato anotado (BE-CS04) | Acesso fora da escola: o que combinamos |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

| Dupla nova | AT06: P1 a P4 (quais "sim") | O que falta até a Aula 14 | Usou a AT08? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

| Devolutiva da SA2: critério ainda aberto | Aluno | Próximo passo | Data combinada |
|---|---|---|---|
| | | | |
| | | | |

## 8. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, 3 min, **individual**, sem nota. O docente conta os vermelhos e começa a Aula 14 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 14 |
|---|---|
| 1. O caminho de um pedido | "Quem falou primeiro: o navegador ou o servidor?" |
| 2. "Não temos" × "ninguém respondeu" | "Veio 404. Preciso ligar o servidor?" |
| 3. Navegador × servidor | "Mudei o preço no F12. Quanto eu pago?" |
| 4. A aba Rede | "Abri o F12, e a lista está vazia. O que eu faço?" |

A linha "hoje eu travei e resolvi com..." ajuda a ficha da autonomia. **Não é prova de nada:** é o começo de uma conversa.

## 9. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Mapa completo | "Você explicou o 6 sem olhar: a página pede o que falta." | "Quantos pedidos faz uma página com 20 fotos? Como você confere?" |
| Falta o código da resposta | "Os dois lados estão certos, e a ordem também." | "Na experiência do `/ranking`, o que veio junto com a página?" |
| O servidor aparece como "a nuvem" | "Você mostrou que há alguém do outro lado." | "Hoje a nuvem era uma janela preta. O que ela fazia quando o pedido chegava?" |
| Os critérios são só preferências | "Vocês já têm opinião, e isso ajuda a começar." | "Que fato da Horizonte sustenta cada uma?" |
