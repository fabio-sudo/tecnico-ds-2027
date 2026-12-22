# Guia do docente — tutorial para aplicar a Aula 7 (LOG-A007) · v0.1

> **Uso do docente.** Este guia é um tutorial. Ele segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**, passo a passo, com as telas reais do draw.io, do Visual Studio e do Terminal.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_007.md`;
> - lista C1 a C7 da AT05: `../Avaliacao/Criterios_e_Instrumentos_Aula_007.md`;
> - guias das ferramentas: `../../Ferramentas/Guia_drawio.md` (seção 13), `../../Ferramentas/Guia_Visual_Studio.md` (seção 14) e `../../Ferramentas/Guia_Git.md` (seção 18).
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre as telas.**
>
> - As telas do draw.io foram capturadas em 22/12/2026, no `app.diagrams.net`, pelo navegador Microsoft Edge. A interface do draw.io muda com frequência: confira a versão do laboratório.
> - As telas do Terminal foram capturadas em 22/12/2026, no Terminal do Windows com o PowerShell e o Git 2.51.2 para Windows. Elas usam a pasta `LOG` na unidade `L:` e a aluna fictícia Ana Souza.
> - As telas do Visual Studio (o depurador) foram capturadas em 22/12/2026, no Visual Studio 2026 **Enterprise**, em português. A escola usa a edição **Community**: confira no laboratório (PEN-05).
> - Os códigos dos commits (por exemplo `3ff6a8d`) são diferentes em cada computador e em cada execução.
> - As saídas do console aparecem como **texto**, copiado das execuções reais (`_fontes/codigo_a007.py testar`).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | Devolutiva da Aula 6; conferência do repositório | O que o programa da Aula 6 ainda não faz | Slides; Terminal | O repositório com 5 commits e `working tree clean` |
| E2 | 35 | 6-24 | `else if`; demonstração da barra completa; a ordem das perguntas; **Atividade 1** — Jogo: qual caminho? | Decisão encadeada; losangos em cascata | **Visual Studio** (docente); slides; placar no quadro | A equipe acerta 8 de 10 rodadas e diz as perguntas feitas |
| E3 | 30 | 25-28 | **Atividade 2** — O nível do jogador | Escrever um `else if` por vez, testando os limites | **Visual Studio**, fazendo junto | O programa certo nos 8 casos |
| E4 | 20 | 29-31 | O teste de mesa; **Atividade 3** — As estrelas da fase | Executar o programa no papel | Caderno e lápis | A tabela com o caminho certo e o defeito explicado |
| — | 15 | — | Intervalo (sem slide próprio; deixe o 31 na tela) | — | — | — |
| E5 | 25 | 32-37 | O depurador; **Atividade 4** — O depurador nas estrelas | Ponto de interrupção, janela Locais, Pular método | **Visual Studio**, em dupla, fazendo junto | A dupla para o programa, acompanha a seta e corrige |
| E6 | 75 | 38-45 | A SA2 hoje; **Atividade 5** — três faixas, recusa, teste de mesa e defeito | Etapas 4, 5 e 6 da SA2 | Visual Studio; Terminal; draw.io; caderno | C1 a C7: programa, tabela, fluxograma, relato e 8 commits |
| E7 | 25 | 46-50 | Correção do teste de mesa; o defeito; conferência; semáforo; próxima aula | Corrigir explicando; conferir o próprio trabalho | Slides; Terminal | Tabela corrigida; `git log` com 8 commits; semáforo marcado |

Soma: 15 + 35 + 30 + 20 + 25 + 75 + 25 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

Antes de cada atividade, a apresentação tem um slide de abertura com o que vai ser ensinado, a ferramenta, o que se espera do aluno e como conduzir. Leia esse slide com a turma.

---

## 2. Antes da aula

### Uma semana antes

- [ ] Conferir no laboratório (PEN-05):
    - o **Visual Studio** abre a solução da SA1 (`SA1_FechamentoTurno.slnx`) e o projeto `SA2_AlertaP07` está nela;
    - o **depurador** funciona: abra um projeto qualquer, marque um ponto de interrupção, aperte F5 e veja se o programa para (Guia do Visual Studio, seção 14). Confira se a janela **Locais** aparece embaixo;
    - o **Terminal** responde a `dotnet --version` e `git --version`;
    - o **draw.io** abre no navegador (`https://app.diagrams.net`) e abre o arquivo `SA2_Fluxograma_P07.drawio` da pasta da solução (Guia do draw.io, seção 8).
