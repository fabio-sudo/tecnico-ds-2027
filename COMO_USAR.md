# Como usar este repositório

[← Início do repositório](README.md)

Você pode usar tudo pelo site do GitHub, sem instalar nada, ou manter uma cópia no computador com o Git.

## Pelo site, sem instalar nada

| Para | Faça assim |
|---|---|
| Achar a aula | Na página inicial, abra a **Trilha de Lógica** e escolha a aula |
| Ler o Guia do Docente | Clique no link: ele abre na própria página, com as telas |
| Baixar um arquivo | Abra o arquivo e clique em **Download raw file** (a seta para baixo). Os slides `.pptx` não aparecem no site: baixe e abra no PowerPoint |
| Baixar tudo | Na página inicial, botão **Code** > **Download ZIP**. Vem o ramo escolhido na página: `main` é o aprovado |

Extraia numa pasta de caminho curto, como `C:\Aulas`. Há arquivos com caminho de 200 caracteres, e o Windows pode recusar os que passam de 260 no total.

## Com o Git, no computador

| Para | Comando |
|---|---|
| Baixar pela primeira vez (pede o login do GitHub) | `git clone https://github.com/fabio-sudo/tecnico-ds-2027.git` |
| Trazer as novidades antes de preparar a aula | `git pull` |
| Ver a sequência das aprovações | `git log --oneline --graph --all` |
| Ver o material como estava numa aprovação | `git switch --detach LOG-A003` (para voltar: `git switch main`) |
| Ver o que entrou numa aula | `git log --oneline LOG-A008..LOG-A009` |
| Enviar o que foi feito neste computador | `git push --all` e depois `git push --tags` |

## A semana de uma aula

1. **Uma semana antes:** abra a página da aula e faça a parte "Uma semana antes" do Guia do Docente.
2. **Um dia antes:** teste os arquivos no computador do laboratório e copie para os alunos só o que a página indica em "O que entregar aos alunos".
3. **No dia:** siga o roteiro da página, com o guia aberto numa tela e os slides na outra.
4. **Depois:** faça o registro. As anotações com nome de aluno ficam nos sistemas da escola, **não neste repositório**.

## O que é aprovado e o que está em produção

O ramo `main` só tem material aprovado. Cada aula nova é feita num ramo próprio (`aula-010`, `back-end-aula-001`...). Na aprovação, o ramo é juntado ao `main` e a versão recebe uma marca, a tag. Assim, uma aula aprovada não muda sem aparecer no histórico.

