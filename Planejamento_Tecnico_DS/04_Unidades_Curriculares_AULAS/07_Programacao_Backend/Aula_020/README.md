# Aula 20 — GET: listar e buscar ordens

[← Aula 19](../Aula_019/README.md) · [Programação Back-End](../README.md) · [Aula 21 →](../Aula_021/README.md)

**Aprovada** · v0.1 · 28/12/2026 · BE-A020 · aula 2 de 16 da [SA4](../Situacoes_de_Aprendizagem/BE-SA4.md) (API de ordens de serviço)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **escolher** entre pedir uma coisa pelo número e pedir algumas por um filtro;
- **decidir** quando a resposta é 404 e quando é 200 com lista vazia;
- **escrever** o método que procura uma pelo número e responde 404 quando não acha;
- **escrever** o filtro, que pode vir ou não no endereço;
- **seguir** um pedido, linha por linha, do endereço até o código da resposta;
- **testar** a rota com pedidos certos e com pedidos errados, no Postman;
- **guardar** os pedidos no projeto, com o que se espera de cada um;
- **conferir** a API de outra dupla pelo combinado e escrever um retorno que ajuda.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) · [O Postman](Material_do_Docente/Guia_do_Docente.md#o-postman-sem-conta) · [As duas telas de quem errou](Material_do_Docente/Guia_do_Docente.md#as-duas-telas-de-quem-errou) · [O arquivo `.http`](Material_do_Docente/Guia_do_Docente.md#o-arquivo-http) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_020.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | O caminho de hoje (1); a dúvida da Aula 19 (4); só os tornos (4); os cartões (3); as duplas (3) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--retomada-15-min--slides-1-a-5) |
| E2 | 20 | AT01: sozinho (5), em dupla (8), a turma (7) | [abrir (slides 6 a 10)](Material_do_Docente/Guia_do_Docente.md#e2--o-álbum-20-min--slides-6-a-10) |
| E3 | 30 | AT02: as peças novas (8), montar (9), o caminho (8), a turma (5) | [abrir (slides 11 a 17)](Material_do_Docente/Guia_do_Docente.md#e3--o-quebra-cabeça-30-min--slides-11-a-17) |
| E4 | 30 | AT03: a lista (12) e a busca de um (18) | [abrir (slides 18 a 24)](Material_do_Docente/Guia_do_Docente.md#e4--os-jogadores-antes-do-intervalo-30-min--slides-18-a-24) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | AT03: o filtro (15) e os pedidos no `.http` (10) | [abrir (slides 26 a 32)](Material_do_Docente/Guia_do_Docente.md#e5--o-filtro-depois-do-intervalo-25-min--slides-26-a-32) |
| E6 | 65 | AT04: combinar (5), Parte A (24), Parte B (16), Parte C (14), Parte D (6) | [abrir (slides 33 a 41)](Material_do_Docente/Guia_do_Docente.md#e6--as-ordens-da-oficina-65-min--slides-33-a-41) |
| E7 | 25 | AT05: trocar (2), testar (12), corrigir (8), conferir (3) | [abrir (slides 42 a 45)](Material_do_Docente/Guia_do_Docente.md#e7--a-outra-dupla-testa-25-min--slides-42-a-45) |
| E8 | 15 | O que já funciona (2); um "não achei" bem dito (3); a próxima aula (2); antes de sair (8) | [abrir (slides 46 a 50)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-15-min--slides-46-a-50) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_020.md).

| Atividade | Tipo |
|---|---|
| AT01 — O álbum de figurinhas: pedir uma ou pedir algumas, 404 ou lista vazia | Atividade em dupla ou equipe |
| AT02 — O quebra-cabeça do método: seis tiras em ordem e o caminho de três pedidos | Atividade em dupla ou equipe |
| AT03 — Os jogadores do campeonato: a lista, a busca de um, o filtro e os pedidos no arquivo .http | Atividade prática guiada |
| AT04 — As ordens da oficina: listar, buscar e filtrar, em revezamento, com a tabela de rotas | Desafio profissional |
| AT05 — A outra dupla testa: oito pedidos pelo combinado, um bilhete e a correção | Atividade em dupla ou equipe |
| AT06 — Só os tornos: filtro e busca nos equipamentos | Atividade complementar (alunos avançados) |
| AT07 — Complete o controller: a busca e o filtro com linhas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_020.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_020.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_020.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_020.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_do_Metodo_AT02.pdf` (um por dupla), a pasta `Codigo_Fonte/`, `Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | p. 48 |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | p. 48 |

**Conhecimentos:** 3.2.1 GET; 3.3.1 Query parameters; 3.6.2 2XX - Códigos de sucesso; 3.6.4 4XX - Erros originados no cliente.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_020.md`
- `Atividades/Atividades_Aula_020.pdf`
- `Atividades/Kit_do_Metodo_AT02.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_020.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_020.pdf`
- `Codigo_Fonte/AT03_ApiDoCampeonato/ApiDoCampeonato.csproj`
- `Codigo_Fonte/AT03_ApiDoCampeonato/ApiDoCampeonato.http`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Controllers/TimesController.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Modelos/Time.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Program.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Properties/launchSettings.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/appsettings.Development.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/appsettings.json`
- `Codigo_Fonte/AT03_ParaCopiar/Jogador.cs`
- `Codigo_Fonte/AT03_ParaCopiar/Jogadores.txt`
- `Codigo_Fonte/AT04_ParaCopiar/OrdemDeServico.cs`
- `Codigo_Fonte/AT04_ParaCopiar/Ordens.txt`
- `Codigo_Fonte/AT04_ParaCopiar/StatusDaOrdem.cs`
- `Codigo_Fonte/AT07_CompleteOController/AT07_CompleteOController.csproj`
- `Codigo_Fonte/AT07_CompleteOController/AT07_CompleteOController.http`
- `Codigo_Fonte/AT07_CompleteOController/Controllers/JogadoresController.cs`
- `Codigo_Fonte/AT07_CompleteOController/Modelos/Jogador.cs`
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
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/ApiDoCampeonato.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/ApiDoCampeonato.http`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Controllers/JogadoresController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Controllers/TimesController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Modelos/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Modelos/Time.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/ApiDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/ApiDaOficina.http`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Controllers/OrdensController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/QUADRO.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/README.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/ROTAS.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/ApiDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/ApiDaOficina.http`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Controllers/OrdensController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Modelos/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/QUADRO.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/README.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/ROTAS.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_tornos/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/AT07_CompleteOController.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/AT07_CompleteOController.http`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Controllers/JogadoresController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Modelos/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOController_resolvido/appsettings.json`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_020.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_020.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/ApiDaOficina.csproj`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/ApiDaOficina.http`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/Modelos/Equipamento.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/Program.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/Properties/launchSettings.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/QUADRO.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/README.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/ROTAS.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/appsettings.Development.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula19/appsettings.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/ApiDaOficina.csproj`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/ApiDaOficina.http`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Controllers/OrdensController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Modelos/Equipamento.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Program.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Properties/launchSettings.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/QUADRO.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/README.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/ROTAS.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/appsettings.Development.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/appsettings.json`
- `Material_do_Docente/Plano_B/LEIA-ME.md`
- `Material_do_Docente/Plano_B/LEIA-ME.pdf`
- `Material_do_Docente/img/kit_tabuleiro.png`
- `Material_do_Docente/img/kit_tiras.png`
- `Material_do_Docente/img/postman_abc.png`
- `Material_do_Docente/img/postman_abertas.png`
- `Material_do_Docente/img/postman_banana.png`
- `Material_do_Docente/img/postman_do_amarelo.png`
- `Material_do_Docente/img/postman_do_azul.png`
- `Material_do_Docente/img/postman_endereco_errado.png`
- `Material_do_Docente/img/postman_first.png`
- `Material_do_Docente/img/postman_o_3.png`
- `Material_do_Docente/img/postman_o_99.png`
- `Material_do_Docente/img/postman_ordem_12.png`
- `Material_do_Docente/img/postman_sem_o_if.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/album.png`
- `img/buscar_por_partes.png`
- `img/codigos_de_hoje.png`
- `img/do_endereco_ao_metodo.png`
- `img/dois_404.png`
- `img/dois_caminhos.png`
- `img/interrogacao.png`
- `img/listar_por_partes.png`
- `img/postman_todos.png`
- `img/revezamento.png`
- `img/uma_ou_algumas.png`

</details>
