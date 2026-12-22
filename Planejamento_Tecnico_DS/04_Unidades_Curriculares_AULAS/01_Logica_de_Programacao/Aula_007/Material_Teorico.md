# Aula 7 — Material teórico: decisões encadeadas, teste de mesa e depuração

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapas 4 a 6)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026. As telas do console são as saídas reais, com os valores digitados. As telas do Visual Studio são capturas reais do depurador.

## 1. Retomada

Na Aula 6, o programa da SA2 passou a responder **uma** pergunta: a leitura da P-07 é CRÍTICA? O fim da aula mostrou dois problemas, com testes reais:

- a leitura 6 (60,0 °C e 7,0 mm/s) saiu **NÃO CRÍTICO**, mas na regra completa ela é **ATENÇÃO**;
- uma leitura impossível, **−300 °C**, também saiu NÃO CRÍTICO: o programa aceitou um valor que nenhum sensor mede.

Hoje você vai aprender:

- a escolher entre **três caminhos ou mais**, com o `else if` (decisão **encadeada**);
- por que a **ordem das perguntas** muda o resultado;
- a **recusar** uma leitura que não faz sentido, antes de classificar;
- a conferir um programa **no papel**, linha por linha: o **teste de mesa**;
- a usar o **depurador** do Visual Studio para ver o programa andar uma linha por vez e olhar o valor das variáveis.

No fim, o programa da SA2 vai classificar a leitura em **CRÍTICO**, **ATENÇÃO** ou **NORMAL**, e vai recusar as leituras fora da faixa do sensor. Você também vai encontrar, com o depurador, o defeito de uma versão antiga do programa.

## 2. Três caminhos: o `else if`

O `if/else` escolhe um entre **dois** caminhos. Quando a regra tem **três** situações ou mais, juntamos uma pergunta nova depois do `else`: é o `else if` ("senão, se").

```csharp
if (primeira pergunta)
{
    // caminho 1
}
else if (segunda pergunta)
{
    // caminho 2
}
else
{
    // caminho 3: nenhuma pergunta deu Sim
}
```

Como o programa anda:

1. faz a **primeira** pergunta. Se a resposta é Sim, executa o caminho 1 e **pula todo o resto**;
2. só se a primeira deu Não, faz a **segunda** pergunta. Se der Sim, executa o caminho 2 e pula o resto;
3. se nenhuma pergunta deu Sim, executa o bloco do `else`.

**Só um caminho acontece**, sempre. Essa é a **decisão encadeada**. O `else` do fim é opcional: sem ele, quando nenhuma pergunta dá Sim, nada acontece.

### Exemplo resolvido — A barra de energia completa (projeto `Codigo_Fonte/Exemplo_BarraCompleta`)

Na Aula 5, a barra de energia tinha três situações, no papel. Na Aula 6, ela virou código com duas (PERIGO ou OK). Agora entram as três:

| Energia | Situação |
|---|---|
| 0 ou menos | FIM DE JOGO |
| de 1 a 25 | PERIGO (barra vermelha) |
| mais de 25 | OK (barra verde) |

```csharp
Console.Write("Energia do personagem (0 a 100): ");
int energia = Convert.ToInt32(Console.ReadLine());

if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
```

Execuções reais, nos valores-limite:

| Energia | `energia <= 0` | `energia <= 25` | Tela |
|---|---|---|---|
| 80 | Não | Não | Barra: OK (verde) |
| 26 | Não | Não | Barra: OK (verde) |
| 25 | Não | Sim | Barra: PERIGO (vermelha) |
| 1 | Não | Sim | Barra: PERIGO (vermelha) |
| 0 | **Sim** | (não é perguntado) | FIM DE JOGO |

```text
Energia do personagem (0 a 100): 0
FIM DE JOGO
```