| Ordem | Etapa | Tag | Situação |
|---|---|---|---|
| 1 | Entrega 1: análise dos documentos, matriz, cronogramas e Power BI | `entrega-1` | Aprovada em 15/12/2026 |
| 2 | Plano de ensino de Lógica v0.2 e as 4 situações de aprendizagem | `plano-LOG` | Aprovado em 15/12/2026 |
| 3 | Aula 1 v0.3 — Acolhimento, diagnóstico e algoritmos na indústria | `LOG-A001` | Aprovada em 17/12/2026 |
| 4 | Aula 2 v0.1 — Pseudocódigo e fluxograma do fechamento do turno | `LOG-A002` | Aprovada em 18/12/2026 |
| 5 | Aula 3 v0.1 — Do algoritmo ao programa: linguagens, .NET e Visual Studio | `LOG-A003` | Aprovada em 18/12/2026 |
| 6 | Aula 4 v0.1 — Variáveis, tipos e cálculos do turno — entrega da SA1 | `LOG-A004` | Aprovada em 22/12/2026 |
| 7 | Aula 5 v0.1 — Git local: versionando o trabalho; apresentação da SA2 | `LOG-A005` | Aprovada em 22/12/2026 |
| 8 | Aula 6 v0.1 — Decisões: if/else, operadores lógicos e tabela-verdade | `LOG-A006` | Aprovada em 22/12/2026 |
| 9 | Aula 7 v0.1 — Decisões encadeadas, teste de mesa e depuração | `LOG-A007` | Aprovada em 22/12/2026 |
| 10 | Aula 8 v0.1 — Entrega da SA2: classificador da P-07 | `LOG-A008` | Aprovada em 22/12/2026 |
| 11 | Aula 9 v0.1 — Projeto Monitor de Turno: planejamento e laço while | `LOG-A009` | Aprovada em 22/12/2026 |
| 12 | Aula 10 v0.1 — Laço for, contadores e acumuladores — Etapa 1 | `LOG-A010` | Aprovada em 23/12/2026 |
| 13 | Aula 11 v0.1 — Vetores: as leituras do turno | `LOG-A011` | Aprovada em 23/12/2026 |
| 14 | Aula 12 v0.1 — Matrizes: máquinas × horas — Etapa 2 | `LOG-A012` | Aprovada em 24/12/2026 |
| 15 | Aula 13 v0.1 — Lendo o arquivo do coletor (CSV) e gerenciando dependências | `LOG-A013` | Aprovada em 24/12/2026 |
| 16 | Aula 14 v0.1 — Gerando o relatório e limpando o código — Etapa 3 | `LOG-A014` | Aprovada em 24/12/2026 |
| 17 | Aula 15 v0.1 — Versionamento em nuvem: publicando no GitHub | `LOG-A015` | Aprovada em 24/12/2026 |
| 18 | Aula 16 v0.1 — Entrega e apresentação do Monitor de Turno — Etapa 4 | `LOG-A016` | Aprovada em 24/12/2026 |
| 19 | Aula 17 v0.1 — Estudo de caso: a semana perdida | `LOG-A017` | Aprovada em 24/12/2026 |
| 20 | Aula 18 v0.1 — Branches e pull requests com revisão de código | `LOG-A018` | Aprovada em 24/12/2026 |
| 21 | Aula 19 v0.1 — Conflitos: provocar, entender e resolver | `LOG-A019` | Aprovada em 24/12/2026 |
| 22 | Aula 20 v0.1 — Parecer técnico, recuperação e fechamento da UC | `LOG-A020` | Aprovada em 24/12/2026 |
| 23 | Plano de ensino de Programação Back-End v0.1 e as 6 situações de aprendizagem | `plano-BE` | Aprovado em 24/12/2026 |
| 24 | Back-End, Aula 1 v0.1 — Classes e objetos: dos vetores soltos à ficha da máquina | `BE-A001` | Aprovada em 25/12/2026 |
| 25 | Back-End, Aula 2 v0.1 — Métodos e construtor: o objeto que sabe fazer | `BE-A002` | Aprovada em 25/12/2026 |
| 26 | Back-End, Aula 3 v0.1 — Encapsulamento: o dado protegido | `BE-A003` | Aprovada em 25/12/2026 |
| 27 | Back-End, Aula 4 v0.1 — Enumerações e organização em pacotes: a ordem de serviço | `BE-A004` | Aprovada em 25/12/2026 |
| 28 | Back-End, Aula 5 v0.1 — Diagrama de classes no draw.io | `BE-A005` | Aprovada em 25/12/2026 |
| 29 | Back-End, Aula 6 v0.1 — Entrega da SA1: cadastro da oficina | `BE-A006` | Aprovada em 25/12/2026 |
| 30 | Back-End, Aula 7 v0.1 — Objetos que se juntam: composição, agregação e listas | `BE-A007` | Aprovada em 25/12/2026 |
| 31 | Back-End, Aula 8 v0.1 — Herança e classe abstrata: prensa e torno são equipamentos | `BE-A008` | Aprovada em 25/12/2026 |
| 32 | Back-End, Aula 9 v0.1 — Polimorfismo e interface: o mesmo pedido, respostas diferentes | `BE-A009` | Aprovada em 25/12/2026 |
| 33 | Back-End, Aula 10 v0.1 — Consultas na lista (LINQ), classe interna e tipo anônimo | `BE-A010` | Aprovada em 26/12/2026 |
| 34 | Back-End, Aula 11 v0.1 — JSON: salvar e carregar os objetos | `BE-A011` | Aprovada em 26/12/2026 |
| 35 | Back-End, Aula 12 v0.1 — Entrega da SA2, apresentação e recuperação do semestre | `BE-A012` | Aprovada em 26/12/2026 |
| 36 | Back-End, Aula 13 v0.1 — O que acontece quando o navegador pede uma página | `BE-A013` | Aprovada em 26/12/2026 |
| 37 | Back-End, Aula 14 v0.1 — Métodos HTTP e parâmetros: conversando com uma API pronta | `BE-A014` | Aprovada em 27/12/2026 |
| 38 | Back-End, Aula 15 v0.1 — Códigos de status, cabeçalhos e tipos de mídia | `BE-A015` | Aprovada em 27/12/2026 |
| 39 | Back-End, Aula 16 v0.1 — Web services: REST, JSON e XML | `BE-A016` | Aprovada em 27/12/2026 |
| 40 | Back-End, Aula 17 v0.1 — Framework na prática: o primeiro projeto ASP.NET Core | `BE-A017` | Aprovada em 27/12/2026 |
| 41 | Back-End, Aula 18 v0.1 — Entrega da SA3: parecer sobre o framework | `BE-A018` | Aprovada em 28/12/2026 |
| 42 | Back-End, Aula 19 v0.1 — Projeto da API: planejamento e primeira rota | `BE-A019` | Aprovada em 28/12/2026 |
| 43 | Back-End, Aula 20 v0.1 — GET: listar e buscar ordens | `BE-A020` | Aprovada em 28/12/2026 |
| 44 | Back-End, Aula 21 v0.1 — POST: abrir uma ordem com dados validados | ramo `back-end-aula-021` | Aguardando validação |

As etapas 1 a 7 foram gravadas em 22/12/2026, quando o repositório foi criado; a data de cada aprovação está na mensagem do commit.

## Quem pode entrar

O repositório é **privado**. Quem for convidado consegue ver e também **alterar** os arquivos, porque é assim que funciona um repositório de conta pessoal. Convide só docentes da equipe. **Não convide alunos:** aqui há gabaritos, avaliações e slides com respostas nas anotações.

## O que fica fora

- **PDFs oficiais do SENAI** (Plano de Curso e MSEP): ficam só no computador. O texto extraído para consulta está em `_fontes/extracao`.
- **Bibliotecas e testes** de `_fontes` (`node_modules` e `build`), que podem ser refeitos.
- **Três repositórios Git prontos da Aula 5**: o Git não guarda um repositório dentro de outro. Eles estão em ZIP na própria aula.
- **Arquivos temporários** do Office, do Windows e do Visual Studio.

A lista exata está no arquivo `.gitignore`.

## Observações

- Em outro computador, o painel do Power BI pede um ajuste: os parâmetros `CaminhoBase` e `CaminhoCronograma` apontam para as pastas do computador onde ele foi gerado.
- Os registros gerados por programa mudam junto com cada aula: base do Power BI, histórico e páginas da trilha.
