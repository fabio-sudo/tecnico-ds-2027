# Gabarito — Aula 8 (LOG-A008) · v0.1

> **Só para o docente.** Não distribua. As saídas são das execuções reais de 22/12/2026, com o .NET SDK 10.0.100 (`_fontes/codigo_a008.py testar`).

| Seção | Atividade |
|---|---|
| 1 | AT01 — A parada nos boxes |
| 2 | AT02 — Detetive do código |
| 3 | AT03 — Correção comentada do teste de mesa |
| 4 | AT04 — O que falta no meu trabalho? |
| 5 | AT05 — Prova prática da SA2 |
| 6 | AT06 — A parada diz o que fazer |
| 7 | Verifique o que aprendeu |
| 8 | Recuperação da SA2 — o compressor de ar |

---

## 1. AT01 — A parada nos boxes

O que o aluno escreve no lugar do comentário (`Codigo/AT01_ParadaNosBoxes_solucao`):

```csharp
else if (desgaste >= 90 || combustivel <= 5)
{
    Console.WriteLine("BOX AGORA");
}
else if (desgaste >= 70 || combustivel <= 20)
{
    Console.WriteLine("PREPARE A PARADA");
}
```

| Caso | Desgaste | Combustível | Saída real |
|---|---|---|---|
| 1 | 69 | 21 | SIGA NA PISTA |
| 2 | 70 | 50 | PREPARE A PARADA |
| 3 | 40 | 20 | PREPARE A PARADA |
| 4 | 89 | 6 | PREPARE A PARADA |
| 5 | 90 | 50 | BOX AGORA |
| 6 | 40 | 5 | BOX AGORA |
| 7 | 101 | 50 | Leitura inválida: confira o painel. |

**Antes de completar**, 95 e 3 dá `SIGA NA PISTA` (saída real do arquivo inicial).

**Pergunta.** No desgaste, o perigo é o número **alto**: `>=`. No combustível, o perigo é o número **baixo**: `<=`. Nos dois, o limite entra.

O fluxograma, se quiser mostrar (`drawio/AT01_ParadaNosBoxes_fluxograma.drawio`):

![Fluxograma da AT01](img/at01_fluxograma.png)

---

## 2. AT02 — Detetive do código

Os números de linha são os do slide.

| Rodada | Leitura | Apareceu (real) | Certo pela regra | Resposta | Onde está |
|---|---|---|---|---|---|
| 1 | 3 e 80 | ALERTA: salve o jogo. | SEM JOGO | **1** — As perguntas estão na ordem trocada | A pergunta do ALERTA (linha 14) vem antes da do SEM JOGO (linha 18): 3 ≤ 20 já dá Sim. |
| 2 | 3 e 80 | ALERTA: salve o jogo. | SEM JOGO | **2** — `&&` no lugar de `\|\|` | Linha 14: `bateria <= 5 && sinal <= 10`. Só a bateria está ruim, e o `&&` pede os dois. |
| 3 | 20 e 80 | PRONTO: pode jogar. | ALERTA | **3** — Faltou o igual | Linha 18: `bateria < 20`. O valor 20 fica de fora. |
| 4 | -5 e 80 | SEM JOGO: carregue ou chegue mais perto. | Leitura inválida | **4** — A recusa está no lugar errado | A recusa está no fim (linha 18): -5 ≤ 5 já deu Sim na primeira pergunta. |
| 5 | 50 e 10 | SEM JOGO: carregue ou chegue mais perto. | SEM JOGO | **5** — Não há defeito | O sinal 10 é o limite: 10 ≤ 10 dá Sim na linha 14, e SEM JOGO é o certo. |
| 6 | 150 e 80 | PRONTO: pode jogar. | Leitura inválida | **2** — `&&` no lugar de `\|\|` | Linha 10: `bateria < 0 && bateria > 100 && ...`. Nenhum número é menor que 0 e maior que 100 ao mesmo tempo: a recusa nunca acontece. |
| 7 | 50 e 10 | ALERTA: salve o jogo. | SEM JOGO | **3** — Faltou o igual | Linha 14: `sinal < 10`. O valor 10 fica de fora. |