Com energia 0, a primeira pergunta já dá Sim. O programa mostra FIM DE JOGO e **nem faz** a segunda pergunta. Repare: 0 também é "menor ou igual a 25", mas isso não importa, porque o `else if` só é perguntado quando o primeiro `if` deu Não.

## 3. Exemplo resolvido — O resultado da partida (projeto `Codigo_Fonte/Exemplo_ResultadoDaPartida`)

No campeonato de futsal da escola (fictício), cada partida termina em vitória (+3 pontos), empate (+1) ou derrota (0). São três caminhos, e só um acontece.

```csharp
Console.Write("Gols do nosso time: ");
int golsTime = Convert.ToInt32(Console.ReadLine());
Console.Write("Gols do adversário: ");
int golsAdversario = Convert.ToInt32(Console.ReadLine());

if (golsTime > golsAdversario)
{
    Console.WriteLine("VITÓRIA: +3 pontos");
}
else if (golsTime == golsAdversario)
{
    Console.WriteLine("EMPATE: +1 ponto");
}
else
{
    Console.WriteLine("DERROTA: 0 pontos");
}
```

Execuções reais:

```text
Gols do nosso time: 3
Gols do adversário: 1
VITÓRIA: +3 pontos
```

```text
Gols do nosso time: 0
Gols do adversário: 0
EMPATE: +1 ponto
```

```text
Gols do nosso time: 0
Gols do adversário: 1
DERROTA: 0 pontos
```

O `else` não precisa de pergunta: se não foi vitória nem empate, só pode ser derrota.

## 4. A ordem das perguntas importa

Na decisão encadeada, o programa **para na primeira resposta Sim**. Por isso, a ordem das perguntas muda o resultado.

Veja a barra de energia com as perguntas **na ordem errada** (teste real, feito na demonstração do docente):

```csharp
if (energia <= 25)
{
    Console.WriteLine("Barra: PERIGO (vermelha)");
}
else if (energia <= 0)
{
    Console.WriteLine("FIM DE JOGO");
}
else
{
    Console.WriteLine("Barra: OK (verde)");
}
```

```text
Energia do personagem (0 a 100): 0
Barra: PERIGO (vermelha)
```

Com energia 0, a primeira pergunta (`0 <= 25`) já dá Sim, e o programa mostra PERIGO. A pergunta do FIM DE JOGO **nunca é feita** para nenhum valor: todo número que é "menor ou igual a 0" também é "menor ou igual a 25". O código compila sem erro, mas o jogo nunca termina.

**Regra prática:** quando uma situação está "dentro" da outra (0 está dentro de "até 25"), pergunte **primeiro a mais restrita**:

- na barra de energia, primeiro a mais grave (FIM DE JOGO, depois PERIGO);
- numa pontuação, primeiro a mais difícil de alcançar (900 pontos antes de 600, e 600 antes de 300);
- na P-07, primeiro CRÍTICO, depois ATENÇÃO.

Foi o que você fez no papel, na Aula 5: "a pergunta da situação mais grave vem primeiro".

## 5. Losangos em cascata no fluxograma

No fluxograma, cada `if` e cada `else if` é um **losango**. A seta **Não** de um losango leva ao losango seguinte; a seta **Sim** leva ao caminho daquela situação. O último **Não** leva ao bloco do `else`. Todos os caminhos se juntam no mesmo passo seguinte (aqui, o Fim).

![Fluxograma da barra de energia completa, com dois losangos em cascata](img/exemplo_barra_completa_diagrama.png)

Compare com o código da seção 2:

- o primeiro losango é o `if (energia <= 0)`; o segundo é o `else if (energia <= 25)`;
- o segundo losango fica **na seta Não** do primeiro: ele só é perguntado quando o primeiro deu Não;
- o paralelogramo "Barra: OK (verde)" fica na seta Não do último losango: é o `else`.

O fluxograma do resultado da partida tem a mesma forma:

![Fluxograma do resultado da partida, com vitória, empate e derrota](img/exemplo_resultado_da_partida.png)

