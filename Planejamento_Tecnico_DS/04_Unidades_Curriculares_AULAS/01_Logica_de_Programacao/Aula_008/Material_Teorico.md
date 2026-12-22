# Aula 8 — Material teórico: a entrega da SA2, o classificador da P-07

**Lógica de Programação e Algoritmos (LOG) · SA2 — Alerta de condição da prensa P-07 (etapa 7: entrega)**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. Os programas deste material foram compilados e executados com o .NET SDK 10.0.100 em 22/12/2026. As telas do console e do Terminal são as saídas reais.

Hoje não há comando novo. Você revisa o que já sabe, num exemplo de videogame, e entrega o seu trabalho da SA2.

## 1. Onde estamos

| Aula | O que você fez na SA2 |
|---|---|
| 5 | Colocou o projeto da SA1 no Git e montou a tabela das faixas da P-07 |
| 6 | Desenhou o losango e programou a faixa CRÍTICO, com `if`, `else` e `\|\|` |
| 7 | Programou as três faixas e a recusa, fez o teste de mesa e achou o defeito da versão antiga |
| **8** | **Confere tudo, testa com a bateria de casos, explica e entrega** |

## 2. A revisão em quatro ideias

1. **Recuse primeiro.** Um valor que o sensor não mede não pode ser classificado. A recusa é a primeira pergunta.
2. **Do mais grave para o mais leve.** O programa para na primeira resposta Sim. Se a pergunta mais leve vier antes, a mais grave nunca aparece.
3. **Um sensor basta: use `||` (OU).** Com `&&` (E), os dois sensores teriam de estar ruins ao mesmo tempo.
4. **O limite entra na faixa.** "Maior **ou igual**" é `>=`. "Menor **ou igual**" é `<=`. Sem o igual, o valor exato do limite sai na faixa errada.

## 3. Exemplo resolvido — O controle do videogame (projeto `Codigo_Fonte/Exemplo_ControleDoVideogame`)

O console do videogame mede a bateria e o sinal do controle, de 0 a 100. A regra (fictícia):

| Ordem | Quando | A tela mostra |
|---|---|---|
| 1 | bateria ou sinal fora de 0 a 100 | `Leitura inválida: confira o controle.` |
| 2 | bateria ≤ 5 **ou** sinal ≤ 10 | `SEM JOGO: carregue ou chegue mais perto.` |
| 3 | bateria ≤ 20 **ou** sinal ≤ 40 | `ALERTA: salve o jogo.` |
| — | nenhuma das anteriores | `PRONTO: pode jogar.` |

É a mesma forma da P-07: duas leituras, uma recusa e três situações. Só muda o sentido: no controle, o perigo é o número **baixo**; por isso, `<=`.

```csharp
if (bateria < 0 || bateria > 100 || sinal < 0 || sinal > 100)
{
    Console.WriteLine("Leitura inválida: confira o controle.");
}
else if (bateria <= 5 || sinal <= 10)
{
    Console.WriteLine("SEM JOGO: carregue ou chegue mais perto.");
}
else if (bateria <= 20 || sinal <= 40)
{
    Console.WriteLine("ALERTA: salve o jogo.");
}
else
{
    Console.WriteLine("PRONTO: pode jogar.");
}
```

**Execuções reais:**

| Bateria | Sinal | A primeira pergunta com Sim | Saída |
|---|---|---|---|
| 80 | 90 | nenhuma | `PRONTO: pode jogar.` |
| 20 | 90 | 3ª: 20 ≤ 20 (o limite entra) | `ALERTA: salve o jogo.` |
| 21 | 41 | nenhuma | `PRONTO: pode jogar.` |
| 5 | 90 | 2ª: 5 ≤ 5 (basta a bateria) | `SEM JOGO: carregue ou chegue mais perto.` |
| 60 | 10 | 2ª: 10 ≤ 10 (basta o sinal) | `SEM JOGO: carregue ou chegue mais perto.` |
| 100 | 101 | 1ª: 101 > 100 | `Leitura inválida: confira o controle.` |

**O fluxograma**, na mesma ordem do código (`Atividades/drawio/Exemplo_ControleDoVideogame.drawio`):

![Fluxograma do controle do videogame, com três losangos em cascata](img/exemplo_controle_do_videogame_diagrama.png)

## 4. Defeitos que se parecem

Dois programas podem errar o **mesmo** caso por motivos **diferentes**. Por isso, olhar só a tela não basta: é preciso ler as condições.

| Defeito | O que acontece | Como procurar no código |
|---|---|---|
| As perguntas estão na ordem trocada | A situação mais grave não aparece | A mais grave vem logo depois da recusa? |
| `&&` no lugar de `\|\|` | Com um sensor só ruim, o programa não avisa | Leia em voz alta: "um **ou** o outro" |
| Faltou o igual (`>` ou `<`) | Só o valor exato do limite sai errado | Teste o número do limite |
| A recusa está no lugar errado, ou não existe | Um valor impossível recebe uma faixa | A recusa é o primeiro `if`? |

Os quatro defeitos compilam sem erro. Quem encontra é o **teste**.

## 5. A bateria de casos de teste

