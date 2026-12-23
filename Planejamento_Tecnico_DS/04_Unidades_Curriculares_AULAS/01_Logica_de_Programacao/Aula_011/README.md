# Aula 11 — Vetores: as leituras do turno

[← Aula 10](../Aula_010/README.md) · [Trilha de Lógica](../README.md) · [Aula 12 →](../Aula_012/README.md)

**Aguardando validação** · v0.1 · 23/12/2026 · LOG-A011 · aula 3 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** a diferença entre posição e valor e dizer qual é a primeira e a última posição de um vetor;
- **criar** um vetor em C#, com os valores prontos ou com o tamanho, e **guardar** nele o que o usuário digita;
- **percorrer** o vetor com `for` para mostrar, somar, contar e achar o maior e o menor valor;
- **interpretar** a mensagem `IndexOutOfRangeException` e corrigir a causa;
- **guardar as leituras do turno** da P-07 num vetor, mostrar uma por uma e contar os alertas.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_011.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | Devolutiva da Etapa 1 (5); a frase com mais vermelhos e a pergunta que ficou (3); o quadro da SA3 (4); pasta `LOG\Aula11` e arquivos (3) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--devolutiva-e-a-pergunta-que-ficou-15-min--slides-1-a-7) |
| E2 | 30 | E se fossem 24 armários? (3); os armários numerados (5); AT01, os baús do jogo (12); demonstração: de cinco variáveis para um vetor (10) | [abrir (slides 8 a 17)](Material_do_Docente/Guia_do_Docente.md#e2--a-fileira-de-armários-30-min--slides-8-a-17) |
| E3 | 20 | AT02, o jogo "o vetor humano" (20) | [abrir (slides 18 a 25)](Material_do_Docente/Guia_do_Docente.md#e3--jogo-o-vetor-humano-20-min--slides-18-a-25) |
| E4 | 40 | AT03, os gols jogo a jogo: guardar, mostrar, consultar e errar de propósito (40) | [abrir (slides 26 a 32)](Material_do_Docente/Guia_do_Docente.md#e4--os-gols-jogo-a-jogo-40-min--slides-26-a-32) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | AT04, o ranking da rodada: o maior valor e a posição dele (25) | [abrir (slides 34 a 37)](Material_do_Docente/Guia_do_Docente.md#e5--o-ranking-da-rodada-25-min--slides-34-a-37) |
| E6 | 80 | O que o Monitor faz hoje (3); o exemplo das voltas da corrida (7); AT05, as leituras do turno (70) | [abrir (slides 38 a 46)](Material_do_Docente/Guia_do_Docente.md#e6--as-leituras-do-turno-80-min--slides-38-a-46) |
| E7 | 15 | Mostrar a um colega (4); quadro (4); semáforo (4); próxima aula (3) | [abrir (slides 47 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-47-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_011.md).

| Atividade | Tipo |
|---|---|
| AT01 — Os baús do jogo: posição, valor e percorrer (papel) | Atividade de fixação |
| AT02 — Jogo: o vetor humano (cartões, por equipe) | Atividade de fixação |
| AT03 — Os gols jogo a jogo, com a posição que não existe (Visual Studio) | Atividade prática guiada |
| AT04 — O ranking da rodada: o maior valor e a posição dele (papel e Visual Studio) | Atividade prática guiada |
| AT05 — As leituras do turno num vetor: lista, alertas, resumo e commit | Desafio profissional |
| AT06 — O artilheiro do time, com dois vetores | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_011.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_011.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_011.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. Os cartões `Cartoes_AT02.pdf` são impressos, uma folha por equipe. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB10 | Utilizar vetores e matrizes na elaboração do programa | p. 30 |
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | p. 29 |

**Conhecimentos:** 3.6 Vetores.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_011.md`
- `Atividades/Atividades_Aula_011.pdf`
- `Atividades/Cartoes_AT02.pdf`
- `Atividades/drawio/Exemplo_PercorrerVetor.drawio`
- `Atividades/img/at01_baus.png`
- `Atividades/img/at01_baus_vazios.png`
- `Atividades/img/cartoes_at02.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_011.md`
- `Codigo_Fonte/AT03_GolsJogoAJogo/AT03_GolsJogoAJogo.csproj`
- `Codigo_Fonte/AT03_GolsJogoAJogo/Program.cs`
- `Codigo_Fonte/AT04_RankingDaRodada/AT04_RankingDaRodada.csproj`
- `Codigo_Fonte/AT04_RankingDaRodada/Program.cs`
- `Codigo_Fonte/Exemplo_CamisasComVetor/Exemplo_CamisasComVetor.csproj`
- `Codigo_Fonte/Exemplo_CamisasComVetor/Program.cs`
- `Codigo_Fonte/Exemplo_CamisasSemVetor/Exemplo_CamisasSemVetor.csproj`
- `Codigo_Fonte/Exemplo_CamisasSemVetor/Program.cs`
- `Codigo_Fonte/Exemplo_PassosDaSemana/Exemplo_PassosDaSemana.csproj`
- `Codigo_Fonte/Exemplo_PassosDaSemana/Program.cs`
- `Codigo_Fonte/Exemplo_PosicaoQueNaoExiste/Exemplo_PosicaoQueNaoExiste.csproj`
- `Codigo_Fonte/Exemplo_PosicaoQueNaoExiste/Program.cs`
- `Codigo_Fonte/Exemplo_VoltasDaCorrida/Exemplo_VoltasDaCorrida.csproj`
- `Codigo_Fonte/Exemplo_VoltasDaCorrida/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_Camisas/Demonstracao_Camisas.csproj`
- `Material_do_Docente/Demonstracao_Camisas/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_GolsJogoAJogo_solucao/AT03_GolsJogoAJogo_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_GolsJogoAJogo_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_RankingDaRodada_solucao/AT04_RankingDaRodada_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_RankingDaRodada_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ArtilheiroDoTime_solucao/AT06_ArtilheiroDoTime_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ArtilheiroDoTime_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula11/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula11/SA3_MonitorDeTurno_aula11.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_011.md`
- `Material_do_Docente/Gabaritos/drawio/AT04_RankingDaRodada_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_ResumoDoTurno_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/img/at01_baus_depois.png`
- `Material_do_Docente/Gabaritos/img/at04_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at05_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/vs_gols_codigo.png`
- `Material_do_Docente/Gabaritos/img/vs_ranking_codigo.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Etapa1/PontoDePartida_Etapa1.csproj`
- `Material_do_Docente/PontoDePartida_Etapa1/Program.cs`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/exemplo_percorrer_vetor.png`
- `img/exemplo_percorrer_vetor_diagrama.png`
- `img/vetor_camisas.png`
- `img/vetor_gols.png`
- `img/vetor_vazio.png`
- `img/vs_camisas_com_vetor.png`
- `img/vs_camisas_sem_vetor.png`

</details>
