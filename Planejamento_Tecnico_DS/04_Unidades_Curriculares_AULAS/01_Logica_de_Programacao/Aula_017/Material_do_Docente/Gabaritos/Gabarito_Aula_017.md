# Gabarito — Aula 17 (LOG-A017) · v0.1

> **Uso exclusivo do docente. Não distribuir aos alunos.**
>
> As saídas abaixo são **reais**, de 24/12/2026:
>
> - os programas foram compilados e executados com o .NET SDK 10.0.100 (`_fontes/codigo_a017.py testar`): 16 programas, dos quais 12 são variações do painel;
> - os comandos do Git foram executados com o Git 2.51.2. Os códigos dos commits são diferentes em cada computador.
>
> **Os dados dos três serviços (seção 5) são das páginas oficiais, lidas em 24/12/2026.** Preço e plano mudam: reabra as páginas na véspera. Se a página estiver diferente, vale a página.
>
> Soluções prontas: pasta `Codigo`. Lista Q1 a Q6 e casos de dúvida: `../../Avaliacao/Criterios_e_Instrumentos_Aula_017.md`.

---

## 1. AT01 — O arquivo do time

#### Parte A

| Linha | O que devia estar | O que está |
|---|---|---|
| Horário | 10h | **9h** |
| Local | ginásio municipal | **quadra do bairro** |
| Goleira | Nina | **Nina** |

<img src="img/o_ultimo_apaga.png" alt="As três cópias saem do arquivo oficial. Cada uma muda uma linha. A última a voltar é a que fica" width="600">

**Deu diferente?** Alguém copiou **depois** de a pessoa 1 devolver o arquivo. Aí a cópia já tinha a mudança dela. É uma boa conversa: "por que com este trio deu certo?". Porque eles trabalharam um depois do outro, e não ao mesmo tempo.

#### Parte B

1. **Duas** mudanças sumiram. **Não**: todos fizeram a tarefa certa.
2. Não. Ele perguntou se queria **substituir o arquivo**, porque os dois têm o mesmo nome. O Windows não compara o que está dentro.
3. Uma parte do time chega às 9h na quadra do bairro. O jogo é às 10h, no ginásio.

#### Parte C

| Etapa | Letra |
|---|---|
| 1. Cópias manuais | **B** |
| 2. Sistema local | **D** |
| 3. Sistema centralizado | **A** |
| 4. Distribuído, com serviço na nuvem | **C** |

A dúvida é entre a 3 e a 4. A diferença é **onde está o histórico**: num servidor só ou em cada computador.

#### A demonstração: a nuvem avisa

No `computador_1`:

```text
> git add .
> git commit -m "Horário: 10h"
[main b5660a5] Horário: 10h
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To C:\LOG\Demonstracao17\nuvem.git
   d07adbb..b5660a5  main -> main
> git log --oneline
b5660a5 Horário: 10h
d07adbb Jogo de sábado
```

No `computador_2`:

```text
> git add .
> git commit -m "Local: ginásio municipal"
[main 503e646] Local: ginásio municipal
 1 file changed, 1 insertion(+), 1 deletion(-)
> git push
To C:\LOG\Demonstracao17\nuvem.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'C:\LOG\Demonstracao17\nuvem.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
> git log --oneline
503e646 Local: ginásio municipal
d07adbb Jogo de sábado
```

**O segundo push foi aceito?** Faltou o commit no `computador_1`, faltou o `git push` dele, ou os dois Terminais estão na mesma pasta. Apague `C:\LOG\Demonstracao17` e prepare de novo.

---

## 2. AT02 — As pistas e o caso

#### Parte A — A ordem

**F, C, H, A, E, B, G, D.** As letras das cartas estão embaralhadas de propósito.

