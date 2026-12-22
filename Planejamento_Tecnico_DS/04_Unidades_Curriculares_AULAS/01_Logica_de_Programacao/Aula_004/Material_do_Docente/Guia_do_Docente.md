# Guia do docente — tutorial para aplicar a Aula 4 (LOG-A004) · v0.1

> **Uso do docente.** Este guia é um tutorial: segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta a ser utilizada**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas do Visual Studio. Roteiro com tempos: `../Plano_de_Aula.md`. Respostas: `Gabaritos/Gabarito_Aula_004.md`. Critérios e procedimento da prova: `../Avaliacao/Criterios_e_Instrumentos_Aula_004.md`. Os números de slide são os de `../Apresentacao.pptx` (42 slides).
>
> **Sobre as telas.** As telas de código foram capturadas em 18/12/2026 no Visual Studio 2026 (versão 18) **Enterprise**, em português, com o tema escuro, com os projetos desta aula. A escola usa a edição **Community**, gratuita; os menus e as janelas usados nesta aula são os mesmos, mas confira no laboratório antes da aula (PEN-05). As telas do console **com números digitados** estão em texto: são as saídas reais dos programas, executados com o .NET 10 com as entradas indicadas (a captura não digitou no console).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 10 | 1-5 | Devolutiva da Aula 3; como vai ser a prova | O que revisar; os critérios da SA1 | Slides; lista C1 a C4 da Aula 3 | Pasta `LOG\Aula04` criada; projeto da Aula 3 abrindo |
| E2 | 30 | 6-13 | **Atividade 1** — Que tipo de variável? | Variável, tipos, constante, nomes, atribuição | **Visual Studio** (demonstração); caderno | Acertar 8 de 10 |
| E3 | 35 | 14-19 | **Atividade 2** — O aproveitamento no futsal | Operadores, divisão de inteiros, `.0`, `:F1` | **Visual Studio**, fazendo junto | 0,0 % na primeira versão; 25,0 % corrigido; explicação |
| — | 15 | 20 | Intervalo | — | — | — |
| E4 | 35 | 21-29 | **Atividade 3** — A pontuação na corrida; **Atividade 4** — Caça aos erros de cálculo | Ler do teclado; casos de teste; erros de cálculo | **Visual Studio**; calculadora | AT03 com os 2 casos conferindo; AT04 com os 2 erros corrigidos |
| E5 | 85 | 30-36 | **Atividade 5** — Prova prática da SA1 (AT07 apoio; AT06 extra) | Juntar tudo no programa do turno | **Visual Studio**; regras da fábrica; tabela de casos | `SA1_FechamentoTurno` com os três casos conferindo |
| E6 | 30 | 37-42 | Entrega, correção, autoavaliação e próxima aula | Corrigir comparando; autoavaliar | Solução executada no projetor; folha de autoavaliação | Projeto entregue; autoavaliação preenchida |

Soma: 10 + 30 + 35 + 35 + 85 + 30 = **225 min letivos**, mais 15 min de intervalo fora da carga horária.

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que se espera do aluno e como conduzir. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir no laboratório o **Visual Studio 2026 Community** com o **.NET 10** (PEN-05), como na Aula 3.
- [ ] Fazer você mesmo, num computador do laboratório, a AT03, a AT04 e a prova (AT05), seguindo este tutorial. Execute os três casos da prova e confira os valores com a tabela.
- [ ] Conferir com a coordenação a regra de conversão dos critérios em menção ou nota do Regimento (PEN-04) e a data da recuperação paralela. Este material não define nenhuma das duas.
- [ ] Revisar o registro rápido da Aula 3 (C1 a C4) e anotar quem não atendeu C2 ou C3: esses alunos recebem atendimento no início da E5 (recuperação contínua prevista na Aula 3).

### Um dia antes

- [ ] Copiar a pasta `Codigo_Fonte` (4 projetos e o `SA1_ponto_de_partida.txt`) para a pasta compartilhada ou o pen drive. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Criar na pasta compartilhada (ou no pen drive) uma pasta para a entrega da prova, por exemplo `Entrega_SA1`.
- [ ] Imprimir: o caderno de atividades (`Atividades/Atividades_Aula_004.pdf`), ou pelo menos a AT05 com a tabela de casos de teste; a folha `Atividades/Autoavaliacao_SA1.pdf` (uma por aluno); a lista de verificação da prova e o registro da SA1 (`Avaliacao/Criterios_e_Instrumentos_Aula_004.md`, seções 2 e 5).
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor, abrir o Visual Studio e deixar à mão `Codigo_Fonte/Exemplo_FichaPersonagem`, `Exemplo_MediaBasquete`, `Exemplo_TreinoCorrida` e `Gabaritos/Codigo/SA1_FechamentoTurno`.
- [ ] Ter a calculadora do computador aberta (para a AT02 e a AT04).

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as atividades e a prova no Visual Studio | 1h30 | 20 min |
| Conferir na aula os projetos da prova (cerca de 3 min por aluno) | dentro dos 80 min da E5 | o mesmo |
| Conferir os projetos recolhidos e preencher o registro (20 alunos) | 1h | 1h |
| Preparar o feedback individual para a Aula 5 | 1h | 1h |

