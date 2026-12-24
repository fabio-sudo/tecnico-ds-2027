# Código-fonte — Aula 13

Projetos de console em C# (.NET 10). Abra cada um no Visual Studio (Guia do Visual Studio, seção 10).

| Pasta | Para que serve |
|---|---|
| `Exemplo_LerArquivo` | Exemplo resolvido: cada linha do arquivo vira um lugar do vetor. Material Teórico, seção 4. |
| `Exemplo_SepararCampos` | Exemplo resolvido: o `Split` corta a linha em campos. Material Teórico, seções 5 e 6. |
| `Exemplo_PontoOuVirgula` | Exemplo resolvido: o número com ponto, convertido do jeito errado e do jeito certo. Material Teórico, seção 7. |
| `Exemplo_ArquivoQueFalta` | Exemplo resolvido: perguntar se o arquivo existe. O arquivo falta de propósito. Material Teórico, seção 9. |
| `Exemplo_NomeErrado` | **Para no meio, de propósito.** Serve para ler a mensagem. Material Teórico, seção 9; Guia do Visual Studio, seção 18. |
| `Exemplo_PassosDoArquivo` | Exemplo resolvido: do arquivo para a matriz. Material Teórico, seção 10. Use como modelo na AT05. |
| `AT03_PlacarDoArquivo` | AT03: o ponto de partida. Os pontos estão no código, e o arquivo ainda não está no projeto. |
| `AT04_TemposDaCorrida` | AT04: o ponto de partida. Mostra os tempos errados, de propósito. |
| `Arquivos_CSV` | `pontos_fases.csv`, para a AT03, e `leituras_turno.csv` do turno A e do turno B, para a AT05. |

**Copie a pasta inteira** para `LOG\Aula13` antes de usar.

**O Monitor de Turno (AT05) não está aqui:** você continua o seu projeto, em `LOG\SA3_MonitorDeTurno`.

**Os dois turnos têm arquivos com o mesmo nome**, em pastas diferentes. É assim que o coletor trabalha: o nome não muda, e o conteúdo, sim.

**Casas decimais:** no teclado, use **vírgula**, como `72,5`. No código e nos arquivos CSV, é **ponto**, como `72.5`.

**Validação técnica:** os projetos foram gerados e testados em 23/12/2026 com o .NET SDK 10.0.100 (`_fontes/codigo_a013.py testar`). Todos compilam sem erros e sem avisos, e as saídas mostradas no Material Teórico são as das execuções reais. O `Exemplo_NomeErrado` compila e para durante a execução, como planejado. A conferência no laboratório está pendente (PEN-05).

**Para o docente distribuir:** compacte a pasta `Codigo_Fonte` e a pasta `Atividades/drawio` num `.zip`, ou copie-as inteiras para a pasta da turma.