- [ ] Confirmar que a pasta `LOG` das Aulas 5 e 6 continua nos computadores, no pen drive ou na rede, como foi combinado. O repositório da SA1 (`LOG\Aula04\SA1_FechamentoTurno`) é a base da AT05.
- [ ] Fazer você mesmo, num computador do laboratório, a AT02, a AT03, a AT04 e a AT05, seguindo este tutorial e comparando com o Gabarito.

### Um dia antes

- [ ] Preparar a **devolutiva da Aula 6** (Critérios da Aula 7, seção 6):
    - a contagem do semáforo da Aula 6: qual frase teve mais vermelhos;
    - a lista de quem não teve a AT05 da Aula 6 conferida (itens S1 a S6).
- [ ] Imprimir:
    - o caderno de atividades (`Atividades/Atividades_Aula_007.pdf`). Se for imprimir só uma parte: AT01 (tabela de respostas), AT02 (tabela), AT03, AT04 (tabelas), AT05 (Partes B e D) e o semáforo;
    - **a folha da Parte B e o relato da Parte D separados**, um por aluno: são recolhidos no fim da aula;
    - a lista C1 a C7 (`Avaliacao/Criterios_e_Instrumentos_Aula_007.md`, seções 2 e 8).
- [ ] Compactar a pasta `Codigo_Fonte` e a pasta `Atividades/drawio` num arquivo `.zip` e colocá-lo na pasta compartilhada ou no pen drive. **Não** copie `Material_do_Docente` nem `Avaliacao`: as telas do depurador na versão antiga, que mostram o defeito, estão só no gabarito.
- [ ] Abrir `Apresentacao.pptx` e conferir as anotações. As **respostas das rodadas da AT01**, do teste de mesa e do defeito da versão antiga estão só nas anotações. Para os alunos, disponibilize só `Apresentacao.pdf`.

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor:
    - copiar `Material_do_Docente/Demonstracao_BarraCompleta` para `LOG\Demonstracao` e abrir o projeto no Visual Studio (Guia do Visual Studio, seção 10);
    - copiar `Codigo_Fonte/Treino_EstrelasDaFase` (para a E5) e `Codigo_Fonte/SA2_VersaoAntiga_P07` (para a E7) para `LOG\Demonstracao`;
    - deixar pronta a sua solução da SA1 com o `SA2_AlertaP07` da Aula 6 (5 commits), feita na preparação, para a E1;
    - aumentar a fonte do editor para a turma ler: **Ctrl** e a roda do mouse;
    - abrir o draw.io no navegador, com o arquivo `Exemplo_BarraCompleta.drawio` (para a E2).
- [ ] Desenhar o **placar** no quadro: uma coluna por equipe e uma linha por rodada (1 a 10 e bônus).

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer as AT02 a AT05 no laboratório | 2h30 | 40 min |
| Testar o depurador num computador do laboratório | 15 min | 5 min |
| Imprimir as folhas da Parte B e do relato | 10 min | 10 min |
| Conferir a AT05 na aula (cerca de 2 min por aluno) | dentro dos 70 min da AT05 | o mesmo |
| Ler as folhas recolhidas e contar os semáforos | 40 min | 40 min |

---

## 3. Passo a passo da aula

### E1 — Devolutiva da Aula 6 (15 min · slides 1 a 5)

