# Aula 14 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA3 — Monitor de turno: histórico de leituras das prensas**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula14` e salve nela os treinos de hoje. O Monitor de Turno continua em `LOG\SA3_MonitorDeTurno`.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | A súmula do jogo: o que vai para o arquivo | Individual, no caderno | 10 min | E2 |
| AT02 | Jogo: a caixa misteriosa | Duas duplas, com as cartas | 18 min | E3 |
| AT03 | Prática guiada: o placar sujo fica limpo | Individual, no Visual Studio, junto com o docente | 40 min | E4 |
| AT04 | Prática guiada: a largada queimada | Individual, no Visual Studio, junto com o docente | 30 min | E5 |
| AT05 | **Desafio da SA3:** o relatório do turno, com revisão em pares | Individual e em dupla, no Visual Studio e no Terminal | 65 min | E6 |
| AT06 | Complementar: a linha passa na inspeção? | Individual, no Visual Studio | 15 min | Para quem terminar a AT05 antes do tempo |
| AT07 | Apoio: roteiro da AT05 com as telas esperadas | Individual, com o docente | 65 min | No lugar do enunciado da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`:
    - `Exemplo_GravarArquivo`, `Exemplo_TextoQueCresce`, `Exemplo_MetodoPontos`, `Exemplo_MetodoMostrar`, `Exemplo_PerguntarNumero` e `Exemplo_RelatorioDePassos`: exemplos do Material Teórico;
    - `AT03_PlacarDaFinal` e `AT04_LargadaQueimada`: os pontos de partida;
    - `Arquivos_CSV`: o `leituras_turno.csv` do turno A, do turno B, do turno com defeito (AT05) e do turno com vários defeitos (AT06);
- pasta `Atividades/drawio`:
    - `Exemplo_LinhaComDefeito.drawio`: o fluxograma do exemplo dos passos;
- `Atividades/Cartas_Caixa_Misteriosa_AT02.pdf`: as cartas do jogo.

Guias das ferramentas (pasta `../../Ferramentas`):

- Visual Studio: seções 18 (um arquivo dentro do projeto), 20 (achar o arquivo gravado) e 21 (renomear em todo o programa);
- Git: seção 20 (o commit que fecha uma etapa).

---

## AT01 — A súmula do jogo

- **Contextualização:** no fim do jogo, a mesa escreve a súmula e guarda. Hoje quem escreve é o programa. Antes de usar o computador, descubra no papel o que vai parar no arquivo.
- **Objetivo:** dizer o que fica gravado num arquivo, linha por linha.
- **Tempo estimado:** 10 min (Parte A 4, Parte B 3, Parte C 3).
- **Recursos:** este caderno; Material Teórico, seções 2 e 3.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos, 5.1 Escrita (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação do `File.WriteAllLines`.
- **Entregáveis:** as respostas das três partes.
- **Critérios de avaliação:** formativa, sem nota. Cada lugar do vetor vira uma linha, e a gravação é por cima.
- **Evidências esperadas:** as três partes preenchidas.

#### Parte A — O arquivo no papel (4 min)

```csharp
string[] sumula = new string[4];
sumula[0] = "SÚMULA DO JOGO";
sumula[1] = "Time Azul: 3 gols";
sumula[2] = "Time Verde: 2 gols";
sumula[3] = "Cartões: 1";

File.WriteAllLines("sumula.txt", sumula);
```

1. Escreva o arquivo `sumula.txt`, linha por linha:

| Linha | O que está escrito |
|---|---|
| 1 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2 | |
| 3 | |
| 4 | |

2. O que aparece na **tela** quando este programa executa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — O texto que cresce (3 min)

```csharp
int[] gols = { 1, 0, 2 };
string linha = "Azul:";

for (int i = 0; i < gols.Length; i++)
{
    linha = linha + $" {gols[i]}";
}
```

| `i` | `linha`, no fim da volta |
|---|---|
| começo | `Azul:` |
| 0 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 1 | |
| 2 | |

#### Parte C — Gravar duas vezes (3 min)

```csharp
string[] placar = new string[2];

placar[0] = "Azul 1";
placar[1] = "Verde 0";
File.WriteAllLines("placar.txt", placar);

