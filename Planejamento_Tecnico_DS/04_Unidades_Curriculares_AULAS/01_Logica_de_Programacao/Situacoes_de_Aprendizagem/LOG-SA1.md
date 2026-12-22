# LOG-SA1 — Fechamento do turno na linha de estampagem

> **Status de produção:** Aprovado pelo docente responsável em 15/12/2026 · **Versão:** v0.1 · **Categoria:** proposta da equipe. Empresa e dados fictícios, criados para fins didáticos.

## 1. Identificação

| Campo | Valor |
|---|---|
| Código | LOG-SA1 |
| Título | Fechamento do turno na linha de estampagem |
| Estratégia | Situação-problema (MSEP p. 116) |
| Módulo | Básico (PC p. 22) |
| Semestre | 1º (variante 3S, PC p. 23) |

## 2. Unidade curricular

Lógica de Programação e Algoritmos (LOG), 75 h, PC p. 29-31.

## 3. Carga horária

15 h = 4 encontros de 225 min (variante 3S).

## 4. Aulas relacionadas

- **LOG-A001** — Acolhimento, diagnóstico e algoritmos na indústria
- **LOG-A002** — Pseudocódigo e fluxograma do fechamento do turno
- **LOG-A003** — Do algoritmo ao programa: linguagens, .NET e Visual Studio
- **LOG-A004** — Variáveis, tipos e cálculos do turno — entrega da SA1

## 5. Capacidades básicas

- **LOG-CB01** — Identificar a sequência lógica de passos em um algoritmo *(PC p. 29)*
- **LOG-CB04** — Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões *(PC p. 29)*
- **LOG-CB05** — Utilizar variáveis para armazenar valores durante a execução de um programa *(PC p. 29)*
- **LOG-CB06** — Utilizar operadores aritméticos para realizar cálculos em expressões numéricas *(PC p. 29)*
- **LOG-CB09** — Utilizar lógica de programação para a resolução de problemas *(PC p. 29)*
- **LOG-CB12** — Manipular os diferentes tipos de dados na elaboração de programas *(PC p. 30)*
- **LOG-CB13** — Utilizar o ambiente integrado de desenvolvimento (IDE) *(PC p. 30)*

## 6. Capacidades socioemocionais

- **LOG-CS01** — Demonstrar autogestão *(PC p. 30)*

## 7. Conhecimentos (ementa, PC p. 29-30)

- 1 Lógica e algoritmos
- 1.1 Definição
- 1.2 Estruturas
- 1.2.1 Sequência
- 1.3 Fluxogramas
- 2 Linguagem de programação
- 2.1 Princípios
- 2.2 Caraterísticas
- 2.3 Tipos
- 2.3.1 Compilada
- 2.3.2 Interpretada
- 3 Lógica de programação
- 3.1 Variáveis
- 3.2 Constantes
- 3.3 Operadores
- 3.3.1 Atribuição
- 3.3.2 Aritméticos
- 4 Ambiente de desenvolvimento
- 4.1 Instalação e configuração
- 4.3 Recursos e interfaces

## 8. Estratégia de aprendizagem desafiadora

Situação-problema — MSEP p. 116. Escolha conforme MSEP 3.2.1.5, Etapa 2, b) (p. 137).

## 9. Contextualização profissional

Metalúrgica Horizonte (empresa fictícia): fabricante de peças estampadas para a indústria de máquinas agrícolas, com linha de prensas, três turnos e equipe própria de TI industrial.

Na Metalúrgica Horizonte, a linha de estampagem trabalha em três turnos. Ao final de cada turno, o líder anota em papel as peças produzidas, as peças refugadas, os minutos de parada e a meta por hora. Os indicadores do turno (produção líquida, percentual de refugo, produção por hora efetiva e atingimento da meta) são calculados à mão e chegam com erros à reunião diária de produção. O supervisor pediu à equipe de TI industrial uma ferramenta simples, que rode em qualquer computador da fábrica.

## 10. Desafio

Como desenvolvedor(a) júnior da equipe de TI industrial, descreva o algoritmo do fechamento do turno em passos e em fluxograma e implemente um programa console em C# que leia os dados do turno e exiba os quatro indicadores. O programa deve ser testado com os três casos reais que o líder separou (fornecidos pelo docente) antes da entrega.

