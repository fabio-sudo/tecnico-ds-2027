# Aula 10 — Laço for, contadores e acumuladores — Etapa 1

[← Aula 9](../Aula_009/README.md) · [Trilha de Lógica](../README.md) · [Aula 11 →](../Aula_011/README.md)

**Aguardando validação** · v0.1 · 23/12/2026 · LOG-A010 · aula 2 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **escolher** entre `for` e `while`, perguntando se sabe antes quantas vezes vai repetir;
- **escrever um laço `for`** em C#, para a frente e para trás, com as três peças na mesma linha;
- **contar e somar** durante a repetição, com um contador e um acumulador;
- **calcular a média** depois do laço e **achar a máxima e a mínima** de uma sequência;
- **validar a entrada**: recusar um valor impossível e perguntar de novo, sem que ele entre na conta;
- **entregar a Etapa 1 do Monitor de Turno**: registrar as leituras, mostrar o resumo do turno e gravar o commit da etapa.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_010.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | A frase com mais vermelhos da Aula 9 (5); o quadro da SA3 (6); pasta `LOG\Aula10` e arquivos (4) | [abrir (slides 1 a 6)](Material_do_Docente/Guia_do_Docente.md#e1--retomada-e-quadro-da-sa3-15-min--slides-1-a-6) |
| E2 | 40 | Sei antes quantas vezes? (4); o fluxograma que soma 1 (3); AT01, a contagem da largada, no papel e no draw.io (13); a forma do `for` (3); demonstração do aquecimento no Visual Studio (10); AT01, parte C (7) | [abrir (slides 7 a 17)](Material_do_Docente/Guia_do_Docente.md#e2--do-while-ao-for-40-min--slides-7-a-17) |
| E3 | 20 | AT02, o jogo "o placar vivo": contador e acumulador (20) | [abrir (slides 18 a 26)](Material_do_Docente/Guia_do_Docente.md#e3--jogo-o-placar-vivo-20-min--slides-18-a-26) |
| E4 | 30 | AT03, o campeonato: contar, somar e calcular a média (30) | [abrir (slides 27 a 32)](Material_do_Docente/Guia_do_Docente.md#e4--o-campeonato-30-min--slides-27-a-32) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | AT04, o recorde do videogame: o maior valor (25) | [abrir (slides 34 a 38)](Material_do_Docente/Guia_do_Docente.md#e5--o-recorde-do-videogame-25-min--slides-34-a-38) |
| E6 | 80 | O que o Monitor faz hoje (3); a leitura que insiste: as notas do skate (7); AT05, a Etapa 1 (70) | [abrir (slides 39 a 47)](Material_do_Docente/Guia_do_Docente.md#e6--a-etapa-1-do-monitor-de-turno-80-min--slides-39-a-47) |
| E7 | 15 | Folha do portfólio (5); quadro (3); semáforo (4); próxima aula (3) | [abrir (slides 48 a 51)](Material_do_Docente/Guia_do_Docente.md#e7--portfólio-e-fechamento-15-min--slides-48-a-51) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_010.md).

| Atividade | Tipo |
|---|---|
| AT01 — A contagem da largada, do while para o for (papel, draw.io e Visual Studio) | Atividade individual |
| AT02 — Jogo: o placar vivo, com contador e acumulador (cartões, por equipe) | Atividade de fixação |
| AT03 — O campeonato: contar, somar e calcular a média (Visual Studio) | Atividade prática guiada |
| AT04 — O recorde do videogame: o maior valor (papel e Visual Studio) | Atividade prática guiada |
| AT05 — A Etapa 1 do Monitor de Turno: leituras com recusa, resumo e commit | Desafio profissional |
| AT06 — A disputa de pênaltis | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_010.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_010.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_010.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Git atualizado da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. A folha `Portfolio_SA3` é impressa, uma por aluno, e fica com o docente entre as etapas.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | p. 29 |
| LOG-CB06 | Utilizar operadores aritméticos para realizar cálculos em expressões numéricas | p. 29 |

**Conhecimentos:** 3.5 Laços de repetição; 3.5.1 Contador (for).

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_010.md`
- `Atividades/Atividades_Aula_010.pdf`
- `Atividades/drawio/AT01_ContagemDaLargada.drawio`
- `Atividades/drawio/Exemplo_Aquecimento.drawio`
- `Atividades/drawio/Exemplo_GolsDoCraque.drawio`
- `Avaliacao/Criterios_e_Instrumentos_Aula_010.md`
- `Avaliacao/Portfolio_SA3.md`
- `Avaliacao/Portfolio_SA3.pdf`
- `Codigo_Fonte/AT01_ContagemDaLargada/AT01_ContagemDaLargada.csproj`
- `Codigo_Fonte/AT01_ContagemDaLargada/Program.cs`
- `Codigo_Fonte/AT03_Campeonato/AT03_Campeonato.csproj`
- `Codigo_Fonte/AT03_Campeonato/Program.cs`
- `Codigo_Fonte/AT04_RecordeDoVideogame/AT04_RecordeDoVideogame.csproj`
- `Codigo_Fonte/AT04_RecordeDoVideogame/Program.cs`
- `Codigo_Fonte/Exemplo_AquecimentoComFor/Exemplo_AquecimentoComFor.csproj`
- `Codigo_Fonte/Exemplo_AquecimentoComFor/Program.cs`
- `Codigo_Fonte/Exemplo_AquecimentoComWhile/Exemplo_AquecimentoComWhile.csproj`
- `Codigo_Fonte/Exemplo_AquecimentoComWhile/Program.cs`
- `Codigo_Fonte/Exemplo_GolsDoCraque/Exemplo_GolsDoCraque.csproj`
- `Codigo_Fonte/Exemplo_GolsDoCraque/Program.cs`
- `Codigo_Fonte/Exemplo_NotasDoSkate/Exemplo_NotasDoSkate.csproj`
- `Codigo_Fonte/Exemplo_NotasDoSkate/Program.cs`
- `Codigo_Fonte/Exemplo_SaltoEmDistancia/Exemplo_SaltoEmDistancia.csproj`
- `Codigo_Fonte/Exemplo_SaltoEmDistancia/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_Aquecimento/Demonstracao_Aquecimento.csproj`
- `Material_do_Docente/Demonstracao_Aquecimento/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT01_ContagemDaLargada_solucao/AT01_ContagemDaLargada_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT01_ContagemDaLargada_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Campeonato_solucao/AT03_Campeonato_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Campeonato_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_RecordeDoVideogame_solucao/AT04_RecordeDoVideogame_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_RecordeDoVideogame_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_DisputaDePenaltis_solucao/AT06_DisputaDePenaltis_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_DisputaDePenaltis_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula10/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula10/SA3_MonitorDeTurno_aula10.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_010.md`
- `Material_do_Docente/Gabaritos/drawio/AT01_ContagemDaLargada_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT03_Campeonato_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_RegistrarLeituras_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/img/at01_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at03_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at05_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/vs_campeonato_codigo.png`
- `Material_do_Docente/Gabaritos/img/vs_recorde_codigo.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Menu/PontoDePartida_Menu.csproj`
- `Material_do_Docente/PontoDePartida_Menu/Program.cs`
- `Material_do_Docente/img/tutorial_01_exemplo_aquecimento.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/at01_caixas_para_ligar.png`
- `img/exemplo_aquecimento.png`
- `img/exemplo_aquecimento_diagrama.png`
- `img/exemplo_gols_do_craque.png`
- `img/exemplo_gols_do_craque_diagrama.png`
- `img/vs_aquecimento_com_for.png`
- `img/vs_aquecimento_com_while.png`

</details>
