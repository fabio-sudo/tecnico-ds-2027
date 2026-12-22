# Gabarito — Aula 4 (LOG-A004) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.** Os projetos de solução estão em `Codigo/`. As telas de código são capturas reais do Visual Studio 2026, feitas em 18/12/2026 com os projetos desta pasta (imagens em `../img/`). As saídas de console são as saídas reais dos programas, executados com o .NET SDK 10.0.100 com as entradas indicadas (o texto depois dos dois-pontos nas linhas de pergunta é o que foi digitado).

---

## 1. AT01 — Que tipo de variável?

| Item | Resposta | Comentário |
|---|---|---|
| 1 | `int` | Gols são contados: número inteiro. |
| 2 | `double` | 42,5 tem casa decimal. |
| 3 | `string` | Texto. |
| 4 | `const int` | Inteiro que nunca muda no programa. Aceite `int` com a explicação "é sempre 3", mas mostre que o certo é constante. |
| 5 | `double` | 1,82 tem casas decimais. |
| 6 | `int` | Contagem. |
| 7 | F | O `=` guarda o valor da direita na variável da esquerda. |
| 8 | V | `int` dividido por `int` corta as casas decimais: 61 ÷ 3 = 20,33… vira 20. |
| 9 | F | Nome não pode ter espaço. Certo: `pecasProduzidas`. |
| 10 | F | Constante não muda. Tentar mudar dá o erro CS0131. |

---

## 2. AT02 — O aproveitamento no futsal

**Passo 3 (primeira versão, com `gols / chutes * 100`):** saída real:

```text
Chutes: 12
Gols: 3
Aproveitamento: 0,0 %
```

Na calculadora: 3 ÷ 12 × 100 = 25.

**Passo 4 (explicação esperada):** `gols` e `chutes` são `int`; `3 / 12` é divisão de inteiros e dá 0 (corta o 0,25); 0 × 100 = 0. Guardar o resultado num `double` não ajuda: a conta já foi feita com inteiros.

**Passo 5 (corrigido, `gols * 100.0 / chutes`):** `Codigo/AT02_Aproveitamento`.

![Solução da AT02 no editor](../img/tutorial_01_at02_solucao_codigo.png)

```text
Chutes: 12
Gols: 3
Aproveitamento: 25,0 %
```

**Passo 6:** 15 chutes e 4 gols: 4 × 100 ÷ 15 = 26,666… → o programa mostra **26,7 %** (conferido).

---

## 3. AT03 — A pontuação na corrida do videogame

`Codigo/AT03_PontuacaoCorrida`:

![Solução da AT03 no editor](../img/tutorial_02_at03_solucao_codigo.png)

| Caso | Entradas | Saída real |
|---|---|---|
| A | 5, 37, 4 | `Pontos: 537` · `Voltas sem batida: 80,0 %` |
| B | 3, 15, 2 | `Pontos: 315` · `Voltas sem batida: 66,7 %` |

**Erros típicos:** `voltasSemBatida / voltas * 100` (mostra 0,0 % nos dois casos); `PontosPorVolta` declarado sem `const`; pontos com os parênteses errados, `(voltas + moedas) * 100` (caso A: 4200).

---

## 4. AT04 — Caça aos erros de cálculo: a campanha do time

**Esperado (à mão):**

| Caso | Entradas | Jogos | Pontos | Aproveitamento |
|---|---|---|---|---|
| A | 5, 2, 3 | 10 | 5 × 3 + 2 = 17 | 17 × 100 ÷ 30 = 56,7 % |
| B | 10, 0, 0 | 10 | 30 | 30 × 100 ÷ 30 = 100,0 % |
| C | 0, 3, 1 | 4 | 3 | 3 × 100 ÷ 12 = 25,0 % |

**Obtido com o programa do colega** (saídas reais):

| Caso | Pontos obtidos | Aproveitamento obtido |
|---|---|---|
| A | 11 | 0,0 % |
| B | 10 | 0,0 % |
| C | 9 | 0,0 % |

