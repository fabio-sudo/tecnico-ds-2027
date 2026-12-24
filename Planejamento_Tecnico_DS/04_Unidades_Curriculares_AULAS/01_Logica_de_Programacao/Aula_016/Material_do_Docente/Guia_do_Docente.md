# Guia do docente — tutorial para aplicar a Aula 16 (LOG-A016) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado** (ou avaliado), **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_016.md`;
> - critérios, rubricas, casos de dúvida e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_016.md`;
> - guias das ferramentas: Visual Studio, seções 21 e 23; Git, seções 23 a 28;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (45 slides).
>
> **Sobre as telas.** As saídas dos programas e as respostas do Git são cópias de execuções reais de 24/12/2026. A foto do Visual Studio também é real, com os números marcados por nós. **Não foram testados com uma turma** os tempos das bancas e da prova: são estimativas. Confira no laboratório o que está na seção 2 (PEN-05).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado ou avaliado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-6 | A devolutiva e o dia da entrega | O que falta para um programa estar entregue | Folha do portfólio | Saber qual é o seu último ajuste |
| E2 | 30 | 7-16 | **Atividade 1** — Que nível é este código? **Atividade 2** — O último ajuste | A rubrica de código limpo, nos outros e no próprio código | **Cartas**; **Visual Studio**; Terminal | Mostrar a linha que prova o nível |
| E3 | 55 | 17-28 | **Atividade 3** — O meu roteiro. **Atividade 4** — A apresentação | Da tabela para uma frase; cinco blocos em cinco minutos | **Visual Studio**; ficha da banca | Apresentar com o turno que recebeu |
| — | 15 | 29 | Intervalo | — | — | — |
| E4 | 85 | 30-37 | **Atividade 5** — Prova prática da SA3 | CR01 a CR06 | **Visual Studio**; **Terminal**; GitHub | A tabela certa e a versão entregue |
| E5 | 40 | 38-45 | Correção, autoavaliação, recuperação | O caminho das oito aulas | Projetor; folha de autoavaliação | Dizer que testes passou |

Soma: 15 + 30 + 55 + 85 + 40 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "mostre a linha que prova".

**O caminho da aula.** O que é avaliado na E4 já foi treinado antes, no mesmo dia:

| Etapa | O que o aluno treina | Onde volta na prova |
|---|---|---|
| AT01 e AT02 | Ler código com a rubrica | Parte C, questão 3 |
| AT03 | Trocar o arquivo e ler a tabela | Parte A |
| AT04 | Explicar um método em voz alta | Parte C e a conversa |
| AT02, Parte B | Commit e push do ajuste | Parte D |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Escrever a devolutiva da Etapa 4 nas folhas do portfólio: um ponto forte e **um** ajuste para fazer antes da apresentação. Olhe os repositórios pelo site.
- [ ] Contar o semáforo da Aula 15 e separar a frase com mais vermelhos.
- [ ] **Juntar as sete anotações de autonomia** de cada aluno (Critérios das Aulas 9 a 15) numa folha só. O nível sai hoje.
- [ ] Listar quem ainda não enviou o projeto ao GitHub e quem não terminou a Etapa 2 ou a 3. Esses alunos usam a AT07.
- [ ] Combinar com cada aluno que precisa de adequação (Plano de Aula, seção B). Pergunte **em particular** quem prefere apresentar só para você.

### Um dia antes

- [ ] Fazer a AT05 do começo ao fim num computador do laboratório (PEN-05), com o seu Monitor ou com o `SA3_MonitorDeTurno_entrega`.
- [ ] **Testar o conferidor** no laboratório (seção 5). Se a escola bloquear scripts, a bateria é feita à mão.
- [ ] Ensaiar a apresentação de 5 minutos, com o cronômetro (E3).
- [ ] Imprimir as cartas: `../Atividades/Cartas_da_Rubrica_AT01.pdf`, 2 páginas A4 deitadas, duas cartas por página. **Um jogo por equipe de quatro.** Cortar na linha tracejada.
- [ ] Imprimir, por aluno, em frente e verso: o caderno (AT01 a AT05 e a ficha da banca, páginas 1 a 10) e a autoavaliação. A prova fica em folhas próprias, da página 7 à 10: são as que você recolhe. Para quem precisar: a AT07.
- [ ] Imprimir o registro e as duas rubricas (Critérios, seções 3 a 7) para você.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Copiar para o seu pendrive: `Conferir_SA3.ps1` e a pasta `Arquivos_da_Prova`.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_da_rubrica.png" alt="As quatro cartas da rubrica: o mesmo programa, escrito de quatro jeitos" width="430">

### No dia, antes de os alunos chegarem (10 min)

- [ ] Copiar `Exemplo_Apresentacao_Passos` para `LOG\Demonstracao` e executar uma vez. Aumentar a letra do editor e do console.
- [ ] Deixar um cronômetro na tela do projetor (o do Windows, no aplicativo **Relógio**, serve).
- [ ] Conferir se `github.com` abre.
- [ ] Arrumar as mesas para as bancas: quatro computadores vizinhos.
- [ ] Deixar `Gabaritos` numa pasta sua, **fechada**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, ensaiar a apresentação e fazer a AT05 | 2 h | 40 min |
| Devolutivas da Etapa 4 e notas de autonomia | cerca de 5 min por aluno | o mesmo |
| Imprimir e cortar | 20 min | 5 min |
| Depois da aula: registro, autoavaliação e devolutiva | cerca de 8 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O dia da entrega (15 min · slides 1 a 6)

1. **As devolutivas (7 min · slides 1 e 2).** Devolva as folhas do portfólio. Dois minutos de leitura em silêncio. Peça: "marque com um círculo o ajuste que você vai fazer hoje". Depois, retome a frase do semáforo com mais vermelhos. Se for a do `commit` e do `push`, pergunte: "se eu apagar este computador agora, o que sobra do seu projeto?".
2. **O Monitor em oito aulas (3 min · slides 3 e 4).** Aponte cada aula e pergunte: "o que o programa não fazia antes dela?". Feche com as três perguntas: funciona com dados novos? Outra pessoa usa? Eu sei explicar?
3. **O dia (5 min · slides 5 e 6).** Mostre as atividades e os tempos. Diga logo: "a prova não pede código novo". Enquanto a turma copia a pasta `LOG\Aula16`, quem não enviou o projeto na Aula 15 faz o `git push` agora.

### E2 — Que nível é este código? (30 min · slides 7 a 16)

#### Atividade 1 — Que nível é este código? (AT01 · 15 min · slides 7 a 12)

| | |
|---|---|
| **O que vai ser ensinado** | A rubrica de código limpo: três regras, quatro níveis |
| **Ferramenta** | As quatro cartas |
| **O que esperar do aluno** | Dizer o nível **e** mostrar a linha que prova |

1. **A rubrica (4 min · slides 8 e 9).** Diga: "quatro pessoas fizeram o mesmo programa, e a tela é igual. Por que uma vale mais que a outra?". Leia os níveis do 1 para o 4. Pergunte: "qual é a diferença entre o 3 e o 4?". É a **explicação**.
2. **O jogo (8 min · slides 10 e 11).** Equipes de quatro, uma carta para cada pessoa. Três minutos em silêncio, dois mostrando, três decidindo. Marque os tempos em voz alta. Diga: "cada nível aparece uma vez só".
    - Equipe de três: a carta C fica no meio da mesa, para todos.
3. **A conferência (3 min · slide 12).** Comece pela C e pela B, que são fáceis. Depois, A e D. **Sempre pergunte: "em que linha está isso?"**.

**Respostas:** A = 2, B = 4, C = 1, D = 3 (Gabarito, seção 1).

| Se a equipe disser... | Pergunte |
|---|---|
| "A carta A é nível 3, os nomes são bons" | "E se entrar mais um jogador? O que você copia?" |
| "A carta D é nível 2, tem número mágico" | "É a regra inteira que falta ou são deslizes? Quanto tempo leva para arrumar?" |
| "Todas funcionam, tanto faz" | "A meta mudou para 18. Quantas linhas você muda na C?" |

**Menos da metade das equipes acertou?** Volte ao slide 9 e refaça a comparação entre A e D antes da AT02.

#### Atividade 2 — O último ajuste (AT02 · 15 min · slides 13 a 16)

| | |
|---|---|
| **O que vai ser ensinado** | Ler o próprio código; ajustar sem mudar a tela |
| **Ferramenta** | Visual Studio e Terminal |
| **O que esperar do aluno** | Um ajuste pequeno, com commit e push |

1. **Os truques (2 min · slides 14 e 15).** Ler em voz alta, procurar os números, perguntar "e se o valor mudar?". Mostre no projetor o **Ctrl + F** com `15` na carta C:

<img src="../img/numero_solto_no_editor.png" alt="O código da carta C no Visual Studio, com o número 15 marcado em três lugares" width="380">

2. **Parte A (4 min).** Cada um preenche o quadro com o próprio código. Circule e pergunte: "esse nível, qual linha prova?".
3. **Parte B (9 min · slide 16).** **Um** ajuste só. Quem quiser arrumar o programa inteiro hoje corre o risco de quebrar tudo antes da prova. Diga: "mudou uma coisa? Execute".

> **Risco desta atividade:** o aluno quebra o programa a 30 minutos da apresentação. O caminho de volta: **Ctrl + Z** até a tela voltar. Se já salvou e fechou, `git restore .` volta ao último commit e **perde o que não foi gravado**: faça junto com o aluno.

**Resposta esperada do Git:**

```text
> git commit -m "Ajuste do README: o que são as linhas ignoradas"
[main 3246c34] Ajuste do README: o que são as linhas ignoradas
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   8d97eba..3246c34  main -> main
```

### E3 — Cinco minutos para mostrar (55 min · slides 17 a 28)

#### O docente apresenta (7 min · slides 17 a 21)

**Apresente de verdade**, com o cronômetro na tela. A turma vai imitar o que você fizer: fique no tempo, leia o roteiro se precisar e mostre só um método.

<img src="../img/roteiro_5_minutos.png" alt="Os cinco blocos da apresentação, um minuto para cada" width="430">

| Minuto | O que você mostra | O que você fala |
|---|---|---|
| 1 | Nada: olhe para a turma | "O professor de Educação Física quer saber quem do grupo está perto de 8.000 passos por dia. Os números vêm do relógio, num arquivo, e ninguém queria somar à mão." |
| 2 | Execute com **Ctrl + F5** | "O programa leu o arquivo e montou a tabela. Repare na primeira linha: a leitura 3 do Leo veio com 'sem bateria'. Ele avisou e seguiu." |
| 3 | A linha da Bia e a do Leo | "A Bia bateu a meta em 3 dos 4 dias. O Leo está longe: 3.967 por dia, e falta um dia dele. Antes de comparar, vale conferir o relógio." |
| 4 | O método `CalcularMedia` | "Este método recebe a tabela e a pessoa. Ele soma só os dias com registro e devolve a média. Por isso o dia sem bateria não puxou a média do Leo para baixo." |
| 5 | O `README.md` | "Aqui está como executar e o que aparece. As pessoas são fictícias." |

A tela que aparece:

```text
Linha 10 ignorada: Leo;3;sem bateria
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000      0   3900    3967     0
Linhas ignoradas: 1. O 0 quer dizer sem registro.
Relatório gravado em relatorio_passos.txt.
```

**Depois (2 min · slide 20):** "que frase minha você consegue repetir?". Costuma ser a do minuto 3. É o **achado**: o quê, onde ou quando, e o que olhar.

#### Atividade 3 — O meu roteiro (AT03 · 13 min · slides 22 a 24)

| | |
|---|---|
| **O que vai ser ensinado** | Transformar uma tabela numa frase útil |
| **Ferramenta** | O Monitor do aluno, com um turno novo |
| **O que esperar do aluno** | Um achado com o quê, onde ou quando, e o que olhar |

1. **Forme as bancas agora** (sem levantar): quatro pessoas vizinhas, numeradas de 1 a 4. O número é a pasta do turno.
2. **Parte A (4 min · slide 23).** Copiar o arquivo **por cima** do que está no projeto. O erro mais comum é copiar para a pasta errada: a tela mostra o turno antigo. Pergunte: "o maior número da sua tabela é igual ao do vizinho?". Tem que ser diferente.
3. **Parte B (4 min · slide 24).** As cinco perguntas. **Não diga o achado.** Pergunte: "se você só pudesse dizer uma frase para a supervisão, qual seria?".
4. **Parte C (5 min).** Uma linha por bloco. Quem escreve texto longo não termina: "só o começo da frase".

| Turno | O achado | Se o aluno não vê, pergunte |
|---|---|---|
| 1 | A P-07 em alerta nas quatro horas: é a **máquina** | "Quantos alertas tem cada linha?" |
| 2 | O **pico** da P-03 na hora 3, escondido pela média | "Qual é o maior número da tabela?" |
| 3 | As três na hora 3: é a **hora** | "Olhe a última linha da tabela" |
| 4 | A P-09 **subindo**, e a P-07 **sem uma leitura** | "Leia a linha da P-09 em voz alta" |

#### Atividade 4 — A apresentação (AT04 · 35 min · slides 25 a 28)

| | |
|---|---|
| **O que vai ser ensinado** | Mostrar um produto e fazer uma pergunta que ajuda |
| **Ferramenta** | O programa executando; a ficha da banca |
| **O que esperar do aluno** | Os cinco blocos em cinco minutos, lendo ou não |

<img src="../img/banca.png" alt="A banca anda de computador em computador, e os papéis trocam a cada rodada" width="430">

1. **Formar (3 min · slides 25 e 26).** Cada banca começa no computador da pessoa 1. Os papéis: apresenta, marca o tempo, pergunta, anota.
2. **As rodadas (28 min · slide 27).** Quatro rodadas de 7 min. Você marca o tempo para a sala inteira: "começou"; aos 5 min, "pergunta"; aos 6 min, "ficha"; aos 7 min, "troca".
3. **Circule.** Fique cerca de 1 min em cada banca e ouça **ao menos um bloco de cada aluno**. Anote no registro: apresentou, e uma palavra sobre o que ouviu ("explicou o método", "leu a tabela ao contrário").
4. **Fechamento (4 min · slide 28).** Um voluntário de cada turno repete a frase do achado. Um minuto cada. Amarre: "o turno 1 é problema da máquina; o 3, da hora. A mesma quantidade de números, duas decisões diferentes".

**Número de alunos que não divide por quatro:** use bancas de três. Quem pergunta também anota. A banca de três termina uma rodada antes: use esse tempo para fazer uma segunda pergunta a cada um.

**Se alguém travar:** não complete a frase. Mostre o roteiro com o dedo e espere. Se o programa não abrir, a pessoa conta o que deveria aparecer e segue para o bloco 4.

**Se alguém não quiser apresentar:** não force e não comente em voz alta. Essa pessoa apresenta para você no intervalo ou na E4.

**O que não comentar:** voz, sotaque, nervosismo, jeito de falar. Comente o achado e o programa.

> **Por que não para a turma toda?** Com 7 min por pessoa, 16 alunos levariam 112 min, e 24, quase três horas. Em bancas, todos apresentam em 28 min e ninguém fala para a sala inteira se não quiser.

### Intervalo (15 min, não letivo · slide 29)

Separe `turno_X` e `turno_Y`. Abra o registro. Se vai usar o conferidor, deixe o pendrive à mão.

### E4 — Prova prática da SA3 (85 min · slides 30 a 37)

#### Atividade 5 — Prova prática (AT05 · 5 + 80 min)

| | |
|---|---|
| **O que vai ser avaliado** | CR01 a CR06 da SA3 |
| **Ferramenta** | O projeto do aluno, no Visual Studio, no Terminal e no GitHub |
| **O que esperar do aluno** | A tabela certa, os casos difíceis, a explicação e a versão entregue |

**Orientação (5 min · slides 30 a 35).** Leia as quatro partes, os tempos e as regras da consulta. Diga: "se um teste falhar, eu digo qual, e você pode corrigir até o fim". Entregue o arquivo do turno: **X** para um computador, **Y** para o vizinho. Tire as dúvidas agora. Deixe o **slide 36** na tela.

**A sua rota (80 min).**

| Quando | O que fazer |
|---|---|
| 0 a 10 min | Indique a AT07 a quem tem o Monitor incompleto. Confira se todos trocaram o arquivo do projeto certo. |
| 10 a 40 min | Comece por quem já terminou a Parte A. Cerca de 3 min por aluno. |
| 40 a 70 min | Siga com os outros. Avise a turma a cada troca de parte (20, 40 e 60 min). |
| 70 a 80 min | Só entregas: a página do repositório ou o `git status`. Volte a quem corrigiu depois da sua passagem. |

**Os 3 minutos com cada aluno.**

1. **A bateria (1 min).** Olhe a tabela da Parte A na tela e compare com o gabarito. Digite `b` no menu e `quatro` na opção 1. Ou use o conferidor (seção 5), que faz tudo. Marque só os casos que falharam.
2. **O código (1 min).** Com a rubrica na mão: nomes, números, métodos. Sem conferidor, **Ctrl + F** e `70`.
3. **A conversa (1 min).** Duas perguntas:
    - "O supervisor quer o alerta a partir de 75 °C. O que você muda? Em quantos lugares? Por que este trecho virou um método?" (CR04)
    - "Conte uma vez em que você travou na SA3. Onde procurou? O que decidiu?" (CR06)

    Anote as palavras do aluno e o nível.

**Se um caso falhar,** diga só **qual** e **o que apareceu**. Não diga a causa. Perguntas que ajudam: "qual é a menor leitura dessa linha? E a média?"; "o 70,0 é alerta?"; "o que a mensagem diz?".

**Sintomas mais comuns** (tabela completa nos Critérios, seção 2):

| O que você vê | Provável causa |
|---|---|
| P-03 com 0 alertas no turno X, ou P-07 com 0 no Y | `>` no lugar de `>=` |
| Média 51,0 na prensa com defeito | O zero entrou na conta |
| `FormatException` na opção 4 | Falta o `TryParse` na linha do arquivo |
| Números como 700,0 | Falta o `CultureInfo.InvariantCulture` |
| Mínima 0,0 | A mínima começa em 0 |
| A tabela do turno anterior | O arquivo foi copiado para outra pasta |

**A entrega (Parte D).** A tela esperada no fim, com os códigos de cada computador:

```text
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   3246c34..7da76bc  main -> main
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

