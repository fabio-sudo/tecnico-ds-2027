# Gabarito — Aula 10 (LOG-A010) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**. Os programas foram compilados e executados em 23/12/2026, com o .NET SDK 10.0.100 e o Git 2.51.2 para Windows (`_fontes/codigo_a010.py testar`).
>
> - Foram testados 44 programas (exemplos, pontos de partida, rodadas do jogo, partes da AT05, soluções e versões com erro). 41 compilaram com 0 erros; 3 não compilam de propósito (seção 8).
> - O programa que nunca para foi executado por alguns segundos e encerrado pelo teste.
> - **Os códigos dos commits (por exemplo, `5aa68a6`) são diferentes em cada computador.**
>
> Soluções prontas: pasta `Codigo` (projetos C#) e pasta `drawio` (fluxogramas, com as imagens em `img`).

---

## 1. AT01 — A contagem da largada

**Parte A — a tabela:**

| Pergunta: `segundo >= 1`? | `segundo` na hora da pergunta | Sim ou Não? | O que aparece na tela | `segundo` depois |
|---|---|---|---|---|
| 1ª | 5 | Sim | 5 | 4 |
| 2ª | 4 | **Sim** | 4 | 3 |
| 3ª | 3 | **Sim** | 3 | 2 |
| 4ª | 2 | **Sim** | 2 | 1 |
| 5ª | 1 | **Sim** | 1 | 0 |
| 6ª | 0 | **Não** | `LARGOU!` | 0 |

1. Aparecem **5** números.
2. O programa fez a pergunta **6** vezes.
3. `segundo` vale **0** quando aparece `LARGOU!`.

O erro mais provável é responder 1 na pergunta 3. O programa tira 1 **antes** de perguntar de novo: ele precisa chegar a 0 para a resposta ser Não.

**Parte B — o fluxograma** (`drawio/AT01_ContagemDaLargada_solucao.drawio`):

![Fluxograma da contagem da largada, com a seta que volta](img/at01_fluxograma.png)

A seta que volta sai de **"segundo = segundo - 1"** e chega na pergunta. Aceite a seta reta. **Não aceite** a seta que sai de "Mostrar o segundo": o programa pularia a subtração e mostraria 5 para sempre. Também não aceite a seta que volta para `segundo = 5`.

**Parte C — as três peças e a solução** (`Codigo/AT01_ContagemDaLargada_solucao`):

| Peça | No programa com `while` |
|---|---|
| O valor de antes | `int segundo = 5;` |
| A pergunta | `segundo >= 1` |
| A mudança | `segundo = segundo - 1;` |

```csharp
for (int segundo = 5; segundo >= 1; segundo--)
{
    Console.WriteLine(segundo);
}

Console.WriteLine("LARGOU!");
```

A mudança é `segundo--`. A tela é igual nas duas versões: 5, 4, 3, 2, 1 e `LARGOU!`.

---

## 2. AT02 — Jogo: o placar vivo

As rodadas estão nos slides 21 a 25, uma por slide. **A resposta não está no slide**: ela fica nas anotações, porque o PDF da apresentação vai para os alunos. Todas as respostas foram conferidas executando os programas.

| Rodada | O que muda | Gols | `jogosComGol` | `total` |
|---|---|---|---|---|
| 1 (treino) | Nada | 2, 0, 3, 1 | **3** | **6** |
| 2 | `int total = 10;` | 1, 0, 0, 2 | **2** | **13** |
| 3 | O contador fora do `if` | 0, 0, 1, 0 | **4** | **1** |
| 4 | `jogo < 4` | 2, 2, 2, 2 | **3** | **6** |
| 5 | `total = gols;` | 3, 1, 0, 2 | **3** | **2** |

**Os cartões, volta por volta** (para conferir uma equipe que se perdeu):

| Rodada | Depois do jogo 1 | Depois do jogo 2 | Depois do jogo 3 | Depois do jogo 4 |
|---|---|---|---|---|
| 1 | 1 e 2 | 1 e 2 | 2 e 5 | 3 e 6 |
| 2 | 1 e 11 | 1 e 11 | 1 e 11 | 2 e 13 |
| 3 | 1 e 0 | 2 e 0 | 3 e 1 | 4 e 1 |
| 4 | 1 e 2 | 2 e 4 | 3 e 6 | não acontece |
| 5 | 1 e 3 | 2 e 1 | 2 e 0 | 3 e 2 |

O primeiro número é o cartão `jogosComGol`; o segundo, o cartão `total`.

**O que cada rodada mostra:**

- **2 — o valor de antes conta.** O total já começa com 10. Quem responde 3 esqueceu de olhar a linha do começo.
- **3 — o lugar da linha.** Fora do `if`, o contador conta os jogos, e não os jogos com gol.
- **4 — `<` não inclui o 4.** O quarto jogo não é lido. Quem responde 4 e 8 leu `<=`.
- **5 — guardar não é somar.** Sem o `total +`, cada jogo apaga o anterior: sobra o último.

**Pergunta de desempate.** No programa da rodada 1, escreva os gols dos 4 jogos para o programa mostrar **1 jogo com gol** e **5 gols** no total. Resposta: um jogo com 5 e os outros com 0, em qualquer ordem. Exemplo testado: 0, 5, 0, 0.

---

## 3. AT03 — O campeonato

**Conta de cabeça:** 2 vitórias (jogos 1 e 4), 10 gols (3 + 0 + 2 + 5), média 2,5.

**Passo 1.** Precisa repetir 4 vezes; o número é conhecido antes de começar; o laço é o `for`.

**Passo 2.** "Vitória!" aparece **2** vezes. O empate de 0 a 0 não é vitória: a pergunta é `nossos > deles`.

**Passos 3 e 4 — solução** (`Codigo/AT03_Campeonato_solucao`):

```csharp
Console.WriteLine("CAMPEONATO DE FUTSAL DA ESCOLA");

int vitorias = 0;   // contador
int total = 0;      // acumulador: os gols do nosso time

for (int jogo = 1; jogo <= 4; jogo++)
{
    Console.WriteLine($"--- Jogo {jogo} ---");
    Console.Write("Nossos gols: ");
    int nossos = Convert.ToInt32(Console.ReadLine());
    Console.Write("Gols deles: ");
    int deles = Convert.ToInt32(Console.ReadLine());

    if (nossos > deles)
    {
        Console.WriteLine("Vitória!");
        vitorias = vitorias + 1;
    }

    total = total + nossos;
}

double media = total / 4.0;

Console.WriteLine();
Console.WriteLine($"Vitórias: {vitorias}");
Console.WriteLine($"Gols do nosso time: {total}");
Console.WriteLine($"Média de gols por jogo: {media:F1}");
```

O contador é `vitorias`; o acumulador é `total`. Saída real, no fim:

```text
Vitórias: 2
Gols do nosso time: 10
Média de gols por jogo: 2,5
```

![O campeonato no editor do Visual Studio](img/vs_campeonato_codigo.png)

**Passo 4.** Com `/ 4`, aparece **2,0**; com `/ 4.0`, **2,5**. `total` e `4` são inteiros: a divisão joga fora a parte depois da vírgula, mesmo com a média guardada num `double`.

**Passo 5 — o erro de propósito.** Aparece o total **5**. São os gols do último jogo: a cada volta, o total é apagado antes de somar. A média também sai errada. O programa mostra 1,2, porque 5 ÷ 4 = 1,25 e a tela mostra uma casa. Pergunte só sobre o total.

![Fluxograma do campeonato](img/at03_fluxograma.png)

---

## 4. AT04 — O recorde do videogame

**1. No papel:**

| Partida | Pontos | `pontos > recorde`? | `recorde` depois |
|---|---|---|---|
| antes | — | — | 0 |
| 1 | 1200 | 1200 > 0: **Sim** | **1200** |
| 2 | 900 | 900 > 1200: **Não** | **1200** |
| 3 | 2500 | 2500 > 1200: **Sim** | **2500** |
| 4 | 1800 | 1800 > 2500: **Não** | **2500** |
| 5 | 2100 | 2100 > 2500: **Não** | **2500** |

O recorde foi batido **2** vezes. A comparação é sempre com o recorde, e não com a partida anterior: por isso 2100, que é maior que 1800, não é recorde.

**2.** Falta mostrar o recorde: o programa lê os pontos e termina.

**3. Solução** (`Codigo/AT04_RecordeDoVideogame_solucao`):

```csharp
Console.WriteLine("RANKING DA RODADA");

int recorde = 0;   // o menor valor possível: qualquer pontuação ganha dele

for (int partida = 1; partida <= 5; partida++)
{
    Console.Write($"Pontos na partida {partida}: ");
    int pontos = Convert.ToInt32(Console.ReadLine());

    if (pontos > recorde)
    {
        recorde = pontos;
        Console.WriteLine("Novo recorde!");
    }
}

Console.WriteLine($"Recorde da rodada: {recorde}");
```

![O recorde no editor do Visual Studio](img/vs_recorde_codigo.png)

**4. Testes:**

| Teste | "Novo recorde!" | Recorde da rodada |
|---|---|---|
| 1 | **2** vezes | **2500** |
| 2 | **1** vez | **3000** |

**5. Para pensar.** A pergunta vira `pontos < pior`. A variável tem de começar com um valor **alto**, maior que qualquer pontuação, para a primeira partida ganhar dele. Se começasse com 0, nenhuma partida seria menor, e o programa mostraria 0. **Não corrija na hora:** peça só que o aluno anote. A resposta volta na Parte D da AT05.

---

## 5. AT05 — A Etapa 1 do Monitor de Turno

**Parte B.** O laço é o `for`, porque a quantidade é digitada antes. `temperatura` vai de 0 a **150**.

**Parte C:**

1. `soma` nasce **antes** do `while` do menu: precisa ser lembrada da opção 1 até a opção 2.
2. Porque registrar de novo é começar de novo. Sem isso, o segundo registro soma com o primeiro.
3. **Depois** do laço que recusa, e ainda dentro do `for`. Dentro do laço que recusa, os valores impossíveis entrariam na soma.

**Parte D:**

1. A máxima começa com **0**, o menor valor do sensor.
2. A mínima: `if (temperatura < minima)`, começando com **150**, o maior valor do sensor.

Aceite outros valores de antes que funcionem, como -1 para a máxima e 999 para a mínima, se o aluno explicar.

**Solução** (`Codigo/SA3_MonitorDeTurno_aula10`), depois do cabeçalho:

```csharp
int opcao = -1;        // ainda não escolheu nenhuma opção
int quantidade = 0;    // quantas leituras há no turno
double soma = 0;       // acumulador
double maxima = 0;     // o menor valor do sensor: qualquer leitura ganha
double minima = 150;   // o maior valor do sensor: qualquer leitura ganha

while (opcao != 0)
{
    Console.WriteLine();
    Console.WriteLine("1 - Registrar leituras");
    Console.WriteLine("2 - Ver resumo do turno");
    Console.WriteLine("0 - Sair");
    Console.Write("Opção: ");
    opcao = Convert.ToInt32(Console.ReadLine());

    if (opcao == 1)
    {
        soma = 0;
        maxima = 0;
        minima = 150;

        Console.Write("Quantas leituras? ");
        quantidade = Convert.ToInt32(Console.ReadLine());

        for (int leitura = 1; leitura <= quantidade; leitura++)
        {
            double temperatura = -1;   // leitura nova: ainda não foi feita

            while (temperatura < 0 || temperatura > 150)
            {
                Console.Write($"Temperatura {leitura}, de 0 a 150 °C: ");
                temperatura = Convert.ToDouble(Console.ReadLine());
            }

            soma = soma + temperatura;

            if (temperatura > maxima)
            {
                maxima = temperatura;
            }

            if (temperatura < minima)
            {
                minima = temperatura;
            }
        }

        Console.WriteLine("Leituras registradas.");
    }
    else if (opcao == 2)
    {
        if (quantidade <= 0)
        {
            Console.WriteLine("Nenhuma leitura registrada.");
        }
        else
        {
            double media = soma / quantidade;

            Console.WriteLine("RESUMO DO TURNO - Prensa P-07");
            Console.WriteLine($"Leituras: {quantidade}");
            Console.WriteLine($"Média: {media:F1} °C");
            Console.WriteLine($"Máxima: {maxima:F1} °C");
            Console.WriteLine($"Mínima: {minima:F1} °C");
        }
    }
    else if (opcao == 0)
    {
        Console.WriteLine("Turno encerrado. Até logo!");
    }
    else
    {
        Console.WriteLine("Opção inválida. Escolha 1, 2 ou 0.");
    }
}
```

O `quantidade <= 0` também cobre quem digita um número negativo. Aceite `quantidade == 0`.

Fluxograma da opção 1, para mostrar no projetor se for útil (o aluno não precisa entregar):

![Fluxograma da opção 1, registrar leituras](img/at05_fluxograma.png)

**Parte E — os cinco testes**, na mesma execução:

| Teste | O que fazer | Resultado real na opção 2 |
|---|---|---|
| 1 | Escolher 2 | `Nenhuma leitura registrada.` |
| 2 | 3 leituras: 60, 75, 90 | Leituras 3 · Média 75,0 · Máxima 90,0 · Mínima 60,0 |
| 3 | 2 leituras, digitando 200, -5, 71,5 e 64,5 | Leituras 2 · Média 68,0 · Máxima 71,5 · Mínima 64,5 |
| 4 | 1 leitura: 50 | Leituras 1 · Média 50,0 · Máxima 50,0 · Mínima 50,0 |
| 5 | 0 leituras | `Nenhuma leitura registrada.` |

O **teste 3** tem dois valores impossíveis **seguidos**, na mesma leitura. É ele que mostra a recusa escrita com `if`. O **teste 4** mostra quem não voltou as contas para o começo.

**O commit.** Roteiro executado de verdade; as telas estão no Guia do Git, seção 20:

- o `git status` mostra `modified: SA3_MonitorDeTurno/Program.cs`: um arquivo só, porque o projeto é o mesmo;
- o commit responde `1 file changed, 52 insertions(+), 5 deletions(-)`. Os números mudam com o código do aluno;
- o `git log --oneline` mostra 2 commits, e o `git status`, `working tree clean`.

---

## 6. AT06 — A disputa de pênaltis

Solução (`Codigo/AT06_DisputaDePenaltis_solucao`):

```csharp
int gols = 0;   // contador

for (int cobranca = 1; cobranca <= 5; cobranca++)
{
    int resposta = -1;   // cobrança nova: ainda não foi batida

    while (resposta != 0 && resposta != 1)
    {
        Console.Write($"Cobrança {cobranca} (1 = gol, 0 = perdeu): ");
        resposta = Convert.ToInt32(Console.ReadLine());
    }

    if (resposta == 1)
    {
        gols = gols + 1;
    }
}

double aproveitamento = gols * 100.0 / 5;
Console.WriteLine($"Gols: {gols} de 5");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
```

Saída real, com 1, 0, 7, 1, 1 e 0:

```text
Cobrança 1 (1 = gol, 0 = perdeu): 1
Cobrança 2 (1 = gol, 0 = perdeu): 0
Cobrança 3 (1 = gol, 0 = perdeu): 7
Cobrança 3 (1 = gol, 0 = perdeu): 1
Cobrança 4 (1 = gol, 0 = perdeu): 1
Cobrança 5 (1 = gol, 0 = perdeu): 0
Gols: 3 de 5
Aproveitamento: 60,0 %
```

**Perguntas:**

- Usa **`&&`**: a resposta é recusada quando é diferente de 0 **e** diferente de 1. Com `||`, qualquer número seria recusado, até o 1 e o 0, porque nenhum número é igual aos dois ao mesmo tempo.
- Para a divisão ter casas decimais quando a conta não for exata. Com 5 cobranças, o resultado é sempre inteiro (0, 20, 40...), e `100` também daria certo. Com 3 cobranças, não: 2 gols em 3 dariam 66,0, e não 66,7.

---

## 7. Verificação do Material Teórico (seção 15)

1. (a) `for`: são 3 juízes. (b) `while`: não sei quantos palpites. (c) `for`: são 12 meses.
2. **3** voltas: 1, 2 e 3. O `<` não inclui o 4.
3. `for (int numero = 10; numero >= 1; numero--)`. O nome da variável pode ser outro.
4. Contador: `jogosComGol`. Acumulador: `total`.
5. `jogosComGol` vale **1** e `total` vale **5** (teste real).
6. Porque só depois do laço o total está completo.
7. Só o valor da última volta.
8. Nenhum salto seria maior que 10: o programa mostraria 10,00 m, uma marca que ninguém fez.
9. Porque -1 é impossível, e a primeira pergunta do `while` dá Sim. Com 0, que é uma nota possível, o programa não perguntaria nada, e a nota 0 entraria na conta.
10. O programa perguntou **4** vezes: uma para o juiz 1, duas para o juiz 2 e uma para o juiz 3. O **12** ficou fora da média.

---

## 8. Versões com erro testadas (para reconhecer o sintoma)

**No laço `for`:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `for (int volta = 1, volta <= 5, volta++)` | Não compila: `CS1002: ; esperado`, duas vezes | "O que separa as três peças?" |
| `for (...);` com ponto e vírgula | Não compila: `CS0103: O nome "volta" não existe no contexto atual`, com o aviso `CS0642: Instrução empty possivelmente incorreta` | "Onde termina a linha do `for`?" |
| `volta >= 5` | Nenhuma volta: só "Aquecimento completo!" | "Com 1, a resposta é Sim ou Não?" |
| `volta--` numa contagem para a frente | Nunca para: 1, 0, -1, -2... | "Depois do 1 vem qual número?" |

**No contador, no acumulador e no recorde:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| `int total = 0;` dentro do laço | Não compila: `CS0103: O nome "total" não existe no contexto atual`, nas linhas depois da `}` | "Quem precisa ser lembrado nasce onde?" |
| `total = 0;` dentro do laço | O total do último jogo: 5, e não 10 | "Quantas vezes esta linha acontece?" |
| `total / 4` | Média 2,0, e não 2,5 | "Os dois números são inteiros?" |
| O `WriteLine` do total dentro das chaves | O total aparece em toda volta: 2, 2, 5, 6 | "Quantas vezes você quer ver o total?" |
| O recorde começa em 5000 | "Recorde da rodada: 5000", sem nenhum "Novo recorde!" | "Quem fez 5000 pontos?" |

**No Monitor de Turno:**

| O que o aluno fez | O que aparece (teste real) | Pergunta para fazer |
|---|---|---|
| Recusa com `if`, e não com `while` | Com 200 e 300 em uma leitura, o 300 é aceito: Média 300,0. No teste 3, o -5 é aceito, e o 64,5 vai parar na pergunta da opção: o programa para com `FormatException` | "Quantas vezes o operador pode errar?" |
| `temperatura = -1` fora do `for` | Com 3 leituras, pergunta só a primeira. Com 60, a média é 60,0 | "Na leitura 2, quanto vale `temperatura` na hora da pergunta?" |
| `&&` na recusa | Não pergunta nenhuma temperatura: Média -1,0 e Mínima -1,0 | "Existe número menor que 0 **e** maior que 150?" |
| A soma dentro do `while` da recusa | No teste 3, Média 165,5: o 200 e o -5 entraram na conta | "O 200 devia entrar na soma?" |
| `leitura < quantidade` | Pergunta uma vez a menos. Com 60 e 75, Média 45,0 em 3 leituras | "O laço chega à última leitura?" |
| `int leitura = 0` | Aparece "Temperatura 0" e pergunta uma vez a mais. Média 95,0 com 60, 75, 90 e 60 | "Quantas perguntas foram feitas?" |
| Sem voltar as contas para o começo na opção 1 | No teste 4, Média 275,0 e Máxima 90,0 com uma leitura só, de 50 | "De onde veio o 90?" |
| A mínima começa em 0 | Mínima 0,0 com 60, 75 e 90 | "Alguma leitura é menor que 0?" |
| `temperatura < maxima` | Máxima 0,0 | "Leia o `if` em voz alta: guarda quando é menor?" |
| Sem o aviso de "nenhuma leitura" | Média `NaN`, Máxima 0,0 e Mínima 150,0 | "Quanto é 0 dividido por 0?" |
| Digitou `71.5` | É recusado e perguntado de novo: o ponto separa milhar, e o valor vira 715 | "Qual é o sinal da casa decimal em português?" |
| Digitou `7.5` | É aceito como 75: Média 75,0 | A mesma. Este é o mais perigoso: não há aviso |
