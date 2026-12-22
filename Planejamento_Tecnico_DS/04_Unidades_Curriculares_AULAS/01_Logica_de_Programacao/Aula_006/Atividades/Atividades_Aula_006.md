# Aula 6 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapas 2 a 4)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula06` e salve nela os projetos e fluxogramas de treino de hoje. O trabalho da SA2 vai para o repositório da SA1, em `LOG\Aula04\SA1_FechamentoTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Jogo: verdadeiro ou falso? | Equipes de 4, com cartões | 18 min | E2 |
| AT02 | Prática guiada: o bônus do artilheiro | Individual, no Visual Studio, junto com o docente | 25 min | E3 |
| AT03 | O fluxograma do bônus do artilheiro | Individual, no draw.io | 20 min | E4 |
| AT04 | Fim da partida de basquete 3x3: caça aos erros | Dupla, no Visual Studio | 18 min | E4 |
| AT05 | **Desafio da SA2:** CRÍTICO ou não | Individual, no caderno, no draw.io, no Terminal e no Visual Studio | 53 min (45 na E5 e 8 de correção, na E6) | E5 |
| AT06 | Complementar: quando a prensa está NORMAL? | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 45 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_BarraDeEnergia`, `Exemplo_PassaDeFase` e `Exemplo_CartoesFutsal`: exemplos resolvidos do Material Teórico;
    - `AT02_BonusArtilheiro`: o ponto de partida da AT02;
    - `AT04_FimDePartida`: o programa com 2 erros da AT04;
    - `SA2_ponto_de_partida.txt`: o começo do programa da SA2 (AT05, Parte C);
- pasta `Atividades/drawio`:
    - `Legenda_Simbolos_com_Decisao.drawio`: os símbolos, para copiar e colar;
    - `Exemplo_BarraDeEnergia.drawio`, `Exemplo_PassaDeFase.drawio` e `Exemplo_CartoesFutsal.drawio`: os fluxogramas dos exemplos;
    - `AT03_BonusArtilheiro_inicio.drawio` e `AT05_P07_inicio.drawio`: os arquivos iniciais da AT03 e da AT05.

Guias das ferramentas (pasta `../../Ferramentas`):

- draw.io: seção 12 (o losango e as saídas Sim e Não);
- Visual Studio: seção 10 (abrir um projeto pronto) e seção 13 (dois projetos na mesma solução);
- Git: seção 17 (um projeto novo na mesma solução).

**Como copiar um projeto pronto:** no Explorador de Arquivos, copie a **pasta inteira** e cole em `LOG\Aula06`.

---

## AT01 — Jogo: verdadeiro ou falso?

- **Contextualização:** num jogo, o computador está sempre fazendo perguntas: o jogador ainda tem vidas? Juntou moedas suficientes? Hoje, a sua equipe vai responder às perguntas antes do computador.
- **Objetivo:** dizer se uma condição com operadores relacionais e lógicos é verdadeira ou falsa, e escolher entre E e OU a partir de uma regra escrita em português.
- **Tempo estimado:** 18 min (2 para as regras, 10 rodadas de cerca de 1 min, 3 da rodada bônus e 3 de fechamento).
- **Recursos:** os cartões **V**, **F**, **E** e **OU** (última página deste caderno), um jogo por equipe; os slides das rodadas; o placar no quadro; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 3.3.3 Lógicos (PC p. 29). Os operadores relacionais entram como apoio a 3.4 Condicionais (LOG-SA2, seção 17).
- **Capacidades desenvolvidas:** LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação da E2 (operadores relacionais, lógicos e tabela-verdade).
- **Entregáveis:** a tabela de respostas da equipe, abaixo.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe acerta pelo menos 8 das 10 rodadas e explica o porquê quando o docente pede.
- **Evidências esperadas:** as respostas da equipe; as explicações na conferência de cada rodada.

**Regras do jogo.**

1. Formem equipes de 4. Cada equipe recorta um jogo de cartões (**V**, **F**, **E**, **OU**).
2. Em cada rodada, o slide mostra o valor das variáveis e uma condição em C#.
3. A equipe tem **30 segundos** para conversar. Ao sinal do docente, todas as equipes levantam **ao mesmo tempo** o cartão V ou F.
4. Cada acerto vale **1 ponto** no placar do quadro. O docente pede a uma equipe que explique a resposta.
5. Na **rodada bônus**, o slide mostra uma regra em português com uma lacuna. A equipe levanta o cartão **E** ou **OU**. Cada acerto vale 1 ponto.
6. Empate no fim: o docente faz uma pergunta de desempate, e vence a equipe que explicar primeiro e certo.

**Tabela de respostas da equipe.** Equipe: ______________________________

| Rodada | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Bônus A | Bônus B | Bônus C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Resposta (V/F ou E/OU) | | | | | | | | | | | | | |
| Acertou? | | | | | | | | | | | | | |

---

## AT02 — Prática guiada: o bônus do artilheiro

- **Contextualização:** no campeonato de futsal da escola (fictício), o jogador ganha um bônus de +10 pontos no ranking quando fez pelo menos 3 gols **ou** deu pelo menos 2 assistências na partida.
- **Objetivo:** escrever uma decisão simples (`if`) e transformá-la numa decisão composta (`if/else`) com duas condições ligadas por `||`, testando cada passo.
- **Tempo estimado:** 25 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT02_BonusArtilheiro`; Guia do Visual Studio, seção 10; Material Teórico, seções 5 a 8.
- **Conhecimentos envolvidos:** 1.2.2 Seleção; 3.3.3 Lógicos; 3.4 Condicionais; 3.4.1 Simples; 3.4.2 Composta (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29); LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29).
- **Requisitos:** pasta `LOG\Aula06` criada; projeto `AT02_BonusArtilheiro` copiado para ela.
- **Entregáveis:** o projeto `LOG\Aula06\AT02_BonusArtilheiro` com a decisão do passo 3; a tabela de testes preenchida.
- **Critérios de avaliação:** formativa, sem nota. O programa compila sem erros e dá o resultado certo nos 5 casos da tabela.
- **Evidências esperadas:** o programa executando na tela; a tabela preenchida.

