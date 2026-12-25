# Aula 1 — Classes e objetos: dos vetores soltos à ficha da máquina

[Programação Back-End](../README.md) · [Aula 2 →](../Aula_002/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A001 · aula 1 de 6 da [SA1](../Situacoes_de_Aprendizagem/BE-SA1.md) (Da planilha ao objeto: o cadastro da oficina)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** por que os dados da mesma pessoa ou da mesma máquina precisam andar juntos;
- **diferenciar** a classe, que é o modelo, do objeto, que é a ficha preenchida;
- **escrever** uma classe com atributos de texto e de número;
- **criar** objetos com `new`, preencher e mudar os dados de um deles;
- **percorrer** um vetor de objetos com o `for`;
- **achar** o defeito de uma planilha comparando os dados com a fonte certa;
- **decidir** de quem é cada dado, dizendo por quê;
- **refazer** o cadastro da oficina com a classe `Maquina` e três objetos.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_001.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | O caminho de hoje (2); o que é back-end e o mapa da UC (3); a história da oficina (4); pasta `BE\Aula01` (6) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--a-nova-unidade-e-a-história-da-oficina-15-min--slides-1-a-7) |
| E2 | 20 | AT01, o elenco em três vetores: papel (12) e conferência na tela (8) | [abrir (slides 8 a 11)](Material_do_Docente/Guia_do_Docente.md#e2--o-que-ficou-de-lógica-20-min--slides-8-a-11) |
| E3 | 25 | AT02, soltos ou em ficha? (18); classe, objeto e atributo (7) | [abrir (slides 12 a 18)](Material_do_Docente/Guia_do_Docente.md#e3--soltos-ou-em-ficha-25-min--slides-12-a-18) |
| E4 | 45 | Da ficha ao código (10); AT03, a ficha do jogador (35) | [abrir (slides 19 a 28)](Material_do_Docente/Guia_do_Docente.md#e4--da-ficha-ao-código-45-min--slides-19-a-28) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 30 | AT04, os personagens do jogo (25); demonstração "Trocar de lugar" (5) | [abrir (slides 30 a 35)](Material_do_Docente/Guia_do_Docente.md#e5--um-vetor-de-fichas-30-min--slides-30-a-35) |
| E6 | 75 | A tela do supervisor, a correspondência com o treino e "de quem é este dado?" (10); AT05, o cadastro da oficina (65) | [abrir (slides 36 a 46)](Material_do_Docente/Guia_do_Docente.md#e6--o-cadastro-da-oficina-75-min--slides-36-a-46) |
| E7 | 15 | Que dados guardar sobre uma pessoa? (4); resumo (4); semáforo (4); próxima aula (3) | [abrir (slides 47 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-47-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_001.md).

| Atividade | Tipo |
|---|---|
| AT01 — Diagnóstico: o elenco em três vetores (papel e Visual Studio) | Atividade de fixação |
| AT02 — Dinâmica: soltos ou em ficha?, em grupos de quatro (cartas impressas) | Atividade em dupla ou equipe |
| AT03 — A ficha do jogador: a classe, o new e o ponto (Visual Studio) | Atividade prática guiada |
| AT04 — Os personagens do jogo: um vetor de fichas (Visual Studio) | Atividade prática guiada |
| AT05 — O cadastro da oficina: o defeito da planilha, a classe Maquina e dois commits | Desafio profissional |
| AT06 — Duas variáveis, uma ficha só | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_001.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_001.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_001.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Material_Teorico.pdf`, `Atividades/Atividades_Aula_001.pdf`, `Atividades/Planilha_da_Oficina.xlsx`, a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides) e `Referencias.md`. As cartas da AT02 são entregues em papel, na hora da dinâmica. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CS02 | Demonstrar pensamento analítico | p. 49 |

**Conhecimentos:** 4 Programação orientada a objetos; 4.1 Definição; 4.3 Classes; 4.3.4 Atributos; 4.4 Objetos.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_001.md`
- `Atividades/Atividades_Aula_001.pdf`
- `Atividades/Cartas_Soltos_ou_em_Ficha_AT02.pdf`
- `Atividades/Planilha_da_Oficina.xlsx`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/placas_das_maquinas.png`
- `Atividades/img/planilha_maquinas.png`
- `Atividades/img/planilha_ordens.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_001.md`
- `Codigo_Fonte/AT01_ElencoDoTime/AT01_ElencoDoTime.csproj`
- `Codigo_Fonte/AT01_ElencoDoTime/Program.cs`
- `Codigo_Fonte/AT04_PersonagensDoJogo/AT04_PersonagensDoJogo.csproj`
- `Codigo_Fonte/AT04_PersonagensDoJogo/Program.cs`
- `Codigo_Fonte/AT06_DuasVariaveis/AT06_DuasVariaveis.csproj`
- `Codigo_Fonte/AT06_DuasVariaveis/Program.cs`
- `Codigo_Fonte/Exemplo_DuasFichas/Exemplo_DuasFichas.csproj`
- `Codigo_Fonte/Exemplo_DuasFichas/Program.cs`
- `Codigo_Fonte/Exemplo_FichaEmBranco/Exemplo_FichaEmBranco.csproj`
- `Codigo_Fonte/Exemplo_FichaEmBranco/Program.cs`
- `Codigo_Fonte/Exemplo_LugarVazio/Exemplo_LugarVazio.csproj`
- `Codigo_Fonte/Exemplo_LugarVazio/Program.cs`
- `Codigo_Fonte/Exemplo_SoOsGolsMudaram/Exemplo_SoOsGolsMudaram.csproj`
- `Codigo_Fonte/Exemplo_SoOsGolsMudaram/Program.cs`
- `Codigo_Fonte/Exemplo_TimeDeFichas/Exemplo_TimeDeFichas.csproj`
- `Codigo_Fonte/Exemplo_TimeDeFichas/Program.cs`
- `Codigo_Fonte/Exemplo_UmaFicha/Exemplo_UmaFicha.csproj`
- `Codigo_Fonte/Exemplo_UmaFicha/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/SA1_CadastroDaOficina/Program.cs`
- `Codigo_Fonte/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_TrocaDeLugar/Demonstracao_TrocaDeLugar.csproj`
- `Material_do_Docente/Demonstracao_TrocaDeLugar/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaDoJogador_solucao/AT03_FichaDoJogador_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_FichaDoJogador_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PersonagensDoJogo_solucao/AT04_PersonagensDoJogo_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_PersonagensDoJogo_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_DuasVariaveis_solucao/AT06_DuasVariaveis_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_DuasVariaveis_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_TrocaDeLugar_pronta/Demonstracao_TrocaDeLugar_pronta.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_TrocaDeLugar_pronta/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula01/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA1_CadastroDaOficina_aula01/SA1_CadastroDaOficina_aula01.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_001.md`
- `Material_do_Docente/Gabaritos/img/at06_duas_variaveis.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/codigo_preenche_a_ficha.png`
- `img/modelo_e_fichas.png`
- `img/partes_da_classe.png`
- `img/troca_de_lugar.png`
- `img/vetor_de_fichas.png`
- `img/vetores_soltos.png`
- `img/vs_codigo_da_ficha.png`
- `img/vs_ficha_da_ana.png`
- `img/vs_lugar_vazio.png`

</details>
