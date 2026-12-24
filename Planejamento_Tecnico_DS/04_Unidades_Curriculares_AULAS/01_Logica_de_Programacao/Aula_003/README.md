# Aula 3 — Do algoritmo ao programa: linguagens, .NET e Visual Studio

[← Aula 2](../Aula_002/README.md) · [Trilha de Lógica](../README.md) · [Aula 4 →](../Aula_004/README.md)

**Aprovada** · v0.1 · 18/12/2026 · LOG-A003 · aula 3 de 4 da [SA1](../Situacoes_de_Aprendizagem/LOG-SA1.md) (Fechamento do turno na linha de estampagem)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá **criar, compilar e executar no Visual Studio um programa de console em C#** que mostra mensagens na tela, na ordem pedida, **corrigindo os erros de compilação** com a Lista de Erros, e **explicar a diferença entre linguagem compilada e interpretada**, situando o C#, o .NET e o Visual Studio.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 8](Material_do_Docente/Guia_do_Docente.md#8-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_003.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | Acolhimento; devolutiva do desafio da Aula 2; correção do pseudocódigo; as atividades de hoje | [abrir (slides 1 a 4)](Material_do_Docente/Guia_do_Docente.md#e1--acolhimento-e-devolutiva-20-min--slides-1-a-4) |
| E2 | 30 | Linguagem de programação: princípios, características, compilada e interpretada, C#, .NET e IDE; AT01 | [abrir (slides 5 a 11)](Material_do_Docente/Guia_do_Docente.md#e2--linguagem-de-programação-30-min--slides-5-a-11) |
| E3 | 40 | O Visual Studio: criar, conhecer a tela, executar e alterar (demonstração); AT02; o mesmo pelo terminal | [abrir (slides 12 a 18)](Material_do_Docente/Guia_do_Docente.md#e3--o-visual-studio-40-min--slides-12-a-18) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 30 | O primeiro programa por dentro: `Console.WriteLine`, aspas, `;`, linha em branco, comentário; do pseudocódigo ao C#; exemplos resolvidos; AT03 | [abrir (slides 20 a 26)](Material_do_Docente/Guia_do_Docente.md#e4--o-primeiro-programa-por-dentro-30-min--slides-20-a-26) |
| E5 | 25 | Erros de compilação e Lista de Erros; AT04 | [abrir (slides 27 a 30)](Material_do_Docente/Guia_do_Docente.md#e5--erros-de-compilação-25-min--slides-27-a-30) |
| E6 | 55 | AT05 — desafio (AT07 apoio; AT06 complementar) | [abrir (slides 31 a 34)](Material_do_Docente/Guia_do_Docente.md#e6--desafio-profissional-55-min--slides-31-a-34) |
| E7 | 25 | Correção com a solução executada, autoavaliação e próxima aula | [abrir (slides 35 a 37)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-25-min--slides-35-a-37) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_003.md).

| Atividade | Tipo |
|---|---|
| AT01 — Compilada ou interpretada? | Atividade de fixação |
| AT02 — Meu primeiro projeto no Visual Studio | Atividade prática guiada |
| AT03 — O placar do jogo (Visual Studio) | Atividade individual |
| AT04 — Caça aos erros: o aviso da linha de estampagem | Atividade em dupla ou equipe |
| AT05 — A tela de boas-vindas do fechamento do turno (Visual Studio) | Desafio profissional |
| AT06 — O placar pelo terminal (dotnet new e dotnet run) | Atividade complementar (alunos avançados) |
| AT07 — Boas-vindas com lacunas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_003.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_003.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_003.md) | [Referências](Referencias.md) |
| [Adequações e Educação para o Trabalho](../Folha_Complementar_Aulas_01_a_09.md#aula-3--o-primeiro-programa) ([PDF](../Folha_Complementar_Aulas_01_a_09.pdf)) |  |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, a pasta `Codigo_Fonte` (projetos C#), `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Visual Studio (`../Ferramentas/Guia_Visual_Studio.pdf`). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem respostas), `Avaliacao/` (lista de verificação e registro da turma) e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) e o projeto da demonstração não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | p. 30 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | p. 29 |

**Conhecimentos:** 2 Linguagem de programação; 2.1 Princípios; 2.2 Caraterísticas; 2.3 Tipos; 2.3.1 Compilada; 2.3.2 Interpretada; 4 Ambiente de desenvolvimento; 4.1 Instalação e configuração; 4.3 Recursos e interfaces.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_003.md`
- `Atividades/Atividades_Aula_003.pdf`
- `Atividades/img/AT03_tela_esperada.png`
- `Atividades/img/AT04_codigo_com_erros.png`
- `Atividades/img/AT05_tela_esperada.png`
- `Atividades/img/AT07_tela_esperada.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_003.md`
- `Codigo_Fonte/AT04_CacaAosErros/AT04_CacaAosErros.csproj`
- `Codigo_Fonte/AT04_CacaAosErros/Program.cs`
- `Codigo_Fonte/AT07_BoasVindas_Lacunas/AT07_BoasVindas_Lacunas.csproj`
- `Codigo_Fonte/AT07_BoasVindas_Lacunas/Program.cs`
- `Codigo_Fonte/Exemplo_FichaTreino/Exemplo_FichaTreino.csproj`
- `Codigo_Fonte/Exemplo_FichaTreino/Program.cs`
- `Codigo_Fonte/Exemplo_TelaInicialJogo/Exemplo_TelaInicialJogo.csproj`
- `Codigo_Fonte/Exemplo_TelaInicialJogo/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_BoasVindas/Demonstracao_BoasVindas.csproj`
- `Material_do_Docente/Demonstracao_BoasVindas/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Placar/AT03_Placar.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Placar/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_CacaAosErros_corrigido/AT04_CacaAosErros_corrigido.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_CacaAosErros_corrigido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_BoasVindasTurno/AT05_BoasVindasTurno.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT05_BoasVindasTurno/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_BoasVindas_completo/AT07_BoasVindas_completo.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT07_BoasVindas_completo/Program.cs`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_003.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/tutorial_01_exemplo_jogo_codigo.png`
- `Material_do_Docente/img/tutorial_02_exemplo_jogo_execucao.png`
- `Material_do_Docente/img/tutorial_03_at03_solucao_codigo.png`
- `Material_do_Docente/img/tutorial_04_at03_solucao_execucao.png`
- `Material_do_Docente/img/tutorial_05_at04_inicio_codigo.png`
- `Material_do_Docente/img/tutorial_06_at04_inicio_lista_de_erros.png`
- `Material_do_Docente/img/tutorial_07_at04_solucao_codigo.png`
- `Material_do_Docente/img/tutorial_08_at04_solucao_lista_vazia.png`
- `Material_do_Docente/img/tutorial_09_at04_solucao_execucao.png`
- `Material_do_Docente/img/tutorial_10_at05_solucao_codigo.png`
- `Material_do_Docente/img/tutorial_11_at05_solucao_execucao.png`
- `Material_do_Docente/img/tutorial_12_at07_inicio_codigo.png`
- `Material_do_Docente/img/tutorial_13_at07_inicio_lista_de_erros.png`
- `Material_do_Docente/img/tutorial_14_at07_solucao_codigo.png`
- `Material_do_Docente/img/tutorial_15_at07_solucao_execucao.png`
- `Material_do_Docente/img/tutorial_16_at06_solucao_terminal.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/exemplo_jogo_codigo.png`
- `img/exemplo_jogo_execucao.png`

</details>
