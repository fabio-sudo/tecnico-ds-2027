# Aula 17 — Material teórico: trabalhar em equipe no mesmo código

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Empresa, pessoas e dados **fictícios**, criados para fins didáticos. As respostas do Git são reais, de testes feitos com o Git 2.51.2 em 24/12/2026.

## 1. Até aqui, um repositório para cada pessoa

Na SA3, o Monitor de Turno era só seu. Você gravava com `git commit`, enviava com `git push` e ninguém mais mexia.

Na empresa, quase nunca é assim. Três, dez ou cem pessoas mudam o **mesmo** programa, no mesmo dia. Nesta aula, você estuda um caso em que isso deu errado. Nas próximas, vai trabalhar com o seu trio num repositório só.

| Aula | O que acontece |
|---|---|
| **17** | O caso: por que deu errado, o que a empresa fez e que serviço usar |
| 18 | Cada mudança numa *branch*, com um *pull request* e revisão |
| 19 | Duas mudanças na mesma linha: o conflito |
| 20 | O parecer técnico e o acordo de trabalho |

## 2. Um arquivo, várias pessoas

Imagine uma planilha com a lista do churrasco do time. Você baixa a planilha e muda o refrigerante. Um colega baixa a mesma planilha e muda o horário. Os dois devolvem o arquivo.

O segundo arquivo **não sabe** que o primeiro existiu. Ele entra por cima e leva embora a mudança do refrigerante.

Repare em três coisas:

1. **Ninguém errou a sua parte.** Cada um mudou a linha certa.
2. **O computador não avisou o que ia ser perdido.** Ele só perguntou se podia trocar um arquivo pelo outro, porque os dois têm o mesmo nome.
3. **Não ficou registro.** Quem abre a planilha no domingo não sabe que faltou alguma coisa.

Copiar por cima troca o arquivo **inteiro**, e não só a linha que mudou.

## 3. O serviço na nuvem avisa

Com um repositório na nuvem, duas pessoas também podem mudar a sua cópia ao mesmo tempo. A diferença está na hora de enviar:

<img src="img/a_nuvem_avisa.png" alt="No pendrive, o segundo arquivo entra e apaga a mudança do primeiro, sem aviso. Na nuvem, com o Git, o segundo envio é recusado" width="620">

O segundo `git push` é recusado:

```text
> git push
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'C:\LOG\Demonstracao17\nuvem.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. (...)
```

Em português: "o remoto tem trabalho que você ainda não tem aqui". Nada foi apagado: nem o que está na nuvem, nem o que está no seu computador.

> **A recusa protege.** Ela aparece antes de alguém perder trabalho. O que fazer depois dela é assunto das Aulas 18 e 19. Por enquanto, a regra é: **nunca** use `git push --force` para passar por cima.

## 4. Quatro jeitos de guardar versões

Na Aula 5, você viu como o controle de versão evoluiu. Veja de novo, agora pensando numa **equipe**:

| Etapa | Onde ficam as versões | E quando duas pessoas mudam? |
|---|---|---|
| **Cópias manuais** | Em arquivos com nomes parecidos: `lista_final`, `lista_final2` | O arquivo inteiro é trocado. Ninguém sabe qual é o certo |
| **Sistema local** | Num banco de versões, num computador só | O histórico existe, mas só naquele computador |
| **Sistema centralizado** | Num servidor. Cada pessoa recebe uma versão dos arquivos | A equipe vê o que os outros fazem. Se o servidor para, ninguém grava |
| **Sistema distribuído**, como o Git | O histórico inteiro em **cada** computador, e também no serviço | Cada um grava mesmo sem internet. O envio que passaria por cima é recusado |

A empresa do caso estava na **primeira** etapa.

## 5. Um programa sem erro também pode estar errado

Existem três tipos de problema num programa:

