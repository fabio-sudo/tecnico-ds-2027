# Guia do docente — tutorial para aplicar a Aula 8 (LOG-A008) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_008.md`;
> - bateria, lista de verificação, rubrica e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_008.md`;
> - guias das ferramentas: os mesmos da Aula 7 (draw.io, seção 13; Visual Studio, seções 10, 13 e 14; Git, seção 18).
>
> Os números de slide são os de `../Apresentacao.pptx` (44 slides).
>
> **Sobre as telas.** As telas do Terminal e do Visual Studio são as da Aula 7, capturadas em 22/12/2026. A do draw.io é nova, da mesma data. As saídas do console e do conferidor aparecem como **texto**, copiado das execuções reais. Os códigos dos commits são diferentes em cada computador.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-6 | Devolutiva da Aula 7; como vai ser a prova | O que já vale e o que vai ser conferido | Slides; folhas da Aula 7 | Sabe o que falta na sua entrega |
| E2 | 35 | 7-24 | Revisão; **Atividade 1** — A parada nos boxes; **Atividade 2** — Detetive do código | A ordem, o `\|\|`, o limite e a recusa | **Visual Studio**; slides; placar no quadro | 7 casos certos na AT01; 5 de 7 rodadas na AT02 |
| E3 | 30 | 25-28 | **Atividade 3** — Correção do teste de mesa; **Atividade 4** — O que falta no meu trabalho? | Explicar o erro; conferir antes de entregar | Papel; **Terminal**; draw.io | A folha corrigida; a lista do que falta |
| — | 15 | — | Intervalo (deixe o slide 28 na tela) | — | — | — |
| E4 | 105 | 29-37 | **Atividade 5** — Prova prática da SA2 | Entregar: terminar, testar, explicar e versionar | Visual Studio; draw.io; Terminal; papel | O repositório com `Versão entregue da SA2` |
| E5 | 40 | 38-44 | Correção; autoavaliação; fechamento da SA2 | Comparar o que achou com o que apareceu | Slides; Visual Studio (docente) | Autoavaliação preenchida |

Soma: 15 + 35 + 30 + 105 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Corrigir as folhas da Aula 7: a tabela T1 a T10 e o relato do defeito (Gabarito da Aula 7, seção 5). Marque as linhas erradas, **sem escrever a resposta**: a dupla corrige na AT03.
- [ ] Lançar no registro da SA2 (Critérios, seção 5) o que a Aula 7 já mostrou: CR03 (fluxograma) e CR04 (relato e depurador).
- [ ] Contar o semáforo da Aula 7: qual frase teve mais vermelhos.
- [ ] Conferir no laboratório (PEN-05): Visual Studio, draw.io, `git --version` e a pasta `LOG` dos alunos.
- [ ] Se quiser usar o conferidor, testar num computador do laboratório (seção 5 deste guia).

### Um dia antes

- [ ] Montar as **duplas da AT03**: quem teve 8 linhas ou mais certas com quem teve menos.
- [ ] Montar a **ordem da conversa**: primeiro quem terminou tudo na Aula 7, porque já pode ser conferido no começo da prova.
- [ ] Imprimir, por aluno: as Partes B e C da AT05 em folha separada (são recolhidas); a tabela da AT03; a lista da AT04; a `Autoavaliacao_SA2.pdf`. Por equipe: a tabela da AT02.
- [ ] Imprimir para você: a bateria (Critérios, seção 2), a lista de verificação (seção 3), a rubrica (seção 4) e o registro (seção 5).
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. Inclua o `SA2_VersaoAntiga_P07`, da Aula 7, para quem não fez o relato. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas da AT02 e da AT03** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Codigo_Fonte/Exemplo_ControleDoVideogame` e `Codigo_Fonte/AT01_ParadaNosBoxes` para `LOG\Demonstracao`; abrir o exemplo no Visual Studio, com a fonte grande (**Ctrl** e a roda do mouse).
- [ ] Deixar `Gabaritos/Codigo/SA2_AlertaP07_entrega` numa pasta sua, **fechado**: ele só aparece na E5.
- [ ] Desenhar o placar no quadro: uma coluna por equipe, 7 rodadas e o bônus.
- [ ] Escrever no quadro os tempos da prova: Parte A 45, B 20, C 20, D 15.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT01 e a AT05 | 1h30 | 30 min |
| Corrigir as folhas da Aula 7 e lançar CR03 e CR04 | cerca de 3 min por aluno | o mesmo |
| Conferir a prova na aula | cerca de 4 min por aluno, dentro da E4 | o mesmo |
| Terminar o registro e escrever a devolutiva | cerca de 4 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Devolutiva da Aula 7 e como vai ser a prova (15 min · slides 1 a 6)

