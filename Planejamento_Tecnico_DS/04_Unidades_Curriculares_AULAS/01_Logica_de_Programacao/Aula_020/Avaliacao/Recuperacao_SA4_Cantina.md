# Recuperação da SA4 — A cantina do time

**Lógica de Programação e Algoritmos (LOG) · SA4 · Recuperação paralela (MSEP p. 157-158)**

> Empresa, times, pessoas, preços e dados **fictícios**, criados para fins didáticos. Material entregue pelo docente só aos alunos que vão fazer a recuperação. As datas são combinadas com o docente e seguem o Regimento da unidade e o calendário da escola.

Nome: ______________________________________ Data de início: \_\_\_\_/\_\_\_\_/\_\_\_\_\_\_

| O docente marca | Parte | Critério | Tempo previsto | Entregar até |
|---|---|---|---|---|
| ( ) | 1 — O *pull request* completo | CR01 | 15 min | |
| ( ) | 2 — O conflito do estoque | CR02 | 25 min | |
| ( ) | 3 — O parecer do clube de robótica | CR03 | 40 min | |
| ( ) | 4 — A revisão da nota do lanche | CR04 | 20 min | |
| ( ) | 5 — A conversa | CR05 | 15 min | |

**Faça só as partes marcadas.** Cada uma funciona sozinha.

## Roteiro de estudo (antes de começar)

| Parte | Releia no Material Teórico | Consulte |
|---|---|---|
| 1 | Aula 18, seções 4 a 7 e 12 | Guia do Git, seções 30 a 35 |
| 2 | Aula 19, seções 4 a 9 | Guia do Git, seções 41 a 45; a Lista da Mesclagem |
| 3 | Aula 20, seções 3 a 6 | `Links_da_Pesquisa.md`, da Aula 17; a Lista do Parecer |
| 4 | Aula 14, seções 5 a 8; Aula 18, seções 9 a 11 | A Lista do Revisor |
| 5 | Aula 19, seção 12 | — |

## Parte 1 — O *pull request* completo (CR01)

O docente marca **um** dos dois caminhos:

( ) **Completar.** Abra o seu *pull request* da Aula 18, 19 ou 20. O título e a descrição podem ser editados, e os comentários podem ser respondidos, mesmo depois de juntado. Complete o que o docente anotou:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

( ) **Fazer outro.** No repositório do trio:

1. `git switch main`, `git pull` e `git switch -c como-executar`.
2. No fim do `README.md` da pasta principal, escreva a seção `## Como executar`, com os passos para quem nunca viu o programa.
3. Grave, envie (`git push -u origin como-executar`) e abra o *pull request*, com título e as três partes da descrição: o que mudou, por que e como testei.
4. O docente deixa um comentário. Corrija ou explique, e **responda**.

## Parte 2 — O conflito do estoque (CR02)

A cantina do time vende açaí. O programa avisa quando é hora de comprar copos. No mesmo dia, duas pessoas mudaram o mesmo método:

- na `main`, a Ana criou o aviso **PEDIR**, para o copo não acabar no fim de semana;
- na *branch* `aviso-ok`, o Bruno trocou `normal` por **OK**, porque ninguém entendia "normal".

Os dois pedidos estão certos. O `README.md` diz o que a cantina espera.

1. Crie a pasta `LOG\Recuperacao_SA4` e copie para ela o arquivo `estoque_da_cantina.bundle`. É um repositório inteiro guardado num arquivo só: o Git clona sem internet.
2. No Terminal, nessa pasta:

```text
git clone estoque_da_cantina.bundle
cd estoque_da_cantina
git config user.name "Seu Nome"
git config user.email "seu.email@exemplo.com"
git switch aviso-ok
git merge main
```

3. Apareceu `CONFLICT`. Abra `Estoque\Estoque.csproj` no Visual Studio.
4. **Antes de mexer**, use a tabela do `README.md` e preencha "Deve ser":

| Copos | Deve ser | Apareceu |
|---|---|---|
| 4 | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 10 | | |
| 11 | | |
| 20 | | |
| 21 | | |

