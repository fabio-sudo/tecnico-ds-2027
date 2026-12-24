# O caso: a semana perdida

**LOG · SA4 · Aula 17 · leia depois do jogo das pistas (AT02, Parte B)**

> Empresa, pessoas, datas e números **fictícios**, criados para fins didáticos.

## 1. A equipe e o programa

A Metalúrgica Horizonte tem três técnicos de manutenção que também cuidam de programas pequenos: **Renata**, **Igor** e **Sandro**. Um desses programas é o **Painel de Alertas**. Ele lê um arquivo com a maior temperatura do dia de cada prensa e mostra as que passaram do limite. Toda manhã, a manutenção olha o painel e decide o que verificar.

O painel fica num computador ao lado da linha, com o código numa pasta. Cada técnico também tem a sua cópia: uma no e-mail, outra no pendrive.

## 2. A semana

- **Segunda.** A Renata percebeu que o painel não lia a última linha do arquivo. Corrigiu e mandou o programa por e-mail aos colegas.
- **Quarta.** Chegou uma prensa nova, a P-09. O Igor pegou a versão da Renata, incluiu a P-09 e colocou o programa no computador da linha.
- **Quinta.** A engenharia baixou o limite do alerta de 80 para 70 °C. O Sandro mudou o programa direto no computador da linha, testou e anotou no livro do turno. Não guardou cópia.
- **Sexta, no fim da tarde.** A supervisão pediu o nome da linha no título do painel, por causa de uma visita. O Sandro abriu a cópia que tinha no pendrive, feita na semana anterior, trocou o título e copiou por cima. O Windows perguntou se queria substituir o arquivo. Ele respondeu que sim. O painel abriu, com o título novo e sem nenhum erro.

## 3. Os cinco dias

De sábado a quarta, o painel quase não avisou nada. O primeiro alerta apareceu na quarta, às 13h55. Vinte minutos depois, a prensa P-07 parou por aquecimento. A linha ficou seis horas parada.

No grupo de mensagens da equipe, a conversa virou acusação.

Na quinta, a área de TI encontrou uma cópia do computador da linha, feita na noite da quinta-feira anterior. A Renata comparou os dois programas: as correções da semana estavam na cópia, e não na linha.

Foi sorte. A cópia fazia parte de um teste e seria apagada no dia seguinte.

<div style="break-before: page"></div>

## 4. O que a empresa fez

A empresa tomou três medidas:

1. **Repositório na nuvem.** O código do painel foi para um repositório privado, num serviço de versionamento. O computador da linha só recebe o que está lá.
2. **Branch e pull request.** Cada mudança é feita à parte, numa *branch*. Ela só entra na versão principal por um pedido, o *pull request*.
3. **Revisão.** Outra pessoa da equipe lê a mudança e aprova antes de ela entrar.

O caso não diz **qual serviço** a empresa escolheu. Isso é com vocês, na Atividade 5.

## 5. Os três meses seguintes

| Mês | O que aconteceu |
|---|---|
| 1º | Foram 9 mudanças, todas com autor, data e motivo. A aprovação demorava, em média, dois dias. Num domingo, a Renata mudou o programa direto no computador da linha, porque não havia quem aprovasse. |
| 2º | Na revisão, o Igor viu um limite digitado errado: 700, no lugar de 70. O erro não chegou à linha. Um dos técnicos reclamou de um comentário: "até um aluno do primeiro dia acertaria isso". |
| 3º | A equipe escreveu um acordo: aprovar em até um dia; comentar o código, e não a pessoa; em urgência, a mudança entra na hora e é revisada no dia seguinte. Nenhuma correção se perdeu. |

## 6. O que ainda se discute na empresa

- "Somos só três. Precisamos de tudo isso?"
- "Um pendrive só, guardado na gaveta, resolvia."
- "E quando a mudança é urgente?"
