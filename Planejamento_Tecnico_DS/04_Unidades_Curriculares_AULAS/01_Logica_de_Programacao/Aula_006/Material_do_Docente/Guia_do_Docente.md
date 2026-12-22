# Guia do docente — tutorial para aplicar a Aula 6 (LOG-A006) · v0.1

> **Uso do docente.** Este guia é um tutorial. Ele segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas reais do draw.io, do Visual Studio e do Terminal.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_006.md`;
> - lista S1 a S6 da AT05: `../Avaliacao/Criterios_e_Instrumentos_Aula_006.md`;
> - guias das ferramentas: `../../Ferramentas/Guia_drawio.md` (seção 12), `../../Ferramentas/Guia_Visual_Studio.md` (seção 13) e `../../Ferramentas/Guia_Git.md` (seção 17).
>
> Os números de slide são os de `../Apresentacao.pptx` (54 slides).
>
> **Sobre as telas.**
>
> - As telas do draw.io foram capturadas em 22/12/2026, no `app.diagrams.net`, pelo navegador Microsoft Edge. A interface do draw.io muda com frequência: confira a versão do laboratório.
> - As telas do Terminal foram capturadas em 22/12/2026, no Terminal do Windows com o PowerShell e o Git 2.51.2 para Windows. Elas usam a pasta `LOG` na unidade `L:` e a aluna fictícia Ana Souza.
> - As telas do Visual Studio são do Visual Studio 2026 **Enterprise**. A escola usa a edição **Community**: confira no laboratório (PEN-05).
> - As faixas cinzas cobrem o caminho da pasta de rascunho e o nome do computador.
> - Os códigos dos commits (por exemplo `9987785`) são diferentes em cada computador e em cada execução.
> - As saídas do console aparecem como **texto**, copiado das execuções reais (`_fontes/codigo_a006.py testar`).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-5 | Devolutiva da Aula 5; conferência do repositório | As leituras com mais erros; o repositório pronto para a SA2 | Fichas da AT05 da Aula 5; Terminal | O repositório da SA1 com 3 commits e `working tree clean` |
| E2 | 35 | 6-24 | Condições, E, OU, NÃO, tabela-verdade; **Atividade 1** — Jogo: verdadeiro ou falso? | Operadores relacionais e lógicos; a tabela-verdade | Slides; **cartões V, F, E e OU** por equipe; placar no quadro | A equipe acerta 8 de 10 rodadas e explica o porquê |
| E3 | 50 | 25-34 | `if` e `if/else`; demonstração "Passa de fase?"; **Atividade 2** — O bônus do artilheiro | Decisão simples e composta em C# | **Visual Studio**, fazendo junto | O programa da AT02 certo nos 5 casos |
| — | 15 | — | Intervalo (sem slide próprio; deixe o 34 na tela) | — | — | — |
| E4 | 45 | 35-41 | O losango; **Atividade 3** — O fluxograma do bônus; **Atividade 4** — Caça aos erros | A decisão no fluxograma; testar com valores-limite | **draw.io**; Visual Studio, em dupla | AT03 com F1 a F4; AT04 com os 2 erros achados |
| E5 | 50 | 42-49 | A SA2 hoje; **Atividade 5** — CRÍTICO ou não | Tabela-verdade, fluxograma e `if/else` da faixa CRÍTICO; dois projetos na mesma solução | Caderno; draw.io; **Terminal**; Visual Studio | AT05 com S1 a S6 e 5 commits |
| E6 | 25 | 50-54 | Correção da Parte A; conferência; o que falta; semáforo; próxima aula | Corrigir explicando; conferir o próprio trabalho | Slides; Terminal | Parte A corrigida; `git log` conferido; semáforo marcado |

Soma: 20 + 35 + 50 + 45 + 50 + 25 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que se espera do aluno e como conduzir. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir no laboratório (PEN-05):
    - o **Visual Studio** abre a solução da SA1 (`SA1_FechamentoTurno.slnx`);
    - o **Terminal** responde a `dotnet --version` e `git --version`;
    - o **draw.io** abre no navegador (`https://app.diagrams.net`) e salva o arquivo `.drawio` na pasta do aluno (Guia do draw.io, seção 7);
    - o teclado: a barra vertical `|` (para o `||`) fica, nos teclados ABNT2, na tecla à esquerda do `Z`, com **Shift**. Confira nos teclados do laboratório.