1. **Slides 1 a 3 (3 min).** Mostre os momentos da aula. Diga o objetivo: hoje a turma **entrega** a SA2. Não há comando novo.
2. **A devolutiva (6 min · slide 4).**
    - Comece pela frase do semáforo da Aula 7 com mais vermelhos e retome essa ideia em 2 min, com o programa do slide (o `Exemplo_BarraCompleta`, da Aula 7):
        - frase 1 (`if`, `else if`, `else`): "com energia 80, em que linha o programa para?" (na 15, o `else`);
        - frase 2 (a ordem): "e se a pergunta do 25 viesse primeiro, com energia 0?" (apareceria PERIGO, e não FIM DE JOGO);
        - frase 3 (teste de mesa): faça no quadro com energia 25 (linha 7 Não, linha 11 Sim: PERIGO);
        - frase 4 (depurador): "onde você marca o ponto de interrupção para ver a energia antes da decisão?" (na linha 7);
        - frase 5 (o repositório): fica para a AT04.
    - Devolva as folhas da Parte B e os relatos. Avise: "a correção vai ser feita em dupla, daqui a pouco".
3. **As etapas e a prova (6 min · slides 5 e 6).**
    - A SA2 tem 7 etapas; hoje é a última.
    - Leia a tabela do slide 6: onde cada critério é conferido. Diga com clareza: **o fluxograma e o relato da Aula 7 já valem**. Só refaz quem não terminou.
    - Peça que criem a pasta `LOG\Aula08` e copiem o `.zip` da aula.

### E2 — Revisão com jogos (35 min · slides 7 a 24)

#### Demonstração — O controle do videogame (5 min · slides 7 a 11)

1. **A regra (1 min · slides 7 e 8).** Leia as quatro ideias da revisão e a regra do controle. Pergunte: "é parecida com qual trabalho de vocês?". Resposta: a P-07.
2. **O código e o fluxograma (2 min · slides 9 e 10).** Aponte a recusa, a situação mais grave e a mais leve. No draw.io, a mesma ordem:

![O exemplo do controle do videogame aberto no draw.io](img/tutorial_01_exemplo_controle.png)

3. **Três execuções (2 min · slide 11).** A turma diz a resposta antes. Saídas reais:

| Bateria | Sinal | Saída | O que mostra |
|---|---|---|---|
| 20 | 90 | ALERTA: salve o jogo. | O limite entra |
| 60 | 10 | SEM JOGO: carregue ou chegue mais perto. | Basta um dos dois |
| 100 | 101 | Leitura inválida: confira o controle. | A recusa é a primeira |

#### Atividade 1 — A parada nos boxes (AT01 · 12 min · slides 12 a 14)

| | |
|---|---|
| **O que vai ser ensinado** | Pôr as perguntas na ordem certa e usar `\|\|`, `>=` e `<=` |
| **Ferramenta** | Visual Studio, com o projeto `AT01_ParadaNosBoxes` |
| **O que esperar do aluno** | Dois `else if` no lugar do comentário e 7 casos certos |

1. **Execute com 95 e 3 (2 min).** Aparece `SIGA NA PISTA` (saída real). Pergunte: "o que falta?".
2. **Qual vem primeiro? (2 min).** A turma vota: BOX AGORA ou PREPARE A PARADA. Peça a justificativa com um número.
3. **Escrever (4 min).** Cada um escreve os dois `else if`. Circule.
4. **Testar (4 min).** Primeiro a coluna "Pela regra", depois a execução. Pergunte o porquê do `>=` no desgaste e do `<=` no combustível.