placar[0] = "Azul 2";
File.WriteAllLines("placar.txt", placar);
```

1. No fim, quantas linhas o arquivo tem? \_\_\_\_\_\_
2. O que está escrito nele? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Onde foi parar o `Azul 1`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT02 — Jogo: a caixa misteriosa

- **Contextualização:** cada carta é uma caixa fechada. Você coloca um valor, e ela devolve outro. Dentro dela há um método em C\#, com um nome que não diz nada. Descubra o que a caixa faz e dê um nome que preste.
- **Objetivo:** entender que o método recebe valores, devolve uma resposta e precisa de um bom nome.
- **Tempo estimado:** 18 min (3 para as regras, 12 de jogo e 3 de fechamento).
- **Recursos:** as cartas (`Cartas_Caixa_Misteriosa_AT02.pdf`); este caderno; lápis.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** ter acompanhado a explicação do método.
- **Entregáveis:** o registro das rodadas.
- **Critérios de avaliação:** formativa, sem nota. O resultado é só do jogo. A dupla testa valores diferentes antes de responder e propõe um nome com verbo.
- **Evidências esperadas:** o registro preenchido, com as chamadas, as respostas e o nome proposto.

#### Regras do jogo

1. Joguem em quatro: a **Dupla 1** fica com as cartas A, C, E e G. A **Dupla 2** fica com B, D, F e H. Não mostrem as cartas.
2. A dupla dona da caixa diz **só** o que entra e o que sai, como está no fim da carta.
3. A outra dupla faz uma **chamada**, em voz alta: "Caixa de 3 e 8". A dona calcula no papel e responde: "8".
4. São até **4 chamadas** por caixa. Escrevam cada chamada e cada resposta no registro.
5. Depois, digam o que a caixa faz e que nome ela merece. **O nome começa com verbo**, como `CalcularMedia`.
6. Pontos: **2** se a regra estiver certa e **1** se o nome tiver verbo e disser o que a caixa faz. A dona mostra a carta e confere.
7. Troquem de lado. São 6 rodadas de 2 minutos.

> **Dica:** escolham bem os valores. Experimentem o 0, um número grande e dois números iguais.

#### Registro da dupla

| Caixa | Chamada e resposta | O que ela faz | Nome que propomos |
|---|---|---|---|
| Exemplo | `Caixa(4)` → 14 · `Caixa(0)` → 10 | Soma 10 ao número | `SomarDez` |
| \_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| | | | |
| | | | |

#### Depois do jogo (3 min)

1. Para usar a caixa, foi preciso saber como ela faz a conta por dentro? ( ) Sim ( ) Não
2. No código da carta, os valores se chamam `x` e `y`. Escolha uma caixa e dê nomes melhores: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Qual palavra do código faz a resposta sair da caixa? \_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática guiada: o placar sujo fica limpo

- **Contextualização:** este programa mostra quem passou para a final do jogo. Ele funciona. Mas quem escreveu saiu da equipe, e ninguém entende o código. A tarefa é limpar **sem mudar o resultado** e, no fim, gravar o placar num arquivo.
- **Objetivo:** trocar nomes ruins, dar nome ao número mágico, criar um método e gravar um arquivo.
- **Tempo estimado:** 40 min, fazendo junto com o docente.
- **Recursos:** computador; Visual Studio; projeto `AT03_PlacarDaFinal`; Material Teórico, seções 2 e 4 a 8; Guia do Visual Studio, seções 20 e 21.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*); 5.1 Escrita (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** projeto `AT03_PlacarDaFinal` copiado para `LOG\Aula14`.
- **Entregáveis:** o projeto limpo, que grava o `placar.txt`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. A tela continua igual depois de cada mudança, e o arquivo tem o mesmo placar.
- **Evidências esperadas:** o programa executando; o `placar.txt`; as respostas.

> **A regra de quem limpa código:** uma mudança, executar, conferir. A tela precisa continuar **igual**.

**Passo 1 — Ler o código sujo (5 min).** Execute e anote a tela: Bia \_\_\_\_\_\_, Leo \_\_\_\_\_\_, Nina \_\_\_\_\_\_. Agora leia o código:

| Pergunta | Resposta |
|---|---|
| O que é `n`? | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| O que é `p`? | |
| O que quer dizer `1000`? | |
| Quantas vezes o mesmo bloco se repete? | |

#### Passo 2 — Nomes que dizem o que são (7 min)

1. Clique na variável `n` e tecle **Ctrl + R** duas vezes. Digite `nomes` e tecle **Enter**. O nome muda no programa inteiro.
2. Faça o mesmo com `p`: o nome novo é `pontos`.
3. Execute. A tela mudou? ( ) Sim ( ) Não

#### Passo 3 — O número com nome (5 min)

1. No começo do programa, depois do comentário, escreva:

```csharp
const int PontosParaPassar = 1000;
```

2. Troque os três `1000` por `PontosParaPassar`. Execute. A tela mudou? ( ) Sim ( ) Não

#### Passo 4 — Uma conta, um método (13 min)

1. Embaixo da constante, escreva mais uma: `const int Fases = 3;`
2. No **fim** do programa, escreva o método:

```csharp
// ---------- Métodos ----------