- [ ] Confirmar que a pasta `LOG` da Aula 5 continua nos computadores, no pen drive ou na rede, como foi combinado. O repositório da SA1 (`LOG\Aula04\SA1_FechamentoTurno`, com a pasta escondida `.git`) é a base da AT05.
- [ ] Fazer você mesmo, num computador do laboratório, a AT02, a AT03, a AT04 e a AT05, seguindo este tutorial e comparando com o Gabarito.

### Um dia antes

- [ ] Preparar a **devolutiva da Aula 5** (Critérios da Aula 6, seção 6):
    - as fichas da AT05 da Aula 5, com as leituras que tiveram mais erros anotadas;
    - a contagem do semáforo da Aula 5: qual frase teve mais vermelhos;
    - a lista de quem não teve o repositório conferido (itens R1 a R6).
- [ ] Imprimir:
    - o caderno de atividades (`Atividades/Atividades_Aula_006.pdf`). Se for imprimir só uma parte: AT01 (tabela de respostas), AT02 (tabela), AT04 (tabela), AT05 e o semáforo;
    - **uma folha de cartões por equipe** (última página do caderno). Com 20 alunos, são 5 equipes de 4: 5 folhas. Peça que a turma recorte no início da E2, ou recorte antes e guarde num envelope por equipe;
    - a lista S1 a S6 (`Avaliacao/Criterios_e_Instrumentos_Aula_006.md`, seções 2 e 8).
- [ ] Compactar a pasta `Codigo_Fonte` e a pasta `Atividades/drawio` num arquivo `.zip` e colocá-lo na pasta compartilhada ou no pen drive. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. As **respostas das rodadas da AT01** e da correção da Parte A estão só nas anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor:
    - copiar `Material_do_Docente/Demonstracao_PassaDeFase` para `LOG\Demonstracao` e abrir o projeto no Visual Studio (Guia do Visual Studio, seção 10);
    - aumentar a fonte do editor para a turma ler: **Ctrl** e a roda do mouse;
    - abrir o draw.io no navegador, com o arquivo `Exemplo_PassaDeFase.drawio` (para a E4).
- [ ] Desenhar o **placar** no quadro: uma coluna por equipe e uma linha por rodada (1 a 10 e bônus).

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as AT02 a AT05 no laboratório | 2h | 30 min |
| Imprimir e recortar os cartões (5 equipes) | 20 min | reaproveitar os cartões |
| Preparar a devolutiva da Aula 5 | já contado na Aula 5 | o mesmo |
| Conferir a AT05 na aula (cerca de 2 min por aluno) | dentro dos 45 min da E5 | o mesmo |
| Contar os semáforos e anotar as rodadas com mais erros | 20 min | 20 min |

---

## 3. Passo a passo da aula

### E1 — Devolutiva da Aula 5 (20 min · slides 1 a 5)

1. **Slides 1 a 3 (3 min).** Mostre os momentos da aula e as atividades. Diga o objetivo: hoje as perguntas de sim ou não da Aula 5 viram código C#, e o programa da SA2 nasce dentro do repositório da SA1.
2. **A tabela das faixas (5 min · slide 4).**
    - Devolva as fichas da AT05 da Aula 5.
    - Mostre as leituras que tiveram mais erros (anote-as no quadro). Elas voltam na Parte A da AT05 de hoje.
    - Não diga quem errou.
3. **O semáforo (3 min · slide 4).** Comece pela frase da Aula 5 com mais vermelhos. Se for sobre o Git, repita no projetor o ciclo `git status` → `git add` → `git commit` → `git log`.
4. **O repositório (9 min · slide 5).** Peça que todos abram o Terminal na pasta `LOG\Aula04\SA1_FechamentoTurno` e digitem `git log --oneline` e `git status`. A tela esperada:

![git log e git status antes da SA2](../../Ferramentas/img/git_13_sa1_antes_da_sa2.png)

- Confira R1 a R6 (Critérios da Aula 5, seção 2) de quem não foi conferido na Aula 5.
- Quem não tem os 3 commits: anote o nome. Esse aluno faz a AT07 **da Aula 5** no começo da E5, antes da Parte B da AT05.
- Peça que todos criem a pasta `LOG\Aula06` e copiem para ela o `.zip` da aula (descompactado).

