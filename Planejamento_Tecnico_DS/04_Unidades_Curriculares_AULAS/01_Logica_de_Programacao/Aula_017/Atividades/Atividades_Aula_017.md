# Aula 17 — Caderno de atividades

**Lógica de Programação e Algoritmos (LOG) · SA4 — A semana perdida da equipe de manutenção**

> Empresa, pessoas, mensagens e dados **fictícios**, criados para fins didáticos. Crie a pasta `LOG\Aula17` e copie para ela os arquivos de hoje.

| Atividade | O que é | Como | Tempo | Quando |
|---|---|---|---|---|
| AT01 | O arquivo do time: quem salva por último ganha | Em trios, num computador | 20 min | E2 |
| AT02 | As pistas e o caso | Em trios, com as cartas | 23 min | E3 |
| AT03 | Prática: o que a linha deixou de ver | Individual, no Visual Studio e no Terminal | 28 min | E4 |
| AT04 | Por que aconteceu, e a solução da empresa | Em trios, no Quadro de análise | 28 min | E5 |
| AT05 | **Desafio:** que serviço esta empresa deve usar? | Em trios, no navegador e no Quadro; depois, a visita aos quadros | 43 + 16 min | E6 e E7 |
| AT06 | Complementar: o painel que diz o que está fazendo | Individual, no Visual Studio | 15 min | Para quem terminar a AT03 antes do tempo |
| AT07 | Apoio: a pesquisa passo a passo | Individual, com o docente | 16 min | No lugar da Parte A da AT05, por indicação do docente |

**Arquivos prontos** (entregues pelo docente):

- pasta `Codigo_Fonte`: `AT01_ArquivoDoTime`, `AT03_Painel_NaLinha` e `AT03_Painel_DeQuinta`;
- `Atividades/Cartas_A_Semana_Perdida.pdf`: as 8 pistas e as 3 cartas do cenário;
- `Atividades/Caso_A_Semana_Perdida.pdf`: o texto do caso;
- `Atividades/Quadro_de_Analise_do_Caso.pdf`: a folha do trio, **a entrega de hoje**;
- `Atividades/Links_da_Pesquisa.pdf`: os endereços da AT05, para clicar.

**O trio.** É o mesmo até a Aula 20: vocês vão usar um repositório em comum. Quem escreve no Quadro muda a cada parte.

O meu trio: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT01 — O arquivo do time

