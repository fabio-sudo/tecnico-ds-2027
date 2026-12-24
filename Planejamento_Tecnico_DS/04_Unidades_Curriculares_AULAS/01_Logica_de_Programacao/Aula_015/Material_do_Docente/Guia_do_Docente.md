# Guia do docente — tutorial para aplicar a Aula 15 (LOG-A015) · v0.1

> **Uso do docente.** Este guia segue a aula na ordem em que ela acontece e mostra, para cada atividade, **o que vai ser ensinado**, **a ferramenta**, **o que esperar do aluno** e **como conduzir**.
>
> **Documentos de apoio:**
>
> - roteiro com tempos: `../Plano_de_Aula.md`;
> - respostas: `Gabaritos/Gabarito_Aula_015.md`;
> - lista V1 a V6, portfólio e registro: `../Avaliacao/Criterios_e_Instrumentos_Aula_015.md`;
> - guias das ferramentas: Git, seções 21 a 28; Visual Studio, seção 22;
> - referências: `../Referencias.md`.
>
> Os números de slide são os de `../Apresentacao.pptx` (56 slides).
>
> **Sobre as telas.** As páginas do GitHub e a janela do login são capturas reais de 24/12/2026, de um repositório privado de teste, com o nome da conta trocado por `SEU-USUARIO`. As respostas do Git aparecem como **texto**, copiado das execuções reais. **Não foram vistas nem testadas:** a criação da conta, a autorização no navegador e a janela do convite. Confira antes da aula (PEN-05).

---

## 1. A sequência didática da aula

| Etapa | Min | Slides | Atividade | O que vai ser ensinado | Ferramenta | O que esperar do aluno |
|---|---|---|---|---|---|---|
| E1 | 15 | 1-7 | Se este computador quebrar hoje; o quadro | O projeto está num lugar só | Quadro do grupo | Entrar na própria conta do GitHub |
| E2 | 25 | 8-14 | Demonstração; **Atividade 1** — O save do jogo | Local e remoto; commit guarda, push envia | Site; papel | "Ela perdeu o Recorde: faltou o push" |
| E3 | 25 | 15-22 | **Atividade 2** — Caça ao README | As cinco perguntas de quem chega; Markdown | **Cartas** | Escrever "não está escrito", sem adivinhar |
| E4 | 40 | 23-33 | **Atividade 3** — O placar vai para o GitHub | O caminho inteiro, passo a passo | **GitHub**; **Terminal**; Visual Studio | O repositório no site, com README |
| — | 15 | 34 | Intervalo | — | — | — |
| E5 | 30 | 35-41 | **Atividade 4** — Uma melhoria e mais um envio | O método que pergunta até valer; o que não se publica | **Visual Studio**; **Terminal** | 3 commits no site |
| E6 | 75 | 42-52 | **Atividade 5** — O Monitor de Turno publicado | Repetir o caminho sozinho, no projeto da SA3 | **Visual Studio**; **Terminal**; **GitHub** | O repositório privado, com README e 8 commits |
| E7 | 15 | 53-56 | Fechamento | Dar crédito ao código dos outros | Quadro; semáforo | Sair da conta antes de ir embora |

Soma: 15 + 25 + 25 + 40 + 30 + 75 + 15 = **225 min letivos**. O intervalo de 15 min fica fora da carga horária.

**Uma frase para repetir o dia todo:** "o commit guarda, o push envia".

**O caminho da aula.** Cada etapa acrescenta **uma** coisa, e o desafio só junta:

| Etapa | O que entra de novo | Onde volta no desafio |
|---|---|---|
| AT01 e demonstração | Local e remoto; `git push` | Parte D |
| AT02 | As cinco perguntas do README | Parte C |
| AT03 | Criar, ligar, enviar; escrever o README | Partes C e D |
| AT04 | O método que pergunta até valer; o que não se publica | Partes B e D |

---

## 2. Antes da aula

### Duas semanas antes

- [ ] **Combinar com a coordenação** o uso de contas pessoais do GitHub pelos alunos, inclusive os menores de idade (PEN-10). O GitHub pede idade mínima de 13 anos. Os repositórios da aula são privados.
- [ ] **Pedir à TI** (PEN-05): acesso a `github.com` no laboratório, com o navegador e com o Git; e se cada aluno tem a própria conta do Windows.
- [ ] **Pedir aos alunos que criem a conta em casa**, com um e-mail que consigam abrir na escola, e que confirmem o e-mail. Muitas contas novas ao mesmo tempo, na mesma rede, podem ser recusadas pelo site.