**Os 2 erros** (`Codigo_Fonte/AT04_CampanhaComErros`, linhas 14 e 15):

| Linha | Estava | O que estava errado | Corrigido |
|---|---|---|---|
| 14 | `int pontos = vitorias + empates * PontosPorVitoria;` | Multiplicou o empate por 3, e não a vitória. | `int pontos = vitorias * PontosPorVitoria + empates;` |
| 15 | `double aproveitamento = pontos / (jogos * PontosPorVitoria) * 100;` | Divisão de inteiros antes de multiplicar por 100: sempre 0 quando os pontos são menos que o máximo. | `double aproveitamento = pontos * 100.0 / (jogos * PontosPorVitoria);` |

Programa corrigido (`Codigo/AT04_Campanha_corrigido`):

![AT04 corrigido no editor](../img/tutorial_04_at04_corrigido_codigo.png)

Saídas reais do corrigido: A → `Pontos: 17` · `56,7 %`; B → `30` · `100,0 %`; C → `3` · `25,0 %`.

**Por que testar os três casos depois de cada correção** (conferido com as duas correções separadas):

| Correção feita | Caso A | Caso B | Caso C |
|---|---|---|---|
| Só o erro da linha 14 | 17 · **0,0 %** | 30 · **100,0 %** (parece certo) | 3 · **0,0 %** |
| Só o erro da linha 15 | 11 · 36,7 % | 10 · 33,3 % | 9 · 75,0 % |

Com só o primeiro erro corrigido, o caso B fica certo "por acaso" (30 ÷ 30 = 1 exato). Quem testa só o caso B acha que acabou.

---

## 5. AT05 e AT07 — Prova prática da SA1

### Código de referência (`Codigo/SA1_FechamentoTurno`)

Início do código no Visual Studio (linhas 1 a 27):

![Solução da SA1 no editor, linhas 1 a 27](../img/tutorial_05_sa1_solucao_codigo_inicio.png)

Código completo:

```csharp
// Fechamento do turno - versão 2 (Aula 4, entrega da SA1)
// Metalúrgica Horizonte (empresa fictícia)
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 120;       // peças boas por hora

Console.WriteLine("==============================================");
Console.WriteLine("  METALÚRGICA HORIZONTE");
Console.WriteLine("  Fechamento do turno - Linha de estampagem");
Console.WriteLine("==============================================");
Console.WriteLine("Bem-vindo(a) ao fechamento do turno.");
Console.WriteLine();

// Entrada: os números da ficha do turno
Console.Write("Peças produzidas: ");
int pecasProduzidas = Convert.ToInt32(Console.ReadLine());
Console.Write("Peças refugadas: ");
int pecasRefugadas = Convert.ToInt32(Console.ReadLine());
Console.Write("Minutos de parada: ");
int minutosParada = Convert.ToInt32(Console.ReadLine());

// Processamento: os quatro indicadores
int pecasBoas = pecasProduzidas - pecasRefugadas;
double percentualRefugo = pecasRefugadas * 100.0 / pecasProduzidas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double producaoPorHora = pecasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = pecasBoas * 100.0 / metaDoTurno;

// Saída
Console.WriteLine();
Console.WriteLine("RESULTADO DO TURNO");
Console.WriteLine($"Peças boas: {pecasBoas}");
Console.WriteLine($"Percentual de refugo: {percentualRefugo:F1} %");
Console.WriteLine($"Produção por hora efetiva: {producaoPorHora:F1} peças/h");
Console.WriteLine($"Atingimento da meta: {percentualMeta:F1} %");
```

**Também está certo:** `percentualMeta = pecasBoas * 100.0 / 960;` ou `pecasBoas / 960.0 * 100`; ler os minutos de parada como `double` com `Convert.ToDouble`; nomes diferentes, desde que digam o que guardam; o cabeçalho de boas-vindas diferente da Aula 3.

### Saídas reais dos três casos

Caso 1 — Turno A (900, 27, 45):