| Tipo | Quem avisa? | Exemplo |
|---|---|---|
| **Não compila** | O Visual Studio, antes de executar | Falta um `;` |
| **Para no meio** | O programa, com uma mensagem | `FormatException`, com uma letra no lugar do número |
| **Executa e mostra o resultado errado** | **Ninguém** | A conta usa o limite do mês passado |

O terceiro é o mais perigoso: a tela aparece bonita. Só dá para descobrir com um **teste** em que você já sabe a resposta. "Ontem houve três alertas. O programa mostra três?"

Por isso, depois de qualquer mudança, executar e ver que "abriu" não basta. É preciso conferir **uma resposta conhecida**.

## 6. Comparar dois arquivos com o Git

Você já usou o `git diff` para ver o que mudou desde o último commit. Ele também compara **dois arquivos quaisquer**, mesmo fora de um repositório:

```text
git diff --no-index PRIMEIRO SEGUNDO
```

Um exemplo, com duas versões da lista do churrasco:

```text
> git diff --no-index lista_antes.txt lista_depois.txt
diff --git a/lista_antes.txt b/lista_depois.txt
index 1c7c260..da0e211 100644
--- a/lista_antes.txt
+++ b/lista_depois.txt
@@ -1,4 +1,4 @@
 CHURRASCO DO TIME
 Quando: domingo, 12h
-Refrigerante: 4 garrafas
+Refrigerante: 6 garrafas
 Quem leva o gelo: Leo
```

| O que aparece | Quer dizer |
|---|---|
| `---` e `+++`, no começo | O nome do primeiro e do segundo arquivo |
| Linha com `-` | Está só no **primeiro** |
| Linha com `+` | Está só no **segundo** |
| Linha sem sinal | Está igual nos dois |
| Nada | Os dois arquivos são iguais |

Uma linha mudada aparece **duas vezes**: como era e como ficou. O passo a passo está no Guia do Git, seção 29.

## 7. Causa técnica e causa de comportamento

Um problema de equipe quase nunca tem uma causa só. Separe em dois grupos:

- **Causa técnica:** o que, no jeito de guardar, testar e entregar, deixou o erro acontecer.
- **Causa de comportamento:** o que as pessoas fizeram, ou deixaram de combinar.

#### Exemplo: o time que chegou na quadra errada

| Causa técnica | A prova | Causa de comportamento | A prova |
|---|---|---|---|
| O endereço estava em três mensagens diferentes | As três mensagens | Quem mudou a quadra não avisou o goleiro | O goleiro foi à quadra antiga |
| Não havia um lugar único para olhar | Cada um abriu uma mensagem | Ninguém confirmou na véspera | Nenhuma mensagem na sexta |

Repare: **nenhuma causa é o nome de uma pessoa.** "Foi o Leo" não é causa. Se o Leo sair do time, o endereço continua em três lugares, e o erro acontece de novo.

Para achar a causa, pergunte: "**o que precisaria ser diferente para isso não acontecer, mesmo com outra pessoa?**"

## 8. De acusação para fato

Quando algo dá errado, a primeira frase costuma ser uma acusação. Ela não ajuda: quem é acusado se defende, e o problema continua.

Uma frase útil tem duas partes:

1. **O fato:** o que aconteceu, com lugar e hora, sem adjetivo para a pessoa.
2. **O pedido:** o que você quer que seja feito agora, e dá para fazer.

| Acusação | Fato e pedido |
|---|---|
| "Você nunca marca ninguém!" | "No segundo gol, o ala ficou livre. Quem marca o lado direito agora?" |
| "Você estragou o nosso trabalho." | "A tabela do slide 3 ficou sem a coluna do total. Você consegue colocar até amanhã?" |

E quando a acusação é com **você**? Três passos:

1. Respire e **separe** o fato do tom. "O que ele diz que aconteceu?"
2. Se o fato é verdade, **diga** que é. "É verdade, eu copiei por cima."
3. Diga o **próximo passo**. "Vou comparar com a cópia antiga agora."

Isso não é concordar com a falta de respeito. Se a pessoa continuar ofendendo, chame quem coordena a equipe.

