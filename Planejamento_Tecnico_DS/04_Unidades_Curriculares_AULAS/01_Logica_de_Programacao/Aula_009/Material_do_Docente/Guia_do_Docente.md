# Guia do docente — tutorial para aplicar a Aula 9 (LOG-A009) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_009.md`;
> - lista M1 a M6, conferência do quadro e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_009.md`;
> - guias das ferramentas: draw.io, seção 14; Visual Studio, seção 15; Git, seção 19.
>
> Os números de slide são os de `../Apresentacao.pptx` (49 slides).
>
> **Sobre as telas.** As telas do draw.io, do Visual Studio e do Terminal são capturas reais de 22/12/2026. A dos botões do depurador é a da Aula 7. As saídas do console aparecem como **texto**, copiado das execuções reais.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | Devolutiva da SA2 | O que ficou bom e o que melhorar | Folha da devolutiva | A frase "Na SA3 eu vou..." |
| E2 | 40 | 6-16 | Demonstração das vidas; **Atividade 1** — A senha da fase | A ideia de repetir, a seta que volta e o `while` | Papel; **draw.io**; **Visual Studio** | A tabela com 4 perguntas e a seta que volta |
| E3 | 20 | 17-26 | **Atividade 2** — Jogo: quantas vezes? | Prever quantas voltas o laço dá | Slides; dedos; placar | 5 de 7 rodadas certas |
| E4 | 30 | 27-32 | **Atividade 3** — O narrador da partida | Escrever o `while`; encerrar e corrigir o programa que nunca para | **Visual Studio** | O narrador repetindo até o 0 |
| — | 15 | — | Intervalo (deixe o slide 32 na tela) | — | — | — |
| E5 | 30 | 33-38 | A SA3; **Atividade 4** — O quadro do Monitor de Turno | Dividir um projeto em tarefas | **Papel e post-it** | O quadro com 4 etapas e 4 tarefas |
| E6 | 70 | 39-45 | **Atividade 5** — O menu que volta até Sair | Usar o `while` num projeto real | **Visual Studio**; **Terminal** | O menu funcionando e 1 commit |
| E7 | 20 | 46-49 | Fechamento | Explicar o laço do colega | Projetor; quadro; Terminal | Semáforo entregue |

Soma: 15 + 40 + 20 + 30 + 30 + 70 + 20 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Terminar o registro da SA2 e preencher uma folha `../Avaliacao/Devolutiva_SA2.pdf` por aluno: o resultado por critério, um ponto forte, um critério a melhorar e o que fazer. Comentar a autoavaliação da SA2.
- [ ] Contar o semáforo da Aula 7, se ainda não contou, e separar quem vai para a recuperação da SA2.
- [ ] Conseguir o material do quadro: por grupo de 4, uma folha grande (cartolina ou duas A4 coladas), cerca de 12 post-its de duas cores e um canetão. Sem post-it, use papel cortado e fita.
- [ ] Combinar com a escola um lugar na parede para os quadros, até a Aula 16. Se não houver, eles ficam guardados com você.

### Um dia antes

- [ ] **Testar o programa que nunca para** num computador do laboratório: faça a AT03 até o passo 3 e encerre com **Parar Depuração**. Veja se a janela do console fecha sozinha. Essa parte não foi testada por nós dentro do Visual Studio (PEN-05).
- [ ] Desenhar uma vez a seta que volta no draw.io do laboratório (Guia do draw.io, seção 14).
- [ ] Montar os grupos de 4 da AT02 e da AT04. Podem ser os mesmos. Misture quem teve mais e menos facilidade na SA2.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT05 e o semáforo do caderno. Por grupo: a AT02 e a AT04.
- [ ] Compactar `Codigo_Fonte` e `Atividades/drawio` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Conferir as anotações dos slides: as **respostas da AT01 e da AT02** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: copiar `Demonstracao_Vidas` para `LOG\Demonstracao`, abrir no Visual Studio e aumentar a fonte (**Ctrl** e a roda do mouse).
- [ ] Abrir `Exemplo_Vidas.drawio` no draw.io.
- [ ] Deixar `Gabaritos/Codigo/SA3_MonitorDeTurno_aula9` numa pasta sua, **fechado**.
- [ ] Desenhar o placar no quadro: uma coluna por equipe, 7 rodadas e o bônus.
- [ ] Separar o material dos quadros por grupo.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT03 e a AT05 | 1h30 | 30 min |
| Preencher as devolutivas da SA2 | cerca de 4 min por aluno (já contado na Aula 8) | o mesmo |
| Separar o material dos quadros | 20 min | 10 min |
| Depois da aula: semáforo, quadros e registro | 30 min | 30 min |

---

## 3. Passo a passo da aula

### E1 — Devolutiva da SA2 (15 min · slides 1 a 5)

1. **Slides 1 a 3 (2 min).** Mostre os momentos da aula. Diga: "hoje os programas de vocês vão parar de terminar logo".
2. **A devolutiva (8 min · slide 4).**
    - Entregue a folha de cada um, dobrada, com a autoavaliação comentada. **Não leia resultados em voz alta.**
    - Dê 4 minutos para ler e escrever a frase "Na SA3 eu vou...".
    - Enquanto leem, passe na mesa de quem vai para a recuperação e explique o que falta. Não prometa data: ela depende da escola (PEN-04).
    - Diga para todos um acerto da turma e uma ideia para melhorar, sem citar nomes.
3. **A pasta da aula (5 min · slide 5).** `LOG\Aula09`, com os arquivos do `.zip`. Avise: o projeto novo **não** vai nessa pasta.

### E2 — A repetição: papel, fluxograma e `while` (40 min · slides 6 a 16)

#### A ideia (5 min · slide 6)

Pergunte: "O que acontece no jogo quando você perde uma vida e ainda tem outra?". A turma vai dizer "começa de novo" ou "continua". Escreva no quadro: **enquanto houver vidas, a partida continua**. Peça outros exemplos de "enquanto": no treino, na fila, no celular.

#### A seta que volta (4 min · slides 7 e 8)

1. Mostre o fluxograma das vidas no draw.io:

![O exemplo das vidas aberto no draw.io](img/tutorial_01_exemplo_vidas.png)

2. Siga o caminho com o dedo, em voz alta: "3 é maior que 0? Sim. Mostra, lê 2, **volta**. 2 é maior que 0?...".
3. Compare com o `if` (slide 8): o losango é o mesmo; só a seta muda.

#### Atividade 1 — A senha da fase (AT01 · 15 min, mais 3 depois · slides 9 a 11 e 16)

| | |
|---|---|
| **O que vai ser ensinado** | Seguir uma repetição no papel e desenhar a seta que volta |
| **Ferramenta** | Papel; depois, draw.io com o arquivo `AT01_SenhaDaFase.drawio` |
| **O que esperar do aluno** | 4 perguntas, 3 leituras, 1 "Fase liberada!"; a seta que sai de "Ler a senha" e chega na pergunta |

1. **No papel (5 min · slide 10).** Faça a primeira linha junto: "`senha` vale 0; 0 é diferente de 2027? Sim; então lê 1234". O resto é individual. Quem responder "3 perguntas" esqueceu a que dá Não.
2. **No draw.io (10 min · slide 11).** As caixas já estão no lugar. O aluno liga as caixas, escreve Sim e Não e desenha a seta que volta. Mostre no projetor, uma vez, os três gestos:
    - arrastar da cruz do lado direito da última caixa até a ponta de cima do losango:

    ![A seta sendo arrastada até a pergunta](../../Ferramentas/img/drawio_22_ligando_a_seta_que_volta.png)

    - no painel **Conector**, trocar **Reto** por **Ortogonal**:

    ![O menu com a opção Ortogonal](../../Ferramentas/img/drawio_23_menu_ortogonal.png)

    - puxar o ponto azul do trecho em pé para a direita das caixas:

    ![O ponto azul do trecho em pé](../../Ferramentas/img/drawio_24_arrastar_o_trecho.png)

3. **Não perca tempo com o desenho.** A seta reta, por cima das caixas, está certa: vale de onde ela sai e aonde chega.
4. **Parte C (3 min, depois da demonstração · slide 16).** Cada um executa o `AT01_SenhaDaFase` e compara com a tabela.

**Erros que vão aparecer:** a seta volta para `senha = 0` (pergunte: "o que acontece com a senha que ele digitou?"); a seta sai do losango em vez do último passo; faltam o Sim e o Não.

#### A forma do `while` (3 min · slide 12)

Leia em português: "**enquanto** (pergunta), faça o que está nas chaves". Aponte a chave de fechar: "aqui ele volta para a pergunta".

#### Demonstração — As vidas do jogo (10 min · slides 13 a 15)

1. **O programa que pergunta uma vez (2 min).** Execute o `Demonstracao_Vidas` e digite 2. Aparece FIM DE JOGO, com 2 vidas sobrando. Pergunte: "isso é justo?".
2. **Escreva o `while` ao vivo (3 min).** Ponha o cursor na linha depois de `int vidas = 3;` e escreva `while (vidas > 0)` e `{`. Ponha a chave `}` antes do FIM DE JOGO. Fica assim:

![O código das vidas com o while](../img/vs_exemplo_vidas_codigo.png)

3. **Execute com 2, 1 e 0 (3 min · slide 14).** Antes de cada Enter, pergunte: "vai perguntar de novo ou vai acabar?". Saída real:

```text
A partida continua!
Quantas vidas restaram? 2
A partida continua!
Quantas vidas restaram? 1
A partida continua!
Quantas vidas restaram? 0
FIM DE JOGO
```

4. **As três peças (2 min · slide 15).** O valor de antes, a pergunta e a mudança. Escreva no quadro e **deixe lá até o fim da aula**: elas resolvem quase todos os erros de hoje.

### E3 — Jogo: quantas vezes? (20 min · slides 17 a 26)

#### Atividade 2 — Jogo: quantas vezes? (AT02 · 20 min)

| | |
|---|---|
| **O que vai ser ensinado** | Prever quantas voltas um laço dá, inclusive zero e "nunca para" |
| **Ferramenta** | Slides, dedos e placar. Sem computador |
| **O que esperar do aluno** | A equipe acerta 5 de 7 e explica volta por volta |

1. **Regras (2 min · slides 17 e 18).** Dedos de 1 a 5; punho fechado para 0; dedo girando para "nunca para". Treine os três sinais uma vez.
2. **Cada rodada (2 min · slides 19 a 25).** 30 segundos de conversa; ao sinal, todos respondem **juntos**. Peça a uma equipe que explique volta por volta. Marque o placar.
3. **As respostas:** 3, 1, 0, 2, 4, nunca para, 2. As explicações estão nas anotações e no Gabarito, seção 2.
4. **Bônus (3 min · slide 26).** Vale 2 pontos. Precisa de cinco valores: quatro maiores que 0 e um 0 no fim. Exemplo: 3, 2, 2, 1, 0.
5. **Feche (1 min):** "na rodada 6, qual das três peças faltou?". Resposta: a mudança. É o que a turma vai provocar agora.

### E4 — O narrador da partida (30 min · slides 27 a 32)

#### Atividade 3 — O narrador da partida (AT03 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | Colocar um trecho pronto dentro de um `while`; encerrar e corrigir um programa que nunca para |
| **Ferramenta** | Visual Studio, com o projeto `AT03_NarradorDaPartida` |
| **O que esperar do aluno** | O narrador repete até o 0; o aluno encerra um laço infinito sem susto |

1. **Um lance só (5 min · slide 28).** Todos abrem o projeto e executam com 1. Aparece o gol e `Fim da partida.` Pergunte: "que jogo tem um lance só?".
2. **O `while` (10 min · slide 29).** Faça junto:
    - escreva `while (lance != 0)` e `{` antes da linha do `Console.Write`;
    - escreva `}` antes do `Console.WriteLine("Fim da partida.");`;
    - para arrumar o recuo, use **Ctrl + K** e depois **Ctrl + D**, que formata o arquivo.

    Testes: 1, 2, 1, 0; depois 0; depois 7, 1, 0. Com o 7, o programa só pergunta de novo.

3. **O programa que nunca para (10 min · slides 30 e 31).** Avise antes: "agora vamos quebrar de propósito. Ninguém vai estragar o computador". Todos põem `//` na linha da leitura e executam:

