# Relatório dos passos

Mostra ao professor de Educação Física quem está perto da meta de 8.000 passos por dia.

## O que ele faz

- Lê o arquivo do relógio (`passos.csv`), com 3 pessoas e 4 dias
- Mostra a média e os dias na meta de cada pessoa
- Avisa a linha com defeito e segue
- Grava o relatório em `relatorio_passos.txt`

## Como executar

1. Abra a pasta `Exemplo_Apresentacao_Passos` no Visual Studio
2. Execute com **Ctrl + F5**

## Exemplo

```text
Linha 10 ignorada: Leo;3;sem bateria
      Dia 1  Dia 2  Dia 3  Dia 4   Média  Meta
Ana    6000   9500   8000   4500    7000     2
Bia   10200   7800  12000  10000   10000     3
Leo    3000   5000      0   3900    3967     0
Linhas ignoradas: 1. O 0 quer dizer sem registro.
Relatório gravado em relatorio_passos.txt.
```

## Os dados

As pessoas e os passos são fictícios, criados para a aula.
