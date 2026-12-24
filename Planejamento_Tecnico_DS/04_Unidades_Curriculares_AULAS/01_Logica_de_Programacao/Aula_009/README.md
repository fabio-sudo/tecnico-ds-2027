# Aula 9 — Projeto Monitor de Turno: planejamento e laço while

[← Aula 8](../Aula_008/README.md) · [Trilha de Lógica](../README.md) · [Aula 10 →](../Aula_010/README.md)

**Aprovada** · v0.1 · 22/12/2026 · LOG-A009 · aula 1 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **prever quantas vezes** um laço `while` repete, inclusive quando ele não começa ou nunca para;
- **representar a repetição no fluxograma**, com a seta que volta para a pergunta;
- **escrever um laço `while`** em C# com as três peças: o valor de antes, a pergunta e a mudança dentro do laço;
- **encerrar e corrigir** um programa que nunca para;
- **planejar em grupo** a primeira etapa de um projeto, em tarefas pequenas com condição de pronto;
- **criar o menu do Monitor de Turno**, que volta a aparecer até o usuário escolher Sair, num repositório próprio.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_009.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | Momentos da aula (2); devolutiva da SA2 (8); pasta `LOG\Aula09` e arquivos (5) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--devolutiva-da-sa2-15-min--slides-1-a-5) |
| E2 | 40 | A ideia de repetir (5); a seta que volta (4); AT01, a senha da fase, no papel e no draw.io (15); a forma do `while` (3); demonstração das vidas no Visual Studio (10); AT01, parte C (3) | [abrir (slides 6 a 16)](Material_do_Docente/Guia_do_Docente.md#e2--a-repetição-papel-fluxograma-e-while-40-min--slides-6-a-16) |
| E3 | 20 | AT02, o jogo "quantas vezes?" (20) | [abrir (slides 17 a 26)](Material_do_Docente/Guia_do_Docente.md#e3--jogo-quantas-vezes-20-min--slides-17-a-26) |
| E4 | 30 | AT03, o narrador da partida, com o programa que nunca para (30) | [abrir (slides 27 a 32)](Material_do_Docente/Guia_do_Docente.md#e4--o-narrador-da-partida-30-min--slides-27-a-32) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 30 | A SA3 (6); o quadro (2); AT04, o planejamento em grupo (22) | [abrir (slides 33 a 38)](Material_do_Docente/Guia_do_Docente.md#e5--a-sa3-e-o-planejamento-em-grupo-30-min--slides-33-a-38) |
| E6 | 70 | O menu de hoje (3); AT05, o menu que volta até Sair (67) | [abrir (slides 39 a 45)](Material_do_Docente/Guia_do_Docente.md#e6--o-menu-que-volta-até-sair-70-min--slides-39-a-45) |
| E7 | 20 | Um programa no projetor (5); o quadro (4); `git log` (3); semáforo (4); próxima aula (4) | [abrir (slides 46 a 49)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-20-min--slides-46-a-49) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_009.md).

| Atividade | Tipo |
|---|---|
| AT01 — A senha da fase (papel, draw.io e conferência no Visual Studio) | Atividade individual |
| AT02 — Jogo: quantas vezes? (dedos, por equipe) | Atividade de fixação |
| AT03 — O narrador da partida, com o programa que nunca para (Visual Studio) | Atividade prática guiada |
| AT04 — O quadro do Monitor de Turno (papel e post-it) | Atividade em dupla ou equipe |
| AT05 — O menu que volta até Sair e o primeiro commit do projeto da SA3 | Desafio profissional |
| AT06 — Adivinhe a camisa do craque | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_009.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_009.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_009.md) | [Arquivos do draw.io](Atividades/drawio) |
| [Adequações e Educação para o Trabalho](../Folha_Complementar_Aulas_01_a_09.md#aula-9--o-projeto-e-o-while) ([PDF](../Folha_Complementar_Aulas_01_a_09.pdf)) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os guias atualizados da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. A folha `Devolutiva_SA2`, preenchida pelo docente, é entregue a cada aluno em particular.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB03 | Criar estruturas de repetição para executar um conjunto de instruções várias vezes | p. 29 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | p. 29 |

**Conhecimentos:** 1.2.3 Repetição; 3.5 Laços de repetição; 3.5.2 Condicional (while).

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_009.md`
- `Atividades/Atividades_Aula_009.pdf`
- `Atividades/drawio/AT01_SenhaDaFase.drawio`
- `Atividades/drawio/Exemplo_Vidas.drawio`
- `Atividades/drawio/Exemplo_VoltasNaPista.drawio`
- `Avaliacao/Criterios_e_Instrumentos_Aula_009.md`
- `Avaliacao/Devolutiva_SA2.md`
- `Avaliacao/Devolutiva_SA2.pdf`
- `Codigo_Fonte/AT01_SenhaDaFase/AT01_SenhaDaFase.csproj`
- `Codigo_Fonte/AT01_SenhaDaFase/Program.cs`
- `Codigo_Fonte/AT03_NarradorDaPartida/AT03_NarradorDaPartida.csproj`
- `Codigo_Fonte/AT03_NarradorDaPartida/Program.cs`
- `Codigo_Fonte/Exemplo_Vidas/Exemplo_Vidas.csproj`
- `Codigo_Fonte/Exemplo_Vidas/Program.cs`
- `Codigo_Fonte/Exemplo_VoltasNaPista/Exemplo_VoltasNaPista.csproj`
- `Codigo_Fonte/Exemplo_VoltasNaPista/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_Vidas/Demonstracao_Vidas.csproj`
- `Material_do_Docente/Demonstracao_Vidas/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_NarradorDaPartida_solucao/AT03_NarradorDaPartida_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_NarradorDaPartida_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_CamisaDoCraque_solucao/AT06_CamisaDoCraque_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_CamisaDoCraque_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula9/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula9/SA3_MonitorDeTurno_aula9.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_009.md`
- `Material_do_Docente/Gabaritos/drawio/AT01_SenhaDaFase_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT03_NarradorDaPartida_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_MenuMonitorDeTurno_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/img/at01_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at03_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at05_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/vs_menu_codigo.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/tutorial_01_exemplo_vidas.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/at01_caixas_para_ligar.png`
- `img/exemplo_vidas.png`
- `img/exemplo_vidas_diagrama.png`
- `img/exemplo_voltas_na_pista.png`
- `img/exemplo_voltas_na_pista_diagrama.png`
- `img/vs_exemplo_vidas_codigo.png`
- `img/vs_nunca_para_codigo.png`

</details>
