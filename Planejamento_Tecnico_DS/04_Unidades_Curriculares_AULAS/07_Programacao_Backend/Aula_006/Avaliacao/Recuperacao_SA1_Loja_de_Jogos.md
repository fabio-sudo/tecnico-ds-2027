# Recuperação da SA1 — A loja de jogos

**Programação Back-End (BE) · SA1 · Recuperação paralela (MSEP p. 157)**

> Loja, jogos, preços e pessoas **fictícios**, criados para fins didáticos. Material entregue pelo docente só aos alunos que vão fazer a recuperação. As datas são combinadas com o docente e seguem o Regimento da unidade e o calendário da escola.

Nome: ______________________________________ Data de início: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

| O docente marca | Parte | Critério | Entregar até |
|---|---|---|---|
| ( ) | 1 — Objetos no lugar dos vetores | CR01 | |
| ( ) | 2 — Os dados protegidos | CR02 | |
| ( ) | 3 — O diagrama de classes | CR03 | |
| ( ) | 4 — Arrumar um código | CR04 | |
| ( ) | 5 — De quem é este dado? | CR05 | |

## O caso

Uma loja de jogos guarda os jogos e os pedidos em **vetores paralelos**, como a oficina fazia na Aula 1. Você vai fazer com a loja o mesmo que fez com a oficina.

| Na oficina (o que você já fez) | Na loja (o que você vai fazer) |
|---|---|
| A máquina: nome, limite, ano, leitura, status | O jogo: título, preço, quantas caixas há na loja |
| A ordem de serviço, com a ficha da máquina | O pedido, com a ficha do jogo |
| Aberta, Em andamento, Concluída | Aberto, Entregue, Cancelado |
| O limite vai de 1 a 150 °C | O preço vai de 1 a 500 reais |
| Só uma ordem Em andamento pode ser concluída | Só um pedido Aberto pode ser entregue ou cancelado |

<div style="break-before: page"></div>

## Roteiro de estudo (antes de começar)

Estude só as linhas das partes marcadas. Leve as dúvidas para o atendimento com o docente.

| Parte | Releia no Material Teórico | Olhe de novo |
|---|---|---|
| 1 | Aula 1, seções 3 a 10; Aula 2, seções 3 a 8; Aula 4, seção 7 | A sua classe `Maquina` |
| 2 | Aula 3, seções 3 a 8; Aula 4, seções 2 a 8 | A sua classe `OrdemDeServico` |
| 3 | Aula 5, seções 3 a 12 | O seu diagrama da oficina |
| 4 | Aula 6, seções 3 e 4 | As quatro cartas da AT01 |
| 5 | Aula 1, seção 12; Aula 6, seção 9 | A Parte C da sua prova |

## Parte 1 — Objetos no lugar dos vetores

O docente entrega o projeto `Loja_Vetores`.

1. Execute e copie a tela. No fim da Parte 1, ela tem de ser **a mesma**.
2. Escreva a classe `Jogo`, com o título, o preço e as caixas, o construtor e o método `Vender()`, que tira uma caixa.
3. Troque os três primeiros vetores por três objetos e um vetor de `Jogo`. Execute.
4. A Corrida na Lua chegou com **4** caixas. Uma foi vendida para a Rita: crie com 4 e use `Vender()`.
5. Escreva a classe `Pedido`: o número, o cliente, **a ficha do jogo** e o status, que nasce `Aberto`. Ela sabe `Entregar()` e `Cancelar()`.
6. Troque os outros vetores. A Rita já recebeu o pedido dela.

| Confira | Sim |
|---|---|
| Não sobrou nenhum vetor de texto ou de número | |
| O título do jogo aparece uma vez só no programa | |
| A tela é igual à do começo | |

<div style="break-before: page"></div>

## Parte 2 — Os dados protegidos

Continue o seu projeto. Se você não fez a Parte 1, o docente entrega o `Loja_PartidaDaParte2`.

1. Ninguém grava um dado de fora da classe.
2. O preço vai de 1 a 500 reais. O número da regra tem nome.
3. Sem caixa na loja, não dá para vender.
4. O status é uma lista fechada: `Aberto`, `Entregue`, `Cancelado`.
5. Só um pedido Aberto pode ser entregue ou cancelado.

**Teste.** Cada linha entra logo depois de `pedido1.Entregar();`, uma de cada vez. Escreva **antes** o que espera: aceita, recusa ou não compila.

| Teste | A linha | Espero | Apareceu | Confere? |
|---|---|---|---|---|
| R1 | `corrida.Preco = 1;` | | | |
| R2 | `Jogo teste = new Jogo("Jogo de teste", 0, 1);` | | | |
| R3 | `Jogo teste = new Jogo("Jogo de teste", 500, 1);` | | | |
| R4 | `Jogo teste = new Jogo("Jogo de teste", 501, 1);` | | | |
| R5 | `vila.Vender();` | | | |
| R6 | `pedido1.Entregar();` | | | |
| R7 | `pedido1.Cancelar();` | | | |
| R8 | `pedido2.Cancelar();` | | | |

<div style="break-before: page"></div>

## Parte 3 — O diagrama de classes

O docente entrega o arquivo `Loja_Diagrama_inicio.drawio`, com as caixas vazias. Use o **seu** código. Se você não fez a Parte 2, ele entrega também o projeto `Loja_ParaDesenhar`.

1. Preencha as três caixas: `Jogo`, `Pedido` e a lista do status.
2. Prenda a seta e leia nos dois sentidos.
3. Conte e compare:

| Conte | No código | No diagrama |
|---|---|---|
| Dados do `Jogo` | | |
| Métodos do `Jogo`, com o construtor | | |
| Dados do `Pedido` | | |
| Métodos do `Pedido`, com o construtor | | |
| Valores da lista | | |

4. Salve em `Diagramas`, dentro do projeto, e exporte a imagem.

## Parte 4 — Arrumar um código

O docente entrega o projeto `Loja_CodigoSujo`. Ele funciona, mas só quem escreveu entende. Se você já fez a Parte 1, arrume o **seu** código.

1. Execute e copie a tela. Ela **não pode mudar**.
2. Arrume uma regra de cada vez e execute depois de cada mudança.

| Regra | O que você achou (linha)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | O que você fez&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| O nome explica | | |
| O método é curto e faz uma coisa só | | |
| A classe tem um assunto só | | |

**Explique ao docente** uma escolha: por que você separou essa classe em duas?

## Parte 5 — De quem é este dado?

| Dado | Onde eu colocaria | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Por quê&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |
|---|---|---|
| A idade mínima para jogar<br><br> | | |
| O dia da entrega<br><br> | | |
| O telefone do cliente<br><br> | | |
| O preço que a Rita pagou<br><br> | | |

Por que o pedido guarda a **ficha** do jogo, e não só o título?

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Critérios (os mesmos da SA1)

| Critério | Atende quando... |
|---|---|
| CR01 | As classes reúnem os dados e os métodos do assunto, e o programa usa objetos no lugar dos vetores paralelos |
| CR02 | A tentativa de gravar valor inválido é recusada em todos os casos da tabela de testes |
| CR03 | O diagrama mostra classes, atributos, métodos e visibilidade e corresponde ao código entregue |
| CR04 | Código limpo: nomes que explicam, métodos curtos e uma responsabilidade por classe (rubrica de 4 níveis, Aula 6) |
| CR05 | Separa o problema em partes e explica por que cada dado ficou em cada classe (rubrica de 4 níveis, Aula 6) |

**No fim, uma conversa de 5 minutos:** você executa, o docente pede um teste novo e pergunta sobre um trecho do código.
