# Aula 20 — Material teórico: o parecer técnico e o fechamento da unidade

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Pessoas, times, preços e empresas são **fictícios**. Os programas foram executados em 24/12/2026, com o .NET 10 e o Git 2.51.2.

## 1. O último passo do caso

Vocês já sabem o que aconteceu na semana perdida, o que a empresa mudou e como é trabalhar em equipe sem apagar o trabalho de ninguém. Falta responder à direção da Metalúrgica Horizonte: **que serviço usar, e por quê?**

A resposta é um **parecer técnico**. Hoje ele fica pronto. Depois, a turma olha para trás: o que cada um aprendeu nas 20 aulas, e o que ainda dá tempo de recuperar.

## 2. O que é um parecer

Um time precisa decidir onde treinar. Duas pessoas opinam:

| Opinião | Parecer |
|---|---|
| "O ginásio é melhor. Todo mundo sabe." | "Em abril, a chuva cancelou 3 dos 8 treinos. O ginásio é coberto e custa R$ 120. O time tem R$ 150." |

A primeira frase pede que você acredite. A segunda deixa você **conferir**. **Parecer técnico** é um texto curto que ajuda alguém a decidir: compara as opções, recomenda uma e mostra de onde veio cada dado.

Quem decide é quem recebe. Quem escreve o parecer recomenda.

## 3. As cinco peças

<img src="img/cinco_pecas.png" alt="1, fatos: o que aconteceu, com dia e número. 2, comparação: as mesmas perguntas para todas as opções. 3, recomendação: uma escolha, com o porquê. 4, o que se perde: toda escolha custa alguma coisa. 5, fontes: onde está cada dado" width="600">

Tire uma peça e o texto fica fraco. Sem os fatos, ninguém sabe qual é o problema. Sem as fontes, ninguém confere. Sem o que se perde, parece propaganda.

## 4. Comparar de verdade

Comparar é fazer **as mesmas perguntas para todas as opções**:

| Pergunta | Quadra da escola | Ginásio | Clube |
|---|---|---|---|
| Quanto custa por mês? | Nada [1] | R$ 120 [2] | R$ 200 [3] |
| É coberta? | Não [1] | Sim [2] | Sim [3] |

Dizer que "o ginásio é coberto e o clube é caro" **não** compara: são duas perguntas diferentes. O clube também é coberto, e a frase escondeu isso.

Não achou uma resposta? **Não deixe a casa vazia e não invente.** Escreva `não encontrado na página, em 21/06`. É um dado: diz que alguém procurou.

## 5. Do dado para a recomendação

<img src="img/do_dado_a_recomendacao.png" alt="O que o time precisa: em abril, a chuva cancelou 3 dos 8 treinos. O dado, com a fonte: o ginásio é coberto, visita de 6 de maio. A recomendação: treinar no ginásio, porque lá não chove" width="600">

A recomendação junta duas coisas: **o que a pessoa precisa** e **um dado da tabela**. Uma forma simples de escrever:

> Recomendamos **___**, porque a empresa precisa de **___** e, segundo a fonte **[ ]**, **___**.

Depois, diga **o que se perde**. O ginásio só tem a terça-feira livre: o time perde um treino por semana. Contar isso não enfraquece o parecer. Mostra que você pensou.

E diga **o que faria você mudar de ideia**. Se o ginásio subir para R$ 180, a conta não fecha, e a resposta muda.

## 6. Citar a fonte

Na tabela, o número entre colchetes. No fim, a lista:

| Nº | Título da página | Endereço | Acesso em |
|---|---|---|---|
| 1 | Planos do GitHub | `https://docs.github.com/pt/get-started/learning-about-github/githubs-plans` | 21/06/2027 |

**Por que a data?** Porque a página muda. O preço de hoje pode não ser o do mês que vem. Com a data, quem lê sabe de quando é o dado. Por isso vocês abrem as páginas **de novo** hoje, antes de entregar.

"Peguei na internet" não é fonte. "Todo mundo usa" também não.

## 7. O parecer mora no repositório

