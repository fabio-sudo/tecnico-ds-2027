# LOG-A008 — Entrega da SA2: o classificador da P-07

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 22/12/2026 · **Validação:** aprovada pelo docente responsável em 22/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA2, aprovada em 15/12/2026.
> - Aulas 1 a 7 aprovadas (a Aula 7 em 22/12/2026).
>
> **Formato definido pelo docente em 22/12/2026:**
>
> - **Começo:** devolver as folhas da Aula 7 e fazer uma revisão curta com um exemplo de jogo.
> - **Prova individual:** o aluno termina o programa das três faixas com a recusa e faz os commits que faltarem. O docente testa cada programa com uma bateria de casos pronta.
> - **Conversa rápida com cada aluno:** ele explica por que o CRÍTICO vem antes da ATENÇÃO.
> - **O que já foi feito vale:** o fluxograma e o relato do defeito da Aula 7 contam como evidência, sem refazer na prova.
> - **Fim:** autoavaliação e um roteiro de recuperação para quem precisar.
>
> Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A008 |
| Número da aula | 8 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 29/03/2027 (segunda-feira) no cronograma mestre (ENC-0038). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 30,00 h de 75 h (40 %) |
| Tema | Entrega da SA2: classificador da P-07 |
| Situação de aprendizagem | LOG-SA2 — Alerta de condição da prensa P-07. Aula 4 de 4 da SA (Aulas 5 a 8): **etapa 7**, "Entregar com o histórico de commits" (LOG-SA2, seção 13). |
| Pré-requisitos | Aula 5: o repositório e a tabela das faixas. Aula 6: `if/else`, `&&`, `\|\|` e o losango. Aula 7: `else if`, a recusa, o teste de mesa, o depurador e o repositório com 8 commits. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Visual Studio 2026 Community com o .NET 10; draw.io no navegador; Git para Windows e Terminal do Windows (PowerShell); caderno impresso. **Nenhuma ferramenta nova hoje.** A confirmação dos softwares do laboratório com a TI está pendente (PEN-05). |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **entregar o classificador da P-07**, que recusa leituras inválidas e informa CRÍTICO, ATENÇÃO ou NORMAL, certo em todos os casos da bateria;
- **testar o próprio programa** antes de entregar, escrevendo o resultado pela regra e comparando com a execução;
- **explicar a regra**: quais perguntas o programa faz e por que estão nessa ordem;
- **entregar o trabalho versionado**, com o histórico de commits e a versão final marcada.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB02 | Utilizar tomada de decisão para elaboração do algoritmo | PC p. 29 | AT01; AT05, Partes A e C |
| LOG-CB07 | Aplicar operadores lógicos para avaliar e combinar condições booleanas | PC p. 29 | O `\|\|` na AT01, na AT02 e na AT05; o `&&` na AT06 |
| LOG-CB08 | Utilizar estruturas condicionais para executar instruções com base em uma condição | PC p. 29 | AT01, AT02, AT03 e AT05, Partes A e B |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Achar a causa de um defeito (AT02); teste de mesa (AT03); testar antes de entregar (AT05, Parte B) |
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | AT04 e AT05, Parte D: o repositório **local** com o histórico. O remoto fica para outra aula. |

São as capacidades da linha LOG-A008 do plano de ensino aprovado, com a socioemocional LOG-CS02 (abaixo). A prova também registra, com evidências da Aula 7:

- LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29): LOG-SA2-CR03;
- LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30): LOG-SA2-CR04.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 3.4 | Condicionais | PC p. 29 | Consolidado: recusa, faixas em cascata, ordem das perguntas e limites |
| 6.2 | Comandos iniciais | PC p. 30 | Consolidado: `status`, `add`, `commit` e `log` na entrega |

**Nenhum conhecimento novo.** Os operadores relacionais seguem como conhecimento instrumental para 3.4 (LOG-SA2, seção 17). A **bateria de casos** é o instrumento de teste previsto na LOG-SA2, seções 12 e 15.

### Capacidades socioemocionais

**LOG-CS02 — Demonstrar pensamento analítico** (PC p. 30).