**Enunciado.** Abra o projeto `LOG\Aula06\AT02_BonusArtilheiro` (Guia do Visual Studio, seção 10). O programa já lê os gols e as assistências. Execute uma vez com **3** gols e **0** assistências: aparece só "Fim da partida.". Agora escreva a decisão no lugar do comentário `// Escreva a decisão aqui (passos 1 a 3 do caderno).`, em três passos.

**Passo 1 — Decisão simples.** Escreva:

```csharp
if (gols >= 3)
{
    Console.WriteLine("Bônus do artilheiro: +10 pontos no ranking!");
}
```

Execute com **3 gols e 0 assistências** (o bônus aparece) e com **1 gol e 2 assistências** (o bônus **não** aparece, mas pela regra deveria).

**Passo 2 — A segunda condição.** Troque a primeira linha por:

```csharp
if (gols >= 3 || assistencias >= 2)
```

Execute de novo com **1 gol e 2 assistências**: agora o bônus aparece. Execute com **2 gols e 1 assistência**: não aparece nada sobre o bônus.

**Passo 3 — O caminho do "senão".** Logo depois da chave `}` do `if`, escreva:

```csharp
else
{
    Console.WriteLine("Sem bônus nesta partida.");
}
```

Execute os 5 casos e preencha a tabela.

| Caso | Gols | Assistências | `gols >= 3` | `assistencias >= 2` | Mensagem que apareceu |
|---|---|---|---|---|---|
| 1 | 3 | 0 | | | |
| 2 | 1 | 2 | | | |
| 3 | 2 | 1 | | | |
| 4 | 0 | 0 | | | |
| 5 | 4 | 3 | | | |

**Pergunta.** Em qual caso a mensagem "Fim da partida." **não** aparece? Por quê? ____________________________

---

## AT03 — O fluxograma do bônus do artilheiro