**Turma com mais de 25 alunos:** faça só a conversa, 2 min por aluno. A bateria e a leitura do código ficam para depois da aula: você foi convidado para os repositórios, então clone cada um e use o conferidor (seção 5).

**Quem terminar antes** faz a AT06, o cestinha, **fora** do repositório do Monitor (slide 37).

### E5 — Correção e fechamento da SA3 (40 min · slides 38 a 45)

1. **Recolher (3 min · slide 38).** As folhas da prova e do portfólio.
2. **Correção (10 min · slides 39 e 40).**
    - Abra o `SA3_MonitorDeTurno_entrega` e execute com o turno X e depois com o Y. A turma confere no que lembra.
    - Pergunte: "que erro deixaria o alerta da P-03 em 0?". Troque ao vivo o `>=` por `>` dentro de `ContarAlertas` e execute o turno X: a coluna dos alertas da P-03 vai para 0. Desfaça (**Ctrl + Z**).
    - Tire o `if (tabela[maquina, hora] > 0)` do `CalcularMedia` (só a linha do `if`): a média da P-03 cai para 51,0. "Essa média é menor que a menor leitura. Dá para confiar?" Desfaça e feche **sem salvar**.
3. **Autoavaliação (12 min · slide 41).** Individual, no papel, 10 min. Não vale nota. Recolha.
4. **A SA3 em oito aulas, devolutiva e recuperação (10 min · slides 42 e 43).** Pergunte: "o que você faz hoje que não fazia na Aula 9?". Dê uma devolutiva **coletiva**: um ponto forte da turma e um ponto a treinar. O resultado de cada um volta na Aula 17. Quem não atender algum critério faz a recuperação da estufa de pintura. A data depende da escola (PEN-04): não prometa um dia, e **não diga nomes**.
5. **Próxima aula e saída da conta (5 min · slides 44 e 45).** A Aula 17 abre a SA4 com um caso: a semana que uma equipe perdeu. Antes de levantar: todos saem da conta do GitHub (Guia do Git, seção 27).

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A tabela mostra o turno antigo | O arquivo foi copiado para `bin` ou para outra pasta | Copiar por cima do que aparece no **Gerenciador de Soluções**, ao lado do `Program.cs` |
| O arquivo novo ficou como `leituras_turno (1).csv` | O navegador ou o Windows não substituiu | Apagar o antigo e renomear o novo |
| O Excel abriu o CSV e mudou os números | O aluno abriu com dois cliques e salvou | Copiar o arquivo original de novo. Para olhar, usar o **Bloco de Notas** ou o Visual Studio |
| `github.com` não abre na hora da entrega | Rede | O commit fica gravado no computador. O envio é feito depois, e o CR05 fica pendente, sem "não atende" |
| O push é recusado | Conta de outro aluno guardada no computador | Guia do Git, seções 27 e 28 |
| O aluno não tem o projeto neste computador | Faltou, ou trocou de lugar | `git clone` do repositório dele (Guia do Git, seção 25). É para isso que ele está na nuvem |
| O aluno não tem o projeto em lugar nenhum | Perdeu a pasta e não enviou | Ele refaz pela recuperação. Hoje, participa da banca como quem pergunta e faz a AT06. Anote no registro |
| O programa quebrou na AT02 | Um ajuste grande demais | **Ctrl + Z**, ou `git restore .` junto com o docente |