int SomarPontos(int[,] pontos, int jogador)
{
    int total = 0;   // acumulador

    for (int fase = 0; fase < Fases; fase++)
    {
        total = total + pontos[jogador, fase];
    }

    return total;
}
```

3. O método recebe a \_\_\_\_\_\_\_\_\_\_\_\_\_\_ de pontos e o número do \_\_\_\_\_\_\_\_\_\_\_\_\_\_, e devolve o \_\_\_\_\_\_\_\_\_\_\_\_\_\_.
4. Apague os **três blocos repetidos**. No lugar deles, escreva:

```csharp
for (int jogador = 0; jogador < nomes.Length; jogador++)
{
    int total = SomarPontos(pontos, jogador);
    string situacao = "fora";

    if (total >= PontosParaPassar)
    {
        situacao = "passou";
    }

    Console.WriteLine($"{nomes[jogador]}: {total} pontos - {situacao}");
}
```

5. Execute. A tela continua igual? ( ) Sim ( ) Não. Se entrar mais um jogador, o que muda no laço? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Passo 5 — O placar vai para o arquivo (10 min)

1. No lugar do `Console.WriteLine("PLACAR DA FINAL");`, escreva:

```csharp
string[] placar = new string[nomes.Length + 1];   // o título e os jogadores
placar[0] = "PLACAR DA FINAL";
```

2. Dentro do laço, no lugar do `Console.WriteLine`, guarde a linha no vetor:

```csharp
    placar[jogador + 1] = $"{nomes[jogador]}: {total} pontos - {situacao}";
```

3. Depois do laço, mostre e grave:

```csharp
MostrarLinhas(placar);
File.WriteAllLines("placar.txt", placar);
Console.WriteLine("Placar gravado em placar.txt.");
```

4. No fim do programa, escreva o método que mostra:

```csharp
void MostrarLinhas(string[] linhas)
{
    for (int i = 0; i < linhas.Length; i++)
    {
        Console.WriteLine(linhas[i]);
    }
}
```

5. Execute. Ache o `placar.txt` em `bin\Debug\net10.0` e abra. Ele tem \_\_\_\_\_\_ linhas.
6. A regra mudou: agora passa quem fez **900**. Quantos lugares do código você mudou? \_\_\_\_\_\_ Quem passou agora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. Volte para 1000, execute e salve.

---

## AT04 — A largada queimada

- **Contextualização:** na corrida de 100 metros, o Theo saiu antes do sinal. O cronômetro gravou `queimou` no lugar do tempo. O programa da Aula 13 não estava preparado para isso.
- **Objetivo:** perguntar se um texto vira número antes de converter, e calcular a média só com os valores que chegaram.
- **Tempo estimado:** 30 min, junto com o docente (Parte A 5, Parte B 9, Parte C 8, Parte D 8).
- **Recursos:** Visual Studio; projeto `AT04_LargadaQueimada`; Material Teórico, seções 9 a 11.
- **Conhecimentos envolvidos:** 5 Manipulação de arquivos (PC p. 30); 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT03 terminada; projeto `AT04_LargadaQueimada` copiado para `LOG\Aula14`.
- **Entregáveis:** o projeto corrigido; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa avisa a linha com defeito, segue até o fim e calcula a média certa.
- **Evidências esperadas:** o programa executando até o fim, com a média de 13,6 s; as respostas.

#### Parte A — O programa parou (5 min)

1. Abra o `tempos.csv`. Em que linha do arquivo está o problema? \_\_\_\_\_\_
2. Execute com o botão verde. O nome da exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. O texto que não virou número é \_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. Quantos corredores aparecem na tela? \_\_\_\_\_\_ Quantos têm tempo no arquivo? \_\_\_\_\_\_
4. Pare a depuração.

#### Parte B — Perguntar antes de converter (9 min)

1. Troque as três linhas que ficam depois do `Split` (a conversão, a mensagem e a soma) por:

```csharp
    if (double.TryParse(campos[1], CultureInfo.InvariantCulture, out double segundos))
    {
        Console.WriteLine($"{campos[0]}: {segundos:F1} s");
        soma = soma + segundos;
    }
    else
    {
        Console.WriteLine($"Linha {i + 1} ignorada: {linhas[i]}");
    }