![O console cheio da mesma pergunta](../../Ferramentas/img/vs_18_programa_que_nunca_para.png)

Peça que encerrem com **Parar Depuração** (2) ou **Shift + F5**:

![Os botões do depurador: o 2 é Parar Depuração](../../Ferramentas/img/vs_14_barra_de_depuracao.png)

Plano B: fechar a janela do console no **X**, ou **Ctrl + C** nela. Depois, a frase do caderno: `lance` nunca muda, vale sempre -1, a pergunta dá sempre Sim. Todos tiram o `//` e executam de novo.

4. **As três peças (5 min · slide 32).** Cada um escreve as linhas do próprio programa. Aponte para o quadro.

**Erros que vão aparecer:** a chave `}` depois do `Fim da partida.` (a frase aparece a cada lance); a chave `{` esquecida; o `;` depois do `while (...)` (nada aparece e o programa não termina).

> **Não pule o passo 3.** Todo mundo vai criar um laço infinito sem querer na AT05. Quem já encerrou um, não trava.

### Intervalo (15 min)

Deixe o slide 32 na tela. Distribua o material dos quadros nas mesas.

### E5 — A SA3 e o planejamento em grupo (30 min · slides 33 a 38)

#### A SA3 (8 min · slides 33 a 35)

1. **O pedido (3 min · slide 33).** Leia o pedido do supervisor. Diga que é um **projeto**: 8 aulas, 4 entregas.
2. **As etapas (3 min · slide 34).** Aulas 10, 12, 14 e 16. Vetores, arquivos e GitHub ainda não foram ensinados: cada um chega na sua aula. Quem quiser saber agora anota a dúvida.
3. **O quadro (2 min · slide 35).** As três colunas e o combinado: **o quadro é do grupo; o programa é de cada um**.