- **Contextualização:** o time joga no sábado. As informações do jogo estão num arquivo só, e três pessoas precisam mudar alguma coisa ao mesmo tempo.
- **Objetivo:** ver o que acontece quando cada um muda a própria cópia e copia por cima.
- **Tempo estimado:** 20 min (Parte A 10, Parte B 4, Parte C 6).
- **Recursos:** um computador por trio; Explorador de Arquivos; Bloco de Notas; pasta `AT01_ArquivoDoTime`; Material Teórico, seções 2 a 4.
- **Conhecimentos envolvidos:** 6.1 Evolução; 7 Versionamento em nuvem (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** pasta `AT01_ArquivoDoTime` copiada para `LOG\Aula17`.
- **Entregáveis:** as respostas das três partes.
- **Critérios de avaliação:** formativa, sem nota. O trio explica o que aconteceu com cada mudança.
- **Evidências esperadas:** o arquivo `oficial` no fim da atividade e as respostas.

#### Parte A — Três mudanças ao mesmo tempo (10 min)

Dividam os números 1, 2 e 3. **Façam exatamente nesta ordem:**

1. Abram `oficial\jogo_de_sabado.txt` no Bloco de Notas e leiam. Fechem.
2. **Antes de qualquer mudança,** copiem o arquivo para as três pastas: `pessoa_1`, `pessoa_2` e `pessoa_3`.
3. Cada pessoa lê o `tarefa.txt` da sua pasta, muda **só a sua linha** na sua cópia e salva (Ctrl + S).
4. A pessoa 1 copia o arquivo dela para a pasta `oficial`. O Windows pergunta. Cliquem em **Substituir o arquivo no destino**.

<img src="../img/substituir_arquivo.png" alt="A pergunta do Windows: o destino já tem um arquivo com este nome. A primeira opção é Substituir o arquivo no destino" width="270">

5. A pessoa 2 faz o mesmo. Depois, a pessoa 3.
6. Abram o arquivo `oficial`. Qual é a situação de cada linha?

| Linha | O que devia estar | O que está |
|---|---|---|
| Horário | 10h | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Local | ginásio municipal | |
| Goleira | Nina | |

#### Parte B — O que aconteceu? (4 min)

1. Quantas mudanças sumiram? \_\_\_\_\_\_ Alguém fez a tarefa errada? ( ) Sim ( ) Não
2. O Windows avisou o que ia ser perdido? O que ele perguntou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. No sábado, o que acontece com o time? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte C — E se fosse com outro jeito de guardar? (6 min)

Na Aula 5, você viu quatro etapas da evolução do controle de versão. Ligue cada uma ao que aconteceria com o arquivo do time. Escreva a letra:

| Etapa | Letra |
|---|---|
| 1. Cópias manuais | \_\_\_\_ |
| 2. Sistema local (as versões ficam num computador só) | \_\_\_\_ |
| 3. Sistema centralizado (as versões ficam num servidor) | \_\_\_\_ |
| 4. Sistema distribuído, como o Git, com um serviço na nuvem | \_\_\_\_ |

- **A.** As versões estão todas no servidor, e o time vê as mesmas. Se o servidor sai do ar, ninguém grava nada.
- **B.** Quem copia por último apaga o que os outros fizeram, e não sobra registro.
- **C.** Cada pessoa tem o histórico inteiro no próprio computador, e o serviço recusa um envio que passaria por cima do que os outros enviaram.
- **D.** Dá para voltar a uma versão antiga, mas só no computador em que ela foi guardada.

---

## AT02 — As pistas e o caso

- **Contextualização:** a prensa P-07 parou, e o Painel de Alertas não tinha avisado. Vocês chegam à fábrica com oito pistas na mão.
- **Objetivo:** reconstruir o que aconteceu, com provas, antes de ler o caso.
- **Tempo estimado:** 23 min (Parte A 10, Parte B 8, Parte C 5).
- **Recursos:** as cartas A a H; `Caso_A_Semana_Perdida.pdf`; este caderno. Sem computador.
- **Conhecimentos envolvidos:** 6.1 Evolução; 7 Versionamento em nuvem (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CS03 — Demonstrar inteligência emocional (PC p. 30).
- **Requisitos:** AT01 feita.
- **Entregáveis:** a ordem das pistas e as respostas.
- **Critérios de avaliação:** formativa, sem nota. A ordem respeita os dias e as horas, e a resposta da Parte C cita uma pista.
- **Evidências esperadas:** a linha do tempo preenchida.

#### Parte A — A ordem das pistas (10 min)

1. Distribuam as oito cartas. Cada pessoa lê as suas **em voz alta** para o trio.
2. Ponham as cartas na mesa, na ordem em que as coisas aconteceram. **Atenção:** há duas quartas-feiras nesta história.
3. Escrevam a ordem e, em poucas palavras, o que cada pista mostra:

| Ordem | Carta | O que ela mostra |
|---|---|---|
| 1ª | \_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| 2ª | | |
| 3ª | | |
| 4ª | | |
| 5ª | | |
| 6ª | | |
| 7ª | | |
| 8ª | | |

4. **O palpite do trio.** Por que o painel não avisou? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Leiam o caso (8 min)

Leiam `Caso_A_Semana_Perdida.pdf`, seções 1 a 5. Cada um lê uma parte em voz alta. O palpite de vocês estava certo? ( ) Sim ( ) Em parte ( ) Não

#### Parte C — Três perguntas (5 min)

1. Em que momento as três correções se perderam? Que carta prova? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Na sexta-feira, o Sandro sabia que estava apagando alguma coisa? Como vocês sabem? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
3. Na AT01, quem fez o papel do Sandro? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT03 — Prática: o que a linha deixou de ver

- **Contextualização:** a TI entregou os dois programas: o que estava na linha e a cópia de quinta-feira. Os dois leem o mesmo arquivo, com as maiores temperaturas de sábado a quarta.
- **Objetivo:** descobrir quantos alertas se perderam, achar as linhas diferentes e devolver as correções, uma de cada vez.
- **Tempo estimado:** 28 min (Parte A 7, Parte B 6, Parte C 12, Parte D 3).
- **Recursos:** Visual Studio; Terminal; projetos `AT03_Painel_NaLinha` e `AT03_Painel_DeQuinta`; Material Teórico, seções 5 e 6; Guia do Git, seção 29.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem (PC p. 30). Retomados: 3.5 Laços de repetição (PC p. 29) e 5 Manipulação de arquivos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** os dois projetos copiados para `LOG\Aula17`.
- **Entregáveis:** o projeto `AT03_Painel_NaLinha` corrigido; as respostas.
- **Critérios de avaliação:** formativa, sem nota. O programa volta a mostrar todos os alertas, com o título novo, e o aluno explica o que cada correção trouxe de volta.
- **Evidências esperadas:** a tela do programa corrigido e a tabela da Parte C.

#### Parte A — Execute as duas versões (7 min)

1. Abra o projeto `AT03_Painel_NaLinha` e execute (Ctrl + F5). Quantos alertas? \_\_\_\_\_\_
2. Abra o projeto `AT03_Painel_DeQuinta` e execute. Quantos alertas? \_\_\_\_\_\_
3. Quantos alertas a manutenção deixou de ver? \_\_\_\_\_\_ Em que dia a P-07 passou do limite pela primeira vez? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. O programa da linha mostrou alguma mensagem de erro? ( ) Sim ( ) Não. Por que isso é um problema? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Parte B — Deixe o Git comparar (6 min)

1. Abra o Terminal na pasta `LOG\Aula17` e digite, numa linha só:

```text
git diff --no-index AT03_Painel_NaLinha\Program.cs AT03_Painel_DeQuinta\Program.cs
```

2. A linha com `-` está no **primeiro** arquivo, o da linha. A linha com `+` está no **segundo**, o de quinta. Se o texto não couber na tela, aperte a barra de espaço para descer e `q` para sair.
3. Quantas linhas são diferentes? \_\_\_\_\_\_ Qual delas **não** é correção da semana? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Complete:

| O que mudou | Quem corrigiu (AT02) | O que o painel deixava de fazer |
|---|---|---|
| `TemperaturaDeAlerta` | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| A condição do `for` | | |
| O `if` das prensas | | |

#### Parte C — Devolva as correções, uma de cada vez (12 min)

No projeto `AT03_Painel_NaLinha`, corrija **uma** linha, execute, anote e só então corrija a próxima. Escreva o seu palpite **antes** de executar:

| Correção | Meu palpite de alertas | O que apareceu |
|---|---|---|
| Nenhuma | — | \_\_\_\_\_\_ |
| 1. O limite do alerta | \_\_\_\_\_\_ | |
| 2. A prensa nova | | |
| 3. A última linha do arquivo | | |

O título fica como a supervisão pediu: `Linha de estampagem`.

#### Parte D — Pense como a equipe (3 min)

1. Das três correções, qual trouxe mais alertas de volta? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
2. Sem a cópia de quinta-feira, como a equipe descobriria o que faltava? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT04 — Por que aconteceu, e a solução da empresa

- **Contextualização:** a empresa quer entender o que falhou, e não quem falhou. A equipe precisa continuar trabalhando junta.
- **Objetivo:** separar causa técnica de causa de comportamento, trocar acusação por fato e avaliar a solução adotada.
- **Tempo estimado:** 28 min (Parte A 9, Parte B 8, Parte C 11).
- **Recursos:** `Quadro_de_Analise_do_Caso.pdf`, partes 1 a 3; as cartas; o texto do caso; Material Teórico, seções 7 a 9.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem; 6.1 Evolução (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CS03 — Demonstrar inteligência emocional (PC p. 30); LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** AT02 feita.
- **Entregáveis:** as partes 1, 2 e 3 do Quadro (o trio) e a tabela da Parte B (cada um).
- **Critérios de avaliação:** formativa, sem nota. Cada causa tem a pista que a prova. A concordância ou a discordância tem um argumento. As frases falam do fato, e não da pessoa.
- **Evidências esperadas:** o Quadro e a tabela da Parte B.

#### Parte A — As causas (9 min · em trio, no Quadro, partes 1 e 2)

1. Escrevam o que aconteceu, em três frases, sem o nome de ninguém.
2. Achem pelo menos **três causas técnicas** e **duas causas de comportamento**. Ao lado de cada uma, a letra da pista que prova.

| | A pergunta | Exemplo, no caso de um time |
|---|---|---|
| **Causa técnica** | O que, no jeito de guardar e testar, deixou isso acontecer? | A tabela dos jogos estava em três celulares, cada uma diferente |
| **Causa de comportamento** | O que as pessoas fizeram ou deixaram de combinar? | Ninguém avisou que a quadra mudou |

#### Parte B — De acusação para fato (8 min · individual, neste caderno)

Uma frase útil diz **o que aconteceu**, sem adjetivo para a pessoa, e **pede** algo que dá para fazer.

| A mensagem | Reescrita |
|---|---|
| *Exemplo, no futsal:* "Você nunca marca ninguém!" | "No segundo gol, o ala ficou livre. Quem marca o lado direito agora?" |
| 1. "Quem foi o irresponsável que mexeu no painel?" | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br>&nbsp; |
| 2. "Eu só mudei o título! Se vocês guardassem o arquivo direito, isso não acontecia." | <br><br><br>&nbsp; |
| 3. "Até um aluno do primeiro dia acertaria isso." (comentário de uma revisão) | <br><br><br>&nbsp; |

Troque o caderno com um colega do trio. Ele marca: a frase fala do fato? ( ) Sim ( ) Não. Ela pede algo? ( ) Sim ( ) Não.

#### Parte C — A solução adotada (11 min · em trio, no Quadro, parte 3)

1. Para cada uma das três medidas, escrevam que causa ela resolve e o que ela custa ou complica. Usem os três meses do caso.
2. Vocês concordam? Escrevam **por quê**, com um fato do caso. O trio pode discordar entre si: escrevam os dois argumentos.
3. Escrevam **outra** solução possível e o que ela **não** resolveria.

---

<div style="break-before: page"></div>

## AT05 — Desafio: que serviço esta empresa deve usar?

- **Contextualização:** a empresa vai pôr o código na nuvem e pediu um conselho a vocês. Há três serviços muito usados: GitHub, Bitbucket e Azure Repos. Os três guardam repositórios Git.
- **Objetivo:** comparar os três serviços com informações das páginas oficiais e recomendar um, para o cenário que o trio recebeu.
- **Tempo estimado:** 43 min no trio (Parte A 16, Parte B 12, Parte C 15) e 16 min de visita aos quadros (Parte D).
- **Recursos:** navegador; `Links_da_Pesquisa.pdf`; uma carta do cenário; o Quadro, partes 4 a 7; Material Teórico, seções 10 a 13.
- **Conhecimentos envolvidos:** 7.1 Serviços; 7.1.1 Github; 7.1.2 BitBucket; 7.1.3 Azure Repository (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30); LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29); LOG-CS03 — Demonstrar inteligência emocional (PC p. 30).
- **Requisitos:** acesso à internet. **Ninguém precisa criar conta nem entrar em conta nenhuma.**
- **Entregáveis:** a ficha da Parte A (cada um) e o Quadro completo (o trio).
- **Critérios de avaliação:** formativa. Prepara o critério LOG-SA4-CR03: "O parecer compara os três serviços em pelo menos três critérios e cita as fontes consultadas."
- **Evidências esperadas:** a ficha, com a fonte e a data; o Quadro, com a recomendação justificada; os comentários da visita.

#### Parte A — A ficha do meu serviço (16 min · individual)

Dividam os serviços: um para cada pessoa. Num grupo de quatro, duas pessoas dividem as perguntas do Bitbucket, que tem uma página em inglês.

**As regras da pesquisa**

1. Só vale página do **próprio serviço**. Um buscador ou um assistente de inteligência artificial pode ajudar a achar a página, mas a resposta é a que está nela.
2. Escreva com as **suas** palavras. Número, copie como está.
3. Anote o título, o endereço e a data. Preço e plano mudam.

Onde fica a resposta da pergunta 1:

<img src="../img/onde_procurar.png" alt="O título do trecho em cada página: GitHub Free para contas pessoais; Free, nos preços do Bitbucket; Posso usar o Azure DevOps gratuitamente?" width="620">

O meu serviço: ( ) GitHub ( ) Bitbucket ( ) Azure Repos

| Pergunta | O que a página diz |
|---|---|
| **1. Pessoas.** No plano gratuito, quantas pessoas podem trabalhar num repositório privado? Quantos repositórios privados? | \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_<br><br><br>&nbsp; |
| **2. Revisão.** Como a página chama o pedido para juntar uma mudança? O que quem revisa pode fazer? | <br><br><br>&nbsp; |
| **3. Combina com.** Que outras ferramentas o serviço oferece, ou com quais ele trabalha junto? | <br><br><br>&nbsp; |
| **Fonte.** Título da página, endereço e data de acesso | <br><br><br>&nbsp; |

#### Parte B — Ensine o seu serviço (12 min · em trio, no Quadro, partes 4 e 6)

1. Cada um explica o seu serviço em **2 minutos**, sem ler a ficha inteira. Os outros perguntam: "onde está isso na página?".
2. Preencham a comparação (parte 4) e as fontes (parte 6).

#### Parte C — A recomendação (15 min · em trio, no Quadro, parte 5)

1. Abram a **carta do cenário**. Qual é a exigência que decide?
2. Completem a linha **Critério do grupo**, na parte 4, com o que o cenário pede:

| Carta | Critério do grupo |
|---|---|
| 1 | Cabem sete pessoas sem pagar? |
| 2 | Como fica a ligação com o Jira? |
| 3 | O site pode **impedir** uma mudança sem aprovação, num repositório privado, sem pagar? Há três endereços a mais em `Links_da_Pesquisa.pdf`: um para cada pessoa |

3. Escrevam a recomendação, com **dois argumentos**. Pelo menos um usa um dado da pesquisa.
4. Escrevam o que a empresa **perde** com essa escolha. Toda escolha perde alguma coisa.

#### Parte D — A visita (16 min · em trio, na E7)

1. Prendam o Quadro na parede ou deixem na mesa.
2. Visitem **dois** quadros, 5 minutos em cada um. Deem preferência a um cenário diferente do seu.
3. Na parte 7 do quadro visitado, escrevam **um argumento forte** e **uma pergunta**. Falem do que está escrito, e não de quem escreveu.
4. Voltem ao seu, leiam os comentários e respondam a uma pergunta em voz alta.
5. Dois trios com cenários diferentes recomendaram serviços diferentes. Alguém está errado? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

## AT06 — Complementar: o painel que diz o que está fazendo

- **Contextualização:** o painel errado abriu sem nenhuma mensagem. Se ele mostrasse o limite e quantas leituras conferiu, a operadora teria estranhado no sábado.
- **Objetivo:** acrescentar uma linha no fim do painel, com o limite e a contagem.
- **Tempo estimado:** 15 min.
- **Recursos:** Visual Studio; o projeto `AT03_Painel_NaLinha`, já corrigido na AT03.
- **Conhecimentos envolvidos:** 7 Versionamento em nuvem (PC p. 30). Retomados: 3.5 Laços de repetição (PC p. 29) e 5 Manipulação de arquivos (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB09 — Utilizar lógica de programação para a resolução de problemas (PC p. 29).
- **Requisitos:** AT03 terminada.
- **Entregáveis:** o programa com a linha nova.
- **Critérios de avaliação:** formativa, sem nota. A linha usa a constante e um contador, e não números escritos à mão.
- **Evidências esperadas:** a tela do programa.

A última linha da tela deve ficar assim:

```text
Limite do alerta: 70 °C. Leituras conferidas: 15 de 15.
```

1. Crie um contador `conferidas`, que soma 1 quando a leitura é de uma prensa do painel.
2. O segundo número é a quantidade de leituras do arquivo. Lembre: a linha 0 é o cabeçalho.
3. Desfaça as três correções só para testar. O que a linha nova mostra? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
4. Refaça as correções. Por que essa linha teria ajudado a operadora? \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

---

<div style="break-before: page"></div>

## AT07 — Apoio: a pesquisa passo a passo

- **Contextualização:** é a mesma ficha da AT05, com o caminho em cada página e as frases começadas.
- **Objetivo:** preencher a ficha do seu serviço com informações da página oficial.
- **Tempo estimado:** 16 min, no lugar da Parte A da AT05.
- **Recursos:** navegador; `Links_da_Pesquisa.pdf`; Material Teórico, seções 10 a 13.
- **Conhecimentos envolvidos:** 7.1 Serviços; 7.1.1 Github; 7.1.2 BitBucket; 7.1.3 Azure Repository (PC p. 30).
- **Capacidades desenvolvidas:** LOG-CB14 — Criar repositórios Git locais e remotos para controle de versionamento (PC p. 30).
- **Requisitos:** acesso à internet.
- **Entregáveis:** as frases completas, no lugar da ficha.
- **Critérios de avaliação:** formativa, sem nota.
- **Evidências esperadas:** as frases, com a fonte.

#### O truque: Ctrl + F

Na página, aperte **Ctrl + F**, digite uma palavra e aperte Enter. A página vai até ela. Se a página estiver em inglês, procure a palavra **antes** e só depois traduza: botão direito num lugar vazio e **Traduzir para português**.

| Serviço | Pergunta 1: procure | Pergunta 2: procure | Pergunta 3: procure |
|---|---|---|---|
| **GitHub** | `Free para contas pessoais` | `discuta` | `Acompanhe seu trabalho` |
| **Bitbucket** | `Gratuito para sempre` | `Pull request reviewers` | `Jira` |
| **Azure Repos** | `gratuitamente` | `votar` | `Serviços principais` |

#### As frases

O meu serviço é o \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.

1. No plano gratuito, podem trabalhar num repositório privado \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ pessoas. A quantidade de repositórios privados é \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
2. O pedido para juntar uma mudança se chama \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_. Quem revisa pode \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ e \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
3. O serviço oferece, ou trabalha junto com, \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, que serve para \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_.
4. Li isso na página \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, do endereço \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, em \_\_\_/\_\_\_/\_\_\_\_\_\_.

Agora volte ao trio e siga na Parte B da AT05.

---

<div style="break-before: page"></div>

## Semáforo da aula

Nome: ______________________________

Marque uma cor para cada frase: **verde** (sei fazer sozinho), **amarelo** (sei com ajuda), **vermelho** (ainda não sei). Entregue esta folha ao docente.

| Frase | Verde | Amarelo | Vermelho |
|---|---|---|---|
| 1. Sei explicar por que copiar por cima apaga o trabalho dos outros. | | | |
| 2. Sei comparar dois arquivos com o `git diff`. | | | |
| 3. Sei separar causa técnica de causa de comportamento. | | | |
| 4. Sei dizer uma diferença entre GitHub, Bitbucket e Azure Repos, com a fonte. | | | |
| 5. Sei falar de um erro sem acusar a pessoa. | | | |

Para a Aula 18, o meu usuário no GitHub é: ______________________________