```

2. Execute. O programa chegou ao fim? ( ) Sim ( ) Não
3. A mensagem da linha ignorada diz: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Por que `i + 1`, e não `i`? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — A média que mente (8 min)

1. A média da tela é \_\_\_\_\_\_\_\_ s. O tempo mais rápido é \_\_\_\_\_\_\_\_ s. Isso é possível? ( ) Sim ( ) Não
2. O programa somou \_\_\_\_\_\_ tempos e dividiu por \_\_\_\_\_\_.
3. Crie um contador `validos`, que começa em 0. Some 1 a ele no lugar certo: dentro do ( ) `if` ( ) `else`.
4. Na conta da média, divida por `validos`. Execute. A média agora é \_\_\_\_\_\_\_\_ s. Salve.

#### Parte D — A letra no menu (8 min, com a demonstração do docente)

O docente executa o menu de um jogo e digita a letra `a`. Preencha enquanto acompanha:

| O programa | Ao digitar `a` |
|---|---|
| Com `Convert.ToInt32` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Só com `int.TryParse(Console.ReadLine(), out opcao);` | |
| Com o `if` e o `opcao = -1;` | |

Quando a conversão falha, qual valor o `TryParse` coloca na variável? \_\_\_\_\_\_ Por que isso é um problema neste menu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT05 — Desafio da SA3: o relatório do turno

- **Contextualização:** a supervisão quer guardar a tabela de cada turno. E o sensor da P-07 falhou: o coletor gravou `ERRO` no lugar de uma temperatura, e o Monitor parou no meio do turno. Você vai entregar a **Etapa 3**.
- **Objetivo:** avisar a linha com defeito, organizar as contas em métodos e gravar o `relatorio_turno.txt`.
- **Tempo estimado:** 65 min (Parte A 7, Parte B 12, Parte C 13, Parte D 12, Parte E 6, Parte F 15).
- **Recursos:** o seu projeto `LOG\SA3_MonitorDeTurno`; os arquivos dos turnos; a folha do portfólio da SA3; Visual Studio; Terminal; Material Teórico, seções 6 a 15; o projeto `Exemplo_RelatorioDePassos`; Guia do Visual Studio, seção 20; Guia do Git, seção 20.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*); 5.1 Escrita (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** a AT05 da Aula 13 funcionando. Se a sua não está pronta, peça ao docente o ponto de partida.
- **Entregáveis:** o projeto com a opção 4 completa e 6 commits; o `relatorio_turno.txt`; a tabela de testes; a ficha da revisão em pares; a parte do aluno na Etapa 3 do portfólio.
- **Critérios de avaliação:** formativa, no portfólio. Lista V1 a V6, abaixo. O docente confere o critério CR03 da SA3.
- **Evidências esperadas:** o programa executando os cinco testes; o relatório gravado; o `git log --oneline` e o `git status`; a folha do portfólio.

#### A tela esperada, com o arquivo com defeito (execução real)

```text
Opção: 4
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

