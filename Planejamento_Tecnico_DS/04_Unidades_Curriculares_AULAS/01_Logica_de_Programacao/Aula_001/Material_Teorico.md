# Aula 1 — Algoritmos: do dia a dia à fábrica

**Lógica de Programação e Algoritmos (LOG) · Técnico em Desenvolvimento de Sistemas · SENAI**
Situação de aprendizagem 1 — Fechamento do turno na linha de estampagem

> A Metalúrgica Horizonte, as pessoas e os números deste material são **fictícios**, criados para fins didáticos.

**Nesta aula você vai:**

- entender o que é um algoritmo;
- perceber que a ordem dos passos importa;
- escrever instruções precisas;
- montar o seu primeiro diagrama de passos no **draw.io**.

---

## 1. Você já usa algoritmos

Todo dia você segue passos para fazer alguma coisa:

| No dia a dia | Na fábrica |
|---|---|
| Uma **receita** de bolo: ingredientes, depois misturar, depois assar. | Uma **instrução de trabalho**: como inspecionar uma peça, passo a passo. |
| O **GPS**: "siga 300 m, vire à direita, siga 1 km". | Um **roteiro de manutenção**: o que conferir na máquina, em que ordem. |
| O **manual** de um móvel: montar a base antes de pôr a porta. | A **troca de ferramenta** de uma prensa: desligar e bloquear antes de mexer. |
| Cobrar um **pênalti**: ajeitar a bola, esperar o apito, correr e chutar. | A **inspeção da primeira peça**: medir antes de liberar o lote. |
| Começar uma partida no **videogame**: escolher o modo e o time antes de jogar. | **Ligar uma máquina**: conferir se a área está livre antes de apertar o botão. |

Tudo isso são algoritmos.

> **Algoritmo** é uma sequência de passos, em uma ordem definida, para resolver um problema ou realizar uma tarefa.

Um computador também segue algoritmos. A diferença é que, para o computador, o algoritmo precisa ser escrito numa linguagem de programação, como o **C#**, que você vai começar a usar na Aula 3. Antes de programar, o desenvolvedor pensa no algoritmo. É isso que você vai treinar hoje.

---

## 2. A ordem dos passos importa

Veja o algoritmo de escovar os dentes escrito fora de ordem:

1. Enxaguar a boca com água.
2. Escovar os dentes por 2 minutos.
3. Colocar pasta na escova.
4. Pegar a escova de dentes.

Do jeito que está, a pessoa enxágua a boca antes de escovar e tenta escovar sem ter pegado a escova. Os passos estão certos, mas a **ordem** está errada. A ordem certa é 4, 3, 2, 1.

Para descobrir a ordem, pergunte em cada passo: **"o que eu preciso ter feito antes deste passo?"** Para colocar pasta na escova, eu preciso ter pegado a escova.

No esporte e no videogame é igual. Se o jogador correr para a bola **antes** do apito do árbitro, a cobrança do pênalti não vale. No videogame, o botão de começar a partida só funciona **depois** de escolher o modo de jogo e o time.

Na fábrica, a ordem pode ser uma questão de **segurança**. Na troca de ferramenta de uma prensa, a máquina precisa estar desligada e bloqueada **antes** de alguém colocar a mão na ferramenta.

Quando os passos são executados um depois do outro, de cima para baixo, dizemos que o algoritmo usa a estrutura de **sequência**. Ela é a primeira estrutura que você aprende. As outras vêm nas próximas situações de aprendizagem.

---

## 3. Instruções precisas

Uma pessoa completa uma instrução incompleta com bom senso. O computador, não: ele faz **exatamente** o que está escrito. Por isso, cada passo precisa ser **preciso**, ou seja, só pode ser entendido de um jeito.