### E2 — Perguntas de verdadeiro ou falso (35 min · slides 6 a 24)

1. **A condição (3 min · slide 6).** Pergunte: "o que o jogo precisa saber para mostrar GAME OVER?". Resposta esperada: se as vidas acabaram. Mostre que a pergunta tem resposta `true` ou `false` (tipo `bool`) e leia a tabela dos operadores relacionais com `vidas = 3`.
2. **Dois cuidados (3 min · slide 7).**
    - O `=` guarda, o `==` pergunta. Escreva no quadro `vidas = 3;` e `vidas == 3`, e pergunte qual dos dois "pergunta".
    - No limite, `>=` inclui e `>` não inclui. Use a barra de energia da Aula 5 (energia 25).
3. **E, OU, NÃO (3 min · slide 8).** Leia os três operadores com os exemplos do jogo e do futsal. Mostre onde fica o `|` no teclado.
4. **Como escolher (3 min · slide 9).** Leia as duas regras em voz alta e peça que a turma diga, junto, "as duas" ou "basta uma".
5. **A tabela-verdade (3 min · slide 10).** Monte no quadro com a turma: o E só é V na primeira linha; o OU só é F na última. Deixe essa tabela no quadro até o fim da aula.
6. **O exemplo do futsal (2 min · slide 11).** Para cada linha, peça um exemplo de jogador (2 amarelos e 1 vermelho; 0 amarelos e 1 vermelho…).

#### Atividade 1 — Jogo: verdadeiro ou falso? (AT01 · 18 min · slides 12 a 24)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | O resultado de condições com `>`, `>=`, `==`, `!=`, `&&`, `\|\|` e `!`; a escolha entre E e OU a partir de uma regra. |
| **Ferramenta a ser utilizada** | Cartões V, F, E e OU (um jogo por equipe); slides das rodadas; placar no quadro; tabela de respostas no caderno. |
| **O que esperar do aluno** | A equipe acerta pelo menos 8 das 10 rodadas e sabe explicar a resposta quando é chamada. |

A atividade usa a gameficação: um jogo de cartas com regras, pontuação e objetivo definido pela capacidade LOG-CB07 (MSEP p. 123). O placar é só do jogo: não vira nota.

**Como conduzir:**

1. **Equipes e regras (2 min · slides 12 e 13).** Equipes de 4, com os cartões recortados. Leia as regras. Combine o sinal: "3, 2, 1, já!" e todos levantam ao mesmo tempo.
2. **Rodadas 1 a 10 (cerca de 1 min cada · slides 14 a 23).** Em cada rodada:
    - leia o slide em voz alta e dê 30 segundos;
    - dê o sinal; todas as equipes levantam V ou F;
    - diga a resposta (nas anotações do slide), marque o placar e peça a **uma** equipe que explique. Varie a equipe a cada rodada;
    - quando a explicação travar, aponte a linha da tabela-verdade no quadro.
3. **Rodada bônus (3 min · slide 24).** Três regras em português; as equipes levantam E ou OU. A regra C (prensa NORMAL) é a AT06: não explique a fundo agora.
4. **Fechamento (3 min).** Anuncie a equipe vencedora. Pergunte: "qual rodada foi a mais difícil? Por quê?". Anote as rodadas com mais erros (Critérios, seção 3).

> Em caso de empate, use a pergunta de desempate do Gabarito, seção 1.

### E3 — `if` e `if/else` (50 min · slides 25 a 34)

1. **Decisão simples (4 min · slide 25).** Mostre o `if` da barra de energia. Destaque os três detalhes: a condição entre parênteses, o bloco entre chaves e **nada** de ponto e vírgula depois do `)`.
2. **Decisão composta (3 min · slide 26).** O `else` é o caminho do "não". Pergunte: "o programa pode mostrar as duas mensagens?". Resposta: não, só uma.
3. **O exemplo da barra (4 min · slide 27).** Leia o código e as duas saídas. Pergunte por que "Fim da verificação." aparece nas duas. Resposta: está fora dos `if`.

#### Demonstração — Passa de fase? (10 min · slides 28 e 29)

O projeto `Demonstracao_PassaDeFase` já lê as moedas e a energia. A decisão é escrita **ao vivo**, com a turma ditando.