**Confira sempre:** os losangos estão **na mesma ordem** das perguntas do código. Se o código pergunta primeiro o FIM DE JOGO, o fluxograma também.

Como desenhar no draw.io: Guia do draw.io, seção 13 (`../Ferramentas/Guia_drawio.pdf`).

## 6. Recusar o que não faz sentido

Um sensor de verdade mede valores dentro de uma faixa. Fora dela, o número não é uma leitura: é um sensor solto, um cabo com defeito ou um erro de digitação. Classificar esse número como CRÍTICO ou NORMAL engana a manutenção.

Para a SA2, a turma usa uma **ficha didática do sensor** (dados fictícios, criados para esta situação; não são norma técnica nem dado de fabricante):

| Sensor | Faixa de medição |
|---|---|
| Temperatura do óleo | de 0 a 150 °C |
| Vibração | de 0 a 50 mm/s |

Uma leitura é **inválida** quando algum valor está **fora** da faixa. "Fora da faixa" quer dizer: **menor que o mínimo OU maior que o máximo**.

- temperatura fora: `temperatura < 0 || temperatura > 150`;
- vibração fora: `vibracao < 0 || vibracao > 50`;
- a leitura é inválida se **qualquer um** dos dois estiver fora: as quatro condições ligadas por `||`.

**A recusa é a primeira pergunta.** Se ela vier depois, o número impossível pode cair numa faixa antes de ser recusado. Teste real, com a recusa colocada no fim:

```text
Temperatura do óleo (°C): 500
Vibração (mm/s): 4,0
Faixa: CRÍTICO
```

500 °C é "maior ou igual a 85", e o programa deu CRÍTICO antes de chegar à pergunta da recusa. Com a recusa como primeira pergunta, a mesma leitura dá `Leitura inválida: confira o sensor.`.

Os **limites da faixa do sensor são válidos**: 0 °C e 150 °C, 0 mm/s e 50 mm/s são leituras possíveis. Por isso as perguntas usam `<` e `>`, e não `<=` e `>=`.

**O que o programa ainda não faz:** se a pessoa digitar **letras** no lugar do número, o `Convert.ToDouble` para o programa com um erro (teste real: `FormatException: The input string 'abc' was not in a correct format.`). Tratar esse caso exige recursos que ficam para outra aula. Hoje, a recusa é dos **números** fora da faixa.

## 7. Guardar uma condição numa variável `bool`

Uma condição dá `true` ou `false` (Aula 6). Esse resultado pode ser guardado numa variável do tipo `bool`, com um nome que diz o que ela significa:

```csharp
bool temMoedas = moedas >= 100;
bool temEnergia = energia > 0;

if (temMoedas && temEnergia)
{
    Console.WriteLine("PASSOU DE FASE!");
}
```

É o mesmo "Passa de fase?" da Aula 6, com as duas condições guardadas antes. O programa faz a mesma coisa. Duas vantagens:

- o `if` fica fácil de ler: "se tem moedas E tem energia";
- no **depurador** (seção 9), cada variável `bool` aparece com o seu valor (`true` ou `false`). Dá para ver qual condição deu o resultado errado.

A versão antiga do programa da P-07, que você vai depurar na AT05, foi escrita assim.

## 8. Teste de mesa: o programa no papel

O **teste de mesa** é executar o programa **à mão**, linha por linha, anotando numa tabela o valor de cada variável e a resposta de cada pergunta. Ele serve para:

- conferir se o algoritmo faz o que a regra pede, **antes** ou **depois** de executar;
- descobrir **por que** um resultado saiu errado, seguindo o caminho que o programa faz.

Como fazer:

1. escolha os valores de entrada. Prefira os **valores-limite** (Aula 5): o limite exato, um pouco abaixo e um pouco acima;
2. siga o programa de cima para baixo. A cada linha, anote o que mudou;
3. numa pergunta (`if`, `else if`), anote a resposta (Sim ou Não) e siga **só** o caminho daquela resposta;
4. no fim, compare o que você anotou com o que o programa mostra quando executa.

**Exemplo — a barra de energia completa (seção 2), com energia 25.** As linhas são as do `Program.cs` do projeto `Exemplo_BarraCompleta`:

| Passo | Linha | O que a linha faz | `energia` | Pergunta | Resposta | Tela |
|---|---|---|---|---|---|---|
| 1 | 4 | mostra o pedido | — | | | Energia do personagem (0 a 100): |
| 2 | 5 | lê o valor digitado | 25 | | | |
| 3 | 7 | `if` | 25 | 25 ≤ 0? | Não | |
| 4 | 11 | `else if` | 25 | 25 ≤ 25? | **Sim** | |
| 5 | 13 | mostra a mensagem | 25 | | | Barra: PERIGO (vermelha) |
| 6 | 15 a 18 | `else`: pulado | | | | |

A execução real com 25 mostrou `Barra: PERIGO (vermelha)`: confere com o teste de mesa.

O teste de mesa não precisa de computador. Por isso é usado em provas, em entrevistas de emprego e na revisão de código em equipe.

## 9. O depurador do Visual Studio

O **depurador** faz, no computador, o que o teste de mesa faz no papel: ele **para** o programa numa linha que você escolhe e deixa você ver o valor das variáveis. Depois, avança **uma linha por vez**.

O Visual Studio tem o depurador junto. As palavras que aparecem na tela:

| Na tela | O que é |
|---|---|
| **Ponto de interrupção** (bolinha vermelha) | A linha onde o programa vai parar |
| **Iniciar Depuração (F5)** | Executa o programa com o depurador ligado: é o botão verde |
| **Seta amarela** | A próxima linha que vai ser executada (ela **ainda não** foi executada) |
| **Locais** | A janela com as variáveis e os valores de agora |
| **Pular método (F10)** | Executa a linha da seta amarela e para na próxima |
| **Continuar (F5)** | Segue até o próximo ponto de interrupção ou até o fim |
| **Parar Depuração (Shift+F5)** | Encerra o programa |

O passo a passo, com as telas reais: Guia do Visual Studio, seção 14 (`../Ferramentas/Guia_Visual_Studio.pdf`). Em resumo:

1. **Marque o ponto de interrupção:** clique na margem cinza, à esquerda do número da linha (ou ponha o cursor na linha e aperte **F9**). Aparece a bolinha vermelha.
2. **Inicie com o depurador:** botão verde ou **F5**. O console abre: digite os valores **no console**.
3. **O programa para** na linha marcada. A seta amarela mostra onde ele está. Ao lado do `if`, o Visual Studio mostra o resultado da condição (por exemplo, `→ true`).
4. **Olhe a janela Locais**, embaixo: cada variável e o seu valor.
5. **Aperte Pular método (F10)** e veja a seta andar. Ela mostra o caminho que o programa faz: as linhas puladas ficam para trás.
6. **Pare** com Parar Depuração (Shift+F5), corrija o código e teste de novo.

![O programa parado no ponto de interrupção, com a janela Locais](../Ferramentas/img/vs_15_parado_no_ponto.png)

**Teste de mesa e depurador mostram a mesma coisa:** o caminho do programa e o valor das variáveis. A diferença é quem executa: você, no papel; o computador, no depurador. Na AT03, você faz o teste de mesa do programa das estrelas da fase; na AT04, confere o mesmo caminho com o depurador.

Cuidados:

- **Iniciar Sem Depurar (Ctrl+F5)** executa o programa **sem** o depurador: ele não para no ponto de interrupção;
- enquanto o programa espera a digitação, ele ainda não chegou ao ponto de interrupção: procure a janela do console e digite os valores;
- **não feche o console** com o programa parado: isso encerra o programa (teste real: a janela Saída mostrou `foi fechado com o código 3221225786 (0xc000013a)`).