- **Contextualização:** antes de mudar um programa, a equipe confere o fluxograma. Ele precisa mostrar as mesmas perguntas, na mesma ordem do código.
- **Objetivo:** representar a decisão composta do programa da AT02 num fluxograma, com o losango e as duas saídas rotuladas.
- **Tempo estimado:** 20 min.
- **Recursos:** navegador com o draw.io (`https://app.diagrams.net`); arquivo `AT03_BonusArtilheiro_inicio.drawio`; o código da AT02; Guia do draw.io, seções 2 a 7 e 12; Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 1.3 Fluxogramas; 3.4.2 Composta (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29).
- **Requisitos:** a AT02 terminada (o código serve de guia).
- **Entregáveis:** o arquivo `LOG\Aula06\AT03_BonusArtilheiro.drawio`.
- **Critérios de avaliação:** formativa, sem nota. Lista F1 a F4: (F1) Início e Fim no oval; (F2) leituras e mensagens no paralelogramo; (F3) losango com a pergunta e as duas saídas rotuladas **Sim** e **Não**; (F4) mesma ordem do código, com os dois caminhos chegando a "Fim da partida.".
- **Evidências esperadas:** o arquivo salvo; o fluxograma aberto na tela, conferido pelo docente.

**Enunciado.**

1. Copie `AT03_BonusArtilheiro_inicio.drawio` para `LOG\Aula06` e abra-o no draw.io (Guia do draw.io, seção 8). O arquivo já tem o Início, o Fim e, à direita, os símbolos para copiar.
2. Desenhe o fluxograma do programa da AT02, **na ordem do código**:
    - o título do campeonato;
    - a leitura dos gols e a das assistências;
    - o losango com a pergunta do `if`;
    - a mensagem do caminho **Sim** e a do caminho **Não**;
    - a mensagem "Fim da partida.", onde os dois caminhos se juntam.
3. Escreva **Sim** e **Não** nas setas que saem do losango (Guia do draw.io, seção 12).
4. Salve como `AT03_BonusArtilheiro.drawio`, em `LOG\Aula06` (Guia do draw.io, seção 7).
5. Confira com a lista F1 a F4 e chame o docente.

---

## AT04 — Fim da partida de basquete 3x3: caça aos erros

- **Contextualização:** um colega fez o programa que avisa o fim de uma partida de basquete 3x3. Regra do exercício (simplificada): a partida termina quando o tempo chega a **10 minutos** **ou** quando um time chega a **21 pontos**. Nos testes, o placar não avisa o fim do jogo quando deveria.
- **Objetivo:** encontrar e corrigir erros de operador lógico e de operador relacional numa condição, usando casos de teste com valores-limite.
- **Tempo estimado:** 18 min (13 em dupla e 5 de correção).
- **Recursos:** computador; Visual Studio; projeto `AT04_FimDePartida`; Material Teórico, seções 2 a 4 e 13.
- **Conhecimentos envolvidos:** 3.3.3 Lógicos; 3.4.2 Composta (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29); LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29). Capacidade socioemocional observada, sem nível nesta aula: LOG-CS02 — Demonstrar pensamento analítico (PC p. 30).
- **Requisitos:** a AT02 terminada.
- **Entregáveis:** o projeto corrigido; a tabela preenchida; as respostas das perguntas.
- **Critérios de avaliação:** formativa, sem nota. A dupla encontra os 2 erros, corrige e mostra os 5 casos certos.
- **Evidências esperadas:** a tabela antes e depois da correção; o programa corrigido na tela.

**Enunciado.** Copie `AT04_FimDePartida` para `LOG\Aula06` e abra-o. **Não mude o código ainda.**

1. Preencha a coluna "Deveria aparecer", só pela regra.
2. Execute os 5 casos e preencha "Apareceu".

| Caso | Minutos | Pontos | Deveria aparecer | Apareceu (antes) | Apareceu (depois da correção) |
|---|---|---|---|---|---|
| 1 | 10 | 15 | | | |
| 2 | 7 | 21 | | | |
| 3 | 10 | 21 | | | |
| 4 | 5 | 12 | | | |
| 5 | 10 | 22 | | | |

3. A condição do `if` tem **2 erros**. Escreva cada um e a correção:
    - Erro 1: ______________________ Correção: ______________________
    - Erro 2: ______________________ Correção: ______________________
4. Corrija o código e execute os 5 casos de novo (última coluna).
5. Qual caso mostrou cada erro? ______________________________________

---

## AT05 — Desafio da SA2: CRÍTICO ou não

