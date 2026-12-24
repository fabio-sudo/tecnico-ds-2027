# Aula 17 — Estudo de caso: a semana perdida

[← Aula 16](../Aula_016/README.md) · [Trilha de Lógica](../README.md) · [Aula 18 →](../Aula_018/README.md)

**Aguardando validação** · v0.1 · 24/12/2026 · LOG-A017 · aula 1 de 4 da [SA4](../Situacoes_de_Aprendizagem/LOG-SA4.md) (A semana perdida da equipe de manutenção)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** por que copiar um arquivo por cima do outro apaga o trabalho da equipe, e o que muda com um repositório na nuvem;
- **reconstruir** o que aconteceu num caso, com provas;
- **comparar** duas versões de um programa com o Git e **devolver** as correções perdidas;
- **separar** causa técnica de causa de comportamento, sem acusar ninguém;
- **avaliar** a solução que a empresa adotou, com argumentos;
- **comparar** GitHub, Bitbucket e Azure Repos em pelo menos três critérios, com a fonte, e **recomendar** um para um cenário.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_017.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | A devolutiva da SA3 (12); o caso começa: o painel não avisou (4); os trios e a pasta `LOG\Aula17` (4) | [abrir (slides 1 a 6)](Material_do_Docente/Guia_do_Docente.md#e1--o-painel-não-avisou-20-min--slides-1-a-6) |
| E2 | 30 | AT01, o arquivo do time, partes A e B (16); demonstração: a nuvem avisa (8); os quatro jeitos de guardar, Parte C (6) | [abrir (slides 7 a 15)](Material_do_Docente/Guia_do_Docente.md#e2--quem-salva-por-último-ganha-30-min--slides-7-a-15) |
| E3 | 30 | AT02: as pistas em ordem (13), a conferência (4), o texto do caso (8), três perguntas (5) | [abrir (slides 16 a 21)](Material_do_Docente/Guia_do_Docente.md#e3--as-pistas-30-min--slides-16-a-21) |
| E4 | 30 | AT03: o programa que executa e está errado (2), as duas versões (7), o `git diff` (6), as correções uma a uma (12), a conversa (3) | [abrir (slides 22 a 28)](Material_do_Docente/Guia_do_Docente.md#e4--o-que-a-linha-deixou-de-ver-30-min--slides-22-a-28) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 35 | AT04: as causas (12), de acusação para fato (8), a solução da empresa (11), as opiniões da turma (4) | [abrir (slides 30 a 37)](Material_do_Docente/Guia_do_Docente.md#e5--por-que-aconteceu-35-min--slides-30-a-37) |
| E6 | 50 | Três serviços e a comparação de exemplo (7); AT05: a ficha (16), ensinar o trio (12), a recomendação para o cenário (15) | [abrir (slides 38 a 47)](Material_do_Docente/Guia_do_Docente.md#e6--que-serviço-usar-50-min--slides-38-a-47) |
| E7 | 20 | AT05, Parte D: a visita aos quadros (16); preparação e fechamento (4) | [abrir (slides 48 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--a-visita-aos-quadros-20-min--slides-48-a-50) |
| E8 | 10 | O que fica de hoje (3); semáforo e usuário do GitHub (4); próxima aula (3) | [abrir (slides 51 a 53)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-10-min--slides-51-a-53) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_017.md).

| Atividade | Tipo |
|---|---|
| AT01 — O arquivo do time: quem salva por último ganha | Atividade em dupla ou equipe |
| AT02 — As pistas e o caso (cartas e leitura) | Atividade em dupla ou equipe |
| AT03 — O que a linha deixou de ver (Visual Studio e git diff --no-index) | Atividade prática guiada |
| AT04 — Por que aconteceu, e a solução da empresa (Quadro de análise) | Atividade em dupla ou equipe |
| AT05 — Que serviço esta empresa deve usar? (GitHub, Bitbucket ou Azure Repos) | Desafio profissional |
| AT06 — O painel que diz o que está fazendo | Atividade complementar (alunos avançados) |
| AT07 — A pesquisa passo a passo | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_017.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_017.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_017.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs `Material_Teorico.pdf`, `Atividades/Atividades_Aula_017.pdf` e `Atividades/Links_da_Pesquisa.pdf`, a pasta `Codigo_Fonte` em `.zip`, `Apresentacao.pdf` (só os slides, depois da aula), `Referencias.md` e o Guia do Git atualizado da pasta `Ferramentas`. As cartas (`Cartas_A_Semana_Perdida.pdf`), o caso (`Caso_A_Semana_Perdida.pdf`) e o Quadro (`Quadro_de_Analise_do_Caso.pdf`) são impressos, um por trio, e entregues na hora de cada atividade: antes disso, contam a resposta da investigação. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno, e a `Ficha_de_Reserva_dos_Servicos.pdf` só é usada se faltar internet.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB14 | Criar repositórios Git locais e remotos para controle de versionamento | p. 30 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | p. 29 |
| LOG-CS03 | Demonstrar inteligência emocional | p. 30 |

**Conhecimentos:** 6.1 Evolução; 7 Versionamento em nuvem; 7.1 Serviços; 7.1.1 Github; 7.1.2 BitBucket; 7.1.3 Azure Repository.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_017.md`
- `Atividades/Atividades_Aula_017.pdf`
- `Atividades/Cartas_A_Semana_Perdida.pdf`
- `Atividades/Caso_A_Semana_Perdida.md`
- `Atividades/Caso_A_Semana_Perdida.pdf`
- `Atividades/Links_da_Pesquisa.md`
- `Atividades/Links_da_Pesquisa.pdf`
- `Atividades/Quadro_de_Analise_do_Caso.pdf`
- `Atividades/img/cartas_cenarios.png`
- `Atividades/img/cartas_pistas.png`
- `Atividades/img/quadro_de_analise.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_017.md`
- `Codigo_Fonte/AT01_ArquivoDoTime/oficial/jogo_de_sabado.txt`
- `Codigo_Fonte/AT01_ArquivoDoTime/pessoa_1/tarefa.txt`
- `Codigo_Fonte/AT01_ArquivoDoTime/pessoa_2/tarefa.txt`
- `Codigo_Fonte/AT01_ArquivoDoTime/pessoa_3/tarefa.txt`
- `Codigo_Fonte/AT03_Painel_DeQuinta/AT03_Painel_DeQuinta.csproj`
- `Codigo_Fonte/AT03_Painel_DeQuinta/Program.cs`
- `Codigo_Fonte/AT03_Painel_DeQuinta/maiores_do_dia.csv`
- `Codigo_Fonte/AT03_Painel_NaLinha/AT03_Painel_NaLinha.csproj`
- `Codigo_Fonte/AT03_Painel_NaLinha/Program.cs`
- `Codigo_Fonte/AT03_Painel_NaLinha/maiores_do_dia.csv`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_A_Nuvem_Avisa/Preparar_Demonstracao.ps1`
- `Material_do_Docente/Ficha_de_Reserva_dos_Servicos.md`
- `Material_do_Docente/Ficha_de_Reserva_dos_Servicos.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Painel_Corrigido/AT03_Painel_Corrigido.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Painel_Corrigido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_Painel_Corrigido/maiores_do_dia.csv`
- `Material_do_Docente/Gabaritos/Codigo/AT06_Painel_QueAvisa/AT06_Painel_QueAvisa.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_Painel_QueAvisa/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_Painel_QueAvisa/maiores_do_dia.csv`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_017.md`
- `Material_do_Docente/Gabaritos/img/alertas_por_versao.png`
- `Material_do_Docente/Gabaritos/img/o_ultimo_apaga.png`
- `Material_do_Docente/Gabaritos/img/vs_comparar.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/a_nuvem_avisa.png`
- `img/mesmo_git_tres_servicos.png`
- `img/onde_procurar.png`
- `img/solucao_adotada.png`
- `img/substituir_arquivo.png`

</details>