<img src="img/pasta_do_parecer.png" alt="A pasta parecer com sete arquivos. As partes 1, 2 e 3 são da Aula 19. As partes 4, 5, 6 e o README são de hoje. O README é a capa: o site mostra este texto quando alguém abre a pasta. Um arquivo por pessoa: ninguém mexe na linha de ninguém" width="600">

O `README.md` dentro de uma pasta aparece no site embaixo da lista de arquivos. Por isso ele serve de **capa**: diz para quem é, de quem é, a recomendação em uma frase, e leva a cada parte.

Dois jeitos de escrever em Markdown que ajudam hoje:

```text
| Critério | GitHub | Bitbucket | Azure Repos |
|---|---|---|---|
| Pessoas  | ... [1] | ... [2] | ... [3] |

4. [Os três serviços](4_comparacao.md)
```

As linhas com `|` viram uma tabela. O texto entre colchetes, seguido do arquivo entre parênteses, vira um *link*.

## 8. Revisar um texto em equipe

Texto se revisa como código: numa *branch*, com *pull request*, em três partes.

| Vi | Por quê | Sugestão |
|---|---|---|
| "A tabela diz *até 5*. A recomendação diz *até 6*." | "Quem lê não sabe em qual número confiar." | "Conferir na fonte 2 e deixar o mesmo número nos dois lugares." |

A **Lista do Parecer** tem seis itens. Primeiro confere quem escreveu. Depois, quem revisa. "Eu escreveria de outro jeito" não é problema do texto. "Este dado não tem fonte" é.

## 9. O painel

No **painel temático**, uma pessoa de cada trio fala sobre o mesmo assunto, e a turma pergunta no fim.

<img src="img/painel.png" alt="A mediação é do docente. Os painelistas são uma pessoa de cada trio. A plateia escreve uma pergunta no cartão enquanto ouve. Abertura, 2 minutos; preparo, 5; exposições, 12; debate, 8; resumo, 3" width="600">

Quem fala tem pouco tempo e quatro frases:

1. O nosso cenário é ...
2. Comparamos os três por ...
3. Recomendamos ..., porque ...
4. Com isso, a empresa perde ...

Quem ouve escreve uma pergunta que nasce **do que foi dito**: "Vocês disseram que a sexta pessoa paga. E se a equipe voltar a ter cinco?"

Dois trios podem recomendar serviços diferentes, e os dois estarem certos. O cenário não era o mesmo.

## 10. O acordo de trabalho

Todo time tem regras que ninguém escreveu. Funcionam até alguém entender diferente. O **acordo de trabalho** põe no papel como a equipe combina, muda, revisa e resolve.

Um bom combinado diz **quem** faz, **o que** faz e **até quando**. Dá para saber se foi cumprido:

| Vago | Dá para conferir |
|---|---|
| "Chegar cedo ao treino." | "Todo mundo na quadra às 18h50. Quem vai atrasar avisa no grupo até as 18h." |
| "Não sumir no meio da partida." | "Quem precisa sair avisa antes de começar a fase." |
| "Revisar rápido." | "Quem recebe um pedido responde até o fim do dia seguinte." |
| "Ter cuidado com conflito." | "As duas pessoas que mudaram a linha resolvem juntas, no mesmo dia, e executam os casos de teste." |

O acordo também muda. Por isso ele tem uma data para ser relido.

## 11. Assinar no *pull request*

O acordo entra na `main` como qualquer mudança: uma *branch*, um *pull request*. A assinatura é um comentário de cada pessoa: **"Li e concordo."** Quem não concorda escreve o que mudaria, e a equipe conversa **antes** de juntar.

Fica registrado quem leu, quando e com qual texto. Se o acordo mudar, a história mostra.

## 12. A unidade em uma página

<img src="img/a_uc_inteira.png" alt="SA1, aulas 1 a 4, Fechamento do turno: contas, tipos e fluxograma. SA2, aulas 5 a 8, Alerta da prensa P-07: decisão, depurador e commits. SA3, aulas 9 a 16, Monitor de Turno: laço, vetor, matriz, arquivo, método e GitHub. SA4, aulas 17 a 20, A semana perdida: branch, revisão, conflito e parecer" width="600">