- Critério gradual LOG-SA2-CR06: "Pensamento analítico: decompõe a regra em condições e justifica a ordem dos testes (rubrica de 4 níveis)."
- **Hoje o nível é atribuído**, com as anotações das Aulas 5 a 7, a Parte C da prova e a conversa individual (Critérios, seção 4).

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)". Hoje entram a **documentação**, o **versionamento** e a **rastreabilidade**: a versão entregue fica marcada no histórico.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** antes de aceitar um programa, alguém que não o escreveu aplica casos conhecidos e confere o resultado (Material Teórico, seção 8).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Situação-problema da SA2 (etapa 7) | MSEP p. 116 |
| Demonstração, atividade prática, trabalho em grupo | MSEP p. 121 |
| Gameficação: o jogo "detetive do código" (AT02) | MSEP p. 123 |
| Funções da avaliação: a somativa da SA2 | MSEP p. 125 |
| Instrumentos: ficha de observação, prova prática, autoavaliação | MSEP p. 127, 128 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Elementos do plano de aula | MSEP p. 143 |
| Mediação na prática docente | MSEP p. 152 |
| Menção (conversão pendente do Regimento, PEN-04) | MSEP p. 153-157 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E3 e E4: a prova começa depois dele, sem interrupção.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+15 | 15 | Devolutiva da Aula 7: semáforo e folhas; a etapa 7 da SA2; como vai ser a prova e onde cada critério é avaliado | Feedback coletivo; exposição dialogada |
| E2 | T+15 a T+50 | 35 | Revisão com o controle do videogame (5); AT01, a parada nos boxes (12); AT02, o jogo "detetive do código" (18) | Demonstração; atividade prática guiada; **gameficação** (trabalho em grupo) |
| E3 | T+50 a T+80 | 30 | AT03, correção comentada do teste de mesa em duplas (17); AT04, o que falta no meu trabalho (13) | Trabalho em dupla; atividade prática individual; recuperação contínua |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E4 | T+80 a T+185 | 105 | Orientação da prova (5); **AT05, prova prática da SA2** (100), com a bateria e a conversa individual | **Avaliação prática somativa**, com mediação |
| E5 | T+185 a T+225 | 40 | Recolher (5); correção com a bateria no projetor (12); autoavaliação da SA2 (12); a SA2 em quatro aulas, devolutiva e recuperação (6); próxima aula (5) | Feedback coletivo; autoavaliação |

**Conferência do tempo:** 15 + 35 + 30 + 105 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da soma.

### E1 — Devolutiva da Aula 7 e como vai ser a prova (T+0 a T+15, 15 min)

- **Docente:**
    - apresenta os momentos da aula e as atividades (3 min);
    - retoma a frase do semáforo da Aula 7 com mais vermelhos e devolve a folha da Parte B e o relato do defeito, já corrigidos (6 min);
    - mostra as 7 etapas da SA2 e explica a prova: o que vale da Aula 7, a bateria, a conversa e os critérios (6 min).
- **Alunos:** leem a correção; criam a pasta `LOG\Aula08` e copiam os arquivos da aula; tiram dúvidas sobre a prova.
- **Recursos:** slides 1 a 6; folhas da Aula 7 corrigidas.
- **Resultado esperado:** cada aluno sabe o que já vale para a entrega e o que vai ser conferido hoje.

### E2 — Revisão com jogos (T+15 a T+50, 35 min)

- **Docente:**
    - **demonstra** o `Exemplo_ControleDoVideogame`: a regra, o código e três execuções previstas pela turma (5 min);
    - conduz a **AT01**: a turma decide a ordem, escreve os dois `else if` e testa os 7 casos (12 min);
    - conduz a **AT02**: 7 rodadas com 1 a 5 dedos e a pergunta bônus, com placar no quadro (18 min).
- **Alunos:** preveem as saídas; completam o programa; leem o código em equipe e apontam a linha do defeito.
- **Recursos:** slides 7 a 24; `Codigo_Fonte`; Material Teórico, seções 2 a 4.
- **Resultado esperado:** a maioria tem os 7 casos da AT01 certos, e as equipes acertam pelo menos 5 das 7 rodadas.

### E3 — Preparar a entrega (T+50 a T+80, 30 min)

- **Docente:**
    - forma as duplas da **AT03**, juntando quem acertou 8 linhas ou mais na folha da Aula 7 com quem acertou menos; confere as cinco leituras novas (17 min);
    - conduz a **AT04**, circulando, e anota quem ainda não tem as três faixas (13 min).
