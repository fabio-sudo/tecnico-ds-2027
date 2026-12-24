# LOG-A017 — Estudo de caso: a semana perdida

> **Status de produção:** **Aprovado** · **Versão:** v0.1 · **Elaborado em:** 24/12/2026 · **Validação:** aprovada pelo docente responsável em 24/12/2026 ("Aprovo a v0.1"). Alterações a partir daqui só com registro em `09_Historico_de_Alteracoes`.
>
> **Base:**
>
> - Plano de ensino de LOG v0.2, aprovado em 15/12/2026.
> - LOG-SA4, aprovada em 15/12/2026.
> - Aulas 1 a 16 aprovadas (de 17/12 a 24/12/2026).
>
> **Formato:** o mesmo molde das aulas anteriores, por orientação do docente em 23/12/2026 ("pode continuar sem precisar da minha aprovação, faça o melhor possivel pensando na didatica e organização para o professor trabalhor com os exemplos como esta montado"):
>
> - a turma **vive** o problema antes de estudar: três pessoas mudam o mesmo arquivo, o do jogo de sábado, e duas mudanças somem;
> - o caso é uma **investigação**: oito pistas para pôr em ordem, antes de ler o texto;
> - as duas versões do programa do caso **executam** e mostram o que a linha deixou de ver;
> - a pesquisa dos três serviços tem endereço, lugar na página e um cenário para decidir.
>
> Empresa, pessoas, mensagens e dados são **fictícios**, criados para fins didáticos.

Siglas usadas:

- **PC** = Plano de Curso Técnico em Desenvolvimento de Sistemas (SENAI-SP, 2023);
- **MSEP** = Metodologia SENAI de Educação Profissional (SENAI/DN, 2019). As páginas da MSEP são as impressas no livro.

---

## A. Identificação

| Campo | Valor |
|---|---|
| Código da aula | LOG-A017 |
| Número da aula | 17 de 20 da UC |
| Unidade curricular | Lógica de Programação e Algoritmos (LOG), 75 h (PC p. 22-23) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º semestre, variante de 3 semestres (PC p. 23) |
| Data prevista | 31/05/2027 (segunda-feira) no cronograma mestre (ENC-0081). **Data simulada**: o calendário oficial ainda não foi recebido (PEN-01). |
| Modalidade | Presencial |
| Carga horária | 225 min letivos (3,75 h). O intervalo de 15 min fica **fora** da carga horária. Isso é uma hipótese do cronograma: o horário real está pendente (PEN-03). |
| Carga horária acumulada | 63,75 h de 75 h (85 %) |
| Tema | Estudo de caso: a semana perdida |
| Situação de aprendizagem | LOG-SA4 — A semana perdida da equipe de manutenção. **Aula 1 de 4 da SA** (Aulas 17 a 20): etapas 1 (leitura e análise do caso em equipe) e 2 (pesquisa comparativa orientada dos três serviços) (LOG-SA4, seção 13). |
| Pré-requisitos | Aula 5: as etapas da evolução do controle de versão e o `git diff`. Aula 13: `ReadAllLines` e `Split`. Aula 15: `git push` e a diferença entre Git e GitHub. |
| Nível de complexidade | Média (plano de ensino aprovado) |
| Ambiente | Laboratório de Desenvolvimento de Sistemas, com um computador por aluno (PC p. 30) |
| Ferramentas | Explorador de Arquivos e Bloco de Notas; Visual Studio 2026 Community com o .NET 10; Terminal do Windows, com o Git para Windows; navegador; as cartas do caso e o Quadro de análise, um jogo e uma folha por trio; caderno impresso. **Precisa de internet** na E6, com acesso a `docs.github.com`, `atlassian.com` e `learn.microsoft.com` (confirmar com a TI, PEN-05). **Ninguém precisa entrar em conta nenhuma.** Há uma ficha de reserva para a aula sem internet. |

## B. Fundamentação pedagógica

### Objetivo da aula

Ao final da aula, o aluno deverá:

- **explicar** por que copiar um arquivo por cima do outro apaga o trabalho da equipe, e o que muda com um repositório na nuvem;
- **reconstruir** o que aconteceu num caso, com provas;
- **comparar** duas versões de um programa com o Git e **devolver** as correções perdidas;
- **separar** causa técnica de causa de comportamento, sem acusar ninguém;
- **avaliar** a solução que a empresa adotou, com argumentos;
- **comparar** GitHub, Bitbucket e Azure Repos em pelo menos três critérios, com a fonte, e **recomendar** um para um cenário.