**Pergunta bônus.** Qualquer leitura em que os **dois** estejam ruins: bateria de 0 a 5 **e** sinal de 0 a 10. Exemplo testado: **3 e 5**. A regra manda SEM JOGO. A rodada 1 (ordem) mostra ALERTA; a rodada 2 (`&&`) mostra SEM JOGO, que é o certo.

> É o mesmo caso da P-07: a ordem trocada e o `&&` no CRÍTICO falham nos mesmos casos da bateria. Uma leitura com os dois sensores críticos, como 90,0 e 12,5, separa um do outro.

---

## 3. AT03 — Correção comentada do teste de mesa

A folha da Aula 7 (T1 a T10) está no Gabarito da Aula 7, seção 5, Parte B. As leituras novas:

| Linha | Temp. | Vibr. | 1. Inválida? | 2. CRÍTICO? | 3. ATENÇÃO? | Faixa | Que sensor decidiu? | Saída real |
|---|---|---|---|---|---|---|---|---|
| D1 | 70,0 | 6,9 | Não | Não | Sim | ATENÇÃO | A temperatura (70 é o limite) | Faixa: ATENÇÃO |
| D2 | 84,9 | 11,0 | Não | Sim | — | CRÍTICO | A vibração (11 é o limite) | Faixa: CRÍTICO |
| D3 | 0,0 | 0,1 | Não | Não | Não | NORMAL | Nenhum: 0 °C está dentro da faixa do sensor | Faixa: NORMAL |
| D4 | 150,1 | 3,0 | Sim | — | — | inválida | A temperatura (acima de 150) | Leitura inválida: confira o sensor. |
| D5 | 69,9 | 10,9 | Não | Não | Sim | ATENÇÃO | A vibração (10,9) | Faixa: ATENÇÃO |

- Atenção à **D2**: 84,9 está abaixo de 85, mas 11,0 sozinho já é CRÍTICO.
- **D3** mostra que 0 é uma leitura válida.
- **D5** fica abaixo dos dois limites do CRÍTICO, mas a vibração passa de 7.

---

## 4. AT04 — O que falta no meu trabalho?

Não há resposta única. Quem terminou a Aula 7 marca **Sim** nas seis linhas: 72,0 e 3,0 dá ATENÇÃO; 200 e 3,0 dá `Leitura inválida: confira o sensor.`; o fluxograma tem três losangos; o relato está completo; `working tree clean`; 8 commits.

A saída esperada do `git log --oneline`, antes da prova:

```text
7d68cbe Fluxograma com as três faixas e a recusa
1a2a49e Recusa leituras fora da faixa do sensor
c6e0bcd Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL
f88d748 Classifica a leitura da P-07 em CRÍTICO ou não
29e8ebe Fluxograma da faixa CRÍTICO da P-07
3d7e135 Mostra as horas efetivas
d0c38cc Acrescenta o nome da autora no cabeçalho
14977e1 Versão entregue da SA1
```

---

## 5. AT05 — Prova prática da SA2

### Parte A — o programa

A decisão (`Codigo/SA2_AlertaP07_entrega/Program.cs`, a partir da linha 18):

```csharp
if (temperatura < 0 || temperatura > 150 || vibracao < 0 || vibracao > 50)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (temperatura >= 70 || vibracao >= 7)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
```

- **Fluxograma:** a solução é a do Gabarito da Aula 7, seção 5, Parte C (`../../../Aula_007/Material_do_Docente/Gabaritos/img/at05_solucao.png`).
- **Relato do defeito:** Gabarito da Aula 7, seção 5, Parte D. A causa está na linha 11 (`>` no lugar de `>=`); a leitura é 72,0 e 11,0.

### A bateria do docente