---

## 3. Passo a passo da aula

### E1 — Devolutiva e como vai ser a prova (10 min · slides 1 a 5)

1. **Slides 1 a 3 (2 min).** Mostre o que acontece hoje: primeiro ensinar com exemplos, depois a prova.
2. **Devolutiva da Aula 3 (3 min · slide 4).** Diga à turma o que mais apareceu na lista C1 a C4. Se algum item do semáforo da Aula 3 teve mais de 5 vermelhos, retome-o em 2 min. Peça que criem a pasta `LOG\Aula04` e abram o projeto `LOG\Aula03\AT05_BoasVindasTurno` para ver se está lá.
3. **Como vai ser a prova (5 min · slide 5).** Leia os três cartões: 80 min, individual; pode consultar o material e os próprios projetos, não os colegas; você confere com cada aluno. Mostre a tabela dos critérios e diga que CR01 e CR02 já estão avaliados nos trabalhos das Aulas 2 e 3.

> Não anuncie nota mínima nem peso: a conversão dos critérios segue o Regimento (PEN-04).

### E2 — Variáveis e tipos (30 min · slides 6 a 13)

1. **O que é uma variável (slide 7).** Pergunte: "quando você pega uma moeda no jogo, o que muda na tela?". Depois: "e quais números o líder anota na ficha do turno?".
2. **Declarar (slide 8).** Escreva `int vidas = 3;` no quadro e aponte cada pedaço. Leitura em voz alta: "crie uma variável inteira chamada vidas e guarde 3 nela".
3. **Tipos (slide 9).** Para cada número da ficha do turno, peça o tipo: peças produzidas (`int`), minutos de parada (`int`), percentual de refugo (`double`). Destaque o ponto no código e a vírgula na tela.
4. **Constantes e nomes (slide 10).** Mostre `pecas produzidas` (erro: espaço) e `pecasProduzidas` (certo).

#### Demonstração: a ficha do personagem (8 min · slide 11)

1. No Visual Studio, abra `Codigo_Fonte/Exemplo_FichaPersonagem/Exemplo_FichaPersonagem.csproj` (Guia do Visual Studio, seção 10) e dê dois cliques em **Program.cs**.

   ![Código da ficha do personagem no Visual Studio](../img/exemplo_personagem_codigo.png)

2. Leia as linhas 3 a 8 com a turma: a constante e as quatro variáveis, cada uma com o seu tipo.
3. Antes de executar, aponte a linha 14 e pergunte: "quantas moedas o personagem vai ter depois dessa linha?". Reforce: o `=` não é "igual", é "guarde".
4. Execute (seta verde ou **F5**). O console mostra:

   ![Console com a ficha do personagem](../img/exemplo_personagem_execucao.png)

5. Mostre que `42.5` no código aparece `42,5` na tela.

#### Atividade 1 — Que tipo de variável? (AT01 · 8 min · slides 12 e 13)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Escolher `int`, `double`, `string` ou `const int`; o `=` guarda; nome não tem espaço. |
| **Ferramenta a ser utilizada** | Caderno e caneta. O slide 13 mostra os 10 itens. |
| **O que esperar do aluno** | Acertar pelo menos 8 dos 10 itens. |

**Como conduzir:** 5 minutos para responderem; correção oral de 3 minutos, pedindo o porquê de cada resposta. Os itens que mais confundem são o 4 (vidas sempre 3: `const int`) e o 7 (o `=` não é o igual da matemática). Anote quantos acertaram 8 ou mais.

### E3 — Contas no programa (35 min · slides 14 a 19)

1. **Operadores (slide 15).** Leia a tabela. Pergunte: "sem os parênteses, `480 - 45 / 60.0` dá quanto?" (479,25: a divisão vem primeiro).

#### Demonstração: a média no basquete (7 min · slide 16)

1. Abra `Codigo_Fonte/Exemplo_MediaBasquete`.

   ![Código da média de pontos no basquete](../img/exemplo_basquete_codigo.png)