**Erros que vão aparecer:** `<=` também no desgaste (quase tudo vira BOX AGORA); o `else if` escrito depois do `else` (não compila); a chave faltando.

#### Atividade 2 — Jogo: detetive do código (AT02 · 18 min · slides 15 a 24)

| | |
|---|---|
| **O que vai ser ensinado** | Reconhecer quatro defeitos lendo o código |
| **Ferramenta** | Slides, dedos e placar. Sem computador |
| **O que esperar do aluno** | A equipe acerta 5 de 7 rodadas e aponta a linha |

1. **Regras (2 min · slides 15 e 16).** Equipes de 4. Leia as cinco respostas. Deixe a regra certa escrita no quadro.
2. **Cada rodada (cerca de 1 min e meio · slides 17 a 23).** 30 segundos para ler; ao sinal, todos levantam os dedos **juntos**. Marque o placar e peça a uma equipe que aponte a linha.
3. **As respostas:** 1, 2, 3, 4, 5, 2, 3. As linhas e as explicações estão nas anotações e no Gabarito, seção 2.
4. **Bônus (5 min com o fechamento · slide 24).** Vale 2 pontos. Uma resposta: bateria 3 e sinal 5. Feche com a ideia: "o mesmo sintoma pode ter causas diferentes; por isso a gente lê o código".

> Na rodada 5, várias equipes vão procurar um defeito que não existe. Isso é de propósito: conferir também é saber dizer "está certo".

### E3 — Preparar a entrega (30 min · slides 25 a 28)

#### Atividade 3 — Correção comentada do teste de mesa (AT03 · 17 min · slides 25 e 26)

| | |
|---|---|
| **O que vai ser ensinado** | Explicar qual pergunta decide a leitura |
| **Ferramenta** | Papel e lápis. Computador desligado |
| **O que esperar do aluno** | A folha da Aula 7 corrigida e 4 das 5 leituras novas certas |

1. **A folha devolvida (6 min).** Quem acertou explica; o dono da folha corrige. Se a dupla não chegar a um acordo, faça a pergunta: "qual foi o primeiro Sim?".
2. **As leituras novas (8 min · slide 26).** Um de cada vez, em voz alta.
3. **Conferência (3 min).** Respostas: D1 ATENÇÃO, D2 CRÍTICO, D3 NORMAL, D4 inválida, D5 ATENÇÃO. Demore mais na D2: 84,9 está abaixo do limite, mas a vibração 11,0 sozinha já é CRÍTICO.

Esta é a **recuperação contínua** da SA2 (LOG-SA2, seção 18). Anote quem ainda erra: essa pessoa entra cedo na sua rota da prova.

#### Atividade 4 — O que falta no meu trabalho? (AT04 · 13 min · slides 27 e 28)

| | |
|---|---|
| **O que vai ser ensinado** | Conferir o próprio trabalho antes de entregar |
| **Ferramenta** | Terminal, draw.io e Visual Studio |
| **O que esperar do aluno** | A lista preenchida, **sem mudar nada** no repositório |

1. Faça junto os dois comandos: `git status` e `git log --oneline`. Quem terminou a Aula 7 vê 8 commits.
2. Cada aluno preenche a lista. Circule e **anote quem ainda não tem as três faixas**: esse aluno começa a prova com a AT07.
3. Repositório com problema (commits a menos, versão antiga gravada): não apague histórico. Decida com o aluno o próximo commit.

### Intervalo (15 min)

Deixe o slide 28 na tela.

### E4 — Prova prática da SA2 (105 min · slides 29 a 37)

#### Atividade 5 — Prova prática (AT05 · 5 + 100 min)

| | |
|---|---|
| **O que vai ser avaliado** | CR01 a CR06 da SA2 |
| **Ferramenta** | O repositório do aluno, no Visual Studio, no draw.io e no Terminal |
| **O que esperar do aluno** | Programa certo, testado, explicado e entregue com o commit final |

