# Aula 17 — Framework na prática: o primeiro projeto ASP.NET Core

[← Aula 16](../Aula_016/README.md) · [Programação Back-End](../README.md) · [Aula 18 →](../Aula_018/README.md)

**Aprovada** · v0.1 · 27/12/2026 · BE-A017 · aula 5 de 6 da [SA3](../Situacoes_de_Aprendizagem/BE-SA3.md) (Qual framework a Horizonte deve adotar?)

## O que o aluno vai fazer

Ao final da aula, o aluno deverá:

- **explicar** o que é um *framework* e separar o que ele faz do que é trabalho de quem programa;
- **conferir** o ambiente antes de começar;
- **criar** e **ligar** um projeto ASP.NET Core e dizer o que faz cada uma das quatro linhas;
- **escrever** endereços que devolvem um texto e uma lista em JSON;
- **escolher**, **instalar** e **usar** um pacote, e achar onde o projeto anota isso;
- **dizer** a diferença entre biblioteca e *framework* com o próprio código;
- **fazer** tudo isso num projeto novo, sem ajuda;
- **comparar** três *frameworks* com os mesmos critérios e dar um voto provisório.

## Siga nesta ordem

| Passo | O que fazer | Abra |
|---|---|---|
| 1. Preparar | O que imprimir, copiar e testar | [Alguns dias antes](Material_do_Docente/Guia_do_Docente.md#alguns-dias-antes) · [Um dia antes](Material_do_Docente/Guia_do_Docente.md#um-dia-antes-num-computador-do-laboratório-pen-05) · [Para imprimir](Material_do_Docente/Guia_do_Docente.md#para-imprimir) · [No dia](Material_do_Docente/Guia_do_Docente.md#no-dia-antes-de-os-alunos-chegarem-10-min) |
| 2. Entregar aos alunos | Só os arquivos da lista "Para os alunos", abaixo | [O que pode ser entregue](#o-que-entregar-aos-alunos) |
| 3. Dar a aula | O roteiro abaixo, etapa por etapa, com os slides | [Guia do Docente, 5](Material_do_Docente/Guia_do_Docente.md#5-passo-a-passo-da-aula) · [Slides com anotações](Apresentacao.pptx) |
| 4. Registrar | O que recolher, contar e anotar para a próxima aula | [Guia do Docente, 6](Material_do_Docente/Guia_do_Docente.md#6-registro-depois-da-aula) · [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_017.md) |

## Roteiro da aula

| Etapa | Min | O que acontece | Passo a passo |
|---|---|---|---|
| E1 | 35 | O caminho de hoje e a dúvida da Aula 16 (5); AT01: conferir (12), comparar (12), conferência (6) | [abrir (slides 1 a 7)](Material_do_Docente/Guia_do_Docente.md#e1--as-três-fichas-na-mesa-35-min--slides-1-a-7) |
| E2 | 20 | O ginásio (4); AT02: montar (11), conferir (5) | [abrir (slides 8 a 11)](Material_do_Docente/Guia_do_Docente.md#e2--quem-cuida-disso-20-min--slides-8-a-11) |
| E3 | 45 | AT03: o docente mostra (5), criar e ligar (15), as quatro linhas (10), o meu endereço (10), conferência (5) | [abrir (slides 12 a 23)](Material_do_Docente/Guia_do_Docente.md#e3--o-primeiro-servidor-45-min--slides-12-a-23) |
| — | 15 | Intervalo, fora da carga horária | |
| E4 | 35 | AT04: abertura (5), a lista (10), o endereço (8), quem fez isso? (9), conferência (3) | [abrir (slides 25 a 30)](Material_do_Docente/Guia_do_Docente.md#e4--os-endereços-do-time-35-min--slides-25-a-30) |
| E5 | 30 | O antes (1); AT05: quatro perguntas (5), data (3), instalar (8), usar (7), conferência e demonstração (6) | [abrir (slides 31 a 40)](Material_do_Docente/Guia_do_Docente.md#e5--a-peça-de-fora-30-min--slides-31-a-40) |
| E6 | 45 | AT06: enunciado (3), sozinho (32), Git (5), conferência (5) | [abrir (slides 41 a 47)](Material_do_Docente/Guia_do_Docente.md#e6--do-zero-sem-ajuda-45-min--slides-41-a-47) |
| E7 | 15 | O palpite (2); preparar antes (3); onde estamos (2); a próxima aula (3); antes de sair (5) | [abrir (slides 48 a 53)](Material_do_Docente/Guia_do_Docente.md#e7--fechamento-15-min--slides-48-a-53) |

Soma: **225 minutos letivos**. O horário real da turma ainda depende da escola.

## Atividades

Enunciados no [caderno de atividades](Atividades/Atividades_Aula_017.md).

| Atividade | Tipo |
|---|---|
| AT01 — As três fichas na mesa: conferir as fontes da BE-NP2a, comparar três frameworks e dar um voto provisório | Atividade em dupla ou equipe |
| AT02 — Quem cuida disso? Doze cartões: o que já vem pronto e o que é com você | Atividade em dupla ou equipe |
| AT03 — O primeiro servidor: conferir o ambiente, criar o projeto, ligar e criar um endereço | Atividade prática guiada |
| AT04 — Os endereços do time: devolver uma lista em JSON e testar o que o framework faz sozinho | Atividade prática guiada |
| AT05 — A peça de fora: escolher, instalar e usar um pacote do NuGet | Atividade prática guiada |
| AT06 — Do zero, sem ajuda: um projeto web novo, com dois endereços e um pacote | Desafio profissional |
| AT07 — Uma linha, e ele entrega arquivos: a página do time no próprio servidor | Atividade complementar (alunos avançados) |
| AT08 — Complete o servidor: a AT04 com linhas para escolher | Atividade de apoio (alunos com dificuldades) |

## Arquivos principais

| Para o docente | Para os alunos |
|---|---|
| [Guia do Docente](Material_do_Docente/Guia_do_Docente.md) ([PDF](Material_do_Docente/Guia_do_Docente.pdf)) | [Material teórico (PDF)](Material_Teorico.pdf) |
| [Plano de aula](Plano_de_Aula.md) | [Caderno de atividades (PDF)](Atividades/Atividades_Aula_017.pdf) |
| [Slides com anotações (.pptx)](Apresentacao.pptx) | [Slides sem anotações (PDF)](Apresentacao.pdf) |
| [Gabarito](Material_do_Docente/Gabaritos/Gabarito_Aula_017.md) | [Código-fonte](Codigo_Fonte) |
| [Critérios e instrumentos](Avaliacao/Criterios_e_Instrumentos_Aula_017.md) | [Referências](Referencias.md) |

## O que entregar aos alunos

**Distribuição aos alunos:** `Atividades/Atividades_Aula_017.pdf` (as páginas de cada momento estão no Guia do Docente, seção 3), `Atividades/Kit_Quem_Cuida_Disso_AT02.pdf` (um por grupo), a pasta `Codigo_Fonte/`, `Material_Teorico.pdf` (no intervalo, depois da AT03, porque explica as quatro linhas), `Apresentacao.pdf` (só os slides, depois da aula) e `Referencias.md`. São do docente: `Plano_de_Aula.md`, `Apresentacao.pptx` (as anotações trazem respostas), `Avaliacao/` e `Material_do_Docente/`; os gabaritos (`Material_do_Docente/Gabaritos/`) não acompanham o material do aluno.

## Base no Plano de Curso

| Capacidade | Texto oficial | Página |
|---|---|---|
| BE-CT05 | Preparar o ambiente necessário ao desenvolvimento back-end para a plataforma web | p. 48 |
| BE-CT08 | Definir os frameworks a serem utilizados no desenvolvimento da aplicação web | p. 48 |

**Conhecimentos:** 7 Frameworks; 7.1 Definição; 7.3 Instalação e configuração; 7.4 Criação de projetos utilizando framework; 1.4 Ambiente de desenvolvimento; 1.4.1 Instalação e configuração; 1.4.2 Recursos e interfaces; 1.4.3 Gerenciamento de dependências.

<details>
<summary>Todos os arquivos desta aula</summary>

- `Apresentacao.pdf`
- `Apresentacao.pptx`
- `Atividades/Atividades_Aula_017.md`
- `Atividades/Atividades_Aula_017.pdf`
- `Atividades/Kit_Quem_Cuida_Disso_AT02.pdf`
- `Avaliacao/Criterios_e_Instrumentos_Aula_017.md`
- `Avaliacao/Criterios_e_Instrumentos_Aula_017.pdf`
- `Codigo_Fonte/AT04_ParaCopiar/Elenco.txt`
- `Codigo_Fonte/AT04_ParaCopiar/Jogador.cs`
- `Codigo_Fonte/AT07_ParaCopiar/wwwroot/escudo.png`
- `Codigo_Fonte/AT07_ParaCopiar/wwwroot/time.css`
- `Codigo_Fonte/AT07_ParaCopiar/wwwroot/time.html`
- `Codigo_Fonte/AT07_ParaCopiar/wwwroot/time.js`
- `Codigo_Fonte/AT08_CompleteOServidor/AT08_CompleteOServidor.csproj`
- `Codigo_Fonte/AT08_CompleteOServidor/Jogador.cs`
- `Codigo_Fonte/AT08_CompleteOServidor/Program.cs`
- `Codigo_Fonte/AT08_CompleteOServidor/Properties/launchSettings.json`
- `Codigo_Fonte/AT08_CompleteOServidor/appsettings.Development.json`
- `Codigo_Fonte/AT08_CompleteOServidor/appsettings.json`
- `Codigo_Fonte/LEIA-ME.md`
- `Material_Teorico.md`
- `Material_Teorico.pdf`
- `Material_do_Docente/Demonstracao_QuemChama/Demonstracao_QuemChama.csproj`
- `Material_do_Docente/Demonstracao_QuemChama/Program.cs`
- `Material_do_Docente/Demonstracao_QuemChama/Properties/launchSettings.json`
- `Material_do_Docente/Demonstracao_QuemChama/appsettings.Development.json`
- `Material_do_Docente/Demonstracao_QuemChama/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_MeuPrimeiroServidor/MeuPrimeiroServidor.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT03_MeuPrimeiroServidor/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT03_MeuPrimeiroServidor/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_MeuPrimeiroServidor/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT03_MeuPrimeiroServidor/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/MeuPrimeiroServidor.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT04_MeuPrimeiroServidor/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/MeuPrimeiroServidor.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT05_MeuPrimeiroServidor/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_exemplo_MeuJogoDeCorrida/MeuJogoDeCorrida.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT06_exemplo_MeuJogoDeCorrida/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT06_exemplo_MeuJogoDeCorrida/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_exemplo_MeuJogoDeCorrida/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT06_exemplo_MeuJogoDeCorrida/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/MeuPrimeiroServidor.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/appsettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/wwwroot/escudo.png`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/wwwroot/time.css`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/wwwroot/time.html`
- `Material_do_Docente/Gabaritos/Codigo/AT07_MeuPrimeiroServidor/wwwroot/time.js`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/AT08_CompleteOServidor.csproj`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/Jogador.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/Program.cs`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/Properties/launchSettings.json`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/appsettings.Development.json`
- `Material_do_Docente/Gabaritos/Codigo/AT08_CompleteOServidor_resolvido/appsettings.json`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_017.md`
- `Material_do_Docente/Gabaritos/Gabarito_Aula_017.pdf`
- `Material_do_Docente/Guia_do_Docente.md`
- `Material_do_Docente/Guia_do_Docente.pdf`
- `Material_do_Docente/Plano_B/LEIA-ME.md`
- `Material_do_Docente/Plano_B/MeuPrimeiroServidor/MeuPrimeiroServidor.csproj`
- `Material_do_Docente/Plano_B/MeuPrimeiroServidor/Program.cs`
- `Material_do_Docente/Plano_B/MeuPrimeiroServidor/Properties/launchSettings.json`
- `Material_do_Docente/Plano_B/MeuPrimeiroServidor/appsettings.Development.json`
- `Material_do_Docente/Plano_B/MeuPrimeiroServidor/appsettings.json`
- `Material_do_Docente/img/kit_cartoes.png`
- `Material_do_Docente/img/kit_tabuleiro.png`
- `Material_do_Docente/img/nav_com_pacote.png`
- `Material_do_Docente/img/nav_jogadores.png`
- `Material_do_Docente/img/nav_narrador.png`
- `Material_do_Docente/img/nav_time_html.png`
- `Material_do_Docente/img/quem_chama.png`
- `Material_do_Docente/img/tela_01_nao_existe.png`
- `Material_do_Docente/img/tela_02_lista_em_json.png`
- `Material_do_Docente/img/tela_03_metodo_errado.png`
- `Plano_de_Aula.md`
- `Plano_de_Aula.pdf`
- `Referencias.md`
- `Referencias.pdf`
- `img/cria_roda_instala.png`
- `img/do_pedido_a_resposta.png`
- `img/janela_do_servidor.png`
- `img/nav_hello.png`
- `img/nav_pistas.png`
- `img/nav_placar.png`
- `img/nav_sem_pacote.png`
- `img/nav_ultima_corrida.png`
- `img/quatro_linhas.png`
- `img/quem_chama_quem.png`
- `img/seis_aulas_sa3.png`
- `img/terminal_ambiente.png`
- `img/terminal_instalar.png`
- `img/terminal_lista.png`
- `img/um_pacote_vieram_dois.png`
- `img/vs_botao_executar.png`
- `img/vs_criar_modelo.png`
- `img/vs_criar_nome.png`
- `img/vs_criar_sem_https.png`
- `img/vs_pacote_no_csproj.png`
- `img/vs_quatro_linhas.png`

</details>
