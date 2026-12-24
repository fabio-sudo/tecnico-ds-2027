# Aula 7 — Decisões encadeadas, teste de mesa e depuração

[← Aula 6](../Aula_006/README.md) · [Trilha de Lógica](../README.md) · [Aula 8 →](../Aula_008/README.md)

**Aprovada** · v0.1 · 22/12/2026 · LOG-A007 · aula 3 de 4 da [SA2](../Situacoes_de_Aprendizagem/LOG-SA2.md) (Alerta de condição da prensa P-07)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **implementar decisões encadeadas** em C# (`if`, `else if`, `else`), escolhendo a ordem das perguntas pela regra e testando os valores-limite;
- **recusar valores impossíveis** antes de classificar;
- **fazer o teste de mesa** de um programa curto, linha por linha, e explicar um resultado errado;
- **usar o depurador** do Visual Studio (ponto de interrupção, janela Locais, Pular método) para localizar um defeito e registrar a linha e a causa;
- **classificar a leitura da prensa P-07 em CRÍTICO, ATENÇÃO ou NORMAL**, com a recusa das leituras fora da faixa do sensor, o teste de mesa, o fluxograma e o relato do defeito, versionados no repositório.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Uma semana antes](Material_do_Docente/Guia_do_Docente.md#uma-semana-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_007.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | Devolutiva da Aula 6: semáforo; o que o programa ainda não faz (leitura 6 e -300 °C); conferência do repositório com 5 commits | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--devolutiva-da-aula-6-15-min--slides-1-a-5) |
| E2 | 35 | `else if` (2); demonstração da barra completa, com a ordem errada (6); o resultado da partida (4); losangos em cascata (3); a ordem importa (5); AT01, o jogo "qual caminho?" (15) | [abrir (slides 6 a 24)](Material_do_Docente/Guia_do_Docente.md#e2--três-caminhos-o-else-if-35-min--slides-6-a-24) |
| E3 | 30 | AT02, o nível do jogador: abertura (5) e os três passos com a tabela (25) | [abrir (slides 25 a 28)](Material_do_Docente/Guia_do_Docente.md#e3--prática-guiada-30-min--slides-25-a-28) |
| E4 | 20 | O teste de mesa (5); AT03, as estrelas da fase no papel (15) | [abrir (slides 29 a 31)](Material_do_Docente/Guia_do_Docente.md#e4--o-teste-de-mesa-20-min--slides-29-a-31) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | O depurador: as palavras da tela e o ponto de interrupção (5); AT04, o depurador nas estrelas da fase (20) | [abrir (slides 32 a 37)](Material_do_Docente/Guia_do_Docente.md#e5--o-depurador-25-min--slides-32-a-37) |
| E6 | 75 | A SA2 hoje: três faixas, ficha do sensor, recusar primeiro (5); AT05 (70: Parte A 25, Parte B 15, Parte C 15, Parte D 15) | [abrir (slides 38 a 45)](Material_do_Docente/Guia_do_Docente.md#e6--a-sa2-hoje-75-min--slides-38-a-45) |
| E7 | 25 | Correção do teste de mesa (8); o defeito da versão antiga (5); conferência do repositório com 8 commits (5); semáforo (4); próxima aula (3) | [abrir (slides 46 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-25-min--slides-46-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_007.md).

| Atividade | Tipo |
|---|---|
| AT01 — Jogo: qual caminho? (1, 2 ou 3 dedos, por equipe) | Atividade de fixação |
| AT02 — O nível do jogador (else if no Visual Studio) | Atividade prática guiada |
| AT03 — Teste de mesa: as estrelas da fase (papel) | Atividade individual |
| AT04 — O depurador nas estrelas da fase (Visual Studio) | Atividade em dupla ou equipe |
| AT05 — Desafio da SA2: três faixas, recusa, teste de mesa e o defeito da versão antiga (etapas 4 a 6, com 3 commits) | Desafio profissional |
| AT06 — O nível do jogador com recusa | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com as telas esperadas | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_007.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_007.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_007.md) | [Arquivos do draw.io](Atividades/drawio) |
| [Adequações e Educação para o Trabalho](../Folha_Complementar_Aulas_01_a_09.md#aula-7--decisões-encadeadas-e-depuração) ([PDF](../Folha_Complementar_Aulas_01_a_09.pdf)) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** os PDFs de `Material_Teorico` e `Atividades/`, as pastas `Codigo_Fonte` e `Atividades/drawio` em `.zip`, `Apresentacao.pdf` (só os slides), `Referencias.md` e os guias das ferramentas (`../Ferramentas/Guia_drawio.pdf`, seção 13; `../Ferramentas/Guia_Visual_Studio.pdf`, seção 14; `../Ferramentas/Guia_Git.pdf`, seção 18). São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações do apresentador trazem as respostas das rodadas, do teste de mesa e do defeito), `Avaliacao/` (lista C1 a C7, observação e registro) e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| LOG-CB08 | Utilizar estruturas condicionais para executar instruções com base em uma condição | p. 29 |
| LOG-CB09 | Utilizar lógica de programação para a resolução de problemas | p. 29 |
| LOG-CB13 | Utilizar o ambiente integrado de desenvolvimento (IDE) | p. 30 |

**Conhecimentos:** 3.4.3 Encadeada; 4.3 Recursos e interfaces.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_007.md`
- `Atividades/Atividades_Aula_007.pdf`
- `Atividades/drawio/Exemplo_BarraCompleta.drawio`
- `Atividades/drawio/Exemplo_ResultadoDaPartida.drawio`
- `Avaliacao/Criterios_e_Instrumentos_Aula_007.md`
- `Codigo_Fonte/AT02_NivelDoJogador/AT02_NivelDoJogador.csproj`
- `Codigo_Fonte/AT02_NivelDoJogador/Program.cs`
- `Codigo_Fonte/Exemplo_BarraCompleta/Exemplo_BarraCompleta.csproj`
- `Codigo_Fonte/Exemplo_BarraCompleta/Program.cs`
- `Codigo_Fonte/Exemplo_ResultadoDaPartida/Exemplo_ResultadoDaPartida.csproj`
- `Codigo_Fonte/Exemplo_ResultadoDaPartida/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/SA2_VersaoAntiga_P07/Program.cs`
- `Codigo_Fonte/SA2_VersaoAntiga_P07/SA2_VersaoAntiga_P07.csproj`
- `Codigo_Fonte/Treino_EstrelasDaFase/Program.cs`
- `Codigo_Fonte/Treino_EstrelasDaFase/Treino_EstrelasDaFase.csproj`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_BarraCompleta/Demonstracao_BarraCompleta.csproj`
- `Material_do_Docente/Demonstracao_BarraCompleta/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT02_NivelDoJogador_solucao/AT02_NivelDoJogador_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT02_NivelDoJogador_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_NivelComRecusa_solucao/AT06_NivelComRecusa_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_NivelComRecusa_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA2_AlertaP07/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA2_AlertaP07/SA2_AlertaP07.csproj`
- `Material_do_Docente/Gabaritos/Codigo/SA2_VersaoAntiga_P07_corrigida/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/SA2_VersaoAntiga_P07_corrigida/SA2_VersaoAntiga_P07_corrigida.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Treino_EstrelasDaFase_corrigido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Treino_EstrelasDaFase_corrigido/Treino_EstrelasDaFase_corrigido.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_007.md`
- `Material_do_Docente/Gabaritos/drawio/AT02_NivelDoJogador_fluxograma.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_P07_TresFaixas_solucao.drawio`
- `Material_do_Docente/Gabaritos/img/at02_fluxograma.png`
- `Material_do_Docente/Gabaritos/img/at05_passo1_tres_faixas.png`
- `Material_do_Docente/Gabaritos/img/at05_solucao.png`
- `Material_do_Docente/Gabaritos/img/vs_p07_linha19.png`
- `Material_do_Docente/Gabaritos/img/vs_p07_locais_defeito.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/tutorial_01_exemplo_barra_completa.png`
- `Material_do_Docente/img/tutorial_02_p07_fim_da_aula6.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/exemplo_barra_completa.png`
- `img/exemplo_barra_completa_diagrama.png`
- `img/exemplo_resultado_da_partida.png`
- `img/vs_p07_ponto_de_interrupcao.png`

</details>