**Orientação (5 min · slides 29 a 35).** Leia as quatro partes, os tempos e as regras da consulta. Diga: "o que está pronto não se refaz" e "vale o que está no último commit". Tire as dúvidas agora. Deixe o **slide 36** na tela durante a prova.

**A sua rota (100 min).**

| Quando | O que fazer |
|---|---|
| 0 a 10 min | Indique a AT07 a quem não tem as três faixas. Confira se todos abriram a solução certa. |
| 10 a 45 min | Comece por **quem já tinha tudo pronto** na AT04: aplique a bateria e converse. |
| 45 a 85 min | Siga com os outros, na ordem em que chamarem. Avise a turma a cada troca de parte. |
| 85 a 100 min | Só entregas: `git status` e `git log --oneline`. Recontagem de quem corrigiu depois da sua conferência. |

**Os 4 minutos com cada aluno.**

1. **A bateria (1 min).** Digite os casos B1 a B12 ou use o conferidor (seção 5). Marque no registro só os casos que falharam.
2. **A lista (1 min).** Olhe as condições (`||`), o fluxograma e o `git log --oneline`.
3. **A conversa (2 min).** As três perguntas dos Critérios, seção 4:
    - "Com 90,0 e 12,5, quais perguntas dariam Sim? Qual o programa responde?"
    - "Se eu trocar o CRÍTICO e a ATENÇÃO de lugar, o que aparece?"
    - "Se existir a faixa PARADA IMEDIATA, a partir de 95 °C, em que lugar entra a pergunta?"

    Anote as palavras do aluno e o nível.

**Se um caso falhar:** diga só qual caso falhou e o que o programa mostrou. Não diga a causa. Perguntas que ajudam: "qual pergunta deu o primeiro Sim?"; "o que está escrito nela?". O aluno corrige, grava outro commit e chama de novo.

**Sintomas mais comuns** (tabela completa nos Critérios, seção 2):

| O que falhou | Provável causa |
|---|---|
| B6, B7 e B12 | A ATENÇÃO antes do CRÍTICO, ou `&&` no CRÍTICO. Separe com 90,0 e 12,5 |
| Só um entre B3, B4, B6 e B7 | Falta o igual naquele limite |
| B9 e B11 | A recusa está no fim |
| B8 a B11 | Não há recusa |
| Só B12 | A recusa usa `<=` e `>=` |

**Turma com mais de 25 alunos:** converse primeiro com quem tem poucas anotações das Aulas 5 a 7. Para os outros, a Parte C escrita é a evidência. Recolha a cópia da pasta `SA1_FechamentoTurno` e aplique a bateria depois da aula.

**A entrega (Parte D · slide 34).** A tela esperada no fim, com os códigos de cada computador:

```text
> git log --oneline
cea9577 Versão entregue da SA2
7d68cbe Fluxograma com as três faixas e a recusa
...
> git status
On branch master
nothing to commit, working tree clean
```

**Quem terminar antes** faz a AT06, a parada que diz o que fazer (slide 37), sem mexer no repositório.

### E5 — Correção e fechamento da SA2 (40 min · slides 38 a 44)

1. **Recolher (5 min · slide 38).** As folhas das Partes B e C, o relato de quem fez hoje e a cópia da pasta `SA1_FechamentoTurno` de quem não foi conferido. A cópia inclui a pasta oculta `.git`: copie a pasta inteira.
2. **Correção (12 min · slides 39 e 40).**
    - Abra `SA2_AlertaP07_entrega` e peça à turma casos da Parte B. A turma diz a faixa; você executa.
    - Troque ao vivo o CRÍTICO e a ATENÇÃO de lugar e execute 85,0 e 3,0: aparece ATENÇÃO. Desfaça (**Ctrl + Z**). Troque o `||` do CRÍTICO por `&&` e execute o mesmo caso: ATENÇÃO de novo. Pergunte: "que leitura separa os dois defeitos?". Resposta: 90,0 e 12,5 (saídas reais: ATENÇÃO na ordem trocada, CRÍTICO com o `&&`).
    - Feche sem salvar.
