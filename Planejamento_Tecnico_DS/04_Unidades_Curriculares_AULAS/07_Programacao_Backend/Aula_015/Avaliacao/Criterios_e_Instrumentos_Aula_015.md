# Aula 15 — Critérios e instrumentos de avaliação

**BE-A015 · BE-SA3 (Etapa 2) · Status de produção: Aprovado (v0.1, 27/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- exposição dialogada e atividade prática (MSEP p. 121); gameficação (MSEP p. 123);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa (jogo dos códigos)**, como está na linha BE-A015 do plano de ensino aprovado. **Nada do que acontece hoje vira nota**, nem o placar do jogo. A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 15) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | **Treino:** explicar o código e quem precisa agir | Aula 18 (prova prática de HTTP) |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | Não aparece: o projeto é criado na Aula 17 | Aula 17 |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | Acompanhamento da BE-NP2a, em casa | Aula 18 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Acompanhamento da BE-NP2a, em casa | Aula 18 |
| BE-SA3-CR05 | Gradual | BE-CS04 | **Terceira observação, sem nível** | Nível na Aula 18 |

**Nenhum critério é fechado hoje.** A linha BE-A015 do plano de ensino traz BE-CT04.

## 2. O quadro de consulta (AT06)

É a evidência da aula no plano de ensino: *"Quadro de consulta: código, significado e quem precisa agir"*.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 — Identificar as características de programação back-end em ambiente web (PC p. 48). |
| **Como será avaliado** | **Individual**, no papel. O quadro é preenchido durante o dia, depois de cada atividade, e terminado em 7 min. |
| **Instrumento** | A lista Q1 a Q4, igual à do caderno (escala de cotejo, MSEP p. 129-133). **Formativa.** |
| **Evidência esperada** | O `Quadro_de_Consulta_AT06` completo. Ele fica com a pessoa: olhe na saída ou guarde uma foto. |
| **Estratégia de feedback** | Na hora, uma pergunta por linha que não diz **quem age**. |
| **Recuperação** | Refazer dois pedidos da AT03 no Insomnia, um da família 4 e um da 5, e completar as linhas. |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| Q1 | As cinco famílias dizem **quem precisa agir**. | | |
| Q2 | Os onze códigos têm o significado **com as palavras da pessoa**. | | |
| Q3 | As seis etiquetas dizem para que servem. | | |
| Q4 | Há um exemplo de cada um dos cinco tipos de mídia. | | |

**Casos de dúvida** (propostas da v0.1, aprovadas em 27/12/2026):

- **Um ou dois códigos em branco:** Q2 atende se os que estão lá têm significado e ação. O quadro continua crescendo nas próximas aulas.
- **Significado copiado do Material Teórico:** Q2 "ainda não". Peça um exemplo falado. Se vier, atende.
- **Escreveu "o usuário" no lugar de "quem pediu":** atende, com um comentário: quem pediu é o **programa**.
- **Trocou 401 e 403:** o 403 não está entre os onze. Comente e siga.
- **Na família 1, escreveu "o servidor", em vez de "ninguém ainda":** atende, se explicar que a conversa continua.
- **Na linha do `Accept`, escreveu "o formato":** pergunte "de quê: do que vai ou do que volta?". Sem isso, Q3 "ainda não".

## 3. Usar a regra (AT06, item 2)

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 (PC p. 48): dizer de quem é a vez e a primeira ação, inclusive com um código desconhecido. |
| **Como será avaliado** | **Individual**, com o quadro na mão, em 5 min, sem conversar e sem o computador. |
| **Instrumento** | As quatro situações do caderno. **Formativa.** |
| **Evidência esperada** | A folha da AT06, recolhida. |
| **Estratégia de feedback** | Conferência coletiva em 3 min. Na devolução, uma pergunta por situação que falta. |
| **Recuperação** | As seis situações abaixo, em voz alta, em dupla. |

| Situação | Atende quando a pessoa... |
|---|---|
| **a.** 503 | Diz que a vez é de quem cuida do servidor. Se escrever só "esperar", pergunte quem resolve |
| **b.** 422 | Usa a **família**: é de quem pediu. A ação é olhar o corpo da resposta ou corrigir os dados |
| **c.** 301 | Diz que quem pediu vai ao endereço novo, ou que o link antigo deve ser trocado |
| **d.** Símbolos no lugar da foto | Aponta o `Content-Type` e espera achar um tipo que não é de imagem |

**A situação b é a mais importante do dia.** Quem acerta b aprendeu a regra. Quem acerta as outras e erra b decorou o quadro.

#### Seis situações para a recuperação

Quem errou a situação b ou ficou com três ou mais "ainda não" no quadro refaz o caminho com outro conjunto, como orienta a BE-SA3 (seção 18). Os três primeiros podem ser provocados no portal; foram testados em 27/12/2026.