| Caso | Temperatura | Vibração | Saída real da solução |
|---|---|---|---|
| B1 | 25,0 | 2,0 | Faixa: NORMAL |
| B2 | 69,8 | 6,8 | Faixa: NORMAL |
| B3 | 70,0 | 2,0 | Faixa: ATENÇÃO |
| B4 | 40,0 | 7,0 | Faixa: ATENÇÃO |
| B5 | 84,9 | 10,9 | Faixa: ATENÇÃO |
| B6 | 85,0 | 3,0 | Faixa: CRÍTICO |
| B7 | 45,0 | 11,0 | Faixa: CRÍTICO |
| B8 | -0,5 | 4,0 | Leitura inválida: confira o sensor. |
| B9 | 151,0 | 4,0 | Leitura inválida: confira o sensor. |
| B10 | 60,0 | -1,0 | Leitura inválida: confira o sensor. |
| B11 | 40,0 | 50,5 | Leitura inválida: confira o sensor. |
| B12 | 0,0 | 50,0 | Faixa: CRÍTICO |

O que cada erro típico faz na bateria está nos Critérios, seção 2.

### Parte B — o teste do aluno

| Caso | Temperatura | Vibração | Saída real |
|---|---|---|---|
| P1 | 30,0 | 1,5 | Faixa: NORMAL |
| P2 | 69,5 | 6,5 | Faixa: NORMAL |
| P3 | 70,0 | 4,0 | Faixa: ATENÇÃO |
| P4 | 50,0 | 7,0 | Faixa: ATENÇÃO |
| P5 | 85,0 | 5,0 | Faixa: CRÍTICO |
| P6 | 58,0 | 11,0 | Faixa: CRÍTICO |
| P7 | -1,0 | 3,0 | Leitura inválida: confira o sensor. |
| P8 | 90,0 | 51,0 | Leitura inválida: confira o sensor. |

Tela completa do caso P5:

```text
==============================================
  METALÚRGICA HORIZONTE
  Alerta de condição - Prensa P-07
==============================================
Temperatura do óleo (°C): 85,0
Vibração (mm/s): 5,0
Faixa: CRÍTICO
```

### Parte C — a explicação

1. **Três perguntas, 8 comparações.** Inválida? (4: duas da temperatura e duas da vibração.) CRÍTICO? (2.) ATENÇÃO? (2.) O NORMAL não tem pergunta: é o `else`.
2. **A ordem.** Apareceria `Faixa: ATENÇÃO` (saída real da versão com a ordem trocada). O programa para no primeiro Sim, e 90 também é maior que 70. O operador trataria uma prensa em estado crítico como simples atenção e poderia não parar a máquina.
3. **A recusa.** Se ela não fosse a primeira, o P8 (90,0 e 51,0) sairia como CRÍTICO: 90 é maior que 85. Um valor que o sensor não mede viraria um alarme falso. A leitura precisa ser confiável antes de ser classificada.

**Como dar o nível:** rubrica dos Critérios, seção 4. A resposta 2 "porque o CRÍTICO é mais grave", sem dizer o que apareceria na tela, fica no nível 2 até a conversa.

**Pergunta 3 da conversa (PARADA IMEDIATA, a partir de 95 °C):** entra **depois da recusa e antes do CRÍTICO**, porque 95 também é maior que 85.

### Parte D — a entrega

Roteiro real, com a aluna fictícia Ana Souza:

```text
> git status
On branch master
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   SA2_AlertaP07/Program.cs

no changes added to commit (use "git add" and/or "git commit -a")
> git add .
> git commit -m "Versão entregue da SA2"
[master cea9577] Versão entregue da SA2
 1 file changed, 1 insertion(+)
> git log --oneline
cea9577 Versão entregue da SA2
7d68cbe Fluxograma com as três faixas e a recusa
(mais 7 commits, os da seção 4)
> git status
On branch master
nothing to commit, working tree clean
```

---

## 6. AT06 — A parada diz o que fazer

A pergunta do `BOX AGORA` vira três (`Codigo/AT06_ParadaComMotivo_solucao`):

```csharp
else if (desgaste >= 90 && combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: trocar os pneus e abastecer");
}
else if (desgaste >= 90)
{
    Console.WriteLine("BOX AGORA: trocar os pneus");
}
else if (combustivel <= 5)
{
    Console.WriteLine("BOX AGORA: abastecer");
}
```

| Desgaste | Combustível | Saída real |
|---|---|---|
| 95 | 3 | BOX AGORA: trocar os pneus e abastecer |
| 95 | 50 | BOX AGORA: trocar os pneus |
| 40 | 5 | BOX AGORA: abastecer |
| 70 | 50 | PREPARE A PARADA |
| 101 | 50 | Leitura inválida: confira o painel. |