1. Execute uma vez (botão verde ou **F5**) com 120 moedas e energia 50. A tela mostra só as duas perguntas: o programa ainda não decide nada.
2. Pergunte a regra: "passa de fase quem juntou pelo menos 100 moedas **e** ainda tem energia". Pergunte: "E ou OU?". Resposta: E, as duas.
3. Escreva, falando cada parte:

```csharp
if (moedas >= 100 && energia > 0)
{
    Console.WriteLine("PASSOU DE FASE!");
}
else
{
    Console.WriteLine("Ainda não: tente de novo.");
}
```

4. Execute os 4 casos do slide 29. Antes de cada um, a turma diz o que vai aparecer. Saídas reais:

| Moedas | Energia | Saída |
|---|---|---|
| 120 | 50 | PASSOU DE FASE! |
| 100 | 1 | PASSOU DE FASE! |
| 99 | 80 | Ainda não: tente de novo. |
| 150 | 0 | Ainda não: tente de novo. |

5. **Se der tempo (1 min):** coloque um `;` depois do `)` do `if`.
    - O programa não compila. Entre os erros da Lista de Erros está o **CS8641** "'else' não pode iniciar uma instrução" (teste real).
    - Explique: o `;` encerrou o `if` ali mesmo, e o `else` ficou sem o seu `if`.
    - Tire o `;` e execute de novo.
    - Num `if` **sem** `else`, o mesmo `;` não impede a compilação: aparece só o aviso CS0642 e o bloco roda sempre (Material Teórico, seção 13).

6. **Cartões do futsal (4 min · slide 30).** O mesmo formato, agora com `||`. Pergunte: "um jogador com 0 amarelos e 1 vermelho é expulso?". Resposta: sim, basta uma.

#### Atividade 2 — Prática guiada: o bônus do artilheiro (AT02 · 25 min · slides 31 a 34)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Escrever um `if` simples, juntar a segunda condição com `\|\|` e completar com o `else`, testando a cada passo. |
| **Ferramenta a ser utilizada** | Visual Studio, com o projeto `AT02_BonusArtilheiro` copiado para `LOG\Aula06`. |
| **O que esperar do aluno** | O programa compila e dá o resultado certo nos 5 casos da tabela. |

**Como conduzir:** faça **junto**, no projetor, um passo de cada vez. Não avance enquanto a maioria não tiver executado.

1. **Abrir (3 min).** Abra `LOG\Aula06\AT02_BonusArtilheiro` (Guia do Visual Studio, seção 10). Execute com 3 gols e 0 assistências: aparece só "Fim da partida.".
2. **Passo 1 (6 min · slide 32).** Todos escrevem o `if (gols >= 3)` no lugar do comentário.
    - Execute com 3 e 0: aparece o bônus.
    - Execute com 1 e 2: não aparece. Pergunte: "pela regra, deveria?". Sim: falta a segunda condição.
3. **Passo 2 (6 min · slide 33).** Troque a primeira linha por `if (gols >= 3 || assistencias >= 2)`.
    - Execute com 1 e 2: aparece o bônus.
    - Execute com 2 e 1: não aparece nada sobre o bônus. Pergunte: "o jogador sabe que ficou sem bônus?". Falta o caminho do "não".
4. **Passo 3 (5 min · slide 33).** Escreva o `else` com "Sem bônus nesta partida.".
5. **Tabela (5 min · slide 34).** Cada aluno executa os 5 casos e preenche a tabela. Circule. Respostas no Gabarito, seção 2.

> **Erros que vão aparecer:**
>
> - o `||` digitado como `|` (uma barra só). Compila e, neste caso, dá o mesmo resultado; mas a regra da UC é `||`: peça a troca;
> - chave `}` faltando antes do `else`: aparecem vários erros. Um deles, CS1513 "} esperada", aponta o **fim** do arquivo; outro, CS8641, aponta o `else` (teste real). Peça que o aluno conte as chaves `{` e `}`;
> - "Fim da partida." colocada dentro do `else`: peça o caso 1 e pergunte onde foi parar a mensagem.

### Intervalo (15 min)

Deixe o slide 34 na tela. Quem não terminou a tabela da AT02 termina depois do intervalo, no começo da AT03.

### E4 — A decisão no fluxograma (45 min · slides 35 a 41)