#### Atividade 4 — O quadro do Monitor de Turno (AT04 · 22 min · slides 36 a 38)

| | |
|---|---|
| **O que vai ser ensinado** | Dividir um projeto em etapas e uma etapa em tarefas pequenas |
| **Ferramenta** | Folha grande, post-its de duas cores e canetão |
| **O que esperar do aluno** | Um quadro com 4 etapas e pelo menos 4 tarefas, com verbo e "Pronto quando..." |

1. **Ler e sublinhar (3 min · slide 37).** Um lê, os outros sublinham os verbos.
2. **As etapas (5 min).** Quatro cartões de uma cor. Não gaste tempo com as etapas 2 a 4: uma frase basta.
3. **As tarefas de hoje (8 min · slide 38).** É a parte mais importante. Circule e devolva cartão vago com pergunta: "Menu: fazer o quê?"; "como vocês vão saber que está pronto?". Exemplos no Gabarito, seção 4.
4. **O quadro (3 min).** Três colunas, tudo em A fazer, nomes no alto.
5. **O andamento (3 min).** Explique as iniciais: cada cartão só vai para Feito quando **todos** do grupo fizeram e testaram a tarefa no próprio programa. Faça a conferência Q1 a Q4 (Critérios, seção 4).

**O que costuma acontecer:** um aluno escreve tudo sozinho. Passe o canetão para outra pessoa a cada passo.

