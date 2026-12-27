# Aula 13 — O que acontece quando o navegador pede uma página

[← Aula 12](../Aula_012/README.md) · [Programação Back-End](../README.md) · [Aula 14 →](../Aula_014/README.md)

**Aprovada** · v0.1 · 26/12/2026 · BE-A013 · aula 1 de 6 da [SA3](../Situacoes_de_Aprendizagem/BE-SA3.md) (Qual framework a Horizonte deve adotar?)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** o caminho de um pedido, do endereço digitado até a página na tela, com os nomes certos;
- **encontrar** um pedido no F12 e dizer o endereço, o método e o código da resposta;
- **diferenciar** "o servidor respondeu que não tem" de "ninguém respondeu";
- **separar** o que é trabalho do navegador e o que é trabalho do servidor, com o porquê;
- **reconhecer** o que forma um ambiente de desenvolvimento web e como ele surgiu;
- **escrever**, em dupla, uma pergunta de pesquisa com critérios que nascem de fatos;
- **procurar** no material, na tela e com a turma antes de pedir a resposta.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Nas férias](Material_do_Docente/Guia_do_Docente.md#nas-férias-ou-na-semana-anterior) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_013.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 30 | O caminho de hoje (4); a devolutiva da SA2 (6); AT01, Parte A (5); AT02 (15) | [abrir (slides 1 a 10)](Material_do_Docente/Guia_do_Docente.md#e1--de-volta-30-min--slides-1-a-10) |
| E2 | 30 | AT03, na lanchonete: papéis (4), rodadas (16), de volta à web (8), os nomes certos (2) | [abrir (slides 11 a 17)](Material_do_Docente/Guia_do_Docente.md#e2--na-lanchonete-30-min--slides-11-a-17) |
| E3 | 55 | Um pedido de verdade (8); AT04 (42); conferência (5) | [abrir (slides 18 a 29)](Material_do_Docente/Guia_do_Docente.md#e3--os-dois-lados-55-min--slides-18-a-29) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 20 | A turma vira linha do tempo (10); o ambiente e as características (10) | [abrir (slides 31 a 36)](Material_do_Docente/Guia_do_Docente.md#e4--de-onde-isso-veio-20-min--slides-31-a-36) |
| E5 | 30 | AT05, a oficina no navegador: Parte A (10), Parte B (10), Parte C (6), os porquês (4) | [abrir (slides 37 a 41)](Material_do_Docente/Guia_do_Docente.md#e5--a-oficina-no-navegador-30-min--slides-37-a-41) |
| E6 | 15 | AT01, Parte B (10); correção (5) | [abrir (slides 42 e 43)](Material_do_Docente/Guia_do_Docente.md#e6--o-mapa-completo-15-min--slides-42-e-43) |
| E7 | 35 | O problema e a chuteira (5); AT06 (25); partilha (5) | [abrir (slides 44 a 50)](Material_do_Docente/Guia_do_Docente.md#e7--a-pergunta-da-pesquisa-35-min--slides-44-a-50) |
| E8 | 10 | Cinco perguntas (4); antes de sair (4); próxima aula (2) | [abrir (slides 51 a 53)](Material_do_Docente/Guia_do_Docente.md#e8--fechamento-10-min--slides-51-a-53) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_013.md).

| Atividade | Tipo |
|---|---|
| AT01 — O mapa do pedido: o palpite no começo da aula e o mapa completo no fim | Atividade individual |
| AT02 — O que ficou do primeiro semestre: seis questões diagnósticas, sem nota | Atividade individual |
| AT03 — Na lanchonete: cinco rodadas com cliente, garçom, cozinha e observador | Atividade em dupla ou equipe |
| AT04 — O site do campeonato por dentro: contar pedidos, ler o F12 e fazer quatro experiências | Atividade em dupla ou equipe |
| AT05 — A oficina no navegador: o trabalho do navegador e o do servidor | Atividade em dupla ou equipe |
| AT06 — A pergunta da pesquisa: fatos, critérios, pergunta e fontes (abre o parecer da SA3) | Desafio profissional |
| AT07 — A resposta por escrito: o mesmo pedido, feito com o curl | Atividade complementar (alunos avançados) |
| AT08 — A AT04 com pistas: respostas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_013.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_013.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_013.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_013.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_da_Lanchonete_AT03.pdf`, as pastas `Codigo_Fonte/AT04_SiteDoCampeonato` e `Codigo_Fonte/AT05_OficinaNaWeb`, `Material_Teorico.pdf` (depois da AT03, porque traz as respostas dela), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. A devolutiva da SA2 é entregue preenchida, só à própria pessoa. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), o restante de `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT04 | Identificar as características de programação back-end em ambiente web | p. 48 |
| BE-CS04 | Demonstrar autonomia | p. 49 |

**Conhecimentos:** 1 Ambiente de desenvolvimento web; 1.1 Definição; 1.2 Histórico; 1.3 Características; 3 Protocolo HTTP; 3.1 Definição.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_013.md`
- `Atividades/Atividades_Aula_013.pdf`
- `Atividades/Kit_da_Lanchonete_AT03.pdf`
- `Atividades/img/mapa_em_branco.png`
- `Atividades/img/tela_01_rede.png`
- `Atividades/img/tela_02_cabecalhos.png`
- `Atividades/img/tela_03_elementos.png`
- `Atividades/img/tela_04_oficina.png`
- `Avaliacao/Criterios_e_Instrumentos_Aula_013.md`
- `Avaliacao/Devolutiva_Individual_SA2.md`
- `Avaliacao/Devolutiva_Individual_SA2.pdf`
- `Codigo_Fonte/AT04_SiteDoCampeonato/AT04_SiteDoCampeonato.csproj`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Jogos/ArquivoDeJogos.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Jogos/Jogo.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Paginas/Aviso.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Paginas/PaginaDoCampeonato.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Paginas/Texto.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Program.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Properties/launchSettings.json`
- `Codigo_Fonte/AT04_SiteDoCampeonato/Servidor/ListaDePedidos.cs`
- `Codigo_Fonte/AT04_SiteDoCampeonato/jogos.json`
- `Codigo_Fonte/AT04_SiteDoCampeonato/wwwroot/escudos/azul.svg`
- `Codigo_Fonte/AT04_SiteDoCampeonato/wwwroot/escudos/laranja.svg`
- `Codigo_Fonte/AT04_SiteDoCampeonato/wwwroot/escudos/roxo.svg`
- `Codigo_Fonte/AT04_SiteDoCampeonato/wwwroot/escudos/verde.svg`
- `Codigo_Fonte/AT04_SiteDoCampeonato/wwwroot/estilo.css`
- `Codigo_Fonte/AT05_OficinaNaWeb/AT05_OficinaNaWeb.csproj`
- `Codigo_Fonte/AT05_OficinaNaWeb/Ordens/ArquivoDeOrdens.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Ordens/Ordem.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Ordens/Servico.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Paginas/Aviso.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Paginas/PaginaDaOficina.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Paginas/Texto.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Program.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/Properties/launchSettings.json`
- `Codigo_Fonte/AT05_OficinaNaWeb/Servidor/ListaDePedidos.cs`
- `Codigo_Fonte/AT05_OficinaNaWeb/ordens.json`
- `Codigo_Fonte/AT05_OficinaNaWeb/wwwroot/engrenagem.svg`
- `Codigo_Fonte/AT05_OficinaNaWeb/wwwroot/estilo.css`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Cartoes_da_Linha_do_Tempo.pdf`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_013.md`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/img/kit_da_lanchonete.png`
- `Material_do_Docente/img/tela_03_seis_pedidos.png`
- `Material_do_Docente/img/tela_04_resposta.png`
- `Material_do_Docente/img/tela_05_nao_existe.png`
- `Material_do_Docente/img/tela_06_nove_a_um.png`
- `Material_do_Docente/img/tela_07_desligado.png`
- `Material_do_Docente/img/tela_08_pagina_do_navegador.png`
- `Material_do_Docente/img/tela_09_seis_de_perto.png`
- `Material_do_Docente/img/tela_10_cabecalhos_de_perto.png`
- `Plano_de_Aula.md`
- `Referencias.md`
- `img/boa_pergunta.png`
- `img/caminho_do_pedido.png`
- `img/copia_e_verdade.png`
- `img/dois_formatos.png`
- `img/janela_do_servidor.png`
- `img/lanchonete.png`
- `img/linha_do_tempo.png`
- `img/oficina_no_navegador.png`
- `img/oficina_ordem_111.png`
- `img/pagina_do_campeonato.png`
- `img/partes_do_endereco.png`
- `img/quem_respondeu.png`
- `img/seis_aulas_sa3.png`
- `img/tela_seis_pedidos.png`
- `img/varios_pedidos.png`

</details>