- **Alunos:** corrigem a folha explicando um ao outro; fazem a tabela nova; conferem o repositório e escrevem o que falta, **sem mudar nada**.
- **Recursos:** slides 25 a 28; caderno (AT03 e AT04); Guia do Git, seção 18.
- **Resultado esperado:** cada aluno tem a lista do que vai terminar na prova; o docente sabe quem vai usar a AT07.

### Intervalo (15 min, não letivo)

O slide 28 fica na tela.

### E4 — Prova prática da SA2 (T+80 a T+185, 105 min)

- **Docente:**
    - lê as quatro partes, os tempos e as regras da consulta (5 min);
    - acompanha a **AT05** e passa em cada computador: aplica a bateria de 12 casos, confere a lista e conversa sobre a ordem das perguntas, em cerca de 4 min por aluno (100 min);
    - indica a AT07 a quem ainda não tinha as três faixas na AT04, ou travou.
- **Alunos:** terminam o que falta (Parte A, 45 min); testam (Parte B, 20 min); explicam por escrito (Parte C, 20 min); entregam com o commit final (Parte D, 15 min). Quem terminar antes faz a AT06.
- **Recursos:** slides 29 a 37; `Avaliacao/Criterios_e_Instrumentos_Aula_008.md`; `Avaliacao/Conferir_SA2.ps1` (opcional).
- **Resultado esperado:** o repositório de cada aluno termina com o commit `Versão entregue da SA2`; os seis critérios estão registrados ou há cópia do trabalho para conferir depois.

### E5 — Correção e fechamento da SA2 (T+185 a T+225, 40 min)

- **Docente:**
    - recolhe as folhas e a cópia dos repositórios não conferidos (5 min);
    - executa a solução no projetor com casos ditados pela turma e mostra que a ordem trocada e o `&&` dão o mesmo sintoma (12 min);
    - aplica a autoavaliação da SA2 (12 min, com 10 de preenchimento);
    - retoma o que a turma aprendeu nas quatro aulas e explica a devolutiva e a recuperação (6 min);
    - apresenta a SA3 (5 min).
- **Alunos:** ditam os casos e o resultado; preenchem a autoavaliação.
- **Recursos:** slides 38 a 44; `Gabaritos/Codigo/SA2_AlertaP07_entrega`; `Atividades/Autoavaliacao_SA2.md`.
- **Resultado esperado:** as folhas e as autoavaliações recolhidas; a turma sabe quando recebe a devolutiva e o que muda na SA3.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 11 seções curtas:

1. onde estamos na SA2;
2. a revisão em quatro ideias;
3. exemplo resolvido: o controle do videogame, com código, execuções reais e fluxograma;
4. defeitos que se parecem;
5. a bateria de casos de teste;
6. o que é entregue na SA2;
7. o commit da entrega, com as saídas reais;
8. indústria;
9. resumo;
10. palavras novas;
11. verificação.

**Guias das ferramentas:** sem seções novas. A aula usa as da Aula 7: draw.io, seção 13; Visual Studio, seções 10, 13 e 14; Git, seção 18.

**Apresentação:** `Apresentacao.pptx`, 44 slides, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem as respostas das rodadas da AT02, da tabela da AT03 nem o código da P-07: ficam nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Visual Studio 2026 com o .NET 10. |
| Como criar o projeto | O projeto já vem pronto: `Codigo_Fonte/Exemplo_ControleDoVideogame`. O docente copia a pasta para `LOG\Demonstracao` e abre o projeto (Guia do Visual Studio, seção 10). |
| Passo a passo | Tutorial do docente, seção 3, E2. |
| Código-fonte completo | Abaixo. |
| Explicação do código | Duas leituras inteiras; a recusa com quatro comparações; a situação mais grave antes da mais leve; `<=` porque o perigo é o número baixo. |
| Resultado esperado | 20 e 90 dá ALERTA; 60 e 10 dá SEM JOGO; 100 e 101 dá leitura inválida. |
| Exemplos de entrada e saída | Abaixo: as execuções reais. |
| Possíveis erros e correção | São os quatro defeitos da AT02: ordem trocada, `&&` no lugar de `\|\|`, falta do igual e recusa no lugar errado (Material Teórico, seção 4). |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade, com as telas reais. |