### E6 — O menu que volta até Sair (70 min · slides 39 a 45)

#### O menu de hoje (3 min · slide 39)

Mostre a tela esperada. Pergunte: "o que aparece uma vez? O que aparece de novo?". Não mostre o código.

#### Atividade 5 — O menu que volta até Sair (AT05 · 67 min)

| | |
|---|---|
| **O que vai ser ensinado** | Usar o `while` num projeto, sem repetir código, e guardar a primeira versão |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | O menu volta até o 0; o repositório `SA3_MonitorDeTurno` com 1 commit |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 10 min | A — o projeto (slide 41) | Confira o **Local** de cada um: a pasta `LOG`, e não `LOG\Aula09` nem a pasta da SA1. |
| 10 a 30 min | B — o menu uma vez (slide 41) | Não deixe começar pelo `while`. Primeiro o menu funciona uma vez, com 1, 2, 0 e 7. |
| 30 a 47 min | C — o `while` (slide 42) | A tabela do que se repete vem antes do código. Indique a AT07 a quem não terminou a Parte B. |
| 47 a 62 min | D — o commit (slide 43) | O Terminal fica na pasta **de fora**. O `.gitignore` vem antes do `git add`. |
| 62 a 67 min | Conferência (slide 44) | M1 a M6 com cada aluno; iniciais nos cartões. |