Uma **bateria de casos** é um conjunto de entradas escolhidas, com o resultado certo de cada uma, para conferir um programa. Uma boa bateria tem:

- os **limites** de cada faixa (na P-07: 70, 85, 7 e 11);
- valores **logo abaixo** de cada limite;
- os **extremos do sensor** e valores fora dele;
- um caso comum, longe dos limites.

**Como usar:** escreva primeiro o resultado **pela regra**, à mão. Depois execute e compare. Se você executar antes, a tendência é aceitar o que apareceu.

Na prova, você faz isso com os 8 casos da Parte B. Depois, o docente testa o seu programa com a bateria dele.

## 6. O que é entregue na SA2

A entrega é o seu **repositório** (`LOG\Aula04\SA1_FechamentoTurno`) e as folhas do caderno.

| Critério da SA2 | O que se espera | Onde está |
|---|---|---|
| CR01 | O programa classifica certo **todos** os casos da bateria, inclusive os limites | `SA2_AlertaP07` e a tabela da Parte B |
| CR02 | As condições usam o operador certo: qualquer um dos sensores aciona a faixa | `SA2_AlertaP07\Program.cs` |
| CR03 | O fluxograma tem os losangos com Sim e Não, na mesma ordem do código | `SA2_Fluxograma_P07.drawio` |
| CR04 | O defeito da versão antiga foi localizado com o depurador, com a linha e a causa | O relato da Aula 7 |
| CR05 | O repositório tem pelo menos 4 commits com mensagens que dizem o que mudou | `git log --oneline` |
| CR06 | Você explica a regra e a **ordem** das perguntas | Parte C da prova e a conversa com o docente |

Os textos completos dos critérios estão na situação de aprendizagem LOG-SA2, seção 14.

## 7. O commit da entrega

Depois de tudo conferido, acrescente no topo do `Program.cs` da SA2 uma linha com o seu nome e grave a última versão. Saídas reais, com a aluna fictícia Ana Souza (sem as linhas de dica do `git status`):

```text
> git status
On branch master
Changes not staged for commit:
        modified:   SA2_AlertaP07/Program.cs

> git add .
> git commit -m "Versão entregue da SA2"
[master cea9577] Versão entregue da SA2
 1 file changed, 1 insertion(+)
```

O histórico completo de quem fez todas as etapas tem 9 commits:

```text
cea9577 Versão entregue da SA2
7d68cbe Fluxograma com as três faixas e a recusa
1a2a49e Recusa leituras fora da faixa do sensor
c6e0bcd Classifica a leitura em CRÍTICO, ATENÇÃO ou NORMAL
f88d748 Classifica a leitura da P-07 em CRÍTICO ou não
29e8ebe Fluxograma da faixa CRÍTICO da P-07
3d7e135 Mostra as horas efetivas
d0c38cc Acrescenta o nome da autora no cabeçalho
14977e1 Versão entregue da SA1
```

Os códigos do começo da linha são diferentes em cada computador. O que vale é a mensagem.

**O que não foi gravado com commit não faz parte da entrega.** Antes de chamar o docente, o `git status` deve mostrar `nothing to commit, working tree clean`.

## 8. Onde isso aparece na indústria

- **Teste antes de usar:** um programa que avisa uma parada de máquina é testado com casos conhecidos antes de ir para a produção.
- **Quem testa não é só quem escreveu:** outra pessoa aplica a bateria. Ela não sabe o que o programador "quis dizer": só vê o resultado.
- **Entrega com histórico:** a versão entregue fica marcada no repositório. Se aparecer um problema, a equipe sabe o que mudou e quando.

## 9. Resumo

- A decisão da P-07: **recusa**, **CRÍTICO**, **ATENÇÃO**, **NORMAL**, nessa ordem.
- `||` porque basta um sensor; `>=` porque o limite entra na faixa.
- O mesmo sintoma pode ter causas diferentes: leia as condições.
- A bateria confere o programa: primeiro a regra, depois a execução.
- A entrega é o que está gravado no repositório.

## 10. Palavras novas

| Palavra | O que é |
|---|---|
| Bateria de casos | Conjunto de entradas com o resultado certo, para conferir um programa |
| Sintoma | O que aparece errado na tela |
| Causa | A linha ou a condição que faz o resultado sair errado |
| Critério de avaliação | O que o docente confere para dizer se o trabalho atende |
| Evidência | O que mostra que você fez: o arquivo, a folha, o histórico |

## 11. Verifique o que aprendeu

1. No controle do videogame, com bateria 21 e sinal 10, o que aparece? Qual foi a primeira pergunta com Sim?
2. Por que a regra do controle usa `<=` e a da P-07 usa `>=`?
3. Na P-07, a leitura 45,0 °C e 11,0 mm/s é de que faixa? Que sensor decidiu?
4. Um programa da P-07 mostra ATENÇÃO com 85,0 °C e 3,0 mm/s. Escreva **dois** defeitos diferentes que causam isso.
5. Por que se escreve o resultado pela regra **antes** de executar o caso?
6. O seu programa está certo, mas o `git status` mostra `modified: SA2_AlertaP07/Program.cs`. O que falta fazer?