## 10. A SA2 hoje: três faixas, recusa, teste de mesa e depuração

A regra das faixas da P-07 (LOG-SA2, seção 9; limites didáticos, **não são norma técnica**), agora completa, com a recusa da seção 6 na frente:

| Ordem | Pergunta | Se Sim, a tela mostra |
|---|---|---|
| 1 | A temperatura está fora de 0 a 150 °C **ou** a vibração está fora de 0 a 50 mm/s? | `Leitura inválida: confira o sensor.` |
| 2 | Temperatura ≥ 85 °C **ou** vibração ≥ 11 mm/s? | `Faixa: CRÍTICO` |
| 3 | Temperatura ≥ 70 °C **ou** vibração ≥ 7 mm/s? | `Faixa: ATENÇÃO` |
| — | (nenhuma deu Sim) | `Faixa: NORMAL` |

Hoje você vai cumprir três etapas da SA2 (LOG-SA2, seção 13):

| Etapa | O que é | Onde fica |
|---|---|---|
| 4 | Implementar a classificação com `if`, `else if`, `else` e operadores lógicos | O projeto `SA2_AlertaP07`, com 2 commits (AT05, Parte A) |
| 5 | Fazer o teste de mesa com os valores-limite | A tabela T1 a T10, no caderno (AT05, Parte B) |
| — | O fluxograma com as três faixas e a recusa, na ordem do código | `SA2_Fluxograma_P07.drawio`, com 1 commit (AT05, Parte C) |
| 6 | Depurar a versão defeituosa e registrar a causa | O relato do defeito, no caderno (AT05, Parte D) |

Ao final, o repositório terá **8 commits**: os 5 das Aulas 5 e 6 e os 3 de hoje. Na Aula 8, o programa é conferido com a bateria de casos de teste e a SA2 é entregue (etapa 7).

**A versão antiga.** A equipe recebeu uma versão antiga do programa (`Codigo_Fonte/SA2_VersaoAntiga_P07`). Ela classifica nas três faixas, mas alguma leitura sai na faixa errada. A sua tarefa é descobrir **qual** leitura, **em que linha** está o defeito e **qual é a causa**, usando o ponto de interrupção e a janela Locais (critério LOG-SA2-CR04).

## 11. Erros comuns

| O que aparece | Por quê | Como resolver |
|---|---|---|
| Leituras muito altas saem ATENÇÃO (teste real: 90,0 °C e 12,5 mm/s deu `Faixa: ATENÇÃO`) | A pergunta da ATENÇÃO veio antes da do CRÍTICO. Toda leitura CRÍTICA também passa no teste da ATENÇÃO | Pergunte primeiro o CRÍTICO (seção 4) |
| 500 °C sai CRÍTICO (teste real) | A recusa veio depois das faixas | A recusa é a **primeira** pergunta (seção 6) |
| Uma situação nunca aparece (teste real: a barra com energia 0 deu PERIGO) | A pergunta mais restrita veio depois da mais larga | Pergunte primeiro a mais restrita (seção 4) |
| Um valor exatamente no limite (85 °C, 70 °C, 11 mm/s ou 7 mm/s) sai na faixa de baixo | `>` no lugar de `>=` | O limite é "maior **ou igual**": `>=` (Aula 6) |
| 0 °C ou 150 °C saem como inválidas (teste real: 0 °C e 0 mm/s deu `Leitura inválida`) | `<=` ou `>=` na recusa | Os limites da faixa do sensor são válidos: `<` e `>` |
| `FormatException: The input string 'abc' was not in a correct format.` | Digitou letras (ou nada) no lugar do número | Execute de novo e digite o número, com vírgula |
| O programa não para no ponto de interrupção | Executou com **Iniciar Sem Depurar** (Ctrl+F5), ou ele ainda espera a digitação no console | Use o botão verde (F5) e digite os valores no console |
| O programa terminou com o código 3221225786 (0xc000013a) | O console foi fechado com o programa parado | Não feche o console; encerre com **Parar Depuração** |
| A janela Locais não aparece | Outra aba está na frente (Automáticos ou Inspeção 1) | Clique na aba **Locais**, embaixo |