2. Antes de executar, pergunte: "as duas médias vão mostrar o mesmo valor?". Deixe a turma apostar.
3. Execute. Saída real:

```text
Total de pontos: 61
Média com int / int: 20
Média com 3.0: 20,3
```

4. Feche com: "a mesma conta deu 20 e 20,3. Só mudou o `3.0`".
5. **Percentual e `:F1` (slide 17).** Mostre as duas linhas do percentual e a tabela de `{valor}` e `{valor:F1}`.

#### Atividade 2 — O aproveitamento no futsal (AT02 · 18 min · slides 18 e 19)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Declarar variáveis, calcular um percentual e ver a divisão de inteiros acontecer. |
| **Ferramenta a ser utilizada** | **Visual Studio**: novo projeto `AT02_Aproveitamento`, com o código do slide 19. |
| **O que esperar do aluno** | A primeira versão mostra `Aproveitamento: 0,0 %`; a corrigida, `25,0 %`; o aluno explica por que deu 0. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Todos criam o projeto `AT02_Aproveitamento` em `LOG\Aula04`, como na Aula 3 (Guia do Visual Studio, seções 2 a 5). Ande pela sala na tela **Local**: é onde mais se erra.
2. Digitem juntos o código do slide 19, **com o erro**: `gols / chutes * 100`.
3. Executem. Aparece `Aproveitamento: 0,0 %` (saída real). Pergunte: "a calculadora diz 25. Quem está errado?". Deixe dois alunos explicarem antes de você.
4. Corrijam para `gols * 100.0 / chutes` e executem: `25,0 %`.

   ![Solução da AT02 no editor](img/tutorial_01_at02_solucao_codigo.png)

5. Passo 6: 15 chutes e 4 gols. Peça a conta antes de executar: **26,7 %**.

### Intervalo (15 min · slide 20)

Não letivo. Peça que deixem o Visual Studio aberto.

### E4 — Ler do teclado e testar (35 min · slides 21 a 29)

1. **Ler um número (slide 22).** Leia o código e os quatro pedaços. Avise: "clique na janela do console antes de digitar; só o número inteiro; Enter".

#### Demonstração: o treino de corrida (5 min · slides 23 e 24)

1. Abra `Codigo_Fonte/Exemplo_TreinoCorrida`.

   ![Código do treino de corrida](../img/exemplo_corrida_codigo.png)

2. Execute. O console mostra `Voltas na pista: ` e espera. **Clique no console**, digite `10` e Enter; depois `20` e Enter. Saída real:

```text
Voltas na pista: 10
Minutos de treino: 20
Distância: 4000 metros (4,0 km)
Velocidade média: 12,0 km/h
```

3. Mostre as três partes do código: entrada (linhas 6 a 9), processamento (12 a 15) e saída (18 e 19). Aponte a linha 14: `minutos / 60.0`.
4. **Casos de teste (slide 24).** Execute de novo com 12 e 30: `4800 metros (4,8 km)` e `9,6 km/h`. Mostre a tabela esperado × obtido.
5. **Erros comuns (slide 25).** Para mostrar o CS0266 ao vivo, troque na linha 13 do exemplo `double quilometros` por `int quilometros`: aparece o sublinhado vermelho e o erro na Lista de Erros. Desfaça (**Ctrl + Z**). A tela abaixo é a do mesmo erro num programa curto:

   ![Erro de tipo CS0266 no editor](../img/erro_tipo_codigo.png)

   Para mostrar a `FormatException`, execute o exemplo e digite `abc`: o programa para com "The input string 'abc' was not in a correct format." (mensagem real do .NET 10, em inglês). Executando com depuração (**F5**), o Visual Studio para na linha da leitura e mostra a exceção; pare a execução (**Shift + F5**) e execute de novo. Com **Ctrl + F5** (sem depurar), a mensagem aparece no próprio console. *Esse comportamento do Visual Studio não foi capturado nesta versão: confira no laboratório.*

#### Atividade 3 — A pontuação na corrida do videogame (AT03 · 12 min · slides 26 e 27)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Ler três números, usar uma constante nas contas e conferir com dois casos de teste. |
| **Ferramenta a ser utilizada** | **Visual Studio**: novo projeto `AT03_PontuacaoCorrida`; o `Exemplo_TreinoCorrida` como modelo. |
| **O que esperar do aluno** | `PontosPorVolta` como `const`; os casos A (537; 80,0 %) e B (315; 66,7 %) conferindo. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Deixe o exemplo do treino aberto no projetor e o slide 27 com as regras e a tabela.
2. Os alunos criam o projeto sozinhos. Circule perguntando: "qual caso você já testou?".
3. Erros que você vai ver: `voltasSemBatida / voltas * 100` (mostra 0,0 %); constante sem `const`; parênteses errados.
4. Solução (`Gabaritos/Codigo/AT03_PontuacaoCorrida`):

   ![Solução da AT03 no editor](img/tutorial_02_at03_solucao_codigo.png)

