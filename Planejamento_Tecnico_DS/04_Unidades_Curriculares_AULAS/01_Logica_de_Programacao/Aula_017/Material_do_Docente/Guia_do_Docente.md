# Guia do docente — tutorial para aplicar a Aula 17 (LOG-A017) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_017.md`;
> - lista Q1 a Q6, observação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_017.md`;
> - dados dos três serviços, com a fonte: `Ficha_de_Reserva_dos_Servicos.md`;
> - guia da ferramenta: Git, seção 29;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (53 slides).
>
> **Sobre o que foi testado.** Os programas, o `git diff` e a demonstração foram executados em 24/12/2026. As páginas dos três serviços foram lidas nesse dia, sem conta. **Ninguém criou conta no Bitbucket nem no Azure Repos**, e a aula não pede isso.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 20 | 1-6 | Devolutiva da SA3; começa o caso | O que já sei e o que falta | Folha da SA3 | Uma coisa a manter e uma a melhorar |
| E2 | 30 | 7-15 | **Atividade 1** — O arquivo do time; demonstração | Copiar por cima apaga; a nuvem avisa | **Explorador de Arquivos**; Bloco de Notas; Terminal, no projetor | "Ninguém errou, e duas mudanças sumiram" |
| E3 | 30 | 16-21 | **Atividade 2** — As pistas e o caso | Pôr os fatos em ordem, com prova | **Cartas** | A linha do tempo e o momento da perda |
| E4 | 30 | 22-28 | **Atividade 3** — O que a linha deixou de ver | Um programa sem erro pode estar errado; comparar dois arquivos | **Visual Studio**; **Terminal** | O painel com todos os alertas de volta |
| — | 15 | 29 | Intervalo | — | — | — |
| E5 | 35 | 30-37 | **Atividade 4** — Por que aconteceu | Causa técnica e de comportamento; fato no lugar da acusação | **Quadro de análise** | Causas sem o nome de ninguém; uma posição com argumento |
| E6 | 50 | 38-47 | **Atividade 5** — Que serviço usar? | Pesquisar, comparar com critérios, recomendar | **Navegador**; Quadro | Uma recomendação com fonte |
| E7 | 20 | 48-50 | Atividade 5, Parte D — A visita | Comentar o trabalho dos outros | Quadro na parede | Um argumento forte e uma pergunta |
| E8 | 10 | 51-53 | Fechamento | — | Semáforo | O usuário do GitHub, para a Aula 18 |

Soma: 20 + 30 + 30 + 30 + 35 + 50 + 20 + 10 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o que precisaria ser diferente para isso não acontecer, mesmo com outra pessoa?".

**O caminho da aula.** A turma vive o problema, investiga, conserta, entende e decide:

| Etapa | O que entra | Onde volta |
|---|---|---|
| AT01 | O último que copia apaga os outros | É o que aconteceu na sexta-feira do caso (AT02) |
| AT02 | O momento em que as correções se perderam | As mesmas três correções estão no programa (AT03) |
| AT03 | O que faltou no painel | São as provas das causas técnicas (AT04) |
| AT04 | A solução da empresa: repositório, *branch*, revisão | É o que os serviços precisam oferecer (AT05) |
| AT05 | A comparação e a recomendação | Vira o parecer da Aula 20 |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Fechar o registro da SA3 (Aula 16) e escrever, na folha de cada aluno, o que ele atingiu e o que falta.
- [ ] Combinar com a coordenação os dias da recuperação da SA3, segundo o Regimento (PEN-04).
- [ ] **Montar os trios.** Eles ficam juntos até a Aula 20. Misture ritmos diferentes e evite pôr juntas pessoas que estão em conflito. Se sobrar gente: um ou dois grupos de quatro. Com uma dupla, cada pessoa pesquisa um serviço, e o terceiro sai da Ficha de Reserva.
- [ ] Pedir à TI o acesso a `docs.github.com`, `support.atlassian.com`, `www.atlassian.com` e `learn.microsoft.com` (PEN-05).
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] **Reabrir as páginas da pesquisa** (`../Atividades/Links_da_Pesquisa.md`) no navegador do laboratório e comparar com o Gabarito, seção 5. O que mudou, anote à mão. São 15 minutos, e é a preparação mais importante desta aula.
- [ ] Fazer a AT01 e a AT03 num computador do laboratório.
- [ ] Imprimir as cartas: `../Atividades/Cartas_A_Semana_Perdida.pdf`, 3 páginas A4, quatro cartas por página. **Um jogo por trio.** Cortar na linha tracejada. **Separe as cartas do cenário** (página 3): elas só aparecem na E6, uma por trio.
- [ ] Imprimir, por trio: o Quadro (`../Atividades/Quadro_de_Analise_do_Caso.pdf`, 2 páginas, frente e verso; em A3, se a escola tiver) e o caso (`../Atividades/Caso_A_Semana_Perdida.pdf`).
- [ ] Imprimir, por aluno: o caderno, da AT01 à AT05, e o semáforo. Para quem precisar: a AT07.
- [ ] Imprimir para você: a Ficha de Reserva, a lista Q1 a Q6 e o registro.
- [ ] Compactar `Codigo_Fonte` e `Links_da_Pesquisa.pdf` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`. **Não** mande as cartas nem o caso no `.zip`: eles entregam a investigação.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`, e **depois** da aula.

<img src="../Atividades/img/cartas_pistas.png" alt="As oito pistas do caso: mensagem, tela, bilhete, conversa, propriedades do arquivo, e-mail, ordem de manutenção e livro do turno" width="560">

### No dia, antes de os alunos chegarem (10 min)

- [ ] **Preparar a demonstração.** No Terminal, dentro da pasta `Demonstracao_A_Nuvem_Avisa`:

```text
powershell -ExecutionPolicy Bypass -File Preparar_Demonstracao.ps1
```

A resposta é `Pronto. Abra um Terminal em C:\LOG\Demonstracao17\computador_1 e outro em C:\LOG\Demonstracao17\computador_2.` Se a escola bloquear scripts, veja a seção 4.

- [ ] Abrir os **dois** Terminais, lado a lado, com a letra grande. Um em `computador_1`, outro em `computador_2`.
- [ ] Copiar os dois projetos da AT03 para `LOG\Demonstracao` e executar uma vez.
- [ ] Deixar fita adesiva e canetas para a visita da E7.
- [ ] Deixar `Gabaritos` numa pasta sua, **fechada**, e as cartas do cenário num envelope.
- [ ] Pôr as folhas da SA3 em ordem de chamada, dobradas.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, ensaiar a demonstração e fazer a AT01 e a AT03 | 1h30 | 30 min |
| Reabrir as páginas da pesquisa e conferir o gabarito | 15 min | 15 min |
| Imprimir e cortar as cartas | 25 min | 5 min |
| Montar os trios e as folhas da SA3 | cerca de 5 min por aluno | o mesmo |
| Depois da aula: ler os Quadros e contar o semáforo | cerca de 4 min por trio | o mesmo |

---

## 3. Passo a passo da aula

### E1 — O painel não avisou (20 min · slides 1 a 6)

1. **A devolutiva da SA3 (12 min · slides 1 e 2).** Entregue as folhas dobradas, uma por uma. O slide 2 fica na tela: cada um lê a própria folha em silêncio e escreve, no verso, **uma coisa para manter** e **uma para melhorar**. Enquanto isso, passe nas mesas, meio minuto em cada uma. Com quem tem recuperação, combine só o **dia**: a conversa longa é em particular, depois da aula.

> Não leia resultados em voz alta, não compare alunos e não mostre a lista no projetor.

2. **O começo do caso (4 min · slides 3 a 5).** Conte devagar: "A Metalúrgica Horizonte tem um painel que avisa quando uma prensa esquenta. Na quarta-feira, a P-07 parou por aquecimento. Seis horas parada. O painel estava ligado. E quase não avisou." Pare aí. "O que pode ter acontecido?" Aceite três palpites e **não diga** se estão certos. Mostre as atividades e os tempos em um minuto.
3. **Os trios e a pasta (4 min · slide 6).** Leia a lista dos trios. Cada um copia os arquivos para `LOG\Aula17`. Diga: "este é o trio até o fim da SA4. Na próxima aula, vocês vão usar um repositório só".

### E2 — Quem salva por último ganha (30 min · slides 7 a 15)

#### Atividade 1 — O arquivo do time (AT01 · 20 min · slides 8 a 11, 14 e 15)

| | |
|---|---|
| **O que vai ser ensinado** | Copiar um arquivo por cima do outro apaga o trabalho de quem copiou antes, sem aviso |
| **Ferramenta** | Explorador de Arquivos e Bloco de Notas, um computador por trio |
| **O que esperar do aluno** | "Todos fizeram certo, e mesmo assim só ficou a mudança da pessoa 3" |

1. **Parte A (10 min · slides 9 e 10).** Um computador por trio, e o teclado passa de mão em mão. **A regra que faz a atividade funcionar:** os três copiam o arquivo **antes** de qualquer mudança. Diga em voz alta: "todo mundo já tem a sua cópia? Agora, sim, podem mudar".
2. O Windows pergunta se quer substituir. Pare a turma na primeira vez: "leiam a pergunta. Ela diz o que vai ser perdido?".
3. **Parte B (4 min · slide 11).** Peça a três trios o que ficou no arquivo. Depois: "alguém errou a tarefa?". Deixe a resposta "não" ser dita por eles. **É a ideia da aula inteira.** Desenhe no quadro as três cópias e as três setas (Gabarito, seção 1).

**Se um trio ficou com duas ou três mudanças certas,** alguém copiou depois de o colega devolver. Não corrija: use. "Por que com vocês deu certo?" Porque trabalharam um depois do outro. "E se os três estivessem em cidades diferentes?"

#### Demonstração — A nuvem avisa (8 min · slides 12 e 13)

Dois Terminais lado a lado. Peça a dois alunos para fazerem o papel dos dois computadores.

1. **Computador 1.** `notepad jogo_de_sabado.txt`, mude para **10h**, salve e feche. Depois:

```text
git add .
git commit -m "Horário: 10h"
git push
```

2. **Computador 2.** `notepad jogo_de_sabado.txt`. Mostre: ainda está **9h**. "Ele sabe que o horário mudou?" Mude o local para **ginásio municipal**, salve e feche. Depois:

```text
git add .
git commit -m "Local: ginásio municipal"
git push
```

3. Leia a resposta com a turma: `! [rejected] main -> main (fetch first)`. Traduza: "recusado: há algo lá que você ainda não tem aqui".
4. Pergunte: "alguma mudança se perdeu?". Nenhuma: a do horário está na nuvem, a do local está no computador 2. "Qual é a diferença para o arquivo do time?" **O aviso.**
5. "E agora, como ele envia?" Guarde a pergunta: é a Aula 18. **Não** faça o `git pull` hoje e não ensine o `--force`.

#### Quatro jeitos de guardar (6 min · slides 14 e 15)

Retome a Aula 5 em um minuto (slide 14). Os trios fazem a Parte C em três minutos. Na conferência, a dúvida é entre a etapa 3 e a 4: "se o servidor sai do ar, quem ainda tem o histórico?".

### E3 — As pistas (30 min · slides 16 a 21)

#### Atividade 2 — As pistas e o caso (AT02 · 23 min)

| | |
|---|---|
| **O que vai ser ensinado** | Reconstruir os fatos com prova, antes de dar opinião |
| **Ferramenta** | As cartas A a H; depois, o texto do caso. Sem computador |
| **O que esperar do aluno** | A linha do tempo certa e a carta que mostra o arquivo substituído |

1. **Regras (3 min · slides 16 a 18).** Entregue as cartas embaralhadas. As letras **não** estão em ordem. Regra única: cada pista é lida em voz alta para o trio.
2. **Parte A (10 min · slide 18).** Circule. Os trios travam nas duas quartas-feiras. Pergunta que ajuda: "qual destas cartas fala de um dia que só pode ser **depois** do sábado?". Aos 8 minutos, peça o palpite escrito.
3. **Conferência (4 min · slide 19).** Um trio diz a ordem, e os outros mostram a carta que concorda. Ordem: **F, C, H, A, E, B, G, D**. Pergunte: "em que momento as correções se perderam?". Ainda não confirme a causa: "vamos ler".
4. **Parte B (8 min · slide 20).** Entregue o texto. Leitura em voz alta, revezando. Quem termina antes sublinha as três medidas da empresa.
5. **Parte C (5 min · slide 21).** A pergunta 2 é a mais importante: "o Sandro sabia?". Não sabia. Quem disser "devia ter prestado atenção" recebe a pergunta do dia: "com outra pessoa, seria diferente?".

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| O bilhete do Igor (C) no fim | Confundiu as quartas-feiras | "O painel já tinha a P-09 antes da visita?" |
| A carta E antes da A | Não olhou a hora | "O que vem primeiro, o pedido ou a cópia?" |
| "A culpa é da supervisão, que pediu em cima da hora" | Procura de culpado | "O pedido foi errado? O que faltou para ele ser atendido sem risco?" |

### E4 — O que a linha deixou de ver (30 min · slides 22 a 28)

#### Atividade 3 — O que a linha deixou de ver (AT03 · 28 min)

| | |
|---|---|
| **O que vai ser ensinado** | Um programa que executa pode estar errado; comparar duas versões; corrigir uma coisa por vez |
| **Ferramenta** | Visual Studio e Terminal, um computador por pessoa |
| **O que esperar do aluno** | 10 alertas no fim, com o título novo, e a explicação de cada correção |

1. **Três tipos de problema (2 min · slides 22 a 24).** "Qual destes ninguém avisa?" O terceiro.
2. **Parte A (7 min · slide 26).** Os dois programas leem o mesmo arquivo. Uma versão mostra 1 alerta; a outra, 10. Deixe a turma dizer o número.
3. **Parte B (6 min · slides 25 e 26).** Mostre o exemplo do churrasco antes. O comando é longo: a tecla **Tab** completa os nomes. Quem ficar preso na tela aperta **q**.
4. **Parte C (12 min · slide 27).** A regra: **palpite, corrige, executa, anota**. A resposta certa é 1, 6, 9, 10. O palpite errado não é problema: é o que faz pensar.
5. **Parte D (3 min · slide 28).** "Sem a cópia de quinta, como vocês descobririam o que faltava?"

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| Corrigiu a prensa primeiro e "não mudou nada" | A P-09 só passa do limite de 80 na última linha, que não é lida | "Que valores a P-09 tem no arquivo? Algum passa de 80?" |
| 9 alertas no fim | Escreveu `>` no lugar de `>=`, ou não corrigiu a última linha | "Quanto marcou a P-03 na terça?" |
| 0 alertas | Usou `&&` entre as prensas | "Uma máquina pode ser a P-03 **e** a P-07 ao mesmo tempo?" |
| `IndexOutOfRangeException` | `<=` no `for` | "Se há 16 linhas, qual é o número da última?" |
| `error: Could not access` | Terminal na pasta errada ou nome incompleto | "O que o `dir` mostra aqui?" |
| O `git diff` não mostra nada | A pasta `LOG` está dentro de um repositório, e faltou o `--no-index` | "Que parte do comando faltou?" |
| Mudou o título de volta para "Prensas" | Copiou o arquivo de quinta por cima | "Você acabou de fazer o que o Sandro fez. O que se perdeu?" O título. |

**Aproveite este último erro.** Se alguém resolver tudo copiando o arquivo de quinta por cima, pare a turma por um minuto: é o caso acontecendo de novo, dentro da sala.

**Quem terminar antes** faz a AT06.

### Intervalo (15 min · slide 29)

Durante o intervalo, deixe um Quadro em cada mesa.

### E5 — Por que aconteceu (35 min · slides 30 a 37)

#### Atividade 4 — Por que aconteceu, e a solução da empresa (AT04 · 28 min)

| | |
|---|---|
| **O que vai ser ensinado** | Causa técnica e causa de comportamento; dizer o fato e fazer um pedido; julgar uma solução com argumento |
| **Ferramenta** | O Quadro, partes 1 a 3; o caderno, na Parte B |
| **O que esperar do aluno** | Causas com a pista que prova; mensagens sem adjetivo; uma posição com um fato do caso |

1. **Duas perguntas (3 min · slides 30 a 33).** Use o exemplo da quadra. "Foi o Leo" não é causa: tire o Leo, e o endereço continua em três lugares.
2. **Parte A (9 min · slide 32 na tela).** Circule com uma pergunta só: "**que pista prova isso?**". Quem escrever "falta de atenção" recebe: "o que ajudaria uma pessoa sem atenção a não errar?".
3. **Parte B (8 min · slide 34).** Individual e em silêncio, 5 minutos. Depois, troca com um colega. Leia **uma** boa reescrita em voz alta, se a pessoa deixar.
4. **As três medidas (3 min · slide 35).** Siga o desenho com o dedo. *Branch* e *pull request* são só apresentados: ninguém cria hoje.
5. **Parte C (8 min · slides 36 e 37).** Lembre a regra: opinião com um fato do caso. O estudo de caso pede que o aluno concorde, discorde ou proponha outra solução (MSEP p. 116-117). Se todos concordarem, defenda o contrário: "são só três pessoas. Um pendrive na gaveta resolvia".
6. **Três opiniões (4 min · slide 37).** Uma a favor, uma contra, uma alternativa. Não feche a discussão: não há resposta única.

**Se a conversa esquentar,** volte para o papel: "o que está escrito no caso?". Não use brigas reais da turma como exemplo. Se alguém contar uma situação pessoal, agradeça e combine de conversar depois, em particular.

### E6 — Que serviço usar? (50 min · slides 38 a 47)

#### Atividade 5 — Que serviço esta empresa deve usar? (AT05 · 43 min + a visita)

| | |
|---|---|
| **O que vai ser ensinado** | Pesquisar em página oficial, comparar com critérios e recomendar para um cenário |
| **Ferramenta** | Navegador, sem conta; `Links_da_Pesquisa`; Quadro, partes 4 a 6; uma carta do cenário |
| **O que esperar do aluno** | Três critérios, três serviços, três fontes e uma recomendação que diz também o que se perde |

| Quando | O que fazer |
|---|---|
| 0 a 7 min | **O exemplo** (slides 38 a 42). O mesmo Git, três casas. A comparação das quadras: "se o time joga aos sábados, a resposta muda?". As três regras da pesquisa |
| 7 a 23 min | **Parte A, a ficha** (slides 43 e 44). Uma pessoa, um serviço. Quem lê inglês com mais facilidade fica com o Bitbucket. Aos 5 minutos, passe em quem ainda não achou a pergunta 1: indique a AT07 |
| 23 a 35 min | **Parte B, ensinar** (slide 45). Dois minutos por pessoa. Marque o tempo em voz alta. Depois, preencher |
| 35 a 50 min | **Parte C, recomendar** (slides 46 e 47). **Só agora** entregue a carta do cenário, uma por trio, alternando 1, 2 e 3 |

O que aparece em cada página, para a pergunta 1 (a resposta está coberta):

<img src="../img/onde_procurar.png" alt="O título do trecho em cada página, com a resposta coberta" width="560">

<div style="break-inside: avoid">As cartas do cenário:<br><img src="../Atividades/img/cartas_cenarios.png" alt="As três cartas do cenário: a equipe vai crescer, as tarefas já estão no Jira e a revisão é obrigatória" width="520"></div>

**Aviso de cookies.** O site da Atlassian mostra um. Oriente a escolher **Rejeitar todos**. Se pedir para criar conta, é a página errada: volte ao endereço da lista.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não acho nada, a página é enorme" | "Que palavra você usaria para procurar? **Ctrl + F**." |
| "Está tudo em inglês" | "Ache o título primeiro. Agora, botão direito e **Traduzir para português**." |
| "Achei num vídeo" | "Ótimo começo. Em que página do serviço está escrito isso?" |
| "A inteligência artificial disse que são dez pessoas" | "Vamos conferir na página. Quem está certo?" |
| "A página não diz" | "Onde você procurou? Então escreva: a página não informa." |
| "O melhor é o GitHub, porque já usamos" | "É um argumento. O que a carta exige? Ele atende?" |
| "Os três são iguais" | "O Git é o mesmo. E o número de pessoas?" |
| Copiou um parágrafo inteiro | "Me explique com as suas palavras. Agora escreva isso." |

**Carta 3:** é a mais difícil. O critério do grupo precisa de três páginas a mais, uma por pessoa. Entregue para trios que terminaram a Parte B no tempo.

**A resposta de cada carta** está no Gabarito, seção 5. Aceite outra, se o argumento responder ao que a carta exige.

### E7 — A visita aos quadros (20 min · slides 48 a 50)

1. **Preparar (2 min · slide 48).** Quadros na parede ou nas mesas. Cada trio visita dois, de preferência com outra carta. Mostre o slide 49: um comentário que ajuda e um que não ajuda.
2. **A visita (16 min · slide 49).** 5 + 5 minutos, e 6 para voltar, ler e responder a uma pergunta. Fique perto de quem costuma ser irônico.
3. **O fechamento (2 min · slide 50).** "Dois trios recomendaram serviços diferentes. Quem errou?" Ninguém: o cenário era outro.

### E8 — Fechamento (10 min · slides 51 a 53)

1. **Três ideias (3 min · slide 51).** Peça à turma que complete as frases.
2. **Semáforo (4 min · slide 52).** Individual, no papel. Embaixo, o **usuário** do GitHub, letra por letra. **Nenhuma senha.** Recolha com os Quadros.
3. **Próxima aula (3 min · slide 53).** Cada trio terá um repositório, e cada pessoa fará uma mudança com *pull request*. Peça que todos cheguem com a conta do GitHub abrindo.

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| Uma página não abre | Bloqueio da rede, ou o endereço mudou | Procurar pelo título no site do serviço. Se for a rede, a Ficha de Reserva daquele serviço |
| O script da demonstração não executa | A escola bloqueia scripts | Preparar à mão, com os comandos abaixo |
| `A pasta C:\LOG\Demonstracao17 já existe` | Sobrou de outra turma | Apagar a pasta e executar de novo |
| `git push` do computador 2 foi aceito | Faltou o commit ou o push do computador 1 | Apagar a pasta e preparar de novo |
| `git` não é reconhecido | Falta o Git nesse computador | Fazer a Parte B da AT03 em dupla, com um computador que tenha |
| `Could not find file 'maiores_do_dia.csv'` | O aluno abriu só o `Program.cs` | Abrir pelo arquivo `.csproj` |
| O painel mostra os acentos trocados | Fonte ou configuração do console | Não muda o resultado. Seguir |

#### A demonstração, preparada à mão

```text
mkdir C:\LOG\Demonstracao17
cd C:\LOG\Demonstracao17
git init --bare -b main nuvem.git
git clone nuvem.git computador_1
cd computador_1
```

Copie `jogo_de_sabado.txt` para `computador_1`. Depois:

```text
git config user.name "Pessoa 1"
git config user.email "pessoa1@example.com"
git add .
git commit -m "Jogo de sábado"
git push
cd ..
git clone nuvem.git computador_2
cd computador_2
git config user.name "Pessoa 2"
git config user.email "pessoa2@example.com"
```

O Git avisa, na primeira cópia, que o repositório está vazio: `warning: You appear to have cloned an empty repository.` É o esperado.

### Aula sem internet

A AT01, a AT02, a AT03, a AT04 e a demonstração **não** usam internet. Só a E6 muda:

1. Recorte a `Ficha_de_Reserva_dos_Servicos.pdf`: uma ficha para cada pessoa.
2. A Parte A vira leitura e resposta com as próprias palavras, em 10 minutos. Os 6 que sobram vão para a Parte C.
3. A fonte e a data são as da ficha (24/12/2026).
4. Na Aula 18, com internet, cada trio confere **um** dado na página.

### Se faltar tempo

| Onde atrasou | O que encurtar |
|---|---|
| E1, com a turma grande | Entregar as folhas na saída. Ficam 8 min: o caso e os trios |
| E3 | Ler só as seções 1 a 4 do caso; o quadro dos três meses vai para a E5 |
| E4 | Fazer a Parte C com a turma, no projetor |
| E6 | Usar só as perguntas 1 e 3 da ficha. A 2 é respondida na Aula 18, na prática |
| E7 | Uma visita, em vez de duas |

**Não corte a E5:** é a primeira observação da inteligência emocional e o centro do estudo de caso.

---

## 5. Registro depois da aula

- Leia os Quadros com a lista Q1 a Q6 e escreva em cada um: um ponto forte e **um** item para completar. Os Quadros voltam na Aula 18 e viram o parecer na Aula 20. **Não perca nenhum:** se puder, tire uma foto.
- Anote as observações da LOG-CS03, sem nível.
- Conte os vermelhos de cada frase do semáforo: a Aula 18 começa pela frase com mais vermelhos.
- Passe a limpo os **usuários do GitHub**, por trio, e confira se existem. Eles são os convidados dos repositórios da Aula 18.
- Anote o que mudou nas páginas dos serviços e atualize o Gabarito, seção 5, e a Ficha de Reserva, com a data nova.
- Anote o tempo real da Parte A da AT05: é o que mais pode variar.
- Marque com cada aluno em recuperação da SA3 o dia combinado.
