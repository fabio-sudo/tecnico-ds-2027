# Aula 5 — Git local: versionando o trabalho; apresentação da SA2

[← Aula 4](../Aula_004/README.md) · [Trilha de Lógica](../README.md) · [Aula 6 →](../Aula_006/README.md)

**Aprovada** · v0.1 · 22/12/2026 · LOG-A005 · aula 1 de 4 da [SA2](../Situacoes_de_Aprendizagem/LOG-SA2.md) (Alerta de condição da prensa P-07)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **criar um repositório Git local e registrar nele versões do seu trabalho**, usando os comandos `init`, `status`, `add`, `config`, `commit` e `log`, com mensagens que descrevem a mudança e sem as pastas geradas pela compilação;
- **aplicar uma regra de decisão** com duas condições ligadas por "ou" para classificar leituras de sensores nas faixas NORMAL, ATENÇÃO e CRÍTICO, justificando a ordem das perguntas.

Com isso, o aluno deixa o programa da SA1 versionado e entende o desafio da SA2.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_005.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | Devolutiva individual da SA1; recuperação; as atividades de hoje | [abrir (slides 1 a 4)](Material_do_Docente/Guia_do_Docente.md#e1--devolutiva-da-sa1-20-min--slides-1-a-4) |
| E2 | 25 | Por que versionar: ponto de salvamento, evolução, origem do Git, palavras, o ciclo da mudança; AT01 | [abrir (slides 5 a 11)](Material_do_Docente/Guia_do_Docente.md#e2--por-que-versionar-25-min--slides-5-a-11) |
| E3 | 50 | Os seis comandos; abrir o Terminal; demonstração do placar do futsal; boas mensagens; AT02 | [abrir (slides 12 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--git-no-terminal-50-min--slides-12-a-22) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 50 | A pasta da solução; AT03 (a SA1 no Git) com a lista R1 a R6; o Git no Visual Studio; AT04 | [abrir (slides 23 a 30)](Material_do_Docente/Guia_do_Docente.md#e4--a-sa1-no-git-50-min--slides-23-a-30) |
| E5 | 50 | Apresentação da SA2; decisões como perguntas em ordem; AT05 (25 min de trabalho) | [abrir (slides 31 a 39)](Material_do_Docente/Guia_do_Docente.md#e5--a-sa2-começa-50-min--slides-31-a-39) |
| E6 | 30 | Correção da AT05 (10); conferência do repositório e histórico no Visual Studio (10); semáforo (5); próxima aula (5) | [abrir (slides 40 a 43)](Material_do_Docente/Guia_do_Docente.md#e6--fechamento-30-min--slides-40-a-43) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_005.md).

| Atividade | Tipo |
|---|---|
| AT01 — Cópias, servidor ou Git? | Atividade de fixação |
| AT02 — O treino de Git com a ficha do jogador (Terminal) | Atividade prática guiada |
| AT03 — A SA1 sob controle de versão (Terminal e Visual Studio) | Atividade individual |
| AT04 — O repositório do colega (Terminal) | Atividade em dupla ou equipe |
| AT05 — Desafio da SA2: a tabela das faixas da P-07 (papel) | Desafio profissional |
| AT06 — O que mudou? (git diff) | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT03 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_005.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_005.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_005.md) | [Referências](Referencias.md) |
| [Adequações e Educação para o Trabalho](../Folha_Complementar_Aulas_01_a_09.md#aula-5--git-local) ([PDF](../Folha_Complementar_Aulas_01_a_09.pdf)) |  |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, a pasta `Codigo_Fonte` em `.zip` (os repositórios prontos levam a pasta escondida `.git`), `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Git (`../Ferramentas/Guia_Git.pdf`). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem respostas), `Avaliacao/` (lista R1 a R6, observação e registro) e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. A recuperação da SA1 (`../Aula_004/Avaliacao/Recuperacao_SA1_Embalagem.pdf`) é entregue só aos alunos que precisam dela.

> **Se você baixou o material pelo GitHub:** três pastas desta aula são repositórios Git prontos e vêm em ZIP. Extraia cada uma no lugar onde está o ZIP, antes de copiar os arquivos para os alunos.
>
> - [`AT04_RepositorioDoColega.zip`](Codigo_Fonte/AT04_RepositorioDoColega.zip) (dos alunos)
> - [`Exemplo_PlacarFutsal.zip`](Codigo_Fonte/Exemplo_PlacarFutsal.zip) (dos alunos)
> - [`TreinoGit_FichaJogador_concluido.zip`](Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido.zip) (gabarito, só do docente)

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | p. 30 |
| LOG-CB02 | Utilizar tomada de decisão para elaboração do algoritmo | p. 29 |
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | p. 30 |

**Conhecimentos:** 6 Git - Sistema de controle de versões distribuído; 6.1 Evolução; 6.2 Comandos iniciais; 6.2.1 Init; 6.2.2 Add; 6.2.3 Status; 6.2.4 Config; 6.2.5 Commit; 6.2.6 Log.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_005.md`
- `Atividades/Atividades_Aula_005.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_005.md`
- `Codigo_Fonte/AT04_RepositorioDoColega.zip`
- `Codigo_Fonte/AT04_RepositorioDoColega/.git/ (repositório Git; no GitHub, dentro do ZIP)`
- `Codigo_Fonte/AT04_RepositorioDoColega/.gitignore`
- `Codigo_Fonte/AT04_RepositorioDoColega/AT04_RepositorioDoColega.csproj`
- `Codigo_Fonte/AT04_RepositorioDoColega/Program.cs`
- `Codigo_Fonte/AT04_RepositorioDoColega/anotacoes.txt`
- `Codigo_Fonte/Exemplo_PlacarFutsal.zip`
- `Codigo_Fonte/Exemplo_PlacarFutsal/.git/ (repositório Git; no GitHub, dentro do ZIP)`
- `Codigo_Fonte/Exemplo_PlacarFutsal/.gitignore`
- `Codigo_Fonte/Exemplo_PlacarFutsal/Exemplo_PlacarFutsal.csproj`
- `Codigo_Fonte/Exemplo_PlacarFutsal/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/TreinoGit_FichaJogador/Program.cs`
- `Codigo_Fonte/TreinoGit_FichaJogador/TreinoGit_FichaJogador.csproj`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_PlacarFutsal/Demonstracao_PlacarFutsal.csproj`
- `Material_do_Docente/Demonstracao_PlacarFutsal/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido.zip`
- `Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido/.git/ (repositório Git; no GitHub, dentro do ZIP)`
- `Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido/.gitignore`
- `Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/TreinoGit_FichaJogador_concluido/TreinoGit_FichaJogador.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_005.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/tutorial_at04_repositorio_colega.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/ciclo_git.png`
- `img/evolucao_versionamento.png`

</details>
