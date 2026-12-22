# Código-fonte — Aula 7

Projetos de console em C# (.NET 10). Abra cada um no Visual Studio (Guia do Visual Studio, seção 10).

| Pasta | Para que serve |
|---|---|
| `Exemplo_BarraCompleta` | Exemplo resolvido: `if`, `else if` e `else` com três situações (FIM DE JOGO, PERIGO e OK). Material Teórico, seções 2 e 8. |
| `Exemplo_ResultadoDaPartida` | Exemplo resolvido: vitória, empate ou derrota. Material Teórico, seção 3. |
| `AT02_NivelDoJogador` | AT02: o ponto de partida. Já lê o XP; a decisão você escreve, em 3 passos. |
| `Treino_EstrelasDaFase` | AT03 e AT04: o programa das estrelas da fase, **com um defeito**. Use-o no teste de mesa e no depurador. |
| `SA2_VersaoAntiga_P07` | AT05, Parte D: a versão antiga do alerta da P-07, **com um defeito**. Copie para `LOG\Aula07`, **não** para o repositório da SA1. |

**Copie a pasta inteira** para `LOG\Aula07` antes de usar. O projeto da SA2 continua no **seu** repositório, em `LOG\Aula04\SA1_FechamentoTurno` (AT05, Parte A).

**Ao digitar números com casas decimais** (SA2), use **vírgula**: `72,0`. Com ponto, o programa entende outro número (Material Teórico da Aula 6, seção 10).

**Validação técnica:** os projetos foram gerados e testados em 22/12/2026 com o .NET SDK 10.0.100 (`_fontes/codigo_a007.py testar`). Os exemplos e os pontos de partida compilam sem erros e sem avisos, e as saídas mostradas no Material Teórico são as das execuções reais. O `Treino_EstrelasDaFase` e o `SA2_VersaoAntiga_P07` também compilam: os defeitos são de lógica, não de compilação. A conferência no laboratório está pendente (PEN-05).

**Para o docente distribuir:** compacte a pasta `Codigo_Fonte` e a pasta `Atividades/drawio` num `.zip`, ou copie-as inteiras para a pasta da turma.