**Como ajudar sem dar a resposta:**

| Sintoma | Pergunta |
|---|---|
| "O menu aparece uma vez só" | "Onde está o `Console.WriteLine` das opções: dentro ou fora das chaves?" |
| "Não para" | "Aponte as três peças. Qual está faltando?" |
| "O 0 diz que é inválido" | "O que o seu `else` pega?" |
| "Nem aparece o menu" | "Com o valor de antes, a pergunta dá Sim ou Não?" |
| Copiou o menu três vezes | "E se ele escolher 1 dez vezes?" |

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**onde você já procurou?**". Indique a seção e volte em 3 minutos. Peça que anote no registro de decisões. Hoje você só anota o que vê; não há nível.

**As telas esperadas do Git** estão no Guia do Git, seção 19. A do fim:

![O primeiro commit da SA3](../../Ferramentas/img/git_23_sa3_primeiro_commit.png)

**Quem terminar antes** faz a AT06, a camisa do craque (slide 45), em `LOG\Aula09`, fora da pasta da SA3. Também pode ajudar um colega do grupo, com perguntas.

### E7 — Fechamento (20 min · slides 46 a 49)

1. **Um programa no projetor (5 min · slide 46).** Peça um voluntário. A turma aponta as três peças do laço no código do colega. Se ninguém quiser, abra o gabarito.
2. **O quadro (4 min · slide 47).** Cada grupo move os cartões. O que ficou em Fazendo é a primeira tarefa da Aula 10. Recolha os quadros ou prenda na parede.
3. **O repositório (3 min · slide 47).** Todos executam `git log --oneline` e `git status`. Anote quem não tem o commit.
4. **Semáforo (4 min · slide 48).** Individual, no papel. Recolha.
5. **Próxima aula (4 min · slide 49).** O laço `for`, contadores e totais, e a entrega da Etapa 1. Peça que guardem a pasta `LOG` inteira.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O programa que nunca para não fecha | O foco está em outra janela | Parar Depuração no Visual Studio; depois, o **X** do console. Em último caso, o Gerenciador de Tarefas, só para esse programa |
| Ao executar de novo, erro dizendo que o arquivo está bloqueado (`MSB3061` ou parecido) | O programa anterior ainda está rodando (teste real) | Encerrar o anterior e executar de novo |
| `Program.cs` abre com o texto `Hello, World!` | É o modelo do Visual Studio | Apagar e escrever o seu, como nas outras aulas |
| O projeto ficou em `LOG\Aula09` | O campo Local ficou com a última pasta usada | Fechar o Visual Studio, mover a pasta inteira para `LOG` e abrir o `.slnx` de novo. **Antes** do `git init` |
| `git status` mostra pastas de outras aulas | `git init` na pasta `LOG` | Veja com o aluno o que há na pasta `.git` da `LOG`. Se o repositório acabou de nascer e não tem commit, ele pode ser retirado por você; se tiver commit, pare e decida com o aluno |
| `Author identity unknown` | Faltou o `git config` neste repositório novo | Os dois `git config` da Parte D |
| O painel Conector do draw.io não aparece | A seta não está selecionada | Clicar na seta |
| Os acentos aparecem trocados no console | Fonte ou configuração do computador | Não atrapalha o laço. Anote para a TI (PEN-05) |

---

## 5. Registro depois da aula

- Conte os vermelhos de cada frase do semáforo: a Aula 10 começa pela frase com mais vermelhos.
- Preencha o registro (Critérios, seção 9): quantos "sim" em M1 a M6 e o que falta para a Etapa 1.
- Anote as observações da autonomia. Sem nível.
- Fotografe os quadros, sem o rosto dos alunos, para o caso de um se perder.
- Anote os tempos reais da AT01 (draw.io) e da AT05: são os que mais podem variar.

---

## 6. Referências

`../Referencias.md`.