### Uma semana antes

- [ ] Escrever a devolutiva da Etapa 3 nas folhas do portfólio: um ponto forte e um ajuste.
- [ ] Contar o semáforo da Aula 14 e separar a frase com mais vermelhos.
- [ ] Ver no registro da Aula 14 quem não terminou as Partes C e D. Esses alunos terminam na E1 e na Parte A do desafio, ou usam o `PontoDePartida_Aula14`.
- [ ] Listar quem ainda não tem conta. Para cada um, combinar: criar em casa ou usar a pasta no lugar da nuvem (seção 4).
- [ ] Combinar com cada aluno que precisa de adequação o que vai ser usado (Plano de Aula, seção B, "Adequações").

### Um dia antes

- [ ] Fazer a AT03, a AT04 e a AT05 num computador do laboratório, do começo ao fim, **com a sua conta** (PEN-05). Confira principalmente a janela do login, a autorização no navegador e a saída da conta.
- [ ] **Preparar o repositório da demonstração.** No site, crie `demonstracao-da-nuvem`, privado e vazio. No Terminal, na pasta de uma cópia do `Exemplo_LerNivel`:

```text
git init
dotnet new gitignore
git config user.name "Docente"
git config user.email "docente@example.com"
git add .
git commit -m "Nível do jogo de 1 a 10"
git remote add origin (cole o endereço)
git branch -M main
git push -u origin main
```

- [ ] Depois, mude `NivelMaximo` para 20 e a pergunta para "de 1 a 20", e grave: `git add .` e `git commit -m "Nível máximo passa a ser 20"`. **Não** faça o push: ele é a demonstração.
- [ ] Imprimir as cartas da AT02: `../Atividades/Cartas_Caca_ao_README_AT02.pdf`, 2 páginas A4 deitadas, duas cartas por página. **Um jogo por dupla.** Cortar na linha tracejada.
- [ ] Imprimir, por aluno: a AT01, a AT03, a AT04, a AT05 e o semáforo do caderno. Por dupla: a AT02. Para quem precisar: a tabela dos botões (Material Teórico, seção 5).
- [ ] Compactar `Codigo_Fonte` num `.zip` para a turma. **Não** copie `Material_do_Docente` nem `Avaliacao`. **Não** mande as cartas no `.zip`.
- [ ] Conferir as anotações dos slides: as **respostas das atividades** estão só lá. Para os alunos, disponibilize só `Apresentacao.pdf`.

<img src="../Atividades/img/cartas_readme.png" alt="As cartas da caça ao README: cada uma é a página de um projeto fictício" width="380">

### No dia, antes de os alunos chegarem (10 min)

- [ ] No computador do projetor: entrar no GitHub, abrir a página de `demonstracao-da-nuvem` e deixar o Terminal na pasta dela. **Esconda o seu e-mail e as notificações.**
- [ ] Aumentar o zoom do navegador para 150 % e a fonte do Terminal.
- [ ] Copiar `AT03_PlacarDeVolei`, `Exemplo_LerNivel` e `Modelo_README` para `LOG\Demonstracao`.
- [ ] Escrever no quadro o **seu** nome de usuário do GitHub, para o convite da Parte E.
- [ ] Deixar `Gabaritos` e `PontoDePartida_Aula14` numa pasta sua, **fechados**.
- [ ] Prender os quadros dos grupos na parede ou deixar nas mesas. Separar as folhas `Portfolio_SA3`.

### Tempo estimado do docente

| Tarefa | Primeira vez | Nas próximas turmas |
|---|---|---|
| Ler este tutorial, preparar a demonstração e fazer a AT03, a AT04 e a AT05 | 2h30 | 45 min |
| Combinar contas e acesso com a coordenação e a TI | depende da escola | depende da escola |
| Imprimir e cortar as cartas; imprimir o caderno | 20 min | 5 min |
| Depois da aula: conferir os repositórios pelo site, devolutiva e semáforo | cerca de 5 min por aluno | o mesmo |

---

## 3. Passo a passo da aula

### E1 — Se este computador quebrar hoje (15 min · slides 1 a 7)