> **Uma parte de cada vez.** Execute e teste no fim de cada parte. Só passe para a próxima quando a atual funcionar.

#### Parte A — O arquivo com defeito (7 min)

1. Abra o seu Monitor, execute e escolha 4. O total é 5? Se faltou alguma coisa da Aula 13, termine agora.
2. No Terminal, na pasta do projeto, digite `git status`. Se aparecer `modified`, grave antes de continuar: `git add .` e `git commit -m "Ajuste da leitura do arquivo"`.
3. Copie o `leituras_turno.csv` da pasta `turno_com_defeito` **por cima** do arquivo do seu projeto.
4. Execute com o botão verde e escolha 4. A exceção é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. O texto que não virou número é \_\_\_\_\_\_\_\_\_\_.
5. Abra o arquivo. A linha com defeito é a linha \_\_\_\_\_\_ do Bloco de Notas. No programa, ela é `linhas[`\_\_\_\_`]`.

#### Parte B — Avisar e seguir (12 min)

1. Na opção 4, antes do laço que lê as linhas, crie o contador: `int ignoradas = 0;`
2. Troque a conversão da temperatura pela pergunta com `double.TryParse`. Não esqueça a regra do ponto.
3. Dentro do `if`, fica o laço que procura a prensa. No `else`, mostre a linha ignorada, com o número do Bloco de Notas, e some 1 em `ignoradas`.
4. Arrume a margem do código: **Ctrl + K** e, em seguida, **Ctrl + D**. Execute.
5. A média da P-07 deu \_\_\_\_\_\_\_\_. Ela está entre o menor e o maior valor da linha? ( ) Sim ( ) Não. Você conserta isso na Parte C.
6. Agora o menu. Troque a linha `opcao = Convert.ToInt32(Console.ReadLine());` por:

```csharp
    if (!int.TryParse(Console.ReadLine(), out opcao))
    {
        opcao = -1;   // letra não é opção
    }
```

7. Execute e digite `a`. Aparece "Opção inválida"?

#### Parte C — As contas viram métodos (13 min)

Use o exemplo do relatório dos passos como modelo:

| No exemplo dos passos | No Monitor de Turno |
|---|---|
| `const int MetaDePassos = 8000;` | `const int TemperaturaDeAlerta = `\_\_\_\_\_\_`;` |
| `CalcularMedia(int[,] passos, int pessoa)` | `CalcularMedia(`\_\_\_\_\_\_\_\_\_\_` tabela, int `\_\_\_\_\_\_\_\_\_\_`)` |
| `ContarDiasNaMeta(int[,] passos, int pessoa)` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_`(double[,] tabela, int maquina)` |
| `dias` | \_\_\_\_\_\_\_\_\_\_\_\_ |

1. Depois do `using`, crie a constante `TemperaturaDeAlerta`. Troque **todos** os `>= 70` do programa por ela. Quantos havia? \_\_\_\_\_\_
2. No fim do programa, escreva o método `CalcularMedia`. Ele pula o lugar sem leitura, que está com 0.
3. Escreva o método `ContarAlertas`.
4. No laço da tabela, apague as contas que agora estão nos métodos: `soma`, o contador `alertas` e o `if`. No lugar da conta da média, faça as duas chamadas:

```csharp
double media = CalcularMedia(tabela, maquina);
int alertas = ContarAlertas(tabela, maquina);
```

5. Execute. A média da P-07 agora é 68,3?

#### Parte D — O relatório (12 min)

1. Depois da variável `arquivo`, crie outra: `string arquivoDoRelatorio = "relatorio_turno.txt";`
2. Conte as linhas da tela esperada, de `TABELA DO TURNO` até `Linhas ignoradas`: \_\_\_\_\_\_. Três delas são das prensas. Por isso, o vetor é:

```csharp
string[] relatorio = new string[maquinas + 4];   // título, cabeçalho, prensas, alertas e ignoradas
```

3. Troque cada `Console.WriteLine` e cada `Console.Write` da tabela. O que ia para a tela vai para o vetor:

