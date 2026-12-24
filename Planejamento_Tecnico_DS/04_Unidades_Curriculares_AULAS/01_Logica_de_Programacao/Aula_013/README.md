# Aula 13 — Lendo o arquivo do coletor (CSV) e gerenciando dependências

[← Aula 12](../Aula_012/README.md) · [Trilha de Lógica](../README.md) · [Aula 14 →](../Aula_014/README.md)

**Aguardando validação** · v0.1 · 24/12/2026 · LOG-A013 · aula 5 de 8 da [SA3](../Situacoes_de_Aprendizagem/LOG-SA3.md) (Monitor de turno: histórico de leituras das prensas)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **reconhecer**, num arquivo CSV, o cabeçalho, as linhas, os campos e o separador;
- **ler** um arquivo de texto para um vetor e **cortar** cada linha em campos;
- **converter** os campos em número, com a regra certa para o ponto;
- **interpretar** as mensagens `FileNotFoundException` e `FormatException`;
- **avisar** quando o arquivo falta, sem que o programa pare;
- **explicar** o que é uma dependência e onde o projeto a registra;
- **mostrar** a tabela das prensas, no Monitor de Turno, a partir do arquivo do coletor.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_013.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | Devolutiva da Etapa 2 e do semáforo (5); "e se o turno mudar?" (3); o quadro da SA3 (4); pasta `LOG\Aula13` e arquivos (3) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--e-se-o-turno-mudar-15-min--slides-1-a-7) |
| E2 | 30 | O arquivo por dentro: linhas e campos (8); AT01, a mochila do jogo (12); demonstração: o elenco sai do código (10) | [abrir (slides 8 a 19)](Material_do_Docente/Guia_do_Docente.md#e2--o-arquivo-por-dentro-30-min--slides-8-a-19) |
| E3 | 20 | AT02, bingo do CSV (20) | [abrir (slides 20 a 25)](Material_do_Docente/Guia_do_Docente.md#e3--jogo-bingo-do-csv-20-min--slides-20-a-25) |
| E4 | 40 | AT03, o placar que vem do arquivo: arquivo no projeto, corte, matriz e erro de propósito (40) | [abrir (slides 26 a 34)](Material_do_Docente/Guia_do_Docente.md#e4--o-placar-que-vem-do-arquivo-40-min--slides-26-a-34) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 35 | AT04, Partes A a D: o ponto e o arquivo que falta (25); Parte E: demonstração do pacote (10) | [abrir (slides 36 a 44)](Material_do_Docente/Guia_do_Docente.md#e5--o-ponto-o-arquivo-que-falta-e-o-pacote-35-min--slides-36-a-44) |
| E6 | 70 | A tela que a supervisão quer (3); o exemplo dos passos do arquivo (7); AT05, o Monitor lê o arquivo (60) | [abrir (slides 45 a 54)](Material_do_Docente/Guia_do_Docente.md#e6--o-monitor-lê-o-arquivo-70-min--slides-45-a-54) |
| E7 | 15 | "Apaga essa linha?" (4); quadro (4); semáforo (4); próxima aula (3) | [abrir (slides 55 a 58)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-55-a-58) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_013.md).

| Atividade | Tipo |
|---|---|
| AT01 — A mochila do jogo: linhas, campos e conversão (papel) | Atividade de fixação |
| AT02 — Jogo: bingo do CSV, em dupla (cartelas impressas) | Atividade de fixação |
| AT03 — O placar que vem do arquivo: ler, cortar, converter e guardar na matriz (Visual Studio) | Atividade prática guiada |
| AT04 — O ponto, o arquivo que falta e o pacote (Visual Studio) | Atividade prática guiada |
| AT05 — O Monitor de Turno lê o arquivo do coletor, com quatro testes e commit | Desafio profissional |
| AT06 — O placar em JSON, com um pacote do NuGet | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_013.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_013.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_013.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e o Guia do Visual Studio atualizado da pasta `Ferramentas`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno. As cartelas `Cartelas_Bingo_AT02.pdf` são impressas, uma por dupla. A folha `Portfolio_SA3`, da Aula 10, continua com o docente entre as etapas.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB12 | Manipular os diferentes tipos de dados na elaboração de programas | p. 30 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | p. 29 |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | p. 30 |

**Conhecimentos:** 4.2 Gerenciamento de dependências; 5 Manipulação de arquivos; 5.2 Leitura.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_013.md`
- `Atividades/Atividades_Aula_013.pdf`
- `Atividades/Cartelas_Bingo_AT02.pdf`
- `Atividades/drawio/Exemplo_LerPassos.drawio`
- `Atividades/img/cartela_bingo.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_013.md`
- `Codigo_Fonte/AT03_PlacarDoArquivo/AT03_PlacarDoArquivo.csproj`
- `Codigo_Fonte/AT03_PlacarDoArquivo/Program.cs`
- `Codigo_Fonte/AT04_TemposDaCorrida/AT04_TemposDaCorrida.csproj`
- `Codigo_Fonte/AT04_TemposDaCorrida/Program.cs`
- `Codigo_Fonte/AT04_TemposDaCorrida/tempos.csv`
- `Codigo_Fonte/Arquivos_CSV/pontos_fases.csv`
- `Codigo_Fonte/Arquivos_CSV/turno_A/leituras_turno.csv`
- `Codigo_Fonte/Arquivos_CSV/turno_B/leituras_turno.csv`
- `Codigo_Fonte/Exemplo_ArquivoQueFalta/Exemplo_ArquivoQueFalta.csproj`
- `Codigo_Fonte/Exemplo_ArquivoQueFalta/Program.cs`
- `Codigo_Fonte/Exemplo_LerArquivo/Exemplo_LerArquivo.csproj`
- `Codigo_Fonte/Exemplo_LerArquivo/Program.cs`
- `Codigo_Fonte/Exemplo_LerArquivo/elenco.csv`
- `Codigo_Fonte/Exemplo_NomeErrado/Exemplo_NomeErrado.csproj`
- `Codigo_Fonte/Exemplo_NomeErrado/Program.cs`
- `Codigo_Fonte/Exemplo_NomeErrado/elenco.csv`
- `Codigo_Fonte/Exemplo_PassosDoArquivo/Exemplo_PassosDoArquivo.csproj`
- `Codigo_Fonte/Exemplo_PassosDoArquivo/Program.cs`
- `Codigo_Fonte/Exemplo_PassosDoArquivo/passos.csv`
- `Codigo_Fonte/Exemplo_PontoOuVirgula/Exemplo_PontoOuVirgula.csproj`
- `Codigo_Fonte/Exemplo_PontoOuVirgula/Program.cs`
- `Codigo_Fonte/Exemplo_PontoOuVirgula/treino.csv`
- `Codigo_Fonte/Exemplo_SepararCampos/Exemplo_SepararCampos.csproj`
- `Codigo_Fonte/Exemplo_SepararCampos/Program.cs`
- `Codigo_Fonte/Exemplo_SepararCampos/elenco.csv`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_Elenco/Demonstracao_Elenco.csproj`
- `Material_do_Docente/Demonstracao_Elenco/Program.cs`
- `Material_do_Docente/Demonstracao_Elenco/elenco.csv`
- `Material_do_Docente/Demonstracao_Pacote/Demonstracao_Pacote.csproj`
- `Material_do_Docente/Demonstracao_Pacote/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PlacarDoArquivo_solucao/AT03_PlacarDoArquivo_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PlacarDoArquivo_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PlacarDoArquivo_solucao/pontos_fases.csv`
- `Material_do_Docente/Gabaritos/Codigo/AT04_TemposDaCorrida_solucao/AT04_TemposDaCorrida_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_TemposDaCorrida_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_TemposDaCorrida_solucao/tempos.csv`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlacarEmJson_solucao/AT06_PlacarEmJson_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlacarEmJson_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlacarEmJson_solucao/pontos_fases.csv`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_Pacote_pronta/Demonstracao_Pacote_pronta.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Demonstracao_Pacote_pronta/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula13/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula13/SA3_MonitorDeTurno_aula13.csproj`
- `Material_do_Docente/Gabaritos/Codigo/SA3_MonitorDeTurno_aula13/leituras_turno.csv`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_013.md`
- `Material_do_Docente/Gabaritos/drawio/AT05_LerColetor_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/img/at05_ler_coletor.png`
- `Material_do_Docente/Gabaritos/img/vs_tempos_codigo.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Etapa2/PontoDePartida_Etapa2.csproj`
- `Material_do_Docente/PontoDePartida_Etapa2/Program.cs`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/arquivo_vira_vetor.png`
- `img/csv_bloco_de_notas.png`
- `img/csv_excel.png`
- `img/de_quem_e_a_linha.png`
- `img/exemplo_ler_passos.png`
- `img/exemplo_ler_passos_diagrama.png`
- `img/onde_fica_o_arquivo.png`
- `img/split_campos.png`
- `img/vs_pacote_codigo.png`
- `img/vs_passos_do_arquivo.png`
- `img/vs_separar_campos.png`

</details>
