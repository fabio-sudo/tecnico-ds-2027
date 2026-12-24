# Aula 15 — Versionamento em nuvem: publicando no GitHub

[← Aula 14](../Aula_014/README.md) · [Trilha de Lógica](../README.md) · [Aula 16 →](../Aula_016/README.md)

**Aguardando validação** · v0.1 · 24/12/2026 · LOG-A015 · aula 7 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** a diferença entre o repositório local e o remoto, e entre `git commit` e `git push`;
- **criar** um repositório privado no GitHub, **ligar** ao projeto e **enviar** o histórico;
- **escrever** um README que diz o que o programa faz, como executar, o que digitar, o que aparece e quem fez;
- **escrever** um método que pergunta de novo até receber um valor válido;
- **reconhecer** o que não pode ir para a nuvem e **dar crédito** ao código de outra pessoa;
- **entregar** a primeira parte da Etapa 4: o Monitor de Turno no GitHub, com README e o histórico das quatro etapas.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Duas semanas antes](Material_do_Docente/Guia_do_Docente.md#duas-semanas-antes) · [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_015.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | Devolutiva do semáforo e da Etapa 3 (5); "se este computador quebrar hoje?" (3); o quadro da SA3 (4); pasta `LOG\Aula15` (3) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--se-este-computador-quebrar-hoje-15-min--slides-1-a-7) |
| E2 | 25 | O save na nuvem; Git e GitHub; commit e push (8); demonstração: um commit sobe (5); AT01, o save do jogo (10); conferência (2) | [abrir (slides 8 a 14)](Material_do_Docente/Guia_do_Docente.md#e2--o-save-na-nuvem-25-min--slides-8-a-14) |
| E3 | 25 | O README e as cinco perguntas (5); AT02, a caça ao README (18); o Markdown (2) | [abrir (slides 15 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--a-caça-ao-readme-25-min--slides-15-a-22) |
| E4 | 40 | AT03, o placar de vôlei vai para o GitHub (40) | [abrir (slides 23 a 33)](Material_do_Docente/Guia_do_Docente.md#e4--o-placar-vai-para-o-github-40-min--slides-23-a-33) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 30 | AT04: a letra que para, o método que pergunta até valer, mais um envio (20); "pode ir para a nuvem?" (10) | [abrir (slides 35 a 41)](Material_do_Docente/Guia_do_Docente.md#e5--uma-melhoria-e-mais-um-envio-30-min--slides-35-a-41) |
| E6 | 75 | O que a supervisão quer (3); o README de exemplo (7); AT05, o Monitor de Turno publicado (65) | [abrir (slides 42 a 52)](Material_do_Docente/Guia_do_Docente.md#e6--o-monitor-de-turno-publicado-75-min--slides-42-a-52) |
| E7 | 15 | O código dos outros (4); quadro (4); semáforo (4); próxima aula, a apresentação (3) | [abrir (slides 53 a 56)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-53-a-56) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_015.md).

| Atividade | Tipo |
|---|---|
| AT01 — O save do jogo: o que está no computador e o que está na nuvem (papel) | Atividade de fixação |
| AT02 — Jogo: caça ao README, em duplas (cartas impressas) | Atividade de fixação |
| AT03 — O placar de vôlei vai para o GitHub (GitHub, Terminal e Visual Studio) | Atividade prática guiada |
| AT04 — Uma melhoria e mais um envio; o que pode ir para a nuvem | Atividade prática guiada |
| AT05 — O Monitor de Turno publicado, com README e o histórico das quatro etapas (primeira parte da Etapa 4) | Desafio profissional |
| AT06 — A tela do programa no README | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_015.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_015.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_015.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf` e `Atividades/Atividades_Aula_015.pdf`, a pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os guias do Git e do Visual Studio atualizados da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. As cartas `Cartas_Caca_ao_README_AT02.pdf` são impressas, um jogo por dupla, e não vão no `.zip`. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | p. 30 |
| LOG-CB11 | Aplicar técnicas de código limpo (clean code) | p. 30 |

**Conhecimentos:** 7 Versionamento em nuvem; 7.1 Serviços; 7.1.1 Github.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_015.md`
- `Atividades/Atividades_Aula_015.pdf`
- `Atividades/Cartas_Caca_ao_README_AT02.pdf`
- `Atividades/img/cartas_readme.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_015.md`
- `Codigo_Fonte/AT03_PlacarDeVolei/AT03_PlacarDeVolei.csproj`
- `Codigo_Fonte/AT03_PlacarDeVolei/Program.cs`
- `Codigo_Fonte/Exemplo_LerNivel/Exemplo_LerNivel.csproj`
- `Codigo_Fonte/Exemplo_LerNivel/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/Modelo_README/README.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PlacarDeVolei_solucao/AT04_PlacarDeVolei_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PlacarDeVolei_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula15/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula15/SA3_MonitorDeTurno_aula15.csproj`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula15/leituras_turno.csv`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_015.md`
- `Material_do_Docente/Gabaritos/README/monitor-de-turno/README.md`
- `Material_do_Docente/Gabaritos/README/monitor-de-turno/img/tela.png`
- `Material_do_Docente/Gabaritos/README/monitor-de-turno/pagina_no_github.png`
- `Material_do_Docente/Gabaritos/README/placar-de-volei/README.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula14/PontoDePartida_Aula14.csproj`
- `Material_do_Docente/PontoDePartida_Aula14/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula14/leituras_turno.csv`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/computador_e_nuvem.png`
- `img/markdown_vira_pagina.png`
- `img/onde_fica_o_readme.png`

</details>
