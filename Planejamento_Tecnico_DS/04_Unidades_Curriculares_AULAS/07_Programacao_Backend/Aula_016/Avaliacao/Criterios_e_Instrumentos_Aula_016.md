# Aula 16 — Critérios e instrumentos de avaliação

**BE-A016 · BE-SA3 (Etapa 2) · Status de produção: Aprovado (v0.1, 27/12/2026)**

Fundamentos:

- pesquisa aplicada (MSEP p. 114-115) e estratégia desafiadora (MSEP p. 137);
- exposição dialogada, atividade prática e trabalho em grupo (MSEP p. 121);
- funções da avaliação: formativa (MSEP p. 125);
- instrumentos: ficha de observação (MSEP p. 127) e autoavaliação (MSEP p. 129);
- critérios dicotômicos e graduais (MSEP p. 129-133);
- diagnóstico e mediação na prática docente (MSEP p. 152);
- feedback e recuperação (MSEP p. 157);
- critérios, instrumentos, evidências e recuperação da SA3 (`../../Situacoes_de_Aprendizagem/BE-SA3.md`, seções 14 a 18).

> A avaliação desta aula é **formativa**, como está na linha BE-A016 do plano de ensino aprovado. **Nada do que acontece hoje vira nota.** A conversão de critérios em menção ou nota depende do Regimento da unidade (PEN-04).

## 1. Onde cada critério da SA3 aparece

| Critério | Tipo | Capacidades | Hoje (Aula 16) | Quando é avaliado |
|---|---|---|---|---|
| BE-SA3-CR01 | Dicotômico | BE-CT04, BE-CT06 | **Treino:** dizer o que entra, o que sai e o código de cada rota | Aula 18 (prova prática de HTTP) |
| BE-SA3-CR02 | Dicotômico | BE-CT05 | Não aparece: o projeto é criado na Aula 17 | Aula 17 |
| BE-SA3-CR03 | Dicotômico | BE-CT08 | Acompanhamento da BE-NP2a, em casa | Aula 18 |
| BE-SA3-CR04 | Dicotômico | BE-CT08, BE-CS04 | Acompanhamento da BE-NP2a, em casa | Aula 18 |
| BE-SA3-CR05 | Gradual | BE-CS04 | **Quarta observação, sem nível** | Nível na Aula 18 |

**Nenhum critério é fechado hoje.** A linha BE-A016 do plano de ensino traz BE-CT04 e BE-CT06.

## 2. As rotas da oficina (AT06)

É a evidência da aula no plano de ensino: *"Tabela de rotas corrigida e comparação JSON × XML"*. Ela aparece duas vezes: em dupla, na AT03 e na AT04, e **individual**, na AT06.

| Item | Descrição |
|---|---|
| **O que será avaliado** | BE-CT04 — Identificar as características de programação back-end em ambiente web; BE-CT06 — Definir os elementos de entrada, processamento e saída para a programação da aplicação web (PC p. 48). |
| **Como será avaliado** | **Individual**, no papel, em 24 min, com as folhas do dia e o quadro da Aula 15. Computador fechado. |
| **Instrumento** | A lista R1 a R5, igual à do caderno (escala de cotejo, MSEP p. 129-133). **Formativa.** |
| **Evidência esperada** | A folha da AT06, dos dois lados, recolhida. |
| **Estratégia de feedback** | Conferência coletiva em 6 min. Na devolução, uma pergunta por item "ainda não". |
| **Recuperação** | As seis situações da seção 3, com a API ligada. |

| Item | Atende quando... | Sim | Ainda não |
|---|---|---|---|
| R1 | Os quatro endereços têm nomes de **coisas**, no plural, e nenhuma ação. | | |
| R2 | O **método** de cada linha faz o que a linha pede. | | |
| R3 | Está escrito o que **entra** e o que **sai** de cada rota. | | |
| R4 | O XML segue as quatro regras e tem **todos** os dados da ordem. | | |
| R5 | A comparação traz uma diferença real e um uso para cada formato. | | |

**Casos de dúvida** (propostas da v0.1, aprovadas em 27/12/2026):

- **Escreveu `/ordem/12`, no singular:** R1 atende se o singular for igual em todas as linhas. Comente: o combinado da turma é o plural.
- **Usou `PUT` na ordem 12:** R2 atende se a pessoa disser que manda a ordem **inteira**.
- **Usou `/ordens?equipamento=8` ou `/equipamentos/8/ordens`:** as duas atendem.
- **Colocou o número 12 no filtro (`/ordens?n=12`):** R1 atende, porque não há ação no endereço. Anote e pergunte: "é uma ou são algumas?".
- **Escreveu o código e esqueceu o dado, em R3:** atende se o código estiver certo nas quatro linhas e o que entra estiver completo.
- **O XML tem o número numa tag ou num atributo:** as duas formas atendem.
- **As peças viraram um texto só, com vírgula:** R4 "ainda não". Pergunte: "como o programa conta quantas peças são?".
- **Esqueceu a linha `<?xml ... ?>`:** R4 atende. No XML 1.0, ela é recomendada, e não obrigatória.

**R1 é o item mais importante do dia.** Quem acerta R1 num sistema novo aprendeu a regra. Quem só acertou na AT03 pode ter copiado da conversa da dupla.

## 3. Seis situações para a recuperação