| Ordem | Carta | Quando | O que ela mostra |
|---|---|---|---|
| 1ª | F — E-mail | segunda, 16h10 | A Renata corrigiu a leitura da última linha e mandou o programa por e-mail |
| 2ª | C — Bilhete | quarta, 9h | O Igor incluiu a P-09, a partir da versão da Renata, no computador da linha |
| 3ª | H — Livro do turno | quinta, 19h50 | O Sandro mudou o limite para 70 °C direto na linha |
| 4ª | A — Mensagem da supervisão | sexta, 17h20 | Pedido urgente: o nome da linha no título. O Sandro usa a cópia do pendrive |
| 5ª | E — Propriedades do arquivo | sexta, 17h38 | O arquivo da linha foi **substituído** por uma cópia da semana anterior |
| 6ª | B — Tela do painel | quarta seguinte, 13h55 | Um alerta só, o primeiro desde sábado |
| 7ª | G — Ordem de manutenção | quarta seguinte, 14h15 | A P-07 parou por aquecimento |
| 8ª | D — Grupo de mensagens | quarta seguinte, 15h02 | As acusações |

**A pegadinha:** há duas quartas-feiras. O bilhete do Igor (C) é da primeira. A pista que resolve é a frase "o primeiro aviso desde sábado", na carta B: ela só pode ser da semana seguinte.

**Palpite esperado:** a cópia antiga do pendrive apagou as correções da semana.

#### Parte C

1. Na **sexta, às 17h38**, quando o arquivo da linha foi substituído. Carta **E**.
2. **Não.** Na carta A, ele diz que tem o programa no pendrive, e não que a cópia é antiga. Na carta D, ele diz "eu só mudei o título". Ele acreditava nisso.
3. A **pessoa 3**, que copiou por último.

---

## 3. AT03 — O que a linha deixou de ver

#### Parte A

1. **1** alerta. 2. **10** alertas. 3. **9** alertas não apareceram; a P-07 passou de 70 °C já no **sábado** (72,5 °C).
4. **Não.** Sem mensagem, ninguém percebe. O painel parecia funcionar: abriu, com o título novo.

A versão da linha:

```text
PAINEL DE ALERTAS - Linha de estampagem
quarta: P-07 com 81,5 °C
Alertas: 1
```

A versão de quinta:

```text
PAINEL DE ALERTAS - Prensas
sábado: P-07 com 72,5 °C
domingo: P-07 com 74,0 °C
domingo: P-09 com 71,0 °C
segunda: P-07 com 76,5 °C
segunda: P-09 com 73,5 °C
terça: P-03 com 70,0 °C
terça: P-07 com 78,0 °C
terça: P-09 com 75,0 °C
quarta: P-07 com 81,5 °C
quarta: P-09 com 82,0 °C
Alertas: 10
```

<img src="img/alertas_por_versao.png" alt="As 15 leituras: uma avisada pelas duas versões e nove só pela de quinta" width="520">

#### Parte B — A comparação

```text
> git diff --no-index AT03_Painel_NaLinha\Program.cs AT03_Painel_DeQuinta\Program.cs
diff --git "a/AT03_Painel_NaLinha\\Program.cs" "b/AT03_Painel_DeQuinta\\Program.cs"
index 0a0254f..fa91d80 100644
--- "a/AT03_Painel_NaLinha\\Program.cs"
+++ "b/AT03_Painel_DeQuinta\\Program.cs"
@@ -3,20 +3,20 @@
 
 using System.Globalization;
 
-const int TemperaturaDeAlerta = 80;   // em °C
+const int TemperaturaDeAlerta = 70;   // em °C
 
 string[] linhas = File.ReadAllLines("maiores_do_dia.csv");
 int alertas = 0;   // contador
 
-Console.WriteLine("PAINEL DE ALERTAS - Linha de estampagem");
+Console.WriteLine("PAINEL DE ALERTAS - Prensas");
 
-for (int i = 1; i < linhas.Length - 1; i++)   // a linha 0 é o cabeçalho
+for (int i = 1; i < linhas.Length; i++)   // a linha 0 é o cabeçalho
 {
     string[] campos = linhas[i].Split(';');   // dia;maquina;temperatura
     string maquina = campos[1];
     double temperatura = Convert.ToDouble(campos[2], CultureInfo.InvariantCulture);
 
-    if (maquina == "P-03" || maquina == "P-07")
+    if (maquina == "P-03" || maquina == "P-07" || maquina == "P-09")
     {
         if (temperatura >= TemperaturaDeAlerta)
         {
```