| Antes | Depois |
|---|---|
| `Console.WriteLine("TABELA DO TURNO...");` | `relatorio[0] = "TABELA DO TURNO...";` |
| `Console.WriteLine("         Hora 1...");` | `relatorio[`\_\_\_\_`] = "         Hora 1...";` |
| `Console.Write($"{prensas[maquina]}   ");` | `string linha = $"{prensas[maquina]}   ";` |
| `Console.Write($"{tabela[maquina, hora],8:F1}");` | `linha = linha + $"{tabela[maquina, hora],8:F1}";` |
| `Console.WriteLine($"{media,8:F1}{alertas,9}");` | `relatorio[maquina + `\_\_\_\_`] = linha + $"{media,8:F1}{alertas,9}";` |

4. Faça o mesmo com a linha dos alertas por hora, com um texto que cresce: `linhaDosAlertas`. Ela vai para `relatorio[maquinas + 2]`.
5. A última linha, `relatorio[maquinas + 3]`, diz quantas linhas foram ignoradas.
6. Escreva o método `MostrarLinhas`, igual ao da AT03. Depois mostre, grave com `File.WriteAllLines` e avise: `Relatório gravado em relatorio_turno.txt.`
7. Execute, ache o arquivo em `bin\Debug\net10.0` e abra.

#### Parte E — Testar (6 min)

| Teste | O que fazer | O que precisa aparecer | Aconteceu? |
|---|---|---|---|
| 1 | Turno com defeito: escolher 4 | A tela esperada. O arquivo gravado tem as mesmas 7 linhas | |
| 2 | Turno A: copiar o arquivo por cima e escolher 4 | P-07 com média 74,0; total 5; `Linhas ignoradas: 0` | |
| 3 | Turno B: copiar o arquivo por cima e escolher 4 | Médias 70,0, 65,0 e 69,5; total 6; `Linhas ignoradas: 0` | |
| 4 | Digitar `a` no menu e, depois, 4 | "Opção inválida", o menu de novo e a tabela | |
| 5 | Trocar o nome na variável `arquivo` para `leituras_manha.csv` e escolher 4 | O aviso da Aula 13, e o menu de novo | |

Terminou? **Volte o nome certo na variável e copie de novo o arquivo do turno com defeito.** Execute mais uma vez.

#### Parte F — Revisão em pares, commit e portfólio (15 min)

**Revisão (8 min).** Troque de lugar com um colega. Cada um lê o código do outro, sem mexer nele, e preenche a ficha **no caderno do dono do código**. Comente o **código**, e não a pessoa.

| O que olhar | Sim | Não | Onde (diga a linha ou o nome) |
|---|---|---|---|
| Os nomes dizem o que cada coisa é? | | | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| O `70` aparece uma vez só, na constante? | | | |
| Cada método tem um verbo no nome e faz uma tarefa só? | | | |
| Você entendeu a opção 4 sem pedir explicação? | | | |

Um ponto forte deste código: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Uma sugestão: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Quem revisou: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Commit e portfólio (7 min).** De volta ao seu lugar:

1. Leia a sugestão. Se concordar, faça a mudança e execute de novo.
2. `git status`: aparecem o `Program.cs` e o `leituras_turno.csv`
3. `git add .`
4. `git commit -m "Etapa 3: relatório do turno e linha com defeito"`
5. `git log --oneline` e `git status`
6. Na folha da SA3, preencha a parte do **aluno** na **Etapa 3**: a mensagem do commit, o que já funciona e o que você aprendeu. Entregue a folha ao docente.

Quando travar, tente nesta ordem: **ler a mensagem**, **procurar no material ou no guia**, **perguntar a um colega**, **chamar o docente**.

#### Registro de decisões (anote pelo menos uma vez)

| Onde travei | Onde procurei | O que decidi |
|---|---|---|
| | | |
| | | |

#### Para pensar

A leitura perdida da P-07 era de 91,0 °C, o maior valor do turno. Alguém pede: "tira a linha das ignoradas do relatório, vai dar pergunta". O que você responde? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Confira antes de chamar o docente

