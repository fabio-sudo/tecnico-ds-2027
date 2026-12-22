# Aula 2 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA1 — Fechamento do turno na linha de estampagem**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Salve seus arquivos na pasta `LOG\Aula02`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Fixação: qual é o símbolo? | Individual, no papel | 8 min | E2 |
| AT02 | Prática guiada no draw.io: transformar em fluxograma | Individual, no computador | 20 min | E3 |
| AT03 | Do fluxograma ao pseudocódigo: a pontuação no videogame | Individual, no Bloco de Notas | 15 min | E4 |
| AT04 | Caça aos erros: a inspeção da primeira peça | Dupla | 20 min | E5 |
| AT05 | **Desafio profissional:** fluxograma e pseudocódigo do fechamento do turno | Individual, no computador | 35 min | E6 |
| AT06 | Complementar: as quatro contas do turno | Individual | 15 min | Para quem terminar a AT05 |
| AT07 | Apoio: fechamento do turno com os símbolos prontos | Individual, com o docente | 35 min | No lugar da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- `drawio/Legenda_Simbolos_Fluxograma.drawio`: os três símbolos, para copiar e colar;
- `drawio/Exemplo_Saldo_de_Gols.drawio` e `drawio/Exemplo_Pontuacao_Videogame.drawio`: exemplos resolvidos;
- `pseudocodigo/Exemplo_saldo_de_gols.txt` e `pseudocodigo/Exemplo_total_dois_turnos.txt`: exemplos resolvidos;
- `drawio/AT02_Dois_Turnos_para_converter.drawio`, `drawio/AT04_Inspecao_com_erros.drawio`, `drawio/AT05_Fechamento_inicio.drawio`, `drawio/AT07_Fechamento_embaralhado.drawio` e `pseudocodigo/AT07_fechamento_lacunas.txt`: início das atividades.

Como usar o draw.io: `../../Ferramentas/Guia_drawio.pdf`, seções 1 a 11.

---

## AT01 — Fixação: qual é o símbolo?

- **Contextualização:** num fluxograma, o formato da forma diz o tipo do passo. Antes de desenhar, é preciso reconhecer o tipo de cada passo.
- **Objetivo:** associar cada passo ao seu símbolo: oval, paralelogramo ou retângulo.
- **Tempo estimado:** 8 min (5 para responder, 3 para corrigir).
- **Recursos:** este caderno; Material Teórico, seção 3.
- **Conhecimentos envolvidos:** 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29).
- **Requisitos:** ter acompanhado a explicação dos símbolos (E2).
- **Entregáveis:** respostas no caderno.
- **Critérios de avaliação:** formativa, sem nota. Acerta pelo menos 6 dos 8 passos.
- **Evidências esperadas:** respostas no caderno; participação na correção.

**Enunciado.** Escreva **O** (oval), **P** (paralelogramo) ou **R** (retângulo) para cada passo.

1. ( ) Início
2. ( ) Ler os gols marcados
3. ( ) Calcular o saldo de gols
4. ( ) Mostrar o saldo na tela
5. ( ) Digitar o nome do jogador no videogame
6. ( ) Somar os pontos das duas fases
7. ( ) Ler as peças produzidas
8. ( ) Fim

---

## AT02 — Prática guiada no draw.io: transformar em fluxograma

