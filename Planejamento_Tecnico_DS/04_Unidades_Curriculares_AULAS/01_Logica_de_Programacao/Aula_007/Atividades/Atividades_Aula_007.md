# Aula 7 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapas 4 a 6)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula07` e salve nela os projetos de treino de hoje. O trabalho da SA2 continua no repositório da SA1, em `LOG\Aula04\SA1_FechamentoTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Jogo: qual caminho? | Equipes de 4, com os dedos | 15 min | E2 |
| AT02 | Prática guiada: o nível do jogador | Individual, no Visual Studio, junto com o docente | 25 min | E3 |
| AT03 | Teste de mesa: as estrelas da fase | Individual, no papel | 15 min | E4 |
| AT04 | O depurador nas estrelas da fase | Dupla, no Visual Studio, junto com o docente | 20 min | E5 |
| AT05 | **Desafio da SA2:** três faixas, recusa, teste de mesa e o defeito da versão antiga | Individual, no Visual Studio, no caderno, no draw.io e no Terminal | 78 min (70 na E6 e 8 de correção, na E7) | E6 |
| AT06 | Complementar: o nível do jogador com recusa | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 70 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_BarraCompleta` e `Exemplo_ResultadoDaPartida`: exemplos resolvidos do Material Teórico;
    - `AT02_NivelDoJogador`: o ponto de partida da AT02;
    - `Treino_EstrelasDaFase`: o programa com defeito da AT03 e da AT04;
    - `SA2_VersaoAntiga_P07`: a versão antiga do programa da P-07 (AT05, Parte D);
- pasta `Atividades/drawio`: `Exemplo_BarraCompleta.drawio` e `Exemplo_ResultadoDaPartida.drawio`, os fluxogramas dos exemplos.

Guias das ferramentas (pasta `../../Ferramentas`):

- draw.io: seção 13 (losangos em cascata);
- Visual Studio: seção 10 (abrir um projeto pronto), seção 13 (o projeto de inicialização) e seção 14 (o depurador);
- Git: seção 18 (os commits da Aula 7).

**Como copiar um projeto pronto:** no Explorador de Arquivos, copie a **pasta inteira** e cole em `LOG\Aula07`.

---

## AT01 — Jogo: qual caminho?

- **Contextualização:** num jogo, o computador escolhe a mensagem certa entre várias, fazendo perguntas em ordem. Hoje, a sua equipe vai dizer qual mensagem aparece antes do computador.
- **Objetivo:** seguir uma decisão encadeada (`if`, `else if`, `else`) e dizer qual caminho o programa faz, inclusive nos valores-limite e com as perguntas na ordem trocada.
- **Tempo estimado:** 15 min (2 para as regras, 10 rodadas de cerca de 1 min e 3 da pergunta bônus e do fechamento).
- **Recursos:** os slides das rodadas; os programas abaixo; o placar no quadro; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 3.4.3 Encadeada (PC p. 29). Os operadores relacionais entram como apoio a 3.4 Condicionais (LOG-SA2, seção 17).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29).
- **Requisitos:** ter acompanhado a explicação da E2 (`else if`, a ordem das perguntas e os losangos em cascata).
- **Entregáveis:** a tabela de respostas da equipe, abaixo.
- **Critérios de avaliação:** formativa, sem nota. O placar é só do jogo. A equipe acerta pelo menos 8 das 10 rodadas e diz quais perguntas o programa fez quando o docente pede.
- **Evidências esperadas:** as respostas da equipe; as explicações na conferência de cada rodada.

**Regras do jogo.**

1. Formem equipes de 4.
2. Em cada rodada, o slide mostra um dos programas abaixo e o valor digitado. Os caminhos estão numerados: **1**, **2** e **3**.
3. A equipe tem **20 segundos** para conversar. Ao sinal do docente, todas as equipes levantam **ao mesmo tempo** a mão com **1, 2 ou 3 dedos**: o número do caminho que o programa executa.
4. Cada acerto vale **1 ponto** no placar do quadro. O docente pede a uma equipe que diga quais perguntas o programa fez, em ordem.
5. Na **pergunta bônus**, a equipe escreve a resposta na tabela e explica. Vale 2 pontos.
6. Empate no fim: o docente faz uma pergunta de desempate, e vence a equipe que explicar primeiro e certo.

**Programa A — rodadas 1 a 4: o resultado da partida** (o exemplo da seção 3 do Material Teórico)

```csharp
if (golsTime > golsAdversario)          // caminho 1
{
    Console.WriteLine("VITÓRIA: +3 pontos");
}
else if (golsTime == golsAdversario)    // caminho 2
{
    Console.WriteLine("EMPATE: +1 ponto");
}
else                                    // caminho 3
{
    Console.WriteLine("DERROTA: 0 pontos");
}
```

**Programa B — rodadas 5 a 8: a bateria do controle do videogame** (regra fictícia)

```csharp
if (bateria <= 5)
{
    Console.WriteLine("1 - Desligando...");
}
else if (bateria <= 20)
{
    Console.WriteLine("2 - Bateria fraca");
}
else
{
    Console.WriteLine("3 - Bateria OK");
}
```

**Programa C — rodadas 9 e 10 e a pergunta bônus: a mesma bateria, com as perguntas na ordem trocada**

```csharp
if (bateria <= 20)
{
    Console.WriteLine("1 - Bateria fraca");
}
else if (bateria <= 5)
{
    Console.WriteLine("2 - Desligando...");
}
else
{
    Console.WriteLine("3 - Bateria OK");
}
```

**Tabela de respostas da equipe.** Equipe: ______________________________

| Rodada | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Caminho (1, 2 ou 3) | | | | | | | | | | |
| Acertou? | | | | | | | | | | |

**Pergunta bônus.** No programa C, existe algum valor da bateria que mostre a mensagem `2 - Desligando...`? ( ) Sim ( ) Não. Por quê? ________________________________________

---

## AT02 — Prática guiada: o nível do jogador

- **Contextualização:** num jogo on-line (fictício), o nível do jogador depende do XP (pontos de experiência): **1000 XP ou mais = OURO**; **500 ou mais = PRATA**; **100 ou mais = BRONZE**; **menos de 100 = INICIANTE**.
- **Objetivo:** escrever uma decisão encadeada com quatro caminhos, acrescentando um `else if` por vez e testando os valores-limite a cada passo.
- **Tempo estimado:** 25 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT02_NivelDoJogador`; Guia do Visual Studio, seção 10; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 3.4 Condicionais; 3.4.3 Encadeada (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** pasta `LOG\Aula07` criada; projeto `AT02_NivelDoJogador` copiado para ela.
- **Entregáveis:** o projeto `LOG\Aula07\AT02_NivelDoJogador` com a decisão do passo 3; a tabela de testes preenchida.
- **Critérios de avaliação:** formativa, sem nota. O programa compila sem erros e dá o nível certo nos 8 casos da tabela.
- **Evidências esperadas:** o programa executando na tela; a tabela preenchida.

**Enunciado.** Abra o projeto `LOG\Aula07\AT02_NivelDoJogador` (Guia do Visual Studio, seção 10). O programa já lê o XP. Escreva a decisão no lugar do comentário `// Escreva a decisão aqui (passos 1 a 3 do caderno).`, em três passos.

**Passo 1 — Dois caminhos.** Escreva:

```csharp
if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
```

Execute com **1000** (OURO, certo) e com **999**: aparece INICIANTE, mas pela regra deveria ser PRATA.

**Passo 2 — O primeiro `else if`.** Entre a chave `}` do `if` e o `else`, escreva:

```csharp
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
```

Execute com **999** e com **500** (PRATA) e com **499**: aparece INICIANTE, mas deveria ser BRONZE.

**Passo 3 — O segundo `else if`, sozinho.** Pelo mesmo modelo, escreva o `else if` do **BRONZE** (100 XP ou mais), no lugar certo. Execute os 8 casos e preencha a tabela.

| Caso | XP | Quantas perguntas o programa fez? | Nível que apareceu |
|---|---|---|---|
| 1 | 1200 | | |
| 2 | 1000 | | |
| 3 | 999 | | |
| 4 | 500 | | |
| 5 | 499 | | |
| 6 | 100 | | |
| 7 | 99 | | |
| 8 | 0 | | |

**Pergunta.** Por que a pergunta `xp >= 1000` precisa vir **antes** da `xp >= 500`? ____________________________

---

## AT03 — Teste de mesa: as estrelas da fase

- **Contextualização:** num jogo de fases (fictício), cada fase dá estrelas pelos pontos: **900 ou mais = 3 estrelas**; **600 ou mais = 2**; **300 ou mais = 1**; **menos de 300 = nenhuma**. Os jogadores reclamam: quem faz 950 pontos ganha só 1 estrela.
- **Objetivo:** executar um programa à mão, linha por linha, anotando as variáveis e as respostas das perguntas, para descobrir por que o resultado sai errado.
- **Tempo estimado:** 15 min.
- **Recursos:** este caderno (o programa está abaixo, com os números das linhas); lápis; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 3.4.3 Encadeada (PC p. 29). O teste de mesa é uma técnica de verificação, ligada à LOG-CB09 e às etapas 5 e 6 da SA2 (LOG-SA2, seções 11, 13 e 16).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação do teste de mesa (E4).
- **Entregáveis:** a tabela do teste de mesa e as respostas das perguntas.
- **Critérios de avaliação:** formativa, sem nota. A tabela segue o caminho certo do programa com 950 pontos e a resposta da pergunta 4 traz a ordem que corrige o defeito.
- **Evidências esperadas:** a tabela preenchida, conferida na AT04 com o depurador.

**O programa** (`Treino_EstrelasDaFase/Program.cs`, linhas 5 a 22; as linhas 1 a 3 são comentários):

```text
 5  Console.Write("Pontos da fase: ");
 6  int pontos = Convert.ToInt32(Console.ReadLine());
 7  int estrelas = 0;
 8
 9  if (pontos >= 300)
10  {
11      estrelas = 1;
12  }
13  else if (pontos >= 600)
14  {
15      estrelas = 2;
16  }
17  else if (pontos >= 900)
18  {
19      estrelas = 3;
20  }
21
22  Console.WriteLine($"Estrelas: {estrelas}");
```

**Enunciado.** Faça o teste de mesa com **950 pontos**. Siga o programa de cima para baixo e anote, em cada passo, a linha, o valor das variáveis e a resposta das perguntas. O primeiro passo já está feito. Numa pergunta, siga **só** o caminho da resposta. Use `—` para a variável que ainda não existe.

| Passo | Linha | O que a linha faz | `pontos` | `estrelas` | Pergunta | Resposta | Tela |
|---|---|---|---|---|---|---|---|
| 1 | 5 | mostra o pedido | — | — | | | Pontos da fase: |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |

**Perguntas.**

1. Com 950 pontos, quantas estrelas o programa dá? Quantas a regra manda dar? ________
2. As perguntas das linhas 13 e 17 foram feitas? Por quê? ____________________________
3. Sem executar: com 600 pontos, o que aparece? E com 300? ____________________________
4. Qual é o defeito? Escreva as três perguntas na ordem que corrige o programa: ____________________________

---

## AT04 — O depurador nas estrelas da fase

- **Contextualização:** o teste de mesa da AT03 mostrou o caminho do programa no papel. Agora, o Visual Studio vai mostrar o mesmo caminho, executando de verdade, uma linha por vez.
- **Objetivo:** usar o ponto de interrupção, a janela Locais e o Pular método para acompanhar a execução, conferir o teste de mesa e corrigir o defeito.
- **Tempo estimado:** 20 min, em dupla, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `Treino_EstrelasDaFase`; a tabela da AT03; Guia do Visual Studio, seção 14; Material Teórico, seção 9.
- **Conhecimentos envolvidos:** 4.3 Recursos e interfaces (PC p. 30): o depurador do Visual Studio; 3.4.3 Encadeada (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** a AT03 terminada; o projeto `Treino_EstrelasDaFase` copiado para `LOG\Aula07`.
- **Entregáveis:** a tabela da seta amarela; o programa corrigido; a tabela de testes depois da correção.
- **Critérios de avaliação:** formativa, sem nota. A dupla para o programa no ponto de interrupção, mostra os valores na janela Locais, avança com Pular método e, depois da correção, mostra os 8 casos certos.
- **Evidências esperadas:** o programa parado no ponto de interrupção, na tela; as duas tabelas preenchidas.

**Enunciado.** Siga o Guia do Visual Studio, seção 14, com o docente.

1. Abra `LOG\Aula07\Treino_EstrelasDaFase` (Guia do Visual Studio, seção 10).
2. **Ponto de interrupção:** clique na margem cinza, à esquerda do número **9** (ou ponha o cursor na linha 9 e aperte **F9**). Aparece a bolinha vermelha.
3. **Inicie com o depurador:** botão verde ou **F5**. No console, digite **950** e aperte Enter.
4. O Visual Studio para na linha 9, com a **seta amarela**. Clique na aba **Locais**, embaixo, e confira `pontos` e `estrelas`.
5. Aperte **Pular método** (F10) uma vez por vez. A cada vez, anote a linha da seta e os valores da janela Locais:

| Vez | Linha da seta amarela | `pontos` | `estrelas` |
|---|---|---|---|
| Parou no ponto | 9 | | |
| 1ª | | | |
| 2ª | | | |
| 3ª | | | |
| 4ª | | | |

6. Compare com a sua tabela da AT03: o caminho é o mesmo? ( ) Sim ( ) Não
7. **Pare** com **Parar Depuração** (Shift+F5). Corrija o programa: troque a ordem das perguntas, como você escreveu na pergunta 4 da AT03. Salve (**Ctrl + S**).
8. Execute os 8 casos:

| Pontos | 950 | 900 | 899 | 600 | 599 | 300 | 299 | 0 |
|---|---|---|---|---|---|---|---|---|
| Estrelas que deveriam aparecer | | | | | | | | |
| Estrelas que apareceram | | | | | | | | |

---

## AT05 — Desafio da SA2: três faixas, recusa, teste de mesa e o defeito da versão antiga

- **Contextualização:** a manutenção da Metalúrgica Horizonte quer o alerta completo da prensa P-07: as três faixas (CRÍTICO, ATENÇÃO e NORMAL) e a recusa das leituras que nenhum sensor mede. A regra está na LOG-SA2, seção 9; a faixa do sensor está na ficha didática (Material Teórico, seção 6). Os limites são didáticos, não são norma técnica. A equipe recebeu também uma **versão antiga** do programa, que classifica errado alguma leitura.
- **Objetivo:** implementar a classificação encadeada com a recusa, conferir com o teste de mesa nos valores-limite, atualizar o fluxograma na ordem do código e localizar, com o depurador, o defeito da versão antiga, versionando cada etapa no repositório da SA1.
- **Tempo estimado:** 78 min (Parte A 25, Parte B 15, Parte C 15, Parte D 15 e 8 de correção na E7).
- **Recursos:** este caderno; o Visual Studio; o Terminal; o draw.io; o repositório `LOG\Aula04\SA1_FechamentoTurno`; o projeto `SA2_VersaoAntiga_P07`; Material Teórico, seções 4 a 10; Guias do draw.io (seção 13), do Visual Studio (seções 13 e 14) e do Git (seção 18).
- **Conhecimentos envolvidos:** 3.4.3 Encadeada (PC p. 29); 4.3 Recursos e interfaces (PC p. 30); retomados: 1.3 Fluxogramas e 3.3.3 Lógicos (PC p. 29) e os comandos `status`, `add`, `commit` e `log` (6.2.2, 6.2.3, 6.2.5 e 6.2.6, PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CB13 — Utilizar o ambiente integrado de desenvolvimento (IDE) (PC p. 30). Retomadas: LOG-CB04 — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões; LOG-CB07 — Aplicar operadores lógicos para avaliar e combinar condições booleanas (PC p. 29). Capacidade socioemocional observada, sem nível nesta aula: LOG-CS02 — Demonstrar pensamento analítico (PC p. 30).
- **Requisitos:** o repositório da SA1 com os 5 commits da Aula 6 e `working tree clean`; as AT03 e AT04 terminadas.
- **Entregáveis:**
    - no repositório da SA1: o programa `SA2_AlertaP07` com as três faixas e a recusa, e o `SA2_Fluxograma_P07.drawio` atualizado, com **3 commits** novos (8 no total);
    - no caderno: a tabela do teste de mesa (Parte B) e o relato do defeito (Parte D).
- **Critérios de avaliação:** formativa, sem nota; o resultado da SA2 é registrado na Aula 8. Lista C1 a C7 (Critérios e Instrumentos da Aula 7, seção 2):
    - (C1) o programa classifica certo T1 a T7, inclusive os valores-limite 70 °C, 85 °C, 7 mm/s e 11 mm/s;
    - (C2) a recusa é a primeira pergunta e T8, T9 e T10 dão o resultado certo;
    - (C3) as condições das faixas usam `||` e `>=`;
    - (C4) a tabela do teste de mesa está completa, com a faixa à mão escrita antes da execução e a coluna "Confere?" preenchida;
    - (C5) o fluxograma tem os três losangos na ordem do código, com as saídas Sim e Não rotuladas, e está no repositório com um commit;
    - (C6) o relato do defeito traz a leitura, a linha, a causa e a correção, e o aluno mostra ao docente o programa parado no ponto de interrupção, com a janela Locais;
    - (C7) `git log --oneline` mostra 8 commits com mensagens que descrevem a mudança, e `git status` mostra `working tree clean`.
- **Evidências esperadas:** o programa executando as leituras; a tabela do teste de mesa; o relato do defeito; o `git log --oneline`, conferidos pelo docente.

### Parte A — O programa: três faixas e a recusa (25 min)

1. Abra a solução `LOG\Aula04\SA1_FechamentoTurno\SA1_FechamentoTurno.slnx` no Visual Studio. Confira que `SA2_AlertaP07` é o projeto de inicialização (Guia do Visual Studio, seção 13).
2. Abra `SA2_AlertaP07` > `Program.cs`. Ele tem o `if/else` da Aula 6 (CRÍTICO ou NÃO CRÍTICO).
3. **Passo 1 — As três faixas.** Troque o `else` do NÃO CRÍTICO por:
    - um `else if` com a pergunta da ATENÇÃO (temperatura maior ou igual a 70 **ou** vibração maior ou igual a 7), que mostra `Faixa: ATENÇÃO`;
    - um `else` que mostra `Faixa: NORMAL`.

    No comentário do topo, troque a linha da Aula 6 por uma da Aula 7 (por exemplo, `// Aula 7: classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL.`).

4. Salve (**Ctrl + S**) e execute as leituras abaixo. **Digite com vírgula.**

| Leitura (Aula 5) | Temperatura | Vibração | Faixa esperada | Apareceu |
|---|---|---|---|---|
| 1 | 65,0 | 4,2 | | |
| 2 | 70,0 | 3,0 | | |
| 6 | 60,0 | 7,0 | | |
| 7 | 72,0 | 11,0 | | |

5. No Terminal, na pasta da solução, grave a versão (Guia do Git, seção 18):

```text
git status
git add .
git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"
```

6. **Passo 2 — A recusa.** **Antes** da pergunta do CRÍTICO, coloque a pergunta da leitura inválida (Material Teórico, seção 6): se a temperatura estiver **fora de 0 a 150 °C** ou a vibração estiver **fora de 0 a 50 mm/s**, mostre `Leitura inválida: confira o sensor.`. A pergunta do CRÍTICO passa a ser um `else if`.
7. Salve e execute:

| Temperatura | Vibração | Esperado | Apareceu |
|---|---|---|---|
| -300 | 4,0 | | |
| 500 | 4,0 | | |
| 60,0 | -4 | | |
| 0 | 0 | | |

8. No Terminal, grave a versão:

```text
git add .
git commit -m "Recusa leituras fora da faixa do sensor"
```

### Parte B — O teste de mesa com os valores-limite (15 min, no caderno)

Para cada leitura, **sem executar**, siga as perguntas do seu programa, na ordem: 1 (inválida?), 2 (CRÍTICO?), 3 (ATENÇÃO?). Escreva **Sim** ou **Não**. Depois do primeiro **Sim**, as perguntas seguintes **não são feitas**: escreva `—`. Escreva a faixa à mão. **Só depois**, execute a leitura no programa e preencha as duas últimas colunas.

| Linha | Temperatura (°C) | Vibração (mm/s) | 1. Inválida? | 2. CRÍTICO? | 3. ATENÇÃO? | Faixa à mão | Faixa na execução | Confere? |
|---|---|---|---|---|---|---|---|---|
| T1 | 69,9 | 6,9 | | | | | | |
| T2 | 70,0 | 3,0 | | | | | | |
| T3 | 84,9 | 6,5 | | | | | | |
| T4 | 85,0 | 2,0 | | | | | | |
| T5 | 60,0 | 7,0 | | | | | | |
| T6 | 55,0 | 10,9 | | | | | | |
| T7 | 72,0 | 11,0 | | | | | | |
| T8 | -300 | 4,0 | | | | | | |
| T9 | 150,0 | 50,0 | | | | | | |
| T10 | 80,0 | 50,1 | | | | | | |

**Pergunta.** Por que a recusa é a primeira pergunta? E por que a pergunta do CRÍTICO vem antes da pergunta da ATENÇÃO? ______________________________________________

### Parte C — O fluxograma, no repositório (15 min)

1. No draw.io, abra o arquivo `SA2_Fluxograma_P07.drawio` da pasta da solução (Guia do draw.io, seção 8). Ele tem o losango da Aula 6.
2. Mude o fluxograma para a **ordem do seu código** (Guia do draw.io, seção 13):
    - depois da leitura da vibração, o losango da **recusa**, com a seta Sim para a mensagem da leitura inválida;
    - na seta **Não** da recusa, o losango do **CRÍTICO**;
    - na seta **Não** do CRÍTICO, o losango da **ATENÇÃO**;
    - na seta **Não** da ATENÇÃO, a mensagem `Faixa: NORMAL`;
    - todos os caminhos chegam ao **Fim**.
3. Rotule **Sim** e **Não** em todas as setas que saem dos losangos.
4. Salve com o **mesmo nome**, na **mesma pasta** (substitua o arquivo antigo).
5. No Terminal:

```text
git status
git add SA2_Fluxograma_P07.drawio
git commit -m "Fluxograma com as três faixas e a recusa"
git log --oneline
```

No `git status`, o arquivo aparece como `modified`. O `git log --oneline` deve mostrar **8 commits**: os 3 da Aula 5, os 2 da Aula 6 e os 3 de hoje.

### Parte D — O defeito da versão antiga (15 min)

1. Copie a pasta `SA2_VersaoAntiga_P07` para `LOG\Aula07`. **Não** copie para o repositório da SA1: ela não faz parte do seu trabalho. Abra o projeto (Guia do Visual Studio, seção 10).
2. Execute as leituras T1 a T7 na versão antiga e compare com a faixa certa (a da Parte B):

| Linha | T1 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|---|
| Faixa certa (Parte B) | | | | | | | |
| Versão antiga | | | | | | | |
| Confere? | | | | | | | |

3. Na leitura que **não confere**, use o depurador (Guia do Visual Studio, seção 14):
    - marque o ponto de interrupção na linha do primeiro `if` (linha 15);
    - inicie com **F5** e digite os valores da leitura no console;
    - na janela **Locais**, confira o valor de cada variável `bool`.
4. Encontre a variável com o valor errado e a linha que calcula essa variável. Corrija **só essa linha**, salve e execute de novo a leitura.
5. Preencha o relato e chame o docente: mostre o programa parado no ponto de interrupção, com a janela Locais.

**Relato do defeito.** Nome: ______________________________

| Campo | Resposta |
|---|---|
| Leitura que sai errada (T1 a T7) e os valores | |
| Faixa que apareceu e faixa certa | |
| Linha do ponto de interrupção | |
| Na janela Locais: a variável ______ vale ______, mas deveria valer ______ | |
| Linha do defeito | |
| Causa (o que está escrito e por que está errado) | |
| Correção (o que você escreveu no lugar) | |
| Depois da correção, a leitura deu | |

---

## AT06 — Complementar: o nível do jogador com recusa

- **Contextualização:** no jogo da AT02, um erro no servidor gravou XP negativo para alguns jogadores. O programa precisa recusar esse valor antes de dar o nível.
- **Objetivo:** acrescentar uma recusa como primeira pergunta de uma decisão encadeada, como na SA2.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio ou Terminal; o seu programa da AT02; Material Teórico, seções 4 e 6.
- **Conhecimentos envolvidos:** 3.4.3 Encadeada (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB08 — Utilizar estruturas condicionais para executar instruções com base em uma condição (PC p. 29).
- **Requisitos:** a AT05 terminada e conferida.
- **Entregáveis:** o projeto `LOG\Aula07\AT06_NivelComRecusa`; a resposta da pergunta.
- **Critérios de avaliação:** formativa, sem nota. O programa recusa -10 e dá o nível certo nos outros 4 casos.
- **Evidências esperadas:** o programa executando os 5 casos.

**Enunciado.**

1. Crie o projeto `AT06_NivelComRecusa` em `LOG\Aula07`: pelo Visual Studio (Guia do Visual Studio, seções 2 a 5) ou, no Terminal, com `dotnet new console -n AT06_NivelComRecusa`. **Não** crie esse projeto no repositório da SA1.
2. Copie para ele o código da sua AT02.
3. Acrescente, como **primeira** pergunta, a recusa: se o XP for menor que 0, mostre `XP inválido: o XP não pode ser negativo.`.
4. Teste com -10, 0, 99, 100 e 1500.
5. **Pergunta:** o que aconteceria com -10 se a recusa fosse a **última** pergunta, antes do `else`? ______________________

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas abaixo são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 70 min, no lugar do enunciado da AT05 (as tabelas das Partes B e D são as mesmas).
- **Recursos:** as telas abaixo; os mesmos arquivos da AT05.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (C1 a C7).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — Confira o repositório.** No Terminal, na pasta `LOG\Aula04\SA1_FechamentoTurno`, digite `git log --oneline` e `git status`. Você deve ver os 5 commits das Aulas 5 e 6 e `working tree clean`:

![git log e git status antes da Aula 7](../../Ferramentas/img/git_17_sa2_antes_da_aula7.png)

Se aparecer algo diferente, chame o docente antes de continuar.

**Passo 2 — A forma da decisão.** No `Program.cs` do `SA2_AlertaP07`, a decisão completa tem esta forma. Troque cada comentário pela condição certa (Material Teórico, seções 6 e 10) e escreva as mensagens dentro das chaves:

```csharp
if (/* a leitura é inválida? (Passo 4) */)
{
    // Leitura inválida: confira o sensor.
}
else if (/* temperatura >= 85 OU vibração >= 11 (já está no seu programa) */)
{
    // Faixa: CRÍTICO
}
else if (/* temperatura >= 70 OU vibração >= 7 */)
{
    // Faixa: ATENÇÃO
}
else
{
    // Faixa: NORMAL
}
```

**Passo 3 — As três faixas e o primeiro commit.** Faça primeiro só as três faixas (sem a recusa), teste a tabela da Parte A e grave com `git add .` e `git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"`:

![O commit das três faixas](../../Ferramentas/img/git_18_commit_tres_faixas.png)

**Passo 4 — A recusa e o segundo commit.** A leitura é inválida quando: a temperatura é **menor que 0** OU **maior que 150** OU a vibração é **menor que 0** OU **maior que 50**. São 4 condições ligadas por `||`. Teste e grave com `git add .` e `git commit -m "Recusa leituras fora da faixa do sensor"`:

![O commit da recusa](../../Ferramentas/img/git_19_commit_recusa.png)

**Passo 5 — O teste de mesa.** Preencha a tabela da Parte B. Lembre: depois do primeiro Sim, as perguntas seguintes ficam com `—`.

**Passo 6 — O fluxograma e o terceiro commit.** Siga a seção 13 do Guia do draw.io: são três losangos, um embaixo do outro, cada um na seta Não do anterior. Salve com o mesmo nome e grave:

![O commit do fluxograma e o histórico com 8 commits](../../Ferramentas/img/git_20_commit_fluxograma_e_historico.png)

**Passo 7 — O depurador na versão antiga.** Faça a tabela da Parte D. Na leitura que não confere, marque o ponto de interrupção na linha 15 e inicie com F5:

![O ponto de interrupção na linha 15 da versão antiga](../img/vs_p07_ponto_de_interrupcao.png)

Digite os valores da leitura no console. Quando o programa parar, olhe a janela **Locais**: compare cada variável `bool` com a regra. Qual delas deveria ser `true`? Preencha o relato.

---

## Semáforo da aula

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei escrever uma decisão com `if`, `else if` e `else`. | | | |
| 2. Sei explicar por que a ordem das perguntas muda o resultado. | | | |
| 3. Sei fazer o teste de mesa de um programa curto. | | | |
| 4. Sei usar o ponto de interrupção, a janela Locais e o Pular método. | | | |
| 5. Meu repositório tem 8 commits, e o programa da P-07 dá as três faixas e recusa leituras inválidas. | | | |

Nome: ______________________________