1. **O losango (2 min · slide 35).** Mostre a legenda com o losango. Regras: a pergunta dentro, terminada com `?`; duas saídas, **sempre** com rótulo Sim e Não.
2. **Do código ao fluxograma (2 min · slide 36).** Lado a lado, o código e o fluxograma do "Passa de fase?". Aponte: o losango é o `if`; a seta Sim é o bloco do `if`; a seta Não é o bloco do `else`.
3. **No draw.io (3 min · slide 37).** No projetor, com `Exemplo_PassaDeFase.drawio` aberto, mostre os três passos do Guia do draw.io, seção 12:
    - arrastar o losango e escrever a pergunta (**F2** ou dois cliques);
    - ligar a seta e escrever **Sim** nela (dois cliques na seta);
    - ligar as duas saídas e o ponto de encontro.

![O exemplo Passa de fase aberto no draw.io](img/tutorial_01_exemplo_passa_de_fase.png)

#### Atividade 3 — O fluxograma do bônus do artilheiro (AT03 · 20 min · slides 38 e 39)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Representar uma decisão composta com o losango e as saídas rotuladas, na mesma ordem do código. |
| **Ferramenta a ser utilizada** | draw.io no navegador, com o arquivo `AT03_BonusArtilheiro_inicio.drawio`; o código da AT02 aberto ao lado. |
| **O que esperar do aluno** | O fluxograma salvo como `AT03_BonusArtilheiro.drawio`, com F1 a F4. |

**Como conduzir:**

1. Peça que copiem `AT03_BonusArtilheiro_inicio.drawio` para `LOG\Aula06` e o abram no draw.io. A tela de partida:

![O arquivo inicial da AT03 no draw.io](img/tutorial_02_at03_inicio.png)

2. Os alunos copiam os símbolos da direita (**Ctrl+C**, **Ctrl+V**) e desenham na ordem do código. O código da AT02 fica aberto no Visual Studio, ao lado.
3. Circule com a lista F1 a F4 (Gabarito, seção 3). Pergunte "qual linha do código é este símbolo?", em vez de corrigir o desenho.
4. A solução, para mostrar no fim se menos da metade terminar:

![A solução da AT03 no draw.io](img/tutorial_03_at03_solucao.png)

> Quem salvar com outro nome ou em outra pasta: Guia do draw.io, seção 7. O aviso "Adicione o draw.io ao seu assistente de IA", que pode aparecer no alto da tela, fecha no **X**.

#### Atividade 4 — Fim da partida de basquete 3x3: caça aos erros (AT04 · 18 min · slides 40 e 41)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Encontrar erros de operador lógico e de operador relacional com casos de teste, inclusive nos valores-limite. |
| **Ferramenta a ser utilizada** | Visual Studio, com o projeto `AT04_FimDePartida`, em dupla. |
| **O que esperar do aluno** | A dupla encontra o `&&` e o `>`, corrige e mostra os 5 casos certos. |

**Como conduzir:**

1. **Antes de mexer no código (3 min).** A dupla preenche a coluna "Deveria aparecer" só pela regra.
2. **Executar (5 min).** A dupla executa os 5 casos. Só o caso 5 dá FIM DE JOGO!.
3. **Procurar e corrigir (5 min).** Se a dupla travar, pergunte: "a regra diz E ou OU?"; depois, "chegar a 21 inclui o 21?".
4. **Correção coletiva (5 min).** Mostre o teste real do Gabarito, seção 4:
    - corrigindo só o `&&`, o caso 2 (7 minutos e 21 pontos) ainda falha;
    - por isso se testa no valor-limite;
    - e o caso 5, que "parece normal", não mostra erro nenhum.

### E5 — A SA2 hoje (50 min · slides 42 a 49)

1. **CRÍTICO ou não (2 min · slide 42).** Retome a regra das faixas e diga o recorte de hoje: só a faixa CRÍTICO. ATENÇÃO e a recusa de leituras inválidas entram na Aula 7. Mostre as três etapas da SA2 que a turma cumpre hoje (2, 3 e 4). Lembre: os limites são didáticos, não são norma técnica (LOG-SA2, seção 17).
2. **A vírgula (2 min · slide 43).** O `Convert.ToDouble` e a tabela da vírgula. Conte o teste real: `84.9` digitado com ponto vira 849 e dá CRÍTICO.
3. **Dois projetos (1 min · slide 44).** O projeto da SA2 entra na **mesma solução** da SA1. O projeto em negrito é o que roda no botão verde.