### Capacidades oficiais desenvolvidas

| Código | Capacidade (texto do PC) | Fonte | Como aparece na aula |
|---|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | PC p. 30 | Por que uma equipe precisa de um repositório remoto (AT01, AT04) e em que serviço ele pode ficar (AT05). Hoje a turma não cria repositório: o do trio é criado na Aula 18 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | PC p. 29 | Pôr os fatos em ordem, achar a causa, corrigir o programa por partes e decidir com critérios (AT02, AT03, AT05) |

São as duas capacidades básicas da linha LOG-A017 do plano de ensino aprovado. São retomadas, sem conteúdo novo: LOG-CB12 (PC p. 30), a leitura do arquivo; LOG-CB13 (PC p. 30), executar e corrigir no Visual Studio.

### Conhecimentos relacionados (ementa)

| Item | Conhecimento | Fonte | Profundidade nesta aula |
|---|---|---|---|
| 6.1 | Evolução | PC p. 30 | Retomado da Aula 5 e aplicado: o que cada etapa mudaria no caso de uma equipe |
| 7 | Versionamento em nuvem | PC p. 30 | Desenvolvido: o repositório da equipe e o envio recusado |
| 7.1 | Serviços | PC p. 30 | **Desenvolvido:** comparação com critérios e fonte |
| 7.1.1 | Github | PC p. 30 | Desenvolvido na comparação (o uso foi visto na Aula 15) |
| 7.1.2 | BitBucket | PC p. 30 | **Desenvolvido na comparação**, sem criar conta |
| 7.1.3 | Azure Repository | PC p. 30 | **Desenvolvido na comparação**, sem criar conta. O nome atual do serviço é Azure Repos |

**Fora do recorte de hoje:** criar *branch*, abrir *pull request* e revisar (Aula 18: aqui eles são só apresentados, como parte da solução do caso); `git pull` e resolver conflito (Aulas 18 e 19); escrever o parecer (Aula 20); usar o Bitbucket ou o Azure Repos na prática.

### Capacidades socioemocionais

**LOG-CS03 — Demonstrar inteligência emocional** (PC p. 30), capacidade socioemocional da SA4.

- Critério gradual LOG-SA4-CR05: "Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis)."
- **Hoje: primeira observação, sem nível.** O aluno troca acusação por fato e pedido (AT04, Parte B) e comenta o trabalho de outro trio (AT05, Parte D). O nível é registrado no fim da SA4.

### Educação para o Trabalho (PC p. 28)

O Plano de Curso pede que estes conteúdos sejam desenvolvidos ao longo do curso, por estratégias diversas. Nesta aula:

| Tema | Onde aparece |
|---|---|
| Relações Socioprofissionais | A discussão da equipe no caso; a frase que diz o fato e faz um pedido; o que combinar quando várias pessoas cuidam do mesmo trabalho (AT04) |
| Leitura e Comunicação | Ler o caso e achar a prova; ler uma página técnica e escrever com as próprias palavras; comentar o quadro de outro trio |
| Raciocínio Lógico e Análise de Dados | Ordenar as pistas; prever e conferir o número de alertas; decidir com critérios |
| Cidadania e Ética | Citar a fonte; escrever "a página não informa" em vez de inventar |

### Adequações (PC p. 28)

A adequação certa depende de cada aluno e deve ser combinada com ele e com a equipe pedagógica (PEN-07). Estas são de pequeno porte e podem ser preparadas antes:

| Situação na aula | Possível barreira | Adequação de pequeno porte |
|---|---|---|
| AT02: oito cartas com texto | Ritmo de leitura, dislexia | As cartas são lidas em voz alta por todos os trios; ampliar para A3; começar com cinco cartas e entregar as outras depois |
| O caso tem duas páginas | Quem lê devagar | Entregar o PDF na véspera; leitura dividida, em voz alta |
| Páginas em inglês, no Bitbucket | Quem não lê inglês | Usar **Traduzir para português** no navegador; ficar com o GitHub ou o Azure Repos; o dicionário de `Links_da_Pesquisa` |
| AT05: procurar numa página longa | Atenção, baixa visão | AT07, com a palavra certa para o Ctrl + F; aumentar o zoom (Ctrl + sinal de mais) |
| AT04: escrever no Quadro | Coordenação motora, dificuldade com a escrita | Outra pessoa do trio escreve o que o aluno dita; o Quadro ampliado em A3 |
| A conversa sobre acusações | Aluno que passou por situação parecida | Falar só do caso, sem pedir relato pessoal; combinar antes com quem precisar |
| AT05, Parte D: andar pela sala | Mobilidade reduzida | Os quadros vão até as mesas, em rodízio, e ninguém se desloca |