1. **Slides 1 a 3 (3 min).** Mostre os momentos da aula e as atividades. Diga o objetivo: hoje o programa da P-07 passa a dar as três faixas e a recusar leituras impossíveis; e a turma aprende duas formas de conferir um programa, no papel e no depurador.
2. **O semáforo e o que ficou faltando (5 min · slide 4).**
    - Comece pela frase do semáforo da Aula 6 com mais vermelhos. Se for a frase 2 (E ou OU), retome a tabela-verdade da P-07 em 1 min.
    - Execute no projetor o `SA2_AlertaP07` da Aula 6 (o seu, feito na preparação) com a leitura 6 (60,0 e 7,0) e com -300 °C. As duas dão `Faixa: NÃO CRÍTICO` (saídas reais). Pergunte: "o que falta?". Resposta esperada: a faixa ATENÇÃO e recusar o -300.
3. **O repositório (7 min · slide 5).** Peça que todos abram o Terminal na pasta `LOG\Aula04\SA1_FechamentoTurno` e digitem `git log --oneline` e `git status`. A tela esperada:

![git log e git status antes da Aula 7](../../Ferramentas/img/git_17_sa2_antes_da_aula7.png)

- Quem não tem os 5 commits: anote o nome. Esse aluno faz a AT07 **da Aula 6** no começo da E6, antes da Parte A da AT05.
- Peça que todos criem a pasta `LOG\Aula07` e copiem para ela o `.zip` da aula (descompactado).

### E2 — Três caminhos: o `else if` (35 min · slides 6 a 24)

1. **O `else if` (2 min · slide 6).** Mostre a forma `if` / `else if` / `else` e como o programa anda: a primeira resposta Sim ganha, e o resto é pulado. Diga: "só um caminho acontece".

#### Demonstração — A barra de energia completa (6 min · slides 7 e 8)

O projeto `Demonstracao_BarraCompleta` é a barra da Aula 6 (PERIGO ou OK). O FIM DE JOGO é escrito **ao vivo**, e a primeira tentativa é **de propósito** na ordem errada.

1. **Execute com 0 (1 min · slide 7).** A tela mostra `Barra: PERIGO (vermelha)` (saída real). Pergunte: "com energia 0, o personagem está em perigo?". Não: o jogo acabou. Falta a terceira situação.
2. **A primeira tentativa (2 min).** Pergunte à turma onde escrever o FIM DE JOGO. Se ninguém propuser a ordem errada, proponha você: depois do `if`, escreva

```csharp
else if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
```

e execute com **0** e com **-5**. As duas dão `Barra: PERIGO (vermelha)` (saídas reais). Pergunte: "por que o FIM DE JOGO não aparece?". Leve a turma a perceber que 0 já é "menor ou igual a 25" e que a primeira pergunta pegou o valor.

3. **A correção (3 min · slide 8).** Troque a ordem: o `if (energia <= 0)` primeiro, depois o `else if (energia <= 25)`. Execute os 6 casos do slide, com a turma dizendo antes o que vai aparecer. Saídas reais:

| Energia | Saída |
|---|---|
| 80 | Barra: OK (verde) |
| 26 | Barra: OK (verde) |
| 25 | Barra: PERIGO (vermelha) |
| 1 | Barra: PERIGO (vermelha) |
| 0 | FIM DE JOGO |
| -5 | FIM DE JOGO |

**Depois da demonstração:**

2. **O resultado da partida (4 min · slide 9).** Leia o código e as três saídas reais. Pergunte: "por que o `else` não tem pergunta?". Resposta: se não foi vitória nem empate, só sobra a derrota.
3. **Losangos em cascata (3 min · slide 10).** No projetor, com `Exemplo_BarraCompleta.drawio` aberto no draw.io, aponte: o primeiro losango é o `if`; o segundo fica na seta **Não** do primeiro; o último Não leva ao `else`.

