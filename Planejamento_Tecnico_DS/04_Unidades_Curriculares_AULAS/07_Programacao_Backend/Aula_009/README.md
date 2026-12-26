# Aula 9 — Polimorfismo e interface: o mesmo pedido, respostas diferentes

[← Aula 8](../Aula_008/README.md) · [Programação Back-End](../README.md) · [Aula 10 →](../Aula_010/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A009 · aula 3 de 6 da [SA2](../Situacoes_de_Aprendizagem/BE-SA2.md) (Uma oficina, muitos equipamentos)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** por que uma fila de `if` por tipo dá problema quando o programa cresce;
- **prometer** um método na classe base, com `abstract`, e **responder** em cada derivada, com `override`;
- **decidir**, com as frases "todo ___ é um ___" e "___ sabe ___", entre a classe base e a interface;
- **escrever** uma interface e uma classe que cumpre o contrato;
- **percorrer** com um `foreach` só uma lista de objetos de tipos diferentes;
- **pedir**, em dupla, a inspeção de uma lista de equipamentos em que cada tipo responde do seu jeito, sem `if` que pergunte o tipo.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_009.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 22 | O caminho de hoje (2); a frase com mais vermelhos (3); AT01, a fila de if (15); o problema da fila (2) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--a-arqueira-que-faz-magia-22-min--slides-1-a-7) |
| E2 | 20 | AT02, o mesmo pedido (14); o nome polimorfismo (2); o treino do time (4) | [abrir (slides 8 a 14)](Material_do_Docente/Guia_do_Docente.md#e2--o-mesmo-pedido-20-min--slides-8-a-14) |
| E3 | 43 | AT03, todos atacam (40, com 3 de demonstração do `virtual`); quem escolhe a resposta é o objeto (3) | [abrir (slides 15 a 23)](Material_do_Docente/Guia_do_Docente.md#e3--todos-atacam-43-min--slides-15-a-23) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 32 | AT04, a sala do barril (28); classe abstrata ou interface, com o exemplo da tomada (4) | [abrir (slides 25 a 33)](Material_do_Docente/Guia_do_Docente.md#e4--a-sala-do-barril-32-min--slides-25-a-33) |
| E5 | 85 | O pedido do supervisor (3); do treino para a oficina (2); apagar também é programar (2); os papéis invertem (2); AT05 (76) | [abrir (slides 34 a 49)](Material_do_Docente/Guia_do_Docente.md#e5--façam-a-sua-inspeção-em-dupla-85-min--slides-34-a-49) |
| E6 | 23 | A BE-NP1b (7); resumo (4); semáforo da aula e da dupla (6); próxima aula (3); sair da conta (3) | [abrir (slides 50 a 54)](Material_do_Docente/Guia_do_Docente.md#e6--a-atividade-para-casa-e-o-fechamento-23-min--slides-50-a-54) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_009.md).

| Atividade | Tipo |
|---|---|
| AT01 — A fila de if: prever a resposta de cada tipo e achar quem foi esquecido (papel e Visual Studio) | Atividade de fixação |
| AT02 — O mesmo pedido: três pedidos e oito cartas, em grupos de quatro | Atividade em dupla ou equipe |
| AT03 — Todos atacam, cada um do seu jeito: a promessa (abstract) e a resposta (override) | Atividade prática guiada |
| AT04 — A sala do barril: família ou habilidade, e a primeira interface | Atividade prática guiada |
| AT05 — Façam a sua inspeção: cada tipo responde do seu jeito, com a interface IInspecionavel, em dupla | Desafio profissional |
| AT06 — A playlist misturada: trocar a fila de if sem mudar a tela | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com o código para completar | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_009.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_009.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_009.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_009.pdf`, as cartas da AT02 (um jogo por grupo), as placas da AT04 (um par por dupla), `Atividades/Roteiro_BE-NP1b.pdf` (no fechamento), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 8 é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT03 | Aplicar técnicas de código limpo (clean code) | p. 48 |

**Conhecimentos:** 4.6 Polimorfismo; 4.5 Interface.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_009.md`
- `Atividades/Atividades_Aula_009.pdf`
- `Atividades/Cartas_AT02.pdf`
- `Atividades/Placas_AT04.pdf`
- `Atividades/Roteiro_BE-NP1b.md`
- `Atividades/Roteiro_BE-NP1b.pdf`
- `Atividades/drawio/AT05_Oficina_v4.drawio`
- `Atividades/drawio/Pecas_Interface.drawio`
- `Atividades/img/at05_inicio.png`
- `Atividades/img/cartas_at02.png`
- `Atividades/img/placas_at04.png`
- `Atividades/img/tela_01_linha_nova.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_009.md`
- `Codigo_Fonte/AT01_AFilaDeIf/AT01_AFilaDeIf.csproj`
- `Codigo_Fonte/AT01_AFilaDeIf/Personagens/Personagem.cs`
- `Codigo_Fonte/AT01_AFilaDeIf/Program.cs`
- `Codigo_Fonte/AT03_TodosAtacam/AT03_TodosAtacam.csproj`
- `Codigo_Fonte/AT03_TodosAtacam/Personagens/Arqueiro.cs`
- `Codigo_Fonte/AT03_TodosAtacam/Personagens/Guerreiro.cs`
- `Codigo_Fonte/AT03_TodosAtacam/Personagens/Mago.cs`
- `Codigo_Fonte/AT03_TodosAtacam/Personagens/Personagem.cs`
- `Codigo_Fonte/AT03_TodosAtacam/Program.cs`
- `Codigo_Fonte/AT05_BlocosParaCopiar.txt`
- `Codigo_Fonte/AT06_PlaylistMisturada/AT06_PlaylistMisturada.csproj`
- `Codigo_Fonte/AT06_PlaylistMisturada/Faixas/Faixa.cs`
- `Codigo_Fonte/AT06_PlaylistMisturada/Program.cs`
- `Codigo_Fonte/Exemplo_NaTomada/Aparelhos/Celular.cs`
- `Codigo_Fonte/Exemplo_NaTomada/Aparelhos/Controle.cs`
- `Codigo_Fonte/Exemplo_NaTomada/Aparelhos/IRecarregavel.cs`
- `Codigo_Fonte/Exemplo_NaTomada/Aparelhos/Patinete.cs`
- `Codigo_Fonte/Exemplo_NaTomada/Diagramas/Diagrama_de_Classes.drawio`
- `Codigo_Fonte/Exemplo_NaTomada/Diagramas/Diagrama_de_Classes.png`
- `Codigo_Fonte/Exemplo_NaTomada/Exemplo_NaTomada.csproj`
- `Codigo_Fonte/Exemplo_NaTomada/Program.cs`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Diagramas/Diagrama_de_Classes.drawio`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Diagramas/Diagrama_de_Classes.png`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Exemplo_TreinoDoTime.csproj`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Jogadores/Atacante.cs`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Jogadores/Goleiro.cs`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Jogadores/Jogador.cs`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Jogadores/Zagueiro.cs`
- `Codigo_Fonte/Exemplo_TreinoDoTime/Program.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Codigo_Fonte/NP1b_CadaUmDoSeuJeito/NP1b_CadaUmDoSeuJeito.csproj`
- `Codigo_Fonte/NP1b_CadaUmDoSeuJeito/Personagens/Personagem.cs`
- `Codigo_Fonte/NP1b_CadaUmDoSeuJeito/Personagens/Skatista.cs`
- `Codigo_Fonte/NP1b_CadaUmDoSeuJeito/Program.cs`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/AT03_TodosAtacam_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Personagens/Arqueiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Personagens/Curandeiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Personagens/Guerreiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Personagens/Mago.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_TodosAtacam_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/AT04_SalaDoBarril_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Cenario/Barril.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Cenario/IAtingivel.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Cenario/Porta.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Personagens/Arqueiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Personagens/Curandeiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Personagens/Guerreiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Personagens/Mago.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_SalaDoBarril_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/AT06_PlaylistMisturada_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/Faixas/Audio.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/Faixas/Faixa.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/Faixas/Musica.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/Faixas/Podcast.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_PlaylistMisturada_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/NP1b_CadaUmDoSeuJeito_exemplo.csproj`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/Personagens/Baterista.cs`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/Personagens/Roadie.cs`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/Personagens/Vocalista.cs`
- `Material_do_Docente/Gabaritos/Codigo/NP1b_CadaUmDoSeuJeito_exemplo/Program.cs`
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
- `Material_do_Docente/Gabaritos/Gabarito_Aula_009.md`
- `Material_do_Docente/Gabaritos/drawio/AT03_TodosAtacam.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT04_SalaDoBarril.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v4_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v4_solucao.png`
- `Material_do_Docente/Gabaritos/drawio/AT06_PlaylistMisturada_solucao.drawio`
- `Material_do_Docente/Gabaritos/img/at06_solucao.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula8/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/contrato.png`
- `img/diagrama_atacam.png`
- `img/diagrama_sala.png`
- `img/diagrama_tomada.png`
- `img/diagrama_treino.png`
- `img/familia_ou_habilidade.png`
- `img/fila_de_if.png`
- `img/lista_da_inspecao.png`
- `img/mesmo_pedido.png`
- `img/pecas_interface.png`
- `img/promessa_e_resposta.png`
- `img/quem_escolhe.png`
- `img/seis_aulas_sa2.png`
- `img/tres_sinais_novos.png`
- `img/vs_contrato_vazio.png`
- `img/vs_tres_devem.png`

</details>
