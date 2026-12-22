# LOG-A001 — Acolhimento, diagnóstico e algoritmos na indústria

> **Status de produção:** **Aprovado** · **Versão:** v0.3 · **Elaborado em:** 17/12/2026 · **Validação:** aprovada pelo docente responsável em 17/12/2026 ("Aprovo a v0.3"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
> A v0.1 recebeu o parecer **Necessita ajustes** do docente responsável: "Achei muito complexo para primeira aula, tem que ser algo mais simples para os alunos" e "Quero ferramentas para desenvolver e o que for proposto já desenvolvido para ter material de embasamento". A v0.1 está guardada em `09_Historico_de_Alteracoes/LOG-A001_v0.1_necessita_ajustes.zip`.
> A v0.2 recebeu do docente responsável a aprovação dos exemplos e o pedido de ajustes: "Quero mais exemplos do cotidiano dos alunos relacionado praticar um esporte, jogar videogame"; nos slides, "uma sequência que vai ficar didática", com cada atividade mostrando o que vai ser ensinado, a ferramenta a ser utilizada e o que esperar do aluno; e "um tutorial para o docente aplicar a aula e levar a aula".
> Plano de ensino de LOG v0.2 aprovado em 15/12/2026. Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas: **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023); **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## O que mudou da v0.1 para a v0.2

| Na v0.1 | Na v0.2 |
|---|---|
| 11 etapas e 7 atividades longas | 9 etapas; as 7 atividades continuam, mas curtas e simples |
| Desafio com 4 indicadores (percentual, horas efetivas, peças por hora, meta) | Desafio com **uma** conta: peças boas = produzidas − refugadas |
| Entrada/processamento/saída, seleção, repetição, constantes e teste de mesa | Três ideias: algoritmo, ordem dos passos, instrução precisa |
| Algoritmo só em texto | Algoritmo desenhado no **draw.io**, ferramenta prevista no plano de ensino para a SA1 |
| Diagnóstica de 25 min, 7 questões | Diagnóstica de 20 min, 5 questões |
| Sem material de apoio pronto | Exemplos resolvidos e arquivos iniciais prontos no draw.io, guia da ferramenta com telas reais, soluções prontas no gabarito |

## O que mudou da v0.2 para a v0.3

| Pedido do docente | O que foi feito |
|---|---|
| Mais exemplos do cotidiano: esporte e videogame | Dois exemplos resolvidos novos no draw.io (cobrar um pênalti; começar uma partida no videogame), com imagens; esporte e videogame também nos slides do dia a dia, da ordem e do bom passo, e no material teórico. Os exemplos já aprovados foram mantidos. |
| Sequência didática nos slides | Slide 3 com as cinco atividades em sequência; antes de cada atividade, um slide de abertura com **o que vai ser ensinado**, **a ferramenta a ser utilizada** e **o que esperar do aluno**, mais como conduzir. A apresentação passou de 30 para 40 slides. |
| Tutorial para o docente aplicar a aula | `Material_do_Docente/Guia_do_Docente.md` virou um tutorial passo a passo, na ordem da aula, com 6 telas do draw.io de cada arquivo usado (início e solução) e as telas do Guia do draw.io. |

Tempos, atividades, avaliação e gabaritos não mudaram.