1. **As devolutivas (5 min · slides 1 e 2).** Devolva as folhas da Etapa 3. Dois minutos para cada um ler a sua, em silêncio. Depois, retome a frase com mais vermelhos do semáforo. Se for a do método, desenhe a máquina de suco: o que entra, o que sai. Se for a do `TryParse`, pergunte: "que valor fica na variável quando não é número?". É o 0, e isso volta hoje.
2. **A pergunta (3 min · slides 3 e 4).** "Se este computador quebrar hoje, onde está o projeto de vocês?" Deixe a turma responder: pendrive, e-mail, em lugar nenhum. "E o histórico?" Some junto.
3. **O dia e o quadro (4 min · slides 5 a 7).** Mostre as atividades e os tempos em um minuto. Depois, cada grupo cria os cartões da Etapa 4. Exemplos, se o grupo travar:

    | Tarefa | Pronto quando... |
    |---|---|
    | Tirar as letras que param o programa | os testes 1 e 2 dão certo |
    | Escrever o README | um colega responde às cinco perguntas sem ajuda |
    | Enviar para o GitHub | o site mostra os commits das quatro etapas |
    | Preparar a apresentação | cabe em 5 minutos (Aula 16) |

4. **A pasta e a conta (3 min · ainda no slide 7).** `LOG\Aula15`, com os arquivos do `.zip`. Enquanto copia, cada um entra no GitHub. **Anote quem não conseguiu entrar**: essa pessoa faz a AT03 com a pasta no lugar da nuvem (seção 4).

> **Senha é de cada um.** Não peça, não anote e não digite a senha do aluno. Se ele esqueceu, a recuperação é pelo e-mail dele.

### E2 — O save na nuvem (25 min · slides 8 a 14)

#### Dois saves (8 min · slides 8 a 10)

1. **O jogo (3 min · slides 8 e 9).** "Quem já trocou de celular ou de console e continuou o jogo de onde parou? Onde estava o save?" Na nuvem: um computador ligado à internet, que não é o seu.
2. **O projeto (3 min · slide 9).** O repositório no computador é o save local. O do GitHub é o remoto. Siga as setas com o dedo: `push` leva, `clone` traz.

<img src="../img/computador_e_nuvem.png" alt="Os commits no computador e no GitHub, com git push e git clone entre eles" width="400">

3. **Dois nomes parecidos (2 min · slide 10).** Git é o programa; GitHub é o serviço. "Dá para usar o Git sem GitHub?" Dá: a turma faz isso desde a Aula 5.

#### Demonstração — Um commit sobe (5 min · slide 11)

1. **Antes.** Mostre a página `demonstracao-da-nuvem`: **1** commit. No Terminal, `git log --oneline` mostra **2**. "Onde está o segundo?" Só aqui.
2. **A pista.** `git status`: `Your branch is ahead of 'origin/main' by 1 commit`. Leia em português: "a sua linha está 1 commit à frente da do GitHub".
3. **O envio.** `git push`. Atualize a página: 2 commits. Clique no mais novo: em verde e vermelho, o que mudou.
4. Escreva no quadro e deixe lá: **o commit guarda, o push envia**.

#### Atividade 1 — O save do jogo (AT01 · 10 min · slides 12 a 14)

| | |
|---|---|
| **O que vai ser ensinado** | O que está em cada lugar, momento a momento |
| **Ferramenta** | Papel |
| **O que esperar do aluno** | "Ela perdeu o Recorde, porque faltou o push" |

1. **Parte A (5 min · slide 13).** Individual. O momento 4 é a pegadinha: salvar não cria commit. No momento 3, um push leva **os dois**.
2. **Parte B (2 min).** O clone traz 2 commits: o que está no GitHub, nem mais nem menos.
3. **Parte C (3 min).** Três níveis: salvar, gravar, enviar.
4. **Conferência (2 min · slide 14).** Peça as respostas do momento 5 e pergunte: "o que a Lia deveria fazer no fim de cada dia?".

### E3 — A caça ao README (25 min · slides 15 a 22)

#### A primeira página (5 min · slides 15 a 17)

1. **O que é (2 min · slides 15 e 16).** Mostre a página do slide 16: em cima, os arquivos; embaixo, o README. "Alguém que chega aqui lê o quê primeiro?"
2. **As cinco perguntas (3 min · slide 17).** O que faz, como executo, o que digito, o que aparece, quem fez. Deixe no projetor durante o jogo.