**Pergunta.** Apareceria `BOX AGORA: trocar os pneus` (saída real): 95 já dá Sim na pergunta do desgaste, e o piloto não saberia que falta combustível. A pergunta com `&&` é a mais restrita: vem primeiro.

---

## 7. Verifique o que aprendeu (Material Teórico, seção 11)

1. SEM JOGO. A primeira pergunta com Sim é a segunda: 10 ≤ 10. (A recusa deu Não.)
2. No controle, o perigo é o número baixo. Na P-07, é o número alto.
3. CRÍTICO. A vibração: 11,0 é o limite, e o limite entra na faixa.
4. Dois destes: a ATENÇÃO vem antes do CRÍTICO; `> 85` no lugar de `>= 85`; `&&` no lugar de `||` na pergunta do CRÍTICO. Os três foram testados: todos mostram ATENÇÃO no caso B6.
5. Porque o resultado certo vem da regra. Quem executa antes tende a aceitar o que apareceu.
6. Gravar: `git add .` e `git commit -m "..."`. Sem o commit, a mudança não está na entrega.

---

## 8. Recuperação da SA2 — o compressor de ar

**Partes 1 e 2** (`Codigo/Recuperacao_Compressor_solucao`). A decisão:

```csharp
if (pressao < 0 || pressao > 16 || temperatura < 0 || temperatura > 150)
{
    Console.WriteLine("Leitura inválida: confira o sensor.");
}
else if (pressao >= 10 || temperatura >= 100)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else if (pressao >= 8 || temperatura >= 80)
{
    Console.WriteLine("Faixa: ATENÇÃO");
}
else
{
    Console.WriteLine("Faixa: NORMAL");
}
```

| Caso | Pressão | Temperatura | Saída real da solução | Versão antiga |
|---|---|---|---|---|
| R1 | 7,9 | 79,9 | Faixa: NORMAL | Faixa: NORMAL |
| R2 | 8,0 | 60,0 | Faixa: ATENÇÃO | Faixa: ATENÇÃO |
| R3 | 6,0 | 80,0 | Faixa: ATENÇÃO | Faixa: NORMAL |
| R4 | 9,9 | 99,9 | Faixa: ATENÇÃO | Faixa: ATENÇÃO |
| R5 | 10,0 | 70,0 | Faixa: CRÍTICO | Faixa: CRÍTICO |
| R6 | 7,0 | 100,0 | Faixa: CRÍTICO | Faixa: CRÍTICO |
| R7 | -1,0 | 50,0 | Leitura inválida: confira o sensor. | Faixa: NORMAL |
| R8 | 16,0 | 150,0 | Faixa: CRÍTICO | Faixa: CRÍTICO |
| R9 | 5,0 | 150,1 | Leitura inválida: confira o sensor. | Faixa: CRÍTICO |

**Pergunta da Parte 2.** Com 11,0 e 70,0, o CRÍTICO (11 ≥ 10) e a ATENÇÃO (11 ≥ 8) dariam Sim. Com a ATENÇÃO primeiro, apareceria ATENÇÃO: o compressor crítico passaria por menos grave.

**Parte 3** (`drawio/Recuperacao_Compressor_solucao.drawio`):

![Fluxograma do compressor](img/recuperacao_compressor.png)

**Parte 4 — o defeito da versão antiga.** R7 e R9 também são diferentes na tabela, mas não são o defeito procurado: a versão antiga não tem recusa, e o enunciado pede só R1 a R6.

| Campo | Resposta |
|---|---|
| Leitura que sai errada | R3: 6,0 bar e 80,0 °C |
| Faixa que apareceu e faixa certa | NORMAL; o certo é ATENÇÃO |
| Variável e linha | `temperaturaAtencao` vale `false`, mas deveria valer `true`; linha **13** |
| Causa | `temperatura > 80` deixa de fora o limite 80 |
| Correção | `temperatura >= 80` |

Depois da correção, R3 deu ATENÇÃO (saída real, `Codigo/Compressor_VersaoAntiga_corrigida`).
