# Gabarito — Aula 2 (LOG-A002) · v0.1

> **USO EXCLUSIVO DO DOCENTE. Não distribuir aos alunos nem copiar para as pastas de material do aluno.**
> Dados fictícios de `_fontes/sa1_dados.py`. Fluxogramas e pseudocódigos gerados por `_fontes/drawio_a002.py`; os fluxogramas foram abertos e renderizados no draw.io em 18/12/2026. Arquivos das soluções: `drawio/` e `pseudocodigo/`, nesta pasta; imagens em `img/`.

---

## 1. AT01 — Qual é o símbolo?

| Passo | Resposta |
|---|---|
| 1. Início | **O** |
| 2. Ler os gols marcados | **P** |
| 3. Calcular o saldo de gols | **R** |
| 4. Mostrar o saldo na tela | **P** |
| 5. Digitar o nome do jogador no videogame | **P** (é uma entrada: o jogador informa um dado) |
| 6. Somar os pontos das duas fases | **R** |
| 7. Ler as peças produzidas | **P** |
| 8. Fim | **O** |

Erro mais provável: o item 5 marcado como R. Pergunte: "quem fornece o nome, o jogador ou a conta?"

---

## 2. AT02 — Transformar em fluxograma

Arquivo de solução: `drawio/AT02_Dois_Turnos_solucao.drawio`.

![Solução da AT02](img/at02_solucao.png)

Também está certo: paralelogramos e retângulo com outra cor ou outro tamanho, desde que o **formato** esteja certo. Errado: deixar uma caixa arredondada da Aula 1; perder uma seta na troca.

---

## 3. AT03 — Pseudocódigo da pontuação no videogame

Arquivo de solução: `pseudocodigo/AT03_pontuacao_videogame_solucao.txt`.

```text
algoritmo pontuacao_videogame
inicio
    leia pontos_fase1
    leia pontos_fase2
    total <- pontos_fase1 + pontos_fase2
    escreva total
fim
```

**Teste:** `pontos_fase1` = 1.500; `pontos_fase2` = 2.300; `total` = 3.800; tela: 3.800.

**Também está certo:** outros nomes, desde que sem espaço e sem acento e que digam o que é o dado (`fase_1`, `pontos_total`); comentário `//` no início. **Errado:** `leia pontos da fase 1` (espaços); `total <- ...` antes dos `leia`; faltar `escreva`.

---

## 4. AT04 — Caça aos erros

Arquivo corrigido: `drawio/AT04_Inspecao_corrigido.drawio`.

![Solução da AT04](img/at04_corrigido.png)

| Erro | O que estava errado | Correção |
|---|---|---|
| 1 — Símbolo | "Ler a espessura medida (mm)" estava num **retângulo** | É uma entrada: **paralelogramo** |
| 2 — Ordem | "Mostrar a diferença" vinha **antes** de "Calcular diferença" | Calcular primeiro, depois mostrar |
| 3 — Conexão | Faltava a seta entre "Ler o código do lote" e "Ler a espessura medida" | Ligar as duas formas |

**Teste:** espessura medida = 2,3 mm; diferença = 2,3 − 2,0 = **0,3 mm**.

---

## 5. AT05 e AT07 — Fechamento do turno (versão 1)

Arquivos de solução: `drawio/AT05_Fechamento_solucao.drawio` e `pseudocodigo/AT05_fechamento_solucao.txt`.

![Solução da AT05 e da AT07](img/at05_solucao.png)

```text
algoritmo fechamento_do_turno
inicio
    leia pecas_produzidas
    leia pecas_refugadas
    pecas_boas <- pecas_produzidas - pecas_refugadas
    percentual_refugo <- pecas_refugadas / pecas_produzidas * 100
    escreva pecas_boas
    escreva percentual_refugo
fim
```

**Teste com a ficha do turno A:**

| Linha | Valor |
|---|---|
| `leia pecas_produzidas` | 900 |
| `leia pecas_refugadas` | 27 |
| `pecas_boas <- pecas_produzidas - pecas_refugadas` | 900 − 27 = 873 |
| `percentual_refugo <- pecas_refugadas / pecas_produzidas * 100` | 27 ÷ 900 × 100 = 3 |
| `escreva pecas_boas` | 873 |
| `escreva percentual_refugo` | 3 (%) |

**Também está certo:** mostrar cada resultado logo depois da sua conta (calcular peças boas, mostrar peças boas, calcular refugo, mostrar refugo); ler as refugadas antes das produzidas; outros nomes válidos.

**AT07 — lacunas preenchidas:** `leia pecas_refugadas`; `pecas_boas <- pecas_produzidas - pecas_refugadas`; `* 100`; `escreva pecas_boas`.

### Orientações de correção

| Critério | Verifique | Erro típico → feedback |
|---|---|---|
| C1 | O formato de cada forma | Leitura em retângulo → "Esse passo recebe um dado ou faz uma conta?" |
| C2 | Setas de Início a Fim | Forma solta → "Depois desta forma, para onde o algoritmo vai?" |
| C3 | Leituras antes das contas; conta antes de mostrar | Refugo calculado antes de ler as refugadas → "Quando você faz essa conta, já sabe quantas foram refugadas?" |
| C4 | Uma linha por símbolo, mesma ordem; 873 e 3 % | 0,03 → esqueceu o `* 100`. Nomes com espaço → "Como o computador sabe onde o nome termina?" |

---

## 6. AT06 — As quatro contas

Arquivos de solução: `drawio/AT06_Fechamento_4_contas_solucao.drawio` e `pseudocodigo/AT06_fechamento_4_contas_solucao.txt`.

![Solução da AT06](img/at06_solucao.png)

**Teste (turno A):** 873 peças boas; 3 % de refugo; horas efetivas = (480 − 45) ÷ 60 = 7,25 h; produção por hora = 873 ÷ 7,25 = 120,41 peças/h; percentual da meta = 873 ÷ 960 × 100 = 90,94 %.

**Também está certo:** calcular as horas efetivas logo depois de ler a parada, desde que antes da produção por hora. **Erro típico:** dividir as peças boas por 8 h (esqueceu a parada): cerca de 109,1 peças/h.

---

## 7. Material Teórico — "Verifique o que aprendeu"

1. "Ler as peças refugadas": **paralelogramo**. "Calcular o total": **retângulo**.
2. Entrada: os botões do controle; processamento: o console calcula o jogo; saída: a imagem e o placar na tela. Aceite outras respostas coerentes.
3. Exemplo:

```text
algoritmo idade_daqui_5_anos
inicio
    leia idade
    idade_futura <- idade + 5
    escreva idade_futura
fim
```

4. Porque tem espaço e acento. Fica `pecas_boas`.