As adequações de grande porte, como intérprete de Libras, leitor de tela e mobiliário, dependem da escola. A aula não tem atividade com risco físico.

### Relação com as atividades profissionais

- **Função F1** — "Desenvolver sistemas computacionais, atendendo normas e padrão de qualidade, usabilidade, robustez, integridade e segurança." (PC p. 13).
    - Uma correção que some sem ninguém saber é uma falha de **integridade**.
- **Subfunção 1.2 — Codificar programas** (PC p. 14), padrão de desempenho 1.2.3: "Adotando técnicas e métodos de programação (boas práticas, padrões de desenvolvimento, depuração, documentação de sistemas, versionamento, repositório, rastreabilidade)".
    - Hoje aparecem o **versionamento**, o **repositório** e a **rastreabilidade**, pelo que acontece quando eles faltam.
- **Objetivo da UC** (PC p. 29): "desenvolver algoritmos, por meio de lógica de programação e versionamento, para resolução de problemas".
- **Na indústria:** análise de falha, escolha de ferramenta com critério e uma versão só na máquina (Material Teórico, seção 14).

### Referências ao Plano de Curso e à MSEP

| Elemento da aula | Fundamento |
|---|---|
| Capacidades, conhecimentos e ambiente | PC p. 29-30 |
| Educação para o Trabalho e adequações | PC p. 28 |
| Padrão de desempenho 1.2.3 | PC p. 14 |
| Elementos do plano de aula | MSEP p. 143 |
| **Estudo de caso:** a solução é apresentada, e o aluno concorda, discorda ou propõe outra, com argumentos técnicos; os resultados são compartilhados com os colegas | MSEP p. 116-117 |
| Exposição dialogada, atividade prática, trabalho em grupo | MSEP p. 121 |
| Funções da avaliação (formativa) | MSEP p. 125 |
| Instrumentos: ficha de observação e autoavaliação | MSEP p. 127 e 129 |
| Critérios dicotômicos e graduais | MSEP p. 129-133 |
| Mediação na prática docente | MSEP p. 152 |
| Feedback e recuperação | MSEP p. 157-158 |

## C. Roteiro detalhado da aula

**Duração letiva: 225 min.** O tempo é contado em minutos letivos desde o início da aula (T+0). O intervalo de 15 min, não letivo, fica entre E4 e E5.

### Resumo das etapas

| Etapa | Tempo letivo | Min | Conteúdo | Estratégia de ensino |
|---|---|---|---|---|
| E1 | T+0 a T+20 | 20 | A devolutiva da SA3 (12); o caso começa: o painel não avisou (4); os trios e a pasta `LOG\Aula17` (4) | Feedback individual; exposição dialogada |
| E2 | T+20 a T+50 | 30 | AT01, o arquivo do time, partes A e B (16); demonstração: a nuvem avisa (8); os quatro jeitos de guardar, Parte C (6) | Atividade prática em grupo; exposição dialogada com demonstração |
| E3 | T+50 a T+80 | 30 | AT02: as pistas em ordem (13), a conferência (4), o texto do caso (8), três perguntas (5) | **Estudo de caso** (trabalho em grupo) |
| E4 | T+80 a T+110 | 30 | AT03: o programa que executa e está errado (2), as duas versões (7), o `git diff` (6), as correções uma a uma (12), a conversa (3) | Atividade prática guiada |
| — | **Intervalo** | **15** | **Não letivo; não entra na soma** | — |
| E5 | T+110 a T+145 | 35 | AT04: as causas (12), de acusação para fato (8), a solução da empresa (11), as opiniões da turma (4) | **Estudo de caso** (trabalho em grupo); discussão |
| E6 | T+145 a T+195 | 50 | Três serviços e a comparação de exemplo (7); AT05: a ficha (16), ensinar o trio (12), a recomendação para o cenário (15) | Pesquisa orientada; trabalho em grupo |
| E7 | T+195 a T+215 | 20 | AT05, Parte D: a visita aos quadros (16); preparação e fechamento (4) | Compartilhamento dos resultados do caso; trabalho em grupo |
| E8 | T+215 a T+225 | 10 | O que fica de hoje (3); semáforo e usuário do GitHub (4); próxima aula (3) | Exposição dialogada; autoavaliação |