- **Contextualização:** a manutenção da Metalúrgica Horizonte quer, primeiro, um programa que diga se uma leitura da prensa P-07 é **CRÍTICA**: é a faixa que manda parar a máquina. A regra está na LOG-SA2, seção 9: CRÍTICO quando a temperatura é maior ou igual a 85 °C **ou** a vibração é maior ou igual a 11 mm/s. Os limites são didáticos, não são norma técnica.
- **Objetivo:** decompor a regra da faixa CRÍTICO em duas condições, montar a tabela-verdade, desenhar o fluxograma com decisão e implementar o `if/else` em C#, versionando cada etapa no repositório da SA1.
- **Tempo estimado:** 53 min (Parte A 10, Parte B 15, Parte C 20 e 8 de correção na E6).
- **Recursos:** este caderno; o draw.io e o arquivo `AT05_P07_inicio.drawio`; o Terminal; o Visual Studio; o arquivo `SA2_ponto_de_partida.txt`; o repositório `LOG\Aula04\SA1_FechamentoTurno`; Material Teórico, seções 10 a 12; Guias do draw.io (seção 12), do Visual Studio (seção 13) e do Git (seção 17).
- **Conhecimentos envolvidos:** 1.2.2 Seleção; 1.3 Fluxogramas; 3.3.3 Lógicos; 3.4 Condicionais; 3.4.2 Composta (PC p. 29). Também os comandos `status`, `add`, `commit` e `log` (6.2.2, 6.2.3, 6.2.5 e 6.2.6, PC p. 30), vistos na Aula 5.
- **Capacidades desenvolvidas:** LOG-CB02 — Utilizar tomada de decisão para elaboração do algoritmo; LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas; LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição; LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões (PC p. 29). Capacidade socioemocional observada, sem nível nesta aula: LOG-CS02 — Demonstrar pensamento analítico (PC p. 30).
- **Requisitos:** o repositório da SA1 com os 3 commits da Aula 5 (lista R1 a R6 atendida); as AT02 e AT03 terminadas.
- **Entregáveis:**
    - Parte A no caderno;
    - no repositório da SA1: o arquivo `SA2_Fluxograma_P07.drawio` e o projeto `SA2_AlertaP07`, cada um com o seu commit;
    - a tabela de testes da Parte C.
- **Critérios de avaliação:** formativa, sem nota; o resultado da SA2 é registrado na Aula 8. Lista S1 a S6 (Critérios e Instrumentos da Aula 6, seção 2):
    - (S1) a tabela-verdade tem as 4 linhas certas;
    - (S2) o fluxograma tem o losango com a pergunta e as saídas Sim e Não, na ordem do código;
    - (S3) o fluxograma está no repositório, com um commit;
    - (S4) o projeto `SA2_AlertaP07` está na solução e compila;
    - (S5) o `if/else` usa `||` e `>=` e classifica certo as leituras de teste;
    - (S6) `git log --oneline` mostra 5 commits com mensagens que descrevem a mudança, e `git status` mostra `working tree clean`.
- **Evidências esperadas:** a ficha da Parte A; o `git log --oneline` e o programa executando, conferidos pelo docente.

### Parte A — A tabela-verdade da faixa CRÍTICO (10 min, no caderno)

A regra da faixa CRÍTICO tem duas condições:

- **A** = a temperatura é maior ou igual a 85 °C;
- **B** = a vibração é maior ou igual a 11 mm/s.

1. Qual operador liga A e B? ( ) E ( ) OU. Por quê? _______________________________________

2. Complete a tabela. Na última coluna, escreva o número de **uma** leitura da Aula 5 (tabela abaixo) que cai em cada linha.

| A (temp. ≥ 85) | B (vibr. ≥ 11) | A OU B | Faixa | Leitura da Aula 5 |
|---|---|---|---|---|
| V | V | | | |
| V | F | | | |
| F | V | | | |
| F | F | | | |

As leituras da Aula 5:

| Leitura | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Temperatura (°C) | 65,0 | 70,0 | 69,9 | 84,9 | 85,0 | 60,0 | 72,0 | 90,0 | 55,0 | 86,0 |
| Vibração (mm/s) | 4,2 | 3,0 | 6,9 | 6,5 | 2,0 | 7,0 | 11,0 | 12,5 | 10,9 | 8,0 |

3. Se o programa usasse **E** (`&&`) no lugar de OU, quais dessas 10 leituras deixariam de ser CRÍTICAS? Isso seria bom ou ruim para a prensa? ___________________________

