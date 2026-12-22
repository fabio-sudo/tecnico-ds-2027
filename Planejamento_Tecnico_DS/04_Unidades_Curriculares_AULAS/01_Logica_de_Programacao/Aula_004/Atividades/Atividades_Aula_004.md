# Aula 4 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA1 — Fechamento do turno na linha de estampagem (entrega)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula04` e salve nela todos os projetos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | Fixação: que tipo de variável? | Individual, no papel | 8 min | E2 |
| AT02 | Prática guiada: o aproveitamento no futsal | Individual, no Visual Studio, junto com o docente | 18 min | E3 |
| AT03 | A pontuação na corrida do videogame | Individual, no Visual Studio | 12 min | E4 |
| AT04 | Caça aos erros de cálculo: a campanha do time | Dupla, no Visual Studio | 15 min | E4 |
| AT05 | **Prova prática da SA1:** o fechamento do turno | Individual, no Visual Studio | 80 min | E5 |
| AT06 | Complementar: e se a linha ficou parada o turno todo? | Individual, no Visual Studio | 10 min | Para quem entregar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da entrega passo a passo | Individual, com o docente | 80 min | No lugar do enunciado da AT05, por indicação do docente |

**Projetos prontos** (pasta `Codigo_Fonte`, entregue pelo docente):

- `Exemplo_FichaPersonagem`: exemplo resolvido, variáveis, tipos e constante;
- `Exemplo_MediaBasquete`: exemplo resolvido, a divisão de inteiros;
- `Exemplo_TreinoCorrida`: exemplo resolvido, ler números do teclado e calcular;
- `AT04_CampanhaComErros`: programa com 2 erros de cálculo, para a AT04;
- `SA1_ponto_de_partida.txt`: as linhas de boas-vindas e o plano da Aula 2, para quem não tiver o projeto da Aula 3.

Como usar o Visual Studio: `../../Ferramentas/Guia_Visual_Studio.pdf`. Seções mais usadas hoje: 2 a 5 (criar o projeto), 7 (executar), 9 (erros) e 10 (abrir um projeto pronto).

**Como digitar os números quando o programa pergunta:** clique na janela do console, digite **só o número inteiro** (sem ponto, sem vírgula) e aperte **Enter**.

---

## AT01 — Fixação: que tipo de variável?