| Instrução ambígua | Por que confunde | Instrução precisa |
|---|---|---|
| "Pegue umas chapas." | Quantas? Quais? | "Pegue 10 chapas do código CH-2,0." |
| "Espere um pouco." | Quanto tempo? | "Espere 5 minutos." |
| "Arrume a bancada." | O que é "arrumar"? | "Guarde as ferramentas manuais na gaveta 2." |
| "Joga bem aí!" | O que é "jogar bem"? | "Passe a bola para o colega livre à sua direita." |
| "Pega o item." | Qual item? Onde? | "Abra o inventário e escolha a poção de vida." |

---

## 4. Como escrever um bom passo

Use estas regras em todos os algoritmos desta aula:

1. **Um passo, uma ação.** "Ler as peças e calcular o refugo" são dois passos.
2. **Comece com um verbo.** Pegar, colocar, ler, calcular, mostrar.
3. **Diga quantidades e unidades.** "5 minutos", "10 chapas", "500 ml".
4. **Tenha começo e fim.** Todo algoritmo começa em **Início** e termina em **Fim**.

### Erros comuns

| Erro | Exemplo | Como corrigir |
|---|---|---|
| Passo fora de ordem | Calcular antes de ler os números | Pergunte: "o que eu preciso ter antes?" |
| Passo vago | "Faça a conta." | Diga qual conta: "Calcular peças boas = produzidas − refugadas." |
| Dois passos em um | "Ler e calcular" | Separe em duas caixas. |
| Esquecer o resultado | O algoritmo calcula, mas não mostra | Termine com "Mostrar..." antes do Fim. |

---

## 5. Desenhando o algoritmo no draw.io

Escrever os passos em lista funciona, mas um **desenho** deixa a ordem mais clara. Nesta aula você vai desenhar o **diagrama de passos**:

- uma forma oval para **Início** e outra para **Fim**;
- uma **caixa** para cada passo;
- **setas** ligando as caixas, de cima para baixo, na ordem de execução.

