# Gabarito — Aula 6 (LOG-A006) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 22/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a006.py testar`).
>
> - Os 15 programas (exemplos, pontos de partida, passos intermediários e soluções) compilaram com **0 erros e 0 avisos**.
> - A aluna dos testes, Ana Souza, é fictícia.
> - **Os códigos dos commits (por exemplo, `9987785`) são diferentes em cada computador**, porque dependem do autor e da hora.
>
> Soluções prontas: pasta `Codigo` (projetos C#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — Jogo: verdadeiro ou falso?

As rodadas estão nos slides 14 a 24, uma por slide. **A resposta não está no slide**: ela fica nas anotações do slide, porque o PDF da apresentação vai para os alunos. O docente diz a resposta, marca o placar e volta ao slide 10 (tabela-verdade) quando precisar explicar.

| Rodada | Variáveis | Condição | Resposta | Por quê (o que dizer na conferência) |
|---|---|---|---|---|
| 1 | `vidas = 3` | `vidas > 0` | **V** | 3 é maior que 0. |
| 2 | `pontos = 21` | `pontos >= 21` | **V** | "Maior **ou igual**": 21 é igual a 21. |
| 3 | `pontos = 21` | `pontos > 21` | **F** | 21 não é maior que 21. É a pegadinha do limite. |
| 4 | `gols = 2` | `gols == 3` | **F** | 2 não é igual a 3. |
| 5 | `energia = 0` | `energia != 0` | **F** | A energia **é** 0, então "é diferente de 0?" é falso. |
| 6 | `moedas = 120`, `energia = 0` | `moedas >= 100 && energia > 0` | **F** | V **E** F = F (Material Teórico, seção 7). |
| 7 | `amarelos = 1`, `vermelhos = 1` | `amarelos >= 2 \|\| vermelhos >= 1` | **V** | F **OU** V = V: o vermelho basta. |
| 8 | `minutos = 10`, `pontos = 15` | `minutos >= 10 && pontos >= 21` | **F** | V **E** F = F. Prepara o erro da AT04. |
| 9 | `nivel = 5` | `!(nivel == 5)` | **F** | `nivel == 5` é V; o `!` inverte para F. |
| 10 | `temperatura = 85.0`, `vibracao = 2.0` | `temperatura >= 85 \|\| vibracao >= 11` | **V** | V **OU** F = V. É a leitura 5 da P-07: CRÍTICO. |

**Rodada bônus** (cartões E e OU):

| Item | Regra no slide | Resposta | Por quê |
|---|---|---|---|
| A | "Para entrar no time da escola, o aluno precisa estar matriculado ___ ter a autorização dos responsáveis." | **E** | As duas coisas são exigidas. |
| B | "A partida de basquete 3x3 termina quando o tempo chega a 10 minutos ___ quando um time chega a 21 pontos." | **OU** | Basta uma (é a regra da AT04). |
| C | "A prensa P-07 está NORMAL quando a temperatura é menor que 70 °C ___ a vibração é menor que 7 mm/s." | **E** | Os dois sensores precisam estar abaixo (é a AT06). |

**Pergunta de desempate:** com `gols = 3`, qual é o resultado de `gols >= 3 && gols <= 3`? Resposta: **V** (3 ≥ 3 é V e 3 ≤ 3 é V; V E V = V).

**Erros mais prováveis:** as rodadas 3 (`>` com o valor do limite), 5 (o `!=` com o valor igual) e 9 (o `!`). Se muitas equipes errarem a 3, retome a diferença entre `>` e `>=` na E3, com a barra de energia (energia 25 e 26).

---

## 2. AT02 — Prática guiada: o bônus do artilheiro

**Arquivo inicial** (3 gols e 0 assistências), saída real:

```text
=== Campeonato de futsal da escola ===
Gols do jogador na partida: 3
Assistências do jogador na partida: 0
Fim da partida.
```

**Passo 1** (`if (gols >= 3)`):

- 3 gols e 0 assistências → "Bônus do artilheiro: +10 pontos no ranking!" e "Fim da partida.";
- 1 gol e 2 assistências → só "Fim da partida.". Pela regra, deveria haver bônus: é o gancho para o passo 2.

**Passo 2** (`if (gols >= 3 || assistencias >= 2)`):

- 1 gol e 2 assistências → bônus;
- 2 gols e 1 assistência → só "Fim da partida." (não aparece nada sobre o bônus: é o gancho para o passo 3).

**Passo 3: a solução** (`Codigo/AT02_BonusArtilheiro_solucao`):

```csharp
if (gols >= 3 || assistencias >= 2)
{
    Console.WriteLine("Bônus do artilheiro: +10 pontos no ranking!");
}
else
{
    Console.WriteLine("Sem bônus nesta partida.");
}
```

| Caso | Gols | Assistências | `gols >= 3` | `assistencias >= 2` | Mensagem (saída real) |
|---|---|---|---|---|---|
| 1 | 3 | 0 | V | F | Bônus do artilheiro: +10 pontos no ranking! |
| 2 | 1 | 2 | F | V | Bônus do artilheiro: +10 pontos no ranking! |
| 3 | 2 | 1 | F | F | Sem bônus nesta partida. |
| 4 | 0 | 0 | F | F | Sem bônus nesta partida. |
| 5 | 4 | 3 | V | V | Bônus do artilheiro: +10 pontos no ranking! |

Tela real do caso 3:

```text
=== Campeonato de futsal da escola ===
Gols do jogador na partida: 2
Assistências do jogador na partida: 1
Sem bônus nesta partida.
Fim da partida.
```

**Pergunta:** "Fim da partida." aparece em **todos** os casos. Ela está fora do `if/else` e roda sempre. Aceite também a resposta "nenhum caso". Se o aluno disser que ela some num caso, ele colocou a linha dentro do `else`: peça que execute o caso 1 e veja.

---

## 3. AT03 — O fluxograma do bônus do artilheiro

Arquivo: `drawio/AT03_BonusArtilheiro_solucao.drawio`.

![Solução da AT03](img/at03_solucao.png)

Conferência F1 a F4:

- **F1:** Início e Fim no oval.
- **F2:** o título, as 2 leituras e as 3 mensagens no paralelogramo.
- **F3:** o losango "gols ≥ 3 OU assistências ≥ 2?", com as setas **Sim** e **Não**.
- **F4:** a ordem é a do código, e os dois caminhos chegam a "Mostrar "Fim da partida."" antes do Fim.

Aceite também:

- a pergunta escrita como no código (`gols >= 3 || assistencias >= 2?`);
- as setas Sim para a direita e Não para baixo, ou o contrário, desde que tenham rótulo.

Erros mais comuns:

- **o losango sem a pergunta**, só com "Decisão";
- **setas sem rótulo**;
- **"Fim da partida." só num dos caminhos**: o desenho diz que, sem bônus, a mensagem não aparece, e o código diz que aparece sempre;
- **retângulo no lugar do paralelogramo nas mensagens.** O retângulo é processamento (Aula 2): mostrar na tela é entrada e saída.

---

## 4. AT04 — Fim da partida de basquete 3x3: caça aos erros

O programa entregue tem a condição `if (minutos >= 10 && pontos > 21)`.

| Caso | Minutos | Pontos | Deveria aparecer | Apareceu (antes) | Apareceu (depois) |
|---|---|---|---|---|---|
| 1 | 10 | 15 | FIM DE JOGO! | A partida continua. | FIM DE JOGO! |
| 2 | 7 | 21 | FIM DE JOGO! | A partida continua. | FIM DE JOGO! |
| 3 | 10 | 21 | FIM DE JOGO! | A partida continua. | FIM DE JOGO! |
| 4 | 5 | 12 | A partida continua. | A partida continua. | A partida continua. |
| 5 | 10 | 22 | FIM DE JOGO! | FIM DE JOGO! | FIM DE JOGO! |

Todas as saídas da tabela são reais.

**Os 2 erros:**

1. `&&` no lugar de `||`. A regra diz "OU": basta uma das condições.
2. `> 21` no lugar de `>= 21`. "Chega a 21" inclui o 21.

**Correção** (`Codigo/AT04_FimDePartida_corrigido`):

```csharp
if (minutos >= 10 || pontos >= 21)
```

**Qual caso mostrou cada erro?**

- O caso 1 (10 minutos e 15 pontos) mostra o erro do `&&`: o tempo acabou, mas os pontos não chegaram a 21, e o E exige as duas.
- O caso 2 (7 minutos e 21 pontos) mostra o erro do `>`. Teste real: corrigindo **só** o `&&`, o caso 2 ainda dá "A partida continua.", porque 21 não é maior que 21. Corrigindo os dois, dá FIM DE JOGO!.

**Por que o caso 5 engana:** com 10 minutos e 22 pontos, o programa errado acerta. Quem testa só "um caso que parece normal" não encontra o erro. Esse é o argumento para os casos de teste com valores-limite (a SA2 pede 70; 85; 7; 11).

---

## 5. AT05 — Desafio da SA2: CRÍTICO ou não

### Parte A

1. **OU**: a regra diz que basta **um** dos sensores passar do limite ("qualquer um dos sensores aciona a faixa", LOG-SA2-CR02).
2. Tabela-verdade:

| A (temp. ≥ 85) | B (vibr. ≥ 11) | A OU B | Faixa | Leitura da Aula 5 |
|---|---|---|---|---|
| V | V | V | CRÍTICO | 8 (90,0 e 12,5) |
| V | F | V | CRÍTICO | 5 (85,0 e 2,0) ou 10 (86,0 e 8,0) |
| F | V | V | CRÍTICO | 7 (72,0 e 11,0) |
| F | F | F | NÃO CRÍTICO | 1, 2, 3, 4, 6 ou 9 |

3. Com **E**, só a leitura 8 continuaria CRÍTICA. As leituras **5, 7 e 10** deixariam de ser. Isso é **ruim** para a prensa: a 5 está com o óleo a 85 °C e a 7 com vibração de 11 mm/s, e o programa não avisaria a manutenção. O teste real com `&&` (`SA2_AlertaP07_com_E`) deu NÃO CRÍTICO nas leituras 5 e 7 e CRÍTICO na 8.

### Parte B — o fluxograma

Arquivo: `drawio/AT05_P07_Critico_solucao.drawio`.

![Solução da AT05, Parte B](img/at05_solucao.png)

Aceite a pergunta do losango escrita de outras formas, desde que tenha as duas condições e o OU:

- "temperatura ≥ 85 OU vibração ≥ 11?";
- `temperatura >= 85 || vibracao >= 11?`.

Os erros mais comuns são os mesmos da AT03.

**Fluxograma com dois losangos**, um para cada sensor: o Não do primeiro leva ao segundo, e os dois Sim levam a "Faixa: CRÍTICO". Esse desenho também atende S2, desde que siga a ordem do código do aluno. Mas, se o código do aluno tem um `if` só, com `||`, o fluxograma com dois losangos **não** corresponde ao código (LOG-SA2-CR03). Peça que ele escolha um dos dois e deixe os dois iguais.

### Parte C — o programa

Solução (`Codigo/SA2_AlertaP07/Program.cs`), depois do ponto de partida:

```csharp
if (temperatura >= 85 || vibracao >= 11)
{
    Console.WriteLine("Faixa: CRÍTICO");
}
else
{
    Console.WriteLine("Faixa: NÃO CRÍTICO");
}
```

O código completo, como aparece no Visual Studio:

![O Program.cs da SA2 no Visual Studio](../../img/vs_sa2_codigo.png)

| Leitura | Temperatura | Vibração | Faixa esperada | Saída real |
|---|---|---|---|---|
| 4 | 84,9 | 6,5 | NÃO CRÍTICO | Faixa: NÃO CRÍTICO |
| 5 | 85,0 | 2,0 | CRÍTICO | Faixa: CRÍTICO |
| 6 | 60,0 | 7,0 | NÃO CRÍTICO | Faixa: NÃO CRÍTICO |
| 7 | 72,0 | 11,0 | CRÍTICO | Faixa: CRÍTICO |
| 8 | 90,0 | 12,5 | CRÍTICO | Faixa: CRÍTICO |

As outras leituras, também testadas: 1, 2, 3 e 9 → NÃO CRÍTICO; 10 → CRÍTICO.

Tela real da leitura 7:

```text
==============================================
  METALÚRGICA HORIZONTE
  Alerta de condição - Prensa P-07
==============================================
Temperatura do óleo (°C): 72,0
Vibração (mm/s): 11,0
Faixa: CRÍTICO
```

**A leitura 6 é NÃO CRÍTICO hoje**, mas na regra completa ela é ATENÇÃO (7,0 ≥ 7). Se um aluno perguntar, confirme: a faixa ATENÇÃO entra na Aula 7. Hoje o programa só separa o que é CRÍTICO.

**Erros testados** (para reconhecer na hora):

| O aluno escreveu | Saída real | Leituras que denunciam |
|---|---|---|
| `temperatura >= 85 && vibracao >= 11` | Leituras 5 e 7: NÃO CRÍTICO; leitura 8: CRÍTICO | 5 e 7 |
| `temperatura > 85 \|\| vibracao > 11` | Leituras 5 e 7: NÃO CRÍTICO | 5 e 7 (os dois limites) |
| Certo, mas digitou `84.9` com ponto | Leitura 4: **CRÍTICO** (o programa leu 849) | 4 |

### Os commits da AT05 (roteiro real)

Antes (Aula 5): `git log --oneline` com 3 commits e `git status` com `working tree clean`.

**Commit do fluxograma:**

```text
[master 9987785] Fluxograma da faixa CRÍTICO da P-07
 1 file changed, 1 insertion(+)
 create mode 100644 SA2_Fluxograma_P07.drawio
```

**Projeto novo:**

- `dotnet sln add SA2_AlertaP07` responde: `O projeto ‘SA2_AlertaP07\SA2_AlertaP07.csproj’ foi adicionado à solução.`;
- o `git status` mostra `modified: SA1_FechamentoTurno.slnx` e `SA2_AlertaP07/` em `Untracked files`;
- o `.slnx` passa a ter as duas linhas:

```text
<Solution>
  <Project Path="SA1_FechamentoTurno/SA1_FechamentoTurno.csproj" />
  <Project Path="SA2_AlertaP07/SA2_AlertaP07.csproj" />
</Solution>
```

**Commit do código** (depois do `git add .`, o `git status` mostra 3 arquivos em `Changes to be committed`: o `.slnx` modificado e os 2 novos):

```text
[master c16a819] Classifica a leitura da P-07 em CRÍTICO ou não
 3 files changed, 33 insertions(+)
 create mode 100644 SA2_AlertaP07/Program.cs
 create mode 100644 SA2_AlertaP07/SA2_AlertaP07.csproj
```

**Histórico final:**

```text
c16a819 Classifica a leitura da P-07 em CRÍTICO ou não
9987785 Fluxograma da faixa CRÍTICO da P-07
d347c78 Mostra as horas efetivas
d368d56 Acrescenta o nome da autora no cabeçalho
30b7f05 Versão entregue da SA1
```

**`git ls-files`** (7 arquivos): `.gitignore`, `SA1_FechamentoTurno.slnx`, `SA1_FechamentoTurno/Program.cs`, `SA1_FechamentoTurno/SA1_FechamentoTurno.csproj`, `SA2_AlertaP07/Program.cs`, `SA2_AlertaP07/SA2_AlertaP07.csproj`, `SA2_Fluxograma_P07.drawio`.

**Por que não aparecem `bin` e `obj` da SA2:** o `.gitignore` da Aula 5 (modelo `dotnet new gitignore`) vale para todas as pastas do repositório. Se aparecerem, o aluno não tem o `.gitignore` gravado (item R6 da Aula 5).

---

## 6. AT06 — Complementar: quando a prensa está NORMAL?

Solução (`Codigo/AT06_PrensaNormal_solucao`):

```csharp
if (temperatura < 70 && vibracao < 7)
{
    Console.WriteLine("NORMAL");
}
else
{
    Console.WriteLine("Não está NORMAL: ATENÇÃO ou CRÍTICO (as duas faixas entram na Aula 7).");
}
```

Saídas reais com as 10 leituras:

- leituras 1 e 3 → `NORMAL`;
- as outras 8 → a mensagem do `else`.

As leituras 2 (70,0) e 6 (7,0) estão exatamente no limite e **não** são NORMAL: `70 < 70` é falso.

**Pergunta** (exemplo de resposta): "Para estar NORMAL, os **dois** sensores precisam estar abaixo do limite, então é E. Para ser CRÍTICO, basta **um** sensor passar do limite, então é OU."

Aceite também a observação de que uma condição é o contrário da outra, com outros limites. É uma ideia que a Aula 7 aproveita.

---

## 7. Verifique o que aprendeu (Material Teórico, seção 17)

1. `vidas > 0` → **false**; `vidas == 0` → **true**.
2. `pontos = 21` **guarda** 21 na variável (atribuição); `pontos == 21` **pergunta** se vale 21 (comparação, resultado `true` ou `false`).
3. No `&&`, só é verdadeiro quando **as duas** são verdadeiras; no `||`, só é falso quando **as duas** são falsas.
4. Não: `energia > 0` é falso, e no E basta uma falsa para o resultado ser falso. A tela mostra "Ainda não: tente de novo.".
5. Não: `amarelos >= 2` é falso e `vermelhos >= 1` é falso; F OU F = F. "O jogador continua em quadra."
6. "Barra: OK (verde)" e "Fim da verificação." O aviso não aparece, porque 26 não é ≤ 25.
7. **Sim** e **Não**.
8. `temperatura >= 85 || vibracao >= 11`.
9. Porque basta um sensor no limite. Na leitura 5, a temperatura é 85 (V) e a vibração 2,0 (F): com `||`, V OU F = V, CRÍTICO, que está certo. Com `&&`, V E F = F, e a prensa crítica passaria sem alerta.
10. Ele digitou com ponto, e o programa leu **849** (o ponto é separador de milhar no computador em português). Tem de digitar `84,9`.

---

## 8. Demonstração do docente (E3) — passa de fase?

Projeto `../Demonstracao_PassaDeFase`: as leituras já estão prontas e o docente escreve a decisão ao vivo.

- **Antes da decisão** (120 moedas e energia 50): o programa só mostra as duas perguntas e termina. Saída real.
- **Depois da decisão:** é o código da seção 7 do Material Teórico. O roteiro com as 4 execuções está no Guia do docente, seção 3 (E3).

Saídas reais do exemplo pronto (`Codigo_Fonte/Exemplo_PassaDeFase`):

| Moedas | Energia | Saída |
|---|---|---|
| 120 | 50 | PASSOU DE FASE! |
| 100 | 1 | PASSOU DE FASE! |
| 99 | 80 | Ainda não: tente de novo. |
| 150 | 0 | Ainda não: tente de novo. |

**Teste do erro proposital** (para a E3, se der tempo). Testes reais com o `;` depois do `)` do `if`:

- no "Passa de fase?", que tem `else`: o programa **não compila**; entre os erros está o CS8641 "'else' não pode iniciar uma instrução";
- num `if` **sem** `else` (o aviso da barra de energia): compila só com o aviso CS0642 "Instrução empty possivelmente incorreta", e o bloco passa a rodar **sempre**. Com energia 80, o aviso "procure um item de cura!" apareceu.

Chave `}` faltando antes do `else` (teste real na AT02): CS1513 "} esperada", no fim do arquivo, e CS8641, no `else`.