```text
==============================================
  METALÚRGICA HORIZONTE
  Fechamento do turno - Linha de estampagem
==============================================
Bem-vindo(a) ao fechamento do turno.

Peças produzidas: 900
Peças refugadas: 27
Minutos de parada: 45

RESULTADO DO TURNO
Peças boas: 873
Percentual de refugo: 3,0 %
Produção por hora efetiva: 120,4 peças/h
Atingimento da meta: 90,9 %
```

| Caso | Entradas | Peças boas | Refugo | Produção por hora | Meta |
|---|---|---|---|---|---|
| 1 — Turno A | 900, 27, 45 | 873 | 3,0 % | 120,4 peças/h | 90,9 % |
| 2 — Turno B | 1000, 50, 0 | 950 | 5,0 % | 118,8 peças/h | 99,0 % |
| 3 — Turno C | 410, 41, 240 | 369 | 10,0 % | 92,2 peças/h | 38,4 % |

**Contas à mão (para explicar na correção):**

- Caso 1: horas efetivas = (480 − 45) ÷ 60 = 7,25 h; 873 ÷ 7,25 = 120,41…; 873 ÷ 960 × 100 = 90,94…
- Caso 2: 480 ÷ 60 = 8 h; 950 ÷ 8 = 118,75 → 118,8; 950 ÷ 960 × 100 = 98,96… → 99,0.
- Caso 3: (480 − 240) ÷ 60 = 4 h; 369 ÷ 4 = **92,25** → o C# mostra 92,2 (arredonda o meio para o número par); a calculadora e o arredondamento escolar dão 92,3. Os dois atendem CR04. Esta diferença já foi anunciada na Aula 1 (LEIA-ME da demonstração) e é discutida na E6.

### Erros típicos na prova e o que aparece na tela

Conferidos com o .NET 10, executando cada fórmula errada com os três casos:

| Erro no código | Caso 1 | Caso 2 | Caso 3 | Critério |
|---|---|---|---|---|
| `pecasRefugadas / pecasProduzidas * 100` (divisão de inteiros) | refugo 0,0 % | 0,0 % | 0,0 % | CR04 não atende |
| `(DuracaoTurnoMin - minutosParada) / 60` (sem `.0`) | **124,7** peças/h | 118,8 (parece certo) | 92,2 (parece certo) | CR04 não atende: **só o caso 1 revela** |
| Esqueceu a parada: `pecasBoas / 8.0` | **109,1** peças/h | 118,8 (parece certo) | 46,1 | CR04 não atende (mesmo erro típico da Aula 2) |
| `pecasBoas / 960 * 100` (divisão de inteiros) | meta 0,0 % | 0,0 % | 0,0 % | CR04 não atende |
| `int percentualRefugo = pecasRefugadas * 100 / pecasProduzidas;` | 3 (ou 3,0 com `:F1`) | 5 | 10 | Os valores coincidem nestes casos, mas **CR03 não atende** (percentual deve ser real) |
| `double` para peças produzidas ou refugadas (`Convert.ToDouble`) | valores certos | certos | certos | **CR03 não atende** (contagens devem ser inteiras) |
| `int MetaPorHora = 120;` sem `const` | valores certos | certos | certos | **CR03 não atende** |
| `int horasEfetivas = (480 - minutosParada) / 60.0;` | não compila: CS0266 | | | CR05 não atende até corrigir |
| Valores "fixos" no código (`double horasEfetivas = 7.25;`) | certo | errado | errado | CR04 não atende |

**Mediação (sem dar a resposta):**

- "O caso 2 conferiu e o caso 1 não. O que o caso 1 tem que o caso 2 não tem?" (a parada).
- "Quanto dá 27 dividido por 900, só com números inteiros?"
- "Qual linha calcula as horas? Faça essa conta na calculadora com o caso 1 e compare."
- "Que tipo de número é um percentual: inteiro ou com casas decimais?"

**Problemas de laboratório que não são erro do aluno:**