#### Atividade 5 — Desafio da SA2: CRÍTICO ou não (AT05 · 45 min · slides 45 a 49)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Decompor a regra em condições, montar a tabela-verdade, desenhar o fluxograma com decisão e implementar o `if/else`, com um commit por etapa. |
| **Ferramenta a ser utilizada** | Caderno; draw.io; Terminal (`git`, `dotnet new`, `dotnet sln add`); Visual Studio. |
| **O que esperar do aluno** | S1 a S6: tabela-verdade certa; fluxograma no repositório; projeto na solução; `if/else` com `\|\|` e `>=`; 5 commits. |

**Como conduzir:** individual. Quem travar recebe a AT07 (o roteiro com as telas). Confira S1 a S6 quando o aluno chamar (cerca de 2 min).

**Parte A — a tabela-verdade (10 min · slide 46).** No caderno. Circule e pergunte, nas leituras 5 e 7: "qual sensor acionou?". Respostas no Gabarito, seção 5.

**Parte B — o fluxograma (15 min · slide 47).**

1. O aluno abre `AT05_P07_inicio.drawio`:

![O arquivo inicial da AT05 no draw.io](img/tutorial_04_at05_inicio.png)

2. Desenha e salva como `SA2_Fluxograma_P07.drawio` **na pasta da solução** (a do `.slnx`). A solução:

![A solução da AT05, Parte B, no draw.io](img/tutorial_05_at05_solucao.png)

3. No Terminal, na pasta da solução: `git status`, `git add SA2_Fluxograma_P07.drawio` e `git commit -m "Fluxograma da faixa CRÍTICO da P-07"`. A tela esperada:

![O commit do fluxograma](../../Ferramentas/img/git_14_commit_do_fluxograma.png)

> Se o `git status` não mostrar o `SA2_Fluxograma_P07.drawio`, o arquivo foi salvo em outra pasta. Peça que o aluno procure no Explorador de Arquivos e mova o arquivo para a pasta da solução.

**Parte C — o programa (20 min · slide 48).**

1. **O Visual Studio fechado.** Peça que fechem a solução da SA1, se estiver aberta. O `dotnet sln add` muda o arquivo `.slnx`. Com a solução fechada, o Visual Studio não fica com uma versão antiga do arquivo aberta.
2. **O projeto novo.** No Terminal: `dotnet new console -n SA2_AlertaP07`, `dotnet sln add SA2_AlertaP07` e `git status`. A tela esperada:

![O projeto novo criado e colocado na solução](../../Ferramentas/img/git_15_projeto_novo_na_solucao.png)

3. **O código.** O aluno abre `SA1_FechamentoTurno.slnx` no Visual Studio. No Gerenciador de Soluções aparecem os dois projetos. Ele abre `SA2_AlertaP07` > `Program.cs`, apaga as duas linhas do modelo, cola o `SA2_ponto_de_partida.txt` e escreve o `if/else` no lugar do comentário. O código esperado (só o docente):

![O código da SA2 no Visual Studio](../img/vs_sa2_codigo.png)

4. **O projeto de inicialização.** Na barra de ferramentas, ao lado do botão verde, aparece o nome do projeto que vai rodar. O aluno clica na setinha e escolhe `SA2_AlertaP07` (Guia do Visual Studio, seção 13):

![A lista do projeto de inicialização](../../Ferramentas/img/vs_11_lista_projeto_de_inicializacao.png)

Depois da escolha, o nome aparece na barra e o projeto fica em negrito no Gerenciador de Soluções:

![SA2_AlertaP07 como projeto de inicialização](../../Ferramentas/img/vs_12_projeto_de_inicializacao.png)

> Alternativa sem o Visual Studio: no Terminal, na pasta da solução, `dotnet run --project SA2_AlertaP07`. Foi assim que as leituras do Gabarito foram testadas.

5. **Os testes.** O aluno executa as 5 leituras da tabela, **com vírgula**. Na conferência, peça a leitura 5 (85,0 e 2,0) e a 7 (72,0 e 11,0). As duas devem dar CRÍTICO.
6. **O commit.** No Terminal: `git add .`, `git status`, `git commit -m "Classifica a leitura da P-07 em CRÍTICO ou não"` e `git log --oneline`. A tela esperada:

