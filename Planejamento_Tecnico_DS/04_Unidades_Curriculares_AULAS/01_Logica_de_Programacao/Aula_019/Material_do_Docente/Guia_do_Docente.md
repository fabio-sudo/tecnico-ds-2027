# Guia do docente — tutorial para aplicar a Aula 19 (LOG-A019) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_019.md`;
> - lista M1 a M5, observação e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_019.md`;
> - textos para colar na demonstração: `Demonstracao_Cantina_do_Time/Roteiro_da_Demonstracao.txt`;
> - guia da ferramenta: Git, seções 41 a 46;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (50 slides).
>
> **Sobre o que foi testado.** Os programas, os comandos e o caminho inteiro no site foram executados em 24/12/2026, num repositório privado de teste, com **uma conta só** fazendo os três papéis. Continuam sem teste: **Approve** com uma segunda conta e resolver um conflito só pelo Editor de Mesclagem do Visual Studio.

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-5 | A pergunta que ficou | O que a Aula 18 deixou em aberto | Repositório do trio | A `main` igual nos três computadores |
| E2 | 45 | 6-14 | **Atividade 1** — Duas ideias para a mesma falta | Provocar, ler as marcas, resolver e desistir | **Terminal**; Bloco de Notas | "Em cima é a minha *branch*; embaixo, o que está chegando" |
| E3 | 20 | 15-18 | **Atividade 2** — Quem fica? | Decidir o que fazer com os dois lados | **Cartas** | "Esta não é decisão nossa: tem que perguntar" |
| E4 | 35 | 19-25 | **Atividade 3** — Três pedidos, e um conflito marcado | O conflito visto no *pull request* | **Visual Studio**; Terminal; **GitHub** | "Ninguém errou" |
| — | 15 | 26 | Intervalo | — | — | — |
| E5 | 50 | 27-39 | Demonstração; **Atividade 4** — Resolver o conflito do trio | Resolver, compilar, testar e gravar | **Visual Studio**; Terminal; GitHub | `OK`, `OBSERVAR` e `ALERTA` na tela, e um commit de mesclagem de cada pessoa |
| E6 | 10 | 40-42 | A conversa e a prevenção | Falar sem culpa; ter menos conflitos | — | Duas ideias para a equipe |
| E7 | 35 | 43-46 | **Atividade 5** — O rascunho do parecer | Escrever com fatos | Bloco de Notas; Terminal | Uma parte por pessoa, enviada |
| E8 | 15 | 47-50 | Fechamento | — | Última folha do caderno | A conferência e o semáforo |

Soma: 15 + 45 + 20 + 35 + 50 + 10 + 35 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "conflito não é erro: é uma pergunta do Git".

**O caminho da aula.** Cada atividade usa a anterior:

| Etapa | O que entra | Onde volta |
|---|---|---|
| AT01 | As três marcas, num arquivo de texto | São as mesmas marcas no código (AT04) |
| AT02 | Os dois cabem, só um vale, precisa perguntar | É a primeira decisão da AT04 |
| AT03 | O conflito no site, com dois pedidos certos | É o que cada pessoa resolve (AT04) |
| AT04 | A `main` com `OK` e `OBSERVAR` | Vira a parte 3 do parecer (AT05) |
| AT05 | Três partes do rascunho, cada uma na sua *branch* | São revisadas e juntadas na Aula 20 |

---

## 2. Antes da aula

### Uma semana antes

- [ ] Abrir o repositório de cada trio e conferir: os três *pull requests* da Aula 18 foram juntados? **A `main` precisa ter as três melhorias.**
- [ ] Trio com pedido aberto ou programa quebrado: combine de resolver antes, ou separe para ele a pasta `Ponto_de_Partida/Monitor_do_Trio` (veja "Trio sem o programa pronto", na seção 4).
- [ ] Separar quem ainda não atingiu o LOG-SA4-CR01: o *pull request* da AT03 é a nova oportunidade.
- [ ] Faltou gente? Uma dupla faz os pedidos 1 e 2, e o pedido 3 fica com o docente ou com quem terminar primeiro. Com quatro pessoas, a quarta recebe `Grupo_de_Quatro/pedido_4.txt`.

### Um dia antes

- [ ] **Preparar o conflito da demonstração** (15 min), no repositório `cantina-do-time` da Aula 18, com o pedido `melhoria-total` já juntado. Os textos estão em `Roteiro_da_Demonstracao.txt`.
    1. `git switch main` e `git pull`.
    2. `git switch -c tamanho-do-copo`. Troque a linha dos copos pela primeira versão do roteiro. Grave, envie e abra o *pull request*.
    3. `git switch main` e `git switch -c copo-com-granola`. Troque **a mesma linha** pela segunda versão. Grave, envie e abra o *pull request*.
    4. No site, junte **só** o do tamanho do copo.
    5. Abra o outro: ele deve mostrar `This branch has conflicts that must be resolved`. **Pare aí.** A resolução é na aula.
- [ ] Não tem mais o repositório da Aula 18? A pasta `Demonstracao_Cantina_do_Time/Cantina` tem o programa no ponto certo: crie um repositório novo com ela, como na Aula 18.
- [ ] Fazer a AT01 e a AT04 num computador do laboratório.
- [ ] Imprimir, por trio: as cartas (`../Atividades/Cartas_Quem_Fica.pdf`, 2 páginas; corte na linha tracejada). Por aluno: a Lista da Mesclagem (`../Atividades/Lista_da_Mesclagem.pdf`).
- [ ] Imprimir, por aluno: o caderno, da AT01 à AT05, e a última folha **separada**, porque ela é recolhida. Para quem precisar: a AT07.
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`.
- [ ] Pedir aos trios que tragam o **Quadro de análise** da Aula 17, ou separar as cópias que ficaram com você.
- [ ] Conferir as anotações dos slides: as **respostas** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`, e **depois** da aula.

<img src="../Atividades/img/cartas_quem_fica.png" alt="As seis cartas Quem fica: aviso do time, jogo de plataforma, cartaz do campeonato, placar do vôlei, tela final do jogo e ingresso do ginásio" width="600">

### No dia, antes de os alunos chegarem (10 min)

- [ ] Abrir, lado a lado: o Terminal em `C:\LOG\cantina-do-time`, o Visual Studio com o projeto `Cantina` e o navegador no *pull request* em conflito. Letra grande nos três.
- [ ] Voltar o Terminal para a `main`: `git switch main`.
- [ ] Abrir `Roteiro_da_Demonstracao.txt` no Bloco de Notas.
- [ ] Deixar `Gabaritos` numa pasta sua, **fechada**.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial e fazer a AT01 e a AT04 | 1h15 | 30 min |
| Preparar o conflito da cantina | 20 min | 10 min |
| Conferir a `main` dos trios | cerca de 3 min por trio | o mesmo |
| Imprimir e cortar as cartas | 15 min | 5 min |
| Depois da aula: conferir os commits de mesclagem e contar o semáforo | cerca de 3 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — A pergunta que ficou (15 min · slides 1 a 5)

1. **A frase mais vermelha (4 min · slides 1 a 3).** Diga qual frase do semáforo da Aula 18 teve mais vermelhos e responda com um exemplo só. Se foi a primeira, "por que a pasta muda", troque de *branch* no projetor.
2. **A pergunta (4 min · slide 4).** "Na última aula, três pessoas mudaram o mesmo arquivo e nada sumiu. **E se duas mudarem a mesma linha?**" Colha palpites: "o último ganha", "dá erro", "ele junta". Não responda ainda.
3. **Os três computadores iguais (7 min · slide 5).** Todos, na pasta do repositório: `git switch main`, `git pull`, executar. A tela precisa mostrar "Leituras recebidas", "faltam" e "Maior do turno". **Quem não vir isso levanta a mão agora**, e não na E4. Todos copiam os arquivos de hoje para `LOG\Aula19`.

### E2 — Duas ideias para a mesma falta (45 min · slides 6 a 14)

#### Atividade 1 — Duas ideias para a mesma falta (AT01 · 32 min)

| | |
|---|---|
| **O que vai ser ensinado** | O que é um conflito, o que dizem as três marcas, como resolver e como desistir |
| **Ferramenta** | Terminal e Bloco de Notas, um computador por pessoa |
| **O que esperar do aluno** | "Em cima está o que há na minha *branch*. Embaixo, o que está chegando" |

1. **A ideia (6 min · slides 6 e 7).** "A Lia quer a bola no canto. Outra pessoa quer por cima da barreira. As duas ideias são boas, e a linha é uma só." Siga o desenho com o dedo até o ponto vermelho.

<img src="../img/duas_ideias.png" alt="A branch ideia-da-lia e a main mudam a mesma linha. No ponto em que se encontram, o Git para e pergunta" width="560">

2. **Como fazer (3 min · slides 8 e 9).** Mostre o caminho da Parte A. Avise: "**hoje eu quero que dê conflito. Quem não conseguir me chame**". Isso tira o medo da mensagem.
3. **Parte A (12 min).** Insista em **salvar e fechar** o Bloco de Notas antes de trocar de *branch*. Quando a maioria vir `CONFLICT`, pare e mostre o **slide 10**. Leia o arquivo com a turma, de cima para baixo: "onde eu estou? Então, de quem é o lado de cima?".
4. **Parte B (12 min · slides 11 e 12).** Escreva no quadro: **ler, escrever, executar, gravar**. A pergunta que evita o erro mais comum: "**quantas linhas de falta o arquivo deve ter?**" Uma. "E quantas marcas?" Nenhuma.
5. **Parte C (8 min · slide 13).** Aqui não há versão que sirva aos dois. Espere alguém escrever "Lateral: Bia e Davi" e pergunte: "o time joga com doze?". A saída é desistir e perguntar.
6. **Conversa (4 min · slide 14).** "E se o Git escolhesse sozinho?" Alguém perderia o trabalho sem saber, como na semana perdida.

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| Juntou sem conflito, com `Fast-forward` | Não fez o commit na `main`, ou fez os dois na mesma *branch* | "Quantas ideias o `git log --oneline --all` mostra?" |
| O Bloco de Notas mostra a ideia errada | Ele estava aberto na troca de *branch* | "Você fechou e abriu de novo?" Fechar **sem salvar** |
| `Committing is not possible` | Faltou o `git add .` | "O Git já sabe que você resolveu?" |
| Gravou com as marcas dentro | Digitou os comandos sem abrir o arquivo | "Leia para mim o `type`." Apagar e gravar de novo |
| Um editor abriu no Terminal | `git commit` sem o `-m` | Esc, `:wq`, Enter. Da próxima, `-m` |

### E3 — Quem fica? (20 min · slides 15 a 18)

#### Atividade 2 — Quem fica? (AT02 · 16 min)

| | |
|---|---|
| **O que vai ser ensinado** | Resolver um conflito é decidir. Às vezes, a decisão é de outra pessoa |
| **Ferramenta** | As cartas. Sem computador |
| **O que esperar do aluno** | Um motivo para cada monte, e a carta 2 no monte "precisa perguntar" |

1. **Abertura (2 min · slides 15 a 17).** "As marcas vocês já sabem ler. Agora, o difícil: o que fazer com elas." Apresente os três montes.
2. **Parte A (9 min).** Peça que leiam **o porquê** de cada lado, e não só o código. É ele que decide a carta 6.
3. **Parte B (7 min).** A carta 4 é a mais rica: cada lado conserta metade da regra. Pergunte: "25 a 24. Acabou?".
4. **Conversa (2 min · slide 18).** "Qual carta vocês não puderam resolver?" A 2. "O que teria acontecido se vocês escolhessem assim mesmo?" O jogo sairia errado para metade dos jogadores.

### E4 — Três pedidos, e um conflito marcado (35 min · slides 19 a 25)

#### Atividade 3 — Três pedidos, e um conflito marcado (AT03 · 29 min)

| | |
|---|---|
| **O que vai ser ensinado** | O caminho da Aula 18 outra vez, até o site dizer que não dá para juntar |
| **Ferramenta** | Visual Studio, Terminal e GitHub, um computador por pessoa |
| **O que esperar do aluno** | Prever que 1 e 2 se encontram, e dizer que ninguém errou |

1. **Os pedidos (4 min · slides 19 e 20).** Primeiro, os três casos: arquivos diferentes, longe, e na mesma linha ou vizinha. Depois: "três áreas pediram uma mudança no mesmo dia. Quem está certo?" As três.
2. **Parte A (5 min · slide 21).** O palpite é o centro: "que dois pedidos vão se encontrar?". Não confirme.
3. **Parte B (10 min).** Quase tudo é repetição da Aula 18, com menos ajuda. Passe com a pergunta: "**mostre o seu `git branch`**". As pessoas 1 e 2 devem mexer **exatamente** no lugar indicado: se o pedido 1 for colado em outro lugar, o conflito não aparece.
4. **Parte C (6 min · slide 22).** Revisão curta: um comentário, ou o que está bom. A pergunta importante é a última do caderno: "o pedido tem algum erro?". **Não.** Guarde essa resposta.
5. **Parte D (8 min · slides 23 e 24).** Primeiro o 1, depois o 3. O 2 fica. Se o aviso não aparecer, F5. Pode levar alguns segundos.
6. **Quem errou? (2 min · slide 25).** Volte à resposta da Parte C: os dois foram revisados e estavam certos. **Ninguém errou.** Peça que deixem o site aberto e não cliquem em **Resolve conflicts**.

**Erros que vão aparecer:**

| O que aparece | Causa | O que fazer |
|---|---|---|
| O pedido 2 junta sem conflito | O bloco do pedido 1 foi colado longe do `return "normal";` | Deixe juntar e use o plano "O conflito não apareceu", na seção 4 |
| Juntaram o 2 antes do 1 | Pressa | Agora o conflito está no pedido 1. A AT04 funciona igual, na *branch* `faixa-observar` |
| O conflito aparece no pedido 3 | A tabela foi colada no meio do README, ou a `main` não estava atualizada | Resolver com o trio: é mais um conflito de treino |
| `rejected` no `git push` | A *branch* já existe na nuvem, da Aula 18 ou de outra pessoa | "Leia o nome no seu arquivo" |
| Clicaram em **Resolve conflicts** | Curiosidade | Fechar a página sem **Mark as resolved**. Nada muda |

### Intervalo (15 min · slide 26)

Veja no projetor **desligado** os repositórios dos trios: há um *pull request* em conflito em cada um? Os que não têm são a sua primeira parada depois do intervalo.

### E5 — Resolver o conflito do trio (50 min · slides 27 a 39)

#### Demonstração — A cantina em conflito (9 min · slides 27 a 30)

1. Mostre o *pull request* da cantina em conflito, no site. "Dois pedidos do time: o tamanho do copo e a granola."
2. No Terminal: `git switch main`, `git pull`, `git switch copo-com-granola`, `git merge main`. **Leia `CONFLICT` em voz alta.** Diga: "eu trago a `main` para a minha *branch*. O conflito se resolve **aqui**, e não na `main`".
3. No Visual Studio, abra `Program.cs`. Mostre as marcas sublinhadas e os 3 erros na lista (slide 28).
4. **Pense em voz alta:** "em cima, a granola. Quem tem alergia precisa saber. Embaixo, o tamanho. As duas cabem". Apague as marcas e escreva a linha nova (slide 29).
5. **Execute.** "Compilou. Terminei?" Não: confira a tela. `Copos de açaí de 300 ml com granola: 3`, e o total continua `R$ 25,20`.
6. `git add .`, `git commit -m "Junta a main: tamanho e granola"`, `git push`. No site, F5: `No conflicts with base branch` (slide 30). Junte.

> **Não mostre o Editor de Mesclagem.** Se alguém clicar no link, a tela está no Guia do Git, seção 43. Uma ferramenta por vez.

#### Atividade 4 — Resolver o conflito do trio (AT04 · 38 min)

| | |
|---|---|
| **O que vai ser ensinado** | Juntar duas mudanças certas sem perder nenhuma, e provar com casos de teste |
| **Ferramenta** | Visual Studio, Terminal e GitHub; a Lista da Mesclagem na mesa |
| **O que esperar do aluno** | Três palavras na tela, zero avisos, cinco casos iguais e um commit de mesclagem seu |

<img src="../img/cada_um_resolve.png" alt="Os três resolvem o mesmo conflito, cada um na sua branch: palavra-ok, resolucao-1 e resolucao-3. Só a da pessoa 2 entra na main" width="560">

**Por que os três resolvem?** Para cada aluno ter a sua evidência. Só uma resolução entra na `main`, e a comparação ensina mais do que ver o colega digitar.

| Quando | O que fazer |
|---|---|
| 0 a 8 min | **Parte A, abrir** (slides 31 a 33). **Ninguém envia nada até os três verem o `CONFLICT`.** Se a pessoa 2 enviar antes, as outras recebem o conflito já resolvido. Peça que os trios levantem a mão com os três prontos |
| 8 a 22 min | **Parte B, resolver** (slides 34 e 35). Antes de mexer, a coluna "Deve ser", com a tabela do README. Aos 5 minutos, passe em quem ainda lê as marcas. Aos 10: "**quem tem um aviso na lista de erros?**" |
| 22 a 28 min | **Parte C, gravar** (slide 36). Antes do `git add`, a parte 3 da Lista da Mesclagem |
| 28 a 38 min | **Parte D, comparar e juntar** (slide 37). Telas lado a lado. O critério para escolher é o **caso de teste**, e não quem terminou primeiro |

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Não sei qual apagar" | "O que a manutenção pediu? E a operação? Você precisa apagar alguma das duas?" |
| Apagou só as marcas, e não aparece `OBSERVAR` | "Leia com 69,5. Em que `return` ele sai?" |
| Aparece `OBSERVAR`, mas também `normal` | "Quem pediu para tirar essa palavra?" |
| "Tem um aviso, mas funciona" | "O que ele diz? Por que um código seria inacessível?" |
| "Terminei, compilou" | "Mostre os cinco casos" |
| Está digitando a solução do colega | "Explique para mim o que acontece com 66" |
| `Already up to date` no `git merge main` | "Alguém já enviou?" A saída está no Gabarito, seção 4 |
| Quer recomeçar | `git merge --abort`, antes do commit |

**Observe a LOG-CS03** na Parte D: como cada um defende a sua solução, e como recebe que a escolhida seja a de outra pessoa.

**Quem terminar antes** faz a AT06 (slide 38): um programa que o Git junta sem reclamar e que não compila. É a melhor prova de que compilar faz parte de juntar. **Quem travar nos passos** usa a AT07.

**Conversa (3 min · slide 39).** "As três resoluções ficaram iguais?" "Alguma compilou e estava errada?" Se ninguém tiver errado, conte: deixar só o lado de baixo compila sem nenhum aviso, e a operação perde o pedido dela.

### E6 — A conversa e a prevenção (10 min · slides 40 a 42)

1. **O que dizer (3 min · slide 40).** Leia as três frases que acusam e peça à turma que diga de outro jeito. Os exemplos estão nas anotações do slide e no Material Teórico, seção 12.
2. **Como ter menos (4 min · slide 41).** Peça ideias **antes** de mostrar o slide. Quase sempre saem as quatro: começar do mais novo, mudanças pequenas, juntar logo, combinar antes.
3. **A semana perdida (3 min · slide 42).** "Na empresa, uma cópia por cima das outras: três correções sumiram. Hoje, dois pedidos na mesma linha: quantos sumiram?" Nenhum. "Quem impediu?" O Git parou, e **uma pessoa leu os dois lados**.

### E7 — O rascunho do parecer (35 min · slides 43 a 46)

#### Atividade 5 — O rascunho do parecer técnico (AT05 · 32 min)

| | |
|---|---|
| **O que vai ser ensinado** | Um parecer é feito de fatos que dá para provar. E um arquivo por pessoa evita conflito |
| **Ferramenta** | Bloco de Notas e Terminal; o Quadro da Aula 17 |
| **O que esperar do aluno** | De 6 a 10 linhas, com dias, números e nenhuma acusação |

1. **O combinado (2 min · slide 43).** "O parecer fica pronto na Aula 20. Hoje, cada um escreve a parte que já sabe."
2. **Parte A (5 min · slide 44).** A pergunta do caderno é a revisão da aula: por que estes três arquivos não vão dar conflito?
3. **Parte B (20 min · slide 45).** Silêncio. Para quem trava na primeira frase: "comece com o dia: *Na segunda-feira...*". Marque com um ponto de interrogação, no texto da tela, toda frase sem fato. Não corrija português agora: a revisão é na Aula 20.
4. **Parte C (7 min · slide 46).** Gravar e enviar. **Sem *pull request* hoje.** Quem não terminou envia o que tem: `git push` de um texto pela metade também é trabalho guardado.
5. **Fechamento (1 min).** Confira no site as três *branches* `parecer-1`, `-2` e `-3`.

### E8 — Fechamento (15 min · slides 47 a 50)

1. **Três ideias (4 min · slide 47).** A turma completa as frases: conflito é uma pergunta do Git; ler os dois lados antes de escrever; compilar não basta.
2. **Confira a sua resolução (4 min · slide 48).** Cada um abre o seu commit de mesclagem e marca os cinco itens. O que faltar ainda dá tempo de corrigir com um commit novo.
3. **Semáforo (4 min · slide 49).** Na mesma folha. Recolha.
4. **Próxima aula (3 min · slide 50).** É a **última da UC**: o parecer fica pronto, há tempo para recuperar o que faltou, e a turma olha para trás. Peça que tragam o Quadro da Aula 17 e que ninguém apague o repositório.

---

## 4. Problemas e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| O aviso de conflito demora no site | O GitHub ainda está calculando | Esperar alguns segundos e apertar F5 |
| `Your local changes would be overwritten by merge` | Há mudança não gravada na pasta | `git status`; gravar ou desfazer, e repetir |
| `Permission to ... denied` | O Git está usando a conta de outro aluno | Guia do Git, seção 27 |
| O programa não executa depois de juntar: erro de arquivo em uso | O programa anterior ficou aberto | Fechar a janela preta e executar de novo |
| `github.com` não abre | Bloqueio da rede | O plano sem internet, abaixo |

As mensagens do conflito estão traduzidas no Guia do Git, seção 46.

### Trio sem o programa pronto

A `main` do trio ficou sem as melhorias da Aula 18, ou não compila?

- **Faltam só as melhorias:** siga assim mesmo. Os três pedidos funcionam sobre o programa original. As linhas "Leituras recebidas" e "faltam" não aparecem, e os cinco casos são os mesmos. Foi testado.
- **O programa está quebrado:** uma pessoa copia `Program.cs` de `Ponto_de_Partida/Monitor_do_Trio/MonitorDoTrio` por cima, na `main`, executa, grava com `Volta ao ponto combinado` e envia. As outras fazem `git pull`.
- **Não há repositório:** crie com a pasta `Ponto_de_Partida/Monitor_do_Trio`, como na AT02 da Aula 18. Leva cerca de 10 minutos.

### O conflito não apareceu

Se o pedido 1 foi colado em outro lugar e tudo se juntou, o trio continua assim: a pessoa 2 cria a *branch* `palavra-certa` a partir da `main` e troca `return "OK";` por `return "BOM";`. A pessoa 1 cria `palavra-curta`, também a partir da `main`, e troca a mesma linha por `return "NORMAL";`. Enviam, juntam a primeira, e a segunda entra em conflito. É o caso **precisa perguntar**: o docente faz o papel da operação e responde "é `OK`".

### Aula sem internet

A AT01, a AT02 e o texto da AT05 não usam internet. O resto muda assim, **cada aluno no seu computador**, com a cópia do repositório da Aula 18:

1. **AT03:** cada um faz os três pedidos, um em cada *branch*, sempre a partir da `main`:

```text
git switch -c faixa-observar main
git switch -c palavra-ok main
git switch -c tabela-no-readme main
```

2. Depois, junta o 1 e o 3 na `main`:

```text
git switch main
git merge --no-edit faixa-observar
git merge --no-edit tabela-no-readme
```

3. **AT04:** `git switch palavra-ok` e `git merge main`. O conflito é o mesmo, e a resolução também.
4. Para terminar: `git switch main` e `git merge palavra-ok`.

Este caminho foi executado do começo ao fim em 24/12/2026. O `git log --oneline --graph` na tela vale como evidência do M5. O tempo é o mesmo, sem a revisão da Parte C.

### Se faltar tempo

| Onde atrasou | O que encurtar |
|---|---|
| E1 | O trio com problema usa o ponto de partida pronto, no intervalo |
| E2 | A Parte C da AT01, no projetor |
| E3 | A Parte B da AT02, só com as cartas 1, 4 e 6 |
| E4 | A Parte C: revisão falada, sem comentário no site |
| E5 | A demonstração, só com os slides 27 a 30 |
| E7 | A Parte B fica com 15 minutos; o resto é para casa, antes da Aula 20 |

**Não corte os casos de teste da AT04.** Deixar só o lado de baixo compila sem erro e sem aviso: só o caso de 62 °C mostra que o pedido da operação sumiu.

---

## 5. Registro depois da aula

- Abra o commit de mesclagem de cada pessoa. No site, em **Code**, escolha a *branch* e clique em **Commits**. A página do commit mostra **2 parents**. Marque a lista M1 a M5 e registre o **LOG-SA4-CR02**.
- Para comparar rápido, use o `git diff` do Gabarito, seção 4.
- Deixe **um comentário seu** no commit de cada aluno: um ponto forte e um passo para a próxima vez.
- Refaça a lista P1 a P5 para quem usou a nova oportunidade do LOG-SA4-CR01.
- Anote as observações da LOG-CS03, sem nível.
- Leia as três partes do parecer de cada trio e deixe **uma pergunta** em cada uma. É o começo da Aula 20.
- Conte os vermelhos do semáforo. **Quem ainda não atingiu o CR01 ou o CR02** entra no grupo de recuperação da Aula 20.
- Anote o tempo real da Parte B da AT04 e da AT05: são os que mais podem variar.