---

## 5. O conferidor opcional (`../Avaliacao/Conferir_SA3.ps1`)

O script aplica os 10 casos por você e mostra o que olhar no código e no histórico. Ele trabalha numa cópia temporária e **não muda o repositório do aluno**.

1. Copie `Conferir_SA3.ps1` para o seu pendrive. **Não deixe cópia** no computador do aluno: ele mostra as respostas.
2. No Terminal, troque a letra da unidade e a pasta, e execute:

    `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Conferir_SA3.ps1 -Pasta "C:\LOG\SA3_MonitorDeTurno"`

3. A pasta é a **de fora**, a que tem o `.git`. Exemplo real, de um programa que põe o zero na média:

```text
B1   CR02  Médias 64,0, 73,0 e 67,0                           confira  <--
B2   CR02  Alertas 1, 3 e 0; por hora 1 1 1 1; total 4        certo
B3   CR03  Avisa as linhas 3 e 13 e conta 2 ignoradas         certo
B4   CR03  Grava o relatorio_turno.txt com as linhas da tela  certo
B5   CR03  Sem o arquivo: avisa e volta ao menu               certo
B6   CR01  Letra no menu: avisa e pergunta de novo            certo
B7   CR01  Letras, 9 leituras e 151 graus: pergunta de novo   certo
B8   CR02  Média 71,5; máxima 85,5; mínima 60,6               certo
B9   CR02  Alertas: 2 (o 70,0 conta)                          certo
B10  CR02  Lista das leituras com 2 alertas                   certo
Casos certos: 9 de 10

Para ler o código (CR04):
  70 e 150: só em constantes.
  Métodos: 5
```