**Quatro** linhas são diferentes. O **título** não é correção da semana: foi o pedido da supervisão.

| O que mudou | Quem corrigiu | O que o painel deixava de fazer |
|---|---|---|
| `TemperaturaDeAlerta`: 80 no lugar de 70 | Sandro, na quinta | Avisar entre 70 e 79,9 °C |
| `linhas.Length - 1` no `for` | Renata, na segunda | Ler a última linha do arquivo (a P-09 da quarta) |
| O `if` sem a `P-09` | Igor, na quarta | Olhar a prensa nova |

**Dúvidas que vão aparecer:**

- **"São oito linhas diferentes."** São quatro mudanças. Cada uma aparece duas vezes: com `-` e com `+`.
- **"Por que a linha do `for` tem `Length - 1`? Na Aula 11 a gente usava isso."** `Length - 1` é o número da **última posição**. Com `<`, o laço vai até `Length`. Com `< Length - 1`, ele para uma antes.

O Visual Studio também mostra a comparação, para o projetor:

<img src="img/vs_comparar.png" alt="A comparação dos dois arquivos no Visual Studio" width="600">

#### Parte C — Uma correção de cada vez

| Correção | O que apareceu |
|---|---|
| Nenhuma | **1** |
| 1. O limite do alerta | **6** |
| 2. A prensa nova | **9** |
| 3. A última linha do arquivo | **10** |

**Fez em outra ordem?** O fim é sempre 10, mas o meio muda. Resultados testados:

| O que está corrigido | Alertas |
|---|---|
| Só o limite | 6 |
| Só a prensa | 1 |
| Só a última linha | 1 |
| Limite e prensa | 9 |
| Limite e última linha | 6 |
| Prensa e última linha | 2 |
| As três | 10 |

Repare: **só a prensa** ou **só a última linha** não mudam nada na tela. As duas juntas mostram 1 alerta a mais. Quem corrige uma linha, executa e vê "1" pode achar que não adiantou.

#### Parte D

1. A do **limite**: de 1 para 6.
2. Resposta aberta. O esperado: conversando com cada um, lendo o e-mail, o bilhete e o livro, e refazendo de memória. Alguma coisa podia faltar, e ninguém saberia. Com um repositório, `git log` e `git diff` mostram tudo.

#### Erros testados

| O que o aluno faz | O que aparece |
|---|---|
| `temperatura > TemperaturaDeAlerta`, sem o `=` | 9 alertas: some a P-03 da terça, com 70,0 °C |
| `&&` no lugar de `\|\|` no `if` das prensas | 0 alertas: nenhuma máquina tem dois nomes ao mesmo tempo |
| `i <= linhas.Length` | Mostra os 10 e para com `IndexOutOfRangeException` |
| `i = 0` no `for` | `FormatException`: o cabeçalho não é número |
| O arquivo `.csv` fora da pasta | `FileNotFoundException` |
| `git diff` sem `--no-index`, com a pasta dentro de um repositório | Nada: o Git compara cada arquivo com o próprio histórico, e não um com o outro |
| Nome da pasta ou do arquivo errado | `error: Could not access '...'` |
| A tela do `git diff` ficou presa | Aperte `q` |

---

## 4. AT04 — Por que aconteceu, e a solução

#### Parte A — Um Quadro preenchido (exemplo)

**1. O que aconteceu, em três frases**

