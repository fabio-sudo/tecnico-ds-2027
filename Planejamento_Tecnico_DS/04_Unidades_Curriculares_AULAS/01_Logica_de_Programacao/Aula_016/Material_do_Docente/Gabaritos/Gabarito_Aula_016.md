# Gabarito — Aula 16 (LOG-A016) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a016.py testar`): 25 programas, dos quais 12 são versões do Monitor com um erro típico;
> - os comandos do Git foram executados com o Git 2.51.2, com uma pasta no papel da nuvem. A resposta é a mesma do GitHub. O nome da conta foi trocado por `SEU-USUARIO`.
>
> **Os códigos dos commits (por exemplo, `7da76bc`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo`. Critérios, rubricas e casos de dúvida: `../../Avaliacao/Criterios_e_Instrumentos_Aula_016.md`.

---

## 1. AT01 — Jogo: que nível é este código?

| Carta | O nome diz o que é? | Sem número mágico? | Sem bloco repetido? | Nível | A linha que prova |
|---|---|---|---|---|---|
| A | Sim | Sim | **Não**: a mesma conta e o mesmo `if` três vezes | **2** | `double mediaDeBia = ...`, igual à da Ana e à do Leo |
| B | Sim | Sim | Sim | **4** | `double media = CalcularMedia(pontos, jogador);` |
| C | **Não**: `p`, `a`, `a2`, `aux` | **Não**: `15` e `3.0` | **Não**: três vezes | **1** | `if (a2 >= 15)` |
| D | Um deslize: `x` | Um deslize: `3`, em dois lugares do mesmo método | Sim | **3** | `double x = CalcularMedia(pontos, jogador);` ou `return soma / 3;` |

As quatro cartas, executadas, mostram a mesma tela:

```text
MÉDIA DE PONTOS NO BASQUETE
Ana: média 17,0 - na meta
Bia: média 11,0 - abaixo da meta
Leo: média 18,0 - na meta
```

**Dúvidas que vão aparecer:**

- **A ou D, qual é melhor?** A D. Na A, falta uma regra inteira: para acrescentar um jogador, é preciso copiar o bloco. Na D, são dois deslizes que se arrumam em um minuto.
- **"A carta A tem nomes ótimos."** Tem. A rubrica olha as três regras.
- **"O `0` de `soma = 0` é número mágico?"** Não. O `0` que começa e o `1` que soma um todos entendem.
- **"A tabela de pontos é número mágico?"** Não: são os dados.

**Depois do jogo.** Na carta B, **1** linha (`const int MetaDePontos = 15;`). Na carta C, **3** linhas: o `15` aparece em cada `if`.

---

## 2. AT02 — O meu código na rubrica e o último ajuste

A resposta depende do programa de cada um. No programa de referência:

- **`70`:** aparece só em `const int TemperaturaDeAlerta = 70;`.
- **`150`:** só em `const int TemperaturaMaxima = 150;`.
- **Bloco repetido:** nenhum. A opção 4 é comprida, e isso não conta como deslize (Critérios, seção 4).

**Ajustes mais prováveis:** um `70` esquecido na opção 2 ou 3; uma variável `t` ou `x`; o README sem dizer o que são as linhas ignoradas.

#### Exemplo real: um ajuste no README

```text
> git add .
> git commit -m "Ajuste do README: o que são as linhas ignoradas"
[main 3246c34] Ajuste do README: o que são as linhas ignoradas
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   8d97eba..3246c34  main -> main
```

**Mensagens boas:** `Alerta usa a constante na opção 2`; `Nome do contador de linhas ignoradas`. **Ruins:** `ajuste`, `aula 16`, `agora vai`.

---

## 3. AT03 — O meu roteiro de 5 minutos

#### Turno 1 (`banca_1`)

```text
Arquivo leituras_turno.csv: 12 leituras.
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       62,0    63,5    64,0    62,5    63,0        0
P-07       71,0    74,5    78,0    76,5    75,0        4
P-09       64,5    66,0    67,5    66,0    66,0        0
Alertas       1       1       1       1   Total: 4
Linhas ignoradas: 0. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

- **Marca:** uma linha é diferente das outras.
- **Frase possível:** "A P-07 passou de 70 °C nas quatro horas; as outras, nenhuma vez. O problema é da P-07: a manutenção deve olhar essa prensa."

#### Turno 2 (`banca_2`)

```text
Arquivo leituras_turno.csv: 12 leituras.
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       60,5    62,0    86,0    61,5    67,5        1
P-07       66,0    67,0    68,5    66,5    67,0        0
P-09       64,0    65,5    67,0    65,5    65,5        0
Alertas       0       0       1       0   Total: 1
Linhas ignoradas: 0. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

- **Marca:** a média esconde um valor alto.
- **Frase possível:** "A P-03 chegou a 86,0 °C na hora 3, mas a média dela é 67,5 °C. Quem olha só a média não vê. O que aconteceu na hora 3?"
- Se o aluno disser "está tudo bem, só um alerta", pergunte: "qual é o maior número da tabela inteira?".

#### Turno 3 (`banca_3`)

```text
Arquivo leituras_turno.csv: 12 leituras.
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       62,0    64,0    73,0    63,0    65,5        1
P-07       67,0    68,5    79,5    69,0    71,0        1
P-09       65,0    66,5    76,5    68,0    69,0        1
Alertas       0       0       3       0   Total: 3
Linhas ignoradas: 0. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

- **Marca:** uma coluna é diferente das outras.
- **Frase possível:** "As três prensas passaram do limite na hora 3, e só nela. Não é uma máquina: é alguma coisa que atingiu as três, como a ventilação da sala." A causa é uma **hipótese**: a tabela não diz.

#### Turno 4 (`banca_4`)

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 6 ignorada: P-07;2;SEM SINAL;5.6
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    62,5    62,0    62,5    62,0        0
P-07       66,0     0,0    67,0    68,0    67,0        0
P-09       66,5    69,0    71,5    75,0    70,5        2
Alertas       0       0       1       1   Total: 2
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

- **Marcas:** a temperatura está subindo (P-09); falta um dado (P-07, hora 2).
- **Frase possível:** "A P-09 subiu em todas as horas, de 66,5 a 75,0 °C. Se continuar, o próximo turno começa em alerta. E a P-07 ficou sem uma leitura: vale conferir o coletor."

**O bloco 4 (o código).** Métodos mais escolhidos: `CalcularMedia`, `ContarAlertas`, `LerTemperatura`. Exemplo de fala: "Este método recebe a tabela e o número da prensa, soma só as leituras que chegaram e devolve a média."

---

## 4. AT04 — A apresentação

Não há resposta única. Na ficha, confira:

| Campo | Está bom quando... |
|---|---|
| O achado que a banca ouviu | É o mesmo do roteiro. Se for outro, a frase não ficou clara |
| A pergunta | É sobre o programa ou os dados |
| Ponto forte | Diz o que a pessoa **viu**. "Legal" e "bom" não contam |

---

## 5. AT05 — Prova prática da SA3

### Parte A — O turno novo

| | Turno X | Turno Y |
|---|---|---|
| Linha com defeito | **8**, da **P-03**, hora 3 (`ERRO`) | **12**, da **P-07**, hora 4 (`SEM SINAL`) |
| Leituras que chegaram | 68,0; 70,0; 66,0 | 66,0; 70,0; 68,0 |
| Soma e quantidade | 204,0 e **3** | 204,0 e **3** |
| Média | **68,0** | **68,0** |
| Alertas | **1** (o 70,0 conta) | **1** (o 70,0 conta) |

#### Turno X

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 8 ignorada: P-03;3;ERRO;3.2
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       68,0    70,0     0,0    66,0    68,0        1
P-07       69,5    72,0    75,5    77,0    73,5        3
P-09       64,0    65,0    68,5    70,5    67,0        1
Alertas       0       2       1       2   Total: 5
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

#### Turno Y

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 12 ignorada: P-07;4;SEM SINAL;5.5
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       64,5    66,0    67,0    70,5    67,0        1
P-07       66,0    70,0    68,0     0,0    68,0        1
P-09       71,0    72,5    74,0    78,5    74,0        4
Alertas       1       2       1       2   Total: 6
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

**Questão 7, turno X:** a **P-07**: 3 alertas, a maior média (73,5) e subindo nas quatro horas. A P-09 também sobe, e o aluno pode citar isso como o próximo cuidado.

**Questão 7, turno Y:** a **P-09**: alerta nas quatro horas, a maior média (74,0) e subindo.

**Erros comuns na conta à mão:** dividir por 4 (51,0); não contar o 70,0; contar o cabeçalho errado e escrever linha 7 ou 11.

### Parte B — Casos difíceis

```text
Opção: b
Opção inválida. Escolha 1, 2, 3, 4 ou 0.
Opção: 1
Quantas leituras, de 1 a 8? quatro
Quantas leituras, de 1 a 8? 4
Temperatura 1, de 0 a 150 °C: 69,9
Temperatura 2, de 0 a 150 °C: 70,0
Temperatura 3, de 0 a 150 °C: erro
Temperatura 3, de 0 a 150 °C: 151
Temperatura 3, de 0 a 150 °C: 85,5
Temperatura 4, de 0 a 150 °C: 60,6
Leituras registradas.
Opção: 2
RESUMO DO TURNO - Prensa P-07
Leituras: 4
Média: 71,5 °C
Máxima: 85,5 °C, na leitura 3
Mínima: 60,6 °C
Alertas: 2
Opção: 0
Turno encerrado. Até logo!
```

(As linhas do menu foram tiradas daqui para caber.)

| Teste | Resposta |
|---|---|
| P1 | Avisa que a opção é inválida e mostra o menu de novo |
| P2 | Pergunta de novo duas vezes e aceita o 4 |
| P3 | **2** recusadas: `erro` e `151` |
| P4 | Média **71,5**; máxima **85,5**; mínima **60,6**; alertas **2** |
| P5 | `Arquivo leituras_manha.csv não encontrado. Confira se o coletor gravou o arquivo.` |

- **P4:** a soma é 286,0. Dividida por 4, dá 71,5.
- **Com a opção 3**, a lista confirma os dois alertas:

```text
LEITURAS DO TURNO - Prensa P-07
Leitura 1: 69,9 °C
Leitura 2: 70,0 °C - ALERTA
Leitura 3: 85,5 °C - ALERTA
Leitura 4: 60,6 °C
```

### Parte C — Explicar o código

**1.** A linha 0 é o cabeçalho (`maquina;hora;temperatura;vibracao`), que não tem leitura. O laço repete **12** vezes, uma por leitura. Aceite "13 linhas menos a primeira".

**2.** `if (tabela[maquina, hora] > 0)`, dentro do `CalcularMedia`. Sem ela, o zero entraria e a média ficaria menor. No turno da prova: 204,0 ÷ 4 = 51,0, menor que a menor leitura. Aceite outra forma de separar, como contar as leituras na hora de ler o arquivo.

**3.** Exemplos:

| Nome | O que recebe | O que faz | O que devolve |
|---|---|---|---|
| `CalcularMedia` | A tabela e o número da prensa | Soma e conta só as leituras que chegaram | A média, com casas decimais |
| `ContarAlertas` | A tabela e o número da prensa | Conta as leituras a partir de 70 °C | A quantidade, um número inteiro |
| `LerTemperatura` | O número da leitura | Pergunta até receber um valor de 0 a 150 | A temperatura |
| `MostrarLinhas` | Um vetor de textos | Mostra uma linha de cada vez | Nada (`void`) |

**Por que virou um método?** Boas respostas: "a mesma conta é feita para as três prensas"; "o nome diz o que faz, e a opção 4 ficou mais fácil de ler"; "se a conta mudar, mudo num lugar só". Resposta fraca: "porque o professor pediu".

**4.** Vale para o CR06. Uma boa resposta diz **onde** procurou (seção, guia, mensagem) e **o que decidiu**.

### Parte D — Entregar

```text
> git status
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   SA3_MonitorDeTurno/Program.cs
        modified:   SA3_MonitorDeTurno/leituras_turno.csv

no changes added to commit (use "git add" and/or "git commit -a")
> git add .
> git commit -m "Versão entregue da SA3"
[main 7da76bc] Versão entregue da SA3
 2 files changed, 13 insertions(+), 13 deletions(-)
> git push
To https://github.com/SEU-USUARIO/monitor-de-turno.git
   3246c34..7da76bc  main -> main
> git log --oneline
7da76bc Versão entregue da SA3
3246c34 Ajuste do README: o que são as linhas ignoradas
8d97eba Etapa 4: README do Monitor de Turno
7cc6111 Etapa 4: leituras sem parar com letras
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

- Os quatro comandos: `git status`, `git add .`, `git commit -m "Versão entregue da SA3"` e `git push`.
- O programa de referência tem 10 commits. **O critério pede commits das quatro etapas, e não um número.**
- `SA3_MonitorDeTurno/relatorio_turno.txt` **não aparece**: ele é gravado em `bin`, que o `.gitignore` deixa de fora. Está certo.

---

## 6. AT06 — Quem é o cestinha?

A chamada, depois do laço:

```csharp
int cestinha = AcharCestinha(pontos);
Console.WriteLine($"Cestinha: {nomes[cestinha]}");
```

O método:

```csharp
int AcharCestinha(int[,] tabela)
{
    int melhor = 0;   // até aparecer outro, o melhor é o primeiro

    for (int jogador = 1; jogador < nomes.Length; jogador++)
    {
        if (CalcularMedia(tabela, jogador) > CalcularMedia(tabela, melhor))
        {
            melhor = jogador;
        }
    }

    return melhor;
}
```

1. **Teste 1:** **Leo**, com 18,0.
2. **Teste 2:** com 30, 30 e 30, a média da Bia é 30,0 e o cestinha passa a ser **Bia**.
3. **Pergunta:** com o número, dá para pegar o nome **e** a média, ou os pontos de cada partida: tudo o que está naquela linha.

**Atenção:** quem copiou a conta da média para dentro do método acertou o resultado, mas repetiu o bloco. Pergunte: "já existe quem faça essa conta?".

**Empate:** com `>`, fica o primeiro. É uma decisão do programa. Pergunte ao aluno se ele percebeu.

---

## 7. AT07 — Apoio

As respostas são as da seção 5. O que muda é o que cada um consegue mostrar:

| O programa vai até... | Na apresentação | Na prova | Recuperação provável |
|---|---|---|---|
| Etapa 1 | Os blocos 1, 2 e 5, com a opção 2 no lugar da 4 | Parte B, P1 a P4 | CR02 e CR03 |
| Etapa 2 | A tabela da Aula 12, com os valores no código | Parte B, P1 a P4 | CR03 |
| Etapa 3 | Tudo | Tudo | Pelo que falhar |

Respostas do Passo 5: a linha 0 é **o cabeçalho**; as outras dependem do programa.

---

## 8. Material Teórico, seção 14

1. Funciona com dados que eu nunca vi? Outra pessoa consegue usar? Eu sei explicar?
2. **3**: as regras valem, com um deslize pequeno.
3. À **hora**: alguma coisa atingiu todas as máquinas.
4. (62,0 + 64,0 + 66,0) ÷ 3 = **64,0**.
5. O problema, o programa, o achado, o código e o repositório.
6. "Não sei. Vou olhar e respondo."
7. **Não.** Conta o que vem antes do pedido.
8. **Não.** Está só no computador: falta o `git push`.

---

## 9. Recuperação — Monitor da estufa

Folha do aluno: `../../Avaliacao/Recuperacao_SA3_Estufa.md`. As soluções estão em `Codigo/Recuperacao_Estufa_*`.

**A diferença que importa:** o alerta é **abaixo** de 60 °C, com `<`, e 60,0 não conta. Quem copiar o `>=` do Monitor erra todos os testes.

### Parte 1

| Teste | Resultado |
|---|---|
| R1 | Pergunta de novo **4** vezes (`a`, `7`, `frio` e `121`). Média **60,8**, máxima **64,5**, mínima **58,0**, frias **1** |
| R2 | Frias **1** |
| R3 | Frias **0**: o 60 não é frio |

```text
Quantas leituras, de 1 a 6? a
Quantas leituras, de 1 a 6? 7
Quantas leituras, de 1 a 6? 3
Temperatura 1, de 0 a 120 °C: 58,0
Temperatura 2, de 0 a 120 °C: frio
Temperatura 2, de 0 a 120 °C: 121
Temperatura 2, de 0 a 120 °C: 60,0
Temperatura 3, de 0 a 120 °C: 64,5
RESUMO DA ESTUFA
Média: 60,8 °C
Máxima: 64,5 °C
Mínima: 58,0 °C
Leituras frias: 1
```

### Parte 2

```text
TABELA DA ESTUFA - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4  Hora 5   Média  Frias
Z1         58,0    60,0    64,5    66,0    65,0    62,7      1
Z2         55,5    59,5    62,0    63,0    61,0    60,2      2
Frias         2       1       0       0       0   Total: 3
```

À mão, a Z2: 301,0 ÷ 5 = **60,2**; frias **2** (55,5 e 59,5).

### Parte 3

- **R4:** a tabela da Parte 2, com **0** linhas ignoradas.
- **R5:** avisa a linha **7**; média da Z2 **59,8**; frias da Z2 **2**.
- **R6:** a mensagem do arquivo que falta, sem parar com erro.

```text
Linha 7 ignorada: Z2;3;FALHA
TABELA DA ESTUFA - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4  Hora 5   Média  Frias
Z1         58,0    60,0    64,5    66,0    65,0    62,7      1
Z2         55,5    59,5     0,0    63,0    61,0    59,8      2
Frias         2       1       0       0       0   Total: 3
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_estufa.txt.
```

**O cuidado com o zero.** A leitura que falta fica com 0, e 0 é menor que 60. O método precisa das duas perguntas:

```csharp
int ContarFrias(double[,] tabela, int zona)
{
    int frias = 0;   // contador

    for (int hora = 0; hora < horas; hora++)
    {
        if (tabela[zona, hora] > 0 && tabela[zona, hora] < TemperaturaMinima)
        {
            frias = frias + 1;
        }
    }

    return frias;
}
```

Sem o `> 0`, a Z2 mostraria 3 frias e a hora 3 mostraria 1. O total por hora precisa da mesma pergunta.

### Parte 4

O `Estufa_CodigoSujo` e a solução mostram **a mesma tela**:

```text
Quantas leituras, de 1 a 6? a
Quantas leituras, de 1 a 6? 7
Quantas leituras, de 1 a 6? 3
Temperatura 1, de 0 a 120 °C: 58,0
Temperatura 2, de 0 a 120 °C: 60,0
Temperatura 3, de 0 a 120 °C: 64,5
RESUMO DA ESTUFA
Média: 60,8 °C
Leituras frias: 1
```

| Regra | O que há no código sujo | Na solução |
|---|---|---|
| Nomes | `n`, `v`, `x`, `y`, `t` | `quantidade`, `soma`, `frias`, `temperatura` |
| Números mágicos | `6`, `120` e `60` (em dois lugares) | `TemperaturaMinima`, `TemperaturaDoSensor`, `MaximoDeLeituras` |
| Métodos | Nenhum | `LerQuantidade`, `LerTemperatura` |

### Partes 5 e 6

- Um commit para cada parte feita, README com as cinco respostas, repositório `monitor-da-estufa` **privado**, docente convidado.
- O registro vale quando as três primeiras colunas foram preenchidas **antes** da ajuda.