#### Atividade 2 — Caça ao README (AT02 · 18 min · slides 18 a 21)

| | |
|---|---|
| **O que vai ser ensinado** | O que não pode faltar num README |
| **Ferramenta** | As cartas, um jogo por dupla. Sem computador |
| **O que esperar do aluno** | "Não está escrito", em vez de uma resposta adivinhada |

1. **Regras (3 min · slides 18 e 19).** Leia em voz alta a regra 5: resposta inventada **tira** ponto. É o centro do jogo.
2. **Quatro rodadas de 3 minutos (12 min · slide 20).** Dois minutos para responder e um para conferir com a sala. Na conferência, pergunte sempre: "**em que linha da carta está isso?**".

| Carta | O que ela ensina | O que a turma costuma errar |
|---|---|---|
| A | O modelo: responde a tudo | Quase nada. É a rodada de aquecimento |
| B | Não responde a nada | Escrever "um trabalho" na pergunta 1 |
| C | Falta o "Como executar" | Achar que o exemplo ensina a abrir o projeto |
| D | Falta dizer o que faz e quem fez | Adivinhar pela tela: "conta os dias com 8000 passos" |

3. **Fechamento (3 min · slide 21).** Peça a três duplas a linha que falta. Conclua: "quem escreveu a carta B sabia tudo isso. Só não escreveu."

**Se a turma for ímpar:** um trio funciona. Se faltar tempo, tire a carta A e comece pela B.

#### Os sinais (2 min · slide 22)

`#` é título, `-` é lista, `1.` é passo. Dois cuidados: o espaço depois do sinal e a linha em branco antes da lista. Não peça para decorar: o modelo já vem pronto.

### E4 — O placar vai para o GitHub (40 min · slides 23 a 33)

#### Atividade 3 — O placar de vôlei vai para o GitHub (AT03 · 40 min)

| | |
|---|---|
| **O que vai ser ensinado** | O caminho inteiro: criar, ligar, enviar, conferir, escrever o README |
| **Ferramenta** | GitHub, Terminal e Visual Studio, com o projeto `AT03_PlacarDeVolei` |
| **O que esperar do aluno** | O repositório no site, privado, com 2 commits e o README montado |

**A regra da atividade:** ninguém passa de passo antes de a sala inteira ver a resposta certa na tela.

1. **Criar (6 min · slides 24 a 26).** Use o link que já preenche o formulário. Projete e leia as quatro marcas:

<img src="../../Ferramentas/img/gh_01_novo_repositorio.png" alt="O formulário do GitHub: nome (1), Private (2), Add README desligado (3) e Create repository (4)" width="360">

Insista na marca 3: **sem README**. É o erro que mais dá trabalho depois.

2. **O repositório no computador (8 min · slide 27).** São os comandos da Aula 9. Deixe a turma dizer o próximo antes de você digitar. Os alunos usam o **próprio** nome e e-mail. No fim: "quantos commits no GitHub?". Zero.
3. **Ligar e enviar (10 min · slides 28 a 30).** Copiar o endereço com o botão da página, e não digitar. O `git remote -v` mostra o endereço duas vezes: "o nome é o **seu**?". Depois, `git branch -M main` e `git push -u origin main`.

    A janela do login abre. Ela pode ficar **atrás** das outras: olhem a barra de tarefas. **Sign in with your browser**, conferir `github.com`, autorizar.

<img src="../../Ferramentas/img/git_26_login_github.png" alt="A janela Connect to GitHub" width="250">

4. **Ver no site (4 min · slide 31).** **F5**. 1 commit, sem a pasta `bin`. O site oferece o botão para criar o README: **ninguém clica**.
5. **O README (12 min · slides 32 e 33).** Copiar o modelo para o lado do `Program.cs`, abrir no Visual Studio e trocar o texto. Dê 7 minutos para escrever. O exemplo é copiado da tela do programa. Depois, `status`, `add`, `commit`, `status`. Pare aqui: "o que quer dizer `ahead by 1 commit`?". `git push`, só isso, e **F5**.

#### Erros que vão aparecer