### Parte B — O fluxograma, no repositório (15 min)

1. Abra `AT05_P07_inicio.drawio` no draw.io.
2. Desenhe, na ordem: mostrar o cabeçalho da P-07; ler a temperatura do óleo; ler a vibração; o **losango** com a pergunta da faixa CRÍTICO; as duas mensagens ("Faixa: CRÍTICO" e "Faixa: NÃO CRÍTICO"), com as saídas **Sim** e **Não**; o Fim.
3. Salve com o nome **`SA2_Fluxograma_P07.drawio`** na **pasta da solução** da SA1: `LOG\Aula04\SA1_FechamentoTurno` (a pasta do arquivo `.slnx`).
4. No Terminal, nessa pasta (Guia do Git, seção 1), grave a versão:

```text
git status
git add SA2_Fluxograma_P07.drawio
git commit -m "Fluxograma da faixa CRÍTICO da P-07"
```

No `git status`, o arquivo aparece em vermelho, em `Untracked files`, antes do `git add`.

### Parte C — O programa, no repositório (20 min)

1. **Feche o Visual Studio**, se ele estiver com a solução da SA1 aberta.
2. No Terminal, na mesma pasta, crie o projeto e coloque-o na solução (Guia do Git, seção 17):

```text
dotnet new console -n SA2_AlertaP07
dotnet sln add SA2_AlertaP07
git status
```

O `git status` mostra `SA1_FechamentoTurno.slnx` como `modified` e a pasta `SA2_AlertaP07/` em `Untracked files`.

3. Abra a solução no Visual Studio (o arquivo `SA1_FechamentoTurno.slnx`). No Gerenciador de Soluções, abra `SA2_AlertaP07` > `Program.cs`.
4. Apague as duas linhas do modelo. Cole no lugar todo o conteúdo de `SA2_ponto_de_partida.txt` (abra-o no Bloco de Notas, `Ctrl+A`, `Ctrl+C`).
5. No lugar do comentário `// Escreva aqui a decisão: CRÍTICO ou NÃO CRÍTICO (AT05, Parte C).`, escreva o `if/else`:
    - se a leitura for CRÍTICA, o programa mostra `Faixa: CRÍTICO`;
    - senão, mostra `Faixa: NÃO CRÍTICO`.
6. Escolha `SA2_AlertaP07` como projeto de inicialização, na lista da barra de ferramentas (Guia do Visual Studio, seção 13).
7. Execute as leituras da tabela. **Digite com vírgula** (`85,0`), não com ponto.

| Leitura | Temperatura | Vibração | Faixa esperada | Apareceu |
|---|---|---|---|---|
| 4 | 84,9 | 6,5 | | |
| 5 | 85,0 | 2,0 | | |
| 6 | 60,0 | 7,0 | | |
| 7 | 72,0 | 11,0 | | |
| 8 | 90,0 | 12,5 | | |

8. Salve tudo (`Ctrl+Shift+S`) e, no Terminal, grave a versão:

```text
git add .
git status
git commit -m "Classifica a leitura da P-07 em CRÍTICO ou não"
git log --oneline
```

O `git log --oneline` deve mostrar **5 commits**: os 3 da Aula 5 e os 2 de hoje. Chame o docente para conferir.

---

## AT06 — Complementar: quando a prensa está NORMAL?