| Item | Descrição | Sim | Ainda não |
|---|---|---|---|
| V1 | Com o arquivo com defeito, o programa avisa a linha 9, conta e segue até o fim. | | |
| V2 | A média da P-07 é 68,3: a conta usa só as leituras que chegaram. | | |
| V3 | O `relatorio_turno.txt` é gravado com as mesmas 7 linhas da tela e diz quantas linhas foram ignoradas. | | |
| V4 | Sem o arquivo do coletor, o programa avisa e volta ao menu. Com uma letra no menu, também. | | |
| V5 | O `70` está numa constante, e `CalcularMedia` e `ContarAlertas` são métodos. Sei dizer o que cada um recebe e o que devolve. | | |
| V6 | A ficha da revisão está preenchida, e o commit está gravado: o `git log` mostra pelo menos 6 commits, e o `git status` mostra `working tree clean`. | | |

---

## AT06 — Complementar: a linha passa na inspeção?

- **Contextualização:** na linha de produção, a peça com defeito não passa da inspeção. O arquivo do coletor também pode ter outros defeitos, além da palavra `ERRO`.
- **Objetivo:** escrever um método que responde `true` ou `false`: a linha é válida?
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; o arquivo da pasta `Arquivos_CSV/varios_defeitos`; Material Teórico, seções 6 e 9.
- **Conhecimentos envolvidos:** 3.8 Técnicas de código limpo (*clean code*) (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB11 — Aplicar técnicas de código limpo (*clean code*) (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** a AT05 terminada, conferida e com o commit gravado.
- **Entregáveis:** o projeto `LOG\Aula14\AT06_LinhaValida`; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa avisa as três linhas com defeito e termina o relatório.
- **Evidências esperadas:** o programa executando com o arquivo de vários defeitos.

#### Enunciado

1. Feche o Visual Studio. Copie a pasta do projeto, com o `Program.cs`, para `LOG\Aula14\AT06_LinhaValida`. **Não** faça a AT06 na pasta da SA3.
2. Coloque no projeto o arquivo da pasta `varios_defeitos`. Execute e escolha 4. Qual exceção aparece? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Abra o arquivo e ache as três linhas com defeito:

| Linha do Bloco de Notas | Defeito |
|---|---|
| \_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| | |
| | |

4. Escreva o método `bool LinhaValida(string[] campos)`. Ele responde `true` só quando: há 4 campos; a hora é um número de 1 a 4; a temperatura é um número. Comece por `campos.Length`.
5. No laço que lê o arquivo, troque a pergunta por `if (LinhaValida(campos))`. As duas conversões, com `Convert`, vão para dentro do `if`.
6. Execute. A tela precisa mostrar:

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 5 ignorada: P-03;2
Linha 9 ignorada: P-07;3;ERRO;11.6
Linha 13 ignorada: P-09;9;69.5;4.7
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0     0,0    66,0    64,0    63,7        0
P-07       68,0    72,5     0,0    64,5    68,3        1
P-09       70,0    75,5    73,0     0,0    72,8        3
Alertas       1       2       1       0   Total: 4
Linhas ignoradas: 3. O 0,0 quer dizer sem leitura.
Relatório gravado em relatorio_turno.txt.
```

7. **Pergunta:** por que o número de campos precisa ser conferido antes da hora e da temperatura? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT07 — Apoio: roteiro da AT05 com as telas esperadas

- **Contextualização:** se você travou na AT05, siga este roteiro com o docente. As telas são de uma execução real, com uma aluna fictícia.
- **Objetivo:** o mesmo da AT05.
- **Tempo estimado:** 65 min, no lugar do enunciado da AT05 (as tabelas de teste, a ficha e a lista de conferência são as mesmas).
- **Recursos:** as telas abaixo; o projeto `Exemplo_RelatorioDePassos`, aberto ao lado.
- **Conhecimentos envolvidos:** os da AT05.
- **Capacidades desenvolvidas:** as da AT05.
- **Requisitos:** indicação do docente.
- **Entregáveis:** os mesmos da AT05.
- **Critérios de avaliação:** os mesmos da AT05 (V1 a V6).
- **Evidências esperadas:** as mesmas da AT05.

**Passo 1 — O arquivo com defeito.** Faça a Parte A da AT05.

#### Passo 2 — Avisar e seguir

Dentro do laço que lê o arquivo, depois da conversão da hora, siga estes comentários:

```csharp
// if: campos[2] vira número? (double.TryParse, com a regra do ponto e out double temperatura)
// {
//     o laço que procura a prensa, que você já tem
// }
// else
// {
//     mostrar: Linha ... ignorada: ...   (i + 1 e linhas[i])
//     ignoradas = ignoradas + 1
// }
```

A tela, no fim deste passo. A média da P-07 ainda está errada:

```text
Arquivo leituras_turno.csv: 12 leituras.
Linha 9 ignorada: P-07;3;ERRO;11.6
TABELA DO TURNO - temperatura em °C
         Hora 1  Hora 2  Hora 3  Hora 4   Média  Alertas
P-03       61,0    63,5    66,0    64,0    63,6        0
P-07       68,0    72,5     0,0    64,5    51,2        1
P-09       70,0    75,5    73,0    69,5    72,0        3
Alertas       1       2       1       0   Total: 4
```

Agora troque a leitura do menu, como no item 6 da Parte B.

#### Passo 3 — Os dois métodos

No fim do programa, depois da última chave:

```csharp
// double CalcularMedia(recebe a tabela e a maquina)
// {
//     soma = 0 e validas = 0
//     for: cada hora
//     {
//         if: o lugar tem leitura? (maior que 0)
//             soma e validas crescem
//     }
//     return: soma dividida por validas
// }

// int ContarAlertas(recebe a tabela e a maquina)
// {
//     alertas = 0
//     for: cada hora
//     {
//         if: a temperatura chegou a TemperaturaDeAlerta?
//             alertas cresce
//     }
//     return: alertas
// }
```

Abra o exemplo dos passos ao lado e troque os nomes:

| No exemplo | No Monitor |
|---|---|
| `passos`, em `int[,]` | `tabela`, em `double[,]` |
| `pessoa` | `maquina` |
| `dia` e `dias` | `hora` e `horas` |
| `ContarDiasNaMeta` | `ContarAlertas` |
| `MetaDePassos` | `TemperaturaDeAlerta` |

No laço da tabela, ficam só o nome da prensa, o laço que mostra as temperaturas, as duas chamadas e a última mensagem. A média da P-07 agora é 68,3.

#### Passo 4 — O relatório, linha por linha

| Lugar do vetor | O que guarda |
|---|---|
| `relatorio[0]` | O título |
| `relatorio[1]` | O cabeçalho, com `Hora 1` a `Hora 4` |
| `relatorio[maquina + 2]` | A linha de cada prensa: lugares 2, 3 e 4 |
| `relatorio[maquinas + 2]` | A linha dos alertas por hora: lugar 5 |
| `relatorio[maquinas + 3]` | As linhas ignoradas: lugar 6 |

As trocas estão na tabela da Parte D. Para os alertas por hora:

```csharp
// antes do laço das horas:   string linhaDosAlertas = "Alertas";
// dentro dele, no fim:       linhaDosAlertas = linhaDosAlertas + $"{alertasDaHora,8}";
// depois dele:               relatorio[maquinas + 2] = linhaDosAlertas + $"   Total: {totalDeAlertas}";
```

O fim da opção 4 tem três linhas: **mostrar**, **gravar** e **avisar**. São as mesmas da AT03, com os nomes do Monitor.

**Passo 5 — Testar, revisar e gravar.** Faça as Partes E e F da AT05. A resposta de uma execução real, no Terminal:

```text
> git add .
> git commit -m "Etapa 3: relatório do turno e linha com defeito"
[master d50cdd3] Etapa 3: relatório do turno e linha com defeito
 2 files changed, 83 insertions(+), 29 deletions(-)
> git log --oneline
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
> git status
On branch master
nothing to commit, working tree clean
```

Os códigos dos commits e os números de linhas são diferentes em cada computador.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei gravar as linhas de um vetor num arquivo. | | | |
| 2. Sei escrever um método que recebe um valor e devolve uma resposta. | | | |
| 3. Sei achar um nome ruim e um número mágico num código. | | | |
| 4. Sei perguntar se um texto vira número antes de converter. | | | |
| 5. Meu Monitor de Turno grava o relatório do turno, com o commit gravado. | | | |