| O que aparece | Causa | Pergunta |
|---|---|---|
| `remote origin already exists` | Digitou o `remote add` duas vezes | "O que o `git remote -v` mostra? Está certo?" |
| `remote: Repository not found` | Endereço errado, ou entrou com outra conta | "Compare com o endereço da página, letra por letra." |
| `src refspec main does not match any` | Faltou o `git branch -M main` ou o commit | "O que o `git status` diz na primeira linha? E o `git log`?" |
| `[rejected] main -> main (fetch first)` | Criou com README | Crie outro repositório, vazio: `placar-de-volei-2`. Depois, `git remote set-url origin` com o endereço novo |
| O Terminal parece parado | A janela do login está escondida | "Olhe a barra de tarefas." |
| `Everything up-to-date` | Faltou o commit | "Salvar é commit?" |
| O README aparece sem formato, com `#` | Falta o espaço depois do sinal, ou o arquivo é `README.md.txt` | "Qual é o nome inteiro do arquivo?" |

> **Se a internet cair no meio da E4,** a turma continua: o README e os commits são feitos no computador. O push fica para quando a rede voltar, e **um** envio leva tudo.

### Intervalo (15 min · slide 34)

### E5 — Uma melhoria e mais um envio (30 min · slides 35 a 41)

#### Atividade 4 — Uma melhoria e mais um envio (AT04 · 30 min)

| | |
|---|---|
| **O que vai ser ensinado** | O método que pergunta até valer; o ciclo com o push; o que não se publica |
| **Ferramenta** | Visual Studio e Terminal, com o projeto da AT03; papel |
| **O que esperar do aluno** | 3 commits no site e a tabela com os porquês |

1. **A letra (4 min · slide 36).** Digitem `vinte` no segundo set: `FormatException`. "Quantos lugares do programa param com letra?" Dois.
2. **O método (9 min · slides 37 e 38).** Use o `Exemplo_LerNivel` no projetor. Três perguntas, nesta ordem: "com que valor começa?", "quando pergunta de novo?", "quando devolve?". O `-1` é o ponto difícil: no vôlei, 0 é um placar possível.
3. **O ciclo (7 min · slide 39).** Agora a turma escreve os três comandos **sem copiar**. Só depois confere. No site, clicar em **3 Commits** e no commit novo: verde é o que entrou.
4. **Pode ir para a nuvem? (10 min · slides 40 e 41).** Cinco minutos em dupla e cinco com a sala. Os itens que dão discussão:
    - **4, o método do site:** pode, com a origem escrita e se a pessoa entendeu;
    - **6, a foto da turma:** só com autorização de cada um;
    - **a senha apagada:** o slide 41 mostra que ela continua no histórico. O que resolve é trocar a senha.

**Erros que vão aparecer:**

| O que aparece | Causa | Pergunta |
|---|---|---|
| A letra vira 0 e o programa segue | `TryParse` sem o `if` | "Que valor o `TryParse` deixa quando não dá certo?" |
| `CS0161` | O `return` ficou dentro do `while` | "**Ctrl + K, Ctrl + D**. De quem é esta chave?" |
| `CS7036` | `LerPontos()` sem a pergunta | "O que o método precisa receber?" |
| `CS1503` e `CS1620` | Faltou o `out` | "Compare a linha com a da Aula 14." |

### E6 — O Monitor de Turno publicado (75 min · slides 42 a 52)

#### O que a supervisão quer (3 min · slides 42 e 43)

Dois pedidos: que o programa não pare com uma letra e que outra pessoa consiga achar, entender e executar. "Se vocês mudarem de turma amanhã, quem continua este projeto?"

#### O README de exemplo (7 min · slide 44)

1. Mostre o README do placar, no site, ao lado das cinco perguntas.
2. **A correspondência:** o que muda no do Monitor? Quem usa é a supervisão; é preciso dizer qual opção escolher; os dados são fictícios. **Não mostre o README pronto do Monitor.**
3. Lembre do `Exemplo_LerNivel`: ele é o modelo da Parte B.

#### Atividade 5 — O Monitor de Turno publicado (AT05 · 65 min)

| | |
|---|---|
| **O que vai ser ensinado** | Fazer sozinho o caminho da AT03, no projeto que vale para a SA3 |
| **Ferramenta** | Visual Studio, Terminal e GitHub |
| **O que esperar do aluno** | O repositório privado, com README e o histórico das quatro etapas, e a folha do portfólio |