- **Contextualização:** a manutenção também quer saber quando a P-07 está NORMAL: nenhum sensor chegou ao limite de ATENÇÃO (70 °C e 7 mm/s, LOG-SA2, seção 9).
- **Objetivo:** escrever a condição da faixa NORMAL com `&&` e comparar com a condição da faixa CRÍTICO, que usa `||`.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio ou Terminal; Material Teórico, seções 3, 4 e 10.
- **Conhecimentos envolvidos:** 3.3.3 Lógicos; 3.4.2 Composta (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula06\AT06_PrensaNormal`; a resposta da pergunta.
- **Critérios de avaliação:** formativa, sem nota. O programa mostra NORMAL só nas leituras 1 e 3.
- **Evidências esperadas:** o programa executando as 10 leituras.

**Enunciado.**

1. Crie o projeto `AT06_PrensaNormal` em `LOG\Aula06`: pelo Visual Studio (Guia do Visual Studio, seções 2 a 5) ou, no Terminal, com `dotnet new console -n AT06_PrensaNormal`. **Não** crie esse projeto no repositório da SA1: ele é só um treino.
2. Faça o programa ler a temperatura e a vibração (como no ponto de partida da SA2) e mostrar `NORMAL` quando a temperatura é **menor que 70** e a vibração é **menor que 7**. Senão, mostre `Não está NORMAL: ATENÇÃO ou CRÍTICO (as duas faixas entram na Aula 7).`.
3. Teste as 10 leituras da Aula 5.
4. **Pergunta:** por que a faixa NORMAL usa `&&`, e a faixa CRÍTICO usa `||`? ______________________

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas abaixo são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05: o fluxograma e o programa da faixa CRÍTICO no repositório da SA1, com um commit cada.
- **Tempo estimado:** 45 min, no lugar das Partes B e C da AT05 (a Parte A é a mesma).
- **Recursos:** as telas abaixo; os mesmos arquivos da AT05.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (S1 a S6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Confira o repositório.** No Terminal, na pasta `LOG\Aula04\SA1_FechamentoTurno`, digite `git log --oneline` e `git status`. Você deve ver os 3 commits da Aula 5 e `working tree clean`:

![git log e git status antes da SA2](../../Ferramentas/img/git_13_sa1_antes_da_sa2.png)

Se aparecer algo diferente, chame o docente antes de continuar.

**Passo 2 — O fluxograma.** No draw.io, siga a seção 12 do Guia do draw.io para pôr o losango, escrever a pergunta e rotular as setas. Salve como `SA2_Fluxograma_P07.drawio` na pasta da solução. No Terminal: `git status`, `git add SA2_Fluxograma_P07.drawio` e `git commit -m "Fluxograma da faixa CRÍTICO da P-07"`:

![O fluxograma entra no repositório com um commit](../../Ferramentas/img/git_14_commit_do_fluxograma.png)

**Passo 3 — O projeto novo.** Feche o Visual Studio. No Terminal: `dotnet new console -n SA2_AlertaP07`, `dotnet sln add SA2_AlertaP07` e `git status`:

![O projeto SA2_AlertaP07 criado e colocado na solução](../../Ferramentas/img/git_15_projeto_novo_na_solucao.png)

**Passo 4 — O código.** Abra a solução, abra `SA2_AlertaP07` > `Program.cs`, apague as duas linhas, cole o ponto de partida e escreva o `if/else` no lugar do comentário. A condição é a da Parte A: **temperatura maior ou igual a 85 OU vibração maior ou igual a 11**.

**Passo 5 — O projeto de inicialização.** Na barra de ferramentas, clique na setinha ao lado do nome do projeto e escolha `SA2_AlertaP07`:

![A lista do projeto de inicialização](../../Ferramentas/img/vs_11_lista_projeto_de_inicializacao.png)

O nome `SA2_AlertaP07` aparece na barra e em negrito no Gerenciador de Soluções:

![SA2_AlertaP07 como projeto de inicialização](../../Ferramentas/img/vs_12_projeto_de_inicializacao.png)

**Passo 6 — Teste e grave.** Execute as leituras da tabela da Parte C, digitando com vírgula. Depois, no Terminal: `git add .`, `git status`, `git commit -m "Classifica a leitura da P-07 em CRÍTICO ou não"` e `git log --oneline`:

![O commit do código e o histórico com 5 commits](../../Ferramentas/img/git_16_commit_do_codigo_sa2.png)

---

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei escrever uma condição com `>=`, `<=`, `==` e `!=`. | | | |
| 2. Sei escolher entre `&&` (E) e `\|\|` (OU) lendo a regra. | | | |
| 3. Sei escrever um `if/else`, com as chaves no lugar certo. | | | |
| 4. Sei desenhar a decisão no fluxograma, com Sim e Não. | | | |
| 5. Meu repositório tem 5 commits, e o programa da P-07 diz CRÍTICO ou NÃO CRÍTICO. | | | |

Nome: ______________________________

---

## Cartões da AT01 (recorte: um jogo por equipe)

![Cartões V, F, E e OU para recortar](img/cartoes_at01.png)
