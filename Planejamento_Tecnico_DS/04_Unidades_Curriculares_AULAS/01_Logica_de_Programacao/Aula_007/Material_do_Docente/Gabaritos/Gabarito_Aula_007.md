# Gabarito — Aula 7 (LOG-A007) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 22/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a007.py testar`).
>
> - Foram testados 25 programas (exemplos, pontos de partida, passos intermediários, versões com erro e soluções). 24 compilaram com **0 erros e 0 avisos**. O 25º é a versão com o `else if` depois do `else`, que não compila de propósito (seção 7).
> - As telas do depurador são capturas reais do Visual Studio, com a aluna fictícia Ana Souza.
> - **Os códigos dos commits (por exemplo, `1103b9c`) são diferentes em cada computador**, porque dependem do autor e da hora.
>
> Soluções prontas: pasta `Codigo` (projetos C#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — Jogo: qual caminho?

As rodadas estão nos slides 14 a 23, uma por slide; a pergunta bônus está no slide 24. **A resposta não está no slide**: ela fica nas anotações do slide, porque o PDF da apresentação vai para os alunos. Todas as respostas abaixo foram conferidas executando os programas A, B e C do caderno.

| Rodada | Programa | Valor | Caminho | Perguntas feitas (o que dizer na conferência) | Saída real |
|---|---|---|---|---|---|
| 1 | A (partida) | 3 x 1 | **1** | 3 > 1? Sim. Para aí. | VITÓRIA: +3 pontos |
| 2 | A | 1 x 1 | **2** | 1 > 1? Não. 1 == 1? Sim. | EMPATE: +1 ponto |
| 3 | A | 0 x 4 | **3** | 0 > 4? Não. 0 == 4? Não. Vai para o `else`. | DERROTA: 0 pontos |
| 4 | A | 0 x 0 | **2** | 0 > 0? Não. 0 == 0? Sim. O 0 x 0 também é empate. | EMPATE: +1 ponto |
| 5 | B (bateria) | 50 | **3** | 50 ≤ 5? Não. 50 ≤ 20? Não. `else`. | 3 - Bateria OK |
| 6 | B | 20 | **2** | 20 ≤ 5? Não. 20 ≤ 20? Sim: "menor **ou igual**". | 2 - Bateria fraca |
| 7 | B | 5 | **1** | 5 ≤ 5? Sim. Para aí: a segunda pergunta **não é feita**. | 1 - Desligando... |
| 8 | B | 6 | **2** | 6 ≤ 5? Não. 6 ≤ 20? Sim. | 2 - Bateria fraca |
| 9 | C (ordem trocada) | 3 | **1** | 3 ≤ 20? Sim. Para aí. A "bateria fraca" aparece no lugar do "desligando". | 1 - Bateria fraca |
| 10 | C | 5 | **1** | 5 ≤ 20? Sim. Para aí. | 1 - Bateria fraca |

**Pergunta bônus** (2 pontos): **Não.** Todo valor que é ≤ 5 também é ≤ 20, e a primeira pergunta já pega esse valor. A pergunta `bateria <= 5` só seria feita se a bateria fosse maior que 20, e aí ela dá Não. Teste real: com 0 e com -1, o programa C mostrou `1 - Bateria fraca`; com 21, `3 - Bateria OK`. É o mesmo erro da barra de energia na ordem trocada (Material Teórico, seção 4).

**Pergunta de desempate:** no programa B, qual é o **maior** valor da bateria que mostra `1 - Desligando...`? Resposta: **5** (5 ≤ 5 é verdadeiro; 6 ≤ 5 é falso).

**Erros mais prováveis:** as rodadas 6 (o limite 20 com `<=`), 4 (o 0 x 0) e 9 e 10 (a ordem trocada: as equipes tendem a responder 2, "porque 3 é pouca bateria"). Se muitas equipes errarem a 9 e a 10, retome a regra prática na E3: "pergunte primeiro a mais restrita".

---

## 2. AT02 — Prática guiada: o nível do jogador

**Arquivo inicial** (`Codigo_Fonte/AT02_NivelDoJogador`): o programa só lê o XP e termina.

**Passo 1** (`if (xp >= 1000)` e `else` INICIANTE), saídas reais:

- 1000 → `Nível: OURO`;
- 999 → `Nível: INICIANTE`. Pela regra, deveria ser PRATA: é o gancho para o passo 2.

**Passo 2** (com o `else if (xp >= 500)`), saídas reais:

- 999 e 500 → `Nível: PRATA`;
- 499 → `Nível: INICIANTE`. Deveria ser BRONZE: é o gancho para o passo 3.

**Passo 3 — solução** (`Codigo/AT02_NivelDoJogador_solucao`):

```csharp
if (xp >= 1000)
{
    Console.WriteLine("Nível: OURO");
}
else if (xp >= 500)
{
    Console.WriteLine("Nível: PRATA");
}
else if (xp >= 100)
{
    Console.WriteLine("Nível: BRONZE");
}
else
{
    Console.WriteLine("Nível: INICIANTE");
}
```

| Caso | XP | Perguntas feitas | Saída real |
|---|---|---|---|
| 1 | 1200 | 1 (≥ 1000: Sim) | Nível: OURO |
| 2 | 1000 | 1 | Nível: OURO |
| 3 | 999 | 2 (≥ 1000: Não; ≥ 500: Sim) | Nível: PRATA |
| 4 | 500 | 2 | Nível: PRATA |
| 5 | 499 | 3 (Não, Não, Sim) | Nível: BRONZE |
| 6 | 100 | 3 | Nível: BRONZE |
| 7 | 99 | 3 (as três dão Não: vai para o `else`) | Nível: INICIANTE |
| 8 | 0 | 3 | Nível: INICIANTE |

Os casos 7 e 8 fazem **3** perguntas, não 4: o `else` não tem pergunta. É a resposta que mais confunde.

**Pergunta** (exemplo de resposta): "Porque todo XP que é ≥ 1000 também é ≥ 500. Se a pergunta do 500 viesse primeiro, quem tem 1200 XP pararia nela e ficaria PRATA." É o mesmo defeito das estrelas da fase (AT03, teste real: 950 pontos deram 1 estrela).

Fluxograma da solução, para mostrar no projetor na correção (`drawio/AT02_NivelDoJogador_fluxograma.drawio`):

![Fluxograma do nível do jogador, com três losangos em cascata](img/at02_fluxograma.png)

---

## 3. AT03 — Teste de mesa: as estrelas da fase

**Tabela preenchida (950 pontos):**

| Passo | Linha | O que a linha faz | `pontos` | `estrelas` | Pergunta | Resposta | Tela |
|---|---|---|---|---|---|---|---|
| 1 | 5 | mostra o pedido | — | — | | | Pontos da fase: |
| 2 | 6 | lê o valor digitado | 950 | — | | | |
| 3 | 7 | `estrelas` começa com 0 | 950 | 0 | | | |
| 4 | 9 | `if` | 950 | 0 | 950 ≥ 300? | **Sim** | |
| 5 | 11 | `estrelas` recebe 1 | 950 | 1 | | | |
| 6 | 22 | mostra o resultado | 950 | 1 | | | Estrelas: 1 |

As linhas 13 a 20 (os dois `else if`) **não são executadas**. Aceite a tabela com uma linha a mais para as chaves, ou com a linha 13 marcada como "pulada", desde que o caminho seja este.

**Respostas:**

1. **1 estrela.** Pela regra, 950 pontos dão **3**.
2. **Não.** O `else if` só é perguntado quando a pergunta de antes deu Não. A linha 9 deu Sim, então o programa pulou o resto da decisão.
3. 600 → **1 estrela**; 300 → **1 estrela** (saídas reais: `Estrelas: 1` nos dois). Com 600, a regra manda 2.
4. **A ordem das perguntas está trocada:** a mais fácil de alcançar (300) vem primeiro e pega todo mundo. A ordem certa é `pontos >= 900`, depois `pontos >= 600`, depois `pontos >= 300`.

---

## 4. AT04 — O depurador nas estrelas da fase

**Tabela da seta amarela** (950 pontos, ponto de interrupção na linha 9). As telas reais estão no Guia do Visual Studio, seção 14 (`vs_15` a `vs_17`).

| Vez | Linha da seta amarela | `pontos` | `estrelas` |
|---|---|---|---|
| Parou no ponto | 9 (ao lado do `if`, o Visual Studio mostra `→ true`) | 950 | 0 |
| 1ª | 10 (a chave `{`) | 950 | 0 |
| 2ª | 11 (`estrelas = 1;`) | 950 | 0 |
| 3ª | 12 (a chave `}`) | 950 | **1** |
| 4ª | 22 (`Console.WriteLine`) | 950 | 1 |

Pontos para explicar na conferência:

- Na 2ª vez, a seta está **na** linha 11, mas `estrelas` ainda vale 0: a seta mostra a linha que **vai** ser executada. O valor muda para 1 depois do próximo Pular método.
- O depurador também para nas chaves `{` e `}`. Elas não mudam nada; o teste de mesa da AT03 não precisa delas.
- A seta pula da linha 12 para a 22: os dois `else if` ficaram para trás, como na AT03. Resposta do item 6: **Sim**, o caminho é o mesmo.

**Correção** (`Codigo/Treino_EstrelasDaFase_corrigido`):

```csharp
if (pontos >= 900)
{
    estrelas = 3;
}
else if (pontos >= 600)
{
    estrelas = 2;
}
else if (pontos >= 300)
{
    estrelas = 1;
}
```

| Pontos | 950 | 900 | 899 | 600 | 599 | 300 | 299 | 0 |
|---|---|---|---|---|---|---|---|---|
| Deveriam aparecer | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 |
| Apareceram (saída real, versão corrigida) | 3 | 3 | 2 | 2 | 1 | 1 | 0 | 0 |

---

## 5. AT05 — Desafio da SA2: três faixas, recusa, teste de mesa e o defeito da versão antiga

### Parte A — o programa

**Passo 1 — as três faixas** (antes da recusa). A decisão fica:

```csharp
if (temperatura >= 85 || vibracao >= 11)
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

| Leitura (Aula 5) | Temperatura | Vibração | Esperada | Saída real |
|---|---|---|---|---|
| 1 | 65,0 | 4,2 | NORMAL | Faixa: NORMAL |
| 2 | 70,0 | 3,0 | ATENÇÃO | Faixa: ATENÇÃO |
| 6 | 60,0 | 7,0 | ATENÇÃO | Faixa: ATENÇÃO |
| 7 | 72,0 | 11,0 | CRÍTICO | Faixa: CRÍTICO |

Com as 10 leituras da Aula 5, o passo 1 deu (saídas reais): NORMAL nas leituras 1 e 3; ATENÇÃO nas 2, 4, 6 e 9; CRÍTICO nas 5, 7, 8 e 10.

O fluxograma deste passo intermediário (só para o docente, se o aluno pedir ajuda antes da recusa):

![Fluxograma das três faixas, ainda sem a recusa](img/at05_passo1_tres_faixas.png)

**Passo 2 — a recusa.** Solução completa (`Codigo/SA2_AlertaP07/Program.cs`, linhas 17 a 32):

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

| Temperatura | Vibração | Esperado | Saída real |
|---|---|---|---|
| -300 | 4,0 | inválida | Leitura inválida: confira o sensor. |
| 500 | 4,0 | inválida | Leitura inválida: confira o sensor. |
| 60,0 | -4 | inválida | Leitura inválida: confira o sensor. |
| 0 | 0 | NORMAL (0 está dentro da faixa do sensor) | Faixa: NORMAL |

Tela real de uma execução completa (T1):

```text
==============================================
  METALÚRGICA HORIZONTE
  Alerta de condição - Prensa P-07
==============================================
Temperatura do óleo (°C): 69,9
Vibração (mm/s): 6,9
Faixa: NORMAL
```

### Parte B — o teste de mesa

| Linha | Temperatura | Vibração | 1. Inválida? | 2. CRÍTICO? | 3. ATENÇÃO? | Faixa à mão | Saída real |
|---|---|---|---|---|---|---|---|
| T1 | 69,9 | 6,9 | Não | Não | Não | NORMAL | Faixa: NORMAL |
| T2 | 70,0 | 3,0 | Não | Não | Sim | ATENÇÃO | Faixa: ATENÇÃO |
| T3 | 84,9 | 6,5 | Não | Não | Sim | ATENÇÃO | Faixa: ATENÇÃO |
| T4 | 85,0 | 2,0 | Não | Sim | — | CRÍTICO | Faixa: CRÍTICO |
| T5 | 60,0 | 7,0 | Não | Não | Sim | ATENÇÃO | Faixa: ATENÇÃO |
| T6 | 55,0 | 10,9 | Não | Não | Sim | ATENÇÃO | Faixa: ATENÇÃO |
| T7 | 72,0 | 11,0 | Não | Sim | — | CRÍTICO | Faixa: CRÍTICO |
| T8 | -300 | 4,0 | Sim | — | — | inválida | Leitura inválida: confira o sensor. |
| T9 | 150,0 | 50,0 | Não | Sim | — | CRÍTICO | Faixa: CRÍTICO |
| T10 | 80,0 | 50,1 | Sim | — | — | inválida | Leitura inválida: confira o sensor. |

Pontos para a correção coletiva (E7):

- **T2, T4, T5 e T7** estão exatamente nos limites (70, 85, 7 e 11): com `>=`, entram na faixa de cima.
- **T7** é CRÍTICO pela vibração, embora a temperatura (72,0) seja só de ATENÇÃO. Basta um sensor (`||`).
- **T9** está no limite do sensor (150 e 50): é uma leitura **válida**, e é CRÍTICA.
- **T10** tem a temperatura normal, mas a vibração (50,1) está fora da faixa do sensor: a leitura toda é inválida.

**Pergunta** (exemplo de resposta): "A recusa vem primeiro porque um número impossível, como 500 °C, também passa no teste do CRÍTICO, e o programa daria um alarme falso. O CRÍTICO vem antes da ATENÇÃO porque toda leitura crítica também passa no teste da ATENÇÃO (a leitura 8, com 90 °C, é ≥ 70): se a ATENÇÃO viesse antes, o CRÍTICO nunca apareceria." Testes reais das duas versões erradas: Material Teórico, seções 6 e 11, e seção 7 deste gabarito.

### Parte C — o fluxograma

Solução (`drawio/AT05_P07_TresFaixas_solucao.drawio`):

![Fluxograma da P-07 com a recusa e as três faixas](img/at05_solucao.png)

Confira: três losangos, **na ordem do código** (recusa, CRÍTICO, ATENÇÃO), cada um na seta Não do anterior; o paralelogramo `Faixa: NORMAL` na seta Não do último; todos os caminhos chegam ao Fim. O texto dos losangos pode ser diferente, desde que diga a mesma pergunta.

### Parte D — o defeito da versão antiga

| Linha | T1 | T2 | T3 | T4 | T5 | T6 | T7 |
|---|---|---|---|---|---|---|---|
| Faixa certa | NORMAL | ATENÇÃO | ATENÇÃO | CRÍTICO | ATENÇÃO | ATENÇÃO | CRÍTICO |
| Versão antiga (saída real) | NORMAL | ATENÇÃO | ATENÇÃO | CRÍTICO | ATENÇÃO | ATENÇÃO | **ATENÇÃO** |
| Confere? | Sim | Sim | Sim | Sim | Sim | Sim | **Não** |

Com as 10 leituras da Aula 5, a versão antiga também erra **só a leitura 7** (72,0 e 11,0), que é igual a T7 (saídas reais).

**O depurador na T7** (tela real, ponto de interrupção na linha 15):

![A versão antiga parada na linha 15, com a janela Locais](img/vs_p07_locais_defeito.png)

1. A linha 11 calcula `vibracaoCritica` com `>`.
2. Ao lado do `if` da linha 15, o Visual Studio mostra `→ false`: o programa **não** vai dar CRÍTICO.
3. Na janela Locais, `vibracao` vale **11**.
4. `vibracaoCritica` vale **false**. Pela regra, vibração **11** é CRÍTICO: deveria ser `true`.

Rolando a janela Locais, aparecem `temperaturaAtencao` e `vibracaoAtencao`, as duas `true`. Com Pular método, a seta vai para a linha 19, e o `else if` mostra `→ true`:

![A seta na linha 19: o programa vai mostrar ATENÇÃO](img/vs_p07_linha19.png)

**Relato preenchido** (exemplo):

| Campo | Resposta |
|---|---|
| Leitura que sai errada e os valores | T7: 72,0 °C e 11,0 mm/s |
| Faixa que apareceu e faixa certa | Apareceu ATENÇÃO; a certa é CRÍTICO |
| Linha do ponto de interrupção | 15 |
| Na janela Locais | `vibracaoCritica` vale `false`, mas deveria valer `true` |
| Linha do defeito | 11 |
| Causa | `vibracao > 11`: o limite é "maior **ou igual** a 11", e 11 não é maior que 11 |
| Correção | `bool vibracaoCritica = vibracao >= 11;` |
| Depois da correção, a leitura deu | `Faixa: CRÍTICO` (saída real da versão corrigida, `Codigo/SA2_VersaoAntiga_P07_corrigida`) |

Aceite a causa escrita com outras palavras ("faltou o igual", "o 11 ficou de fora"). **Não** aceite "a linha 15 está errada": o `if` está certo, o valor que chega nele é que está errado (C6 "ainda não").

### Os commits da AT05 (roteiro real)

Executado com `_fontes/codigo_a007.py testar`, num repositório igual ao do fim da Aula 6. As telas do Terminal estão no Guia do Git, seção 18 (`git_17` a `git_20`).

1. Antes de começar, `git log --oneline` mostra os 5 commits das Aulas 5 e 6, e `git status` mostra `nothing to commit, working tree clean`.
2. Depois do passo 1 da Parte A, `git status` mostra `modified:   SA2_AlertaP07/Program.cs`. Com `git add .` e `git commit -m "Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL"`: `1 file changed, 8 insertions(+), 3 deletions(-)`.
3. Depois do passo 2: `git commit -m "Recusa leituras fora da faixa do sensor"`: `1 file changed, 7 insertions(+), 2 deletions(-)`.
4. Na Parte C, `git status` mostra `modified:   SA2_Fluxograma_P07.drawio`. Com `git add SA2_Fluxograma_P07.drawio` e `git commit -m "Fluxograma com as três faixas e a recusa"`: `1 file changed, 1 insertion(+), 1 deletion(-)`. No roteiro, o arquivo foi gravado pelo script de teste. No computador do aluno, o número de linhas pode ser outro, porque depende de como o draw.io salva o arquivo: o que importa é o `1 file changed`.
5. `git log --oneline` final, saída real:

```text
8969c42 Fluxograma com as três faixas e a recusa
332447d Recusa leituras fora da faixa do sensor
1103b9c Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL
8f5d9ce Classifica a leitura da P-07 em CRÍTICO ou não
738bc22 Fluxograma da faixa CRÍTICO da P-07
643c0df Mostra as horas efetivas
6ec5529 Acrescenta o nome da autora no cabeçalho
239e451 Versão entregue da SA1
```

6. `git status`: `nothing to commit, working tree clean`.

---

## 6. AT06 — Complementar: o nível do jogador com recusa

Solução (`Codigo/AT06_NivelComRecusa_solucao`): a AT02 com a pergunta `if (xp < 0)` na frente, e a do OURO passando a `else if`.

| XP | Saída real |
|---|---|
| -10 | XP inválido: o XP não pode ser negativo. |
| 0 | Nível: INICIANTE |
| 99 | Nível: INICIANTE |
| 100 | Nível: BRONZE |
| 1500 | Nível: OURO |

**Pergunta.** Resposta: **neste programa, -10 ainda seria recusado** (teste real com a recusa como último `else if`: -10 deu `XP inválido`). -10 não passa em nenhuma pergunta de nível, então chega à recusa. Mas isso é sorte da regra: na P-07, 500 °C passa no teste do CRÍTICO e nunca chega à recusa (teste real, Material Teórico, seção 6). Por isso, o costume é a recusa **primeiro**. Sem recusa nenhuma, -10 dá `Nível: INICIANTE` (teste real).

Aceite as duas respostas ("seria recusado do mesmo jeito" ou "daria certo aqui, mas não na P-07"); o ponto da conversa é a comparação com a P-07.

---

## 7. Versões com erro testadas (para mostrar ou para reconhecer)

| Versão | O que muda | Teste real | Onde aparece |
|---|---|---|---|
| Barra na ordem errada | `energia <= 25` antes de `energia <= 0` | 0 e -5 → `Barra: PERIGO (vermelha)` | Demonstração (E2); Material Teórico, seção 4 |
| Bateria na ordem trocada | `bateria <= 20` antes de `bateria <= 5` | 3, 5, 0 e -1 → `1 - Bateria fraca` | AT01, rodadas 9 e 10 |
| Estrelas da fase | 300 antes de 600 e 900 | 950, 600 e 300 → `Estrelas: 1` | AT03 e AT04 |
| Nível com o BRONZE antes da PRATA | `xp >= 100` antes de `xp >= 500` | 999 e 500 → `Nível: BRONZE`; 1200 → `Nível: OURO` | AT02, erros que vão aparecer |
| Nível com o `else if` depois do `else` | o `else if (xp >= 500)` escrito depois do `else` | não compila: CS8641 "'else' não pode iniciar uma instrução" (com CS1003 e CS1525 na mesma linha) | AT02, erros que vão aparecer |
| P-07 com a ATENÇÃO primeiro | `>= 70 \|\| >= 7` antes de `>= 85 \|\| >= 11` | leituras 8 (90,0 e 12,5), 10 (86,0 e 8,0) e 5 (85,0 e 2,0) → `Faixa: ATENÇÃO` | Critérios, casos de dúvida; Material Teórico, seção 11 |
| P-07 com a recusa no fim | a recusa como último `else if` | 500 e 4,0 → `Faixa: CRÍTICO`; -300 e 4,0 → `Leitura inválida` | Material Teórico, seção 6 |
| P-07 com `<=` e `>=` na recusa | `temperatura <= 0 \|\| temperatura >= 150 ...` | 0 e 0 → `Leitura inválida`; 150,0 e 50,0 → `Leitura inválida`; 60,0 e 4,0 → `Faixa: NORMAL` | Critérios, casos de dúvida |
| Versão antiga | `vibracao > 11` | só T7 (= leitura 7) sai errada: `Faixa: ATENÇÃO` | AT05, Parte D |
| Letras no lugar do número | `abc` na temperatura | `Unhandled exception. System.FormatException: The input string 'abc' was not in a correct format.` | Material Teórico, seções 6 e 11 |

---

## 8. Verifique o que aprendeu (Material Teórico, seção 15)

1. Duas perguntas: 26 ≤ 0? Não. 26 ≤ 25? Não. Aparece `Barra: OK (verde)` (saída real).
2. `FIM DE JOGO` (saída real). Uma pergunta só: -5 ≤ 0 já dá Sim.
3. Porque, se não foi vitória (`>`) nem empate (`==`), só sobra a derrota.
4. Porque todo valor ≤ 0 também é ≤ 25: a primeira pergunta pega esse valor, e a do FIM DE JOGO nunca é feita.
5. A leitura 8 (90,0 e 12,5) também passa no teste da ATENÇÃO (90 ≥ 70). Se a ATENÇÃO viesse primeiro, ela mostraria ATENÇÃO (teste real), e a prensa crítica não pararia.
6. `vibracao < 0 || vibracao > 50`.
7. Porque 500 é ≥ 85: se a recusa viesse depois, o programa mostraria CRÍTICO (teste real) antes de chegar a ela.
8. Linha 4: mostra o pedido. Linha 5: `energia` = 0. Linha 7: 0 ≤ 0? **Sim**. Linha 9: mostra `FIM DE JOGO`. O `else if` (linha 11) e o `else` (linha 15) são pulados.
9. A **próxima** linha a ser executada. Ela **ainda não** foi executada.
10. **Iniciar Depuração (F5)** liga o depurador: o programa para nos pontos de interrupção. **Iniciar Sem Depurar (Ctrl+F5)** executa sem o depurador e não para.

---

## 9. Demonstração do docente (E2) — a barra de energia completa

Projeto `../Demonstracao_BarraCompleta`: a barra da Aula 6 (PERIGO ou OK), e o docente escreve o FIM DE JOGO ao vivo. O roteiro está no Guia do docente, seção 3 (E2).

- **Antes da mudança**, saídas reais: 80 → `Barra: OK (verde)`; 25 e **0** → `Barra: PERIGO (vermelha)`. Com energia 0, o personagem já perdeu, e a barra só diz PERIGO.
- **Primeira tentativa (o erro proposital):** o docente acrescenta `else if (energia <= 0)` **depois** do `if (energia <= 25)`. Saídas reais: 0 e -5 → `Barra: PERIGO (vermelha)`. O FIM DE JOGO não aparece nunca.
- **Correção:** o docente troca a ordem (o FIM DE JOGO primeiro). É o código do exemplo pronto `Codigo_Fonte/Exemplo_BarraCompleta`. Saídas reais: 80 e 26 → `Barra: OK (verde)`; 25 e 1 → `Barra: PERIGO (vermelha)`; 0 e -5 → `FIM DE JOGO`.