- **Computador em inglês:** a tela mostra `120.4` em vez de `120,4`. O valor é o mesmo: atende.
- **`FormatException`** ao digitar `1.000`, `12,5`, letras ou só Enter: execute de novo e digite só o número inteiro. A mensagem real é "The input string 'abc' was not in a correct format." (em inglês, mesmo com o Visual Studio em português).
- **O console fica atrás do Visual Studio:** clique no ícone do console na barra de tarefas antes de digitar.

### AT07 — Roteiro

O resultado esperado é o mesmo programa. As linhas-modelo do roteiro vêm dos exemplos da aula e **não** são a resposta: o aluno precisa trocar os nomes e escolher a regra certa em cada passo. Registre na ficha de observação que a prova foi feita com o roteiro.

---

## 6. AT06 — E se a linha ficou parada o turno todo?

Execução real do `SA1_FechamentoTurno` com 900, 27 e **480**:

```text
RESULTADO DO TURNO
Peças boas: 873
Percentual de refugo: 3,0 %
Produção por hora efetiva: ∞ peças/h
Atingimento da meta: 90,9 %
```

1. Horas efetivas = (480 − 480) ÷ 60 = **0**.
2. Aparece **∞** (infinito).
3. A conta divide as peças boas por zero. Com `double`, o C# não para o programa: o resultado é "infinito". (Com `int` dividido por zero o programa pararia com erro.)
4. Não faz sentido: com a linha parada o turno todo, não pode haver 900 peças produzidas. O programa deveria **conferir** os números antes de calcular e avisar o líder (por exemplo, "minutos de parada não pode ser 480 com peças produzidas"). Isso exige **decisão** (`if`), assunto da SA2. É a discussão que a SA1 pede: "turno sem parada e turno com parada total" (o caso 2 é o turno sem parada).

---

## 7. Recuperação paralela — Fechamento do turno do setor de embalagem

Solução: `Codigo/Recuperacao_Embalagem` (o aluno cria com o nome `Recuperacao_SA1_Embalagem`). Mesma estrutura da SA1, com `MetaPorHora = 200` e meta do turno 200 × 8 = 1600.

```csharp
const int DuracaoTurnoMin = 480;   // turno de 8 horas
const int MetaPorHora = 200;       // caixas boas por hora
// ... leitura de caixasMontadas, caixasDefeito e minutosParada (int) ...
int caixasBoas = caixasMontadas - caixasDefeito;
double percentualDefeito = caixasDefeito * 100.0 / caixasMontadas;
double horasEfetivas = (DuracaoTurnoMin - minutosParada) / 60.0;
double caixasPorHora = caixasBoas / horasEfetivas;
int metaDoTurno = MetaPorHora * DuracaoTurnoMin / 60;
double percentualMeta = caixasBoas * 100.0 / metaDoTurno;
```

| Caso | Entradas | Caixas boas | Defeito | Caixas por hora | Meta |
|---|---|---|---|---|---|
| 1 | 1500, 30, 60 | 1470 | 2,0 % | 210,0 caixas/h | 91,9 % |
| 2 | 1800, 90, 0 | 1710 | 5,0 % | 213,8 caixas/h | 106,9 % |
| 3 | 600, 48, 180 | 552 | 8,0 % | 110,4 caixas/h | 34,5 % |

Saídas reais do programa de referência. No caso 2, 1710 ÷ 8 = 213,75: o C# mostra 213,8 e a calculadora também (aqui o arredondamento para o par também sobe). O caso 2 passa de 100 % da meta: bom momento para perguntar ao aluno se isso é possível (é: a embalagem produziu acima da meta).

---

## 8. Material Teórico — "Verifique o que aprendeu"

1. (a) `int`; (b) `double`; (c) `string`.
2. `7 / 2` mostra **3** (divisão de inteiros). `7 / 2.0` mostra **3,5** (conferido).
3. `3 / 12` com inteiros dá 0, e 0 × 100 = 0. Corrigir: `gols * 100.0 / chutes`.
4. A primeira linha mostra a pergunta sem pular linha; a segunda espera a pessoa digitar e apertar Enter, transforma o texto em número inteiro e guarda em `idade`.
