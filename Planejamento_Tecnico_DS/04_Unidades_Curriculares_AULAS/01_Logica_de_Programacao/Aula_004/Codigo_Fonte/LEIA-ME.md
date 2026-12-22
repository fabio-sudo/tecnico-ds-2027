# Código-fonte — Aula 4

Projetos de console em C# (.NET 10). Cada pasta é um projeto: abra o arquivo `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) e dê dois cliques em **Program.cs**.

| Pasta ou arquivo | Para que serve | Compila? |
|---|---|---|
| `Exemplo_FichaPersonagem` | Exemplo resolvido: variáveis, tipos e constante na ficha do personagem (Material Teórico, seção 6). | Sim |
| `Exemplo_MediaBasquete` | Exemplo resolvido: a divisão de inteiros na média de pontos (Material Teórico, seção 8). | Sim |
| `Exemplo_TreinoCorrida` | Exemplo resolvido: ler números do teclado e calcular (Material Teórico, seção 10). Digite, por exemplo, 10 e 20. | Sim |
| `AT04_CampanhaComErros` | Início da AT04: o programa **compila**, mas tem **2 erros de cálculo** de propósito. | Sim (os resultados é que estão errados) |
| `SA1_ponto_de_partida.txt` | Para a prova (AT05): as linhas de boas-vindas da Aula 3 e o plano da Aula 2. Use só se não tiver o seu projeto `LOG\Aula03\AT05_BoasVindasTurno`. | — (é texto para copiar) |

Os projetos da AT02, AT03 e AT05 você cria do zero, em `LOG\Aula04`, seguindo o caderno de atividades.

**Ao digitar os números:** clique na janela do console, digite só o número inteiro (sem ponto, sem vírgula) e aperte Enter. Letra, vírgula, ponto ou Enter sem número param o programa com `FormatException` (Material Teórico, seção 12).

**Validação técnica:** os quatro projetos foram compilados com o .NET SDK 10.0.100 em 18/12/2026, sem erros e sem avisos, e executados com as entradas do Material Teórico e do caderno de atividades; as saídas mostradas no material são as saídas reais. No Visual Studio 2026 Enterprise, `Exemplo_FichaPersonagem` foi executado, e os quatro projetos foram abertos no editor, sem nenhum problema apontado. A conferência no Visual Studio Community da escola está pendente (PEN-05).