- **Contextualização:** todo jogo guarda números e textos enquanto roda: vidas, moedas, tempo, nome do personagem. Antes de programar, é preciso escolher o tipo certo de cada um.
- **Objetivo:** escolher o tipo de dado adequado para cada valor e reconhecer as regras de variáveis, constantes e atribuição.
- **Tempo estimado:** 8 min (5 para responder, 3 para corrigir).
- **Recursos:** este caderno; Material Teórico, seções 2 a 6.
- **Conhecimentos envolvidos:** 3 Lógica de programação; 3.1 Variáveis; 3.2 Constantes; 3.3.1 Atribuição (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB05 — Utilizar variáveis para armazenar valores durante a execução de um programa (PC p. 29); LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** ter acompanhado a explicação e a demonstração da E2.
- **Entregáveis:** respostas no caderno.
- **Critérios de avaliação:** formativa, sem nota. Acerta pelo menos 8 dos 10 itens.
- **Evidências esperadas:** respostas no caderno; participação na correção.

**Enunciado.**

**Parte A.** Escreva o tipo de cada valor: `int`, `double`, `string` ou `const int` (inteiro que nunca muda no programa).

1. ( ) O número de gols de uma partida.
2. ( ) O tempo de uma volta na pista: 42,5 segundos.
3. ( ) O nome do jogador: Bia.
4. ( ) As vidas no começo de toda fase: sempre 3.
5. ( ) A altura do jogador: 1,82 m.
6. ( ) As moedas coletadas na fase.

**Parte B.** Marque **V** (verdadeiro) ou **F** (falso).

7. ( ) Em C#, o sinal `=` quer dizer "igual", como na matemática.
8. ( ) `int media = 61 / 3;` guarda o valor 20.
9. ( ) `pecas produzidas` é um nome válido para uma variável.
10. ( ) O valor de uma constante pode mudar no meio do programa.

---

## AT02 — Prática guiada: o aproveitamento no futsal

- **Contextualização:** no último jogo do time de futsal da escola, o ala chutou 12 vezes e fez 3 gols. O técnico quer saber o aproveitamento dos chutes, em percentual.
- **Objetivo:** declarar variáveis, calcular um percentual e ver, na prática, a armadilha da divisão de inteiros.
- **Tempo estimado:** 18 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; Material Teórico, seções 7 a 9.
- **Conhecimentos envolvidos:** 3.1 Variáveis; 3.3 Operadores; 3.3.1 Atribuição; 3.3.2 Aritméticos (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas (PC p. 29); LOG-CB12 — Manipular os diferentes tipos de dados na elaboração de programas (PC p. 30).
- **Requisitos:** pasta `LOG\Aula04` criada; ter acompanhado o exemplo da média no basquete.
- **Entregáveis:** projeto `LOG\Aula04\AT02_Aproveitamento`.
- **Critérios de avaliação:** formativa, sem nota. O programa compila e mostra `Aproveitamento: 25,0 %`; o aluno explica por que a primeira versão mostrou 0.
- **Evidências esperadas:** o console com o resultado certo, mostrado ao docente; a explicação no caderno.

**Enunciado.**

1. Crie um projeto **Aplicativo do Console** chamado `AT02_Aproveitamento`, em `LOG\Aula04` (Guia, seções 2 a 5).
2. Apague a linha do modelo e escreva:

```csharp
// AT02 - Aproveitamento nos chutes ao gol (futsal)
int chutes = 12;
int gols = 3;
double aproveitamento = gols / chutes * 100;

Console.WriteLine($"Chutes: {chutes}");
Console.WriteLine($"Gols: {gols}");
Console.WriteLine($"Aproveitamento: {aproveitamento:F1} %");
```

3. Execute. Anote o aproveitamento que apareceu: ____________. Está certo? Faça a conta na calculadora: 3 ÷ 12 × 100 = ____________.
4. Explique no caderno, com as suas palavras, por que deu esse valor (Material Teórico, seção 8).
5. Corrija a linha do cálculo para `double aproveitamento = gols * 100.0 / chutes;`. Execute de novo e confira.
6. Troque os valores para 15 chutes e 4 gols. Calcule à mão antes de executar: ____________. Execute e compare.

---

## AT03 — A pontuação na corrida do videogame

- **Contextualização:** no jogo de corrida, cada volta completada vale 100 pontos, e cada moeda coletada vale mais 1 ponto. O jogo também mostra quantas voltas, em percentual, o jogador fez sem bater.
- **Objetivo:** escrever um programa que lê números do teclado, usa uma constante, calcula e mostra os resultados, e testá-lo com casos de teste.
- **Tempo estimado:** 12 min.
- **Recursos:** Visual Studio; projeto `Exemplo_TreinoCorrida` (modelo); Material Teórico, seções 4, 10 e 11.
- **Conhecimentos envolvidos:** 3.1 Variáveis; 3.2 Constantes; 3.3.1 Atribuição; 3.3.2 Aritméticos (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB05 e LOG-CB06 (PC p. 29); LOG-CB12 (PC p. 30).
- **Requisitos:** AT02 concluída.
- **Entregáveis:** projeto `LOG\Aula04\AT03_PontuacaoCorrida`; tabela de teste preenchida.
- **Critérios de avaliação:** formativa, sem nota. Os pontos são uma constante; os dois casos da tabela conferem.
- **Evidências esperadas:** o console com o caso A; a tabela preenchida.

**Enunciado.**

1. Crie o projeto `AT03_PontuacaoCorrida`, em `LOG\Aula04`.
2. Declare a constante `PontosPorVolta`, valendo 100.
3. Leia do teclado, nesta ordem: as voltas completadas, as moedas coletadas e as voltas sem batida. Use o par de linhas `Console.Write` e `Convert.ToInt32(Console.ReadLine())` para cada uma.
4. Calcule:
   - **pontos** = voltas × 100 + moedas;
   - **percentual de voltas sem batida** = voltas sem batida × 100 ÷ voltas.
5. Mostre os dois resultados. O percentual com uma casa decimal (`:F1`).
6. Teste com os dois casos e preencha a tabela:

| Caso | Voltas | Moedas | Sem batida | Pontos esperados | Pontos obtidos | % esperado | % obtido | Confere? |
|---|---|---|---|---|---|---|---|---|
| A | 5 | 37 | 4 | 537 | | 80,0 | | |
| B | 3 | 15 | 2 | 315 | | 66,7 | | |

**Tela esperada no caso A** (saída real do programa de referência; os números depois dos dois-pontos nas três primeiras linhas são digitados):

```text
Voltas completadas: 5
Moedas coletadas: 37
Voltas sem batida: 4
Pontos: 537
Voltas sem batida: 80,0 %
```

---

## AT04 — Caça aos erros de cálculo: a campanha do time

- **Contextualização:** um colega fez um programa para calcular a campanha do time no campeonato. O programa compila, não tem nenhum erro na Lista de Erros, mas o técnico desconfiou dos números.
- **Objetivo:** usar casos de teste para encontrar e corrigir erros de cálculo que o compilador não aponta.
- **Tempo estimado:** 15 min, em dupla.
- **Recursos:** Visual Studio; projeto `AT04_CampanhaComErros`; calculadora; Material Teórico, seções 7, 8 e 11.
- **Conhecimentos envolvidos:** 3.3 Operadores; 3.3.2 Aritméticos (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB06 — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas; LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT03 concluída.
- **Entregáveis:** projeto `AT04_CampanhaComErros` corrigido, na pasta `LOG\Aula04`; tabela de teste preenchida; os 2 erros anotados.
- **Critérios de avaliação:** formativa, sem nota. Os 3 casos conferem depois da correção; a dupla diz qual era cada erro.
- **Evidências esperadas:** a tabela com esperado e obtido; o código corrigido.

**Regras do campeonato.** Vitória vale 3 pontos, empate vale 1, derrota vale 0. Jogos = vitórias + empates + derrotas. **Aproveitamento** = pontos ganhos × 100 ÷ (jogos × 3).

**O código do colega:**

![Código da AT04 com dois erros de cálculo](img/AT04_codigo_com_erros.png)

**Enunciado.**

1. Copie a pasta `AT04_CampanhaComErros` para `LOG\Aula04` e abra o projeto (Guia, seção 10).
2. **Antes de executar**, calcule à mão o resultado esperado dos três casos e escreva na tabela.
3. Execute cada caso e anote o obtido.
4. Onde o obtido for diferente do esperado, procure a linha da conta errada. São **2 erros**.
5. Corrija um erro de cada vez e teste **os três casos** de novo depois de cada correção.

| Caso | Vitórias | Empates | Derrotas | Pontos esperados | Pontos obtidos | Aproveitamento esperado | Aproveitamento obtido |
|---|---|---|---|---|---|---|---|
| A | 5 | 2 | 3 | | | | |
| B | 10 | 0 | 0 | | | | |
| C | 0 | 3 | 1 | | | | |

Os 2 erros eram: (1) ______________________________ (2) ______________________________

---

## AT05 — Prova prática da SA1: o fechamento do turno

- **Contextualização:** você é desenvolvedor(a) júnior da equipe de TI da Metalúrgica Horizonte. Na Aula 1 você escreveu o algoritmo, na Aula 2 o fluxograma e o pseudocódigo, e na Aula 3 a tela de boas-vindas em C#. Hoje é a entrega: o programa que o líder do turno vai usar. Ele digita os números da ficha e o programa mostra os quatro indicadores. O líder separou três turnos reais para testar.
- **Objetivo:** implementar em C# o programa de console que lê os dados do turno e exibe os quatro indicadores, e testá-lo com os três casos fornecidos.
- **Tempo estimado:** 80 min.
- **Recursos:** Visual Studio; o seu projeto `LOG\Aula03\AT05_BoasVindasTurno` (ou o arquivo `SA1_ponto_de_partida.txt`); as regras da fábrica (abaixo); calculadora; Material Teórico; os exemplos e os projetos de hoje. **Não vale consultar colegas.**
- **Conhecimentos envolvidos:** 3 Lógica de programação; 3.1 Variáveis; 3.2 Constantes; 3.3 Operadores; 3.3.1 Atribuição; 3.3.2 Aritméticos (PC p. 29); 4.3 Recursos e interfaces (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB05, LOG-CB06 e LOG-CB09 (PC p. 29); LOG-CB12, LOG-CB13 e LOG-CS01 (PC p. 30).
- **Requisitos:** AT02 a AT04 concluídas; projeto da Aula 3.
- **Entregáveis:** (1) projeto `LOG\Aula04\SA1_FechamentoTurno`; (2) a tabela de casos de teste preenchida; (3) a autoavaliação da SA1.
- **Critérios de avaliação:** **somativa**, pelos critérios CR03, CR04 e CR05 da SA1 (abaixo) e CR06 (autogestão, observado pelo docente durante toda a SA1).
- **Evidências esperadas:** o projeto na pasta, compilando; o console com cada caso; a tabela preenchida.

**Regras da fábrica** (as mesmas da ficha do turno da Aula 2):

| Regra | Valor |
|---|---|
| Duração programada do turno | 480 min (8 h) |
| Meta de produção | 120 peças boas por hora (meta do turno: 120 × 8 = 960 peças) |

1. **Peças boas** (produção líquida) = peças produzidas − peças refugadas.
2. **Percentual de refugo** = peças refugadas ÷ peças produzidas × 100.
3. **Horas efetivas** = (480 − minutos de parada) ÷ 60.
4. **Produção por hora efetiva** = peças boas ÷ horas efetivas.
5. **Atingimento da meta** (percentual da meta) = peças boas ÷ 960 × 100.

**Enunciado.**

1. Crie um projeto de console chamado `SA1_FechamentoTurno`, em `LOG\Aula04`.
2. Abra o seu `LOG\Aula03\AT05_BoasVindasTurno\Program.cs` (ou o `SA1_ponto_de_partida.txt`), copie todo o código e cole no `Program.cs` novo. Na primeira linha, troque para `// Fechamento do turno - versão 2 (Aula 4)`.
3. Declare como **constantes** a duração do turno (480) e a meta por hora (120).
4. Depois das boas-vindas, **leia do teclado**, nesta ordem: peças produzidas, peças refugadas e minutos de parada.
5. **Calcule** os quatro indicadores com as regras da fábrica. Escolha o tipo de cada variável: inteiro para contagens; com casas decimais para percentuais e horas.
6. **Mostre** os quatro indicadores, com uma casa decimal nos que têm casas decimais. Use estes textos:

```text
Peças boas: ...
Percentual de refugo: ... %
Produção por hora efetiva: ... peças/h
Atingimento da meta: ... %
```

7. Use o plano da Aula 2 (os comentários no fim do código) como guia. Quando tudo estiver pronto, pode apagar os comentários do plano.
8. **Teste** com os três casos e preencha a tabela. Se algum valor não conferir, procure a conta errada, corrija e teste de novo os três casos.
9. Mostre ao docente e preencha a autoavaliação.

**Tabela de casos de teste** (os três turnos que o líder separou):

| Caso | Produzidas | Refugadas | Parada (min) | Indicador | Esperado | Obtido | Confere? |
|---|---|---|---|---|---|---|---|
| 1 — Turno A | 900 | 27 | 45 | Peças boas | 873 | | |
| | | | | Refugo | 3,0 % | | |
| | | | | Produção por hora | 120,4 peças/h | | |
| | | | | Meta | 90,9 % | | |
| 2 — Turno B | 1000 | 50 | 0 | Peças boas | 950 | | |
| | | | | Refugo | 5,0 % | | |
| | | | | Produção por hora | 118,8 peças/h | | |
| | | | | Meta | 99,0 % | | |
| 3 — Turno C | 410 | 41 | 240 | Peças boas | 369 | | |
| | | | | Refugo | 10,0 % | | |
| | | | | Produção por hora | 92,2 ou 92,3 peças/h | | |
| | | | | Meta | 38,4 % | | |

> No caso 3, a conta exata dá 92,25. Com uma casa decimal, o C# mostra 92,2 e a calculadora arredonda para 92,3. Os dois conferem (Material Teórico, seção 9).

**Critérios da prova** (os mesmos do plano de avaliação da SA1; o docente usa esta lista):

| Critério | Capacidade | Atende quando... |
|---|---|---|
| CR03 | LOG-CB05, LOG-CB12 | Cada dado do turno está em variável de tipo adequado (inteiro para contagens; real para percentuais e tempos) e a meta por hora está declarada como constante. |
| CR04 | LOG-CB06, LOG-CB09 | Os quatro indicadores coincidem com os valores esperados nos três casos de teste fornecidos. |
| CR05 | LOG-CB13 | O projeto é criado, compilado e executado na IDE sem erros de compilação. |

> CR01 e CR02 (ordem dos passos e fluxograma) já foram avaliados no fluxograma e no pseudocódigo da Aula 2. CR06 (autogestão) é observado pelo docente durante toda a SA1.

---

## AT06 — Complementar: e se a linha ficou parada o turno todo?

*Para quem entregar a AT05 antes do tempo.*

- **Contextualização:** num dia de manutenção geral, a linha ficou parada os 480 minutos do turno. O líder quer saber o que o programa mostra nesse caso.
- **Objetivo:** testar o programa com um caso-limite e explicar o resultado.
- **Tempo estimado:** 10 min.
- **Recursos:** o seu projeto `SA1_FechamentoTurno`; Material Teórico, seção 8.
- **Conhecimentos envolvidos:** 3.3.2 Aritméticos (PC p. 29).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT05 entregue ao docente.
- **Entregáveis:** respostas no caderno.
- **Critérios de avaliação:** formativa, sem nota. O aluno executa o caso, anota o resultado e explica de onde ele vem.
- **Evidências esperadas:** respostas no caderno.

**Enunciado.** **Não altere o projeto entregue.** Execute o `SA1_FechamentoTurno` com: 900 peças produzidas, 27 refugadas e **480** minutos de parada.

1. Quanto vale a variável das horas efetivas nesse caso? ____________
2. O que apareceu na linha da produção por hora? ____________
3. Por que apareceu isso? (Pense: dá para dividir por zero?)
4. Faz sentido a linha ter produzido 900 peças com 480 minutos de parada? O que o programa deveria fazer quando a ficha vem com um número assim? (Você vai aprender a fazer o programa decidir na SA2.)

---

## AT07 — Apoio: roteiro da entrega passo a passo

*No lugar do enunciado da AT05, por indicação do docente. O programa, a tabela e os critérios são os mesmos da AT05.*

- **Contextualização:** a mesma entrega da AT05, com um roteiro em passos curtos e uma linha-modelo dos exemplos da aula em cada passo.
- **Objetivo:** implementar o programa do fechamento do turno seguindo um roteiro, e testá-lo com os três casos.
- **Tempo estimado:** 80 min, com acompanhamento do docente.
- **Recursos:** os mesmos da AT05; projeto `Exemplo_TreinoCorrida` aberto ao lado.
- **Conhecimentos envolvidos:** os mesmos da AT05.
- **Capacidades desenvolvidas:** as mesmas da AT05.
- **Requisitos:** AT02 concluída.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** **somativa**, pelos mesmos critérios CR03, CR04 e CR05. O uso do roteiro fica registrado na ficha de observação.
- **Evidências esperadas:** as mesmas da AT05.

**Roteiro.** Faça um passo de cada vez. No fim de cada passo, compile: a Lista de Erros deve ficar vazia.

| Passo | O que fazer | Linha-modelo dos exemplos da aula |
|---|---|---|
| 1 | Crie o projeto `SA1_FechamentoTurno` em `LOG\Aula04` e cole as boas-vindas da Aula 3. | (Aula 3) |
| 2 | Escreva as duas constantes: a duração do turno (480) e a meta por hora (120). | `const int MetrosPorVolta = 400;` |
| 3 | Leia as peças produzidas: uma linha com a pergunta e outra com a leitura. | `Console.Write("Voltas na pista: ");` e `int voltas = Convert.ToInt32(Console.ReadLine());` |
| 4 | Do mesmo jeito, leia as peças refugadas e os minutos de parada. | (igual ao passo 3) |
| 5 | Calcule as peças boas (regra 1). Contagem: `int`. | `int metros = voltas * MetrosPorVolta;` |
| 6 | Calcule o percentual de refugo (regra 2). Percentual: `double`, com `100.0` antes de dividir. | `double aproveitamento = gols * 100.0 / chutes;` |
| 7 | Calcule as horas efetivas (regra 3). Horas: `double`, com `60.0`. | `double horas = minutos / 60.0;` |
| 8 | Calcule a produção por hora (regra 4). | `double velocidade = quilometros / horas;` |
| 9 | Calcule o atingimento da meta (regra 5). | (igual ao passo 6) |
| 10 | Mostre os quatro indicadores com os textos da AT05. | `Console.WriteLine($"Velocidade média: {velocidade:F1} km/h");` |
| 11 | Execute com o caso 1 e confira com a tabela. Depois, casos 2 e 3. | |