5. Resolva: **ler, escrever, executar, gravar**. Sem marcas, sem erros e sem avisos.
6. Grave: `git add .` e `git commit -m "Junta a main: PEDIR e OK"`.
7. Mostre ao docente o `git log --oneline --graph` e a tela. O docente aponta um valor da tabela, e você mostra em que `return` ele sai. **Não há envio.**

<div style="break-before: page"></div>

## Parte 3 — O parecer do clube de robótica (CR03)

> **O cenário.** O clube de robótica da escola tem **4 pessoas**, não tem dinheiro e quer o código **privado**. As tarefas do clube já são organizadas no **Azure Boards**. O clube pergunta: que serviço usar para guardar o código?

Escreva um parecer de **uma página**, sozinho(a), num arquivo `parecer_robotica.md` ou à mão:

1. **O que o clube precisa**, em duas frases.
2. **A tabela:** os três serviços e **pelo menos três critérios**, com o número da fonte em cada dado. Nenhuma casa vazia.
3. **A recomendação**, com um porquê que usa um dado da tabela.
4. **O que o clube perde** com a escolha.
5. **As fontes:** título, endereço e data em que você abriu a página.

O parecer do trio pode ser consultado, mas o cenário é outro: **a resposta pode mudar**.

## Parte 4 — A revisão da nota do lanche (CR04)

O programa funciona. Ele mostra `Nina: R$ 22,68` e `Leo: R$ 8,40`. Alguém quer acrescentar mais uma pessoa e pediu a sua revisão. Quem compra R$ 20 ou mais tem 10 % de desconto.

```text
 1  // A conta do açaí depois do treino.
 2  int a = 3;
 3  int b = 1;
 4  
 5  double x = a * 8.40;
 6  if (x >= 20)
 7  {
 8      x = x * 0.9;
 9  }
10  Console.WriteLine($"Nina: R$ {x:F2}");
11  
12  double y = b * 8.40;
13  if (y >= 20)
14  {
15      y = y * 0.9;
16  }
17  Console.WriteLine($"Leo: R$ {y:F2}");
```

Escreva **três comentários**: dois sobre problemas de código limpo e um sobre o que está bom.

| | Problema 1, na linha \_\_\_\_ | Problema 2, na linha \_\_\_\_ |
|---|---|---|
| **Vi** | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br>&nbsp; | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br>&nbsp; |
| **Por quê** | <br><br>&nbsp; | |
| **Sugestão** | <br><br>&nbsp; | |

**O que está bom, e por quê:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

As três regras: o nome diz o que é; sem número solto; método curto, sem bloco repetido.

## Parte 5 — A conversa (CR05)

1. Reescreva as três mensagens. Quem recebe precisa saber **o que fazer** e não pode se sentir acusado:

| A mensagem | Como eu diria |
|---|---|
| "Quem foi que mexeu no meu método?" | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br>&nbsp; |
| "Esse código tá horrível, refaz." | <br><br>&nbsp; |
| "Já juntei. Você demorou muito." | <br><br>&nbsp; |

2. **Conte ao docente**, em particular, uma situação da SA4: um comentário difícil que você fez ou recebeu. O que aconteceu? O que faria diferente?
3. **Combine** uma coisa para observar na próxima atividade em equipe: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## Critérios (os mesmos da SA4)

| Critério | Texto |
|---|---|
| CR01 | Abre *pull request* com título e descrição da mudança e responde aos comentários da revisão. |
| CR02 | Resolve o conflito de mesclagem preservando as duas alterações corretas e o programa volta a compilar e passar nos casos de teste. |
| CR03 | O parecer compara os três serviços em pelo menos três critérios e cita as fontes consultadas. |
| CR04 | A revisão de código aponta problemas de código limpo com sugestões concretas (rubrica de 4 níveis, Aula 18). |
| CR05 | Inteligência emocional: dá e recebe feedback de revisão com respeito e trata o conflito sem atribuir culpa (rubrica de 4 níveis, Aula 20). |

**No fim, uma conversa de 5 minutos:** você mostra o que fez, e o docente pergunta sobre um trecho.