![O exemplo da barra completa aberto no draw.io](img/tutorial_01_exemplo_barra_completa.png)

4. **A ordem importa (5 min · slide 11).** Retome a demonstração: a ordem errada nunca mostra FIM DE JOGO. Leia a regra prática: **pergunte primeiro a situação mais restrita** (a mais grave). Peça exemplos: no jogo das estrelas, qual pergunta vem primeiro, 300 ou 900 pontos? (Não corrija ainda: é a AT03.)

#### Atividade 1 — Jogo: qual caminho? (AT01 · 15 min · slides 12 a 24)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Seguir uma decisão encadeada e dizer qual caminho ela executa, inclusive nos valores-limite e com as perguntas na ordem trocada. |
| **Ferramenta a ser utilizada** | Os dedos (1, 2 ou 3); slides das rodadas; placar no quadro; tabela de respostas no caderno. |
| **O que esperar do aluno** | A equipe acerta pelo menos 8 das 10 rodadas e diz, em ordem, as perguntas que o programa fez. |

A atividade usa a gameficação: um jogo com regras, pontuação e objetivo definido pela capacidade LOG-CB08 (MSEP p. 123). O placar é só do jogo: não vira nota. Ele não precisa de material recortado.

**Como conduzir:**

1. **Equipes e regras (2 min · slides 12 e 13).** Equipes de 4. Leia as regras. Combine o sinal: "3, 2, 1, já!" e todas as equipes levantam a mão ao mesmo tempo, com 1, 2 ou 3 dedos.
2. **Rodadas 1 a 10 (cerca de 1 min cada · slides 14 a 23).** Em cada rodada:
    - leia o slide em voz alta e dê 20 segundos;
    - dê o sinal; todas as equipes levantam os dedos;
    - diga a resposta (nas anotações do slide), marque o placar e peça a **uma** equipe que diga as perguntas que o programa fez, em ordem. Varie a equipe a cada rodada;
    - nas rodadas 9 e 10 (ordem trocada), não explique antes: deixe a turma errar e discuta depois.
3. **Pergunta bônus (2 min · slide 24).** "No programa C, a mensagem 2 aparece algum dia?". Cada equipe escreve Sim ou Não e o porquê. Vale 2 pontos.
4. **Fechamento (1 min).** Anuncie a equipe vencedora. Anote as rodadas com mais erros (Critérios, seção 3).

> Em caso de empate, use a pergunta de desempate do Gabarito, seção 1.

### E3 — Prática guiada (30 min · slides 25 a 28)

#### Atividade 2 — O nível do jogador (AT02 · 30 min · slides 25 a 28)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Escrever uma decisão encadeada com quatro caminhos, acrescentando um `else if` por vez e testando os valores-limite a cada passo. |
| **Ferramenta a ser utilizada** | Visual Studio, com o projeto `AT02_NivelDoJogador` copiado para `LOG\Aula07`. |
| **O que esperar do aluno** | O programa compila e dá o nível certo nos 8 casos da tabela. |

**Como conduzir:** faça **junto**, no projetor, um passo de cada vez. Não avance enquanto a maioria não tiver executado.

1. **Abrir (5 min · slide 25).** Leia o slide de abertura. Todos abrem `LOG\Aula07\AT02_NivelDoJogador` (Guia do Visual Studio, seção 10) e executam com qualquer XP: o programa só lê e termina.
2. **Passo 1 (6 min · slide 26).** Todos escrevem o `if (xp >= 1000)` com o `else` INICIANTE.
    - Execute com 1000: OURO.
    - Execute com 999: INICIANTE. Pergunte: "pela regra, é INICIANTE?". Não, é PRATA: falta uma pergunta.
3. **Passo 2 (6 min · slide 27).** Escreva o `else if (xp >= 500)` **entre** a chave `}` do `if` e o `else`.
    - Execute com 999 e com 500: PRATA.
    - Execute com 499: INICIANTE. Deveria ser BRONZE.
