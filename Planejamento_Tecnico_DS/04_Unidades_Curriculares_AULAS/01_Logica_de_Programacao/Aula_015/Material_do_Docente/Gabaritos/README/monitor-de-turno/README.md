# Monitor de Turno

Ajuda a supervisão a acompanhar a temperatura das prensas durante o turno.

## O que ele faz

- Lê o arquivo do coletor (`leituras_turno.csv`), com 3 prensas e 4 horas
- Mostra a média e os alertas de cada prensa, a partir de 70 °C
- Avisa a linha com defeito e segue
- Grava o relatório do turno em `relatorio_turno.txt`
- Registra leituras digitadas e mostra o resumo

## Como executar

1. Baixe o projeto: botão **Code**, opção **Download ZIP**
2. Abra o arquivo `SA3_MonitorDeTurno.slnx` no Visual Studio
3. Execute com **Ctrl + F5** e escolha a opção **4**

## Exemplo

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 9 ignorada: P-07;3;ERRO;11.6
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5     0,0    64,5    68,3        1
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       1       0   Total: 4
Linhas ignoradas: 1. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

O relatório fica na pasta `bin\Debug\net10.0`.

## Os dados

A Metalúrgica Horizonte e as leituras são fictícias, criadas para a aula.

## Autoria

Ana, no curso Técnico em Desenvolvimento de Sistemas.