**Conferência do tempo:** 20 + 30 + 30 + 30 + 35 + 50 + 20 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da soma. Distribuição:

- análise do caso: o problema, as pistas, o programa e as causas (E2 a E5): 125 min;
- pesquisa e recomendação (E6 e E7): 70 min;
- devolutiva e fechamento (E1 e E8): 30 min.

### E1 — O painel não avisou (T+0 a T+20, 20 min)

- **Docente:**
    - entrega a cada aluno, **em particular**, a folha da SA3 com o registro dos critérios, e combina a recuperação com quem precisa (12 min);
    - conta o começo do caso, sem a causa: a prensa P-07 parou, e o painel não tinha avisado (4 min);
    - forma os trios, que ficam juntos até a Aula 20, e pede a pasta `LOG\Aula17` (4 min).
- **Alunos:** leem a devolutiva, em silêncio, e fazem uma pergunta se quiserem; sentam com o trio; copiam os arquivos.
- **Recursos:** slides 1 a 6; folhas da SA3; `Codigo_Fonte` compactado.
- **Resultado esperado:** cada aluno sabe o que atingiu na SA3 e o que falta; os trios estão formados.

### E2 — Quem salva por último ganha (T+20 a T+50, 30 min)

- **Docente:**
    - conduz a **AT01**, partes A e B, com a regra da ordem: todos copiam **antes** de mudar (16 min, com a abertura);
    - **demonstra** a mesma situação com um repositório: o segundo `git push` é recusado (8 min);
    - retoma as etapas da evolução e conduz a Parte C (6 min).
- **Alunos:** mudam uma linha cada um, copiam por cima e descobrem que duas mudanças sumiram; ligam cada etapa ao que aconteceria.
- **Recursos:** slides 7 a 15; `Codigo_Fonte/AT01_ArquivoDoTime`; caderno (AT01); `Material_do_Docente/Demonstracao_A_Nuvem_Avisa`; Material Teórico, seções 2 a 4.
- **Resultado esperado:** a turma diz que ninguém errou a tarefa e, mesmo assim, duas mudanças se perderam sem aviso.

### E3 — As pistas (T+50 a T+80, 30 min)

- **Docente:** entrega as oito cartas e explica as regras (3 min); acompanha a ordenação (10 min); confere a linha do tempo com a turma (4 min); entrega o texto do caso (8 min); conduz as três perguntas (5 min).
- **Alunos:** leem as pistas em voz alta, põem em ordem, dão um palpite e conferem com o texto.
- **Recursos:** slides 16 a 21; `Atividades/Cartas_A_Semana_Perdida.pdf`; `Atividades/Caso_A_Semana_Perdida.pdf`; caderno (AT02).
- **Resultado esperado:** a maioria dos trios separa as duas quartas-feiras e aponta a carta que mostra o arquivo substituído.

### E4 — O que a linha deixou de ver (T+80 a T+110, 30 min)

- **Docente:** lembra os três tipos de problema de um programa (2 min); conduz a **AT03**: as duas versões (7 min), o `git diff --no-index` (6 min), as correções (12 min) e a conversa final (3 min). Quem termina antes faz a AT06.
- **Alunos:** contam os alertas de cada versão, acham as linhas diferentes e corrigem uma por vez, com palpite antes de executar.
- **Recursos:** slides 22 a 28; projetos `AT03_Painel_NaLinha` e `AT03_Painel_DeQuinta`; caderno (AT03 e AT06); Material Teórico, seções 5 e 6; Guia do Git, seção 29.
- **Resultado esperado:** o programa volta a mostrar todos os alertas, com o título novo; a turma percebe que nenhuma mensagem de erro apareceu.

### Intervalo (15 min, não letivo)

O slide 29 fica na tela.

### E5 — Por que aconteceu (T+110 a T+145, 35 min)

