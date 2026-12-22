# Recuperação da SA2 — Alerta do compressor de ar CP-02

**Lógica de Programação e Algoritmos (LOG) · SA2 · Recuperação paralela (MSEP p. 157-158)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os limites e a faixa do sensor também são fictícios: não vêm de norma nem de fabricante. Material entregue pelo docente só aos alunos que vão fazer a recuperação. A data e o horário seguem o Regimento da unidade e o calendário da escola.

Nome: ______________________________________ Data: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

Partes que você vai fazer (o docente marca): ( ) 1 e 2 — Programa ( ) 3 — Fluxograma ( ) 4 — Defeito ( ) Commits

## O caso

O compressor de ar CP-02 abastece as ferramentas pneumáticas da Metalúrgica Horizonte. Ele tem dois sensores: pressão e temperatura. A manutenção quer o mesmo tipo de alerta da prensa P-07.

| Ordem | Quando | O programa mostra |
|---|---|---|
| 1 | pressão fora de 0 a 16 bar **ou** temperatura fora de 0 a 150 °C | `Leitura inválida: confira o sensor.` |
| 2 | pressão ≥ 10 bar **ou** temperatura ≥ 100 °C | `Faixa: CRÍTICO` |
| 3 | pressão ≥ 8 bar **ou** temperatura ≥ 80 °C | `Faixa: ATENÇÃO` |
| — | nos outros casos | `Faixa: NORMAL` |

## Roteiro de estudo (antes da recuperação)

Faça na ordem. Leve as dúvidas para o atendimento com o docente.

1. Releia o Material Teórico da Aula 8, seções 2 a 5.
2. Execute o `Exemplo_ControleDoVideogame` com os 6 casos da seção 3. Para cada um, diga qual foi a primeira pergunta com Sim.
3. Refaça a AT01 (a parada nos boxes) sem olhar o seu projeto antigo.
4. Refaça no papel a tabela da AT03 (leituras D1 a D5).
5. Se vai fazer a Parte 4, releia o Guia do Visual Studio, seção 14, e refaça a AT04 da Aula 7 (as estrelas da fase).
6. Releia com o docente o que não foi atendido na sua SA2.

## Parte 1 — O programa

1. Na pasta do seu repositório (`LOG\Aula04\SA1_FechamentoTurno`), acrescente à solução um projeto de console chamado `SA2_Compressor` (Guia do Visual Studio, seção 13).
2. Leia do teclado, nesta ordem: a pressão e a temperatura, com casas decimais (`double`).
3. Escreva a decisão, com a recusa e as três faixas.
4. Grave um commit: `Classifica a leitura do compressor CP-02`.

## Parte 2 — O teste

Escreva a faixa **pela regra** antes de executar.

| Caso | Pressão (bar) | Temperatura (°C) | Pela regra | Apareceu | Confere? |
|---|---|---|---|---|---|
| R1 | 7,9 | 79,9 | | | |
| R2 | 8,0 | 60,0 | | | |
| R3 | 6,0 | 80,0 | | | |
| R4 | 9,9 | 99,9 | | | |
| R5 | 10,0 | 70,0 | | | |
| R6 | 7,0 | 100,0 | | | |
| R7 | -1,0 | 50,0 | | | |
| R8 | 16,0 | 150,0 | | | |
| R9 | 5,0 | 150,1 | | | |

**Pergunta.** Com 11,0 bar e 70,0 °C, quais perguntas dariam Sim? O que apareceria se a ATENÇÃO viesse antes do CRÍTICO?

____________________________________________________________________________

____________________________________________________________________________

## Parte 3 — O fluxograma

1. No draw.io, desenhe a decisão do compressor, com três losangos na ordem do seu código e **Sim** e **Não** em todas as saídas.
2. Salve como `SA2_Fluxograma_CP02.drawio`, na pasta do repositório.
3. Grave um commit: `Fluxograma do alerta do compressor CP-02`.

## Parte 4 — O defeito da versão antiga

O docente entrega o projeto `Compressor_VersaoAntiga`. Copie para `LOG\Aula08`, fora do repositório. Ela só classifica (não tem recusa), e uma leitura válida sai na faixa errada.

1. Execute os casos R1 a R6 e descubra qual sai errado.
2. Marque o ponto de interrupção na linha **15**, inicie com F5, digite a leitura e confira as variáveis na janela **Locais**.
3. Corrija a linha do defeito e execute de novo.
4. Chame o docente com o programa parado no ponto de interrupção e preencha:

| Campo | Resposta |
|---|---|
| Leitura que sai errada | |
| Faixa que apareceu e faixa certa | |
| Variável com o valor errado e a linha dela | |
| Causa | |
| Correção | |

## Critérios (os mesmos da SA2)

| Critério | Atende quando... |
|---|---|
| CR01 | Classifica corretamente todos os casos, inclusive os valores-limite (8 e 10 bar; 80 e 100 °C). |
| CR02 | Combina as condições dos dois sensores com o operador lógico adequado. |
| CR03 | O fluxograma usa o símbolo de decisão com saídas rotuladas e corresponde à ordem dos testes no código. |
| CR04 | Usa ponto de interrupção e inspeção de variáveis para localizar o defeito e registra a linha e a causa. |
| CR05 | Grava commits cujas mensagens descrevem a mudança feita; o repositório tem pelo menos quatro. |
| CR06 | Decompõe a regra em condições e justifica a ordem dos testes. |
