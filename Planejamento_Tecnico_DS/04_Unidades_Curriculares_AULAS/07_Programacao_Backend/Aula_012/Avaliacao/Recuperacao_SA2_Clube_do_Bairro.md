# Recuperação da SA2 — O clube do bairro

**Programação Back-End (BE) · SA2 · Recuperação paralela (MSEP p. 157)**

> Clube, pessoas, times e dados **fictícios**, criados para fins didáticos. Material entregue pelo docente só a quem vai fazer a recuperação. Faça **só as partes marcadas** no seu roteiro. Cada parte começa sozinha: nenhuma precisa da outra.

Nome: ______________________________________

## O caso

O clube do bairro tem quadras, piscinas e uma pista de skate. Alguém confere os espaços todo dia, e as pessoas reservam horário. Você vai fazer com o clube o que fez com a oficina.

| Na oficina (o que você já fez) | No clube (o que você vai fazer) |
|---|---|
| `Equipamento`, com `Prensa` e `Torno` | `Espaco`, com `Quadra` e `Piscina` |
| Chegou o equipamento surpresa | Chegou a pista de skate |
| O quadro de ferramentas, que não é máquina, também é inspecionado | O placar, que não é espaço, também é conferido |
| As ordens no `ordens.json` | As reservas no `reservas.json` |
| A ordem cria os seus serviços | O espaço cria os seus horários |
| A equipe recebe técnicos que já existem | O time recebe jogadores que já existem |

| Parte | Critério | Tempo previsto |
|---|---|---|
| 1 — Sem perguntar o tipo | CR01 | 40 min |
| 2 — As reservas que não somem | CR02 | 40 min |
| 3 — As linhas do diagrama | CR03 | 30 min |
| 4 — Arrumar um código | CR04 | 30 min |
| 5 — A dupla que travou | CR05 | 20 min, mais a observação |

<div style="break-before: page"></div>

## Parte 1 — Sem perguntar o tipo (CR01)

O docente entrega o projeto `Clube_ComIf`. Ele funciona, mas a classe `Espaco` tem um texto `Tipo`, e o método `Conferir` pergunta: é quadra? é piscina?

1. Execute e copie a tela. Até o passo 4, ela **não pode mudar**.
2. O que toda quadra e toda piscina têm em comum? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Transforme `Espaco` em uma classe **abstrata** só com isso. O `Conferir` fica nela **sem corpo**.
3. Crie as classes `Quadra` e `Piscina`. Cada uma guarda os dados dela e responde ao `Conferir` do seu jeito. Repare: o antigo `Limite` queria dizer duas coisas. Dê um nome certo para cada uma.
4. No `Program.cs`, crie os quatro objetos com as classes novas. O `foreach` não muda. Execute e compare.
5. **Chegou a pista de skate.** Crie `Pista`, com quantas rampas ela tem e quantas estão soltas. Uma rampa solta já interdita. A `PISTA-01` tem 5 rampas, com 1 solta:

```text
PISTA-01    INTERDITADA: 1 de 5 rampas soltas
```

6. Que arquivos você abriu no passo 5? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
7. **O placar também é conferido**, e ele **não é** um espaço. Escreva o contrato `IConferivel`, com o `Nome` e o `Conferir`. Faça `Espaco` e a classe nova `Placar` assinarem. O `PLACAR-01` tem 120 lâmpadas, com 118 acesas. Tudo cabe numa lista só:

```text
PLACAR-01   COM DEFEITO: 118 de 120 lâmpadas acesas
```

| Confira | Sim |
|---|---|
| Não existe mais o dado `Tipo`, nem `if` que pergunte o tipo | |
| `Pista` entrou sem mudar `Quadra` nem `Piscina` | |
| Um `foreach` só mostra os seis itens | |

**Explique ao docente:** por que o placar não herda de `Espaco`?

<div style="break-before: page"></div>

## Parte 2 — As reservas que não somem (CR02)

O docente entrega o projeto `Clube_Reservas`. A tela diz `3 reservas gravadas.`, mas é mentira: o `Gravar` e o `Carregar` estão vazios.

1. **Gravar.** Complete o método `Gravar` da classe `ArquivoDeReservas`: são duas linhas. Execute e abra o `reservas.json`. Quem já pagou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. **Carregar.** Complete o `Carregar`. No `Program.cs`, troque as linhas que criam as reservas por uma só, que carrega do arquivo.
3. Execute **duas vezes** e olhe o Caio. Ele tinha pagado. O que aconteceu? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Procure o motivo na classe `Reserva` e conserte. Dica: quem monta o objeto quando o arquivo é lido?
4. O arquivo já foi gravado com o dado errado. Corrija o `true` do Caio à mão e execute de novo.
5. **O arquivo com erro.** Trate a `JsonException`: um aviso com a linha e uma cópia, com `arquivo.GuardarCopia();`, que já está pronto.