- **"Confira" não é "errado".** O aluno pode ter usado outras palavras na tela. Olhe antes de marcar.
- **Se a escola bloquear scripts**, não tente contornar o bloqueio: use a tela da Parte A e digite os casos da Parte B.
- O script não avalia a explicação nem decide o nível da rubrica.
- Ele supõe o Windows em português, com vírgula decimal, e o projeto com o nome `SA3_MonitorDeTurno`. Se o nome for outro, acrescente `-Projeto NomeDoProjeto`.
- **Depois da aula, com os clones:** `git clone` de cada repositório numa pasta sua e o mesmo comando, com a pasta do clone.

---

## 6. Registro depois da aula

- Termine o registro da SA3 (Critérios, seção 7): A ou N nos dicotômicos, e o nível do CR04 e do CR06. A menção depende do Regimento (PEN-04).
- Copie o resultado para a folha do portfólio, com a caneta no CR05.
- Compare a autoavaliação com o registro, principalmente a questão 13 (o nível do código). Escreva a devolutiva de cada aluno: um ponto forte, um critério a melhorar e o que fazer. Ela é entregue na Aula 17.
- Separe quem vai para a recuperação e marque, na folha `Recuperacao_SA3_Estufa.md`, só as partes necessárias (Critérios, seção 8).
- Anote os tempos reais das bancas e da conversa: eles servem para ajustar as próximas entregas.
- Anote o turno (X ou Y) de cada aluno: quem faltou recebe o outro.
