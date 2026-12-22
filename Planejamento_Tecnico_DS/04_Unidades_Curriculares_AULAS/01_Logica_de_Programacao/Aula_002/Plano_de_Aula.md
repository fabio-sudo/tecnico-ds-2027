# LOG-A002 — Pseudocódigo e fluxograma do fechamento do turno

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 18/12/2026 · **Validação:** aprovada pelo docente responsável em 18/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
> Plano de ensino de LOG v0.2 aprovado em 15/12/2026. Aula 1 aprovada em 17/12/2026. Recorte definido pelo docente em 18/12/2026: **duas contas** no fluxograma (peças boas e percentual de refugo) e pseudocódigo no **Bloco de Notas**. Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas: **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A002 |
| Número da aula | 2 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 15/02/2027 no cronograma mestre. **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária (hipótese do cronograma; horário real pendente, PEN-03). |
| Carga horária acumulada | 7,5 h de 75 h (10 %) |
| Tema | Do diagrama ao fluxograma e ao pseudocódigo |
| Situação de aprendizagem | LOG-SA1 — Fechamento do turno na linha de estampagem. Aula 2 de 4 da SA. |
| Pré-requisitos | Aula 1: algoritmo, ordem dos passos, instrução precisa, diagrama de passos no draw.io, salvar e abrir arquivos `.drawio`. |
| Nível de complexidade | Baixa (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | draw.io (diagrams.net), previsto nos recursos da SA1 do plano de ensino aprovado; Bloco de Notas do Windows. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá **representar um algoritmo em fluxograma**, com os símbolos convencionais de início/fim, entrada/saída e processo, e **escrever o mesmo algoritmo em pseudocódigo**, mantendo a sequência lógica dos passos, para as duas primeiras contas do fechamento do turno.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB01 | Identificar a sequência lógica de passos em um algoritmo | PC p. 29 | Pseudocódigo da AT03; caça aos erros de ordem (AT04); ordem das leituras e contas no desafio (AT05) |
| LOG-CB04 | Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões | PC p. 29 | Símbolos (AT01), conversão no draw.io (AT02), erros de símbolo e de conexão (AT04), fluxograma do desafio (AT05) |

### Conhecimentos relacionados (ementa, PC p. 29)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 1.2.1 | Sequência | Desenvolvido: a ordem dos passos no fluxograma e no pseudocódigo; teste linha a linha |
| 1.3 | Fluxogramas | Desenvolvido: terminal, entrada/saída, processo e setas; entrada, processamento e saída |

O pseudocódigo é usado como forma de escrever o algoritmo da sequência (1.2.1), sem declaração de tipos. Variáveis e tipos de dados são da Aula 4 (conhecimento 3, plano de ensino aprovado).

### Capacidades socioemocionais

**LOG-CS01 — Demonstrar autogestão** (PC p. 30): continua em observação, sem registro avaliativo. Comportamentos observáveis hoje: salvar os arquivos em `LOG\Aula02` com os nomes pedidos e cumprir os tempos. Avaliação na Aula 4 (critério LOG-SA1-CR06).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.1 "Utilizando linguagens de programação". O fluxograma e o pseudocódigo são a etapa que vem logo antes de codificar.
- **Na indústria:** fluxogramas de processo e de procedimentos são usados para que todos os turnos sigam o mesmo caminho.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Elementos do plano de aula | MSEP p. 143 |
| Situação-problema da SA1 (continuação) | MSEP p. 116 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Avaliação formativa (função) | MSEP p. 125 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+25 | 25 | Acolhimento; devolutiva da diagnóstica e do desafio da Aula 1; as cinco atividades de hoje | Exposição dialogada; feedback coletivo |
| E2 | T+25 a T+55 | 30 | Fluxograma: por que símbolos, os três símbolos, entrada-processamento-saída; exemplo do saldo de gols; AT01 | Exposição dialogada; atividade prática |
| E3 | T+55 a T+90 | 35 | Os símbolos no draw.io: demonstração (saldo de gols) e AT02 | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+90 a T+125 | 35 | Pseudocódigo: comandos, nomes, do fluxograma ao texto; Bloco de Notas; AT03 | Exposição dialogada; atividade prática |
| E5 | T+125 a T+150 | 25 | AT04 — caça aos erros | Trabalho em grupo (duplas) |
| E6 | T+150 a T+200 | 50 | AT05 — desafio (AT07 apoio; AT06 complementar) | Atividade prática individual com mediação |
| E7 | T+200 a T+225 | 25 | Correção com a solução no draw.io, autoavaliação e próxima aula | Exposição dialogada; feedback coletivo |

**Conferência do tempo:** 25 + 30 + 35 + 35 + 25 + 50 + 25 = **225 min letivos**. Intervalo: 15 min, fora da soma.

### E1 — Acolhimento e devolutiva (T+0 a T+25, 25 min)

- **Docente:** faz a devolutiva coletiva da diagnóstica (pontos fortes da turma e o que será reforçado, sem expor resultados individuais); entrega o feedback escrito do desafio da Aula 1; mostra as cinco atividades de hoje.
- **Alunos:** leem o feedback e anotam o que vão melhorar; abrem a pasta `LOG` e criam `Aula02`.
- **Recursos:** slides 1 a 4; feedback escrito da Aula 1; resumo do `Registro_Diagnostico.xlsx` da Aula 1.
- **Resultado esperado:** cada aluno sabe o que precisa revisar; pasta `LOG\Aula02` criada.

### E2 — Fluxograma (T+25 a T+55, 30 min)

- **Docente:** explica por que o fluxograma usa símbolos combinados (placas de trânsito, regras do futebol); apresenta os três símbolos e a seta; relaciona com entrada, processamento e saída (controle, console e tela do videogame); mostra o exemplo do saldo de gols; aplica e corrige a AT01.
- **Alunos:** classificam passos do dia a dia e da fábrica; fazem a AT01.
- **Recursos:** slides 5 a 11; Material Teórico, seções 2 a 5.
- **Resultado esperado:** a turma reconhece o símbolo de cada tipo de passo.

### E3 — Os símbolos no draw.io (T+55 a T+90, 35 min)

- **Docente:** monta ao vivo o fluxograma do saldo de gols (10 min), mostrando onde estão os símbolos e como copiar da legenda; conduz a AT02, fazendo junto a primeira troca de símbolo (25 min).
- **Alunos:** acompanham; convertem o diagrama do total de dois turnos em fluxograma e salvam.
- **Recursos:** slides 12 a 16; draw.io; Guia do draw.io, seção 11; arquivos da pasta `Atividades/drawio`; tutorial do docente.
- **Resultado esperado:** todos salvaram `AT02_dois_turnos_fluxograma.drawio` com os símbolos certos.

### Intervalo (15 min, não letivo)

Slide 17.

### E4 — Pseudocódigo (T+90 a T+125, 35 min)

- **Docente:** apresenta o pseudocódigo e os comandos `leia`, `<-` e `escreva`; as regras dos nomes; a correspondência símbolo-linha; mostra como abrir o Bloco de Notas e salvar `.txt` (20 min); conduz a AT03 (15 min).
- **Alunos:** acompanham a tradução do saldo de gols; escrevem o pseudocódigo da pontuação no videogame e testam.
- **Recursos:** slides 18 a 23; Bloco de Notas; arquivos da pasta `Atividades/pseudocodigo`; Material Teórico, seções 7 a 9.
- **Resultado esperado:** `AT03_pontuacao.txt` salvo, com uma linha por símbolo.

### E5 — Caça aos erros (T+125 a T+150, 25 min)

- **Docente:** forma duplas; projeta ou entrega o fluxograma com erros; corrige com a turma (5 min).
- **Alunos:** encontram e corrigem os três erros.
- **Recursos:** slides 24 e 25; `AT04_Inspecao_com_erros` (imagem impressa ou arquivo).
- **Resultado esperado:** a maioria das duplas encontra pelo menos 2 dos 3 erros.

### E6 — Desafio profissional (T+150 a T+200, 50 min)

- **Docente:** apresenta o desafio e os critérios; indica a AT07 para quem precisa de apoio e a AT06 para quem termina antes; circula fazendo perguntas, sem dar a resposta; nos últimos 5 min, confere se todos salvaram.
- **Alunos:** fazem a AT05 (ou a AT07): fluxograma, pseudocódigo e teste; quem termina faz a AT06.
- **Recursos:** slides 26 a 28; draw.io; Bloco de Notas; Ficha do turno (Aula 2).
- **Resultado esperado:** fluxograma e pseudocódigo salvos; teste com 873 peças boas e 3 % de refugo.

### E7 — Fechamento (T+200 a T+225, 25 min)

- **Docente:** abre a solução no draw.io e no Bloco de Notas e confere com a turma; conduz o semáforo; antecipa a Aula 3 (primeiro programa em C#).
- **Alunos:** comparam com a solução; fazem a autoavaliação.
- **Recursos:** slides 29 a 31; `Material_do_Docente/Gabaritos/`.
- **Resultado esperado:** cada aluno sabe o que acertou e o que revisar; o docente tem o retrato da turma para a Aula 3.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 14 seções curtas: retomada da Aula 1; o que é fluxograma; os três símbolos; entrada, processamento e saída; exemplos resolvidos do esporte e do videogame; fluxograma no draw.io; pseudocódigo e seus comandos; do fluxograma ao pseudocódigo; teste; boas práticas e erros comuns; indústria; resumo; palavras novas; verificação.

**Guia da ferramenta:** `../Ferramentas/Guia_drawio.md` (e PDF), com a nova seção 11 (símbolos do fluxograma e copiar da legenda), capturada em 18/12/2026.

**Apresentação:** `Apresentacao.pptx`, 31 slides em sequência didática (cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta e o que esperar do aluno), com anotações do apresentador, para uso do docente. Para os alunos, distribua `Apresentacao.pdf`, só com os slides.

## E. Demonstração prática

Esta aula **não tem código para o aluno**. A programação em C# começa na Aula 3. A demonstração prática é feita com as ferramentas da aula:

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | draw.io (<https://app.diagrams.net>) e Bloco de Notas do Windows. |
| Como criar o "projeto" | draw.io: diagrama em branco, salvo como `.drawio` em `LOG\Aula02`. Bloco de Notas: arquivo `.txt` em `LOG\Aula02`. |
| Passo a passo | Guia do draw.io, seções 2 a 5, 7 e 11; Material Teórico, seção 7 (comandos do pseudocódigo). |
| Resultado esperado | Fluxograma igual a `Atividades/drawio/Exemplo_Saldo_de_Gols.drawio` e pseudocódigo igual a `Atividades/pseudocodigo/Exemplo_saldo_de_gols.txt`. |
| Exemplos de entrada e saída | Saldo de gols: 3 e 1 → 2. Pontuação: 1.500 e 2.300 → 3.800. |
| Possíveis erros e correção | Material Teórico, seção 10; Guia do draw.io, seção 10. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas do draw.io de cada arquivo. |

**Validação técnica:** os 11 arquivos `.drawio` foram gerados por `_fontes/drawio_a002.py` e abertos no draw.io (editor e visualizador) em 18/12/2026, com renderização correta. As contas dos testes vêm de `_fontes/sa1_dados.py`. O pseudocódigo não é executável: é conferido por teste manual, linha a linha.

## F. Atividades

`Atividades/Atividades_Aula_002.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação | 8 min |
| AT02 | Prática guiada (draw.io) | 20 min |
| AT03 | Individual (Bloco de Notas) | 15 min |
| AT04 | Dupla | 20 min |
| AT05 | Desafio profissional (draw.io e Bloco de Notas) | 35 min |
| AT06 | Complementar, para alunos avançados | 15 min |
| AT07 | Apoio, para alunos com dificuldade | 35 min, no lugar da AT05 |

Anexos: `Ficha_do_Turno_Aula2.md`; a pasta `drawio/` (legenda, 2 exemplos resolvidos e 4 arquivos iniciais) e a pasta `pseudocodigo/` (2 exemplos resolvidos e 1 arquivo com lacunas).

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_002.md`.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| LOG-CB01 e LOG-CB04 no fechamento do turno | Formativa (sem nota) | Lista de verificação C1 a C4 | Arquivos `.drawio` e `.txt`; teste anotado |
| LOG-CS01 | Observação (sem registro) | Rubrica de 4 níveis (Guia do docente) | Arquivos salvos com o nome pedido; tempos cumpridos |
| Percepção do aluno | Autoavaliação | Semáforo | Contagem de cores por item |

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir):

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**: sequência didática, preparação, passo a passo de cada atividade com as telas do draw.io, erros esperados, perguntas, intervenções e rubrica.
- `Gabaritos/Gabarito_Aula_002.md` — respostas de todas as atividades.
- `Gabaritos/drawio/`, `Gabaritos/pseudocodigo/` e `Gabaritos/img/` — soluções prontas e as imagens delas.
- `img/tutorial_*.png` — telas do draw.io usadas no tutorial.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB01 e LOG-CB04; conhecimentos 1.2.1 e 1.3 (PC p. 29). |
| Está fundamentada na MSEP? | Sim. Elementos do plano de aula (p. 143), estratégias (p. 116 e 121), avaliação (p. 125 e 152), feedback (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29). |
| O tempo das atividades é realista? | Sim para uma turma iniciante, com folga de 15 min na E6. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim, `Material_Teorico.md`, mais o Guia do draw.io (seção 11). |
| Existem exemplos práticos? | Sim: saldo de gols e pontuação no videogame (fluxograma e pseudocódigo) e total de dois turnos (pseudocódigo). |
| Existem atividades contextualizadas? | Sim: esporte, videogame e fábrica (total de dois turnos, inspeção da peça, fechamento do turno), na Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | A aula não tem código. Os pseudocódigos foram conferidos por teste manual; os `.drawio` foram abertos e renderizados no draw.io em 18/12/2026. |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim, `Avaliacao/Criterios_e_Instrumentos_Aula_002.md`. |
| Existem instrumentos de avaliação? | Sim: lista de verificação do desafio e semáforo. |
| As referências são verificáveis? | Sim. Endereços eletrônicos conferidos em 17/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: três símbolos, três comandos e duas contas, com apoio (AT07) e desafio extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: transforma o diagrama da Aula 1 em fluxograma e prepara o pseudocódigo que vira C# nas Aulas 3 e 4. |
| Está registrada no cronograma? | Sim, LOG-A002 no cronograma mestre (data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 18/12/2026 | Recorte definido pelo docente: duas contas; pseudocódigo no Bloco de Notas. |
| v0.1 | 18/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 18/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"). |
