# Aula 19 — Projeto da API: planejamento e primeira rota

[← Aula 18](../Aula_018/README.md) · [Programação Back-End](../README.md) · [Aula 20 →](../Aula_020/README.md)

**Aprovada** · v0.1 · 28/12/2026 · BE-A019 · aula 1 de 16 da [SA4](../Situacoes_de_Aprendizagem/BE-SA4.md) (API de ordens de serviço)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** por que o combinado vem antes do código;
- **definir** o que entra, o que a API faz e o que sai em cada rota da oficina, também quando dá errado;
- **pôr em ordem** as tarefas do projeto e dizer quando cada uma está pronta;
- **criar** um projeto de API com *controllers* e **ligar**;
- **escrever** uma rota que devolve uma lista e outra que devolve um item só;
- **montar** o endereço a partir das duas linhas do código, antes de testar;
- **guardar** o projeto da dupla no GitHub e **executar** no outro computador, só com o README;
- **assumir** uma tarefa com nome e prazo.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_019.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 20 | O caminho de hoje (1); a dúvida da Aula 18 e a devolutiva (4); a API (3); as etapas (2); os critérios (4); as duplas e a troca de lugar (6) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--o-projeto-20-min--slides-1-a-7) |
| E2 | 20 | AT01: sozinho (4), comparar (5), a turma (6), o combinado (5) | [abrir (slides 8 a 12)](Material_do_Docente/Guia_do_Docente.md#e2--cada-um-por-si-20-min--slides-8-a-12) |
| E3 | 40 | AT02: a fala e as regras (5), escrever (20), conferir a de outra dupla (10), a tabela da turma (5) | [abrir (slides 13 a 19)](Material_do_Docente/Guia_do_Docente.md#e3--a-tabela-de-rotas-da-oficina-40-min--slides-13-a-19) |
| E4 | 20 | AT03: o quadro (4), arrumar (9), o calendário (4), conferência (3) | [abrir (slides 20 a 26)](Material_do_Docente/Guia_do_Docente.md#e4--o-quadro-do-projeto-20-min--slides-20-a-26) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 45 | AT04: criar (10), olhar e limpar (6), a classe e o *controller* (16), a sua rota (8), conferência (5) | [abrir (slides 27 a 38)](Material_do_Docente/Guia_do_Docente.md#e5--a-primeira-rota-do-campeonato-45-min--slides-27-a-38) |
| E6 | 65 | AT05: combinar (3), Parte A (22), Parte B (14), Parte C (12), Parte D (6), conferência (8) | [abrir (slides 39 a 48)](Material_do_Docente/Guia_do_Docente.md#e6--a-api-da-oficina-nasce-65-min--slides-39-a-48) |
| E7 | 15 | O combinado (2); organizar o trabalho (3); a próxima aula (3); antes de sair (7) | [abrir (slides 49 a 53)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-49-a-53) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_019.md).

| Atividade | Tipo |
|---|---|
| AT01 — Cada um por si: escrever três pedidos sem combinar e comparar letra por letra | Atividade em dupla ou equipe |
| AT02 — A tabela de rotas da oficina: o que entra, o que a API faz e o que sai em cada rota | Atividade em dupla ou equipe |
| AT03 — O quadro do projeto: doze cartões em ordem, com dono e com "pronto quando" | Atividade em dupla ou equipe |
| AT04 — A primeira rota do campeonato: criar o projeto com controllers, a lista e o líder | Atividade prática guiada |
| AT05 — A API da oficina nasce: a rota dos equipamentos, o GitHub e a execução no segundo computador | Desafio profissional |
| AT06 — As partidas: um segundo controller no projeto do campeonato | Atividade complementar (alunos avançados) |
| AT07 — Complete o controller: a AT04 com linhas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_019.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_019.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_019.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_019.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_do_Quadro_AT03.pdf` (um por dupla), a pasta `Codigo_Fonte/`, `Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT05 | Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | p. 48 |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | p. 48 |
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | p. 48 |
| BE-CS01 | Demonstrar autogestão | p. 49 |

**Conhecimentos:** 7.4 Criação de projetos utilizando framework; 2.2.1 Recursos; 2.2.2 Semântica da URL REST; 1.4.2 Recursos e interfaces.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_019.md`
- `Atividades/Atividades_Aula_019.pdf`
- `Atividades/Kit_do_Quadro_AT03.pdf`
- `Avaliacao/Acompanhamento_SA4.md`
- `Avaliacao/Acompanhamento_SA4.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_019.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_019.pdf`
- `Codigo_Fonte/AT04_ParaCopiar/Time.cs`
- `Codigo_Fonte/AT04_ParaCopiar/Times.txt`
- `Codigo_Fonte/AT05_ParaCopiar/Equipamentos.txt`
- `Codigo_Fonte/AT05_ParaCopiar/QUADRO.md`
- `Codigo_Fonte/AT05_ParaCopiar/README.md`
- `Codigo_Fonte/AT05_ParaCopiar/ROTAS.md`
- `Codigo_Fonte/AT07_CompleteOController/AT07_CompleteOController.csproj`
- `Codigo_Fonte/AT07_CompleteOController/AT07_CompleteOController.http`
- `Codigo_Fonte/AT07_CompleteOController/Controllers/TimesController.cs`
- `Codigo_Fonte/AT07_CompleteOController/Modelos/Time.cs`
- `Codigo_Fonte/AT07_CompleteOController/Program.cs`
- `Codigo_Fonte/AT07_CompleteOController/Properties/launchSettings.json`
- `Codigo_Fonte/AT07_CompleteOController/appsettings.Development.json`
- `Codigo_Fonte/AT07_CompleteOController/appsettings.json`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Controllers/JogosController.cs`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Exemplo_ApiDeJogos.csproj`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Exemplo_ApiDeJogos.http`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Modelos/Jogo.cs`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Program.cs`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Properties/launchSettings.json`
- `Codigo_Fonte/Exemplo_ApiDeJogos/appsettings.Development.json`
- `Codigo_Fonte/Exemplo_ApiDeJogos/appsettings.json`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/ApiDoCampeonato.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/ApiDoCampeonato.http`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/Controllers/TimesController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/Modelos/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDoCampeonato/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/ApiDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/ApiDaOficina.http`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/Modelos/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/QUADRO.md`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/README.md`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/ROTAS.md`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_ApiDaOficina/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/ApiDoCampeonato.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/ApiDoCampeonato.http`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Controllers/PartidasController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Controllers/TimesController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Modelos/Partida.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Modelos/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDoCampeonato_com_partidas/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/AT07_CompleteOController.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/AT07_CompleteOController.http`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Controllers/TimesController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Modelos/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/appsettings.json`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_019.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_019.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/ApiDoCampeonato.csproj`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/ApiDoCampeonato.http`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/Controllers/WeatherForecastController.cs`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/Program.cs`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/Properties/launchSettings.json`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/WeatherForecast.cs`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/appsettings.Development.json`
- `Material_do_Docente/Plano_B/ApiDoCampeonato/appsettings.json`
- `Material_do_Docente/Plano_B/LEIA-ME.md`
- `Material_do_Docente/Plano_B/LEIA-ME.pdf`
- `Material_do_Docente/img/kit_cartoes.png`
- `Material_do_Docente/img/kit_titulos.png`
- `Material_do_Docente/img/nav_equipamentos.png`
- `Material_do_Docente/img/nav_lider.png`
- `Material_do_Docente/img/nav_partidas.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/combinado.png`
- `img/controller_por_partes.png`
- `img/do_pedido_ao_metodo.png`
- `img/endereco_montado.png`
- `img/etapas_da_sa4.png`
- `img/janela_do_servidor.png`
- `img/linha_da_tabela.png`
- `img/nav_jogos.png`
- `img/nav_previsao.png`
- `img/nav_times.png`
- `img/pastas.png`
- `img/projeto_da_dupla.png`
- `img/quadro.png`
- `img/uma_coisa_um_controller.png`
- `img/vs_criar_modelo.png`
- `img/vs_criar_nome.png`
- `img/vs_criar_opcoes.png`

</details>