![O commit do código e o histórico com 5 commits](../../Ferramentas/img/git_16_commit_do_codigo_sa2.png)

**Como conferir (slide 49):** lista S1 a S6 e casos de dúvida nos Critérios, seção 2. Não aponte a linha do erro: peça a leitura que denuncia o erro (Gabarito, seção 5, "Erros testados").

### E6 — Fechamento (25 min · slides 50 a 54)

1. **Correção da Parte A (8 min · slide 50).** Monte a tabela-verdade da faixa CRÍTICO no quadro, com a turma ditando. Para cada linha, peça uma leitura da Aula 5. Feche com o item 3: "com E, quais leituras deixariam de ser CRÍTICAS? E a prensa?". Respostas nas anotações do slide e no Gabarito.
2. **Conferência do repositório (6 min · slide 51).** Todos digitam `git log --oneline`. Peça que levante a mão quem tem 5 commits. Confira S6 de quem ainda não foi visto. Lembre o critério da Aula 8: pelo menos 4 commits com mensagens que descrevem a mudança (LOG-SA2-CR05).
3. **O que o programa ainda não faz (4 min · slide 52).** Mostre os testes reais:
    - a leitura 6 (60,0 e 7,0) dá NÃO CRÍTICO, mas na regra completa é ATENÇÃO;
    - uma leitura impossível, -300 °C, dá NÃO CRÍTICO;
    - 500 °C com -4 mm/s dá CRÍTICO.
    Pergunte: "o que falta?". É o assunto da Aula 7: a terceira faixa (`else if`) e a recusa de leituras inválidas.
4. **Semáforo (4 min · slide 53).** Cada aluno marca as cinco frases e entrega a folha.
5. **Próxima aula (3 min · slide 54).** Na Aula 7: decisões encadeadas (`else if`), a faixa ATENÇÃO, o teste de mesa e o depurador. Peça que guardem a pasta `LOG` como foi combinado: o repositório continua.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| A turma não acha a barra vertical `\|` | Teclado diferente do ABNT2 | Mostre a tecla no teclado do laboratório. Alternativa: copiar `\|\|` do caderno digital. |
| O botão verde roda a SA1 | O projeto de inicialização ainda é `SA1_FechamentoTurno` | Escolher `SA2_AlertaP07` na lista da barra (Guia do Visual Studio, seção 13). |
| O Gerenciador de Soluções não mostra `SA2_AlertaP07` | O `dotnet sln add` não foi feito, ou foi feito com a solução aberta | Fechar a solução, conferir no Terminal se a pasta `SA2_AlertaP07` está ao lado do `.slnx`, refazer o `dotnet sln add SA2_AlertaP07` e abrir a solução de novo. |
| O `dotnet sln add` responde "O arquivo de solução (…) especificado não existe ou não há um arquivo de solução no diretório." | O Terminal está em outra pasta | `cd` para a pasta do `.slnx` (Guia do Git, seção 1). |
| O `git status` mostra `bin/` e `obj/` | Falta o `.gitignore` da Aula 5 | Fazer o passo do `.gitignore` da Aula 5 (Guia do Git) antes do `git add .`. |
| 84,9 dá CRÍTICO | Digitado com ponto | Digitar com vírgula (Material Teórico, seção 10). |
| `FormatException` ao digitar a temperatura | Digitou letra ou deixou vazio | Executar de novo e digitar o número. A recusa de leituras inválidas entra na Aula 7. |
| O draw.io não mostra o arquivo salvo na pasta | Salvo em "Downloads" pelo navegador | Guia do draw.io, seção 7: mover o arquivo para a pasta certa. |
| O aluno não tem o repositório da SA1 | Faltou à Aula 5 ou perdeu a pasta | AT07 da Aula 5 no início da E5. O que faltar da AT05 é terminado no início da Aula 7. |

---

## 5. Registro depois da aula

- Preencha o registro da aula (Critérios, seção 8), sem notas.
- Anote:
    - as rodadas da AT01 com mais erros;
    - a frase do semáforo com mais vermelhos (a Aula 7 começa por ela);
    - quem não chegou aos 5 commits (termina no início da Aula 7);
    - as observações de LOG-CS02 (Critérios, seção 4).
- Guarde as fichas da Parte A: elas servem de evidência para o LOG-SA2-CR06 na Aula 8.