> Entre segunda e quinta, o painel recebeu três correções, cada uma feita por uma pessoa. Na sexta, uma cópia da semana anterior entrou por cima do programa da linha, e as correções se perderam sem aviso. Por cinco dias, o painel quase não avisou, e a P-07 parou por aquecimento.

**2. Por que aconteceu**

| Causas técnicas | Pista | Causas de comportamento | Pista |
|---|---|---|---|
| Havia várias cópias do programa: e-mail, pendrive, linha | F, A, E | A mudança de quinta foi anotada no livro, mas os colegas não foram avisados | H, D |
| Copiar por cima não avisa o que vai ser perdido | E | O pedido foi urgente, no fim da tarde de sexta, e ninguém conferiu a cópia | A |
| O programa era mudado direto no computador da linha | C, H | A equipe procurou um culpado antes de procurar a causa | D |
| Depois da mudança, testou-se só se o painel abria | B, D | Ninguém estranhou cinco dias sem alerta | B |
| Não havia histórico de quem mudou, quando e por quê | E, G | | |

**Outras respostas aceitas:** o painel não mostra a versão nem o limite que usa (é a AT06); não havia cópia de segurança regular; os três não combinaram onde fica a versão certa.

**Não aceite como causa:** "o Sandro", "falta de atenção", "falta de responsabilidade". Pergunte: "se fosse outra pessoa, na mesma sexta, com o mesmo pendrive, o que aconteceria?". O mesmo.

#### Parte B — De acusação para fato (exemplos; outras frases servem)

| Mensagem | Uma reescrita possível |
|---|---|
| 1. "Quem foi o irresponsável que mexeu no painel?" | "O painel mostrou um alerta só em cinco dias. Quem mudou o programa desde a semana passada? Preciso saber o que foi mudado." |
| 2. "Eu só mudei o título! Se vocês guardassem o arquivo direito, isso não acontecia." | "Na sexta, eu copiei o programa do meu pendrive para a linha. Podemos comparar com a versão de quinta?" |
| 3. "Até um aluno do primeiro dia acertaria isso." | "O limite está 700, e o combinado é 70. Pode corrigir antes de juntar?" |

**O que olhar:** (1) tem um fato que dá para conferir? (2) tem um pedido que dá para fazer? (3) sobrou algum adjetivo para a pessoa?

**Cuidado com a acusação disfarçada:** "O fato é que você não presta atenção" começa com "o fato é", mas continua sendo acusação.

#### Parte C — A solução adotada (exemplo)

| Medida | Que causa resolve | O que custa ou complica |
|---|---|---|
| 1. Repositório privado na nuvem | As várias cópias; a falta de histórico; a cópia por cima sem aviso | Todos precisam aprender o Git; depende da internet para enviar |
| 2. *Branch* e *pull request* | A mudança direto na linha; a mudança sem registro do motivo | Mais um passo em cada mudança |
| 3. Revisão de outra pessoa | O teste só de "abriu"; o erro de digitação (o 700, no segundo mês) | Demora (dois dias, em média, no primeiro mês); pode virar crítica à pessoa |

**Concordar:** "Em três meses, nenhuma correção se perdeu, e a revisão pegou o 700." **Discordar:** "Com três pessoas, a revisão obrigatória parou a equipe no domingo do primeiro mês. Eu usaria o repositório e deixaria a revisão só para mudança de limite."

**Outras soluções e o que elas não resolvem:**

| Solução | O que ela não resolve |
|---|---|
| Um pendrive só, na gaveta | Continua sem histórico. Se o pendrive quebrar, perde tudo. Duas pessoas não trabalham ao mesmo tempo |
| Uma pasta na rede da empresa | Copiar por cima continua sem aviso do que vai ser perdido |
| Só uma pessoa pode mudar o programa | Férias, turno da noite, urgência |
| Repositório sem revisão | O histórico existe, mas o 700 chegaria à linha |
| Cópia de segurança toda noite | Recupera o arquivo, mas não avisa que ele foi trocado |

