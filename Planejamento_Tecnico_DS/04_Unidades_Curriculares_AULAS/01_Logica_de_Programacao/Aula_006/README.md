# Aula 6 — Decisões: if/else, operadores lógicos e tabela-verdade

[← Aula 5](../Aula_005/README.md) · [Trilha de Lógica](../README.md) · [Aula 7 →](../Aula_007/README.md)

**Aprovada** · v0.1 · 22/12/2026 · LOG-A006 · aula 2 de 4 da [SA2](../Situacoes_de_Aprendizagem/LOG-SA2.md) (Alerta de condição da prensa P-07)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **avaliar condições** com operadores relacionais e com os operadores lógicos E, OU e NÃO, justificando o resultado pela tabela-verdade;
- **implementar decisões simples e compostas** em C# (`if` e `if/else`), testando os valores-limite;
- **representar a decisão no fluxograma** com o losango e as saídas Sim e Não, na mesma ordem do código;
- **classificar a leitura da prensa P-07 em CRÍTICO ou NÃO CRÍTICO**, com o fluxograma e o programa versionados no repositório da SA1.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_006.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | Devolutiva da tabela das faixas e do semáforo da Aula 5; conferência do repositório da SA1 | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--devolutiva-da-aula-5-20-min--slides-1-a-5) |
| E2 | 35 | Condição e `bool`; operadores relacionais; E, OU, NÃO; tabela-verdade (17); AT01, o jogo V/F (18) | [abrir (slides 6 a 24)](Material_do_Docente/Guia_do_Docente.md#e2--perguntas-de-verdadeiro-ou-falso-35-min--slides-6-a-24) |
| E3 | 50 | `if` e `if/else`; a barra de energia; demonstração "Passa de fase?" ao vivo; os cartões do futsal (25); AT02 (25) | [abrir (slides 25 a 34)](Material_do_Docente/Guia_do_Docente.md#e3--if-e-ifelse-50-min--slides-25-a-34) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 45 | O losango; do código ao fluxograma; o draw.io (7); AT03 (20); AT04 (18) | [abrir (slides 35 a 41)](Material_do_Docente/Guia_do_Docente.md#e4--a-decisão-no-fluxograma-45-min--slides-35-a-41) |
| E5 | 50 | A SA2 hoje: CRÍTICO ou não; `Convert.ToDouble`; dois projetos na solução (5); AT05 (45) | [abrir (slides 42 a 49)](Material_do_Docente/Guia_do_Docente.md#e5--a-sa2-hoje-50-min--slides-42-a-49) |
| E6 | 25 | Correção da Parte A (8); conferência do repositório (6); o que o programa ainda não faz (4); semáforo (4); próxima aula (3) | [abrir (slides 50 a 54)](Material_do_Docente/Guia_do_Docente.md#e6--fechamento-25-min--slides-50-a-54) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_006.md).

| Atividade | Tipo |
|---|---|
| AT01 — Jogo: verdadeiro ou falso? (cartões V, F, E e OU, por equipe) | Atividade de fixação |
| AT02 — O bônus do artilheiro (if, || e else no Visual Studio) | Atividade prática guiada |
| AT03 — O fluxograma do bônus do artilheiro (draw.io) | Atividade individual |
| AT04 — Fim da partida de basquete 3x3: caça aos erros | Atividade em dupla ou equipe |
| AT05 — Desafio da SA2: CRÍTICO ou não (etapas 2 a 4, com 2 commits) | Desafio profissional |
| AT06 — Quando a prensa está NORMAL? | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_006.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_006.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_006.md) | [Arquivos do draw.io](Atividades/drawio) |
| [Adequações e Educação para o Trabalho](../Folha_Complementar_Aulas_01_a_09.md#aula-6--decisões-com-if-e-else) ([PDF](../Folha_Complementar_Aulas_01_a_09.pdf)) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/` (imprima uma folha de cartões por equipe: a última página do caderno), as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os guias das ferramentas (`../Ferramentas/Guia_drawio.pdf`, seção 12; `../Ferramentas/Guia_Visual_Studio.pdf`, seção 13; `../Ferramentas/Guia_Git.pdf`, seção 17). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas das rodadas e da correção), `Avaliacao/` (lista S1 a S6, observação e registro) e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB02 | Utilizar tomada de decisão para elaboração do algoritmo | p. 29 |
| LOG-CB07 | Aplicar operadores lógicos para avaliar e combinar condições booleanas | p. 29 |
| LOG-CB08 | Utilizar estruturas condicionais para executar instruções com base em uma condição | p. 29 |
| LOG-CB04 | Representar algoritmos por meio de fluxogramas, seguindo as convenções de símbolos e conexões | p. 29 |

**Conhecimentos:** 1.2.2 Seleção; 1.3 Fluxogramas; 3.3.3 Lógicos; 3.4 Condicionais; 3.4.1 Simples; 3.4.2 Composta.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_006.md`
- `Atividades/Atividades_Aula_006.pdf`
- `Atividades/drawio/AT03_BonusArtilheiro_inicio.drawio`
- `Atividades/drawio/AT05_P07_inicio.drawio`
- `Atividades/drawio/Exemplo_BarraDeEnergia.drawio`
- `Atividades/drawio/Exemplo_CartoesFutsal.drawio`
- `Atividades/drawio/Exemplo_PassaDeFase.drawio`
- `Atividades/drawio/Legenda_Simbolos_com_Decisao.drawio`
- `Atividades/img/cartoes_at01.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_006.md`
- `Codigo_Fonte/AT02_BonusArtilheiro/AT02_BonusArtilheiro.csproj`
- `Codigo_Fonte/AT02_BonusArtilheiro/Program.cs`
- `Codigo_Fonte/AT04_FimDePartida/AT04_FimDePartida.csproj`
- `Codigo_Fonte/AT04_FimDePartida/Program.cs`
- `Codigo_Fonte/Exemplo_BarraDeEnergia/Exemplo_BarraDeEnergia.csproj`
- `Codigo_Fonte/Exemplo_BarraDeEnergia/Program.cs`
- `Codigo_Fonte/Exemplo_CartoesFutsal/Exemplo_CartoesFutsal.csproj`
- `Codigo_Fonte/Exemplo_CartoesFutsal/Program.cs`
- `Codigo_Fonte/Exemplo_PassaDeFase/Exemplo_PassaDeFase.csproj`
- `Codigo_Fonte/Exemplo_PassaDeFase/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/SA2_ponto_de_partida.txt`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_PassaDeFase/Demonstracao_PassaDeFase.csproj`
- `Material_do_Docente/Demonstracao_PassaDeFase/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT02_BonusArtilheiro_solucao/AT02_BonusArtilheiro_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT02_BonusArtilheiro_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_FimDePartida_corrigido/AT04_FimDePartida_corrigido.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_FimDePartida_corrigido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PrensaNormal_solucao/AT06_PrensaNormal_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PrensaNormal_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA2_AlertaP07/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA2_AlertaP07/SA2_AlertaP07.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_006.md`
- `Material_do_Docente/Gabaritos/drawio/AT03_BonusArtilheiro_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_P07_Critico_solucao.drawio`
- `Material_do_Docente/Gabaritos/img/at03_solucao.png`
- `Material_do_Docente/Gabaritos/img/at05_solucao.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/tutorial_01_exemplo_passa_de_fase.png`
- `Material_do_Docente/img/tutorial_02_at03_inicio.png`
- `Material_do_Docente/img/tutorial_03_at03_solucao.png`
- `Material_do_Docente/img/tutorial_04_at05_inicio.png`
- `Material_do_Docente/img/tutorial_05_at05_solucao.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/exemplo_barra_de_energia.png`
- `img/exemplo_barra_de_energia_diagrama.png`
- `img/exemplo_cartoes_futsal.png`
- `img/exemplo_cartoes_futsal_diagrama.png`
- `img/exemplo_passa_de_fase.png`
- `img/exemplo_passa_de_fase_diagrama.png`
- `img/legenda_com_decisao.png`
- `img/vs_sa2_codigo.png`

</details>
