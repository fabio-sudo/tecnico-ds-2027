# Recuperação da SA3 — Monitor da estufa de pintura

**Lógica de Programação e Algoritmos (LOG) · SA3 · Recuperação paralela (MSEP p. 157-158)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. O limite de temperatura e a faixa do sensor também são fictícios: não vêm de norma nem de fabricante. Material entregue pelo docente só aos alunos que vão fazer a recuperação. As datas são combinadas com o docente e seguem o Regimento da unidade e o calendário da escola.

Nome: ______________________________________ Data de início: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

| O docente marca | Parte | Critério | Entregar até |
|---|---|---|---|
| ( ) | 1 — Ler as temperaturas e mostrar o resumo | CR01 | |
| ( ) | 2 — A tabela das zonas | CR02 | |
| ( ) | 3 — O arquivo e o relatório | CR03 | |
| ( ) | 4 — Arrumar um código | CR04 | |
| ( ) | 5 — O repositório | CR05 | |
| ( ) | 6 — O registro de decisões | CR06 | |

## O caso

Depois da pintura, as peças da Metalúrgica Horizonte secam numa **estufa**. Ela tem duas zonas, Z1 e Z2, e cinco horas de operação por turno.

Na prensa, o problema era **esquentar demais**. Na estufa, é o contrário: abaixo de **60 °C** a tinta não seca direito.

| Item | Prensa (o que você já fez) | Estufa (o que você vai fazer) |
|---|---|---|
| Alerta | temperatura **a partir de** 70 °C | temperatura **abaixo de** 60 °C: é a **leitura fria** |
| Sensor | de 0 a 150 °C | de 0 a 120 °C |
| Leituras do turno | de 1 a 8 | de 1 a 6 |
| Tabela | 3 prensas × 4 horas | 2 zonas × 5 horas |

**Atenção:** 60,0 °C já serve. A leitura fria é **menor** que 60.

## Roteiro de estudo (antes de começar)

Estude só as linhas das partes marcadas. Leve as dúvidas para o atendimento com o docente.

| Parte | Releia no Material Teórico | Refaça |
|---|---|---|
| 1 | Aula 9, seções 2 a 6; Aula 10, seções 5 a 9; Aula 15, seção 12 | O `Exemplo_LerNivel` (Aula 15) |
| 2 | Aula 12, seções 3 a 10 | O `Exemplo_PassosDoGrupo` (Aula 12) |
| 3 | Aula 13, seções 4 a 10; Aula 14, seções 2 a 4 e 9 a 12 | O `Exemplo_RelatorioDePassos` (Aula 14) |
| 4 | Aula 14, seções 5 a 8; Aula 16, seções 3 e 4 | A AT03 da Aula 14 (o placar sujo) |
| 5 | Aula 15, seções 3 a 11 | A AT03 da Aula 15 |
| 6 | Aula 16, seção 8 | — |

## Parte 1 — Ler as temperaturas e mostrar o resumo

1. Crie um projeto de console chamado `Estufa_Resumo`, em `LOG\Recuperacao_SA3`.
2. Pergunte quantas leituras, de 1 a 6. Letra ou valor fora da faixa: pergunte de novo.
3. Leia as temperaturas num vetor. Letra, valor abaixo de 0 ou acima de 120: pergunte de novo.
4. Mostre a média, a máxima, a mínima e a quantidade de leituras frias.

Escreva o resultado **antes** de executar:

| Teste | O que digitar | O que deve aparecer (escreva antes) | Apareceu | Confere? |
|---|---|---|---|---|
| R1 | `a`, `7`, `3`, `58,0`, `frio`, `121`, `60,0`, `64,5` | Quantas vezes o programa pergunta de novo? \_\_\_ Média \_\_\_\_ Máxima \_\_\_\_ Mínima \_\_\_\_ Frias \_\_\_ | | |
| R2 | `1`, `59,9` | Frias \_\_\_ | | |
| R3 | `2`, `60`, `120` | Frias \_\_\_ | | |

## Parte 2 — A tabela das zonas

1. Crie um projeto de console chamado `Estufa_Tabela`.
2. Guarde estas leituras numa matriz, escritas no código:

| Zona | Hora 1 | Hora 2 | Hora 3 | Hora 4 | Hora 5 |
|---|---|---|---|---|---|
| Z1 | 58,0 | 60,0 | 64,5 | 66,0 | 65,0 |
| Z2 | 55,5 | 59,5 | 62,0 | 63,0 | 61,0 |