4. **Passo 3 (8 min · slides 27 e 28).** Agora **sem** você: cada aluno escreve o `else if` do BRONZE e executa os 8 casos da tabela. Circule. Respostas no Gabarito, seção 2.
5. **Fechamento (5 min · slide 28).** Pergunte: "com 99 XP, quantas perguntas o programa fez?". Resposta: 3 (o `else` não tem pergunta). E: "por que o 1000 vem antes do 500?".

> **Erros que vão aparecer:**
>
> - o `else if` escrito **depois** do `else`: o programa não compila, com o erro CS8641 "'else' não pode iniciar uma instrução" (teste real). Peça que o aluno leia a ordem em voz alta: `if`, `else if`, `else`;
> - o BRONZE antes da PRATA: 999 e 500 dão BRONZE (teste real). Peça o caso 3 e pergunte qual pergunta deu Sim primeiro;
> - chave faltando: conte as chaves `{` e `}` com o aluno (o mesmo erro da AT02 da Aula 6).

### E4 — O teste de mesa (20 min · slides 29 a 31)

1. **O teste de mesa (5 min · slide 29).** Faça no quadro o exemplo do Material Teórico (seção 8): a barra completa com energia 25, uma linha por passo. Destaque três regras: siga de cima para baixo; numa pergunta, anote Sim ou Não; siga **só** o caminho da resposta.

#### Atividade 3 — Teste de mesa: as estrelas da fase (AT03 · 15 min · slides 30 e 31)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Executar um programa à mão, linha por linha, para descobrir por que o resultado sai errado. |
| **Ferramenta a ser utilizada** | O caderno (o programa, com os números das linhas, e a tabela) e lápis. Sem computador. |
| **O que esperar do aluno** | A tabela segue o caminho 5, 6, 7, 9, 11, 22 e a resposta 4 traz a ordem 900, 600, 300. |

**Como conduzir:**

1. Leia o slide de abertura (slide 30) e o enunciado (slide 31). Lembre: o computador fica **desligado** ou com a tela apagada.
2. Circule. Quando o aluno anotar a linha 13 (o primeiro `else if`), pergunte: "a linha 9 deu Sim ou Não? Então o `else if` é perguntado?".
3. Nos últimos 3 minutos, peça a resposta da pergunta 1 a duas ou três duplas. **Não** corrija a pergunta 4 agora: o depurador da AT04 vai mostrar o mesmo caminho.

> Se menos da metade da turma fizer o caminho certo, faça o teste de mesa no quadro no início da E5, antes do depurador (Critérios, seção 7).

### Intervalo (15 min)

Deixe o slide 31 na tela. Quem não terminou a tabela da AT03 termina depois do intervalo, enquanto a turma abre o Visual Studio.

### E5 — O depurador (25 min · slides 32 a 37)

1. **As palavras na tela (3 min · slide 32).** Leia a tabela: ponto de interrupção, Iniciar Depuração (F5), seta amarela, janela Locais, Pular método (F10), Continuar, Parar Depuração. Mostre os três botões que aparecem na barra quando o programa está parado:

![Os botões Continuar, Parar Depuração e Pular método](../../Ferramentas/img/vs_14_barra_de_depuracao.png)

2. **O ponto de interrupção (2 min · slide 33).** No projetor, com `Treino_EstrelasDaFase` aberto, clique na margem cinza, à esquerda do número 9. Aparece a bolinha vermelha:

![O ponto de interrupção na linha 9](../../Ferramentas/img/vs_13_ponto_de_interrupcao.png)

#### Atividade 4 — O depurador nas estrelas da fase (AT04 · 20 min · slides 34 a 37)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Parar o programa no ponto de interrupção, ler as variáveis na janela Locais, avançar com Pular método e conferir o teste de mesa. |
| **Ferramenta a ser utilizada** | Visual Studio, com o projeto `Treino_EstrelasDaFase` copiado para `LOG\Aula07`, em dupla. |
| **O que esperar do aluno** | A dupla para o programa, preenche a tabela da seta amarela, corrige a ordem e mostra os 8 casos certos. |

