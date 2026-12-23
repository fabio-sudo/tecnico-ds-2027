# Aula 12 — Matrizes: máquinas × horas — Etapa 2

[← Aula 11](../Aula_011/README.md) · [Trilha de Lógica](../README.md) · [Aula 13 →](../Aula_013/README.md)

**Aguardando validação** · v0.1 · 23/12/2026 · LOG-A012 · aula 4 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **achar** um valor numa matriz pela linha e pela coluna, nesta ordem, com as duas contagens começando em 0;
- **criar** uma matriz em C#, com os valores prontos ou com o tamanho;
- **percorrer** a matriz com um laço dentro do outro e **mostrar** a tabela alinhada;
- **calcular** a média, a contagem e o total por linha e por coluna;
- **interpretar** a mensagem `IndexOutOfRangeException` quando a linha foi trocada com a coluna;
- **entregar a Etapa 2:** a tabela das três prensas no Monitor de Turno, com a média e os alertas de cada prensa e os alertas de cada hora.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_012.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | A frase com mais vermelhos (4); a pergunta que ficou (4); o quadro da SA3 (4); pasta `LOG\Aula12` e arquivos (3) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--a-pergunta-que-ficou-15-min--slides-1-a-7) |
| E2 | 30 | E se fossem 10 jogadoras? (3); linhas e colunas (5); AT01, o mapa do jogo (12); demonstração: de três vetores para uma matriz (10) | [abrir (slides 8 a 17)](Material_do_Docente/Guia_do_Docente.md#e2--linhas-e-colunas-30-min--slides-8-a-17) |
| E3 | 20 | AT02, batalha naval (20) | [abrir (slides 18 a 23)](Material_do_Docente/Guia_do_Docente.md#e3--jogo-batalha-naval-20-min--slides-18-a-23) |
| E4 | 40 | AT03, a tabela do campeonato: matriz, tabela, total por linha, erro de propósito e mais uma turma (40) | [abrir (slides 24 a 31)](Material_do_Docente/Guia_do_Docente.md#e4--a-tabela-do-campeonato-40-min--slides-24-a-31) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | AT04, o placar das fases: o total de cada coluna (25) | [abrir (slides 33 a 36)](Material_do_Docente/Guia_do_Docente.md#e5--o-placar-das-fases-25-min--slides-33-a-36) |
| E6 | 80 | A tela que a supervisão quer (3); o exemplo dos passos do grupo (7); AT05, a tabela das prensas (70) | [abrir (slides 37 a 46)](Material_do_Docente/Guia_do_Docente.md#e6--a-tabela-das-prensas-80-min--slides-37-a-46) |
| E7 | 15 | Mostrar a um colega (4); quadro (4); semáforo (4); próxima aula (3) | [abrir (slides 47 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-47-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_012.md).

| Atividade | Tipo |
|---|---|
| AT01 — O mapa do jogo: linha, coluna e valor (papel) | Atividade de fixação |
| AT02 — Jogo: batalha naval, dupla contra dupla (folha impressa) | Atividade de fixação |
| AT03 — A tabela do campeonato, com a linha trocada com a coluna (Visual Studio) | Atividade prática guiada |
| AT04 — O placar das fases: o total de cada coluna (papel e Visual Studio) | Atividade prática guiada |
| AT05 — A tabela das prensas: médias, alertas e a entrega da Etapa 2 | Desafio profissional |
| AT06 — A batalha naval no computador | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_012.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_012.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_012.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. A folha `Folha_BatalhaNaval_AT02.pdf` é impressa, uma por dupla. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB10 | Utilizar vetores e matrizes na elaboração do programa | p. 30 |
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | p. 30 |

**Conhecimentos:** 3.7 Matrizes.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_012.md`
- `Atividades/Atividades_Aula_012.pdf`
- `Atividades/Folha_BatalhaNaval_AT02.pdf`
- `Atividades/drawio/Exemplo_PercorrerMatriz.drawio`
- `Atividades/img/at01_mapa.png`
- `Atividades/img/at01_mapa_vazio.png`
- `Atividades/img/folha_batalha_naval.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_012.md`
- `Codigo_Fonte/AT03_TabelaDoCampeonato/AT03_TabelaDoCampeonato.csproj`
- `Codigo_Fonte/AT03_TabelaDoCampeonato/Program.cs`
- `Codigo_Fonte/AT04_PlacarDasFases/AT04_PlacarDasFases.csproj`
- `Codigo_Fonte/AT04_PlacarDasFases/Program.cs`
- `Codigo_Fonte/Exemplo_CestasComMatriz/Exemplo_CestasComMatriz.csproj`
- `Codigo_Fonte/Exemplo_CestasComMatriz/Program.cs`
- `Codigo_Fonte/Exemplo_CestasComTotais/Exemplo_CestasComTotais.csproj`
- `Codigo_Fonte/Exemplo_CestasComTotais/Program.cs`
- `Codigo_Fonte/Exemplo_CestasComVetores/Exemplo_CestasComVetores.csproj`
- `Codigo_Fonte/Exemplo_CestasComVetores/Program.cs`
- `Codigo_Fonte/Exemplo_LinhaTrocada/Exemplo_LinhaTrocada.csproj`
- `Codigo_Fonte/Exemplo_LinhaTrocada/Program.cs`
- `Codigo_Fonte/Exemplo_PassosDoGrupo/Exemplo_PassosDoGrupo.csproj`
- `Codigo_Fonte/Exemplo_PassosDoGrupo/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_Cestas/Demonstracao_Cestas.csproj`
- `Material_do_Docente/Demonstracao_Cestas/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TabelaDoCampeonato_solucao/AT03_TabelaDoCampeonato_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TabelaDoCampeonato_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PlacarDasFases_solucao/AT04_PlacarDasFases_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PlacarDasFases_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_BatalhaNaval_solucao/AT06_BatalhaNaval_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_BatalhaNaval_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_etapa2/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_etapa2/SA3_MonitorDeTurno_etapa2.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_012.md`
- `Material_do_Docente/Gabaritos/drawio/AT05_AlertasPorHora_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_MediaPorPrensa_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/img/at01_mapa_depois.png`
- `Material_do_Docente/Gabaritos/img/at02_mapa_de_treino.png`
- `Material_do_Docente/Gabaritos/img/at05_alertas_por_hora.png`
- `Material_do_Docente/Gabaritos/img/at05_media_por_prensa.png`
- `Material_do_Docente/Gabaritos/img/vs_campeonato_codigo.png`
- `Material_do_Docente/Gabaritos/img/vs_placar_codigo.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula11/PontoDePartida_Aula11.csproj`
- `Material_do_Docente/PontoDePartida_Aula11/Program.cs`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/exemplo_percorrer_matriz.png`
- `img/exemplo_percorrer_matriz_diagrama.png`
- `img/matriz_cestas.png`
- `img/matriz_coluna.png`
- `img/matriz_linha.png`
- `img/matriz_vazia.png`
- `img/vs_cestas_com_matriz.png`
- `img/vs_cestas_com_vetores.png`

</details>