```csharp
// Exemplo resolvido: o controle do videogame (revisão da SA2)
// Regra (fictícia): bateria ou sinal fora de 0 a 100 = leitura inválida;
// bateria <= 5 ou sinal <= 10 = SEM JOGO; bateria <= 20 ou sinal <= 40 = ALERTA; nos outros casos = PRONTO.

Console.Write("Bateria do controle (%): ");
int bateria = Convert.ToInt32(Console.ReadLine());
Console.Write("Sinal do controle (%): ");
int sinal = Convert.ToInt32(Console.ReadLine());

if (bateria < 0 || bateria > 100 || sinal < 0 || sinal > 100)
{
    Console.WriteLine("Leitura inválida: confira o controle.");
}
else if (bateria <= 5 || sinal <= 10)
{
    Console.WriteLine("SEM JOGO: carregue ou chegue mais perto.");
}
else if (bateria <= 20 || sinal <= 40)
{
    Console.WriteLine("ALERTA: salve o jogo.");
}
else
{
    Console.WriteLine("PRONTO: pode jogar.");
}
```

Execuções reais:

| Bateria | Sinal | Saída |
|---|---|---|
| 80 | 90 | PRONTO: pode jogar. |
| 20 | 90 | ALERTA: salve o jogo. |
| 60 | 10 | SEM JOGO: carregue ou chegue mais perto. |
| 100 | 101 | Leitura inválida: confira o controle. |

**Validação técnica:**

- 28 programas da aula foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026, com 0 erros e 0 avisos: os exemplos, os pontos de partida, as 7 rodadas da AT02, as soluções, a recuperação e 12 versões da P-07 com erros típicos.
- O roteiro de Git da entrega (9 commits) foi executado com o Git 2.51.2 (`_fontes/codigo_a008.py testar`).
- O conferidor `Conferir_SA2.ps1` foi testado com a solução certa (12 de 12), com três versões erradas, com um programa que não compila e com uma pasta que não existe. Ele não altera o repositório conferido.
- As telas reutilizadas do Terminal e do Visual Studio são capturas reais da Aula 7.

**Não testado:**

- o tempo da conversa individual (4 min por aluno) com uma turma real;
- o conferidor nos computadores do laboratório, onde a escola pode bloquear scripts do PowerShell.

**Pendente (PEN-05):** conferir no laboratório o Visual Studio Community, o draw.io, o Git e o uso de scripts.

## F. Atividades

`Atividades/Atividades_Aula_008.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Prática guiada: a parada nos boxes (Visual Studio, junto com o docente) | 12 min |
| AT02 | Fixação com gameficação: o jogo "detetive do código" (equipes, 1 a 5 dedos) | 18 min |
| AT03 | Dupla: correção comentada do teste de mesa (papel); recuperação contínua da SA2 | 17 min |
| AT04 | Individual: o que falta no meu trabalho? (Terminal, draw.io e Visual Studio) | 13 min |
| AT05 | **Prova prática da SA2** (desafio profissional), individual | 100 min |
| AT06 | Complementar, para quem entregar antes: a parada diz o que fazer | 15 min |
| AT07 | Apoio, para alunos com dificuldade: roteiro da AT05 com as telas esperadas | 100 min, no lugar do enunciado da AT05 |

Anexos:

- `Atividades/Autoavaliacao_SA2.md` (e PDF), a folha da E5;
- a pasta `Codigo_Fonte/` (o exemplo resolvido e o ponto de partida da AT01);
- a pasta `Atividades/drawio/` (o fluxograma do exemplo).

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_008.md`.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| LOG-SA2-CR01 (LOG-CB02, CB08) | **Somativa** | Prova prática com a bateria de 12 casos (MSEP p. 128) | O programa executando a bateria |
| LOG-SA2-CR02 (LOG-CB07) | **Somativa** | Lista de verificação (MSEP p. 129-133) | `Program.cs` da SA2 |
| LOG-SA2-CR03 (LOG-CB04) | **Somativa** | Lista de verificação | Fluxograma da Aula 7, ou terminado hoje |
| LOG-SA2-CR04 (LOG-CB13) | **Somativa** | Lista de verificação | Relato do defeito da Aula 7, ou feito hoje |
| LOG-SA2-CR05 (LOG-CB14) | **Somativa** | Lista de verificação do repositório | `git log --oneline` |
| LOG-SA2-CR06 (LOG-CS02) | **Somativa**, gradual | Ficha de observação com rubrica de 4 níveis (MSEP p. 127) | Parte C, conversa e anotações das Aulas 5 a 7 |
| Percepção do aluno | Autoavaliação, sem nota (MSEP p. 129) | `Autoavaliacao_SA2.md` | A folha preenchida |
| AT01 a AT04 e AT06 | Formativa por observação | Contagem no roteiro do docente | Programas e tabelas |