**Como conduzir:** faça **junto**, no projetor. Um aluno da dupla mexe no mouse; o outro anota. Na correção, eles trocam.

1. **Parar (5 min · slide 35).** Todos marcam o ponto na linha 9 e apertam **F5** (o botão verde). O console abre: digite **950** e Enter. O Visual Studio volta para a frente, com a seta amarela na linha 9:

![O programa parado na linha 9, com a janela Locais](../../Ferramentas/img/vs_15_parado_no_ponto.png)

- Aponte o `→ true` ao lado do `if`: o Visual Studio já mostra a resposta da pergunta.
- Clique na aba **Locais**, embaixo: `pontos` vale 950 e `estrelas` vale 0. A variável `args` aparece sempre: ignore.

2. **Avançar (7 min · slide 36).** Aperte **Pular método** (F10) uma vez e espere a turma. A seta vai para a linha 10 (a chave). De novo: linha 11. Pergunte: "a seta está na linha 11. `estrelas` já vale 1?". Não: a seta mostra a linha que **vai** ser executada.

![Pular método: a seta na linha 11](../../Ferramentas/img/vs_16_pular_metodo.png)

Mais duas vezes: linha 12, depois linha 22, com `estrelas` valendo 1. A seta pulou os dois `else if`:

![Depois da decisão: a seta na linha 22 e estrelas valendo 1](../../Ferramentas/img/vs_17_depois_da_decisao.png)

Pergunte: "é o mesmo caminho da AT03?". Sim.

3. **Parar e corrigir (8 min · slide 37).** **Parar Depuração** (Shift+F5). Agora sim, corrija a pergunta 4 da AT03 com a turma: a ordem certa é 900, 600, 300. As duplas corrigem, salvam e executam os 8 casos. Respostas no Gabarito, seção 4.

> **Erros que vão aparecer:**
>
> - o programa **não para**: foi executado com Ctrl+F5 (Iniciar Sem Depurar) ou ainda espera a digitação no console. Procure a janela do console na barra de tarefas;
> - o aluno **fecha o console** com o programa parado: o programa termina, e a janela Saída mostra o código 3221225786 (0xc000013a) (teste real). Peça F5 de novo;
> - o aluno começa a editar o código com o programa parado: peça que pare com Shift+F5, salve e inicie de novo, para testar desde o começo.

### E6 — A SA2 hoje (75 min · slides 38 a 45)

1. **Três faixas e a recusa (3 min · slide 38).** Leia a regra completa da LOG-SA2, seção 9, e a ficha didática do sensor (0 a 150 °C; 0 a 50 mm/s). Diga as três etapas de hoje (4, 5 e 6). Lembre: os limites são didáticos, não são norma técnica (LOG-SA2, seção 17).
2. **Recusar primeiro (2 min · slide 39).** Conte o teste real: com a recusa no fim, 500 °C dá CRÍTICO. Pergunte: "por que a recusa vem antes de tudo?".

#### Atividade 5 — Desafio da SA2: três faixas, recusa, teste de mesa e defeito (AT05 · 70 min · slides 40 a 45)

| Item | Nesta atividade |
|---|---|
| **O que vai ser ensinado** | Implementar a decisão encadeada com a recusa, conferir com o teste de mesa nos limites, atualizar o fluxograma e achar o defeito da versão antiga com o depurador, com um commit por etapa. |
| **Ferramenta a ser utilizada** | Visual Studio; Terminal (`git status`, `add`, `commit`, `log`); draw.io; caderno. |
| **O que esperar do aluno** | C1 a C7: as três faixas e a recusa certas; a tabela T1 a T10; o fluxograma com 3 losangos; o relato do defeito; 8 commits. |