3. **Autoavaliação (12 min · slide 41).** Individual, no papel, 10 min. Não vale nota. Recolha.
4. **A SA2 em quatro aulas, devolutiva e recuperação (6 min · slides 42 e 43).** Diga que o resultado, por critério, volta na Aula 9. Quem não atender algum critério faz a recuperação do compressor de ar. A data depende da escola (PEN-04): não prometa um dia.
5. **Próxima aula (5 min · slide 44).** Começa a SA3, o Monitor de Turno, em que o programa **repete** (laço `while`). Peça que guardem a pasta `LOG`.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O botão verde roda o fechamento do turno, não a P-07 | O projeto de inicialização é outro | Escolher `SA2_AlertaP07` na lista da barra (Guia do Visual Studio, seção 13) |
| Uma leitura dá uma faixa sem sentido | Digitada com ponto: `84.9` é lido como 849 | Digitar com vírgula |
| `FormatException` | Letra ou campo vazio | Executar de novo. Letras não são tratadas na SA2 |
| `not a git repository` | O Terminal está na pasta errada | `cd` até `LOG\Aula04\SA1_FechamentoTurno` |
| `nothing to commit` depois de mudar o código | O arquivo não foi salvo | **Ctrl + S** e `git status` de novo |
| O aluno não tem o repositório | Trocou de computador ou perdeu a pasta | Usar a cópia da rede ou do pen drive. Sem cópia, ele refaz pela AT07 num repositório novo; anote no registro |
| O repositório tem menos de 4 commits | Gravou tudo de uma vez | Não refaça o histórico. Os commits de hoje (faixas, recusa, fluxograma, entrega) somam |

---

## 5. O conferidor opcional (`../Avaliacao/Conferir_SA2.ps1`)

O script digita os 12 casos por você e mostra o histórico do Git. Ele trabalha numa cópia temporária e **não muda o repositório do aluno**.

1. Copie `Conferir_SA2.ps1` para o seu pen drive. **Não deixe cópia** no computador do aluno: ele mostra as respostas.
2. No Terminal do aluno, troque a letra da unidade e a pasta, e execute:

    `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA2.ps1 -Pasta "C:\LOG\Aula04\SA1_FechamentoTurno"`

3. A saída real de um programa com a **recusa no fim**:

```text
Caso    Temp.   Vibr.   Certo     Apareceu
B1       25,0     2,0   NORMAL    NORMAL
B2       69,8     6,8   NORMAL    NORMAL
B3       70,0     2,0   ATENCAO   ATENCAO
B4       40,0     7,0   ATENCAO   ATENCAO
B5       84,9    10,9   ATENCAO   ATENCAO
B6       85,0     3,0   CRITICO   CRITICO
B7       45,0    11,0   CRITICO   CRITICO
B8       -0,5     4,0   INVALIDA  INVALIDA
B9      151,0     4,0   INVALIDA  CRITICO        <-- confira
B10      60,0    -1,0   INVALIDA  INVALIDA
B11      40,0    50,5   INVALIDA  CRITICO        <-- confira
B12       0,0    50,0   CRITICO   CRITICO
Casos certos: 10 de 12
```

- **Se a escola bloquear scripts**, não tente contornar o bloqueio: digite os 12 casos à mão. A bateria é a mesma.
- O script lê a **última linha** da tela. Se o programa do aluno mostrar outra coisa no fim, aparece `?`: confira à mão.
- O script não avalia o fluxograma, o relato nem a explicação.
- Ele supõe o Windows em português, com vírgula decimal, como nas aulas.

---

## 6. Registro depois da aula

- Termine o registro da SA2 (Critérios, seção 5): A ou N em CR01 a CR05 e o nível do CR06. A menção depende do Regimento (PEN-04).
- Compare a autoavaliação com o registro. Escreva a devolutiva de cada aluno: um ponto forte, um critério a melhorar e o que fazer. Ela é entregue na Aula 9.
- Separe quem vai para a recuperação e marque, na folha `Recuperacao_SA2_Compressor.md`, só as partes necessárias (Critérios, seção 6).
- Anote os tempos reais da prova e da conversa: eles servem para ajustar as próximas entregas.