Quem ficou com "ainda não" em R1, ou em três itens ou mais, refaz o caminho com **outro conjunto de pedidos**, como orienta a BE-SA3 (seção 18). A pessoa escreve o pedido, diz o que espera e testa no Insomnia. Todos foram testados em 27/12/2026, na ordem da tabela, com a API recém-ligada.

| O que se quer | O pedido certo | O que volta |
|---|---|---|
| Os jogadores do time 3 | `GET /api/times/3/jogadores` ou `GET /api/jogadores?time=Laranja` | 200 e o Enzo |
| Só quem joga de Fixo | `GET /api/jogadores?posicao=Fixo` | 200 e a Duda |
| O jogador 2 agora joga de Fixo | `PATCH /api/jogadores/2`, com `{ "posicao": "Fixo" }` | 200 e o Caio, de Fixo |
| O jogador 6 saiu | `DELETE /api/jogadores/6` | 204, sem corpo |
| A ficha 1, em XML | `GET /api/jogadores/1`, com `Accept: application/xml` | 200 e `<jogador id="1">` |
| Consertar e enviar `<time>Azul</Time>`, na ficha da Lia | `POST /api/jogadores`, com as duas tags iguais | Antes, 400. Depois, 201 |

A ficha da Lia, para copiar:

```xml
<jogador>
  <nome>Lia</nome>
  <time>Azul</Time>
  <posicao>Ala</posicao>
  <gols>0</gols>
</jogador>
```

## 4. Autonomia: ficha de observação (BE-CS04)

**BE-CS04 — Demonstrar autonomia** (PC p. 49). Hoje é a **quarta** das observações da SA3, e a última antes do nível. O docente só **anota o que viu ou ouviu**, sem nível e sem adjetivo. O nível do BE-SA3-CR05 sai na Aula 18.

**Comece por quem não foi visto nas Aulas 13, 14 e 15.** Quem continuar sem fato anotado é o primeiro da Aula 17.

| O que observar | Onde | Pessoa | Fato anotado |
|---|---|---|---|
| Escreveu o endereço antes de testar | AT03 | | |
| Leu o corpo da resposta e corrigiu o pedido | AT03 | | |
| Consultou o quadro da Aula 15 para achar o `Accept` | AT03, item 8 | | |
| Copiou da resposta, sem adivinhar | AT04 | | |
| Leu a linha do erro antes de mexer no XML | AT05 | | |
| Conferiu o próprio XML pelas quatro regras | AT05, Parte B | | |
| Chamou o docente contando o que já tentou | O dia todo | | |

**Como anotar:** "voltou 400, leu 'depois de uma barra' e trocou o filtro pelo caminho" ajuda. "É esforçado" não ajuda.

## 5. Registro da aula

Sem dados de alunos neste material. Os nomes são preenchidos na escola.

| Aluno | AT06: R1 a R5 (quais "sim") | Fato anotado (BE-CS04) | BE-NP2a: quantas fichas prontas? |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

| Dupla | AT03: que itens faltaram | AT05: quantos 201 | Usou a AT08? | Fez a AT07? |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**Um terço ou mais da turma com "ainda não" em R1?** A Aula 17 começa com três endereços ruins no quadro, para consertar em voz alta (3 min).

| Endereço ruim | O certo |
|---|---|
| `GET /buscarMusica?n=5` | `GET /musicas/5` |
| `GET /deletarFoto/8` | `DELETE /fotos/8` |
| `POST /novoComentario` | `POST /comentarios` |

## 6. Autoavaliação: o semáforo (E8)

Instrumento: a página "Fechamento" do caderno (MSEP p. 129). Quatro frases, 3 min, **individual**, sem nota. O docente conta os vermelhos e começa a Aula 17 pela frase que mais teve:

| Frase com mais vermelhos | A pergunta de 2 minutos na Aula 17 | O que se espera ouvir |
|---|---|---|
| 1. Endereço com ação dentro | "`GET /apagarFoto?n=8`. Conserte em voz alta." | `DELETE /fotos/8` |
| 2. Caminho ou filtro | "Quero a música 5. E agora, só as de samba?" | `/musicas/5`; `/musicas?estilo=samba` |
| 3. JSON e XML | "Mudo o endereço para receber em XML?" | Não: mudo o `Accept` |
| 4. Erro de um XML | "`<nome>Bia</Nome>`: o que há de errado?" | A maiúscula, ao fechar |

A linha "hoje eu travei e resolvi com..." ajuda a ficha da autonomia. **Não é prova de nada:** é o começo de uma conversa.

## 7. Exemplos de devolutiva

| Situação | Ponto forte | Ajuste |
|---|---|---|
| Quatro rotas certas, com entrada e saída | "Dá para outra pessoa programar só com a sua tabela." | "O que volta se a ordem 12 não existir?" |
| `GET /ordens/fechar/12` | "Você já usa a coisa no plural e o número no caminho." | "Sobrou uma ação. Quem deveria dizer isso?" |
| "Entra: nada", no `PATCH` | "O endereço está certo." | "O servidor recebeu a ordem 12. Como ele sabe que é para *Concluída*?" |
| XML com `<id=12>` | "Você separou bem os dados." | "Compare com `<time id="1">`. O que falta antes do `id`?" |
| "XML é mais seguro" | "Você já pensou em quando usar cada um." | "O que você **viu** hoje que mostra isso?" |
| Só uma ficha da pesquisa pronta | "Uma já está completa, com a fonte." | "Que dia e onde você faz as outras duas? Vamos escrever agora." |
