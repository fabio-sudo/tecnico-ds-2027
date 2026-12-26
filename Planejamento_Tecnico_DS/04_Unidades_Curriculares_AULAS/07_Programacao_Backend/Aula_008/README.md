# Aula 8 — Herança e classe abstrata: prensa e torno são equipamentos

[← Aula 7](../Aula_007/README.md) · [Programação Back-End](../README.md) · [Aula 9 →](../Aula_009/README.md)

**Aprovada** · v0.1 · 25/12/2026 · BE-A008 · aula 2 de 6 da [SA2](../Situacoes_de_Aprendizagem/BE-SA2.md) (Uma oficina, muitos equipamentos)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **testar** com a frase "todo ___ é um ___" se uma classe pode herdar de outra;
- **separar** o que é comum numa classe base e deixar em cada derivada só o que é dela;
- **escrever** uma classe derivada, com `: Base` depois do nome e `: base(...)` depois do construtor;
- **explicar** para que serve o `abstract` e usar a palavra na classe certa;
- **representar** a herança no diagrama de classes, com o triângulo encostado na base e o `{abstract}`;
- **incluir**, em dupla, os tornos na oficina, sem copiar a classe da prensa e sem mudar o que já funcionava.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 3](Material_do_Docente/Guia_do_Docente.md#3-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_008.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 24 | O caminho de hoje (2); a frase com mais vermelhos (4); AT01, o guerreiro e o mago (16); a mesma regra em dois lugares (2) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--o-mago-com-vida-negativa-24-min--slides-1-a-7) |
| E2 | 26 | AT02, é um ou tem? (18); o teste da frase e os nomes (5); as duas peças (3) | [abrir (slides 8 a 13)](Material_do_Docente/Guia_do_Docente.md#e2--é-um-ou-tem-26-min--slides-8-a-13) |
| E3 | 44 | AT03, os personagens do jogo (38); o objeto nasce em duas etapas (3); o que o mago ganhou (3) | [abrir (slides 14 a 21)](Material_do_Docente/Guia_do_Docente.md#e3--os-personagens-do-jogo-44-min--slides-14-a-21) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 30 | O triângulo (2); AT04, os jogos escolares, no código e no draw.io (25); os quatro sinais (3) | [abrir (slides 23 a 29)](Material_do_Docente/Guia_do_Docente.md#e4--o-triângulo-30-min--slides-23-a-29) |
| E5 | 85 | Os tornos chegaram (2); do treino para a oficina (2); mudar sem quebrar (3); os papéis invertem (2); AT05 (76) | [abrir (slides 30 a 45)](Material_do_Docente/Guia_do_Docente.md#e5--a-oficina-recebe-os-tornos-em-dupla-85-min--slides-30-a-45) |
| E6 | 16 | Resumo (4); semáforo da aula e da dupla (6); próxima aula (3); sair da conta (3) | [abrir (slides 46 a 49)](Material_do_Docente/Guia_do_Docente.md#e6--fechamento-16-min--slides-46-a-49) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_008.md).

| Atividade | Tipo |
|---|---|
| AT01 — O guerreiro e o mago: achar o que está escrito duas vezes (papel e Visual Studio) | Atividade de fixação |
| AT02 — É um ou tem? Dez frases e três placas, em grupos de quatro | Atividade em dupla ou equipe |
| AT03 — Os personagens do jogo: a classe base, as duas peças da derivada e o abstract | Atividade prática guiada |
| AT04 — Os jogos escolares: do diagrama para o código, e o triângulo da herança no draw.io | Atividade prática guiada |
| AT05 — A oficina recebe os tornos: separar o que é comum em Equipamento, em dupla | Desafio profissional |
| AT06 — A estante de jogos: criar a classe base sem mudar a tela | Atividade complementar (alunos avançados) |
| AT07 — Roteiro da AT05 com o código para completar | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_008.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_008.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_008.md) | [Arquivos do draw.io](Atividades/drawio) |
|  | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_008.pdf`, as placas da AT02 (um jogo por grupo), `Material_Teorico.pdf` (depois da AT02), a pasta `Codigo_Fonte`, a pasta `Atividades/drawio`, `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. O ponto de partida da Aula 7 é entregue só à dupla que está sem o projeto. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT01 | Utilizar o paradigma da programação orientada a objetos | p. 48 |
| BE-CT02 | Elaborar diagramas de classe | p. 48 |

**Conhecimentos:** 4.8.1 Herança; 4.3.1 Abstrata.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_008.md`
- `Atividades/Atividades_Aula_008.pdf`
- `Atividades/Placas_AT02.pdf`
- `Atividades/drawio/AT04_JogosEscolares.drawio`
- `Atividades/drawio/AT05_Oficina_v3.drawio`
- `Atividades/drawio/Pecas_Heranca.drawio`
- `Atividades/img/at04_inicio.png`
- `Atividades/img/at05_inicio.png`
- `Atividades/img/placas_at02.png`
- `Atividades/img/regras_at02.png`
- `Atividades/img/tela_01_triangulo_escolhido.png`
- `Atividades/img/tela_02_prender_na_base.png`
- `Atividades/img/tela_03_prender_na_filha.png`
- `Atividades/img/tela_04_primeira_heranca.png`
- `Atividades/img/tela_05_linha_escolhida.png`
- `Atividades/img/tela_06_linha_apagada.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_008.md`
- `Codigo_Fonte/AT01_GuerreiroEMago/AT01_GuerreiroEMago.csproj`
- `Codigo_Fonte/AT01_GuerreiroEMago/Personagens/Guerreiro.cs`
- `Codigo_Fonte/AT01_GuerreiroEMago/Personagens/Mago.cs`
- `Codigo_Fonte/AT01_GuerreiroEMago/Program.cs`
- `Codigo_Fonte/AT03_OsPersonagens/AT03_OsPersonagens.csproj`
- `Codigo_Fonte/AT03_OsPersonagens/Personagens/Guerreiro.cs`
- `Codigo_Fonte/AT03_OsPersonagens/Personagens/Mago.cs`
- `Codigo_Fonte/AT03_OsPersonagens/Program.cs`
- `Codigo_Fonte/AT04_JogosEscolares/AT04_JogosEscolares.csproj`
- `Codigo_Fonte/AT04_JogosEscolares/Atletas/Atleta.cs`
- `Codigo_Fonte/AT04_JogosEscolares/Atletas/Corredor.cs`
- `Codigo_Fonte/AT04_JogosEscolares/Atletas/Nadador.cs`
- `Codigo_Fonte/AT04_JogosEscolares/Delegacoes/Delegacao.cs`
- `Codigo_Fonte/AT04_JogosEscolares/Program.cs`
- `Codigo_Fonte/AT05_BlocosParaCopiar.txt`
- `Codigo_Fonte/AT06_EstanteDeJogos/AT06_EstanteDeJogos.csproj`
- `Codigo_Fonte/AT06_EstanteDeJogos/Jogos/JogoDigital.cs`
- `Codigo_Fonte/AT06_EstanteDeJogos/Jogos/JogoFisico.cs`
- `Codigo_Fonte/AT06_EstanteDeJogos/Program.cs`
- `Codigo_Fonte/Exemplo_RedeSocial/Diagramas/Diagrama_de_Classes.drawio`
- `Codigo_Fonte/Exemplo_RedeSocial/Diagramas/Diagrama_de_Classes.png`
- `Codigo_Fonte/Exemplo_RedeSocial/Exemplo_RedeSocial.csproj`
- `Codigo_Fonte/Exemplo_RedeSocial/Program.cs`
- `Codigo_Fonte/Exemplo_RedeSocial/Publicacoes/Foto.cs`
- `Codigo_Fonte/Exemplo_RedeSocial/Publicacoes/Publicacao.cs`
- `Codigo_Fonte/Exemplo_RedeSocial/Publicacoes/Video.cs`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/AT03_OsPersonagens_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/Personagens/Arqueiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/Personagens/Guerreiro.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/Personagens/Mago.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/Personagens/Personagem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_OsPersonagens_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/AT04_JogosEscolares_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/Atletas/Atleta.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/Atletas/Corredor.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/Atletas/Nadador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/Delegacoes/Delegacao.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_JogosEscolares_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_EstanteDeJogos_solucao/AT06_EstanteDeJogos_solucao.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_EstanteDeJogos_solucao/Jogos/Jogo.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_EstanteDeJogos_solucao/Jogos/JogoDigital.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_EstanteDeJogos_solucao/Jogos/JogoFisico.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_EstanteDeJogos_solucao/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_X/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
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
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Prensa.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Maquinas/Torno.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/Turno_Y/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_008.md`
- `Material_do_Docente/Gabaritos/drawio/AT03_OsPersonagens.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT04_JogosEscolares_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v3_solucao.drawio`
- `Material_do_Docente/Gabaritos/drawio/AT05_Oficina_v3_solucao.png`
- `Material_do_Docente/Gabaritos/drawio/AT06_EstanteDeJogos_solucao.drawio`
- `Material_do_Docente/Gabaritos/img/at04_solucao.png`
- `Material_do_Docente/Gabaritos/img/at06_solucao.png`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.drawio`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Diagramas/Diagrama_de_Classes.png`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Equipes/Equipe.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Equipes/Tecnico.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Maquinas/Maquina.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Maquinas/StatusDaMaquina.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Ordens/OrdemDeServico.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Ordens/Servico.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Ordens/StatusDaOrdem.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/Program.cs`
- `Material_do_Docente/PontoDePartida_Aula7/SA1_CadastroDaOficina/SA1_CadastroDaOficina.csproj`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/diagrama_personagens.png`
- `img/diagrama_rede.png`
- `img/duas_classes.png`
- `img/lista_cabe_todos.png`
- `img/nasce_em_duas_etapas.png`
- `img/o_comum_sobe.png`
- `img/pecas_heranca.png`
- `img/quatro_sinais.png`
- `img/seis_aulas_sa2.png`
- `img/teste_da_frase.png`
- `img/vs_abstrata.png`
- `img/vs_sem_base.png`

</details>