**Como conduzir:** individual. Quem travar recebe a AT07 (o roteiro com as telas). Confira C1 a C7 quando o aluno chamar (cerca de 2 min). Avise o tempo de cada parte no quadro: A até 25 min, B até 40, C até 55, D até 70.

**Parte A — o programa (25 min · slide 41).**

1. O aluno abre a solução da SA1 e confere que `SA2_AlertaP07` está em negrito (Guia do Visual Studio, seção 13).
2. **Passo 1:** troca o `else` do NÃO CRÍTICO pelo `else if` da ATENÇÃO e o `else` NORMAL. Testa as leituras 1, 2, 6 e 7. No Terminal: `git status`, `git add .` e `git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"`. A tela esperada:

![O commit das três faixas](../../Ferramentas/img/git_18_commit_tres_faixas.png)

3. **Passo 2:** coloca a recusa **antes** do CRÍTICO. Testa -300, 500, -4 e 0 e 0. No Terminal: `git add .` e `git commit -m "Recusa leituras fora da faixa do sensor"`:

![O commit da recusa](../../Ferramentas/img/git_19_commit_recusa.png)

> Na conferência, peça T7 (72,0 e 11,0) e T9 (150,0 e 50,0). As duas devem dar CRÍTICO. Se T9 der inválida, o aluno usou `<=` e `>=` na recusa (Critérios, casos de dúvida).

**Parte B — o teste de mesa (15 min · slide 42).** No papel. Insista: a coluna "Faixa à mão" é preenchida **antes** de executar. Quem já executou tudo antes faz T6 e T10 à mão na sua frente (Critérios, caso de dúvida). Circule perguntando: "qual foi a primeira pergunta que deu Sim?".

**Parte C — o fluxograma (15 min · slide 43).** O aluno abre `SA2_Fluxograma_P07.drawio` (o da Aula 6) e acrescenta os dois losangos novos, seguindo o Guia do draw.io, seção 13:

![Losangos em cascata no draw.io](../../Ferramentas/img/drawio_20_losangos_em_cascata.png)

Se o aluno não lembrar como ficou o arquivo da Aula 6, esta é a tela de partida (o fluxograma da faixa CRÍTICO):

![O fluxograma da P-07 no fim da Aula 6](img/tutorial_02_p07_fim_da_aula6.png)

Salva com o mesmo nome e faz o commit. A tela esperada, com os 8 commits:

![O commit do fluxograma e o histórico com 8 commits](../../Ferramentas/img/git_20_commit_fluxograma_e_historico.png)

A solução está no Gabarito, seção 5 (Parte C).

**Parte D — o defeito da versão antiga (15 min · slide 44).**

1. O aluno copia `SA2_VersaoAntiga_P07` para `LOG\Aula07` (**não** para o repositório) e abre o projeto.
2. Executa T1 a T7 e compara com a Parte B. Só T7 não confere (saída real: ATENÇÃO).
3. Marca o ponto de interrupção na linha 15, inicia com F5 e digita 72,0 e 11,0. A tela de partida, sem os valores, está na AT07 (`../img/vs_p07_ponto_de_interrupcao.png`).
4. Na janela Locais, compara cada variável `bool` com a regra. A tela que o aluno deve encontrar (**só o docente**; não mostre no projetor):

![A versão antiga parada na linha 15: vibracaoCritica false com vibração 11](Gabaritos/img/vs_p07_locais_defeito.png)

5. Corrige a linha 11 (`>=`), executa T7 de novo (CRÍTICO) e preenche o relato.

> Não aponte a linha. Perguntas que ajudam, nesta ordem: "qual leitura não confere?"; "na janela Locais, qual variável deveria ser `true`?"; "em que linha ela recebe o valor?".

**Como conferir (slide 45):** lista C1 a C7 e casos de dúvida nos Critérios, seção 2.

### E7 — Fechamento (25 min · slides 46 a 50)

