# Referências — Aula 12 (LOG-A012)

Endereços eletrônicos conferidos em **23/12/2026**.

- As páginas do Microsoft Learn podem acrescentar um complemento ao endereço (`?view=visualstudio` ou `?view=net-11.0`); aqui está o endereço sem esse complemento.
- Nas páginas da Microsoft em português, a nossa matriz aparece como "matriz multidimensional", e o vetor, como "matriz unidimensional".
- Os livros são as referências do Plano de Curso (p. 31). A disponibilidade na biblioteca da escola ainda precisa ser verificada (PEN-12).
- A Metalúrgica Horizonte, as prensas P-03, P-07 e P-09, as turmas, as pessoas e as leituras são **fictícias** (LOG-SA3, seção 9).

## Documentos SENAI

| Referência | Assunto relacionado nesta aula |
|---|---|
| SENAI-SP. *Plano de Curso Técnico em Desenvolvimento de Sistemas*. 2023. Documento institucional. | Função F1 (p. 13); padrão de desempenho 1.2.3 (p. 14); Educação para o Trabalho e acessibilidade (p. 28); capacidades LOG-CB03, CB06 e CB08 (p. 29); capacidades LOG-CB10, CB12, CB14 e CS04 e conhecimentos 3.6 e 3.7 (p. 30); ambientes (p. 30-31); referências (p. 31). |
| SENAI. Departamento Nacional. *Metodologia SENAI de Educação Profissional*. Brasília: SENAI/DN, 2019. Documento institucional. | Projeto (p. 118); estratégias de ensino (p. 121); gameficação (p. 123); funções da avaliação (p. 125); ficha de observação (p. 127), portfólio (p. 128) e autoavaliação (p. 129); critérios dicotômicos e graduais (p. 129-133); elementos do plano de aula (p. 143); mediação (p. 152); feedback e recuperação (p. 157-158). |
| Situação de aprendizagem LOG-SA3 desta UC. | Contexto, desafio, etapas, critérios, instrumentos, evidências e recuperação (`../Situacoes_de_Aprendizagem/LOG-SA3.md`, seções 9 a 18). |
| Situação de aprendizagem LOG-SA2 desta UC. | A regra fictícia de ATENÇÃO da P-07 (`../Situacoes_de_Aprendizagem/LOG-SA2.md`, seção 9). |
| Plano de Ensino de LOG desta UC. | Linhas LOG-A012 e LOG-A013 (`../Plano_de_Ensino/Plano_de_Ensino_LOG.md`). |

## Livros indicados no Plano de Curso (PC p. 31)

| Referência | Tipo | Assunto relacionado |
|---|---|---|
| PASCHOALINI, Glauber R. *Princípios de lógica de programação*. São Paulo: Editora SENAI, 2017. | Básica | Matrizes |
| MANZANO, J. A. N. G.; OLIVEIRA, J. F. *Algoritmos: lógica para desenvolvimento de programação de computadores*. São Paulo: Érica, 2011. | Complementar | Matrizes e laços de repetição |

Os capítulos e as páginas exatas não foram indicados porque os exemplares ainda não foram consultados (PEN-12).

## C# e Visual Studio (Microsoft Learn, em português)

| Referência | Endereço eletrônico | Acesso | Assunto relacionado |
|---|---|---|---|
| *O tipo de referência de matriz* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/arrays | 23/12/2026 | A parte da matriz multidimensional: criar e usar (Material Teórico, seções 3 a 5) |
| *Instruções de iteração: for, foreach, do e while* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/statements/iteration-statements | 23/12/2026 | O `for` que percorre linhas e colunas (seção 6) |
| *Acesso a membro e expressões* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/member-access-operators | 23/12/2026 | Os colchetes `[ , ]` (seção 4) |
| *Método Console.Write* | https://learn.microsoft.com/pt-br/dotnet/api/system.console.write | 23/12/2026 | Escrever sem mudar de linha (seção 7) |
| *$: interpolação de cadeia de caracteres* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/tokens/interpolated | 23/12/2026 | O alinhamento `,4` e o formato `,8:F1` (seção 7) |
| *Formatação composta* | https://learn.microsoft.com/pt-br/dotnet/standard/base-types/composite-formatting | 23/12/2026 | O componente de alinhamento (seção 7) |
| *Cadeias de caracteres de formato numérico padrão* | https://learn.microsoft.com/pt-br/dotnet/standard/base-types/standard-numeric-format-strings | 23/12/2026 | `:F0` e `:F1` |
| *Tipos numéricos de ponto flutuante* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types | 23/12/2026 | `double` e o ponto nas casas decimais do código (seção 5) |
| *Valores padrão de tipos integrados* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/builtin-types/default-values | 23/12/2026 | Por que `new int[2, 3]` começa com 0 (seção 5) |
| *Operadores de comparação* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/operators/comparison-operators | 23/12/2026 | `<` nos laços e `>=` nos alertas |
| *Classe IndexOutOfRangeException* | https://learn.microsoft.com/pt-br/dotnet/api/system.indexoutofrangeexception | 23/12/2026 | A linha trocada com a coluna (seção 11) |
| *Resolver erros e avisos relacionados a expressões de alocação de matriz, coleção e pilha* | https://learn.microsoft.com/pt-br/dotnet/csharp/language-reference/compiler-messages/array-declaration-errors | 23/12/2026 | Os erros `CS0022` e `CS0623` (seção 13; Gabarito, seção 8) |
| *Método Array.GetLength* | https://learn.microsoft.com/pt-br/dotnet/api/system.array.getlength | 23/12/2026 | Para o docente: outro jeito de saber o tamanho de cada lado (Gabarito, seção 8) |
| *Inspecionar e interromper exceções ao depurar* | https://learn.microsoft.com/pt-br/visualstudio/debugger/exception-helper | 23/12/2026 | A janela da exceção no Visual Studio (seção 11) |
| *Inspecionar variáveis* (Automáticos e Locais) | https://learn.microsoft.com/pt-br/visualstudio/debugger/autos-and-locals-windows | 23/12/2026 | Os valores de `time` e `rodada` na janela Locais |

## Git

| Referência | Endereço eletrônico | Acesso | Assunto relacionado |
|---|---|---|---|
| *git-status*, documentação | https://git-scm.com/docs/git-status/pt_BR | 23/12/2026 | Ver o arquivo modificado (AT05, Partes A e E) |
| *git-commit*, documentação | https://git-scm.com/docs/git-commit/pt_BR | 23/12/2026 | O commit da Etapa 2 (AT05, Parte E) |
| *git-log*, documentação | https://git-scm.com/docs/git-log/pt_BR | 23/12/2026 | Os 4 commits (AT05, Parte E) |

## Ferramentas desta UC

| Referência | Endereço | Assunto relacionado |
|---|---|---|
| Guia do Visual Studio desta UC. | `../Ferramentas/Guia_Visual_Studio.md` | Seções 10 (abrir um projeto pronto), 16 (a posição que não existe) e 17 (a linha trocada com a coluna) |
| Guia do Git desta UC. | `../Ferramentas/Guia_Git.md` | Seção 20 (o commit que fecha uma etapa) |
| Guia do draw.io desta UC. | `../Ferramentas/Guia_drawio.md` | Seção 14 (a seta que volta), para ler o fluxograma do exemplo |