- **Docente:** mostra a diferença entre causa técnica e de comportamento (3 min); conduz a **AT04**: Parte A (9 min), Parte B (8 min) e Parte C (11 min); recolhe três opiniões com argumento (4 min).
- **Alunos:** acham as causas, com a pista que prova; reescrevem as mensagens; avaliam cada medida da empresa e propõem outra.
- **Recursos:** slides 30 a 37; `Atividades/Quadro_de_Analise_do_Caso.pdf`, partes 1 a 3; caderno (AT04); Material Teórico, seções 7 a 9.
- **Resultado esperado:** pelo menos três causas técnicas e duas de comportamento por trio, nenhuma com o nome de uma pessoa; uma posição sobre a solução, com um fato do caso.

### E6 — Que serviço usar (T+145 a T+195, 50 min)

- **Docente:** apresenta os três serviços e a comparação de exemplo, a das quadras (7 min); acompanha a **AT05**: Parte A (16 min), Parte B (12 min) e Parte C (15 min). Distribui as cartas do cenário **só na Parte C**. Indica a AT07 a quem travar na página.
- **Alunos:** pesquisam um serviço cada um; ensinam o trio; preenchem a comparação e as fontes; recomendam um serviço para o cenário.
- **Recursos:** slides 38 a 47; navegador; `Atividades/Links_da_Pesquisa.pdf`; cartas do cenário; Quadro, partes 4 a 6; caderno (AT05 e AT07); Material Teórico, seções 10 a 13; `Material_do_Docente/Ficha_de_Reserva_dos_Servicos.pdf`, só se faltar internet.
- **Resultado esperado:** a comparação com três critérios para os três serviços, com fonte e data, e uma recomendação com dois argumentos e uma perda.

### E7 — A visita aos quadros (T+195 a T+215, 20 min)

- **Docente:** organiza a visita e mostra um comentário que ajuda e um que não ajuda (2 min); marca o tempo das duas visitas e da volta (16 min); fecha com a pergunta sobre os cenários (2 min).
- **Alunos:** visitam dois quadros, escrevem um argumento forte e uma pergunta em cada um, voltam e respondem a uma pergunta.
- **Recursos:** slides 48 a 50; Quadro, parte 7; fita adesiva.
- **Resultado esperado:** os comentários falam do que está escrito; a turma conclui que cenários diferentes podem pedir serviços diferentes.

### E8 — Fechamento (T+215 a T+225, 10 min)

- **Docente:** retoma as três ideias do dia (3 min); aplica o semáforo e recolhe o usuário do GitHub de cada um (4 min); apresenta a Aula 18 (3 min). Recolhe os Quadros.
- **Alunos:** respondem, marcam o semáforo e entregam.
- **Recursos:** slides 51 a 53; caderno (semáforo).
- **Resultado esperado:** o docente tem os Quadros e os usuários do GitHub para preparar o repositório dos trios.

## D. Material teórico

`Material_Teorico.md` (e PDF para distribuição), 16 seções curtas:

1. até aqui, um repositório para cada pessoa;
2. um arquivo, várias pessoas;
3. o serviço na nuvem avisa;
4. quatro jeitos de guardar versões;
5. um programa sem erro também pode estar errado;
6. comparar dois arquivos com o Git;
7. causa técnica e causa de comportamento;
8. de acusação para fato;
9. as três medidas da empresa;
10. o mesmo Git, três serviços;
11. comparar com critérios (exemplo resolvido);
12. pesquisar numa página oficial;
13. recomendar;
14. indústria;
15. resumo e palavras novas;
16. verificação.

**Guia da ferramenta (seção nova, acrescentada sem mudar as anteriores):** `../Ferramentas/Guia_Git.md`, seção 29: comparar dois arquivos com `git diff --no-index`.

**Apresentação:** `Apresentacao.pptx`, 53 slides em sequência didática, com anotações do apresentador, para uso do docente.

- Cada atividade tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que esperar do aluno e como conduzir.
- Para os alunos, distribua `Apresentacao.pdf`, só com os slides.
- Os slides **não** trazem a ordem das pistas, o número de alertas, as linhas perdidas nem os dados dos três serviços: isso fica nas anotações e no gabarito.

## E. Demonstração prática