- **Contextualização:** o supervisor gostou do diagrama do total de peças de dois turnos, feito na Aula 1, mas pediu que ele siga o padrão de fluxograma da empresa, com os símbolos combinados.
- **Objetivo:** trocar caixas de um diagrama de passos pelos símbolos certos no draw.io, mantendo a ordem e as setas.
- **Tempo estimado:** 20 min, com o docente mostrando a primeira troca na tela.
- **Recursos:** computador; draw.io (<https://app.diagrams.net>); arquivos `AT02_Dois_Turnos_para_converter.drawio` e `Legenda_Simbolos_Fluxograma.drawio`; Guia do draw.io, seção 11.
- **Conhecimentos envolvidos:** 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB04 (PC p. 29).
- **Requisitos:** ter visto o docente montar o fluxograma do saldo de gols (E3).
- **Entregáveis:** arquivo `LOG\Aula02\AT02_dois_turnos_fluxograma.drawio`.
- **Critérios de avaliação:** formativa, sem nota. As duas leituras e a saída são paralelogramos; a conta é retângulo; Início e Fim são ovais; todas as formas ligadas por setas, na ordem.
- **Evidências esperadas:** arquivo salvo na pasta.

**Enunciado.**

1. Abra `AT02_Dois_Turnos_para_converter.drawio` (**Arquivo > Abrir de > Dispositivo...**).
2. Para cada caixa de **ler** e de **mostrar**: insira um paralelogramo (ou copie da legenda), escreva o mesmo texto e apague a caixa antiga.
3. Para a caixa de **calcular**: troque por um retângulo.
4. Ligue tudo de novo com setas, de Início a Fim.
5. Salve como `AT02_dois_turnos_fluxograma.drawio` em `LOG\Aula02`.

![Arquivo da AT02: o diagrama de passos da Aula 1, para transformar em fluxograma](../img/at02_para_converter_diagrama.png)

---

## AT03 — Do fluxograma ao pseudocódigo: a pontuação no videogame

- **Contextualização:** num jogo, a pontuação final soma os pontos das duas fases. O fluxograma já está pronto; falta escrever o pseudocódigo, que é o rascunho do programa.
- **Objetivo:** escrever em pseudocódigo um algoritmo dado em fluxograma, uma linha por símbolo.
- **Tempo estimado:** 15 min.
- **Recursos:** Bloco de Notas; fluxograma `Exemplo_Pontuacao_Videogame.drawio` (ou a imagem abaixo); exemplo `Exemplo_saldo_de_gols.txt`; Material Teórico, seções 7 e 8.
- **Conhecimentos envolvidos:** 1.2.1 Sequência.
- **Capacidades desenvolvidas:** LOG-CB01 — Identificar a sequência lógica de passos em um algoritmo (PC p. 29).
- **Requisitos:** ter acompanhado a explicação do pseudocódigo (E4).
- **Entregáveis:** arquivo `LOG\Aula02\AT03_pontuacao.txt`.
- **Critérios de avaliação:** formativa, sem nota. Tem `algoritmo`, `inicio` e `fim`; duas linhas `leia`, uma linha com `<-` e uma `escreva`, na ordem do fluxograma; nomes sem espaço e sem acento.
- **Evidências esperadas:** arquivo salvo na pasta.

**Enunciado.**

1. Abra o Bloco de Notas (**Iniciar**, digite *Bloco de Notas*, **Enter**).
2. Escreva o pseudocódigo do fluxograma abaixo. Use o exemplo do saldo de gols como modelo.
3. Teste com fase 1 = 1.500 pontos e fase 2 = 2.300 pontos. Anote no caderno o valor de cada nome.
4. Salve como `AT03_pontuacao.txt` em `LOG\Aula02` (**Arquivo > Salvar como**).

![Fluxograma da pontuação no videogame](../img/exemplo_pontuacao_videogame_diagrama.png)

---

## AT04 — Caça aos erros: a inspeção da primeira peça

- **Contextualização:** na Metalúrgica Horizonte, o inspetor mede a espessura da primeira peça de cada lote e compara com o padrão de 2,0 mm. Um colega novo desenhou o fluxograma dessa inspeção, mas errou três coisas.
- **Objetivo:** reconhecer erros de símbolo, de ordem e de conexão num fluxograma e corrigi-los.
- **Tempo estimado:** 20 min (15 em dupla, 5 de correção com a turma).
- **Recursos:** a imagem abaixo, impressa ou projetada; arquivo `AT04_Inspecao_com_erros.drawio` (opcional).
- **Conhecimentos envolvidos:** 1.2.1 Sequência; 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB01 e LOG-CB04 (PC p. 29).
- **Requisitos:** AT01 e AT02 concluídas.
- **Entregáveis:** no caderno, os três erros encontrados e como corrigir cada um; se quiser, o arquivo corrigido `LOG\Aula02\AT04_inspecao_corrigida.drawio`.
- **Critérios de avaliação:** formativa, sem nota. A dupla encontra pelo menos 2 dos 3 erros e explica a correção.
- **Evidências esperadas:** anotações da dupla; participação na correção.

**Enunciado.** Encontrem os **3 erros** do fluxograma: um símbolo errado, dois passos fora de ordem e uma seta faltando. Para cada erro, escrevam o que está errado e como fica certo.

![Fluxograma da inspeção com três erros](../img/at04_inspecao_com_erros_diagrama.png)

---

## AT05 — Desafio profissional: fluxograma e pseudocódigo do fechamento do turno

- **Contextualização:** você é desenvolvedor(a) júnior da equipe de TI da Metalúrgica Horizonte. O supervisor quer o fechamento do turno no padrão da empresa: um **fluxograma** e o **pseudocódigo**, com as duas primeiras contas, as peças boas e o percentual de refugo. Esse material vira o programa em C# nas Aulas 3 e 4.
- **Objetivo:** desenhar o fluxograma com os símbolos certos, escrever o pseudocódigo correspondente e testá-lo com a ficha do turno.
- **Tempo estimado:** 35 min.
- **Recursos:** computador; draw.io; arquivo `AT05_Fechamento_inicio.drawio`; Bloco de Notas; Ficha do turno (Aula 2); exemplos resolvidos.
- **Conhecimentos envolvidos:** 1.2.1 Sequência; 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB01 — Identificar a sequência lógica de passos em um algoritmo; LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29).
- **Requisitos:** AT02 e AT03 concluídas.
- **Entregáveis:** (1) `LOG\Aula02\AT05_fechamento_fluxograma.drawio`; (2) `LOG\Aula02\AT05_fechamento.txt`; (3) no caderno, o teste com os números da ficha.
- **Critérios de avaliação:** formativa, sem nota. Lista de verificação:
  - C1 — símbolos certos: oval para Início e Fim, paralelogramo para ler e mostrar, retângulo para calcular (LOG-CB04);
  - C2 — todas as formas ligadas por setas, de Início a Fim, sem forma solta (LOG-CB04);
  - C3 — as leituras vêm antes das contas, e cada conta vem antes de mostrar o seu resultado (LOG-CB01);
  - C4 — o pseudocódigo tem os mesmos passos e a mesma ordem do fluxograma, e o teste com a ficha está certo (LOG-CB01).