As frases da seção 6 do caso **não têm resposta única**. Para "somos só três": o caso aconteceu com três pessoas.

---

## 5. AT05 — Que serviço esta empresa deve usar?

#### Parte A e parte 4 do Quadro: o que as páginas dizem (24/12/2026)

| Critério | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| **1. Pessoas, no plano gratuito, com repositório privado** | Colaboradores **sem limite** e repositórios privados sem limite, com um conjunto limitado de recursos | Até **5** usuários, com repositórios privados sem limite | Os **5** primeiros usuários são gratuitos; repositórios Git privados sem limite |
| **2. Revisão** | Solicitação de *pull* (*pull request*). Quem revisa discute, examina e aprova | *Pull request*. Quem revisa comenta e aprova (**Approve**) | Solicitação de *pull* (*pull request*). Quem revisa comenta e **vota** para aprovar ou rejeitar |
| **3. Combina com** | Planejamento do trabalho, testes automáticos (GitHub Actions) e outras etapas, no próprio site | **Jira**, que é da mesma empresa, a Atlassian | Azure Boards (tarefas), Azure Pipelines (testes e entrega) e outros, no Azure DevOps |
| **O site impede uma mudança sem aprovação, num repositório privado, sem pagar?** (carta 3) | **Não.** Revisor obrigatório e *branch* protegida, em repositório privado, estão no GitHub Pro | **Não.** Sem o plano Premium, o site só **avisa**; impedir é do Premium | **Há uma política:** "Exigir um número mínimo de revisores". A página lida não fala em plano pago |
| Curiosidade | — | — | Além do Git, oferece o TFVC, que é **centralizado** (AT01, Parte C, etapa 3) |

**Fontes, para a parte 6:** os endereços estão em `../../Atividades/Links_da_Pesquisa.md`. Os trechos de cada página estão em `../Ficha_de_Reserva_dos_Servicos.md`.

**Um cuidado com a carta 3.** A página das políticas do Azure Repos não diz que a função é paga nem que é gratuita. A resposta honesta do trio é: "a política existe; a página não cita plano pago; a empresa deve confirmar antes de decidir".

#### Parte C — O que os dados favorecem

| Carta | A exigência que decide | O serviço que os dados favorecem | O que se perde |
|---|---|---|---|
| **1. A equipe vai crescer** (7 pessoas, sem dinheiro, privado) | Caber sete pessoas sem pagar | **GitHub:** não há limite de colaboradores. Nos outros dois, a partir da sexta pessoa é preciso pagar | O site não obriga a revisão: a equipe precisa **combinar** |
| **2. As tarefas já estão no Jira** (3 pessoas) | A ligação com o Jira | **Bitbucket:** é da mesma empresa do Jira, e três pessoas cabem no gratuito | Se a equipe passar de cinco, começa a pagar. O site avisa, mas não impede uma mudança sem aprovação |
| **3. A revisão é obrigatória** (3 pessoas, sem dinheiro) | O site impedir a mudança sem aprovação | **Azure Repos:** a política existe, e três pessoas cabem no gratuito | O limite de cinco usuários gratuitos; confirmar a política antes de decidir |

**Outra escolha também pode estar certa**, com argumento e fonte. Exemplos:

- Carta 1, Bitbucket: "sete pessoas passam do plano gratuito" — **não atende**, porque o dinheiro é zero.
- Carta 2, GitHub: "o trio já conhece o GitHub, e a equipe pode ligar o Jira por fora" — aceito, se o trio disser que **não conferiu** essa ligação. Esta pesquisa também não conferiu.
- Carta 3, GitHub: "a equipe combina a revisão" — **não atende**: a carta diz que combinar de boca não basta.

#### Uma recomendação completa (carta 1)

> A empresa precisa de um repositório privado para sete pessoas, sem gastar no primeiro ano. Recomendamos o GitHub. Porque, segundo a página *Planos do GitHub*, o plano gratuito aceita colaboradores sem limite em repositórios privados, e porque a equipe já conhece o `git push` para ele. Com essa escolha, a empresa perde a revisão obrigatória pelo site, que está no plano pago: a regra precisa estar escrita no acordo da equipe.

