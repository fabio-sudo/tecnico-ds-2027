# Referências — Aula 11 (LOG-A011)

Endereços eletrônicos conferidos em **23/12/2026**.

- As páginas do Microsoft Learn podem acrescentar um complemento ao endereço (`?view=visualstudio` ou `?view=net-11.0`); aqui está o endereço sem esse complemento.
- Nas páginas da Microsoft em português, o vetor (*array*) aparece com o nome "matriz".
- Os livros são as referências do Plano de Curso (p. 31). A disponibilidade na biblioteca da escola ainda precisa ser verificada (PEN-12).
- A Metalúrgica Horizonte, a prensa P-07, o time, os jogadores e as leituras são **fictícios** (LOG-SA3, seção 9).

## Documentos SENAI

| Referência | Assunto relacionado nesta aula |
|---|---|
| SENAI-SP. *Plano de Curso Técnico em Desenvolvimento de Sistemas*. 2023. Documento institucional. | Função F1 (p. 13); padrão de desempenho 1.2.3 (p. 14); Educação para o Trabalho e acessibilidade (p. 28); capacidades LOG-CB03, CB04, CB06 e CB08 (p. 29); capacidades LOG-CB10, CB14 e CS04 e conhecimentos 3.5.1 e 3.6 (p. 30); ambientes (p. 30-31); referências (p. 31). |
| SENAI. Departamento Nacional. *Metodologia SENAI de Educação Profissional*. Brasília: SENAI/DN, 2019. Documento institucional. | Projeto (p. 118); estratégias de ensino (p. 121); gameficação (p. 123); funções da avaliação (p. 125); ficha de observação (p. 127), portfólio (p. 128) e autoavaliação (p. 129); critérios dicotômicos e graduais (p. 129-133); elementos do plano de aula (p. 143); mediação (p. 152); feedback e recuperação (p. 157-158). |
| Situação de aprendizagem LOG-SA3 desta UC. | Contexto, desafio, etapas, critérios, instrumentos, evidências e recuperação (`../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 9 a 18). |
| Situação de aprendizagem LOG-SA2 desta UC. | A regra fictícia de ATENÇÃO da P-07 (`../Situacoes_de_Aprendizagem/LOG-SA2.md`, seção 9). |
| Plano de Ensino de LOG desta UC. | Linhas LOG-A011 e LOG-A012 (`../Plano_de_Ensino/Plano_de_Ensino_LOG.md`). |

## Livros indicados no Plano de Curso (PC p. 31)

| Referência | Tipo | Assunto relacionado |
|---|---|---|
| PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. | Básica | Vetores |
| MANZANO, J. A. N. G.; OLIVEIRA, J. F. *Algoritmos: lógica para desenvolvimento de programação de computadores*. São Paulo: Érica, 2011. | Complementar | Vetores e laços de repetição |

Os capítulos e as páginas exatas não foram indicados porque os exemplares ainda não foram consultados (PEN-12).

## C# e Visual Studio (Microsoft Learn, em português)

| Referência | Endereço eletrônico | Acesso | Assunto relacionado |
|---|---|---|---|
| *O tipo de referência de matriz* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/arrays | 23/12/2026 | Criar o vetor e os valores iniciais (Material Teórico, seções 3 e 5). Hoje, leia só a parte da matriz de uma dimensão |
| *Armazenar e iterar por meio de sequências de dados usando matrizes* (treinamento) | https://learn.microsoft.com/pt-br/training/modules/csharp-arrays/ | 23/12/2026 | Exercícios de vetor, para quem quiser treinar mais. Usa também o `foreach`, que não é da nossa aula |
| *Propriedade Array.Length* | https://learn.microsoft.com/pt-br/dotnet/api/system.array.length | 23/12/2026 | O tamanho do vetor (seção 6) |
| *Instruções de iteração: for, foreach, do e while* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/statements/iteration-statements | 23/12/2026 | O `for` que percorre o vetor (seção 6) |
| *Acesso a membro e expressões* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/member-access-operators | 23/12/2026 | Os colchetes `[ ]` (seção 4) |
| *Operador new* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/new-operator | 23/12/2026 | `new int[4]` (seção 5) |
| *Valores padrão de tipos integrados* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/default-values | 23/12/2026 | Por que o vetor de números começa com 0 (seção 5) |
| *Operadores de comparação* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/comparison-operators | 23/12/2026 | `<` e `<=`, `>` e `>=` (seções 6 a 9) |
| *Operadores lógicos boolianos* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/boolean-logical-operators | 23/12/2026 | O `\|\|` nas recusas (AT03 e AT05) |
| *Classe IndexOutOfRangeException* | https://learn.microsoft.com/pt-br/dotnet/api/system.indexoutofrangeexception | 23/12/2026 | A posição que não existe (seção 10) |
| *Inspecionar e interromper exceções ao depurar* | https://learn.microsoft.com/pt-br/visualstudio/debugger/exception-helper | 23/12/2026 | A janela da exceção no Visual Studio (seção 10) |
| *Inspecionar variáveis* (Automáticos e Locais) | https://learn.microsoft.com/pt-br/visualstudio/debugger/autos-and-locals-windows | 23/12/2026 | O valor de `i` e o vetor na janela Locais |
| *Cadeias de caracteres de formato numérico padrão* | https://learn.microsoft.com/pt-br/dotnet/standard/base-types/standard-numeric-format-strings | 23/12/2026 | `:F1` |

## Git

| Referência | Endereço eletrônico | Acesso | Assunto relacionado |
|---|---|---|---|
| *git-status*, documentação | https://git-scm.com/docs/git-status/pt_BR | 23/12/2026 | Ver o arquivo modificado (AT05, Partes A e E) |
| *git-commit*, documentação | https://git-scm.com/docs/git-commit/pt_BR | 23/12/2026 | O commit de hoje (AT05, Parte E) |
| *git-log*, documentação | https://git-scm.com/docs/git-log/pt_BR | 23/12/2026 | Os 3 commits (AT05, Parte E) |

## Ferramentas desta UC

| Referência | Endereço | Assunto relacionado |
|---|---|---|
| Guia do Visual Studio desta UC. | `../Ferramentas/Guia_Visual_Studio.md` | Seções 10 (abrir um projeto pronto), 14 (o depurador) e 16 (a posição que não existe) |
| Guia do Git desta UC. | `../Ferramentas/Guia_Git.md` | Seção 20 (o commit que fecha uma etapa): os comandos são os mesmos |
| Guia do draw.io desta UC. | `../Ferramentas/Guia_drawio.md` | Seção 14 (a seta que volta), para ler o fluxograma do exemplo |
