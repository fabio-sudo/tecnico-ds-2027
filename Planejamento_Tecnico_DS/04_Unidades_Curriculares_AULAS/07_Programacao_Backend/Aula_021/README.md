# Aula 21 — POST: abrir uma ordem com dados validados

[← Aula 20](../Aula_020/README.md) · [Programação Back-End](../README.md)

**Aguardando validação** · v0.1 · 28/12/2026 · BE-A021 · aula 3 de 16 da [SA4](../Situacoes_de_Aprendizagem/BE-SA4.md) (API de ordens de serviço)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **separar** os dados que a pessoa informa dos que a API decide;
- **escrever** a classe que recebe só o que a pessoa informa (DTO);
- **escrever** o método que cria, guarda e responde 201 com o endereço do que nasceu;
- **explicar** por que a lista precisa ser uma só para todos os pedidos;
- **recusar** um dado que falta, com 400 e uma mensagem que diz o que fazer;
- **testar** a rota com pedidos certos e errados, e conferir se a lista mudou;
- **guardar** os pedidos com corpo no projeto;
- **encontrar** o que a validação ainda deixa passar e registrar no quadro.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) · [O Postman](Material_do_Docente/Guia_do_Docente.md#o-postman-sem-conta-um-pedido-com-corpo) · [As telas da Parte B: a lista que esquece](Material_do_Docente/Guia_do_Docente.md#as-telas-da-parte-b-a-lista-que-esquece) · [As telas da Parte C: a regra](Material_do_Docente/Guia_do_Docente.md#as-telas-da-parte-c-a-regra) · [Se alguém perguntar por que não receber o Jogador direto](Material_do_Docente/Guia_do_Docente.md#se-alguém-perguntar-por-que-não-receber-o-jogador-direto) · [O arquivo `.http`](Material_do_Docente/Guia_do_Docente.md#o-arquivo-http) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_021.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 15 | O caminho de hoje (1); a dúvida da Aula 20 (4); os filmes (4); o cartão (2); as duplas (4) | [abrir (slides 1 a 5)](Material_do_Docente/Guia_do_Docente.md#e1--retomada-15-min--slides-1-a-5) |
| E2 | 20 | AT01: sozinho (5), em dupla (8), a turma (7) | [abrir (slides 6 a 10)](Material_do_Docente/Guia_do_Docente.md#e2--o-personagem-20-min--slides-6-a-10) |
| E3 | 30 | AT02: explicação (5), rodada 1 (6), rodada 2 (11), a turma (8) | [abrir (slides 11 a 16)](Material_do_Docente/Guia_do_Docente.md#e3--o-balcão-30-min--slides-11-a-16) |
| E4 | 35 | AT03: o formulário e o método (20); a lista que esquece (15) | [abrir (slides 17 a 24)](Material_do_Docente/Guia_do_Docente.md#e4--a-inscrição-antes-do-intervalo-35-min--slides-17-a-24) |
| — | 15 | Intervalo, fora da carga horária | |
| E5 | 25 | AT03: a regra (15) e os pedidos no `.http` (10) | [abrir (slides 26 a 30)](Material_do_Docente/Guia_do_Docente.md#e5--a-regra-depois-do-intervalo-25-min--slides-26-a-30) |
| E6 | 60 | AT04: combinar (5), Parte A (22), Parte B (14), Parte C (13), Parte D (6) | [abrir (slides 31 a 37)](Material_do_Docente/Guia_do_Docente.md#e6--abrir-uma-ordem-60-min--slides-31-a-37) |
| E7 | 25 | AT05: trocar (2), testar (12), corrigir (8), conferir (3) | [abrir (slides 38 a 41)](Material_do_Docente/Guia_do_Docente.md#e7--tentar-enganar-25-min--slides-38-a-41) |
| E8 | 15 | O que já funciona (2); um "não" que ajuda (3); a próxima aula (2); antes de sair (8) | [abrir (slides 42 a 46)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-15-min--slides-42-a-46) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_021.md).

| Atividade | Tipo |
|---|---|
| AT01 — A tela do personagem: o que a pessoa escreve e o que o sistema decide | Atividade em dupla ou equipe |
| AT02 — O balcão de inscrições: oito pedidos em papel, 201, 400 e 415 | Atividade em dupla ou equipe |
| AT03 — A inscrição no campeonato: o formulário, o POST, a lista que esquece, a regra e os pedidos no arquivo .http | Atividade prática guiada |
| AT04 — Abrir uma ordem: a rota POST da oficina, com validação, em revezamento | Desafio profissional |
| AT05 — A outra dupla tenta enganar a API: oito pedidos, um bilhete e a correção | Atividade em dupla ou equipe |
| AT06 — Cadastrar uma máquina: outro POST, com a faixa do ano | Atividade complementar (alunos avançados) |
| AT07 — Complete o POST: o controller com linhas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_021.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_021.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_021.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_021.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_do_Balcao_AT02.pdf` (um por grupo de quatro), a pasta `Codigo_Fonte/`, `Material_Teorico.pdf` (no intervalo), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT12 | Desenvolver API (web services) para integração de dados entre plataformas | p. 48 |
| BE-CT06 | Definir os elementos de entrada, processamento e saída para a programação da aplicação web | p. 48 |

**Conhecimentos:** 3.2.2 POST; 3.3.2 Body parameters; 3.4.6 Content-Type; 3.4.7 application/json; 3.6.2 2XX - Códigos de sucesso; 3.6.4 4XX - Erros originados no cliente.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_021.md`
- `Atividades/Atividades_Aula_021.pdf`
- `Atividades/Kit_do_Balcao_AT02.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_021.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_021.pdf`
- `Codigo_Fonte/AT03_ApiDoCampeonato/ApiDoCampeonato.csproj`
- `Codigo_Fonte/AT03_ApiDoCampeonato/ApiDoCampeonato.http`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Controllers/JogadoresController.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Controllers/TimesController.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Modelos/Jogador.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Modelos/Time.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Program.cs`
- `Codigo_Fonte/AT03_ApiDoCampeonato/Properties/launchSettings.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/appsettings.Development.json`
- `Codigo_Fonte/AT03_ApiDoCampeonato/appsettings.json`
- `Codigo_Fonte/AT05_Testes/TesteDaOutraDupla.http`
- `Codigo_Fonte/AT07_CompleteOPost/AT07_CompleteOPost.csproj`
- `Codigo_Fonte/AT07_CompleteOPost/AT07_CompleteOPost.http`
- `Codigo_Fonte/AT07_CompleteOPost/Controllers/JogadoresController.cs`
- `Codigo_Fonte/AT07_CompleteOPost/Modelos/Jogador.cs`
- `Codigo_Fonte/AT07_CompleteOPost/Modelos/NovoJogador.cs`
- `Codigo_Fonte/AT07_CompleteOPost/Program.cs`
- `Codigo_Fonte/AT07_CompleteOPost/Properties/launchSettings.json`
- `Codigo_Fonte/AT07_CompleteOPost/appsettings.Development.json`
- `Codigo_Fonte/AT07_CompleteOPost/appsettings.json`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Controllers/JogosController.cs`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Exemplo_ApiDeJogos.csproj`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Exemplo_ApiDeJogos.http`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Modelos/Jogo.cs`
- `Codigo_Fonte/Exemplo_ApiDeJogos/Modelos/NovoJogo.cs`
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
- `Material_do_Docente/Gabaritos/Codigo/AT03_ApiDoCampeonato/Modelos/NovoJogador.cs`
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
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/NovaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/QUADRO.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/README.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/ROTAS.md`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_ApiDaOficina/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/ApiDaOficina.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/ApiDaOficina.http`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Controllers/OrdensController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Modelos/Equipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Modelos/NovaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Modelos/NovoEquipamento.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/QUADRO.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/README.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/ROTAS.md`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_ApiDaOficina_com_cadastro/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/AT07_CompleteOPost.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/AT07_CompleteOPost.http`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/Controllers/JogadoresController.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/Modelos/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/Modelos/NovoJogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_CompleteOPost_resolvido/appsettings.json`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_021.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_021.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/ApiDaOficina.csproj`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/ApiDaOficina.http`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Controllers/OrdensController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Modelos/Equipamento.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Modelos/OrdemDeServico.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Modelos/StatusDaOrdem.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Program.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/Properties/launchSettings.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/QUADRO.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/README.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/ROTAS.md`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/appsettings.Development.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_da_Aula20/appsettings.json`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/ApiDaOficina.csproj`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/ApiDaOficina.http`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Controllers/EquipamentosController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Controllers/OrdensController.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Modelos/Equipamento.cs`
- `Material_do_Docente/Plano_B/ApiDaOficina_depois_da_Parte_A/Modelos/NovaOrdem.cs`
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
- `Material_do_Docente/img/kit_cartoes.png`
- `Material_do_Docente/img/kit_conferencia.png`
- `Material_do_Docente/img/postman_201.png`
- `Material_do_Docente/img/postman_415.png`
- `Material_do_Docente/img/postman_chaves_vazias.png`
- `Material_do_Docente/img/postman_esperta.png`
- `Material_do_Docente/img/postman_o_7_sumiu.png`
- `Material_do_Docente/img/postman_ordem_16.png`
- `Material_do_Docente/img/postman_ordem_sem_problema.png`
- `Material_do_Docente/img/postman_prensa_99.png`
- `Material_do_Docente/img/postman_recebe_jogador.png`
- `Material_do_Docente/img/postman_sem_nome_400.png`
- `Material_do_Docente/img/postman_sem_nome_passou.png`
- `Material_do_Docente/img/postman_sem_virgula.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/certo_ou_errado.png`
- `img/codigos_de_hoje.png`
- `img/dois_cadernos.png`
- `img/formulario_e_ficha.png`
- `img/inscrever_por_partes.png`
- `img/personagem.png`
- `img/postman_location.png`
- `img/postman_post.png`
- `img/regra_por_partes.png`
- `img/resposta_201.png`
- `img/revezamento.png`

</details>