> Falar do código, e não da pessoa, vai ser a regra da revisão na Aula 18.

## 9. As três medidas da empresa

A empresa do caso mudou o jeito de trabalhar:

<img src="img/solucao_adotada.png" alt="A linha principal é a versão que a fábrica usa. A mudança é feita à parte, numa branch. Outra pessoa lê e aprova no pull request, e só então a mudança entra" width="640">

| Nº | Medida | Em uma frase |
|---|---|---|
| 1 | **Repositório** privado na nuvem | Um lugar só, com o histórico: quem mudou, quando e por quê |
| 2 | ***Branch*** | A mudança é feita à parte, e a versão que funciona continua funcionando |
| 3 | ***Pull request*** com **revisão** | Um pedido para juntar a mudança. Outra pessoa lê, comenta e aprova |

*Pull request* quer dizer, mais ou menos, "pedido para puxar". Quem faz a mudança **pede**, e quem revisa responde.

Num estudo de caso, a solução já está contada. O seu trabalho é **julgar** essa solução: ela resolve as causas? O que ela custa? Existe outra? Você pode concordar ou discordar. O que não pode faltar é o **argumento**: um motivo com um fato do caso.

| Só opinião | Argumento |
|---|---|
| "Achei exagero." | "São três pessoas, e a aprovação demorou dois dias no primeiro mês." |
| "É muito bom." | "A revisão achou o limite 700 antes de ele chegar à linha." |

## 10. O mesmo Git, três serviços

O **Git** é o programa que guarda o histórico. **GitHub**, **Bitbucket** e **Azure Repos** são serviços que guardam repositórios Git na nuvem:

<img src="img/mesmo_git_tres_servicos.png" alt="O Git é o programa no computador. GitHub, Bitbucket e Azure Repos são três casas para o repositório, com as mesmas perguntas" width="600">

Os comandos que você já sabe, `add`, `commit`, `push` e `clone`, são **os mesmos** nos três. O que muda é o que cada serviço oferece em volta: quantas pessoas cabem no plano gratuito, como é a revisão, com que ferramentas ele trabalha junto.

| Serviço | De quem é |
|---|---|
| GitHub | GitHub, que faz parte da Microsoft |
| Bitbucket | Atlassian |
| Azure Repos | Microsoft. É uma parte do Azure DevOps |

As diferenças você vai procurar na AT05, nas páginas de cada serviço.

## 11. Comparar com critérios

"Qual é o melhor?" não tem resposta. "Qual é o melhor **para quê**?" tem.

**Critério** é a pergunta que você faz para todas as opções, igual.

#### Exemplo resolvido: onde o time vai treinar?

O time tem 12 pessoas, treina às 19h e não tem dinheiro para aluguel.

| Critério | Quadra do bairro | Ginásio municipal | Quadra da escola |
|---|---|---|---|
| Quanto custa? | Nada | R$ 40 por hora | Nada |
| Tem luz às 19h? | Não | Sim | Sim |
| Cabem 12 pessoas? | Sim | Sim | Sim |

- **O que decide:** luz às 19h e custo zero.
- **Recomendação:** a quadra da escola.
- **Porque:** é a única com luz às 19h que não custa nada.
- **O que se perde:** ela fecha aos sábados. Se houver jogo no sábado, será preciso outra.

Agora mude o cenário: "o time tem patrocínio e joga aos sábados". A tabela é **a mesma**, mas a recomendação muda. Por isso, dois trios podem recomendar serviços diferentes e os dois estarem certos.

## 12. Pesquisar numa página oficial

**Página oficial** é a do próprio serviço. Ela tem duas vantagens: quem escreve conhece o produto, e a informação é atualizada quando ele muda. Um vídeo de três anos atrás pode mostrar um preço que não existe mais.