**Teste.** Escreva **antes** o que espera:

| Teste | O que fazer | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Espero&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Apareceu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|---|
| R1 | Executar uma vez | <br><br> | |
| R2 | Executar de novo: as três reservas voltam iguais? | <br><br> | |
| R3 | No arquivo, trocar `Lina` por `Nara` e executar | <br><br> | |
| R4 | No arquivo, apagar a vírgula depois de `"Numero": 2` e executar | <br><br> | |

Depois do R4, onde estão as três reservas? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Explique ao docente:** por que a cópia é feita **antes** de o programa gravar de novo?

<div style="break-before: page"></div>

## Parte 3 — As linhas do diagrama (CR03)

O docente entrega o projeto `Clube_ParaDesenhar` e o arquivo `Clube_Diagrama_inicio.drawio`:

<img src="img/clube_inicio.png" alt="O diagrama do clube para completar: as caixas Espaco, Horario, Quadra, Piscina, Time e Jogador, sem nenhuma ligação. A Piscina está com linhas para preencher. À direita, quatro ligações soltas: dois triângulos de herança, uma composição e uma agregação" width="560">

1. Preencha a caixa `Piscina`, olhando o código.
2. **Dois erros** estão escondidos nas outras caixas: uma linha errada e uma linha que falta. Compare com o código:

| Caixa | O que estava errado ou faltando |
|---|---|
| <br> | |
| <br> | |

3. Prenda as quatro ligações. Para cada uma, escreva a linha do código que decidiu:

| Ligação | De qual para qual | A linha do código |
|---|---|---|
| Herança<br> | | |
| Herança<br> | | |
| Composição<br> | | |
| Agregação<br> | | |

4. O time acabou, e o clube apagou o `Time Azul`. O que acontece com os jogadores? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ E, se o clube fechar a `QUADRA-01`, o que acontece com os horários dela? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<div style="break-before: page"></div>

## Parte 4 — Arrumar um código (CR04)

O docente entrega o projeto `Clube_CodigoSujo`. Ele funciona, mas ninguém quer ler.

1. Execute e copie a tela. Ela **não pode mudar**.
2. Leia o `Program.cs` e preencha:

| O que procurar | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O que eu achei (linhas)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O que eu fiz&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| Nomes que não dizem nada | <br><br> | |
| O mesmo bloco escrito mais de uma vez | <br><br> | |
| Número da regra solto no meio do código | <br><br> | |

3. Arrume **uma coisa de cada vez** e execute depois de cada mudança.
4. O clube abriu uma modalidade nova: vôlei, 60 reais. Em quantas linhas você mexe agora? \_\_\_\_\_\_ E no código de antes? \_\_\_\_\_\_

**Explique ao docente** uma escolha: por que o preço foi para onde você pôs?

## Parte 5 — A dupla que travou (CR05)

> **O caso.** Duas pessoas fazem o sistema do clube. Uma digita rápido e refaz o que a outra escreveu, "para adiantar". A outra parou de falar e olha o celular. Faltam 30 minutos para entregar.

1. O que cada uma está fazendo que **atrapalha** a dupla? Escreva fatos, e não adjetivos.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

2. Escreva **uma frase** que a segunda pessoa poderia dizer agora, com respeito.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

3. Proponha um combinado para os 30 minutos: quem faz o quê, e quando trocam.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

4. Agora, **de verdade**: faça a próxima atividade em dupla que o docente indicar, usando o seu combinado. Ele observa e conversa com você no fim.

<div style="break-before: page"></div>

## Critérios (os mesmos da SA2)

| Critério | Atende quando... |
|---|---|
| CR01 | Herança, interface e polimorfismo são usados onde o problema pede: incluir a pista não exigiu mudar as classes que já existiam |
| CR02 | As reservas gravadas em JSON voltam iguais quando o programa é aberto de novo, e o arquivo com erro não derruba o programa |
| CR03 | O diagrama diferencia herança, agregação e composição e corresponde ao código |
| CR04 | Código limpo: sem repetição, sem sequência de `if` por tipo e com nomes que explicam (rubrica de 4 níveis) |
| CR05 | Ouve, divide as tarefas e resolve as divergências da dupla com respeito (rubrica de 4 níveis) |

**No fim de cada parte, uma conversa de 3 minutos:** você executa ou mostra, e responde à pergunta da parte.