**Recuperação:** contínua na AT03; paralela com o compressor de ar (`Avaliacao/Recuperacao_SA2_Compressor.md`), conforme a LOG-SA2, seção 18.

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (para validação)

1. **O CR01 pede os 12 casos certos.** Um único caso errado já é "não atende", porque o texto da SA2 diz "todos os casos da bateria".
2. **O aluno pode corrigir até o fim do tempo da prova.** Vale a versão do último commit.
3. **A prova é com consulta** ao próprio material, sem colegas e sem pedir o código a um assistente de inteligência artificial.
4. **A Parte C (explicação escrita) foi incluída** para o docente ter evidência do pensamento analítico mesmo se a conversa não couber no tempo.
5. **O 9º commit, `Versão entregue da SA2`,** marca a entrega, como no fim da SA1. O CR05 continua pedindo só 4.
6. **A AT07 (roteiro) vale pelos mesmos critérios**, com o uso anotado no registro, como na SA1.
7. **O conferidor `Conferir_SA2.ps1` é opcional.** A bateria pode ser digitada à mão.
8. **Os casos de dúvida** da lista de verificação (Critérios, seção 3).
9. **O compressor da recuperação** usa limites e faixa de sensor fictícios, criados para esta aula.

## H. Material exclusivo do docente

Pastas `Material_do_Docente/` e `Avaliacao/` (não distribuir):

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**: a preparação, o passo a passo de cada atividade, a rota da prova, a conversa, o conferidor e o registro.
- `Gabaritos/Gabarito_Aula_008.md` — respostas de todas as atividades, com as saídas reais.
- `Gabaritos/Codigo/` — as soluções da AT01, da AT06, da SA2 e da recuperação.
- `Gabaritos/drawio/` e `Gabaritos/img/` — os fluxogramas da AT01 e da recuperação. O fluxograma da P-07 é o do gabarito da Aula 7.
- `Avaliacao/` (na pasta da aula) — critérios, bateria, rubrica e registro; a recuperação; o conferidor.

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A008 do plano de ensino aprovado: LOG-CB02, CB07, CB08 e CB09 (PC p. 29); LOG-CB14 e CS02 (PC p. 30); 3.4 (PC p. 29) e 6.2 (PC p. 30). |
| Está fundamentada na MSEP? | Sim. Situação-problema (p. 116), estratégias (p. 121), gameficação (p. 123), avaliação (p. 125, 127-133), plano de aula (p. 143), mediação (p. 152), menção (p. 153-157), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim. Não há conhecimento novo: a aula consolida 3.4 e 6.2. |
| O tempo das atividades é realista? | Em princípio sim, para até 25 alunos. O PC prevê turmas de 16 a 40 (p. 64): acima de 25, a conversa não cabe com todos, e o Guia do Docente traz a alternativa. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com um exemplo resolvido, os defeitos comuns, a bateria e a entrega. |
| Existem exemplos práticos? | Sim: o controle do videogame e a parada nos boxes, executados. |
| Existem atividades contextualizadas? | Sim: videogame, jogo de corrida e a prensa P-07 da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados em 22/12/2026, com 0 erros e 0 avisos. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: LOG-SA2-CR01 a CR06, com a bateria e a rubrica. |
| Existem instrumentos de avaliação? | Sim: prova prática com bateria, lista de verificação, ficha de observação, autoavaliação e registro. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 22/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: revisão antes da prova; nada novo; roteiro de apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: devolve as folhas da Aula 7 e entrega o repositório começado na Aula 5. |
| Está registrada no cronograma? | Sim, LOG-A008 no cronograma mestre (ENC-0038, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| — | 22/12/2026 | Formato definido pelo docente: revisão com jogo, prova individual com bateria, conversa com cada aluno, evidências da Aula 7 válidas, autoavaliação e recuperação. |
| v0.1 | 22/12/2026 | Primeira versão completa, enviada para validação. |
| v0.1 | 22/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
