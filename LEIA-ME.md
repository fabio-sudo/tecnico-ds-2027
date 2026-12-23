# Técnico em Desenvolvimento de Sistemas 2027 — planejamento e material das aulas

Este repositório Git guarda o planejamento do curso e o material de cada aula, **na ordem do curso**: cada etapa aprovada é um commit com uma marca (tag). Ele fica no computador do docente, com uma cópia **privada** no GitHub: https://github.com/fabio-sudo/tecnico-ds-2027 (só entra quem o docente convidar).

Por onde começar:

- `Planejamento_Tecnico_DS/LEIA-ME.md`: a estrutura do planejamento;
- `Planejamento_Tecnico_DS/04_Unidades_Curriculares_AULAS/01_Logica_de_Programacao/LEIA-ME.md`: as aulas de LOG;
- `Planejamento_Tecnico_DS/09_Historico_de_Alteracoes/Historico_de_Alteracoes.md`: todas as alterações registradas.

## A sequência

| Ordem | Etapa | Tag | Situação |
|---|---|---|---|
| 1 | Entrega 1: estrutura, análise documental, matriz, cronogramas e Power BI | `entrega-1` | Aprovada pelo docente em 15/12/2026 |
| 2 | Plano de ensino de LOG v0.2 e as 4 situações de aprendizagem | `plano-LOG` | Aprovado pelo docente em 15/12/2026 |
| 3 | LOG-A001 v0.3 — Acolhimento, diagnóstico e algoritmos na indústria | `LOG-A001` | Aprovada em 17/12/2026 |
| 4 | LOG-A002 v0.1 — Pseudocódigo e fluxograma do fechamento do turno | `LOG-A002` | Aprovada em 18/12/2026 |
| 5 | LOG-A003 v0.1 — Do algoritmo ao programa: linguagens, .NET e Visual Studio | `LOG-A003` | Aprovada em 18/12/2026 |
| 6 | LOG-A004 v0.1 — Variáveis, tipos e cálculos do turno; entrega da SA1 | `LOG-A004` | Aprovada em 22/12/2026 |
| 7 | LOG-A005 v0.1 — Git local: versionando o trabalho; apresentação da SA2 | `LOG-A005` | Aprovada em 22/12/2026 |
| 8 | LOG-A006 v0.1 — Decisões: if/else, operadores lógicos e tabela-verdade | `LOG-A006` | Aprovada em 22/12/2026 |
| 9 | LOG-A007 v0.1 — Decisões encadeadas, teste de mesa e depuração | `LOG-A007` | Aprovada em 22/12/2026 |
| 10 | LOG-A008 v0.1 — Entrega da SA2: classificador da P-07 | `LOG-A008` | Aprovada em 22/12/2026 |
| 11 | LOG-A009 v0.1 — Projeto Monitor de Turno: planejamento e laço while | `LOG-A009` | Aprovada em 22/12/2026 |
| 12 | LOG-A010 — Laço for, contadores e acumuladores — Etapa 1 | ramo `aula-010` | A produzir |

As datas de aprovação são as do registro em `Historico_de_Alteracoes.md`. Os commits das etapas 1 a 7 foram feitos em 22/12/2026, quando o repositório foi criado, na ordem acima: as datas dos commits são as da criação, e a data de cada aprovação está na mensagem. A partir da etapa 8, cada aula é produzida no seu ramo (com os commits de cada parte do trabalho) e juntada ao `main` na aprovação.

## Os ramos

- `main`: **só o material aprovado**.
- `aula-010` (depois `aula-011`, e assim por diante): a aula em produção; o ramo aparece no GitHub quando a produção começa. O `aula-006` foi o primeiro. Quando o docente aprova a aula, o ramo é juntado ao `main` e a aprovação ganha a tag da aula (`LOG-A009`, `LOG-A010`...).

Assim, uma aula aprovada não muda sem aparecer no histórico.

## Como seguir pelo Git

No Terminal, nesta pasta:

| Para | Comando |
|---|---|
| Ver a sequência, com tags e ramos | `git log --oneline --graph --all` |
| Ver o que entrou numa etapa | `git show --stat LOG-A003` |
| Ver o material como estava numa aprovação | `git switch --detach LOG-A003` (para voltar: `git switch main`) |
| Ver o que mudou entre duas aulas | `git diff --stat LOG-A004 LOG-A005` |
| Ver a aula em produção | `git switch aula-010` |
| Ver os passos da produção de uma aula | `git log --oneline LOG-A008..LOG-A009` |

No Visual Studio, a janela de histórico do Git (a mesma mostrada aos alunos na Aula 5) mostra os mesmos commits e tags.

## No GitHub

| Para | Como |
|---|---|
| Baixar tudo em outro computador | `git clone https://github.com/fabio-sudo/tecnico-ds-2027.git` (pede o login do GitHub) |
| Baixar sem usar o Git | Na página do repositório, botão **Code** > **Download ZIP**. Vem o material do ramo escolhido na página: `main` é o aprovado |
| Pegar um arquivo só | Abra o arquivo na página e use o botão de baixar (**Download raw file**) |
| Trazer as novidades para outro computador | `git pull` |
| Enviar o que foi feito neste computador | `git push --all` e depois `git push --tags` |

Baixe numa pasta de caminho curto, como `C:\Aulas`: há arquivos com caminho de quase 200 caracteres, e o Windows pode recusar os que passam de 260 no total.

**Não convide alunos para este repositório:** ele tem os gabaritos, as avaliações, os planos de aula e os `Apresentacao.pptx` com as respostas nas anotações. O que cada aula entrega aos alunos está no `LEIA-ME.md` da pasta da aula, em "Distribuição aos alunos".

Em outro computador, o painel do Power BI pede um ajuste: os parâmetros `CaminhoBase` e `CaminhoCronograma` apontam para as pastas do computador onde ele foi gerado.

## O que fica fora do repositório

Está no arquivo `.gitignore`:

- `_fontes/node_modules` (bibliotecas do Node, reinstaláveis com `npm install`) e `_fontes/build` (testes e capturas de trabalho, que podem trazer dados desta máquina);
- os PDFs oficiais do SENAI (Plano de Curso e MSEP): continuam nas pastas, mas não entram no repositório. O texto deles, extraído para consulta dos scripts, está em `_fontes/extracao` (`plano_paginas.txt` e `msep_paginas.txt`): é mais um motivo para o repositório continuar privado;
- os três repositórios Git prontos da Aula 5 (`AT04_RepositorioDoColega`, `Exemplo_PlacarFutsal` e `TreinoGit_FichaJogador_concluido`): o Git não guarda um repositório dentro de outro. O `_fontes/codigo_a005.py` os recria iguais, com os mesmos commits;
- `_fontes/demo` (demonstração anterior ao briefing, que já é um repositório próprio) e os arquivos temporários do Office, do Windows e do Visual Studio.

## Observações

- Os registros que os scripts regeram a cada aula (base do Power BI, histórico de alterações, LEIA-ME de LOG, `proposta_log.py`, `gerar_powerbi.py`, `gerar_estrutura.py`) entraram no commit da Aula 5, no estado de 22/12/2026. Daqui para frente, eles mudam junto com cada aula.
- O Guia do draw.io entrou no commit da Aula 1 no estado de 22/12/2026, já com a seção 11, criada na Aula 2.
- Empresa, pessoas e dados das atividades são **fictícios**, criados para fins didáticos.
