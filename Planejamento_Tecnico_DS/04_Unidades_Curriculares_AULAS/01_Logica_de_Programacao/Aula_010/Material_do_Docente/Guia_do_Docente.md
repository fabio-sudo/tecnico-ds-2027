# Guia do docente — tutorial para aplicar a Aula 10 (LOG-A010) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_010.md`;
> - lista P1 a P6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_010.md`;
> - guias das ferramentas: draw.io, seção 14; Visual Studio, seções 10 e 15; Git, seção 20.
>
> Os números de slide são os de `../Apresentacao.pptx` (51 slides).
>
> **Sobre as telas.** As telas do draw.io, do Visual Studio e do Terminal são capturas reais de 23/12/2026. As saídas do console aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-6 | Retomada; o quadro da SA3 | As três peças do laço; as tarefas da Etapa 1 | Quadro do grupo | De 3 a 5 cartões novos |
| E2 | 40 | 7-17 | Demonstração do aquecimento; **Atividade 1** — A contagem da largada | Escolher o laço; juntar as três peças no `for` | Papel; **draw.io**; **Visual Studio** | A tabela com 6 perguntas e o `for` que conta para trás |
| E3 | 20 | 18-26 | **Atividade 2** — O placar vivo | Contador e acumulador | **Cartões**; placar | 5 dos 8 pontos |
| E4 | 30 | 27-32 | **Atividade 3** — O campeonato | Contar, somar e calcular a média | **Visual Studio** | 2 vitórias, 10 gols, média 2,5 |
| — | 15 | 33 | Intervalo | — | — | — |
| E5 | 25 | 34-38 | **Atividade 4** — O recorde do videogame | Guardar o maior valor | Papel; **Visual Studio** | Recordes 2500 e 3000 |
| E6 | 80 | 39-47 | **Atividade 5** — A Etapa 1 do Monitor de Turno | Recusar valores e resumir as leituras | **Visual Studio**; **Terminal** | O resumo certo e 2 commits |
| E7 | 15 | 48-51 | Portfólio e fechamento | Mostrar o que já funciona | Folha do portfólio | Folha e semáforo entregues |

Soma: 15 + 40 + 20 + 30 + 25 + 80 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Contar o semáforo da Aula 9 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 9 quem não terminou o menu. Esses alunos recebem o `PontoDePartida_Menu` na E1.
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações"). A combinação é com o aluno e com a equipe pedagógica.

### Um dia antes

- [ ] Fazer a AT03 e a AT05 num computador do laboratório, do começo ao fim (PEN-05).
- [ ] Preparar os cartões da AT02: por equipe, 3 pedaços de papel, com os nomes `jogo`, `jogosComGol` e `total` bem grandes, e uns 12 post-its, ou lápis e borracha, para trocar os números.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno; a folha `../Avaliacao/Portfolio_SA3.pdf`, em frente e verso. Por equipe: a AT02.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Aquecimento` para `LOG\Demonstracao`, abrir no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Abrir `Exemplo_Aquecimento.drawio` no draw.io.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_aula10` e `PontoDePartida_Menu` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas.
- [ ] Desenhar o placar: uma coluna por equipe, rodadas 2 a 5.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03 e a AT05 | 1h30 | 30 min |
| Preparar os cartões | 15 min | 5 min |
| Depois da aula: semáforo, registro e devolutiva do portfólio | cerca de 3 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Retomada e quadro da SA3 (15 min · slides 1 a 6)

1. **Retomada (5 min · slides 1 a 4).** Mostre os momentos da aula. Escreva no quadro as três peças do laço: **valor de antes, pergunta, mudança**. Retome a frase do semáforo com mais vermelhos usando o programa das vidas da Aula 9. As três peças ficam no quadro o dia todo.
2. **O quadro (6 min · slide 5).** Cada grupo passa os cartões do menu para **Feito** e escreve de 3 a 5 cartões para hoje, com verbo e "Pronto quando...". Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Registrar as leituras | o programa pergunta quantas são e lê todas |
    | Recusar valor fora da faixa | o 200 é perguntado de novo |
    | Mostrar a média | com 60, 75 e 90, aparece 75,0 |
    | Mostrar a máxima e a mínima | com 60, 75 e 90, aparecem 90,0 e 60,0 |
    | Gravar o commit | o `git status` mostra `working tree clean` |

3. **A pasta (4 min · slide 6).** `LOG\Aula10`, com os arquivos do `.zip`. Quem não tem o menu funcionando copia o `Program.cs` do `PontoDePartida_Menu` para o próprio projeto e grava um commit. Assim ninguém começa a AT05 atrasado.

### E2 — Do `while` ao `for` (40 min · slides 7 a 17)

#### Sei antes quantas vezes? (4 min · slides 7 e 8)

Leia as seis situações do slide 8, uma a uma. A turma responde junta: "for" ou "while". A pergunta é sempre a mesma: **"antes de começar, eu já sei quantas vezes?"**. Respostas: 5 voltas de aquecimento, `for`; senha até acertar, `while`; notas de 3 juízes, `for`; jogar enquanto houver vidas, `while`; os 4 jogos do campeonato, `for`; menu até Sair, `while`.

#### O fluxograma que soma 1 (3 min · slide 9)

Siga o caminho com o dedo no draw.io: "1 é menor ou igual a 5? Sim. Mostra, **soma 1**, volta".

![O exemplo do aquecimento aberto no draw.io](img/tutorial_01_exemplo_aquecimento.png)

Pergunte: "quando aparece Aquecimento completo, quanto vale `volta`?". Resposta: 6.

#### Atividade 1 — A contagem da largada (AT01 · 13 min, mais 7 depois · slides 10 a 12 e 17)

| | |
|---|---|
| **O que vai ser ensinado** | Acompanhar uma contagem no papel, desenhar a seta que volta e trocar o `while` pelo `for` |
| **Ferramenta** | Papel; draw.io, com `AT01_ContagemDaLargada.drawio`; Visual Studio |
| **O que esperar do aluno** | 6 perguntas, 5 números e `segundo` valendo 0 no fim; o `for` com `>=` e `segundo--` |

1. **No papel (5 min · slide 11).** A primeira linha já vem pronta. O resto é individual.
2. **No draw.io (8 min · slide 12).** Ligar as caixas, escrever Sim e Não e desenhar a seta que volta, que sai da **última caixa**, a que tira 1. A seta reta vale.
3. **Parte C (7 min, depois da demonstração · slide 17).** O aluno copia as três peças do `while` para a tabela e só depois escreve o `for`.

**Erros que vão aparecer:** a seta que volta sai de "Mostrar o segundo" (pergunte: "e quem tira 1?"); `segundo++` no lugar de `segundo--`; a pergunta com `<=`, e nenhum número aparece.

#### A forma do `for` (3 min · slide 13)

Aponte as três peças no quadro e depois na linha do `for`: "é a mesma coisa, em outro lugar". Diga em voz alta: "para a volta começando em 1, enquanto for até 5, somando 1 a cada vez".

#### Demonstração — O aquecimento (10 min · slides 14 a 16)

1. **O programa com `while` (2 min).** Execute o `Demonstracao_Aquecimento`. Peça que a turma aponte as três peças.
2. **Escreva o `for` ao vivo (4 min · slide 14).** Nesta ordem, falando cada passo:
    - apague a linha `int volta = 1;` e escreva-a dentro do parêntese;
    - ponto e vírgula, e a pergunta;
    - ponto e vírgula, e `volta++`;
    - apague a linha `volta = volta + 1;`, que ficou sobrando.

![O aquecimento com o for, no editor do Visual Studio](../img/vs_aquecimento_com_for.png)

3. **Execute (1 min · slide 15).** A tela é igual. Pergunte: "o que mudou para quem usa o programa?". Nada: mudou só para quem lê o código.
4. **Dois erros de propósito (3 min · slide 16).** Troque `<=` por `>=` e execute: aparece só "Aquecimento completo!". Volte. Depois, mostre como contar para trás: o valor de antes, a pergunta **e** a mudança mudam juntos.

> **Se alguém esquecer de apagar `volta = volta + 1;`,** o programa soma duas vezes e mostra 1, 3 e 5. É um bom erro para mostrar a todos.

### E3 — Jogo: o placar vivo (20 min · slides 18 a 26)

#### Atividade 2 — O placar vivo (AT02 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | A diferença entre contar (somar 1) e acumular (somar o valor) |
| **Ferramenta** | 3 cartões por equipe, slides e placar. Sem computador |
| **O que esperar do aluno** | A equipe segue a linha do programa e faz pelo menos 5 dos 8 pontos |

1. **Contador e acumulador (2 min · slide 18).** "Em quantos jogos ele fez gol?" é contar. "Quantos gols ele fez?" é somar.
2. **As regras (1 min · slides 19 e 20).** Cada pessoa tem um papel: Locutor, Laço, Contador e Acumulador. Nas mesas, os três cartões.
3. **Rodada 1, treino (3 min · slide 21).** Faça junto, um jogo de cada vez, com a turma toda. Só passe para a rodada 2 quando todas as equipes tiverem 3 e 6.
4. **Rodadas 2 a 5 (3 min cada · slides 22 a 25).** Um minuto e meio para a equipe jogar; ao sinal, todos mostram os cartões **juntos**; uma equipe explica. Cada cartão certo vale 1 ponto. Troquem os papéis.
5. **As respostas** (`jogosComGol` e `total`): rodada 1, 3 e 6; rodada 2, 2 e 13; rodada 3, 4 e 1; rodada 4, 3 e 6; rodada 5, 3 e 2. Os cartões volta por volta estão no Gabarito, seção 2.
6. **Feche (2 min · slide 26).** "O que mudou o resultado em cada rodada?" O valor de antes, o lugar da linha, o sinal da pergunta, a conta.

**O que costuma acontecer:** a equipe faz a conta "que parece certa" e ignora a mudança do programa. Diga: "vocês são o computador. O computador só faz o que está escrito".

**Adequação.** Quem não puder levantar o cartão responde com ele na mesa ou falando. Dê o sinal com a voz e com a mão.

### E4 — O campeonato (30 min · slides 27 a 32)

#### Atividade 3 — O campeonato (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Colocar um trecho pronto dentro de um `for`; criar um contador e um acumulador; calcular a média |
| **Ferramenta** | Visual Studio, com o projeto `AT03_Campeonato` |
| **O que esperar do aluno** | 2 vitórias, 10 gols e média 2,5, iguais à conta feita de cabeça |

1. **Um jogo só (4 min · slide 28).** Antes de abrir o programa, todos fazem a conta de cabeça no caderno. Depois executam com 3 e 1.
2. **O `for` (8 min · slide 28).** Faça junto: a linha do `for` e a chave `{` antes das leituras; a chave `}` depois do `if`. A linha `--- Jogo {jogo} ---` ajuda a ver as voltas. Para arrumar o recuo, **Ctrl + K** e depois **Ctrl + D**.
3. **Contar e somar (8 min · slide 29).** Pergunte antes de cada linha: "antes, dentro ou depois do laço?". Os dois valores nascem antes; o contador fica no `if`; o acumulador, depois do `if`; as mensagens, depois do laço.

![O campeonato pronto, no editor do Visual Studio](Gabaritos/img/vs_campeonato_codigo.png)

4. **A média (5 min · slide 30).** Primeiro com `/ 4`: aparece 2,0. "Dez gols em quatro jogos dá 2?" Depois, com `/ 4.0`: 2,5. É a divisão de inteiros da Aula 4.
5. **O erro de propósito (5 min · slides 31 e 32).** `total = 0;` na primeira linha do laço. O total vira 5. Pergunte só sobre o total: "de onde veio o 5?". São os gols do último jogo. Mostre a regra do slide 32: **o que precisa ser lembrado nasce antes; o que é novo nasce dentro**. Todos apagam a linha.

**Erros que vão aparecer:** `int nossos` criado antes do laço e de novo dentro (não compila); o contador fora do `if` (4 vitórias, como na rodada 3 do jogo); as mensagens do fim dentro das chaves (aparecem 4 vezes).

### Intervalo (15 min · slide 33)

### E5 — O recorde do videogame (25 min · slides 34 a 38)

#### Atividade 4 — O recorde do videogame (AT04 · 25 min)

| | |
|---|---|
| **O que vai ser ensinado** | Guardar o maior valor, comparando um de cada vez |
| **Ferramenta** | Papel; Visual Studio, com o projeto `AT04_RecordeDoVideogame` |
| **O que esperar do aluno** | O recorde certo nos dois testes: 2500 e 3000 |

1. **No papel (6 min · slides 34 a 36).** Use o salto em distância: "a primeira marca foi 4,82. A segunda, 5,31. Troca? A terceira, 5,1. Troca?". Depois, cada um faz a tabela dos pontos.
2. **Executar (4 min · slide 37).** O ponto de partida lê os pontos e não mostra nada no fim.
3. **O código (8 min · slide 37).** Peça que transformem a coluna do meio da tabela no `if`. Quem travar lê a pergunta em voz alta: "os pontos são maiores que o recorde?".

![O recorde pronto, no editor do Visual Studio](Gabaritos/img/vs_recorde_codigo.png)

4. **Testes (4 min · slide 37).** O segundo teste, com 3000 na primeira partida, mostra que o recorde não é o último valor.
5. **A pior partida (3 min · slide 38).** Cada um escreve a resposta. **Não corrija e não dê a resposta:** ela é a chave da mínima, na AT05. Diga: "guarde, porque você vai precisar".

### E6 — A Etapa 1 do Monitor de Turno (80 min · slides 39 a 47)

#### O que o Monitor faz hoje (3 min · slide 39)

Mostre a tela esperada. Pergunte: "e se a média for boa, mas a máxima passar do limite? A prensa está bem?". A turma percebe que a média esconde o pico. É para isso que o resumo tem a máxima e a mínima.

#### Exemplo — As notas do skate (7 min · slides 40 a 42)

1. Execute o `Exemplo_NotasDoSkate` com 8,5, depois 12 e 9, depois 6,5. O juiz 2 é perguntado de novo.
2. Aponte os dois laços: o de fora conta os juízes; o de dentro insiste no mesmo juiz (slide 40).
3. Faça as três perguntas do slide 41: por que -1? Por que `||`? Por que `nota` nasce dentro do `for`?
4. Mostre a correspondência do slide 42: `juiz` vira `leitura`; `nota` vira `temperatura`; 10 vira 150. **Não escreva o código do Monitor.**

#### Atividade 5 — A Etapa 1 do Monitor de Turno (AT05 · 70 min)

| | |
|---|---|
| **O que vai ser ensinado** | Usar os dois laços num projeto real, com contador, acumulador e comparação |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Os cinco testes certos e o commit da Etapa 1 |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 8 min | A — o ponto de partida (slide 44) | Passe olhando o `git status` de cada um. Quem tem mudança sem commit grava agora. |
| 8 a 28 min | B — ler com recusa (slide 44) | É a parte mais difícil. Peça que abram o skate ao lado. Teste com **200 e -5 seguidos**. |
| 28 a 43 min | C — soma e média (slide 45) | Indique a AT07 a quem não terminou a Parte B. A soma vem depois da chave que fecha a recusa. |
| 43 a 57 min | D — máxima e mínima (slide 45) | A máxima é a AT04. Para a mínima: "o que você escreveu na última pergunta?". |
| 57 a 65 min | E — testes e commit (slide 46) | Os cinco testes na mesma execução. Só depois, o commit. |
| 65 a 70 min | Conferência (slide 47) | P1 a P6 com cada aluno. |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Ele não pergunta nenhuma temperatura" | "Com -1, a pergunta do `while` dá Sim ou Não? Existe número menor que 0 **e** maior que 150?" |
| "Só pergunta a primeira" | "Na leitura 2, quanto vale `temperatura` quando chega na pergunta?" |
| "Aceitou o -5" | "Quantas vezes o operador pode errar? O `if` pergunta de novo quantas vezes?" |
| "A média deu 165,5" | "Quais números entraram na soma?" |
| "A mínima deu 0" | "Alguma leitura é menor que 0?" |
| "A média aparece NaN" | "Quantas leituras havia? Quanto é 0 dividido por 0?" |
| "Digitei 71.5 e ele não aceita" | "Qual é o sinal da casa decimal em português?" |

A lista completa, com 21 situações de erro testadas, está no Gabarito, seção 8.

**Quem não vai terminar.** As partes A, B e C já formam uma entrega que funciona: grave o commit com o que está pronto. A parte D fica para o início da Aula 11.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**onde você já procurou?**". Hoje o exemplo do skate responde quase todas as dúvidas da Parte B. Anote quem voltou a ele sozinho. Não há nível.

**As telas esperadas do Git** estão no Guia do Git, seção 20. A do fim:

![O commit da Etapa 1](../../Ferramentas/img/git_25_sa3_etapa1_commit.png)

**Quem terminar antes** faz a AT06, a disputa de pênaltis (slide 47), em `LOG\Aula10`, fora da pasta da SA3.

### E7 — Portfólio e fechamento (15 min · slides 48 a 51)

1. **O portfólio (5 min · slide 48).** Entregue a folha. O aluno preenche a parte de cima da Etapa 1. A mensagem do commit pode ser copiada do `git log`. Recolha.
2. **O quadro (3 min · slide 49).** Cada grupo move os cartões. O que ficou em Fazendo é a primeira tarefa da Aula 11.
3. **Semáforo (4 min · slide 50).** Individual, no papel. Recolha.
4. **Próxima aula (3 min · slide 51).** Pergunte: "quais foram as leituras do turno, uma por uma?". O programa não sabe: ele só guardou a soma, a maior e a menor. Na Aula 11, o **vetor** guarda todas.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O programa que nunca para não fecha | O foco está em outra janela | Parar Depuração no Visual Studio; depois, o **X** do console (Guia do Visual Studio, seção 15) |
| Ao executar de novo, erro dizendo que o arquivo está bloqueado | O programa anterior ainda está rodando | Encerrar o anterior e executar de novo |
| O aluno abriu o `Program.cs` do ponto de partida, e não o do próprio projeto | Dois Visual Studio abertos | Conferir o nome no alto da janela: `SA3_MonitorDeTurno` |
| `71,5` não é aceito, e `71.5` é | O Windows do laboratório está em outro idioma | Usar ponto nesse computador e anotar para a TI (PEN-05) |
| O símbolo ° aparece trocado no console | Fonte ou configuração do computador | Não atrapalha. Anote para a TI (PEN-05) |
| O `git status` mostra arquivos da Aula 9 sem commit | O aluno não terminou a Parte D da AT05 da Aula 9 | Gravar esse commit antes de começar: `git add .` e `git commit -m "Menu do Monitor de Turno com while"` |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Menu` e criar o repositório (Guia do Git, seção 19) |

---

## 5. Registro depois da aula

- Conte os vermelhos de cada frase do semáforo: a Aula 11 começa pela frase com mais vermelhos.
- Preencha o registro (Critérios, seção 8): quais itens de P1 a P6 estão em "sim".
- Escreva a devolutiva da Etapa 1 na folha do portfólio de cada aluno: um ponto forte e um ajuste. Ela é entregue no início da Aula 11.
- Anote as observações da autonomia. Sem nível.
- Anote os tempos reais da AT02 e das partes B e D da AT05: são os que mais podem variar.

---

## 6. Referências

`../Referencias.md`.
