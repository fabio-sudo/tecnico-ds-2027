# Aula 10 — Consultas na lista (LINQ), classe interna e tipo anônimo

[← Aula 9](../Aula_009/README.md) · [Programação Back-End](../README.md) · [Aula 11 →](../Aula_011/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A010 · aula 4 de 6 da [SA2](../Situacoes_de_Aprendizagem/BE-SA2.md) (Uma oficina, muitos equipamentos)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **reconhecer**, em três `foreach` diferentes, o esqueleto que se repete;
- **escolher** o gesto certo para uma pergunta: separar, pôr em fila, contar, somar, fazer montes ou copiar só o que interessa;
- **escrever** a consulta com a seta e **ler em voz alta** a pergunta que ela faz para cada item;
- **distinguir** a resposta que é uma lista, com `ToList()`, da que é um número;
- **copiar** só os dados que interessam para um tipo anônimo, sem criar uma classe;
- **dizer** quem pode usar uma classe com nome, uma classe aninhada e um tipo anônimo;
- **responder**, em dupla, a cinco perguntas do supervisor sobre a lista de ordens e a uma pergunta de outra dupla.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_010.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 22 | O caminho de hoje (2); a frase com mais vermelhos e as dúvidas da BE-NP1b (4); AT01, três perguntas (14); o esqueleto repetido (2) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--três-perguntas-três-foreach-22-min--slides-1-a-7) |
| E2 | 22 | AT02, as cartas do campeonato (14); os gestos têm nome (3); quem passou do limite (5) | [abrir (slides 8 a 14)](Material_do_Docente/Guia_do_Docente.md#e2--as-cartas-do-campeonato-22-min--slides-8-a-14) |
| E3 | 41 | AT03, as perguntas do campeonato (38); qual `foreach` fica (3) | [abrir (slides 15 a 22)](Material_do_Docente/Guia_do_Docente.md#e3--as-perguntas-do-campeonato-41-min--slides-15-a-22) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 32 | AT04, montes, mural e súmula (28); três lugares para uma classe (4) | [abrir (slides 24 a 31)](Material_do_Docente/Guia_do_Docente.md#e4--montes-mural-e-súmula-32-min--slides-24-a-31) |
| E5 | 85 | O pedido do supervisor (3); do treino para a oficina (2); limpar antes de perguntar (2); os papéis invertem (2); AT05 (76) | [abrir (slides 32 a 47)](Material_do_Docente/Guia_do_Docente.md#e5--os-cartões-do-supervisor-em-dupla-85-min--slides-32-a-47) |
| E6 | 23 | Qual é a consulta? (5); resumo (4); semáforo da aula e da dupla (6); BE-NP1b e próxima aula (5); sair da conta (3) | [abrir (slides 48 a 52)](Material_do_Docente/Guia_do_Docente.md#e6--qual-é-a-consulta-e-o-fechamento-23-min--slides-48-a-52) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_010.md).

| Atividade | Tipo |
|---|---|
| AT01 — Três perguntas, três foreach: dizer o que cada bloco pergunta e o que se repete (papel e Visual Studio) | Atividade de fixação |
| AT02 — O jogo das cartas do campeonato: separar, pôr em fila, contar, somar e fazer montes | Atividade em dupla ou equipe |
| AT03 — As perguntas do campeonato: Where, Count, Sum e OrderByDescending | Atividade prática guiada |
| AT04 — Montes, mural e súmula: GroupBy, tipo anônimo e classe aninhada | Atividade prática guiada |
| AT05 — Os cartões do supervisor: cinco perguntas sobre a lista de ordens e uma de outra dupla, em dupla | Desafio profissional |
| AT06 — A biblioteca de jogos: escolher sozinho a consulta para cada pergunta | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com o código para completar | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_010.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_010.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_010.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_010.pdf`, as cartas da AT02 (um jogo por grupo), os cartões da AT05 (uma folha por dupla), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 9 é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 4.3.2 Interna; 4.3.3 Anônima.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_010.md`
- `Atividades/Atividades_Aula_010.pdf`
- `Atividades/Cartas_AT02.pdf`
- `Atividades/Cartoes_AT05.pdf`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/cartoes_at05.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_010.md`
- `Codigo_Fonte/AT01_TresPerguntas/AT01_TresPerguntas.csproj`
- `Codigo_Fonte/AT01_TresPerguntas/Jogadores/Jogador.cs`
- `Codigo_Fonte/AT01_TresPerguntas/Program.cs`
- `Codigo_Fonte/AT03_PerguntasDoCampeonato/AT03_PerguntasDoCampeonato.csproj`
- `Codigo_Fonte/AT03_PerguntasDoCampeonato/Jogadores/Jogador.cs`
- `Codigo_Fonte/AT03_PerguntasDoCampeonato/Program.cs`
- `Codigo_Fonte/AT05_BlocoParaCopiar.txt`
- `Codigo_Fonte/AT06_BibliotecaDeJogos/AT06_BibliotecaDeJogos.csproj`
- `Codigo_Fonte/AT06_BibliotecaDeJogos/Jogos/Jogo.cs`
- `Codigo_Fonte/AT06_BibliotecaDeJogos/Program.cs`
- `Codigo_Fonte/Exemplo_QuemPassouDoLimite/Exemplo_QuemPassouDoLimite.csproj`
- `Codigo_Fonte/Exemplo_QuemPassouDoLimite/Maquinas/Prensa.cs`
- `Codigo_Fonte/Exemplo_QuemPassouDoLimite/Program.cs`
- `Codigo_Fonte/Exemplo_SumulaDoJogo/Exemplo_SumulaDoJogo.csproj`
- `Codigo_Fonte/Exemplo_SumulaDoJogo/Jogos/Partida.cs`
- `Codigo_Fonte/Exemplo_SumulaDoJogo/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PerguntasDoCampeonato_solucao/AT03_PerguntasDoCampeonato_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PerguntasDoCampeonato_solucao/Jogadores/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_PerguntasDoCampeonato_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MontesEMural_solucao/AT04_MontesEMural_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MontesEMural_solucao/Jogadores/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MontesEMural_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_BibliotecaDeJogos_solucao/AT06_BibliotecaDeJogos_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_BibliotecaDeJogos_solucao/Jogos/Jogo.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_BibliotecaDeJogos_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Cartao_Extra/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_010.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Inspecoes/IInspecionavel.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Inspecoes/QuadroDeFerramentas.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula9/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/ler_a_seta.png`
- `img/linha_de_montagem.png`
- `img/montes.png`
- `img/pergunta_a_cada_um.png`
- `img/seis_aulas_sa2.png`
- `img/so_o_que_interessa.png`
- `img/tres_foreach.png`
- `img/tres_lugares.png`
- `img/vs_mural_pede_time.png`
- `img/vs_sem_tolist.png`

</details>