Repare que nada foi embora. O Monitor de Turno da SA3 usa a decisão da SA2 e as contas da SA1. O *pull request* da SA4 leva os commits que você aprendeu na SA2.

O desafio de hoje, o **Campeonato da escola**, tem quatro fases, uma para cada situação de aprendizagem. Quem termina as quatro usou a unidade inteira num programa só:

```text
CAMPEONATO DA ESCOLA
Fase 1 - aproveitamento: confere
Fase 2 - pontos de um jogo: confere
Fase 3 - pontos do time: confere
```

## 13. Recuperar é treinar o que faltou

Num treino, quem erra o saque treina o saque. Não recomeça o vôlei do zero. Aqui é igual: a recuperação é **por critério**.

1. Você vê, na sua folha, o que já atende e o que falta.
2. Faz a atividade daquele critério, com um caso novo.
3. Explica o que fez. O registro novo substitui o antigo.

A folha é sua. Ninguém precisa saber o que está nela. E pedir ajuda no plantão é o que se espera de quem quer aprender.

## 14. O que vem depois

| O que você já faz | Onde continua | O que muda |
|---|---|---|
| Métodos que recebem e devolvem | **Programação Back-End** (PC p. 48-51) | Os métodos passam a morar em **classes** |
| Vetores de nomes e de números, lado a lado | **Programação Back-End** | O nome e os números ficam juntos num **objeto** |
| Ler e gravar um CSV | **Banco de Dados** | Os dados vão para tabelas que várias pessoas usam ao mesmo tempo |
| Parecer, fontes e acordo de equipe | **Projetos de Software** (PC p. 63-64) | Viram a documentação e a organização de um projeto inteiro |
| *Branch*, *pull request* e revisão | Todas as unidades com código | Nada: é assim que a turma vai trabalhar |

Programação Back-End já começou neste semestre, no cronograma da turma, e continua no próximo. Se algo da lista ainda está fraco, é ali que vai fazer falta primeiro.

Guarde o repositório do Monitor de Turno. Ele é o seu primeiro item de **portfólio**: a coleção de trabalhos que você mostra quando procura um estágio.

## 15. Onde isso aparece na indústria

- **Comprar uma máquina.** A manutenção compara três fornecedores pelas mesmas perguntas: preço, prazo, peças de reposição. A direção decide com o parecer na mão.
- **Troca de turno.** O combinado de quem anota o quê, e até que horas, é um acordo de trabalho.
- **Decisão que envelhece.** Dois anos depois, alguém pergunta por que a empresa escolheu aquele serviço. O parecer responde, com a data e as fontes.

## 16. Resumo, palavras novas e verificação

- Parecer: fatos, comparação, recomendação, o que se perde e fontes.
- Comparar é fazer as mesmas perguntas para todos.
- Recomendação = o que a empresa precisa + um dado com fonte.
- Um bom combinado diz quem, o quê e até quando.
- Recuperar é treinar o critério que faltou.

| Palavra | O que é |
|---|---|
| Parecer técnico | Texto curto que ajuda alguém a decidir, com dados que dá para conferir |
| Critério | A pergunta que você faz igual para todas as opções |
| Fonte | De onde veio o dado: título, endereço e data de acesso |
| Painel temático | Várias pessoas expõem o mesmo assunto, e a plateia pergunta no fim |
| Acordo de trabalho | Os combinados da equipe, por escrito |
| Portfólio | A coleção de trabalhos que mostra o que você sabe fazer |

**Verifique o que aprendeu:**

1. Qual é a diferença entre uma opinião e um parecer?
2. Quais são as cinco peças?
3. "O serviço A é barato, e o B tem boa revisão." Isso compara os dois? Por quê?
4. Você procurou um dado e não achou. O que escreve na tabela?
5. Por que a fonte precisa da data de acesso?
6. Por que contar o que se perde deixa o parecer mais forte?
7. Reescreva para dar para conferir: "Vamos revisar rápido."
8. Dois trios recomendaram serviços diferentes. Um deles errou?