#### Parte D

Ninguém está errado. Os **cenários** são diferentes: a mesma tabela pode levar a três respostas.

**Comentário que ajuda e comentário que não ajuda:**

| Não ajuda | Ajuda |
|---|---|
| "Ficou bom." | "O argumento do limite de cinco pessoas tem a fonte ao lado. Dá para conferir." |
| "Vocês erraram." | "A carta diz dinheiro zero. O que muda se entrarem mais três pessoas?" |

---

## 6. AT06 — O painel que diz o que está fazendo

```csharp
int conferidas = 0;   // contador: leituras das prensas do painel
        conferidas = conferidas + 1;
Console.WriteLine($"Limite do alerta: {TemperaturaDeAlerta} °C. Leituras conferidas: {conferidas} de {linhas.Length - 1}.");
```

As linhas novas, dentro do programa: o contador antes do `for`; a soma dentro do `if` das prensas, **antes** do `if` da temperatura; a mensagem no fim.

```text
PAINEL DE ALERTAS - Linha de estampagem
sábado: P-07 com 72,5 °C
domingo: P-07 com 74,0 °C
domingo: P-09 com 71,0 °C
segunda: P-07 com 76,5 °C
segunda: P-09 com 73,5 °C
terça: P-03 com 70,0 °C
terça: P-07 com 78,0 °C
terça: P-09 com 75,0 °C
quarta: P-07 com 81,5 °C
quarta: P-09 com 82,0 °C
Alertas: 10
Limite do alerta: 70 °C. Leituras conferidas: 15 de 15.
```

3. Com as três correções desfeitas, a última linha mostra:

```text
Limite do alerta: 80 °C. Leituras conferidas: 10 de 15.
```

4. A operadora veria "80 °C" e "10 de 15" no sábado e perguntaria: "o limite não era 70? Por que faltam cinco leituras?".

**Erros comuns:** somar `conferidas` dentro do `if` da temperatura (mostra 10 de 15 no programa certo, porque conta só os alertas); usar `linhas.Length` no total (mostra 15 de 16: contou o cabeçalho).

---

## 7. AT07 — A pesquisa passo a passo

| Lacuna | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| 1. Pessoas | ilimitadas (a página diz "colaboradores") | até 5 | 5 |
| 1. Repositórios privados | ilimitada, com recursos limitados | ilimitada | ilimitada |
| 2. O pedido se chama | solicitação de *pull* (*pull request*) | *pull request* | solicitação de *pull* (*pull request*) |
| 2. Quem revisa pode | discutir e examinar (também aprovar) | comentar e aprovar | comentar e votar (aprovar ou rejeitar) |
| 3. Ferramenta, para quê | planejamento, testes automáticos: acompanhar o trabalho e verificar cada mudança | Jira: controlar as tarefas | Azure Boards: planejar e acompanhar o trabalho |

---

## 8. Verificação do Material Teórico (seção 16)

1. Ela some: o segundo arquivo entra inteiro por cima do primeiro.
2. Porque ele compara só o **nome** do arquivo, e não o que está dentro.
3. `[rejected]`: recusa o envio e diz que há algo no remoto que falta aqui.
4. No centralizado, o histórico está num servidor. No distribuído, em cada computador.
5. Não. Só prova que ele não parou. É preciso conferir com uma resposta conhecida.
6. Que ela está só no segundo arquivo (ou na versão nova).
7. Não. Com outra pessoa no lugar, o problema aconteceria de novo.
8. Exemplo: "A tabela era para ontem e ainda não chegou. Você consegue mandar até as 10h?"
9. Não. `add`, `commit`, `push` e `clone` são do Git, e os três serviços usam o Git.
10. Título da página, endereço e data de acesso.