1. **Correção do teste de mesa (8 min · slide 46).** Monte a tabela T1 a T10 no quadro, com a turma ditando. Os alunos corrigem a própria folha com **outra cor**, sem apagar. Destaque T2, T4, T5 e T7 (os limites), T9 (limite do sensor: válida) e T10. Respostas nas anotações do slide e no Gabarito, seção 5.
2. **O defeito (5 min · slide 47).** Peça a um aluno que conte o relato: a leitura, a variável, a linha, a causa. Mostre no projetor a versão antiga parada na linha 15 com T7 (agora pode). Ligue com a Aula 6: é o mesmo cuidado do `>=` no limite.
3. **Conferência do repositório (5 min · slide 48).** Todos digitam `git log --oneline` e `git status`. Peça que levante a mão quem tem 8 commits e `working tree clean`. Lembre o critério da Aula 8: pelo menos 4 commits com mensagens que descrevem a mudança (LOG-SA2-CR05).
4. **Semáforo (4 min · slide 49).** Cada aluno marca as cinco frases. Recolha o semáforo, a folha da Parte B e o relato.
5. **Próxima aula (3 min · slide 50).** Na Aula 8: a entrega da SA2. O docente vai testar o programa de cada aluno com uma bateria de casos. Peça que guardem a pasta `LOG` como foi combinado: o repositório é a entrega.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O programa não para no ponto de interrupção | Executado com **Iniciar Sem Depurar** (Ctrl+F5), ou o programa ainda espera a digitação | Usar o botão verde (F5) e digitar os valores no console |
| O console não aparece | A janela abriu atrás do Visual Studio | Clicar no ícone do console na barra de tarefas |
| A janela Locais não aparece | Outra aba está na frente (Automáticos ou Inspeção 1) ou a janela foi fechada | Clicar na aba **Locais**; se ela sumiu, menu **Depurar** > **Janelas**, com o programa parado |
| O programa terminou com o código 3221225786 (0xc000013a) | O console foi fechado com o programa parado | Iniciar de novo com F5; encerrar com **Parar Depuração** |
| O botão verde roda outro projeto | O projeto de inicialização é outro | Escolher o projeto na lista da barra (Guia do Visual Studio, seção 13) |
| A versão antiga apareceu no `git status` | Foi copiada para dentro do repositório | Mover a pasta para `LOG\Aula07` pelo Explorador de Arquivos, **antes** do `git add` |
| `FormatException` ao digitar a temperatura | Digitou letra ou deixou vazio | Executar de novo e digitar o número. As letras não são tratadas nesta aula |
| Uma leitura dá uma faixa que não faz sentido | Digitada com ponto: o computador em português lê `84.9` como 849 (teste real da Aula 6) | Digitar com vírgula (Material Teórico da Aula 6, seção 10) |
| O draw.io abre o arquivo da Aula 6 vazio | Abriu outro arquivo com o mesmo nome (por exemplo, em Downloads) | Abrir o `SA2_Fluxograma_P07.drawio` da pasta da solução (Guia do draw.io, seção 8) |
| O aluno não tem os 5 commits da Aula 6 | Faltou à Aula 6 ou não terminou a AT05 | AT07 da Aula 6 no início da E6; o que faltar da AT05 de hoje vai para o início da Aula 8 |

---

## 5. Registro depois da aula

- Preencha o registro da aula (Critérios, seção 8), sem notas.
- Leia as folhas da Parte B e os relatos recolhidos. Separe quem tem menos de 8 linhas certas na Parte B: essas pessoas fazem a correção comentada do teste de mesa em duplas no início da Aula 8 (LOG-SA2, seção 18).
- Anote:
    - as rodadas da AT01 com mais erros;
    - a frase do semáforo com mais vermelhos (a Aula 8 começa por ela);
    - quem não chegou aos 8 commits;
    - as observações de LOG-CS02 (Critérios, seção 4).
- Guarde as folhas: elas voltam ao aluno na Aula 8, como evidências da SA2.