5. Anote quantos terminaram com os dois casos conferindo. Se menos da metade terminou, indique a AT07 na prova para quem ainda não lê números sozinho.

#### Atividade 4 — Caça aos erros de cálculo (AT04 · 15 min · slides 28 e 29)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Encontrar erros que a Lista de Erros não mostra, com casos de teste; testar todos os casos depois de cada correção. |
| **Ferramenta a ser utilizada** | **Visual Studio**: projeto `Codigo_Fonte/AT04_CampanhaComErros`; calculadora; a tabela do caderno. |
| **O que esperar do aluno** | O esperado calculado antes de executar; os 2 erros achados e corrigidos; os 3 casos conferindo. |

**Como usar a ferramenta, passo a passo com a turma:**

1. Avise: "o programa compila e não tem nada na Lista de Erros, mas tem 2 erros de conta". Um da dupla calcula o esperado; o outro executa; depois trocam.
2. O projeto aberto, antes da correção:

   ![AT04 com os dois erros de cálculo](img/tutorial_03_at04_inicio_codigo.png)

3. Com o programa do colega, os três casos mostram `Aproveitamento: 0,0 %` e pontos errados (A: 11; B: 10; C: 9).
4. Os erros estão nas linhas 14 e 15 (Gabarito, seção 4). Não diga a linha: pergunte "qual linha calcula os pontos? Faça a conta dela com o caso A".
5. O momento-chave: quem corrige só a linha 14 vê o caso B certo (30 pontos, 100,0 %) e A e C ainda com 0,0 %. Pergunte: "se você tivesse testado só o B, teria terminado?".
6. Correção (5 min, dentro dos 15): cada dupla explica um erro. Solução:

   ![AT04 corrigido](img/tutorial_04_at04_corrigido_codigo.png)

### E5 — Prova prática da SA1 (85 min · slides 30 a 36)

#### Orientação (5 min · slides 30 a 36)

1. **Slide 31.** O plano vira C#: mostre o exemplo do treino. Diga: "o seu plano está no fim do seu programa da Aula 3".
2. **Slides 32 a 35.** Leia o que fazer, as regras da fábrica e a tabela dos três turnos. Avise do caso 3 (92,2 ou 92,3).
3. **Slide 36.** Deixe este slide no projetor durante a prova: os critérios e as duas opções (AT07 apoio, AT06 extra).
4. Entregue a AT07 (roteiro) a quem precisa de apoio. Atenda por 5 min, primeiro, quem não atendeu C2 ou C3 na Aula 3.

#### Atividade 5 — Prova prática: o fechamento do turno (AT05 · 80 min)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Nada novo: o aluno junta tudo da SA1 no programa da fábrica e testa com os três casos. É a avaliação somativa. |
| **Ferramenta a ser utilizada** | **Visual Studio**: novo projeto `SA1_FechamentoTurno`; o `AT05_BoasVindasTurno` da Aula 3 (ou `SA1_ponto_de_partida.txt`); as regras da fábrica e a tabela de casos. |
| **O que esperar do aluno** | CR03: contagens `int`, percentuais e horas `double`, meta por hora `const`. CR04: os 12 valores conferindo. CR05: projeto em `LOG\Aula04`, compilando e executando. |

**Como conduzir a prova:**

1. **Não dite código nem diga qual conta está errada.** Responda com perguntas (Gabarito, seção 5, "Mediação"). Dúvida de Visual Studio (abrir, criar, executar) pode ser respondida: não é o que a prova avalia, exceto criar o projeto (CR05).
2. **Conferência com o aluno** (cerca de 3 min), quando ele avisar que terminou, pelo procedimento dos critérios (seção 2): pasta → Lista de Erros vazia → declarações → três casos. Marque a lista na hora.
3. **O que você vai ver na tela**, se o programa estiver certo, no caso 1 (saída real do programa de referência):

```text
Peças produzidas: 900
Peças refugadas: 27
Minutos de parada: 45

RESULTADO DO TURNO
Peças boas: 873
Percentual de refugo: 3,0 %
Produção por hora efetiva: 120,4 peças/h
Atingimento da meta: 90,9 %
```

   Código de referência, para você conferir as declarações (CR03):

   ![Solução da SA1, linhas 1 a 27](img/tutorial_05_sa1_solucao_codigo_inicio.png)