| Quando | Parte | O que fazer |
|---|---|---|
| 0 a 8 min | A — conferir a casa (slide 46) | Todos veem o total 4. Quem está sem a Etapa 3 usa o ponto de partida. O `git status` precisa estar limpo **antes** de mexer. |
| 8 a 25 min | B — os dois métodos (slide 47) | A diferença para o exemplo: a temperatura é `double` e começa em -1. No fim, os testes e o commit. |
| 25 a 40 min | C — o README (slide 48) | O arquivo vai na pasta **de fora**. Aos 37 min, avise: troca com o colega por 3 minutos. |
| 40 a 52 min | D — enviar (slide 49) | Antes, a pergunta do dado pessoal. Os alunos escrevem os comandos. Repositório **novo**, com o nome `monitor-de-turno`. |
| 52 a 57 min | E — o convite (slide 50) | Aceite os convites no seu computador e comece a conferir pelo site. |
| 57 a 65 min | F — clone, portfólio e saída (slide 51) | A cópia vai em `LOG\Aula15`, e não na pasta da SA3. Ninguém fecha o navegador sem sair da conta. |

A página do convite, para mostrar no projetor:

<img src="../../Ferramentas/img/gh_07_convidar.png" alt="Settings (1), Collaborators (2) e Add people (3)" width="400">

O GitHub pode pedir a senha de novo nessa página: é normal. O convite chega no seu e-mail e nas notificações do site. Aceite um por um.

#### Como ajudar sem dar a resposta

| Sintoma | Pergunta |
|---|---|
| "Nunca pergunta a temperatura" | "Com -1, a condição do `while` é verdadeira? É `&&` ou `\|\|`?" |
| "Deu tudo 0,0 no resumo" | "Onde ficou a resposta do método?" |
| "Deu `CS0266`" | "Uma temperatura tem vírgula. Que tipo o método devolve?" |
| "Digitei 72.5 e perguntou de novo" | "Qual é o sinal do Windows em português?" |
| "Não sei o que escrever no README" | "Me explique o seu programa em uma frase, falando. Agora escreva essa frase." |
| "O README não aparece no site" | "Em que pasta ele está? Compare com o desenho do slide 48." |
| "`remote origin already exists`" | "Você está na pasta do Monitor ou na do placar?" |
| "O site mostra menos commits" | "O que o `git status` diz na segunda linha?" |
| "O clone não abre o arquivo do turno" | "O `leituras_turno.csv` está no site?" |
| "Entrou na conta de outra pessoa" | "O que o `git credential-manager github list` mostra?" |

A lista completa dos erros testados está no Gabarito, seção 8.

**Quem não vai terminar.** A ordem protege o trabalho: com a Parte B gravada, o projeto está melhor; com a Parte C, tem README. O envio (Parte D) leva 5 minutos e pode ser a primeira coisa da Aula 16, antes da apresentação. A folha do portfólio registra o que falta.

**Quem usa o ponto de partida.** O histórico fica com menos commits. Não peça para inventar os antigos. O README conta o que foi feito, e a folha do portfólio tem as etapas.

**Autonomia (LOG-CS04).** Quando alguém chamar, pergunte primeiro: "**o que a mensagem diz? Onde você já procurou?**". O Guia do Git, seção 28, tem as mensagens traduzidas. Anote quem foi até lá sozinho. É a última observação antes do nível.

#### A resposta esperada do Git

```text
> git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/SEU-USUARIO/monitor-de-turno.git
 * [new branch]      main -> main
> git log --oneline
8d97eba Etapa 4: README do Monitor de Turno
7cc6111 Etapa 4: leituras sem parar com letras
d50cdd3 Etapa 3: relatório do turno e linha com defeito
86ff1ea Leitura do arquivo do coletor
88cb85a Etapa 2: tabela das prensas com média e alertas
a5abae7 Leituras do turno em vetor, com lista e alertas
d7b1e98 Etapa 1: leituras com recusa e resumo do turno
9cb80c7 Menu do Monitor de Turno com while
```

Os códigos mudam em cada computador. O `relatorio_turno.txt` não vai para o site: ele está na pasta `bin`.

**Quem terminar antes** faz a AT06, a imagem no README (slide 52). Olhe a captura antes do envio: não pode aparecer o nome completo do aluno nem o caminho da pasta dele.