1. Abra a página e veja o **título**. É do serviço que você procura?
2. Aperte **Ctrl + F** e digite uma palavra do que você quer saber.
3. Leia o parágrafo inteiro, e não só a palavra achada.
4. Escreva com as suas palavras. Número, copie como está.
5. Anote a fonte **na hora**.

Uma fonte tem três partes:

> *Planos do GitHub*. Disponível em: https://docs.github.com/pt/get-started/learning-about-github/githubs-plans. Acesso em: 31 maio 2027.

A data importa porque a página muda. Um colega que abrir o mesmo endereço no ano que vem pode ler outra coisa.

**E o assistente de inteligência artificial?** Ele pode ajudar a achar a página ou a entender uma palavra. Mas ele pode errar um número com muita segurança. Vale o que está na página.

**A página não diz?** Escreva "a página não informa". Isso é uma resposta honesta, e é melhor do que adivinhar.

## 13. Recomendar

Uma recomendação técnica cabe em quatro frases:

1. **O que o cenário exige:** "A empresa precisa de..."
2. **O que você recomenda:** "Recomendamos o..."
3. **Porque**, com um dado da pesquisa: "Segundo a página..., ..."
4. **O que se perde:** "Com essa escolha, a empresa não terá..."

A quarta frase é a que mostra que você comparou de verdade. Toda escolha perde alguma coisa.

Na Aula 20, essas quatro frases viram o **parecer técnico** da SA4. Guarde o Quadro.

## 14. Onde isso aparece na indústria

- **Uma versão só na máquina.** O programa que está na linha precisa ser o mesmo que está no repositório. Mudança direto na máquina, sem registro, é a origem de muitas paradas.
- **Análise de falha.** Depois de uma parada, a equipe se reúne para achar a causa e o que mudar. A reunião que procura culpado termina sem solução.
- **Escolha de ferramenta.** Quem decide pede comparação, com critério, custo e fonte. É o que você faz na AT05.
- **Revisão.** Em muitas empresas, nenhuma mudança entra sem que outra pessoa leia.

## 15. Resumo e palavras novas

- Copiar por cima troca o arquivo inteiro. O último que copia apaga os outros, sem aviso.
- Com o Git e um serviço na nuvem, o envio que passaria por cima é **recusado**.
- O programa pode executar sem erro e estar errado. Confira com uma resposta conhecida.
- `git diff --no-index` compara dois arquivos quaisquer.
- Causa não é o nome de uma pessoa. Procure o que precisaria ser diferente.
- Diga o fato e peça algo que dá para fazer.
- GitHub, Bitbucket e Azure Repos guardam o mesmo Git. A escolha depende do cenário.

| Palavra | O que é |
|---|---|
| Sobrescrever | Copiar por cima, trocando o que havia |
| *Branch* | Uma linha separada para fazer uma mudança |
| *Pull request* (PR) | O pedido para juntar uma mudança à linha principal |
| Revisão de código | Outra pessoa lê a mudança antes de ela entrar |
| Causa | O que precisaria ser diferente para o problema não acontecer |
| Critério | A pergunta feita, igual, para todas as opções |
| Fonte | De onde veio a informação: título, endereço e data |
| Parecer técnico | O texto que analisa um problema e recomenda uma decisão |

## 16. Verifique o que aprendeu

1. Duas pessoas copiam o mesmo arquivo, mudam linhas diferentes e devolvem. O que acontece com a primeira mudança?
2. Por que o Windows não avisa que uma mudança vai ser perdida?
3. O que o Git responde quando o envio passaria por cima do trabalho de outra pessoa?
4. Qual é a diferença entre um sistema centralizado e um distribuído?
5. O programa abriu sem erro. Isso prova que ele está certo?
6. No `git diff`, o que quer dizer uma linha com `+`?
7. "Foi o Leo" é uma causa? Por quê?
8. Reescreva: "Você sempre atrasa o trabalho!"
9. Os comandos do Git mudam quando a equipe troca o GitHub pelo Bitbucket?
10. Quais são as três partes de uma fonte?