## 12. Onde isso aparece na indústria

- **Alarmes em faixas:** sistemas de supervisão de máquinas classificam leituras em faixas (normal, alerta, alarme), sempre da mais grave para a mais leve, como a P-07.
- **Validação de sensor:** um sensor desligado ou com cabo partido costuma mandar um valor fora da faixa de medição. O sistema recusa esse valor e avisa "confira o sensor", em vez de dar um alarme falso ou esconder um problema real.
- **Teste e depuração:** o Plano de Curso cita a **depuração** entre as técnicas de programação do técnico (PC p. 14, padrão de desempenho 1.2.3). Corrigir um programa que alguém escreveu antes, encontrando a linha e a causa do defeito, é uma tarefa comum no trabalho.

## 13. Resumo

- O **`else if`** junta uma pergunta nova depois do `else`. A **decisão encadeada** escolhe **um** entre três caminhos ou mais.
- O programa **para na primeira resposta Sim**: a ordem das perguntas muda o resultado. Pergunte primeiro a situação **mais restrita** (a mais grave).
- No fluxograma, cada `if` e `else if` é um losango; o seguinte fica na seta **Não** do anterior.
- **Recusar** a leitura impossível é a **primeira** pergunta.
- Uma condição pode ser guardada numa variável **`bool`**.
- O **teste de mesa** executa o programa no papel, linha por linha.
- O **depurador** para o programa no **ponto de interrupção**, mostra as variáveis na janela **Locais** e avança uma linha com **Pular método (F10)**.

## 14. Palavras novas

| Palavra | O que é |
|---|---|
| `else if` | "Senão, se": uma pergunta nova, feita só quando as anteriores deram Não |
| Decisão encadeada | Uma sequência de `if`, `else if` e `else`: só um caminho acontece |
| Validação (recusa) | Conferir se o valor faz sentido antes de usar |
| Faixa de medição | Os valores que o sensor consegue medir |
| Teste de mesa | Executar o programa à mão, anotando as variáveis e as respostas numa tabela |
| Depurador | Ferramenta que para o programa e mostra as variáveis, linha por linha |
| Ponto de interrupção | A linha marcada onde o depurador para o programa |
| Janela Locais | A janela do Visual Studio com as variáveis e os valores de agora |
| Pular método (F10) | Executa uma linha e para na próxima |
| Defeito | Um erro no programa que faz o resultado sair errado, mesmo compilando |

## 15. Verifique o que aprendeu

1. No exemplo da barra completa, com energia 26, quais perguntas o programa faz? O que aparece?
2. Com energia −5, o que aparece? Quantas perguntas são feitas?
3. No resultado da partida, por que o `else` não precisa de pergunta?
4. Por que a barra com as perguntas na ordem trocada (seção 4) nunca mostra FIM DE JOGO?
5. Na P-07, por que a pergunta do CRÍTICO vem antes da pergunta da ATENÇÃO? Use a leitura 8 (90,0 °C e 12,5 mm/s) para explicar.
6. Escreva em C# a condição "a vibração está fora de 0 a 50 mm/s".
7. Por que a recusa da leitura impossível é a primeira pergunta? Use 500 °C para explicar.
8. Faça o teste de mesa da barra completa com energia 0 (tabela como a da seção 8).
9. No depurador, o que mostra a seta amarela? A linha dela já foi executada?
10. Qual é a diferença entre **Iniciar Depuração (F5)** e **Iniciar Sem Depurar (Ctrl+F5)**?