### E7 — Fechamento (15 min · slides 53 a 56)

1. **O código dos outros (4 min · slide 53).** "Usei um pedaço de código de um site. Preciso dizer?" Um minuto em dupla. O ponto de chegada: sim, num comentário, e entendendo o que ele faz. "E se um colega me ajudou?" Agradecer no README, se ele concordar.
2. **O quadro (4 min · slide 54).** Os cartões vão para Feito, só com o "Pronto quando..." cumprido. O da apresentação fica em A fazer.
3. **Semáforo e saída (4 min · slide 55).** Individual, no papel. Recolha, com as folhas do portfólio. **Passe pelos computadores:** `git credential-manager github list` não mostra ninguém, e o site está fora da conta.
4. **Próxima aula (3 min · slide 56).** Cada um apresenta o próprio Monitor em **5 minutos**: o problema, o programa executando, um trecho do código e o repositório. A rubrica é lida antes. Peça que tragam uma frase pronta: "o meu programa ajuda a supervisão a...".

---

## 4. Problemas de laboratório e como resolver

| Problema | Causa provável | O que fazer |
|---|---|---|
| `github.com` não abre | Bloqueio da rede | Chamar a TI. Enquanto isso, a pasta no lugar da nuvem (abaixo) |
| O site recusa contas novas (`We couldn't create your account`) | Muitas contas da mesma rede | Criar em casa ou pela rede do celular do aluno |
| O aluno não recebe o e-mail de confirmação | Caixa de spam, ou o e-mail foi digitado errado | Conferir o endereço nas configurações da conta |
| O site pede um código de verificação | A conta usa duas etapas | O aluno pega o código no celular ou no e-mail dele |
| A janela do login não abre | O Git foi instalado sem o Git Credential Manager | No Terminal: `git credential-manager --version`. Se não existir, chamar a TI |
| O push vai para a conta de outro aluno, ou é recusado por permissão | Ficou guardada a conta de quem usou antes | `git credential-manager github list` e `logout` (Guia do Git, seção 27) |
| A turma inteira no site, e tudo lento | Rede do laboratório | Dividir: metade cria o repositório, metade escreve o README |
| O projeto do aluno ficou em casa ou em outro computador | A pasta não foi copiada | Usar o `PontoDePartida_Aula14`, criar o repositório (Guia do Git, seção 19) e seguir. "Com a nuvem, isso não acontece mais." |

### Sem internet ou sem conta: uma pasta no lugar da nuvem

O Git aceita uma pasta comum como repositório remoto. Os comandos do aluno são **os mesmos**; muda só o endereço. Testado em 24/12/2026.

1. Crie a "nuvem" numa pasta fora do projeto:

```text
git init --bare -b main C:\LOG\nuvem\placar-de-volei.git
```

2. Na pasta do projeto, o aluno liga e envia:

```text
git remote add origin C:\LOG\nuvem\placar-de-volei.git
git branch -M main
git push -u origin main
```

3. O `git status`, o segundo `push` e o `git clone` funcionam do mesmo jeito. Só não há página no site: o README é visto na **Versão prévia** do Visual Studio.
4. Quando a internet voltar ou a conta estiver pronta, crie o repositório no GitHub, troque o endereço e envie:

```text
git remote set-url origin (cole o endereço do GitHub)
git push -u origin main
```

O histórico inteiro sobe. O critério LOG-SA3-CR05 pede o **GitHub**: ele só fica "atende" depois desse envio.

> O `-b main` é importante. Sem ele, o clone vem vazio, com o aviso `remote HEAD refers to nonexistent ref`.

---

## 5. Registro depois da aula

- Confira cada repositório pelo site e anote, a lápis, V3 e V4 na folha. O CR05 é marcado na Aula 16.
- Escreva a devolutiva da Etapa 4: um ponto forte e **um** ajuste para fazer antes da apresentação.
- Anote o usuário do GitHub de cada aluno. **Nunca** anote senha.
- Conte os vermelhos de cada frase do semáforo: a Aula 16 começa pela frase com mais vermelhos.
- Anote os tempos reais do passo 3 da AT03 (o login) e da Parte D da AT05: são os que mais podem variar.
- Anote quem ficou com a pasta no lugar da nuvem, para o envio na Aula 16.
- Anote o que mudou de lugar ou de nome no site, para atualizar as telas.
