# Código-fonte da Aula 11 (BE-A011)

Projetos de console em C\# com o .NET 10. Abra o arquivo `.csproj` no Visual Studio (Guia do Visual Studio, seção 10) ou execute no Terminal, na pasta do projeto, com `dotnet run`.

| Pasta | O que é | Onde é usado |
|---|---|---|
| `AT01_ProjetoParaLer` | Um elenco de cozinha, com três tipos: chef, confeiteira e garçom | AT01, para quem está sem a BE-NP1b |
| `AT02_FiscalDeJson` | O programa fiscal e a pasta `saves`, com seis arquivos. Quatro têm defeito, de propósito | AT02 |
| `AT03_JogoSalvo` | Ponto de partida da AT03: três jogadores que o programa esquece. A AT04 continua neste projeto e usa os dois arquivos da pasta `exemplos` | AT03 e AT04 |
| `Exemplo_LeiturasDaPrensa` | Lê o arquivo que o sensor gravou e grava um resumo para outro programa | Demonstração; Material Teórico, seção 13 |
| `AT05_Arquivos` | A pasta `Arquivos`, para copiar para dentro da oficina. O `Gravar` e o `Carregar` estão vazios. Sozinha, ela **não** compila: precisa das classes da oficina | AT05, Parte A |
| `AT06_TabelaDoCampeonato` | Ponto de partida da AT06: só o arquivo `campeonato.json` e o caminho | AT06 |

- Os arquivos `.json` ficam na pasta do projeto. Por isso o caminho começa com `../../../` (Material Teórico, seção 4).
- No `AT03_JogoSalvo` e no `AT06_TabelaDoCampeonato`, o Visual Studio avisa que a variável `caminho` ainda não é usada (`CS0219`). É assim mesmo: você usa durante a atividade.
- A AT05 continua o repositório da **dupla**, com o projeto `SA1_CadastroDaOficina` como ficou na Aula 10.
- Empresa, pessoas, equipamentos, leituras, ordens, times e jogadores são **fictícios**.
- Os projetos foram compilados e executados com o .NET SDK 10.0.100 em 26/12/2026.
