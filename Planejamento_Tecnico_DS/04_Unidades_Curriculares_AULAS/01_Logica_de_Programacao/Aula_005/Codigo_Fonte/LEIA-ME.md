# Código-fonte — Aula 5

Projetos de console em C# (.NET 10). Hoje os comandos do Git são digitados no **Terminal**, dentro da pasta de cada projeto (Guia do Git, seção 1).

| Pasta | Para que serve | Tem repositório? |
|---|---|---|
| `TreinoGit_FichaJogador` | AT02 e AT06: a ficha do jogador, para o treino de Git. | **Não**: você faz o `git init` |
| `Exemplo_PlacarFutsal` | Exemplo resolvido: um repositório com 3 commits e boas mensagens (Material Teórico, seção 7). Explore com `git log` e `git log --oneline`. | Sim, 3 commits da Carla Mendes (fictícia) |
| `AT04_RepositorioDoColega` | AT04: o repositório do Bruno Lima (fictício), com 4 commits, um arquivo modificado sem commit e um arquivo não rastreado. | Sim, 4 commits |

**Copie a pasta inteira** para `LOG\Aula05` antes de usar. Nos repositórios prontos, a pasta escondida `.git` (o histórico) vai junto com a cópia. O projeto da SA1 (AT03) é o **seu**, em `LOG\Aula04\SA1_FechamentoTurno`.

**Autores e e-mails** dos repositórios prontos são fictícios. O domínio `example.com` é reservado para exemplos.

**Validação técnica:** os três projetos foram gerados e testados em 22/12/2026 com o Git 2.51.2 para Windows e o .NET SDK 10.0.100 (`_fontes/codigo_a005.py testar`): compilam e executam sem erros, e o `git log` e o `git status` dos repositórios prontos são os mostrados no material. Os repositórios usam `core.autocrlf=true` na configuração local, o padrão do Git para Windows, para que o `git status` fique igual em qualquer computador. A conferência no laboratório (versão do Git, idioma das mensagens e nome do ramo, `master` ou `main`) está pendente (PEN-05).

**Para o docente distribuir:** compacte a pasta `Codigo_Fonte` em um `.zip` ou copie-a inteira para a pasta da turma. Copiar só os arquivos visíveis deixa a pasta `.git` para trás, e os repositórios prontos chegam sem histórico.