## 11. Resultados esperados

- Algoritmo em passos (pseudocódigo) e fluxograma do fechamento do turno
- Programa console em C# que calcula os quatro indicadores
- Tabela de casos de teste com valores esperados e obtidos

## 12. Recursos disponíveis

- Computador por aluno com .NET SDK e Visual Studio (PC p. 30: laboratório com um computador/notebook por aluno)
- draw.io (diagrams.net) para o fluxograma
- Ficha do turno e casos de teste fornecidos pelo docente
- Projetor e quadro

## 13. Etapas de desenvolvimento

1. Compreender o problema: identificar entradas, processamento e saídas
2. Escrever o algoritmo em passos na ordem correta
3. Representar o algoritmo em fluxograma
4. Criar o projeto console e declarar as variáveis e constantes
5. Implementar os cálculos e a exibição formatada dos indicadores
6. Testar com os três casos e corrigir divergências
7. Entregar e apresentar o resultado ao docente

## 14. Critérios de avaliação

Dicotômico = atende/não atende (escala de cotejo); gradual = rubrica com 4 níveis (MSEP p. 129-133). A conversão em menção ou nota depende do Regimento da unidade (PEN-04).

| Id | Tipo | Capacidades | Critério |
|---|---|---|---|
| LOG-SA1-CR01 | Dicotômico | LOG-CB01 | Os passos do algoritmo estão na ordem que produz o resultado: todas as entradas antes dos cálculos e os cálculos antes da exibição. |
| LOG-SA1-CR02 | Dicotômico | LOG-CB04 | O fluxograma usa os símbolos convencionais de início/fim, entrada/saída e processo, com conexões que levam do início ao fim sem passos desconectados. |
| LOG-SA1-CR03 | Dicotômico | LOG-CB05, LOG-CB12 | Cada dado do turno está em variável de tipo adequado (inteiro para contagens; real para percentuais e tempos) e a meta por hora está declarada como constante. |
| LOG-SA1-CR04 | Dicotômico | LOG-CB06, LOG-CB09 | Os quatro indicadores coincidem com os valores esperados nos três casos de teste fornecidos. |
| LOG-SA1-CR05 | Dicotômico | LOG-CB13 | O projeto é criado, compilado e executado na IDE sem erros de compilação. |
| LOG-SA1-CR06 | Gradual | LOG-CS01 | Autogestão: organiza as etapas da SA e cumpre o prazo de entrega (rubrica de 4 níveis). |

## 15. Instrumentos de avaliação

- Prova prática: execução do programa com os casos de teste e lista de verificação (MSEP p. 128)
- Lista de verificação do fluxograma
- Ficha de observação da autogestão (MSEP p. 127)
- Autoavaliação (MSEP p. 129)

## 16. Evidências

- Arquivo .drawio e imagem do fluxograma
- Projeto C# (Program.cs) executando
- Tabela de testes preenchida
- Ficha de observação registrada pelo docente

## 17. Orientações ao docente

- Começar pelo problema do líder do turno e só depois apresentar termos técnicos.
- Na aula 1, usar o resultado da avaliação diagnóstica para formar duplas de apoio.
- Antes de corrigir, pedir ao aluno que explique o próprio fluxograma (mediação, MSEP p. 152).
- Preparar casos de teste com divisão por zero evitada (turno sem parada e turno com parada total) para discutir validação de dados.
- Verificar com a área de SO a instalação do .NET SDK e do Visual Studio no laboratório antes da aula 3.

## 18. Estratégias de recuperação

Contínua: durante as aulas 2 a 4, revisão imediata dos passos e do fluxograma em pequenos grupos a partir dos erros observados. Paralela: novo caso com os mesmos critérios (fechamento do turno do setor de embalagem), com roteiro de estudo e atendimento individual, conforme o Regimento da unidade (MSEP p. 157-158).

---
*Gerado por `_fontes/gerar_plano_log.py` em 15/12/2026. Alterações: registrar em `09_Historico_de_Alteracoes`.*