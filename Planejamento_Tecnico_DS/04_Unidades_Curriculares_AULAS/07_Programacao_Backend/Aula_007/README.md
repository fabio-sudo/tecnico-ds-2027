# Aula 7 — Objetos que se juntam: composição, agregação e listas

[← Aula 6](../Aula_006/README.md) · [Programação Back-End](../README.md) · [Aula 8 →](../Aula_008/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A007 · aula 1 de 6 da [SA2](../Situacoes_de_Aprendizagem/BE-SA2.md) (Uma oficina, muitos equipamentos)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **criar** uma `List<T>`, pôr itens com `Add`, contar com `Count` e passar por todos com `foreach`;
- **escrever** uma classe que guarda uma lista de outros objetos: o dado, a lista vazia no construtor e o método que adiciona;
- **separar** agregação e composição com a pergunta "e se o todo sumir?";
- **mostrar** no código onde está a diferença: quem faz o `new` da parte;
- **representar** as duas ligações no diagrama de classes, com o losango do lado certo;
- **ligar**, em dupla, a ordem aos seus serviços e a equipe aos seus técnicos, num repositório só.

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
| E1 | 25 | O caminho de hoje (2); devolutiva da SA1 (8); AT01, Parte A, a mochila cheia (12); o mesmo problema na oficina (3) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--a-mochila-cheia-25-min--slides-1-a-7) |
| E2 | 20 | A lista que cresce (3); AT01, Parte B (15); a posição que não existe (2) | [abrir (slides 8 a 12)](Material_do_Docente/Guia_do_Docente.md#e2--a-lista-que-cresce-20-min--slides-8-a-12) |
| E3 | 24 | Formar os grupos (2); AT02, e se o todo sumir? (22) | [abrir (slides 13 a 17)](Material_do_Docente/Guia_do_Docente.md#e3--e-se-o-todo-sumir-24-min--slides-13-a-17) |
| E4 | 30 | As três peças (3); AT03, o time e o elenco (25); a mesma ficha em duas listas (2) | [abrir (slides 18 a 25)](Material_do_Docente/Guia_do_Docente.md#e4--o-time-e-o-elenco-30-min--slides-18-a-25) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 32 | Quem faz o `new` (2); AT04, Parte A, a partida e os gols (12); o losango (4); AT04, Parte B, no draw.io (14) | [abrir (slides 27 a 34)](Material_do_Docente/Guia_do_Docente.md#e5--a-partida-e-os-gols-32-min--slides-27-a-34) |
| E6 | 80 | A SA2 e a oficina que cresceu (3); a dupla e o ciclo (3); do treino para a oficina (2); AT05 (72) | [abrir (slides 35 a 49)](Material_do_Docente/Guia_do_Docente.md#e6--a-oficina-em-dupla-80-min--slides-35-a-49) |
| E7 | 14 | Resumo (3); semáforo da aula e da dupla (5); próxima aula (3); sair da conta (3) | [abrir (slides 50 a 53)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-14-min--slides-50-a-53) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_007.md).

| Atividade | Tipo |
|---|---|
| AT01 — A mochila cheia: do vetor de tamanho fixo para a lista que cresce (papel e Visual Studio) | Atividade de fixação |
| AT02 — E se o todo sumir? Nove cartas e um tabuleiro, em grupos de quatro | Atividade em dupla ou equipe |
| AT03 — O time e o elenco: a classe que guarda uma lista de fichas prontas (agregação) | Atividade prática guiada |
| AT04 — A partida e os gols: a classe que cria as suas partes (composição) e as três ligações no draw.io | Atividade prática guiada |
| AT05 — A ordem com serviços e a equipe com técnicos, em dupla, num repositório só | Desafio profissional |
| AT06 — As séries para assistir: do diagrama com losangos para o código | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com o código para completar | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_007.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_007.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_007.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_007.pdf`, as cartas e o tabuleiro da AT02 (um jogo por grupo), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 6 é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT02 | Elaborar diagramas de classe | p. 48 |

**Conhecimentos:** 4.8 Relacionamentos de objetos; 4.8.2 Agregação; 4.8.3 Composição.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_007.md`
- `Atividades/Atividades_Aula_007.pdf`
- `Atividades/Cartas_e_Tabuleiro_AT02.pdf`
- `Atividades/drawio/AT04_Campeonato.drawio`
- `Atividades/drawio/AT05_Oficina_v2.drawio`
- `Atividades/drawio/AT06_SeriesParaAssistir.drawio`
- `Atividades/drawio/Pecas_Ligacoes.drawio`
- `Atividades/img/at04_inicio.png`
- `Atividades/img/at05_inicio.png`
- `Atividades/img/at06_series.png`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/tabuleiro_at02.png`
- `Atividades/img/tela_01_peca_escolhida.png`
- `Atividades/img/tela_02_prender_ponta.png`
- `Atividades/img/tela_03_prender_losango.png`
- `Atividades/img/tela_04_primeira_pronta.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_007.md`
- `Codigo_Fonte/AT01_MochilaCheia/AT01_MochilaCheia.csproj`
- `Codigo_Fonte/AT01_MochilaCheia/Program.cs`
- `Codigo_Fonte/AT03_TimeDaEscola/AT03_TimeDaEscola.csproj`
- `Codigo_Fonte/AT03_TimeDaEscola/Program.cs`
- `Codigo_Fonte/AT03_TimeDaEscola/Times/Jogador.cs`
- `Codigo_Fonte/AT03_TimeDaEscola/Times/Time.cs`
- `Codigo_Fonte/AT04_Campeonato/AT04_Campeonato.csproj`
- `Codigo_Fonte/AT04_Campeonato/Partidas/Gol.cs`
- `Codigo_Fonte/AT04_Campeonato/Partidas/Partida.cs`
- `Codigo_Fonte/AT04_Campeonato/Program.cs`
- `Codigo_Fonte/AT04_Campeonato/Times/Jogador.cs`
- `Codigo_Fonte/AT04_Campeonato/Times/Time.cs`
- `Codigo_Fonte/AT05_BlocosParaCopiar.txt`
- `Codigo_Fonte/AT06_SeriesParaAssistir/AT06_SeriesParaAssistir.csproj`
- `Codigo_Fonte/AT06_SeriesParaAssistir/Listas/ListaParaAssistir.cs`
- `Codigo_Fonte/AT06_SeriesParaAssistir/Program.cs`
- `Codigo_Fonte/AT06_SeriesParaAssistir/Series/Episodio.cs`
- `Codigo_Fonte/AT06_SeriesParaAssistir/Series/Serie.cs`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Conversas/Grupo.cs`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Conversas/Mensagem.cs`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Conversas/Pessoa.cs`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Diagramas/Diagrama_de_Classes.drawio`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Diagramas/Diagrama_de_Classes.png`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Exemplo_GrupoDaTurma.csproj`
- `Codigo_Fonte/Exemplo_GrupoDaTurma/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT01_MochilaCheia_solucao/AT01_MochilaCheia_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT01_MochilaCheia_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TimeDaEscola_solucao/AT03_TimeDaEscola_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TimeDaEscola_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TimeDaEscola_solucao/Times/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TimeDaEscola_solucao/Times/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/AT04_Campeonato_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/Partidas/Gol.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/Partidas/Partida.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/Times/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_Campeonato_solucao/Times/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_SeriesParaAssistir_solucao/AT06_SeriesParaAssistir_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_SeriesParaAssistir_solucao/Listas/ListaParaAssistir.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_SeriesParaAssistir_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_SeriesParaAssistir_solucao/Series/Episodio.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_SeriesParaAssistir_solucao/Series/Serie.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Maquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Maquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_007.md`
- `Material_do_Docente/Gabaritos/drawio/AT04_Campeonato_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v2_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v2_solucao.png`
- `Material_do_Docente/Gabaritos/img/at04_solucao.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Maquinas/Maquina.cs`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula6/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/apagou_o_todo.png`
- `img/ciclo_da_dupla.png`
- `img/diagrama_grupo.png`
- `img/mesma_ficha.png`
- `img/onde_fica_o_losango.png`
- `img/pecas_ligacoes.png`
- `img/quem_faz_o_new.png`
- `img/seis_aulas_sa2.png`
- `img/vetor_e_lista.png`
- `img/vs_lista_cheia.png`
- `img/vs_lista_sem_new.png`

</details>