A ferramenta é o **draw.io** (<https://app.diagrams.net>), gratuita e em português. O passo a passo da ferramenta, com as telas, está no **Guia do draw.io** (`../Ferramentas/Guia_drawio.pdf`).

### Exemplo resolvido 1: escovar os dentes

Este é o diagrama que o docente monta na aula. O arquivo pronto está em `Atividades/drawio/Exemplo_Escovar_os_Dentes.drawio`: abra no draw.io e veja como foi feito.

![Diagrama de passos de escovar os dentes, do Início ao Fim](img/exemplo_escovar_os_dentes.png)

### Exemplos resolvidos 2 e 3: esporte e videogame

Mais dois algoritmos do seu dia a dia, prontos no draw.io. Abra os arquivos `Atividades/drawio/Exemplo_Cobrar_Penalti.drawio` e `Atividades/drawio/Exemplo_Comecar_Partida_Videogame.drawio` para ver como foram montados.

| Cobrar um pênalti | Começar uma partida no videogame |
|---|---|
| ![Fluxograma de cobrar um pênalti](img/exemplo_cobrar_penalti_diagrama.png) | ![Fluxograma de começar uma partida no videogame](img/exemplo_comecar_partida_videogame_diagrama.png) |

Repare que, nos dois, a ordem importa: o pênalti só pode ser cobrado depois do apito, e a partida só começa depois de escolher o time.

Na Aula 2, você vai transformar diagramas como estes em **fluxogramas** completos, com os símbolos oficiais para entrada, processamento e saída.

---

## 6. Na fábrica: o algoritmo do líder do turno

A **Metalúrgica Horizonte** fabrica peças de metal numa linha de **estampagem**: prensas cortam e dobram chapas de aço. No fim de cada turno, o líder anota numa ficha:

- quantas peças a linha **produziu**;
- quantas peças foram **refugadas**, ou seja, saíram com defeito e foram descartadas;
- quantas peças **boas** sobraram.

O líder faz as contas à mão e, às vezes, erra. Na SA1, você vai ajudar a equipe de TI a criar um programa que faz essas contas sem erro. Hoje é o primeiro passo: escrever o algoritmo.

### Exemplo resolvido 4: total de peças de dois turnos

O supervisor quer saber quantas peças os turnos A e B produziram juntos. O algoritmo:

![Diagrama de passos do total de peças de dois turnos](img/exemplo_total_de_dois_turnos.png)

Arquivo pronto: `Atividades/drawio/Exemplo_Total_de_Dois_Turnos.drawio`.

Repare que o algoritmo:

- primeiro **lê** os números de que precisa;
- depois **calcula**;
- por último **mostra** o resultado.

Essa ordem (ler → calcular → mostrar) aparece em quase todo programa que você vai fazer neste curso.

### Testando o algoritmo

Para saber se um algoritmo está certo, **teste**: siga os passos com números de exemplo e confira o resultado.

| Passo | O que acontece | Valor |
|---|---|---|
| Ler as peças do turno A | O líder informa | 900 |
| Ler as peças do turno B | O líder informa | 1.000 |
| Calcular total = turno A + turno B | 900 + 1.000 | 1.900 |
| Mostrar o total de peças | Aparece na tela | 1.900 peças |

Se o resultado não for o esperado, algum passo está errado ou fora de ordem.

---

## 7. Onde isso aparece na indústria

- **Instruções de trabalho:** como montar, inspecionar ou embalar uma peça.
- **Troca de ferramenta (setup):** a ordem dos passos protege o operador e a máquina.
- **Manutenção:** o que conferir em cada máquina, e em que ordem.
- **Indicadores de produção:** contas como as do fechamento do turno, que a SA1 vai automatizar.

Esta aula não tem código. O primeiro programa em C# vem na Aula 3, e ele vai seguir o algoritmo que você começa hoje.

---

## 8. Resumo

- **Algoritmo** é uma sequência de passos, em ordem, para resolver um problema.
- A **ordem** importa: pergunte "o que eu preciso ter antes deste passo?".
- Cada passo deve ser **preciso**: uma ação, com verbo e com quantidades.
- No **draw.io**, o algoritmo vira um diagrama: Início, caixas, setas e Fim.
- **Testar** é seguir os passos com números de exemplo e conferir o resultado.

---

## 9. Palavras novas

| Palavra | Significado |
|---|---|
| Algoritmo | Sequência de passos, em ordem, para resolver um problema. |
| Sequência | Passos executados um depois do outro, de cima para baixo. |
| Instrução precisa | Instrução que só pode ser entendida de um jeito. |
| Diagrama de passos | Desenho do algoritmo com caixas e setas. |
| draw.io | Ferramenta gratuita para desenhar diagramas. |
| Refugo | Peça com defeito, descartada. |
| Testar | Seguir os passos com números de exemplo e conferir o resultado. |

---

## 10. Verifique o que aprendeu

Responda no caderno. A correção é feita com o docente.

1. Com suas palavras, o que é um algoritmo?
2. Dê um exemplo de algoritmo da sua casa e um de uma fábrica.
3. Reescreva de forma precisa: "Coloque um pouco de água no balde."
4. Por que, num algoritmo, o passo "Calcular" vem depois dos passos "Ler"?
5. Escreva em passos, na ordem, como começar uma partida do seu jogo favorito ou como se preparar para um treino. Se quiser, monte no draw.io.

---

## Para saber mais

- PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. Referência básica da UC (Plano de Curso, p. 31). Consulte na biblioteca da escola.
- BELL, Tim; WITTEN, Ian H.; FELLOWS, Mike. *Computação desplugada: ensinando ciência da computação sem o uso do computador*. Tradução coordenada por Luciano Porto Barreto, 2011. Disponível em: <https://classic.csunplugged.org/documents/books/portuguese/CSUnpluggedTeachers-portuguese-brazil-feb-2011.pdf>. Acesso em: 15 dez. 2026. Veja a parte "Colocando os computadores para trabalhar — Algoritmos" (p. 43).
- KHAN ACADEMY. *Algoritmos* (Unidade 1 de Teoria da Ciência da Computação). Disponível em: <https://pt.khanacademy.org/computing/computer-science/algorithms>. Acesso em: 15 dez. 2026.
- Guia do draw.io desta unidade: `../Ferramentas/Guia_drawio.pdf`.