- **Evidências esperadas:** os dois arquivos salvos; teste anotado.

**Enunciado.**

1. Abra `AT05_Fechamento_inicio.drawio`. Ele tem Início, Fim e a legenda dos símbolos.
2. Desenhe o fluxograma: ler as peças produzidas e as refugadas; calcular as peças boas e o percentual de refugo; mostrar os dois resultados. Use as regras da ficha.
3. Salve como `AT05_fechamento_fluxograma.drawio` em `LOG\Aula02`.
4. No Bloco de Notas, escreva o pseudocódigo do mesmo fluxograma, uma linha por símbolo. Salve como `AT05_fechamento.txt`.
5. Teste com a ficha do turno A e complete no caderno:

| Linha do pseudocódigo | Valor |
|---|---|
| &nbsp; | |
| &nbsp; | |
| &nbsp; | |
| &nbsp; | |
| &nbsp; | |
| &nbsp; | |

---

## AT06 — Complementar: as quatro contas do turno

*Para quem terminar a AT05 antes do tempo.*

- **Contextualização:** o supervisor quer também a produção por hora e o percentual da meta. Essas contas usam os minutos de parada e a meta da fábrica.
- **Objetivo:** ampliar o fluxograma e o pseudocódigo com mais uma entrada e mais três contas, mantendo a ordem certa.
- **Tempo estimado:** 15 min.
- **Recursos:** seus arquivos da AT05; Ficha do turno (regras 3 a 5); calculadora.
- **Conhecimentos envolvidos:** 1.2.1 Sequência; 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB01 e LOG-CB04 (PC p. 29).
- **Requisitos:** AT05 concluída e conferida com o docente.
- **Entregáveis:** `LOG\Aula02\AT06_fechamento_completo.drawio` e `LOG\Aula02\AT06_fechamento_completo.txt`.
- **Critérios de avaliação:** formativa, sem nota. A nova leitura (minutos de parada) vem antes das contas; cada conta usa só valores já lidos ou já calculados; o teste com a ficha está certo.
- **Evidências esperadas:** arquivos salvos; teste anotado.

**Enunciado.** Salve cópias dos arquivos da AT05 com os novos nomes. Acrescente: ler os minutos de parada; calcular as horas efetivas, a produção por hora e o percentual da meta; mostrar os dois novos resultados. Teste com a ficha do turno A. Pense: a conta da produção por hora precisa de quais valores prontos antes?

---

## AT07 — Apoio: fechamento do turno com os símbolos prontos

*No lugar da AT05, por indicação do docente. É o mesmo desafio, com mais apoio.*

- **Contextualização:** a mesma da AT05.
- **Objetivo:** ordenar um fluxograma pronto, completar o pseudocódigo correspondente e testar com a ficha.
- **Tempo estimado:** 35 min, com acompanhamento do docente ou de um colega monitor.
- **Recursos:** computador; draw.io; `AT07_Fechamento_embaralhado.drawio`; Bloco de Notas; `AT07_fechamento_lacunas.txt`; Ficha do turno.
- **Conhecimentos envolvidos:** 1.2.1 Sequência; 1.3 Fluxogramas.
- **Capacidades desenvolvidas:** LOG-CB01 e LOG-CB04 (PC p. 29).
- **Requisitos:** AT02 concluída.
- **Entregáveis:** `LOG\Aula02\AT07_fechamento_fluxograma.drawio` e `LOG\Aula02\AT07_fechamento.txt`.
- **Critérios de avaliação:** formativa, sem nota. Os mesmos C2, C3 e C4 da AT05 (o C1 não se aplica: os símbolos já vêm certos).
- **Evidências esperadas:** arquivos salvos; teste anotado.

**Enunciado.**

1. Abra `AT07_Fechamento_embaralhado.drawio`. Os símbolos estão prontos, mas fora de ordem.
2. Organize de cima para baixo: primeiro as leituras, depois as contas, por último o que mostrar. Ligue com setas.
3. Abra `AT07_fechamento_lacunas.txt` no Bloco de Notas e troque cada `____` pelo que falta. Use o seu fluxograma para descobrir.
4. Teste com a ficha: peças produzidas = 900; peças refugadas = 27.
5. Salve os dois arquivos com os nomes pedidos em `LOG\Aula02`.

![Arquivo da AT07: símbolos prontos, fora de ordem](../img/at07_fechamento_embaralhado.png)