Os 4 indicadores continuam na SA1: entram na Aula 2 (fluxograma) e no programa das Aulas 3 e 4, como prevê a SA1 aprovada (critério LOG-SA1-CR04).

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A001 |
| Número da aula | 1 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 01/02/2027 no cronograma mestre. **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária (hipótese do cronograma; horário real pendente, PEN-03). |
| Carga horária acumulada | 3,75 h de 75 h (5 %) |
| Tema | Algoritmos: do dia a dia à fábrica |
| Situação de aprendizagem | LOG-SA1 — Fechamento do turno na linha de estampagem (situação-problema). Aula 1 de 4 da SA. |
| Pré-requisitos | Requisito de acesso ao curso: ensino médio a partir da 2ª série ou concluído (PC p. 12). Não há aula anterior. Leitura de enunciados, subtração e uso básico do computador são verificados na avaliação diagnóstica desta aula. |
| Nível de complexidade | Baixa (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramenta | draw.io (diagrams.net), no navegador ou instalado. Previsto nos recursos da SA1 do plano de ensino aprovado. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá **explicar o que é um algoritmo**, **colocar passos em ordem** e **desenhar no draw.io um algoritmo em sequência** que resolve um problema simples de produção: calcular as peças boas do turno.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB01 | Identificar a sequência lógica de passos em um algoritmo | PC p. 29 | Professor-robô e AT01 (E3), dinâmica AT02, café no draw.io (AT03), setup da prensa (AT04) |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Desafio das peças boas, com teste e análise do número do líder (AT05/AT07); percentual de refugo (AT06) |

### Conhecimentos relacionados (ementa, PC p. 29)

| Item | Conhecimento | Profundidade nesta aula |
|---|---|---|
| 1 | Lógica e algoritmos | Introdução |
| 1.1 | Definição | Desenvolvido: o que é algoritmo, exemplos do dia a dia e da fábrica, instrução precisa |
| 1.2 | Estruturas | Só o nome: a sequência é a primeira estrutura; as outras vêm depois |
| 1.2.1 | Sequência | Desenvolvido: ordem dos passos, diagrama de passos no draw.io, teste com números de exemplo |

Seleção (1.2.2), repetição (1.2.3) e fluxogramas (1.3) **não** são trabalhados nesta aula. Fluxograma entra na Aula 2; seleção e repetição, na SA2 e na SA3, como no plano de ensino aprovado.

### Capacidades socioemocionais

**LOG-CS01 — Demonstrar autogestão** (PC p. 30). A capacidade pertence à SA1 e é **avaliada na Aula 4** (critério LOG-SA1-CR06). Nesta aula ela é só introduzida, sem registro avaliativo: combinados da turma, salvar os arquivos na pasta `LOG\Aula01` com o nome pedido e cumprir os tempos.

### Relação com as atividades profissionais

- **Competência geral do técnico (PC p. 13)** e **função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.1 "Utilizando linguagens de programação". Antes de codificar, o profissional transforma uma necessidade da empresa em passos lógicos. É isso que esta aula exercita.
- **Na indústria:** instruções de trabalho, procedimentos de troca de ferramenta e cálculos de produção são algoritmos escritos para pessoas. O técnico em desenvolvimento de sistemas os transforma em programas.

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Elementos do plano de aula (capacidades, conhecimentos, estratégias, recursos, resultados, critérios e instrumentos) | MSEP p. 143 |
| Situação-problema como estratégia desafiadora da SA1 | MSEP p. 116 |
| Exposição dialogada, atividade prática, trabalho em grupo e dinâmica de grupo | MSEP p. 121 |
| Avaliação diagnóstica (função) | MSEP p. 125 |
| Diagnóstico e mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E5 e E6. O horário de relógio depende do horário oficial da turma (PEN-03).

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | Acolhimento, combinados, como será a UC; demonstração rápida do programa final | Exposição dialogada |
| E2 | T+20 a T+40 | 20 | Avaliação diagnóstica curta | Avaliação diagnóstica (questionário e tarefa prática curta) |
| E3 | T+40 a T+70 | 30 | O que é um algoritmo; professor-robô; AT01 | Exposição dialogada; atividade prática |
| E4 | T+70 a T+95 | 25 | AT02 — Dinâmica "Só faço o que está escrito" | Dinâmica de grupo (duplas) |
| E5 | T+95 a T+120 | 25 | A ferramenta: draw.io (demonstração) e AT03 — café da equipe | Exposição dialogada com demonstração; atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E6 | T+120 a T+135 | 15 | A fábrica e a situação-problema; exemplo resolvido do total de dois turnos | Situação-problema; exposição dialogada |
| E7 | T+135 a T+160 | 25 | AT04 — Setup da prensa: pôr os passos em ordem | Atividade prática individual e em dupla |
| E8 | T+160 a T+200 | 40 | AT05 — Desafio: o diagrama das peças boas. AT07 para quem precisa de apoio; AT06 para quem termina antes | Atividade prática individual com mediação |
| E9 | T+200 a T+225 | 25 | Correção com a solução no draw.io, autoavaliação e fechamento | Exposição dialogada; feedback coletivo |

**Conferência do tempo:** 20 + 20 + 30 + 25 + 25 + 15 + 25 + 40 + 25 = **225 min letivos**. Intervalo: 15 min, fora da soma.

### E1 — Acolhimento (T+0 a T+20, 20 min)

- **Conteúdo:** objetivo da UC (PC p. 29), as 4 SAs, como será a avaliação, a empresa fictícia Metalúrgica Horizonte, combinados.
- **Docente:** apresenta-se; mostra os slides de objetivo, SAs, avaliação e combinados; mostra o programa de demonstração com o **turno de demonstração** (800, 16, 30), no máximo 3 min, sem mostrar o código; pede que todos criem a pasta `LOG\Aula01`.
- **Alunos:** apresentam-se com uma palavra sobre o que esperam do curso; criam a pasta.
- **Recursos:** slides 1 a 8 (o slide 3 mostra a sequência das 5 atividades); projetor; programa `Material_do_Docente/Demonstracao_FechamentoTurno`.
- **Resultado esperado:** turma acolhida, combinados no quadro, pasta criada em todos os computadores.

### E2 — Avaliação diagnóstica (T+20 a T+40, 20 min)

- **Docente:** explica que não vale nota; distribui `Avaliacao/Avaliacao_Diagnostica.pdf`; avisa o tempo aos 10 e aos 17 min; marca quem não conseguiu fazer a tarefa prática B2.
- **Alunos:** respondem sozinhos; fazem a tarefa prática no computador.
- **Recursos:** slide 9; folha impressa; computador.
- **Resultado esperado:** diagnósticas recolhidas; docente sabe quem vai precisar de ajuda para salvar arquivos.

### E3 — O que é um algoritmo (T+40 a T+70, 30 min)

- **Docente:** (1) pergunta "o que vocês fizeram hoje, passo a passo, antes de chegar aqui?" e mostra exemplos do dia a dia, incluindo **cobrar um pênalti** e **começar uma partida no videogame**, e da fábrica (5 min); (2) conduz o **professor-robô**: a turma dita instruções para o robô ir da porta ao quadro e escrever OLÁ, e o docente executa ao pé da letra (10 min); (3) constrói a definição, mostra a ordem no esporte e no videogame e as regras de um bom passo (10 min); (4) aplica e corrige a AT01 (5 min).
- **Alunos:** dão exemplos; ditam instruções ao robô e corrigem as que falharam; fazem a AT01.
- **Recursos:** slides 10 a 18 (o slide 17 abre a Atividade 1); pincel de quadro; Material Teórico, seções 1 a 4.
- **Resultado esperado:** a turma diz com as próprias palavras o que é um algoritmo e por que a ordem e a precisão importam.

### E4 — Dinâmica AT02 (T+70 a T+95, 25 min)

- **Docente:** forma duplas; entrega os envelopes com as Figuras A e B; controla o tempo; conduz a conversa.
- **Alunos:** escrevem as instruções e desenham sem perguntar; comparam os desenhos.
- **Recursos:** slides 19 a 21 (o slide 19 abre a Atividade 2); Figuras A e B (`Material_do_Docente/Figuras_Dinamica_AT02.pdf`).
- **Resultado esperado:** a dupla aponta uma instrução que causou erro e diz como ela ficaria precisa.

### E5 — A ferramenta: draw.io (T+95 a T+120, 25 min)

- **Docente:** monta ao vivo no draw.io o diagrama "escovar os dentes", explicando cada clique, mostra salvar e abrir e os exemplos prontos do esporte e do videogame (10 min); conduz a AT03, fazendo junto os dois primeiros passos (15 min).
- **Alunos:** acompanham a demonstração; abrem `AT03_Fazer_Cafe_embaralhado.drawio`, organizam, ligam e salvam.
- **Recursos:** slides 22 a 28 (o slide 27 abre a Atividade 3); draw.io; Guia do draw.io; arquivos da pasta `Atividades/drawio`; tutorial do docente.
- **Resultado esperado:** todos abriram, editaram e salvaram um arquivo `.drawio` na pasta `LOG\Aula01`.

### Intervalo (15 min, não letivo)

Slide 29. Deixe o draw.io aberto nos computadores.

### E6 — A fábrica e a situação-problema (T+120 a T+135, 15 min)

- **Docente:** apresenta o líder do turno e a ficha do turno A ("o supervisor desconfiou deste número"), sem fazer a conta; mostra no draw.io o exemplo resolvido do total de dois turnos e testa com a turma.
- **Alunos:** leem a ficha; acompanham o teste do exemplo.
- **Recursos:** slides 30 a 32; Ficha do turno; `Exemplo_Total_de_Dois_Turnos.drawio`.
- **Resultado esperado:** a turma entende o que são peças produzidas, refugadas e boas, e reconhece a ordem ler, calcular, mostrar.

### E7 — AT04: setup da prensa (T+135 a T+160, 25 min)

- **Docente:** entrega a Folha da AT04; controla os tempos (10 sozinho, 5 em dupla, 10 de correção); corrige com a ordem de referência e os pontos de segurança.
- **Alunos:** ordenam as 8 letras; comparam com a dupla; escrevem um motivo.
- **Recursos:** slides 33 e 34 (o slide 33 abre a Atividade 4); `Atividades/Folha_Setup_Prensa.pdf`.
- **Resultado esperado:** a maioria coloca desligar e bloquear antes de mexer na ferramenta e o teste no fim.

### E8 — Desafio profissional (T+160 a T+200, 40 min)

- **Docente:** apresenta o desafio e os critérios; indica a AT07 para quem precisa de apoio e a AT06 para quem termina antes; circula fazendo perguntas, sem dar a conta; nos últimos 5 min, confere se todos salvaram.
- **Alunos:** fazem a AT05 (ou a AT07) no draw.io, testam com a ficha e respondem sobre o número do líder; quem termina faz a AT06.
- **Recursos:** slides 35 a 37 (o slide 35 abre a Atividade 5); draw.io; arquivos `AT05_Pecas_Boas_inicio.drawio` e `AT07_Pecas_Boas_embaralhado.drawio`; Ficha do turno.
- **Resultado esperado:** diagrama das peças boas salvo; teste com 873; o erro do líder (927) identificado.

### E9 — Fechamento (T+200 a T+225, 25 min)

- **Docente:** abre a solução no draw.io e faz o teste com a turma (10 min); revisa as regras de um bom passo (5 min); conduz o semáforo (5 min); antecipa a Aula 2 (5 min).
- **Alunos:** comparam o próprio diagrama com a solução; fazem a autoavaliação.
- **Recursos:** slides 38 a 40; `Material_do_Docente/Gabaritos/drawio/AT05_Pecas_Boas_solucao.drawio`.
- **Resultado esperado:** cada aluno sabe o que acertou e o que precisa revisar; o docente tem o retrato da turma para a Aula 2.

## D. Material teórico

`Material_Teorico.md` (e `Material_Teorico.pdf` para distribuição), 10 seções curtas: algoritmos no dia a dia e na fábrica, a ordem dos passos, instruções precisas, como escrever um bom passo (com erros comuns), o diagrama de passos no draw.io (exemplos resolvidos: escovar os dentes, cobrar um pênalti e começar uma partida no videogame), o algoritmo do líder do turno (exemplo resolvido e teste), aplicações na indústria, resumo, palavras novas e questões de verificação.

**Guia da ferramenta:** `../Ferramentas/Guia_drawio.md` (e PDF), com 12 telas reais do draw.io capturadas em 17/12/2026. Fica na pasta da UC porque será usado também na Aula 2 e na SA2.

**Apresentação:** `Apresentacao.pptx`, 40 slides em sequência didática (cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta e o que esperar do aluno), com anotações do apresentador, para uso do docente: as anotações trazem respostas. Para os alunos, distribua `Apresentacao.pdf`, só com os slides.

## E. Demonstração prática

Esta aula **não tem código para o aluno**. A programação em C# começa na Aula 3. A demonstração prática da aula é a **ferramenta**:

| Item | Nesta aula |
|---|---|
| Ferramenta necessária | draw.io no navegador (<https://app.diagrams.net>) ou instalado (<https://www.drawio.com>). |
| Como criar o "projeto" | Abrir o draw.io; diagrama em branco; salvar como `.drawio` na pasta `LOG\Aula01`. |
| Passo a passo | Guia do draw.io, seções 1 a 9: inserir caixa, escrever, criar o próximo passo ligado, ligar caixas, salvar, abrir, exportar. |
| Resultado esperado | Diagrama "escovar os dentes" igual a `Atividades/drawio/Exemplo_Escovar_os_Dentes.drawio`. Exemplos prontos para consulta: `Exemplo_Cobrar_Penalti.drawio` e `Exemplo_Comecar_Partida_Videogame.drawio`. |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas do draw.io de cada arquivo. |
| Exemplos de entrada e saída | Teste do exemplo resolvido: turno A = 900 e turno B = 1.000; resultado 1.900 peças. |
| Possíveis erros e correção | Guia do draw.io, seção 10 (caixa apagada, arquivo perdido, seta solta, texto que não cabe). |

**Validação técnica:** os 8 arquivos `.drawio` foram gerados por `_fontes/drawio_a001.py` e abertos no draw.io (app.diagrams.net e viewer.diagrams.net) em 17/12/2026, com renderização correta. As imagens da aula foram obtidas dessa renderização. O programa C# de demonstração da E1 foi compilado e executado com .NET SDK 10.0.100 em 15/12/2026.

## F. Atividades

`Atividades/Atividades_Aula_001.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação | 5 min |
| AT02 | Dupla (dinâmica) | 25 min |
| AT03 | Prática guiada (draw.io) | 15 min |
| AT04 | Individual (depois em dupla) | 25 min |
| AT05 | Desafio profissional (draw.io) | 30 min |
| AT06 | Complementar, para alunos avançados | 10 min |
| AT07 | Apoio, para alunos com dificuldade | 30 min, no lugar da AT05 |

Anexos: `Ficha_do_Turno_Caso1.md`, `Folha_Setup_Prensa.md` e a pasta `drawio/` com 4 exemplos resolvidos (escovar os dentes, cobrar um pênalti, começar uma partida no videogame, total de dois turnos) e 3 arquivos iniciais.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_001.md`.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Perfil de entrada e pré-requisitos | Diagnóstica (sem nota) | Questionário de 20 min e tarefa prática | Folha respondida; arquivo `.txt` na pasta |
| LOG-CB01 e LOG-CB09 no diagrama das peças boas | Formativa (sem nota) | Lista de verificação C1 a C4 | Arquivo `.drawio`; teste anotado; resposta sobre o número do líder |
| LOG-CS01 | Observação (sem registro) | Rubrica de 4 níveis (Guia do docente) | Arquivos salvos com o nome pedido; tempos cumpridos |
| Percepção do aluno | Autoavaliação | Semáforo | Contagem de cores por item |

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir):

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**: sequência didática, preparação, passo a passo de cada atividade (o que vai ser ensinado, ferramenta, o que esperar do aluno, como conduzir) com as telas do draw.io, erros esperados, perguntas, intervenções e rubrica.
- `img/tutorial_*.png` — telas do draw.io com cada arquivo da aula aberto (início e solução), usadas no tutorial.
- `Gabaritos/Gabarito_Aula_001.md` — respostas de todas as atividades e da diagnóstica.
- `Gabaritos/drawio/` e `Gabaritos/img/` — soluções prontas no draw.io (AT03, AT05/AT07, AT06) e as imagens delas.
- `Figuras_Dinamica_AT02.md` — figuras da dinâmica.
- `Registro_Diagnostico.xlsx` — registro da diagnóstica (campos vazios; fórmulas testadas).
- `Demonstracao_FechamentoTurno/` — programa de demonstração (mostrar só a execução).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. Capacidades LOG-CB01 e LOG-CB09 e conhecimentos 1 a 1.2.1 (PC p. 29). |
| Está fundamentada na MSEP? | Sim. Elementos do plano de aula (p. 143), estratégias (p. 116 e 121), avaliação (p. 125 e 152), feedback (p. 157). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 29). |
| O tempo das atividades é realista? | Sim para uma turma iniciante: atividades curtas, com folga de 10 min na E8. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim, `Material_Teorico.md`, mais o Guia do draw.io. |
| Existem exemplos práticos? | Sim: escovar os dentes, cobrar um pênalti, começar uma partida no videogame e total de dois turnos, resolvidos no draw.io. |
| Existem atividades contextualizadas? | Sim: café da equipe, setup da prensa e peças boas, todas na Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | A aula não tem código para o aluno. Os arquivos `.drawio` foram abertos e renderizados no draw.io em 17/12/2026. O programa de demonstração foi compilado e executado em 15/12/2026. |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim, `Avaliacao/Criterios_e_Instrumentos_Aula_001.md`. |
| Existem instrumentos de avaliação? | Sim: questionário diagnóstico e lista de verificação do desafio. |
| As referências são verificáveis? | Sim. Endereços eletrônicos conferidos em 15/12/2026 e 17/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: três ideias, uma conta, uma ferramenta, com apoio (AT07) e desafio extra (AT06). |
| Possui conexão com as aulas anteriores? | É a primeira aula. Conecta-se à Aula 2: o diagrama das peças boas vira fluxograma. |
| Está registrada no cronograma? | Sim, LOG-A001 no cronograma mestre (data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o histórico de validação (v0.1 e v0.2 Necessita ajustes; v0.3 Aprovado) na base `Base_Planejamento_DS.xlsx`. O painel mostra os dados após *Atualizar* no Power BI Desktop. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 15/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 15/12/2026 | Parecer do docente responsável: **Necessita ajustes** (muito complexa para a primeira aula; pedir ferramenta e material de apoio pronto). |
| v0.2 | 17/12/2026 | Versão simplificada com draw.io, exemplos e soluções prontos, guia da ferramenta com telas reais. Enviada para validação. |
| v0.2 | 17/12/2026 | Parecer do docente responsável: exemplos aprovados; **Necessita ajustes** (mais exemplos de esporte e videogame, sequência didática por atividade nos slides, tutorial do docente). |
| v0.3 | 17/12/2026 | Exemplos de esporte e videogame, slides de abertura de cada atividade (40 slides), Guia do docente como tutorial com telas. Enviada para validação. |
| v0.3 | 17/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.3"). |