3. Mostre a tabela com a média e as leituras frias de cada zona.
4. Na última linha, mostre as leituras frias de cada hora e o total.

**Antes de executar, faça à mão a zona Z2.** Média: \_\_\_\_\_\_\_\_ Leituras frias: \_\_\_\_\_\_\_\_

## Parte 3 — O arquivo e o relatório

O docente entrega a pasta `Arquivos_CSV`, com dois turnos. Se você não vai fazer a Parte 2, ele entrega também o projeto `Estufa_PartidaDaEtapa3`, com a tabela pronta: comece por ele.

1. Acrescente ao projeto o arquivo `leituras_estufa.csv`, com **Copiar sempre** (Guia do Visual Studio, seção 18).
2. Troque os valores escritos no código pela leitura do arquivo.
3. Linha com defeito: avise o número da linha, conte e siga.
4. Sem o arquivo: avise e não pare com erro.
5. Grave o relatório em `relatorio_estufa.txt`.

| Teste | O que deve acontecer (escreva antes) | Apareceu | Confere? |
|---|---|---|---|
| R4 — o arquivo da pasta `estufa` | A mesma tabela da Parte 2, com \_\_\_ linhas ignoradas | | |
| R5 — o arquivo da pasta `estufa_com_defeito` | Avisa a linha \_\_\_; média da Z2 \_\_\_\_\_\_; frias da Z2 \_\_\_ | | |
| R6 — o arquivo com outro nome | | | |

**Cuidado.** A leitura que falta fica com 0 na matriz, e 0 também é menor que 60. **Uma leitura que não existe não é uma leitura fria.** Como o seu programa separa as duas?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Parte 4 — Arrumar um código

O docente entrega o projeto `Estufa_CodigoSujo`. Ele funciona, mas só quem escreveu entende. Se você já fez a Parte 1, arrume o **seu** código.

1. Execute com `a`, `7`, `3`, `58,0`, `60,0`, `64,5` e copie a tela. Ela **não pode mudar**.
2. Arrume uma regra de cada vez: os nomes, os números mágicos, os métodos.
3. Execute depois de cada mudança.

| Regra | O que você achou (linha) | O que você fez |
|---|---|---|
| O nome diz o que é | | |
| Sem número mágico | | |
| Método curto, sem bloco repetido | | |

**Explique ao docente** uma escolha: por que esse trecho virou um método?

## Parte 5 — O repositório

1. Na pasta `LOG\Recuperacao_SA3`, crie o repositório com `.gitignore`.
2. Grave **um commit para cada parte** que você fizer.
3. Escreva o README, com o que faz, como executar, o que digitar, o que aparece e quem fez.
4. Crie no GitHub o repositório **privado** `monitor-da-estufa`, ligue e envie.
5. Convide o docente.

Se só o README ou o envio do Monitor de Turno ficou faltando, o docente pode pedir que você termine o **mesmo** repositório, sem criar outro.

## Parte 6 — O registro de decisões

Preencha enquanto trabalha, e não no fim. Pelo menos uma linha para cada parte que você fizer.

| Onde travei | O que a mensagem dizia | Onde procurei | O que decidi |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

Regra: **antes de chamar o docente, escreva as três primeiras colunas.**

## Critérios (os mesmos da SA3)

| Critério | Atende quando... |
|---|---|
| CR01 | Usa laço de repetição para validar a entrada e para percorrer as leituras, sem repetir blocos de código. |
| CR02 | Armazena as leituras em vetor e a tabela em matriz e calcula média, máxima, mínima e totais corretamente nos dados de teste. |
| CR03 | Lê o CSV fornecido e grava o relatório; trata arquivo ausente e linha inválida sem encerrar o programa de forma abrupta. |
| CR04 | Código limpo: nomes significativos, métodos curtos com uma responsabilidade e sem números mágicos (rubrica de 4 níveis, Aula 16). |
| CR05 | O repositório remoto no GitHub tem README e commits correspondentes às etapas feitas. |
| CR06 | Autonomia: consulta a documentação e registra as decisões antes de pedir ajuda (rubrica de 4 níveis, Aula 16). |

**No fim, uma conversa de 5 minutos:** você executa, o docente troca o arquivo e pergunta sobre um trecho do código.