| Item | Nesta aula |
|---|---|
| Ferramentas necessárias | Terminal do Windows e Git para Windows, no computador do projetor. Não precisa de internet: uma pasta faz o papel da nuvem. |
| Como criar o projeto | O docente executa antes `Material_do_Docente/Demonstracao_A_Nuvem_Avisa/Preparar_Demonstracao.ps1`. Ele cria `C:\LOG\Demonstracao17`, com a "nuvem" e dois computadores (Guia do Docente, seção 2). |
| Passo a passo | Guia do Docente, seção 3, E2 ("Demonstração — A nuvem avisa"). |
| Código-fonte completo | O arquivo do time, `jogo_de_sabado.txt`, e o roteiro de comandos abaixo. |
| Explicação do código | As duas pessoas mudam linhas diferentes. A primeira envia. A segunda tenta enviar sem ter o que a primeira mandou, e o Git recusa. |
| Resultado esperado | O segundo `git push` mostra `rejected`, e as duas mudanças continuam existindo. |
| Exemplos de entrada e saída | Abaixo. |
| Possíveis erros e correção | A pasta já existe: apague `C:\LOG\Demonstracao17` e execute de novo. O segundo push foi aceito: a segunda pessoa não tinha mudado nada, ou faltou o commit (Gabarito, seção 1). |
| Tutorial do docente | `Material_do_Docente/Guia_do_Docente.md`: passo a passo de cada atividade. |

A demonstração, com as respostas reais. No `computador_1`, depois de mudar o horário para 10h:

```text
> git add .
> git commit -m "Horário: 10h"
[main b5660a5] Horário: 10h
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To C:\LOG\Demonstracao17\nuvem.git
   d07adbb..b5660a5  main -> main
```

No `computador_2`, depois de mudar o local para o ginásio municipal:

```text
> git add .
> git commit -m "Local: ginásio municipal"
[main 503e646] Local: ginásio municipal
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To C:\LOG\Demonstracao17\nuvem.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'C:\LOG\Demonstracao17\nuvem.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

**Validação técnica (24/12/2026):**

- 16 programas foram testados com o .NET SDK 10.0.100: as duas versões do painel, a corrigida, a da AT06 e 12 variações (cada correção sozinha, em pares, e os erros típicos). Todos deram o número de alertas previsto; as versões com erro de propósito pararam na linha prevista.
- O `git diff --no-index` da AT03 foi executado com o Git 2.51.2 e mostra exatamente as linhas mudadas.
- O preparo e o roteiro da demonstração foram executados do começo ao fim. Na segunda vez, o preparo se recusa a apagar a pasta que já existe, de propósito.
- Os endereços da pesquisa (`Links_da_Pesquisa`) abriram em 24/12/2026, sem conta e sem aceitar cookies, e os trechos indicados foram encontrados.
- A janela do Windows que pergunta se o arquivo deve ser substituído é uma captura real.

**Não testado:**

- criar conta ou repositório no Bitbucket e no Azure Repos. A aula não pede isso, e nenhuma tela desses serviços foi usada com conta;
- as páginas de pesquisa na rede da escola;
- o que cada serviço cobra ou permite além do que está escrito nas páginas citadas.

**Pendente (PEN-05):** conferir no laboratório, **antes da aula**, o acesso aos três sites de documentação. **Na véspera**, reabrir as páginas: preços e planos mudam, e o gabarito da comparação tem data.

## F. Atividades

`Atividades/Atividades_Aula_017.md` (e PDF), com os 11 campos pedidos em cada atividade:

| Atividade | Tipo (briefing, seção F) | Tempo |
|---|---|---|
| AT01 | Fixação: o arquivo do time (trio, Explorador de Arquivos e Bloco de Notas) | 20 min |
| AT02 | Em equipe: as pistas e o caso (trio, com as cartas) | 23 min |
| AT03 | Prática guiada: o que a linha deixou de ver (individual, Visual Studio e Terminal) | 28 min |
| AT04 | Em equipe: por que aconteceu, e a solução da empresa (trio, no Quadro; a Parte B é individual) | 28 min |
| AT05 | **Desafio profissional da SA4:** que serviço esta empresa deve usar? (pesquisa orientada, recomendação e visita aos quadros) | 43 + 16 min |
| AT06 | Complementar, para quem terminar a AT03 antes: o painel que diz o que está fazendo | 15 min |
| AT07 | Apoio, para alunos com dificuldade: a pesquisa passo a passo | 16 min, no lugar da Parte A da AT05 |

Anexos:

- a pasta `Codigo_Fonte/` (o arquivo do time e as duas versões do painel);
- `Atividades/Cartas_A_Semana_Perdida.pdf`, com 8 pistas (2 páginas) e 3 cartas do cenário (1 página);
- `Atividades/Caso_A_Semana_Perdida.md` (e PDF), o texto do caso;
- `Atividades/Quadro_de_Analise_do_Caso.pdf`, 2 páginas, a entrega do trio;
- `Atividades/Links_da_Pesquisa.md` (e PDF), com os endereços e o dicionário;
- as tabelas da AT01 a AT05 e a página do semáforo, no caderno.

## G. Avaliação

`Avaliacao/Criterios_e_Instrumentos_Aula_017.md`. A avaliação é **formativa**, como está na linha LOG-A017 do plano de ensino. A evidência é o **Quadro de análise do caso**. Nenhum critério da SA4 é registrado hoje.

| O que | Tipo | Instrumento | Evidência |
|---|---|---|---|
| Análise do caso (LOG-CB09 e CB14) | Formativa | Lista Q1 a Q6 do Quadro (MSEP p. 129-133), itens Q1 a Q3 | Quadro, partes 1 a 3 |
| Comparação dos três serviços (LOG-CB09), preparação do **LOG-SA4-CR03** | Formativa; o registro é no parecer, na Aula 20 | Lista Q1 a Q6, itens Q4 e Q5 | Quadro, partes 4 a 6 |
| Programa corrigido por partes (LOG-CB09) | Formativa | Observação da turma | A tabela da AT03; a tela |
| Inteligência emocional (LOG-CS03), **LOG-SA4-CR05** | Formativa, **primeira observação, sem nível** | Ficha de observação (MSEP p. 127); item Q6 | AT04, Parte B; os comentários da visita |
| Percepção do aluno | Autoavaliação, sem nota | Semáforo (MSEP p. 129) | Página do semáforo no caderno |

A conversão dos critérios em menção ou nota segue o Regimento da unidade (PEN-04). Este material não define nota mínima, peso nem data da recuperação.

### Decisões propostas na v0.1 (aprovadas em 24/12/2026)

1. **Trios fixos até a Aula 20.** O caso tem três técnicos, são três serviços para pesquisar, e na Aula 18 cada trio terá um repositório. Se sobrar gente, um grupo de quatro.
2. **O problema é vivido antes do caso.** A turma perde duas mudanças com as próprias mãos, num arquivo de texto, sem computador complicado no meio.
3. **As pistas vêm antes do texto.** O caso conta a solução, como pede a MSEP (p. 116-117), mas só depois de a turma investigar.
4. **O caso não diz que serviço a empresa escolheu.** Assim, a comparação dos três é uma decisão de verdade.
5. **O programa do caso executa.** São duas versões curtas do Painel de Alertas, com o mesmo arquivo de dados. O Monitor de Turno do aluno não é mexido hoje.
6. **`git diff --no-index`, e não a comparação do Visual Studio.** O comando é quase o mesmo que a turma já usa.
7. **Só páginas dos próprios serviços, sem conta e sem cadastro.** Ninguém cria conta no Bitbucket nem na Microsoft.
8. **Um serviço para cada pessoa, e cada um ensina o seu.** Quem não pesquisou, não consegue preencher o Quadro.
9. **Três cenários, sem resposta única.** O gabarito diz qual serviço os dados favorecem, e aceita outro com argumento e fonte.
10. **O gabarito dos serviços tem data (24/12/2026).** O docente reabre as páginas na véspera.
11. **As mensagens do caso são as do trabalho, e não as dos alunos.** Ninguém é convidado a contar uma briga pessoal.
12. **A devolutiva da SA3 é individual e em particular**, no começo da aula, como ficou combinado na Aula 16.
13. **O docente recolhe o usuário do GitHub de cada um**, para preparar a Aula 18. Nenhuma senha é pedida.
14. **LOG-CS03 sem nível hoje.** O Quadro não vira nota: ele é o rascunho do parecer da Aula 20.

## H. Material exclusivo do docente

Pasta `Material_do_Docente/` (não distribuir), mais a pasta `Avaliacao/`:

- `Guia_do_Docente.md` — **tutorial para aplicar a aula**:
    - a preparação, com a lista do que imprimir e o preparo da demonstração;
    - o passo a passo de cada atividade, com as perguntas para fazer à turma;
    - os erros que vão aparecer e como ajudar sem dar a resposta;
    - o plano para a aula sem internet, os problemas de laboratório e o registro.
- `Gabaritos/Gabarito_Aula_017.md` — respostas de todas as atividades, com as saídas reais, um Quadro preenchido e a comparação dos três serviços com a fonte.
- `Gabaritos/Codigo/` — o painel corrigido e o da AT06.
- `Ficha_de_Reserva_dos_Servicos.md` (e PDF) — os fatos das páginas, para a aula sem internet. **Entregar só nesse caso.**
- `Demonstracao_A_Nuvem_Avisa/` — o preparo da demonstração.
- `../Avaliacao/` — critérios e instrumentos da aula (lista Q1 a Q6, observação, registro).

## I. Referências

`Referencias.md`.

---

## Lista de verificação de qualidade (briefing, seção 15)

| Item | Situação |
|---|---|
| Está alinhada ao Plano de Curso? | Sim. As capacidades e os conhecimentos da linha LOG-A017 do plano de ensino aprovado: LOG-CB09 (PC p. 29) e CB14 (PC p. 30); socioemocional LOG-CS03 (PC p. 30); 6.1, 7, 7.1, 7.1.1, 7.1.2 e 7.1.3 (PC p. 30). Educação para o Trabalho e adequações (PC p. 28). |
| Está fundamentada na MSEP? | Sim. Estudo de caso (p. 116-117), estratégias (p. 121), avaliação (p. 125, 127, 129-133), plano de aula (p. 143), mediação (p. 152), feedback e recuperação (p. 157-158). |
| Possui capacidades claramente identificadas? | Sim, seção B. |
| Os conhecimentos estão corretos? | Sim, conferidos com a ementa (PC p. 30). |
| O tempo das atividades é realista? | Em princípio sim. Riscos: a devolutiva individual da E1 numa turma grande e a leitura das páginas na E6. O Guia do Docente diz o que encurtar em cada caso. Reavaliar depois da primeira aplicação. |
| A soma dos tempos corresponde à duração da aula? | Sim: 225 min letivos; intervalo de 15 min separado. |
| Existe material teórico completo? | Sim: `Material_Teorico.md`, com dois exemplos resolvidos (o time na quadra errada e onde treinar) e uma seção nova no Guia do Git. |
| Existem exemplos práticos? | Sim: o arquivo do time, a demonstração da nuvem, a lista do churrasco e a comparação das quadras. |
| Existem atividades contextualizadas? | Sim: o jogo de sábado e a semana perdida da Metalúrgica Horizonte (fictícia). |
| Os exemplos de código estão corretos? | Sim: compilados e executados com o .NET SDK 10.0.100 em 24/12/2026. A versão da linha tem erros de propósito. Conferência no laboratório pendente (PEN-05). |
| Existem gabaritos? | Sim, em `Material_do_Docente/Gabaritos/`, separados do material do aluno. |
| Existem critérios de avaliação? | Sim: a preparação do LOG-SA4-CR03, com a lista Q1 a Q6; a primeira observação do CR05. |
| Existem instrumentos de avaliação? | Sim: Quadro com lista de verificação, ficha de observação, semáforo e registro da aula. |
| As referências são verificáveis? | Sim. Páginas da internet conferidas em 24/12/2026. Livros do PC p. 31 com disponibilidade na biblioteca pendente (PEN-12). |
| Está adequada ao nível do aluno? | Sim: o problema vem com um arquivo de texto antes do código; a comparação vem com quadras antes dos serviços; apoio (AT07) e extra (AT06). |
| Possui conexão com as aulas anteriores? | Sim: a evolução e o `git diff` da Aula 5; a leitura do arquivo da Aula 13; o `git push` e o GitHub da Aula 15; a devolutiva da Aula 16. |
| Está registrada no cronograma? | Sim, LOG-A017 no cronograma mestre (ENC-0081, data simulada, PEN-01). |
| Está vinculada à base de dados do Power BI? | Sim: materiais, 7 atividades com capacidades e o registro de validação (v0.1 Aprovado) na base `Base_Planejamento_DS.xlsx`. |

## Histórico

| Versão | Data | Alteração |
|---|---|---|
| v0.1 | 24/12/2026 | Primeira versão completa, enviada para validação. Feita no molde das aulas anteriores, por orientação do docente. |
| v0.1 | 24/12/2026 | **Aprovada** pelo docente responsável, sem ajustes ("Aprovo a v0.1"), com as decisões da seção G. |