4. **Sinais de erro mais comuns e o que perguntar** (todos conferidos com o .NET 10):
   - refugo ou meta `0,0 %` → "quanto dá 27 dividido por 900, só com inteiros?";
   - `124,7 peças/h` no caso 1 e casos 2 e 3 certos → "faça na calculadora a conta das horas efetivas do caso 1 e compare com a do programa";
   - `109,1 peças/h` no caso 1 → "o que a ficha diz sobre a parada?";
   - o programa para com `FormatException` → "o que você digitou?".
5. **AT07 (roteiro).** O aluno faz o mesmo programa, passo a passo; os critérios são os mesmos. Anote na lista que a prova foi feita com o roteiro.
6. **AT06 (extra).** Quem já foi conferido testa o turno com 480 min de parada, **sem alterar o projeto entregue**. Aparece `Produção por hora efetiva: ∞ peças/h` (saída real). Discuta: dividir por zero; o programa deveria conferir os números antes de calcular (SA2).
7. **Nos últimos 10 min**, avise o tempo. Nos 5 finais, quem não foi conferido prepara a entrega (E6).

### E6 — Entrega, correção e autoavaliação (30 min · slides 37 a 42)

1. **Entrega (5 min · slide 37).** Quem não foi conferido copia a pasta `SA1_FechamentoTurno` para `Entrega_SA1`, renomeada com o próprio nome (por exemplo, `SA1_Ana`). Recolha as tabelas preenchidas. **Só depois** abra a solução no projetor.
2. **Correção (10 min · slides 38 e 39).** Abra `Gabaritos/Codigo/SA1_FechamentoTurno` e execute os três casos. Peça a um aluno que explique a conta das horas efetivas (slide 38). No slide 39, pergunte "alguém viu um destes na tela?", sem expor ninguém. Feche com o caso 3: 92,25 aparece 92,2 no C# e 92,3 na calculadora; os dois estão certos.
3. **Autoavaliação (10 min · slide 40).** Entregue a folha `Autoavaliacao_SA1`. Cada um preenche sozinho. Recolha: ela entra no feedback individual da Aula 5.
4. **A SA1 em quatro aulas (2 min · slide 41).** Reconheça o caminho da turma.
5. **Próxima aula (3 min · slide 42).** Aula 5: Git local, versionando o trabalho, e a apresentação da SA2 (alerta de condição da prensa P-07). Na SA2, o programa vai decidir.

---

## 4. Problemas de laboratório e como resolver

| Problema | O que fazer |
|---|---|
| O aluno digita e nada aparece | O console está atrás do Visual Studio ou sem foco. Clique na janela do console (ou no ícone dele na barra de tarefas) e digite de novo. |
| `FormatException` ao digitar | Digitou ponto, vírgula, letra ou só Enter. Pare a execução (**Shift + F5**) ou feche o console, execute de novo e digite só o número inteiro. |
| A tela mostra `120.4` (ponto) | O Windows do computador está em inglês. O valor está certo: atende CR04. |
| O projeto foi criado fora de `LOG\Aula04` | Como na Aula 3 (Guia do Visual Studio, seção 12): feche o Visual Studio, mova a pasta do projeto para `LOG\Aula04` e abra de novo o `.csproj`. |
| O aluno perdeu o projeto da Aula 3 | Use `Codigo_Fonte/SA1_ponto_de_partida.txt`: copie o conteúdo para o `Program.cs` do projeto novo. |
| "Não é possível converter implicitamente tipo "double" em "int"" (CS0266) | A variável que recebe uma conta com casas decimais está como `int`. Pergunte: "que tipo de número essa conta dá?". |

---

## 5. Registro depois da aula

1. Conferir os projetos recolhidos em `Entrega_SA1`, com o mesmo procedimento da prova, e completar a lista de verificação de cada aluno.
2. Aplicar a lista do fluxograma (CR01 e CR02) aos arquivos da Aula 2 revisados, se ainda não estiver feita.
3. Marcar o nível do CR06 (rubrica de autogestão) com as observações das quatro aulas.
4. Preencher o registro da SA1 (`../Avaliacao/Criterios_e_Instrumentos_Aula_004.md`, seção 5). Converter em menção ou nota só pela regra do Regimento (PEN-04).
5. Comparar a autoavaliação de cada aluno com a lista de verificação e escrever o feedback individual para a Aula 5.
6. Para quem precisa de recuperação, entregar o `Recuperacao_SA1_Embalagem` com o roteiro de estudo, na data definida pela escola.
