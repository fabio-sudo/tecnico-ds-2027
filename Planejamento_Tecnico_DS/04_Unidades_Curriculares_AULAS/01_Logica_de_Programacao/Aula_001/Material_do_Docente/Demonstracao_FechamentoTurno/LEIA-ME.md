# Demonstração de abertura — Fechamento do turno (uso do docente)

> **Não distribuir aos alunos.** Este código é a solução esperada da LOG-SA1 (entrega na Aula 4). Na Aula 1, mostre **somente a execução** (etapa E1 do plano de aula), como "onde vamos chegar".

## Requisitos

- .NET SDK 10 (LTS). Conferido neste computador: SDK 10.0.100.
- Terminal (PowerShell) ou Visual Studio 2026 Community.

## Como executar

```powershell
cd Material_do_Docente\Demonstracao_FechamentoTurno
dotnet run
```

Digite os dados de um turno quando o programa pedir. Na abertura (E1), use o **turno de demonstração**. Não use o Caso 1 (turno A): os resultados dele são a resposta do desafio AT05 e não podem aparecer antes dele.

| Entrada | Valor |
|---|---|
| Peças produzidas | 800 |
| Peças refugadas | 16 |
| Minutos de parada | 30 |

Saída esperada:

```text
=== Metalúrgica Horizonte · Fechamento do turno ===
Peças produzidas: 800
Peças refugadas: 16
Minutos de parada: 30

Produção líquida ........ 784 peças
Refugo .................. 2,0 %
Produção por hora efetiva 104,5 peças/h
Atingimento da meta ..... 81,7 %
```

## Validação técnica

Compilado e executado em 15/12/2026 com .NET SDK 10.0.100 (Windows 11), com o turno de demonstração, os três casos da SA1 e um caso-limite:

| Caso | Entradas (produzidas, refugadas, parada) | Saída obtida |
|---|---|---|
| Demonstração (E1) | 800, 16, 30 | 784 peças · 2,0 % · 104,5 peças/h · 81,7 % |
| Caso 1 | 900, 27, 45 | 873 peças · 3,0 % · 120,4 peças/h · 90,9 % |
| Caso 2 | 1000, 50, 0 | 950 peças · 5,0 % · 118,8 peças/h · 99,0 % |
| Caso 3 | 410, 41, 240 | 369 peças · 10,0 % · 92,2 peças/h · 38,4 % |
| Caso-limite | 0, 0, 480 | 0 peças · NaN % · NaN peças/h · 0,0 % (sem erro de execução) |

Observação para a Aula 4: com uma casa decimal, 92,25 aparece como 92,2 (regra de arredondamento da formatação do .NET). A calculadora mostra 92,25. Use a diferença para discutir arredondamento.

## Limites conhecidos (de propósito)

O programa usa apenas a estrutura de **sequência**. Ele não trata entradas inválidas (texto, número negativo) nem o turno com parada total (480 min) ou com zero peças produzidas, que geram divisão por zero: o programa não trava, mas mostra "NaN" (testado; ver a tabela acima). Esses casos são assunto de seleção (SA2).