| A situação | Família | De quem é a vez, e o que faz |
|---|---|---|
| Pedi a ficha 50, e voltou 404 | 4 | Minha: confiro o número da ficha |
| Mostrei um crachá que o portal não conhece: 401 | 4 | Minha: confiro o crachá |
| Pedi a média do time Rosa, que não existe: 500 | 5 | De quem cuida do servidor: faltou tratar o time vazio |
| Voltou 409, que eu nunca vi | 4 | Minha: leio o corpo e mudo o pedido |
| O jogo mostra 502 | 5 | De quem cuida do servidor. Eu espero |
| Enviei a foto do time, e voltou 201 | 2 | De ninguém: foi criada |

## 4. Autonomia: ficha de observação (BE-CS04)

**BE-CS04 — Demonstrar autonomia** (PC p. 49). Hoje é a **terceira** das observações da SA3. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo. O nível do BE-SA3-CR05 sai na Aula 18.

**Comece por quem não foi visto nas Aulas 13 e 14.**

| O que observar | Onde | Pessoa | Fato anotado |
|---|---|---|---|
| Leu o corpo do erro antes de chamar | AT03 | | |
| Foi à janela preta procurar o motivo do 500 | AT03 | | |
| Escreveu o palpite antes de enviar | AT03 | | |
| Mudou uma etiqueta por vez e desligou depois | AT04 | | |
| Comparou os dois `Content-Type` antes de dizer "está estragado" | AT05 | | |
| Consultou o quadro ou o Material Teórico | AT06 e a final | | |
| Chamou o docente contando o que já tentou | O dia todo | | |

**Como anotar:** "voltou 401, releu o crachá e achou o espaço que faltava" ajuda. "É atento" não ajuda.

## 5. O jogo dos códigos (AT02)

| | |
|---|---|
| **Para que serve** | Treinar a decisão "quem age?" em situações do dia a dia. É a avaliação formativa prevista no plano de ensino |
| **O que o placar mostra** | Quais famílias a **turma** ainda confunde. Não mostra quem sabe |
| **O que anotar** | As rodadas em que metade ou mais dos grupos errou a família |
| **O que não fazer** | Dar ponto na média, premiar ou expor quem errou |

| Rodada com muitos erros | Provável confusão | Retome assim, em um minuto |
|---|---|---|
| 4 (placar ao vivo) | Família 1 com família 2 | "A conversa acabou ou continua aberta?" |
| 6 (corpo vazio) | Vazio parece erro | "O que ele teria para mostrar?" |
| 7 (entrar de novo) | Culpa do servidor | "O servidor está quebrado?" |
| 9 (lotado) | "Quem volta sou eu" | "Voltar conserta a lotação?" |

## 6. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | Quadro: Q1 a Q4 (quais "sim") | AT06, item 2: a, b, c, d | Fato anotado (BE-CS04) | BE-NP2a: começou? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

| Dupla | AT03: que pedidos faltaram | Usou a AT08? | Fez a AT07? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

**Um terço ou mais da turma errou a situação b?** A Aula 16 começa com três códigos novos e a mão levantada (3 min).

## 7. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, 3 min, **individual**, sem nota. O docente conta os vermelhos e começa a Aula 16 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 16 | O que se espera ouvir |
|---|---|---|
| 1. O primeiro número | "Voltou 418. Você nunca viu. De quem é a vez?" | De quem pediu |
| 2. Erro 4 e erro 5 | "O site dá 500. Adianta você mudar a senha?" | Não: o problema é do servidor |
| 3. As etiquetas | "Quero a lista em planilha. Que etiqueta escrevo?" | `Accept` |
| 4. O tipo no F12 | "A foto virou letras. Onde você olha?" | No `Content-Type` da resposta |

A linha "hoje eu travei e resolvi com..." ajuda a ficha da autonomia. **Não é prova de nada:** é o começo de uma conversa.

## 8. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Quadro completo, com ações claras | "Dá para usar o seu quadro sem perguntar nada para você." | "Que código da sua vida falta aí? Ponha nas duas linhas vazias." |
| Significados certos, sem dizer quem age | "Você sabe o que cada número quer dizer." | "E quem levanta da cadeira para resolver?" |
| Errou o 422: "não sei" | "Você procurou no lugar certo, o quadro." | "Ele começa com 4. O que a parte 1 diz sobre o 4?" |
| 503: "troco a senha" | "Você tentou agir." | "A chapa quebrou. Trocar o pedido do lanche conserta a chapa?" |
| `Accept` e `Content-Type` trocados | "Você sabe que os dois falam de formato." | "Qual deles é um desejo?" |
| Pesquisa ainda não começada | "Você já tem os três nomes." | "Que dia e onde? Vamos escrever agora." |
